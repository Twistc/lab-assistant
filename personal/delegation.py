"""Durable one-level delegation with a transactional completion outbox.

No HTTP connection is held by the parent. The child runs in its own normal topic.
Terminal state + result precede delivery. Delivery and the message insert commit
together in chat.db; a topic admission lock keeps it outside a live parent turn.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
import json
import sqlite3
import threading
import time
import uuid

from personal.agents import agent_label
from personal.store import clean


TERMINAL = ("succeeded", "partial", "failed", "cancelled", "interrupted")
ACTIVE = ("queued", "preparing", "running", "cancelling")
SCHEMA = """
CREATE TABLE IF NOT EXISTS agent_delegations(
 id TEXT PRIMARY KEY, parent_topic_id TEXT NOT NULL, child_topic_id TEXT NOT NULL DEFAULT '',
 target_agent_id TEXT NOT NULL, target_label TEXT NOT NULL, title TEXT NOT NULL, brief TEXT NOT NULL,
 share_project INTEGER NOT NULL DEFAULT 0, project_id TEXT NOT NULL DEFAULT '',
 state TEXT NOT NULL, fingerprint TEXT NOT NULL, result TEXT NOT NULL DEFAULT '',
 error TEXT NOT NULL DEFAULT '', delivered_message_id INTEGER,
 created_at REAL NOT NULL, updated_at REAL NOT NULL,
 UNIQUE(parent_topic_id,fingerprint));
