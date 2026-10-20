"""Independent WAL ledger. Each operation owns its SQLite connection."""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import sqlite3
import time
import uuid


def dumps(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False)


class Store:
    def __init__(self, root):
        self.path = Path(root) / "data" / "intelligence.db"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as c:
            c.executescript("""
            CREATE TABLE IF NOT EXISTS runs(
              id TEXT PRIMARY KEY, topic_id TEXT NOT NULL, request_id TEXT NOT NULL,
              agent_id TEXT NOT NULL, status TEXT NOT NULL, created REAL NOT NULL,
              finished REAL, report TEXT NOT NULL DEFAULT '{}', UNIQUE(topic_id,request_id));
            CREATE TABLE IF NOT EXISTS events(
              id INTEGER PRIMARY KEY, run_id TEXT NOT NULL, kind TEXT NOT NULL,
              data TEXT NOT NULL, created REAL NOT NULL);
            CREATE INDEX IF NOT EXISTS events_run ON events(run_id,id);
            CREATE TABLE IF NOT EXISTS execution_phases(
              topic_id TEXT PRIMARY KEY, phase TEXT NOT NULL, source TEXT NOT NULL,
              updated REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS contracts(
              run_id TEXT NOT NULL, path TEXT NOT NULL, spec TEXT NOT NULL,
              PRIMARY KEY(run_id,path));
            CREATE TABLE IF NOT EXISTS contract_history(
              run_id TEXT NOT NULL, path TEXT NOT NULL, version INTEGER NOT NULL,
              spec TEXT NOT NULL, reason TEXT NOT NULL, created REAL NOT NULL,
              PRIMARY KEY(run_id,path,version));
            CREATE TABLE IF NOT EXISTS notes(
              id TEXT PRIMARY KEY, scope TEXT NOT NULL, kind TEXT NOT NULL,
              title TEXT NOT NULL, content TEXT NOT NULL, tags TEXT NOT NULL,
              status TEXT NOT NULL, version INTEGER NOT NULL, evidence TEXT NOT NULL,
              expires REAL, created REAL NOT NULL, updated REAL NOT NULL);
            CREATE INDEX IF NOT EXISTS notes_scope ON notes(scope,status);
            CREATE TABLE IF NOT EXISTS note_history(
              id TEXT NOT NULL, version INTEGER NOT NULL, snapshot TEXT NOT NULL,
              PRIMARY KEY(id,version));
            CREATE TABLE IF NOT EXISTS links(
              source TEXT NOT NULL, target TEXT NOT NULL, relation TEXT NOT NULL,
              PRIMARY KEY(source,target,relation));
            CREATE TABLE IF NOT EXISTS prompts(
              id TEXT PRIMARY KEY, agent_id TEXT NOT NULL, content TEXT NOT NULL,
              status TEXT NOT NULL, report TEXT NOT NULL, created REAL NOT NULL);
            CREATE UNIQUE INDEX IF NOT EXISTS prompts_one_active ON prompts(agent_id) WHERE status='active';
            """)

    @contextmanager
    def connect(self):
        c = sqlite3.connect(self.path, timeout=10)
        c.row_factory = sqlite3.Row
        c.execute("PRAGMA journal_mode=WAL")
        c.execute("PRAGMA foreign_keys=ON")
        try:
            with c:
                yield c
        finally:
            c.close()

    def start(self, topic, request, agent):
        rid = hashlib.sha256(dumps([topic, request]).encode()).hexdigest()[:32]
        with self.connect() as c:
            c.execute("INSERT OR IGNORE INTO runs(id,topic_id,request_id,agent_id,status,created) VALUES(?,?,?,?,?,?)",
                      (rid, topic, request, agent, "running", time.time()))
        return rid

    def recover_interrupted(self):
        # Called once during server startup, alongside ChatRequests recovery.
        with self.connect() as c:
            c.execute("UPDATE runs SET status='interrupted',finished=? WHERE status='running'", (time.time(),))

    def execution_phase(self, topic, phase=None, source='', requirements=None):
        """Trusted user-controlled phase; independent of model output and tools."""
        with self.connect() as c:
            if phase is not None:
                if phase not in {'plan', 'execute'}:
                    raise ValueError('Invalid execution phase')
                c.execute('INSERT INTO execution_phases VALUES(?,?,?,?) ON CONFLICT(topic_id) DO UPDATE '
                          'SET phase=excluded.phase,source=excluded.source,updated=excluded.updated',
                          (topic, phase, dumps({'version': 1, 'text': source, 'requirements': requirements or {}})
                           if phase == 'plan' else '', time.time()))
            row = c.execute('SELECT phase,source FROM execution_phases WHERE topic_id=?', (topic,)).fetchone()
            value = dict(row) if row else {'phase': 'execute', 'source': ''}
            try:
                saved = json.loads(value['source'])
            except ValueError:
                saved = None
            if isinstance(saved, dict) and saved.get('version') == 1 and isinstance(saved.get('text'), str):
                value.update(source=saved['text'], requirements=saved.get('requirements', {}))
            return value

    def finish(self, rid, status, report):
        with self.connect() as c:
            c.execute("UPDATE runs SET status=?,report=?,finished=? WHERE id=? AND status='running'",
                      (status, dumps(report), time.time(), rid))

    def event(self, rid, kind, data):
        with self.connect() as c:
            c.execute("INSERT INTO events(run_id,kind,data,created) VALUES(?,?,?,?)", (rid, kind, dumps(data), time.time()))

    def run(self, rid, topic, *, events_before=None, traces_before=None, snapshot=None, limit=500, trace_limit=200):
        for name, value in (('events_before', events_before), ('traces_before', traces_before), ('snapshot', snapshot)):
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError(name + ' 必须是非负整数')
        if type(limit) is not int or not 1 <= limit <= 500 or type(trace_limit) is not int or not 1 <= trace_limit <= 200:
            raise ValueError('分页大小超出范围')
        with self.connect() as c:
            c.execute('BEGIN')  # One consistent view while a running turn appends events.
            row = c.execute("SELECT * FROM runs WHERE id=? AND topic_id=?", (rid, topic)).fetchone()
            if not row:
                raise KeyError("本对话没有该运行记录")
            result = dict(row)
            result["report"] = json.loads(result["report"])
            if snapshot is None:
                snapshot = c.execute('SELECT coalesce(max(id),0) FROM events WHERE run_id=?', (rid,)).fetchone()[0]
            result['snapshot'] = snapshot
            result['pages'] = {}
            for key, condition, before, size in (
                    ('events', "kind!='model_trace'", events_before, limit),
                    ('traces', "kind='model_trace'", traces_before, trace_limit)):
                cursor = min(before, snapshot + 1) if before is not None else snapshot + 1
                rows = list(c.execute('SELECT * FROM events WHERE run_id=? AND id<? AND ' + condition +
                                      ' ORDER BY id DESC LIMIT ?', (rid, cursor, size + 1)))
                more = len(rows) > size
                page = [{**dict(e), 'data': json.loads(e['data'])} for e in reversed(rows[:size])]
                total = c.execute('SELECT count(*) FROM events WHERE run_id=? AND id<=? AND ' + condition,
                                  (rid, snapshot)).fetchone()[0]
                result[key] = page if key == 'events' else [e['data'] for e in page]
                if key == 'traces':
                    result['trace_events'] = page  # Stable IDs for merging pages, unlike call numbers.
                result['pages'][key] = {'total': total, 'has_more': more,
                    'next_before': page[0]['id'] if more else None, 'returned': len(page)}
            # Summaries must cover the complete ledger, not the visible page.
            calls = [json.loads(r[0]) for r in c.execute(
                "SELECT data FROM events WHERE run_id=? AND id<=? AND kind='model_call' ORDER BY id", (rid, snapshot))]
            cache_hits = sum(r.get('cost_basis') == 'local_cache' for r in calls)
            for row in c.execute("SELECT data FROM events WHERE run_id=? AND id<=? AND kind IN ('decision','quality_decision')", (rid, snapshot)):
                decision = json.loads(row[0])
                if decision.get('external_requests', int(decision.get('status') == 'ok')):
                    calls.append({**decision.get('usage', {}), 'external_requests': 1})
            external = [r for r in calls if r.get('external_requests', 0 if r.get('cost_basis') == 'local_cache' else 1)]
            complete = [r for r in external if all(type(r.get(k)) is int and r[k] >= 0 for k in ('input_tokens', 'output_tokens'))]
            result['usage_summary'] = {'external_requests': len(external), 'local_cache_hits': cache_hits,
                'reported_tokens_known': sum(r['input_tokens'] + r['output_tokens'] for r in complete),
                'missing_usage_calls': len(external) - len(complete), 'usage_complete': len(external) == len(complete)}
            result["contracts"] = [json.loads(r[0]) for r in c.execute("SELECT spec FROM contracts WHERE run_id=?", (rid,))]
            result["contract_history"] = [{**dict(r), "spec": json.loads(r["spec"])} for r in c.execute(
                "SELECT path,version,spec,reason,created FROM contract_history WHERE run_id=? ORDER BY path,version", (rid,))]
            return result

    def runs(self, topic):
        with self.connect() as c:
            return [{**dict(r), "report": json.loads(r["report"])} for r in c.execute(
                "SELECT * FROM runs WHERE topic_id=? ORDER BY created DESC LIMIT 40", (topic,))]

    def contract(self, rid, spec, *, correction_reason=""):
        from intelligence.contracts import normalize, correction_fields, ContractError
        spec = normalize(spec)
        if not isinstance(correction_reason, str) or len(correction_reason) > 400:
            raise ContractError("纠错原因需为不超过 400 字符的文本")
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            old = c.execute("SELECT spec FROM contracts WHERE run_id=? AND path=?", (rid, spec["path"])).fetchone()
            if old:
                original = json.loads(old[0])
                try:
                    identical = normalize(original) == spec
                except ContractError:
                    identical = False
                if identical:
                    return {"registered": True, "spec": original, "changed": False}
                if not correction_reason.strip():
                    raise ContractError("同轮有效验收标准不能更改；旧清单字段不适配时请使用 correct 并说明原因")
                removed = correction_fields(original, spec)
                c.execute("INSERT OR IGNORE INTO contract_history VALUES(?,?,?,?,?,?)",
                          (rid, spec["path"], 1, dumps(original), "旧版本登记", time.time()))
                revision = c.execute("SELECT max(version) FROM contract_history WHERE run_id=? AND path=?", (rid, spec["path"])).fetchone()[0] + 1
                c.execute("UPDATE contracts SET spec=? WHERE run_id=? AND path=?", (dumps(spec), rid, spec["path"]))
                c.execute("INSERT INTO contract_history VALUES(?,?,?,?,?,?)",
                          (rid, spec["path"], revision, dumps(spec), correction_reason.strip(), time.time()))
                return {"registered": True, "spec": spec, "corrected_fields": removed, "version": revision}
            if correction_reason:
                raise ContractError("没有已登记清单可纠错，请先使用 declare")
            if c.execute("SELECT count(*) FROM contracts WHERE run_id=?", (rid,)).fetchone()[0] >= 10 and not old:
                raise ValueError("每轮最多登记 10 个文件")
            c.execute("INSERT OR IGNORE INTO contracts VALUES(?,?,?)", (rid, spec["path"], dumps(spec)))
            c.execute("INSERT INTO contract_history VALUES(?,?,?,?,?,?)", (rid, spec["path"], 1, dumps(spec), "登记", time.time()))
            return {"registered": True, "spec": spec, "version": 1}

    def contracts(self, rid):
        with self.connect() as c:
            return [json.loads(r[0]) for r in c.execute("SELECT spec FROM contracts WHERE run_id=?", (rid,))]

    def add_prompt(self, agent, content, report):
        if not isinstance(content, str) or not content.strip() or len(content) > 6000:
            raise ValueError("提示词需为 1 到 6000 字符")
        pid = "prompt_" + uuid.uuid4().hex[:16]
        with self.connect() as c:
            c.execute("INSERT INTO prompts VALUES(?,?,?,?,?,?)", (pid, agent, content, "candidate", dumps(report), time.time()))
        return pid

    def prompts(self, agent):
        with self.connect() as c:
            return [{**dict(r), "report": json.loads(r["report"])} for r in c.execute(
                "SELECT * FROM prompts WHERE agent_id=? ORDER BY created DESC LIMIT 30", (agent,))]

    def activate_prompt(self, agent, pid):
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            if pid:
                row = c.execute("SELECT * FROM prompts WHERE id=? AND agent_id=?", (pid, agent)).fetchone()
                if not row:
                    raise KeyError("提示词版本不存在")
                if not json.loads(row["report"]).get("eligible"):
                    raise ValueError("该候选没有通过独立评测，不能启用")
            c.execute("UPDATE prompts SET status='inactive' WHERE agent_id=? AND status='active'", (agent,))
            if pid:
                c.execute("UPDATE prompts SET status='active' WHERE id=?", (pid,))

    def active_prompt(self, agent):
        with self.connect() as c:
            row = c.execute("SELECT id,content FROM prompts WHERE agent_id=? AND status='active'", (agent,)).fetchone()
            return dict(row) if row else None
