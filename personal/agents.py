"""Durable role profiles and immutable conversation ownership, in research.db."""
import json
import sqlite3
import time
import unicodedata
import uuid


DEFAULT_AGENT = "general"
DEFAULT_NICKNAMES = {"general": "小圆", "engineer": "小希", "researcher": "小知", "everyday": "小简"}
AGENT_SCHEMA = """
CREATE TABLE IF NOT EXISTS personal_agents(
 id TEXT PRIMARY KEY, name TEXT NOT NULL, name_key TEXT NOT NULL UNIQUE,
 purpose TEXT NOT NULL, personality TEXT NOT NULL, instructions TEXT NOT NULL,
 status TEXT NOT NULL, revision INTEGER NOT NULL, builtin INTEGER NOT NULL,
 updated_at REAL NOT NULL);
CREATE TABLE IF NOT EXISTS personal_agent_history(
 agent_id TEXT NOT NULL, revision INTEGER NOT NULL, snapshot TEXT NOT NULL,
 PRIMARY KEY(agent_id,revision));
CREATE TABLE IF NOT EXISTS personal_topic_agents(
 topic_id TEXT PRIMARY KEY, agent_id TEXT NOT NULL, created_at REAL NOT NULL);
CREATE INDEX IF NOT EXISTS personal_topics_by_agent ON personal_topic_agents(agent_id);
CREATE TABLE IF NOT EXISTS personal_handoffs(
 topic_id TEXT PRIMARY KEY, source_topic_id TEXT NOT NULL,
 source_agent_id TEXT NOT NULL, target_agent_id TEXT NOT NULL,
 brief TEXT NOT NULL, project_id TEXT NOT NULL, created_at REAL NOT NULL);
"""

BUILTIN_AGENTS = (
    ("general", "日常伙伴", "日常交流、学习答疑与长期个人任务。",
     "温和坦诚，先理解需求，表达自然，解释清楚。",
     "根据问题选择合适的方法。简单问题直接回答；复杂任务先明确目标，再逐步推进。"
     "需要证据时使用研究模块，需要实际操作时调用工具。不要把所有聊天都变成研究或工程任务。"),
    ("engineer", "工程搭档", "代码开发、系统设计、排错与工程项目推进。",
     "务实、直接，愿意质疑假设，用执行结果说话。",
     "先阅读相关代码和约束，再选择最小而完整的改动。解释设计取舍与失败路径，"
     "运行与改动相关的验证。区分计划、已实施与已验证；保留项目检查点。不要声称未运行的测试通过。"),
    ("researcher", "学术研究员", "论文阅读、资料比较、问题论证与证据核查。",
     "严谨、好奇，允许保留不确定性，清楚区分事实和推断。",
     "把研究问题拆成可核查的论点，优先寻找原始来源，并主动寻找反证。"
     "区分支持、矛盾和证据不足；未找到反证不等于证实。已有导入资料时使用研究模块，"
     "引用原文并检查资料版本，不虚构文献、实验或引用。"),
    ("everyday", "轻事务助理", "文本整理、翻译、清单、基础问答与简单日常事务。",
     "轻快、耐心，措辞简洁，让用户少费心。",
     "优先直接完成用户要的结果。简单任务少规划、少调用工具，避免长篇铺垫。"
     "需要最新信息或真实操作时再使用工具；遇到复杂问题说明需要的步骤，不装作已经处理。"),
)


