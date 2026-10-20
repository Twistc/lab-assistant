"""Versioned sources, expandable memory and persisted research traces."""
import contextlib
import hashlib
import json
import math
import re
import sqlite3
import time
import uuid
from collections import Counter
from pathlib import Path

from memory.file_slicer import slice_content


def encode(value):
    return json.dumps(value, ensure_ascii=False)


def terms(text):
    words = re.findall(r"[a-z0-9_]+|[\u3400-\u9fff]+", text.lower())
    result = []
    for word in words:
        if re.fullmatch(r"[\u3400-\u9fff]+", word):
            result.extend(word[i:i + 2] for i in range(max(1, len(word) - 1)))
        else:
            result.append(word)
    return result


def excerpt(text, limit=320):
    sentences = re.split(r"(?<=[。！？.!?])\s*|\n+", text)
    selected = [s for s in sentences if s.strip()][:3]
    return "\n".join(selected)[:limit]


SCHEMA = """
CREATE TABLE IF NOT EXISTS lab_sources(
 id TEXT PRIMARY KEY, name TEXT NOT NULL, origin TEXT NOT NULL DEFAULT '',
 version INTEGER NOT NULL, hash TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'active',
 updated_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS lab_versions(
 source_id TEXT NOT NULL, version INTEGER NOT NULL, content TEXT NOT NULL,
 hash TEXT NOT NULL, created_at REAL NOT NULL, PRIMARY KEY(source_id,version));
CREATE TABLE IF NOT EXISTS lab_memory(
 id TEXT PRIMARY KEY, source_id TEXT NOT NULL, version INTEGER NOT NULL,
 kind TEXT NOT NULL, level INTEGER NOT NULL, ordinal INTEGER NOT NULL,
 start INTEGER NOT NULL, end INTEGER NOT NULL, content TEXT NOT NULL,
 summary TEXT NOT NULL, children TEXT NOT NULL DEFAULT '[]', status TEXT NOT NULL DEFAULT 'active');
CREATE INDEX IF NOT EXISTS lab_memory_source ON lab_memory(source_id,version,status);
CREATE TABLE IF NOT EXISTS lab_tasks(
 id TEXT PRIMARY KEY, question TEXT NOT NULL, source_ids TEXT NOT NULL,
 mode TEXT NOT NULL, status TEXT NOT NULL, stale INTEGER NOT NULL DEFAULT 0,
 report TEXT NOT NULL DEFAULT '{}', metrics TEXT NOT NULL DEFAULT '{}',
 error TEXT NOT NULL DEFAULT '', created_at REAL NOT NULL, updated_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS lab_events(
 id INTEGER PRIMARY KEY AUTOINCREMENT, task_id TEXT NOT NULL,
 kind TEXT NOT NULL, payload TEXT NOT NULL, created_at REAL NOT NULL);
CREATE INDEX IF NOT EXISTS lab_events_task ON lab_events(task_id,id);
CREATE TABLE IF NOT EXISTS lab_outputs(
 id TEXT PRIMARY KEY, task_id TEXT NOT NULL, node_id TEXT NOT NULL,
 tool_name TEXT NOT NULL, content TEXT NOT NULL, created_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS lab_node_sources(
 task_id TEXT NOT NULL,node_id TEXT NOT NULL,source_id TEXT NOT NULL,version INTEGER NOT NULL,
 PRIMARY KEY(task_id,node_id,source_id));
CREATE TABLE IF NOT EXISTS lab_claims(
 id TEXT PRIMARY KEY, task_id TEXT NOT NULL, text TEXT NOT NULL,
 evidence TEXT NOT NULL, verdict TEXT NOT NULL, reason TEXT NOT NULL);
"""