CREATE INDEX IF NOT EXISTS delegation_parent ON agent_delegations(parent_topic_id,created_at);
CREATE INDEX IF NOT EXISTS delegation_state ON agent_delegations(state,updated_at);
"""

_service = None


def get_delegations():
    if _service is None:
        raise ValueError("后台协作服务尚未启动")
    return _service


def context_tasks(topic_id):
    if _service is None:
        return []
    return [{k: r[k] for k in ("id", "title", "target_label", "state", "child_topic_id", "error")}
            for r in _service.list(topic_id)[:8]]


class DelegationService:
    def __init__(self, db, personal, create_child, run_child, cancel_child,
                 topic_lock, topic_busy, *, workers=2):
        self.db, self.personal = db, personal
        self.create_child, self.run_child, self.cancel_child = create_child, run_child, cancel_child
        self.topic_lock, self.topic_busy = topic_lock, topic_busy
        self.workers = workers
        self.pool = ThreadPoolExecutor(max_workers=workers, thread_name_prefix="role-task")
        self.futures = {}
        self.stop_event = threading.Event()
        self.wake = threading.Event()
        self.thread = None
        with self.connect() as conn:
            conn.executescript(SCHEMA)

    @contextmanager
    def connect(self):
        conn = sqlite3.connect(self.db.path, timeout=30)
        conn.row_factory = sqlite3.Row
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    def get(self, task_id, topic_id=None):
        with self.connect() as conn:
            row = conn.execute("SELECT * FROM agent_delegations WHERE id=?", (task_id,)).fetchone()
        if not row or (topic_id and topic_id not in (row["parent_topic_id"], row["child_topic_id"])):
            raise KeyError("任务不存在或不属于当前对话")
        return dict(row)

    def list(self, topic_id):
        with self.connect() as conn:
            return [dict(r) for r in conn.execute(
                "SELECT * FROM agent_delegations WHERE parent_topic_id=? OR child_topic_id=? "
                "ORDER BY CASE WHEN state IN ('offered','queued','preparing','running','cancelling') THEN 0 ELSE 1 END, created_at DESC LIMIT 30",
                (topic_id, topic_id))]

    def offer(self, topic_id, target_agent_id, title, brief, request_id):
        if self.personal.agent_id_for_topic(topic_id) != "general":
            raise ValueError("只有主助手可以发起后台派工")
        if not self.db.get_topic(topic_id):
            raise ValueError("来源对话不存在")
        with self.connect() as conn:
            if conn.execute("SELECT 1 FROM agent_delegations WHERE child_topic_id=?", (topic_id,)).fetchone():
                raise ValueError("子任务不能继续派工")
        agent = self.personal.agent(target_agent_id, for_new_topic=True)
        if target_agent_id == "general":
            raise ValueError("请选择一个专职伙伴")
        title, brief = clean(title, "任务名称", 120, True), clean(brief, "交接说明", 6000, True)
        fingerprint = hashlib.sha256(json.dumps([request_id, target_agent_id, title, brief], ensure_ascii=False).encode()).hexdigest()
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            prior = conn.execute("SELECT * FROM agent_delegations WHERE parent_topic_id=? AND fingerprint=?", (topic_id, fingerprint)).fetchone()
            if prior:
                return dict(prior)
            if conn.execute("SELECT COUNT(*) FROM agent_delegations WHERE parent_topic_id=? AND state IN ('offered','queued','preparing','running','cancelling')", (topic_id,)).fetchone()[0] >= 8:
                raise ValueError("请先处理已有任务；每个主对话最多 8 个待确认或进行中的任务")
            task_id, now = "delegate_" + uuid.uuid4().hex, time.time()
            project = self.personal.current_project(topic_id)
            conn.execute("INSERT INTO agent_delegations(id,parent_topic_id,target_agent_id,target_label,title,brief,project_id,state,fingerprint,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                         (task_id, topic_id, target_agent_id, agent_label(agent), title, brief,
                          project["id"] if project else "", "offered", fingerprint, now, now))
        return self.get(task_id)

    def decide(self, topic_id, task_id, choice, *, brief=None, share_project=False):
        if choice not in ("delegate", "here", "dismiss") or not isinstance(share_project, bool):
            raise ValueError("无效的协作选择")
        item = self.get(task_id, topic_id)
        if topic_id != item["parent_topic_id"]:
            raise ValueError("请回到发起任务的主对话确认")
        next_state = {"delegate": "queued", "here": "local", "dismiss": "declined"}[choice]
        if choice == "delegate":
            self.personal.agent(item["target_agent_id"], for_new_topic=True)
            if share_project:
                project = self.personal.current_project(topic_id)
                if not project or project["id"] != item["project_id"]:
                    raise ValueError("关联项目已改变，请重新发起任务建议")
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            current = conn.execute("SELECT * FROM agent_delegations WHERE id=?", (task_id,)).fetchone()
            if current["state"] != "offered":
                if current["state"] == next_state or (choice == "delegate" and current["state"] in (*ACTIVE, *TERMINAL)):
                    return dict(current)
                raise ValueError("此任务已作出其他选择，请刷新")
            if choice == "delegate" and conn.execute("SELECT COUNT(*) FROM agent_delegations WHERE state IN ('queued','preparing','running','cancelling')").fetchone()[0] >= 16:
                raise ValueError("后台队列已满，请稍后重试")
            conn.execute("UPDATE agent_delegations SET state=?,brief=?,share_project=?,updated_at=? WHERE id=?",
                         (next_state, clean(brief if brief is not None else item["brief"], "交接说明", 6000, True),
                          int(share_project), time.time(), task_id))
        self.wake.set()
        return self.get(task_id)

    def cancel(self, topic_id, task_id):
        item = self.get(task_id, topic_id)
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            current = conn.execute("SELECT * FROM agent_delegations WHERE id=?", (task_id,)).fetchone()
            if current["state"] in ("offered", "queued"):
                state = "cancelled"
            elif current["state"] in ("preparing", "running", "cancelling"):
                state = "cancelling"
            else:
                return dict(current)
            conn.execute("UPDATE agent_delegations SET state=?,updated_at=? WHERE id=?", (state, time.time(), task_id))
        if item["child_topic_id"]:
            self.cancel_child(item["child_topic_id"])
        self.wake.set()
        return self.get(task_id)

    def recover(self):
        """Never repeat a possibly side-effecting run after a crash."""
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            for row in conn.execute("SELECT * FROM agent_delegations WHERE state IN ('preparing','running','cancelling')").fetchall():
                saved = conn.execute("SELECT response FROM chat_requests WHERE topic_id=? AND request_id=? AND state='done'", (row["child_topic_id"], "delegate:" + row["id"])).fetchone()
                response = json.loads(saved[0]) if saved else {}
                state, result, error = "interrupted", "", "服务重启时任务尚未完成，未自动重跑；可进入子对话检查进度后继续。"
                if row["state"] == "cancelling" or response.get("status") == "cancelled":
                    state, error = "cancelled", ""
                elif response.get("response"):
                    state, result, error = ("partial" if response.get("status") == "partial" else "succeeded"), response["response"], ""
                conn.execute("UPDATE agent_delegations SET state=?,result=?,error=?,updated_at=? WHERE id=?", (state, result, error, time.time(), row["id"]))

    def _finish(self, task_id, state, result="", error=""):
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            old = conn.execute("SELECT state FROM agent_delegations WHERE id=?", (task_id,)).fetchone()
            if not old or old[0] in TERMINAL:
                return
            if old[0] == "cancelling":
                state = "cancelled"
            conn.execute("UPDATE agent_delegations SET state=?,result=?,error=?,updated_at=? WHERE id=?",
                         (state, result[:50000], error[:2000], time.time(), task_id))
        self.wake.set()

    def _run(self, task_id):
        try:
            task = self.get(task_id)
            if task["state"] == "cancelling":
                self._finish(task_id, "cancelled")
                return
            if not self.db.get_topic(task["parent_topic_id"]):
                self._finish(task_id, "cancelled", error="来源对话已删除")
                return
            child_id = self.create_child(task)
            with self.connect() as conn:
                conn.execute("BEGIN IMMEDIATE")
                row = conn.execute("SELECT state FROM agent_delegations WHERE id=?", (task_id,)).fetchone()
                cancelled = row[0] == "cancelling"
                conn.execute("UPDATE agent_delegations SET child_topic_id=?,state=?,updated_at=? WHERE id=?",
                             (child_id, "cancelling" if cancelled else "running", time.time(), task_id))
            if cancelled:
                self._finish(task_id, "cancelled")
                return
            # Child identity is durable before its first tool/model call.
            task = self.get(task_id)
            status, response = self.run_child(task)
            if response.get("status") == "cancelled":
                self._finish(task_id, "cancelled", response.get("response", ""))
            elif status >= 400 or response.get("error") or not response.get("response"):
                self._finish(task_id, "failed", error=response.get("error") or "子助手未返回有效结果")
            else:
                self._finish(task_id, "partial" if response.get("status") == "partial" else "succeeded", response["response"])
        except Exception as error:
            self._finish(task_id, "failed", error=str(error))
        finally:
            self.db.close_thread()

    def deliver(self):
        with self.connect() as conn:
            pending = [dict(r) for r in conn.execute("SELECT * FROM agent_delegations WHERE state IN ('succeeded','partial','failed','cancelled','interrupted') AND delivered_message_id IS NULL")]
        labels = {"succeeded": "已完成", "partial": "本轮已暂停，需继续", "failed": "执行失败", "cancelled": "已取消", "interrupted": "执行中断"}
        for item in pending:
            tid = item["parent_topic_id"]
            # Same lock as chat admission/finalization. Never inject an extra model turn.
            with self.topic_lock:
                if self.topic_busy(tid):
                    continue
                with self.connect() as conn:
                    conn.execute("BEGIN IMMEDIATE")
                    row = conn.execute("SELECT * FROM agent_delegations WHERE id=?", (item["id"],)).fetchone()
                    if row["delivered_message_id"] is not None:
                        continue
                    if not conn.execute("SELECT 1 FROM topics WHERE id=?", (tid,)).fetchone():
                        conn.execute("UPDATE agent_delegations SET delivered_message_id=-1 WHERE id=?", (item["id"],))
                        continue
                    text = f"【伙伴回报】{item['target_label']} · {labels[item['state']]}\n\n任务：{item['title']}"
                    text += "\n\n" + (item["result"][:12000] or item["error"] or "任务已停止。已发生的文件操作不会自动撤销。")
                    if len(item["result"]) > 12000:
                        text += "\n\n完整结果见任务卡的伙伴对话。"
                    # Keep the child-owned download links even if the long
                    # narrative above had to be shortened for the parent.
                    saved = conn.execute("SELECT response FROM chat_requests WHERE topic_id=? AND request_id=?",
                        (item["child_topic_id"], "delegate:" + item["id"])).fetchone()
                    if saved and saved[0]:
                        from personal.turn_outcome import append_artifacts
                        text = append_artifacts(text, json.loads(saved[0]).get("artifacts", []))
                    args = json.dumps({"event": "delegation_result", "delegation_id": item["id"],
                                       "child_topic_id": item["child_topic_id"], "trusted_user": False})
                    now = time.time()
                    cursor = conn.execute("INSERT INTO messages(topic_id,role,text,args,ts) VALUES(?,'ai',?,?,?)", (tid, text, args, now))
                    conn.execute("UPDATE topics SET updated_at=?,last_message=? WHERE id=?", (now, text[:100], tid))
                    conn.execute("UPDATE agent_delegations SET delivered_message_id=? WHERE id=?", (cursor.lastrowid, item["id"]))

    def tick(self):
        self.futures = {k: f for k, f in self.futures.items() if not f.done()}
        # Deleting a parent/child cancels ongoing work; no result is retargeted.
        with self.connect() as conn:
            active = [dict(r) for r in conn.execute("SELECT * FROM agent_delegations WHERE state IN ('queued','preparing','running')")]
        for row in active:
            if not self.db.get_topic(row["parent_topic_id"]) or (row["child_topic_id"] and not self.db.get_topic(row["child_topic_id"])):
                self.cancel(row["parent_topic_id"], row["id"])
        while len(self.futures) < self.workers:
            with self.connect() as conn:
                conn.execute("BEGIN IMMEDIATE")
                row = conn.execute("SELECT id FROM agent_delegations WHERE state='queued' ORDER BY created_at LIMIT 1").fetchone()
                if not row:
                    break
                conn.execute("UPDATE agent_delegations SET state='preparing',updated_at=? WHERE id=?", (time.time(), row["id"]))
            self.futures[row["id"]] = self.pool.submit(self._run, row["id"])
        self.deliver()

    def start(self):
        self.recover()
        def loop():
            while not self.stop_event.is_set():
                try:
                    self.tick()
                except Exception as error:
                    print("[delegation] dispatcher:", type(error).__name__)
                self.wake.wait(.5)
                self.wake.clear()
            self.db.close_thread()
        self.thread = threading.Thread(target=loop, name="delegation-dispatch", daemon=True)
        self.thread.start()

    def close(self):
        self.stop_event.set()
        self.wake.set()
        if self.thread:
            self.thread.join(timeout=2)
        for task_id in list(self.futures):
            task = self.get(task_id)
            if task["child_topic_id"]:
                self.cancel_child(task["child_topic_id"])
        self.pool.shutdown(wait=False, cancel_futures=True)


def install(service):
    global _service
    _service = service
    service.start()