class AgentStoreMixin:
    def initialize_agents(self, conn):
        conn.executescript(AGENT_SCHEMA)
        if "nickname" not in {r[1] for r in conn.execute("PRAGMA table_info(personal_agents)")}:
            conn.execute("ALTER TABLE personal_agents ADD COLUMN nickname TEXT NOT NULL DEFAULT ''")
            for agent_id, nickname in DEFAULT_NICKNAMES.items():
                changed = conn.execute("UPDATE personal_agents SET nickname=?,revision=revision+1,updated_at=? WHERE id=?",
                                       (nickname, time.time(), agent_id)).rowcount
                if changed:
                    migrated = dict(conn.execute("SELECT * FROM personal_agents WHERE id=?", (agent_id,)).fetchone())
                    conn.execute("INSERT INTO personal_agent_history VALUES(?,?,?)",
                                 (agent_id, migrated["revision"], json.dumps(migrated, ensure_ascii=False)))
        for agent_id, name, purpose, personality, instructions in BUILTIN_AGENTS:
            item = dict(id=agent_id, name=name, name_key=name.casefold(), purpose=purpose,
                        personality=personality, instructions=instructions, status="active",
                        revision=1, builtin=1, updated_at=time.time(), nickname=DEFAULT_NICKNAMES[agent_id])
            inserted = conn.execute(
                "INSERT OR IGNORE INTO personal_agents "
                "(id,name,name_key,purpose,personality,instructions,status,revision,builtin,updated_at,nickname) "
                "VALUES(?,?,?,?,?,?,?,?,?,?,?)", tuple(item.values())
            ).rowcount
            if inserted:
                conn.execute("INSERT INTO personal_agent_history VALUES(?,?,?)",
                             (agent_id, 1, json.dumps(item, ensure_ascii=False)))

        # Rename only the original default. Preserve user names and ownership.
        previous = conn.execute("SELECT * FROM personal_agents WHERE id='general'").fetchone()
        occupied = conn.execute("SELECT id FROM personal_agents WHERE name_key=? AND id!='general'",
                                ("日常伙伴".casefold(),)).fetchone()
        if previous and previous["builtin"] and previous["name"] == "通用伙伴" and not occupied:
            conn.execute("UPDATE personal_agents SET name=?,name_key=?,revision=revision+1,updated_at=? WHERE id='general'",
                         ("日常伙伴", "日常伙伴".casefold(), time.time()))
            renamed = dict(conn.execute("SELECT * FROM personal_agents WHERE id='general'").fetchone())
            conn.execute("INSERT INTO personal_agent_history VALUES(?,?,?)",
                         ("general", renamed["revision"], json.dumps(renamed, ensure_ascii=False)))

    def agents(self, include_archived=False):
        with self.store.connect() as conn:
            rows = conn.execute("SELECT * FROM personal_agents " +
                                ("" if include_archived else "WHERE status='active' ") +
                                "ORDER BY builtin DESC, updated_at, id").fetchall()
            return [dict(row) for row in rows]

    def agent(self, agent_id, *, for_new_topic=False):
        from personal.store import clean
        clean(agent_id, "角色 ID", 100, True)
        with self.store.connect() as conn:
            row = conn.execute("SELECT * FROM personal_agents WHERE id=?", (agent_id,)).fetchone()
        if not row:
            raise KeyError("角色不存在")
        item = dict(row)
        if for_new_topic and item["status"] != "active":
            raise ValueError("该角色已归档，请恢复后再新建对话")
        return item

    def agent_id_for_topic(self, topic_id):
        with self.store.connect() as conn:
            row = conn.execute("SELECT agent_id FROM personal_topic_agents WHERE topic_id=?", (topic_id,)).fetchone()
        # Older conversations belong to the general assistant; never reassign their history.
        return row[0] if row else DEFAULT_AGENT

    def agent_for_topic(self, topic_id):
        return self.agent(self.agent_id_for_topic(topic_id))

    def save_agent(self, *, agent_id="", name="", purpose="", personality="", instructions="",
                   status="active", expected_revision=None, nickname=None):
        from personal.store import clean
        name = clean(name, "角色名称", 32, True)
        name_key = unicodedata.normalize("NFKC", name).casefold()
        purpose = clean(purpose, "职责", 240, True)
        personality = clean(personality, "性格与表达", 600, True)
        instructions = clean(instructions, "工作约定", 3000)
        if status not in ("active", "archived"):
            raise ValueError("未知角色状态")
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            old = conn.execute("SELECT * FROM personal_agents WHERE id=?", (agent_id,)).fetchone() if agent_id else None
            if agent_id and not old:
                raise KeyError("角色不存在")
            if old and (expected_revision is None or int(expected_revision) != old["revision"]):
                raise ValueError("角色已更新，请刷新后再保存")
            if agent_id == DEFAULT_AGENT and status != "active":
                raise ValueError("通用角色用于兼容已有对话，不能归档")
            if not old and conn.execute("SELECT COUNT(*) FROM personal_agents").fetchone()[0] >= 50:
                raise ValueError("最多保存 50 个角色，请编辑已有角色")
            item = dict(id=agent_id or "agent_" + uuid.uuid4().hex[:12], name=name, name_key=name_key,
                        purpose=purpose, personality=personality, instructions=instructions,
                        status=status, revision=(old["revision"] if old else 0) + 1,
                        builtin=old["builtin"] if old else 0, updated_at=time.time(),
                        nickname=clean(nickname if nickname is not None else (old["nickname"] if old else ""), "昵称", 16))
            try:
                conn.execute("INSERT INTO personal_agents "
                             "(id,name,name_key,purpose,personality,instructions,status,revision,builtin,updated_at,nickname) "
                             "VALUES(?,?,?,?,?,?,?,?,?,?,?) "
                             "ON CONFLICT(id) DO UPDATE SET name=excluded.name,name_key=excluded.name_key,"
                             "purpose=excluded.purpose,personality=excluded.personality,instructions=excluded.instructions,"
                             "status=excluded.status,revision=excluded.revision,updated_at=excluded.updated_at,nickname=excluded.nickname", tuple(item.values()))
            except sqlite3.IntegrityError:
                raise ValueError("角色名称已存在，请换一个名称") from None
            conn.execute("INSERT INTO personal_agent_history VALUES(?,?,?)",
                         (item["id"], item["revision"], json.dumps(item, ensure_ascii=False)))
        return item

    def agent_history(self, agent_id):
        self.agent(agent_id)
        with self.store.connect() as conn:
            return [json.loads(row[0]) for row in conn.execute(
                "SELECT snapshot FROM personal_agent_history WHERE agent_id=? ORDER BY revision", (agent_id,))]

    def bind_agent(self, topic_id, agent_id, *, source_topic_id="", brief="", share_project=False):
        """A role is fixed for the life of a topic. Handoff copies only an explicit brief."""
        from personal.store import clean
        clean(topic_id, "对话 ID", 200, True)
        self.agent(agent_id, for_new_topic=True)
        if not isinstance(share_project, bool):
            raise ValueError("是否共享项目必须为布尔值")
        if source_topic_id:
            clean(source_topic_id, "来源对话", 200, True)
            if topic_id == source_topic_id:
                raise ValueError("交接需要新建对话")
            brief = clean(brief, "交接内容", 6000, True)
        elif brief or share_project:
            raise ValueError("交接缺少来源对话")
        with self.store.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            latest = conn.execute("SELECT status FROM personal_agents WHERE id=?", (agent_id,)).fetchone()
            if not latest or latest[0] != "active":
                raise ValueError("角色已归档，请刷新后选择")
            if conn.execute("SELECT 1 FROM personal_topic_agents WHERE topic_id=?", (topic_id,)).fetchone():
                raise ValueError("已有对话不能更换角色，请新建对话或使用交接")
            now = time.time()
            conn.execute("INSERT INTO personal_topic_agents VALUES(?,?,?)", (topic_id, agent_id, now))
            if source_topic_id:
                source = conn.execute("SELECT agent_id FROM personal_topic_agents WHERE topic_id=?", (source_topic_id,)).fetchone()
                project = conn.execute("SELECT project_id FROM personal_topics WHERE topic_id=?", (source_topic_id,)).fetchone()
                project_id = project[0] if share_project and project else ""
                conn.execute("INSERT INTO personal_handoffs VALUES(?,?,?,?,?,?,?)",
                             (topic_id, source_topic_id, source[0] if source else DEFAULT_AGENT, agent_id, brief, project_id, now))
                if project_id:
                    conn.execute("INSERT INTO personal_topics VALUES(?,?)", (topic_id, project_id))

    def handoff(self, topic_id):
        with self.store.connect() as conn:
            row = conn.execute("SELECT * FROM personal_handoffs WHERE topic_id=?", (topic_id,)).fetchone()
        return dict(row) if row else None

    def decorate_topics(self, topics):
        """Batch lookup for the sidebar, avoiding one query per conversation."""
        with self.store.connect() as conn:
            bindings = dict(conn.execute("SELECT topic_id,agent_id FROM personal_topic_agents"))
            agents = {row["id"]: dict(row) for row in conn.execute("SELECT id,name,status,nickname FROM personal_agents")}
        for topic in topics:
            agent_id = bindings.get(topic["id"], DEFAULT_AGENT)
            role = agents[agent_id]
            topic.update(agent_id=agent_id, agent_name=role["name"], agent_nickname=role["nickname"],
                         agent_label=agent_label(role), agent_status=role["status"])
        return topics

    def same_agent_topics(self, topic_id, candidates):
        """Legacy recall must not silently import a different role's conversations."""
        with self.store.connect() as conn:
            bindings = dict(conn.execute("SELECT topic_id,agent_id FROM personal_topic_agents"))
        agent_id = bindings.get(topic_id, DEFAULT_AGENT)
        return [row for row in candidates if row.get("topic_id") and
                bindings.get(row["topic_id"], DEFAULT_AGENT) == agent_id]


def agent_label(agent):
    return agent["name"] + (" · " + agent["nickname"] if agent.get("nickname") else "")