class Store:
    def __init__(self, path):
        self.path = str(path)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as conn:
            conn.executescript(SCHEMA)

    @contextlib.contextmanager
    def connect(self):
        conn = sqlite3.connect(self.path, timeout=30)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA busy_timeout=30000")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def sources(self):
        with self.connect() as conn:
            return [dict(row) for row in conn.execute(
                "SELECT s.*,length(v.content) AS chars FROM lab_sources s JOIN lab_versions v "
                "ON s.id=v.source_id AND s.version=v.version ORDER BY s.updated_at DESC")]

    def source(self, source_id, version=None):
        with self.connect() as conn:
            row = conn.execute("SELECT * FROM lab_sources WHERE id=?", (source_id,)).fetchone()
            if not row:
                raise KeyError("资料不存在")
            result = dict(row)
            actual = version or row["version"]
            old = conn.execute("SELECT content,hash FROM lab_versions WHERE source_id=? AND version=?",
                               (source_id, actual)).fetchone()
            if not old:
                raise KeyError("资料版本不存在")
            result.update(dict(old), version=actual, current_version=row["version"])
            return result

    def upsert_source(self, name, content, source_id=None, origin=""):
        if not isinstance(content, str) or not content.strip():
            raise ValueError("资料正文不能为空")
        if len(content) > 2_000_000:
            raise ValueError("单份资料最多 200 万字符，请拆分导入")
        name = str(name).strip()[:200]
        if not name:
            raise ValueError("请填写资料名称")
        digest = hashlib.sha256(content.encode()).hexdigest()
        source_id = source_id or "src_" + uuid.uuid4().hex[:12]
        pieces = slice_content(content, name)
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            previous = conn.execute("SELECT * FROM lab_sources WHERE id=?", (source_id,)).fetchone()
            if previous and previous["hash"] == digest and previous["status"] == "active":
                conn.execute("UPDATE lab_sources SET name=?,origin=? WHERE id=?", (name, origin, source_id))
                return {**dict(previous), "name": name, "origin": origin, "changed": False, "invalidated_tasks": []}
            version = previous["version"] + 1 if previous else 1
            now = time.time()
            conn.execute("INSERT OR REPLACE INTO lab_sources VALUES(?,?,?,?,?,'active',?)",
                         (source_id, name, origin, version, digest, now))
            conn.execute("INSERT INTO lab_versions VALUES(?,?,?,?,?)", (source_id, version, content, digest, now))
            conn.execute("UPDATE lab_memory SET status='stale' WHERE source_id=?", (source_id,))
            for piece in pieces:
                # The file slicer can trim boundaries; locate the exact original span.
                start = content.find(piece.content, max(0, piece.start - 2))
                if start < 0:
                    start = content.find(piece.content)
                if start < 0:
                    raise ValueError("切片无法映射回原文")
                nid = "mem_" + hashlib.sha256(f"{source_id}:{version}:{piece.index}".encode()).hexdigest()[:18]
                conn.execute("INSERT INTO lab_memory VALUES(?,?,?,?,?,?,?,?,?,?,'[]','active')",
                             (nid, source_id, version, "chunk", 0, piece.index,
                              start, start + len(piece.content), piece.content, excerpt(piece.content)))
            affected = self._invalidate(conn, source_id) if previous else []
        return {"id": source_id, "name": name, "version": version, "hash": digest,
                "changed": True, "chunks": len(pieces), "invalidated_tasks": affected}

    def _invalidate(self, conn, source_id):
        affected = []
        for task in conn.execute("SELECT id,source_ids FROM lab_tasks").fetchall():
            if source_id not in json.loads(task["source_ids"]):
                continue
            affected.append(task["id"])
            conn.execute("UPDATE lab_tasks SET stale=1,updated_at=? WHERE id=?", (time.time(), task["id"]))
            for claim in conn.execute("SELECT id,evidence FROM lab_claims WHERE task_id=?", (task["id"],)).fetchall():
                if any(e["source_id"] == source_id for e in json.loads(claim["evidence"])):
                    conn.execute("UPDATE lab_claims SET verdict='stale',reason=? WHERE id=?",
                                 ("引用的资料已更新或删除，需要重新核查", claim["id"]))
            self._event(conn, task["id"], "source_changed", {"source_id": source_id})
        return affected

    def delete_source(self, source_id):
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            if not conn.execute("SELECT id FROM lab_sources WHERE id=?", (source_id,)).fetchone():
                raise KeyError("资料不存在")
            conn.execute("UPDATE lab_sources SET status='deleted',updated_at=? WHERE id=?", (time.time(), source_id))
            conn.execute("UPDATE lab_memory SET status='stale' WHERE source_id=?", (source_id,))
            return {"deleted": True, "invalidated_tasks": self._invalidate(conn, source_id)}

    def ensure_summaries(self, source_id):
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            source = conn.execute("SELECT * FROM lab_sources WHERE id=? AND status='active'", (source_id,)).fetchone()
            if not source:
                raise ValueError("资料不可用")
            existing = conn.execute("SELECT id FROM lab_memory WHERE source_id=? AND version=? AND kind='summary'",
                                    (source_id, source["version"])).fetchone()
            if existing:
                return
            nodes = [dict(r) for r in conn.execute(
                "SELECT * FROM lab_memory WHERE source_id=? AND version=? AND kind='chunk' ORDER BY ordinal",
                (source_id, source["version"]))]
            level = 1
            while nodes:
                parents = []
                for i in range(0, len(nodes), 4):
                    group = nodes[i:i + 4]
                    nid = "sum_" + hashlib.sha256(f"{source_id}:{source['version']}:{level}:{i}".encode()).hexdigest()[:18]
                    summary = "\n".join(n["summary"] for n in group)[:900]
                    conn.execute("INSERT INTO lab_memory VALUES(?,?,?,?,?,?,?,?,?,?,?, 'active')",
                                 (nid, source_id, source["version"], "summary", level, i // 4,
                                  group[0]["start"], group[-1]["end"], "", summary,
                                  encode([n["id"] for n in group])))
                    parents.append({"id": nid, "start": group[0]["start"], "end": group[-1]["end"], "summary": summary})
                if len(parents) == 1:
                    break
                nodes, level = parents, level + 1

    def memory(self, source_id):
        self.ensure_summaries(source_id)
        with self.connect() as conn:
            rows = conn.execute("SELECT id,kind,level,ordinal,start,end,summary,children,status,version FROM lab_memory "
                                "WHERE source_id=? AND status='active' ORDER BY level DESC,ordinal", (source_id,))
            return [{**dict(r), "children": json.loads(r["children"])} for r in rows]

    def read_memory(self, memory_id, allowed_sources=None, allow_stale=False):
        with self.connect() as conn:
            row = conn.execute("SELECT m.*,s.name,s.version AS current_version,s.status AS source_status "
                               "FROM lab_memory m JOIN lab_sources s ON m.source_id=s.id WHERE m.id=?", (memory_id,)).fetchone()
            if not row:
                raise KeyError("记忆片段不存在")
            result = dict(row)
            if allowed_sources is not None and result["source_id"] not in allowed_sources:
                raise ValueError("该片段不属于本任务选择的资料")
            current = result["status"] == "active" and result["source_status"] == "active" and result["version"] == result["current_version"]
            if not current and not allow_stale:
                raise ValueError("该记忆已过期，请重新检索当前版本")
            result["current"] = current
            result["children"] = json.loads(result["children"])
            return result

    def retrieve(self, query, source_ids, mode="adaptive", limit=6, char_budget=10000):
        if not source_ids:
            return []
        for sid in source_ids:
            self.ensure_summaries(sid)
        with self.connect() as conn:
            placeholders = ",".join("?" for _ in source_ids)
            rows = [dict(r) for r in conn.execute(
                f"SELECT m.*,s.name,s.updated_at AS source_updated_at FROM lab_memory m JOIN lab_sources s ON m.source_id=s.id "
                f"WHERE m.source_id IN ({placeholders}) AND m.status='active' AND m.version=s.version "
                "AND s.status='active' ORDER BY m.source_id,m.ordinal", source_ids)]
        candidates = [r for r in rows if r["kind"] == "chunk"]
        if mode == "summary":
            # Keep leaf IDs so every baseline uses the same quotation checks.
            # Model sees only extracts, never the omitted original content.
            candidates.sort(key=lambda r: (r["source_updated_at"], r["ordinal"]))
        elif mode == "window":
            candidates.sort(key=lambda r: (r["source_updated_at"], r["ordinal"]), reverse=True)
        else:
            query_terms = set(terms(query))
            bags = [Counter(terms(r["name"] + " " + (r["content"] or r["summary"]))) for r in candidates]
            average = sum(sum(b.values()) for b in bags) / max(1, len(bags))
            frequencies = {t: sum(t in bag for bag in bags) for t in query_terms}
            for row, bag in zip(candidates, bags):
                length = sum(bag.values())
                row["score"] = sum(
                    math.log(1 + (len(bags) - frequencies[t] + .5) / (frequencies[t] + .5))
                    * (bag[t] * 2.2 / (bag[t] + 1.2 * (.25 + .75 * length / max(average, 1))))
                    for t in query_terms if bag[t])
            candidates.sort(key=lambda r: r["score"], reverse=True)
        output, remaining = [], max(0, char_budget)
        selected = candidates if mode in ("summary", "window") else candidates[:max(1, min(limit, 30))]
        for row in selected:
            value = row["summary"] if mode in ("adaptive", "summary") else row["content"]
            if remaining < 50:
                break
            value = value[:remaining]
            remaining -= len(value)
            output.append({"memory_id": row["id"], "source_id": row["source_id"], "name": row["name"],
                           "version": row["version"], "kind": row["kind"], "start": row["start"], "end": row["end"],
                           "text": value, "representation": "summary" if mode in ("adaptive", "summary") else "original",
                           "score": round(row.get("score", 0), 4)})
        return output

    def create_task(self, question, source_ids, mode="adaptive"):
        question = str(question).strip()
        if not question or len(question) > 12000:
            raise ValueError("研究问题不能为空，且最多 12000 字符")
        if mode not in ("adaptive", "rag", "window", "summary"):
            raise ValueError("未知记忆策略")
        source_ids = list(dict.fromkeys(source_ids))
        if not source_ids:
            raise ValueError("请至少选择一份资料")
        for sid in source_ids:
            if self.source(sid)["status"] != "active":
                raise ValueError("选择的资料已删除")
        task_id = "run_" + uuid.uuid4().hex[:12]
        with self.connect() as conn:
            now = time.time()
            conn.execute("INSERT INTO lab_tasks(id,question,source_ids,mode,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                         (task_id, question, encode(source_ids), mode, "queued", now, now))
        return self.task(task_id)

    def task(self, task_id):
        with self.connect() as conn:
            row = conn.execute("SELECT * FROM lab_tasks WHERE id=?", (task_id,)).fetchone()
            if not row:
                raise KeyError("任务不存在")
            result = dict(row)
            for key in ("source_ids", "report", "metrics"):
                result[key] = json.loads(result[key])
            result["claims"] = [{**dict(r), "evidence": json.loads(r["evidence"])} for r in conn.execute(
                "SELECT * FROM lab_claims WHERE task_id=?", (task_id,))]
            return result

    def tasks(self):
        with self.connect() as conn:
            return [dict(r) for r in conn.execute(
                "SELECT id,question,status,mode,stale,created_at,updated_at,error FROM lab_tasks ORDER BY created_at DESC LIMIT 100")]

    def update_task(self, task_id, **values):
        allowed = {"status", "stale", "report", "metrics", "error"}
        if not values or set(values) - allowed:
            raise ValueError("未知任务字段")
        fields = {k: encode(v) if k in ("report", "metrics") else v for k, v in values.items()}
        fields["updated_at"] = time.time()
        with self.connect() as conn:
            conn.execute("UPDATE lab_tasks SET " + ",".join(k + "=?" for k in fields) + " WHERE id=?",
                         [*fields.values(), task_id])

    def request_cancel(self, task_id):
        # A worker can commit completion while still present in service.active.
        # Check-and-write in one transaction so cancellation never undoes it.
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            conn.execute("UPDATE lab_tasks SET status='cancelling',updated_at=? "
                         "WHERE id=? AND status IN ('queued','running','cancelling')", (time.time(), task_id))
            row = conn.execute("SELECT status FROM lab_tasks WHERE id=?", (task_id,)).fetchone()
            if not row:
                raise KeyError("任务不存在")
            return row["status"]

    def fail_active_task(self, task_id, error):
        with self.connect() as conn:
            conn.execute("UPDATE lab_tasks SET status='failed',error=?,updated_at=? "
                         "WHERE id=? AND status IN ('queued','running','cancelling')", (error, time.time(), task_id))

    def finish_task(self, task_id, versions, status, error, metrics, report=None):
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            stale = False
            checked_versions = dict(versions)
            if report is None:
                previous = conn.execute("SELECT report FROM lab_tasks WHERE id=?", (task_id,)).fetchone()
                checked_versions.update(json.loads(previous["report"]).get("source_versions", {}))
            for sid, version in checked_versions.items():
                row = conn.execute("SELECT version,status FROM lab_sources WHERE id=?", (sid,)).fetchone()
                stale = stale or not row or row["version"] != version or row["status"] != "active"
            if stale and status == "done":
                status = "partial"
            conn.execute("UPDATE lab_tasks SET status=?,error=?,metrics=?,stale=?,updated_at=? WHERE id=?",
                         (status, error, encode(metrics), int(bool(stale)), time.time(), task_id))
            if report is not None:
                conn.execute("UPDATE lab_tasks SET report=? WHERE id=?", (encode(report), task_id))
            for claim in conn.execute("SELECT id,evidence FROM lab_claims WHERE task_id=?", (task_id,)).fetchall():
                for evidence in json.loads(claim["evidence"]):
                    row = conn.execute("SELECT version,status FROM lab_sources WHERE id=?", (evidence["source_id"],)).fetchone()
                    if not row or row["version"] != evidence["version"] or row["status"] != "active":
                        conn.execute("UPDATE lab_claims SET verdict='stale',reason=? WHERE id=?",
                                     ("资料在执行期间变化，请重新核查", claim["id"]))
                        break
            self._event(conn, task_id, "finished", {"status": status, "error": error, "metrics": metrics, "stale": bool(stale)})

    def _event(self, conn, task_id, kind, payload):
        conn.execute("INSERT INTO lab_events(task_id,kind,payload,created_at) VALUES(?,?,?,?)",
                     (task_id, kind, encode(payload), time.time()))

    def event(self, task_id, kind, **payload):
        with self.connect() as conn:
            self._event(conn, task_id, kind, payload)

    def events(self, task_id, after=0):
        with self.connect() as conn:
            return [{**dict(r), "payload": json.loads(r["payload"])} for r in conn.execute(
                "SELECT * FROM lab_events WHERE task_id=? AND id>? ORDER BY id LIMIT 500", (task_id, after))]

    def save_output(self, task_id, node_id, tool_name, content):
        ref = "out_" + uuid.uuid4().hex[:16]
        with self.connect() as conn:
            conn.execute("INSERT INTO lab_outputs VALUES(?,?,?,?,?,?)",
                         (ref, task_id, node_id, tool_name, content, time.time()))
        return ref

    def read_output(self, task_id, ref):
        with self.connect() as conn:
            row = conn.execute("SELECT content FROM lab_outputs WHERE id=? AND task_id=?", (ref, task_id)).fetchone()
            if not row:
                raise KeyError("归档结果不存在或不属于当前任务")
            return row["content"]

    def track_sources(self, task_id, node_id, sources):
        with self.connect() as conn:
            for item in sources:
                conn.execute("INSERT OR REPLACE INTO lab_node_sources VALUES(?,?,?,?)",
                             (task_id, node_id, item["source_id"], item["version"]))

    def changed_nodes(self, task_id):
        with self.connect() as conn:
            return {r["node_id"] for r in conn.execute(
                "SELECT n.node_id FROM lab_node_sources n JOIN lab_sources s ON n.source_id=s.id "
                "WHERE n.task_id=? AND (n.version!=s.version OR s.status!='active')", (task_id,))}

    def save_claims(self, task_id, claims):
        with self.connect() as conn:
            conn.execute("DELETE FROM lab_claims WHERE task_id=?", (task_id,))
            for item in claims:
                conn.execute("INSERT INTO lab_claims VALUES(?,?,?,?,?,?)",
                             (item["id"], task_id, item["text"], encode(item["evidence"]), item["verdict"], item["reason"]))

    def recover_interrupted(self):
        with self.connect() as conn:
            rows = conn.execute("SELECT id FROM lab_tasks WHERE status IN ('queued','running','cancelling')").fetchall()
            for row in rows:
                conn.execute("UPDATE lab_tasks SET status='interrupted',error=? WHERE id=?",
                             ("服务重启，点击继续以从节点检查点恢复", row["id"]))
