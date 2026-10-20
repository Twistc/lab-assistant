"""Explicit, versioned preferences and cross-conversation project checkpoints."""
import json
import time
import unicodedata
import uuid

from personal.agents import AgentStoreMixin
from personal.memory_decisions import MemoryDecisionMixin


SCHEMA = """
CREATE TABLE IF NOT EXISTS personal_projects(
 id TEXT PRIMARY KEY, title TEXT NOT NULL, goal TEXT NOT NULL,
 phase TEXT NOT NULL DEFAULT '', next_step TEXT NOT NULL DEFAULT '',
 status TEXT NOT NULL DEFAULT 'active', revision INTEGER NOT NULL DEFAULT 1,
 updated_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS personal_topics(
 topic_id TEXT PRIMARY KEY, project_id TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS personal_memories(
 id TEXT PRIMARY KEY, scope TEXT NOT NULL, key TEXT NOT NULL, kind TEXT NOT NULL,
 content TEXT NOT NULL, version INTEGER NOT NULL, status TEXT NOT NULL,
 topic_id TEXT NOT NULL, evidence TEXT NOT NULL, updated_at REAL NOT NULL,
 UNIQUE(scope,key));
CREATE TABLE IF NOT EXISTS personal_memory_history(
 memory_id TEXT NOT NULL, version INTEGER NOT NULL, snapshot TEXT NOT NULL,
 PRIMARY KEY(memory_id,version));
CREATE TABLE IF NOT EXISTS personal_project_history(
 project_id TEXT NOT NULL, revision INTEGER NOT NULL, snapshot TEXT NOT NULL,
 PRIMARY KEY(project_id,revision));
CREATE TABLE IF NOT EXISTS personal_research_links(
 task_id TEXT PRIMARY KEY, topic_id TEXT NOT NULL, project_id TEXT NOT NULL DEFAULT '');
CREATE INDEX IF NOT EXISTS personal_research_topics ON personal_research_links(topic_id);
CREATE INDEX IF NOT EXISTS personal_research_projects ON personal_research_links(project_id);
CREATE INDEX IF NOT EXISTS personal_outputs_topic ON lab_outputs(task_id,created_at);
"""


def clean(value, name, limit, required=False):
    if not isinstance(value, str):
        raise ValueError(name + "必须为文本")
    value = value.strip()
    if (required and not value) or len(value) > limit:
        raise ValueError(f"{name}不能为空且最多 {limit} 字符" if required else f"{name}最多 {limit} 字符")
    return value


