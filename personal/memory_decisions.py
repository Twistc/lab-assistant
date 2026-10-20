"""Scope proposals survive reload/restart; resolving and writing share one transaction."""
import hashlib
import json
import re
import time
import uuid


PRIVATE = re.compile(r"仅.{0,6}(?:你|本角色)|只.{0,5}(?:你知道|你记住|告诉你)|独享|私密|不要.{0,6}(?:分享|共享|告诉其他)|private", re.I)
PUBLIC = re.compile(r"公共|所有.{0,4}(?:角色|助手)|共享|share with all", re.I)
SENSITIVE = re.compile(r"密码|密钥|apikey|api.key|身份证|银行卡|病史|诊断|住址|password|secret", re.I)
IDENTITY = re.compile(r"(?:我叫|我的名字(?:是|叫)|请叫我|叫我|my name is)\s*[^\s，。！？,!?]{1,32}", re.I)


def user_sources(db, topic_id, through_id=None, consumed=None):
    """Read original user rows, never LLM history summaries or other conversations."""
    sql = "SELECT id,text,args FROM messages WHERE topic_id=? AND role='user'"
    params = [topic_id]
    if through_id is not None:
        sql += " AND id<=?"
        params.append(through_id)
    rows = db._fetchall(sql + " ORDER BY id DESC LIMIT 12", params)
    result = []
    for row in reversed(rows):
        args = json.loads(row["args"] or "{}")
        if args.get("trusted_user") is False or args.get("delegation_id"):
            continue
        if consumed is not None and row["text"] not in consumed:
            continue
        result.append({"id": row["id"], "text": args.get("user_text", row["text"])[:4000]})
    return result


def trusted_evidence(evidence):
    from tools.task_context import get_memory_sources, get_current_user_text
    evidence = evidence.strip()
    sources = get_memory_sources()
    for source in reversed(sources):
        if evidence and evidence in source["text"]:
            return source
    # Compatibility for explicit standalone callers; runtime supplies sources and
    # clears user_text for internally generated delegation instructions.
    if not sources and evidence and evidence in get_current_user_text():
        return {"id": None, "text": get_current_user_text()}
    raise ValueError("保存依据须引用本对话最近的真实用户原话；可引用前几轮，不接受助手、工具或交接生成的内容")


def choose_scope(scope, category, evidence, current_text, source_text):
    """The model classifies semantics; deterministic rules preserve explicit scope."""
    if scope not in ("auto", "ask", "agent", "global", "project"):
        raise ValueError("未知记忆范围")
    text = source_text + "\n" + current_text
    if PRIVATE.search(text):
        return "agent"
    if scope == "ask":
        return "ask"
    if SENSITIVE.search(text):
        return "ask"
    if PUBLIC.search(text):
        return "global"
    if scope != "auto":
        return scope
    if IDENTITY.search(evidence) or category == "profile":
        return "global"
    if category == "role":
        return "agent"
    if category == "project":
        return "project"
    return "ask"


class MemoryDecisionMixin:
    def initialize_memory_decisions(self, conn):
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS personal_memory_decisions(
          id TEXT PRIMARY KEY, topic_id TEXT NOT NULL, fingerprint TEXT NOT NULL,
          payload TEXT NOT NULL, state TEXT NOT NULL, choice TEXT NOT NULL DEFAULT '',
          result TEXT NOT NULL DEFAULT '{}', created_at REAL NOT NULL,
          UNIQUE(topic_id,fingerprint));
        """)

    def memory_decisions(self, topic_id):
        with self.store.connect() as conn:
            rows = conn.execute("SELECT * FROM personal_memory_decisions WHERE topic_id=? AND state='pending' ORDER BY created_at", (topic_id,))
            return [{**dict(r), "payload": json.loads(r["payload"])} for r in rows]

    def propose_memory(self, topic_id, payload, request_id):
        from personal.store import clean
        clean(payload["key"], "记忆键", 80, True)
        clean(payload["content"], "记忆内容", 1200, True)
        payload["agent_scope"] = self.scope(topic_id, "agent")
        project = self.current_project(topic_id)
        payload["project_scope"] = project["id"] if project else ""
        payload["versions"] = {r["scope"]: r["version"] for r in self.memories(topic_id, True) if r["key"] == payload["key"]}
        fingerprint = hashlib.sha256(json.dumps([request_id, payload], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            previous = conn.execute("SELECT * FROM personal_memory_decisions WHERE topic_id=? AND fingerprint=?", (topic_id, fingerprint)).fetchone()
            if previous:
                return {"status": previous["state"], "decision_id": previous["id"], "saved": previous["state"] == "saved"}
            if conn.execute("SELECT COUNT(*) FROM personal_memory_decisions WHERE topic_id=? AND state='pending'", (topic_id,)).fetchone()[0] >= 12:
                raise ValueError("请先处理已有的记忆选择卡")
            decision_id = "memory_choice_" + uuid.uuid4().hex
            conn.execute("INSERT INTO personal_memory_decisions(id,topic_id,fingerprint,payload,state,created_at) VALUES(?,?,?,?,?,?)",
                         (decision_id, topic_id, fingerprint, json.dumps(payload, ensure_ascii=False), "pending", time.time()))
        return {"status": "pending", "decision_id": decision_id, "saved": False,
                "note": "记忆范围选择卡已显示，尚未保存。请结束本轮，等用户选择；无需重复提问。"}

    def resolve_memory(self, topic_id, decision_id, choice):
        if choice not in ("global", "agent", "project", "skip"):
            raise ValueError("请选择公共、角色独享、项目或暂不保存")
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute("SELECT * FROM personal_memory_decisions WHERE id=? AND topic_id=?", (decision_id, topic_id)).fetchone()
            if not row:
                raise KeyError("记忆选择卡不属于当前对话")
            if row["state"] != "pending":
                if row["choice"] != choice:
                    raise ValueError("此选择已处理，请到记忆面板修改")
                return json.loads(row["result"])
            payload = json.loads(row["payload"])
            result = {"saved": False, "status": "skipped"}
            if choice != "skip":
                scope_id = self.scope(topic_id, choice)
                if choice in ("project", "agent") and scope_id != payload[choice + "_scope"]:
                    raise ValueError("对话关联已改变，请重新生成记忆选择卡")
                item = self._put_memory(conn, topic_id, payload["key"], payload["content"], payload["kind"], scope_id,
                                        payload["evidence"], payload["versions"].get(scope_id, 0))
                result = {"saved": True, "status": "saved", "memory": item}
            conn.execute("UPDATE personal_memory_decisions SET state=?,choice=?,result=? WHERE id=?",
                         (result["status"], choice, json.dumps(result, ensure_ascii=False), decision_id))
            return result
