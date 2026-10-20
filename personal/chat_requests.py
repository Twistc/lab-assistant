"""Identify delivery retries by request ID, never by repeated user text."""
import contextlib
import hashlib
import json
import re
import sqlite3
import time
import uuid


class RequestConflict(ValueError):
    pass


class ChatRequests:
    def __init__(self, path):
        self.path = str(path)
        with self.connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS chat_requests(
                topic_id TEXT NOT NULL REFERENCES topics(id) ON DELETE CASCADE,
                request_id TEXT NOT NULL, fingerprint TEXT NOT NULL,
                state TEXT NOT NULL, http_status INTEGER, response TEXT,
                created_at REAL NOT NULL, updated_at REAL NOT NULL,
                PRIMARY KEY(topic_id,request_id))""")

    @contextlib.contextmanager
    def connect(self):
        conn = sqlite3.connect(self.path, timeout=30)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys=ON")
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    @staticmethod
    def request_id(value=None):
        if value is None or value == "":
            return uuid.uuid4().hex  # Legacy clients: every explicit POST is a new send.
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_.:-]{1,128}", value):
            raise ValueError("request_id 格式无效")
        return value

    def claim(self, topic_id, request_id, message, attachments):
        fingerprint = hashlib.sha256(json.dumps([message, attachments], ensure_ascii=False,
                                                separators=(",", ":")).encode()).hexdigest()
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute("SELECT * FROM chat_requests WHERE topic_id=? AND request_id=?",
                               (topic_id, request_id)).fetchone()
            if row:
                if row["fingerprint"] != fingerprint:
                    raise RequestConflict("该发送编号已用于另一条消息，请重新发送")
                if row["response"] is not None:
                    return row["http_status"], {**json.loads(row["response"]), "replayed": True}
                return 202, {"status": "processing", "response": "", "topic_id": topic_id,
                             "request_id": request_id, "replayed": True}
            now = time.time()
            conn.execute("INSERT INTO chat_requests VALUES(?,?,?,'running',NULL,NULL,?,?)",
                         (topic_id, request_id, fingerprint, now, now))
        return None

    def finish(self, topic_id, request_id, status, payload):
        with self.connect() as conn:
            conn.execute("UPDATE chat_requests SET state=?,http_status=?,response=?,updated_at=? "
                         "WHERE topic_id=? AND request_id=? AND state='running'",
                         ("done" if status < 400 else "failed", status, json.dumps(payload, ensure_ascii=False),
                          time.time(), topic_id, request_id))

    def recover_interrupted(self):
        # Called at server startup only. Never replay an in-progress request forever.
        with self.connect() as conn:
            rows = conn.execute("SELECT topic_id,request_id FROM chat_requests WHERE state='running'").fetchall()
            for row in rows:
                payload = {"error": "服务重启中断了上次请求，请重新发送以继续。", "status": "interrupted",
                           "topic_id": row["topic_id"], "request_id": row["request_id"]}
                conn.execute("UPDATE chat_requests SET state='failed',http_status=409,response=?,updated_at=? "
                             "WHERE topic_id=? AND request_id=?",
                             (json.dumps(payload, ensure_ascii=False), time.time(), row["topic_id"], row["request_id"]))