class PersonalStore(AgentStoreMixin, MemoryDecisionMixin):
    def __init__(self, store):
        self.store = store
        with store.connect() as conn:
            conn.executescript(SCHEMA)
            self.initialize_agents(conn)
            self.initialize_memory_decisions(conn)

    def projects(self):
        with self.store.connect() as conn:
            return [dict(r) for r in conn.execute("SELECT * FROM personal_projects ORDER BY updated_at DESC LIMIT 100")]

    def project(self, project_id):
        with self.store.connect() as conn:
            row = conn.execute("SELECT * FROM personal_projects WHERE id=?", (project_id,)).fetchone()
            if not row:
                raise KeyError("项目不存在")
            return dict(row)

    def current_project(self, topic_id):
        with self.store.connect() as conn:
            row = conn.execute("SELECT p.* FROM personal_projects p JOIN personal_topics t ON p.id=t.project_id WHERE t.topic_id=?",
                               (topic_id,)).fetchone()
            return dict(row) if row else None

    def attach(self, topic_id, project_id):
        clean(topic_id, "对话 ID", 200, True)
        if project_id:
            self.project(project_id)
        with self.store.connect() as conn:
            if project_id:
                conn.execute("INSERT OR REPLACE INTO personal_topics VALUES(?,?)", (topic_id, project_id))
            else:
                conn.execute("DELETE FROM personal_topics WHERE topic_id=?", (topic_id,))
        return self.current_project(topic_id)

    def save_project(self, topic_id, title=None, goal=None, phase=None, next_step=None, status=None, expected_revision=None):
        current = self.current_project(topic_id)
        if current is None:
            current = {"id": "project_" + uuid.uuid4().hex[:12], "title": "", "goal": "", "phase": "",
                       "next_step": "", "status": "active", "revision": 0}
        values = dict(current)
        for field, value, limit in (("title", title, 160), ("goal", goal, 2000), ("phase", phase, 500), ("next_step", next_step, 1200)):
            if value is not None:
                values[field] = clean(value, field, limit, field in ("title", "goal"))
        if not values["title"] or not values["goal"]:
            raise ValueError("新建项目需要名称和目标")
        if status is not None:
            if status not in ("active", "paused", "done"):
                raise ValueError("未知项目状态")
            values["status"] = status
        if expected_revision is not None and int(expected_revision) != current["revision"]:
            raise ValueError("项目已更新，请刷新后再保存")
        values.update(revision=current["revision"] + 1, updated_at=time.time())
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            binding = conn.execute("SELECT project_id FROM personal_topics WHERE topic_id=?", (topic_id,)).fetchone()
            if (binding["project_id"] if binding else None) != (current["id"] if current["revision"] else None):
                raise ValueError("对话关联已改变，请刷新后再保存")
            latest = conn.execute("SELECT revision FROM personal_projects WHERE id=?", (values["id"],)).fetchone()
            if latest and latest["revision"] != current["revision"]:
                raise ValueError("项目已更新，请刷新后再保存")
            conn.execute("INSERT OR REPLACE INTO personal_projects VALUES(?,?,?,?,?,?,?,?)",
                         tuple(values[k] for k in ("id", "title", "goal", "phase", "next_step", "status", "revision", "updated_at")))
            conn.execute("INSERT OR REPLACE INTO personal_topics VALUES(?,?)", (topic_id, values["id"]))
            conn.execute("INSERT INTO personal_project_history VALUES(?,?,?)",
                         (values["id"], values["revision"], json.dumps(values, ensure_ascii=False)))
        return values

    def scope(self, topic_id, scope):
        if scope == "global":
            return "global"
        if scope == "agent":
            return "agent:" + self.agent_id_for_topic(topic_id)
        if scope != "project":
            raise ValueError("scope 只能为 global、agent 或 project")
        project = self.current_project(topic_id)
        if not project:
            raise ValueError("请先关联项目，才能保存项目记忆")
        return project["id"]

    def memories(self, topic_id, include_deleted=False):
        project = self.current_project(topic_id)
        with self.store.connect() as conn:
            return [dict(r) for r in conn.execute(
                "SELECT * FROM personal_memories WHERE scope IN (?,?,?) " + ("" if include_deleted else "AND status='active' ") +
                "ORDER BY updated_at DESC", ("global", "agent:" + self.agent_id_for_topic(topic_id),
                                             project["id"] if project else ""))]

    def put_memory(self, topic_id, key, content, kind="preference", scope="agent", evidence="", expected_version=None):
        scope_id = self.scope(topic_id, scope)
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            return self._put_memory(conn, topic_id, key, content, kind, scope_id, evidence, expected_version)

    def _put_memory(self, conn, topic_id, key, content, kind, scope_id, evidence, expected_version=None):
        """Caller owns the transaction, also used by durable scope decisions."""
        key = unicodedata.normalize("NFKC", clean(key, "记忆键", 80, True)).casefold()
        content = clean(content, "记忆内容", 1200, True)
        evidence = clean(evidence, "保存依据", 2000, True)
        if kind not in ("preference", "constraint", "fact"):
            raise ValueError("未知记忆类型")
        previous = conn.execute("SELECT * FROM personal_memories WHERE scope=? AND key=?", (scope_id, key)).fetchone()
        version = previous["version"] if previous else 0
        if expected_version is not None and int(expected_version) != version:
            raise ValueError("记忆已更新，请刷新后再保存")
        if not previous and conn.execute("SELECT COUNT(*) FROM personal_memories WHERE scope=?", (scope_id,)).fetchone()[0] >= 200:
            raise ValueError("当前范围最多保存 200 个记忆键，请复用已有键")
        item = dict(id=previous["id"] if previous else "mem_" + uuid.uuid4().hex[:12], scope=scope_id, key=key, kind=kind,
                    content=content, version=version + 1, status="active", topic_id=topic_id, evidence=evidence, updated_at=time.time())
        conn.execute("INSERT OR REPLACE INTO personal_memories VALUES(?,?,?,?,?,?,?,?,?,?)", tuple(item.values()))
        conn.execute("INSERT INTO personal_memory_history VALUES(?,?,?)",
                     (item["id"], item["version"], json.dumps(item, ensure_ascii=False)))
        return item

    def _owned_memory(self, topic_id, memory_id):
        item = next((r for r in self.memories(topic_id, True) if r["id"] == memory_id), None)
        if not item:
            raise KeyError("记忆不存在或不属于当前角色/项目")
        return item

    def forget(self, topic_id, memory_id, expected_version=None):
        item = self._owned_memory(topic_id, memory_id)
        if expected_version is not None and int(expected_version) != item["version"]:
            raise ValueError("记忆已更新，请刷新后再删除")
        item.update(status="deleted", version=item["version"] + 1, updated_at=time.time())
        with self.store.connect() as conn:
            changed = conn.execute("UPDATE personal_memories SET status='deleted',version=?,updated_at=? WHERE id=? AND version=?",
                                   (item["version"], item["updated_at"], memory_id, item["version"] - 1)).rowcount
            if not changed:
                raise ValueError("记忆已更新，请刷新后再删除")
            conn.execute("INSERT INTO personal_memory_history VALUES(?,?,?)", (memory_id, item["version"], json.dumps(item, ensure_ascii=False)))
        return {"id": memory_id, "deleted": True, "version": item["version"]}

    def memory_history(self, topic_id, memory_id):
        self._owned_memory(topic_id, memory_id)
        with self.store.connect() as conn:
            return [json.loads(r[0]) for r in conn.execute("SELECT snapshot FROM personal_memory_history WHERE memory_id=? ORDER BY version", (memory_id,))]

    def link_research(self, topic_id, task_id):
        self.store.task(task_id)
        project = self.current_project(topic_id)
        with self.store.connect() as conn:
            conn.execute("INSERT INTO personal_research_links VALUES(?,?,?)", (task_id, topic_id, project["id"] if project else ""))

    def research_tasks(self, topic_id):
        project = self.current_project(topic_id)
        with self.store.connect() as conn:
            return [dict(r) for r in conn.execute(
                "SELECT t.id,t.question,t.status,t.stale,t.error,t.updated_at,l.topic_id,l.project_id "
                "FROM lab_tasks t JOIN personal_research_links l ON t.id=l.task_id "
                "WHERE l.topic_id=? OR (l.project_id!='' AND l.project_id=?) ORDER BY t.created_at DESC LIMIT 30",
                (topic_id, project["id"] if project else ""))]

    def require_research(self, topic_id, task_id):
        project = self.current_project(topic_id)
        with self.store.connect() as conn:
            row = conn.execute("SELECT 1 FROM personal_research_links WHERE task_id=? AND "
                               "(topic_id=? OR (project_id!='' AND project_id=?))",
                               (task_id, topic_id, project["id"] if project else "")).fetchone()
        if not row:
            raise KeyError("研究任务未关联当前对话或项目")
        return self.store.task(task_id)

    def recent_outputs(self, topic_id):
        with self.store.connect() as conn:
            return [dict(r) for r in conn.execute("SELECT id,tool_name,LENGTH(content) AS chars FROM lab_outputs "
                                                  "WHERE task_id=? ORDER BY created_at DESC LIMIT 8", ("chat:" + topic_id,))]

    def state(self, topic_id):
        from personal.context import context_payload
        memories = self.memories(topic_id)
        context = context_payload(self, topic_id, memories=memories)
        return {"agent": self.agent_for_topic(topic_id), "handoff": self.handoff(topic_id),
                "project": self.current_project(topic_id), "projects": self.projects(), "memories": memories,
                "context_preview": context, "research": self.research_tasks(topic_id), "outputs": self.recent_outputs(topic_id)}


def get_personal(store=None):
    if store is None:
        from research.engine import get_service
        store = get_service().store
    return PersonalStore(store)
