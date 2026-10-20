"""ACE-inspired reviewed playbooks, with scoped A-MEM-inspired links.

Links are lexical suggestions, not semantic equivalence or permission grants.
"""
import json
import re
import time
import uuid

from intelligence.store import dumps


def terms(text):
    text = text.casefold()
    words = set(re.findall(r"[a-z0-9_]{2,}", text))
    for fragment in re.findall(r"[\u4e00-\u9fff]+", text):
        words.update(fragment[i:i+2] for i in range(len(fragment)-1))
    return words


class Experience:
    def __init__(self, store):
        self.store = store

    @staticmethod
    def decode(row):
        return {**dict(row), "tags": json.loads(row["tags"]), "evidence": json.loads(row["evidence"])}

    def list(self, scopes, query="", active_only=False, limit=60):
        scopes = list(dict.fromkeys(scopes))
        if not scopes:
            return []
        with self.store.connect() as c:
            rows = c.execute("SELECT * FROM notes WHERE scope IN (" + ",".join("?" for _ in scopes) + ")" +
                (" AND status='active' AND (expires IS NULL OR expires>?)" if active_only else "") +
                " ORDER BY updated DESC LIMIT 500", scopes + ([time.time()] if active_only else [])).fetchall()
            notes = [self.decode(r) for r in rows]
            visible = {n["id"] for n in notes}
            links = c.execute("SELECT * FROM links WHERE source IN (" + ",".join("?" for _ in visible) + ") LIMIT 2000", list(visible)).fetchall() if visible else []
        query_terms = terms(query)
        for note in notes:
            note["expired"] = note["expires"] is not None and note["expires"] <= time.time()
            note["links"] = [dict(x) for x in links if x["source"] == note["id"] and x["target"] in visible]
            note["relevance"] = len(query_terms & terms(note["title"] + " " + note["content"] + " ".join(note["tags"])))
        if query_terms:
            notes = [n for n in notes if n["relevance"]]
            notes.sort(key=lambda n: (n["relevance"], n["updated"]), reverse=True)
        return notes[:limit]

    def propose(self, scope, title, content, tags, evidence):
        if not isinstance(title, str) or not 1 <= len(title.strip()) <= 120:
            raise ValueError("经验标题需为 1 到 120 字符")
        if not isinstance(content, str) or not 1 <= len(content.strip()) <= 1600:
            raise ValueError("经验需包含适用条件、步骤、验证方法和限制，最多 1600 字符")
        if not isinstance(tags, list) or len(tags) > 10 or any(not isinstance(x, str) or len(x) > 40 for x in tags):
            raise ValueError("经验标签无效")
        if not evidence or evidence.get("status") not in ("basic_pass", "contract_pass"):
            raise ValueError("经验候选必须引用本对话实际通过的文件验收")
        now = time.time()
        note = dict(id="note_" + uuid.uuid4().hex[:16], scope=scope, kind="method", title=title.strip(),
                    content=content.strip(), tags=tags, status="candidate", version=1,
                    evidence=evidence, expires=None, created=now, updated=now)
        with self.store.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            existing = c.execute("SELECT * FROM notes WHERE scope=? AND title=? AND content=? AND status!='retired'",
                                 (scope, note["title"], note["content"])).fetchone()
            if existing:
                return self.decode(existing)
            c.execute("INSERT INTO notes VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", tuple(
                dumps(note[k]) if k in ("tags", "evidence") else note[k] for k in note))
            c.execute("INSERT INTO note_history VALUES(?,?,?)", (note["id"], 1, dumps(note)))
            similar = c.execute("SELECT * FROM notes WHERE scope=? AND id!=? AND status!='retired' ORDER BY updated DESC LIMIT 100", (scope, note["id"])).fetchall()
            own = terms(note["title"] + " " + note["content"])
            scored = sorted(((len(own & terms(r["title"] + " " + r["content"])) / max(1, len(own | terms(r["title"] + " " + r["content"]))), r["id"]) for r in similar), reverse=True)
            for score, target in scored[:3]:
                if score >= .18:
                    c.execute("INSERT OR IGNORE INTO links VALUES(?,?,?)", (note["id"], target, "related"))
        return note

    def review(self, scopes, nid, revision, status, expires=None, supersedes=""):
        if status not in ("active", "retired", "candidate"):
            raise ValueError("未知经验状态")
        if expires is not None and (type(expires) not in (int, float) or not time.time() < expires < time.time()+315360000):
            raise ValueError("有效期必须是未来十年内的时间戳")
        with self.store.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT * FROM notes WHERE id=?", (nid,)).fetchone()
            if not row or row["scope"] not in scopes:
                raise KeyError("当前角色无法访问该经验")
            if row["version"] != revision:
                raise ValueError("经验已更新，请刷新")
            if status == "active" and c.execute("SELECT 1 FROM links l JOIN notes n ON n.id=l.source "
                    "WHERE l.target=? AND l.relation='supersedes' AND n.status='active' AND (n.expires IS NULL OR n.expires>?)",
                    (nid, time.time())).fetchone():
                raise ValueError("该经验已有启用中的替代版本，请先停用替代版本再恢复")
            if supersedes:
                other = c.execute("SELECT * FROM notes WHERE id=? AND scope=?", (supersedes, row["scope"])).fetchone()
                if not other or other["id"] == nid or status != "active":
                    raise ValueError("只能启用新经验并替代同范围的其他经验")
                # Reject cycles even when an earlier note is reactivated.
                pending, seen = [supersedes], set()
                while pending:
                    current = pending.pop()
                    if current == nid:
                        raise ValueError("替代关系不能形成环")
                    if current not in seen:
                        seen.add(current)
                        pending.extend(r[0] for r in c.execute("SELECT target FROM links WHERE source=? AND relation='supersedes'", (current,)))
                old = self.decode(other)
                old.update(status="retired", version=old["version"]+1, updated=time.time())
                c.execute("UPDATE notes SET status='retired',version=?,updated=? WHERE id=?", (old["version"], old["updated"], supersedes))
                c.execute("INSERT INTO note_history VALUES(?,?,?)", (supersedes, old["version"], dumps(old)))
                c.execute("INSERT OR IGNORE INTO links VALUES(?,?,?)", (nid, supersedes, "supersedes"))
            value = self.decode(row)
            value.update(status=status, expires=expires, version=revision+1, updated=time.time())
            c.execute("UPDATE notes SET status=?,expires=?,version=?,updated=? WHERE id=?", (status, expires, value["version"], value["updated"], nid))
            c.execute("INSERT INTO note_history VALUES(?,?,?)", (nid, value["version"], dumps(value)))
        return value
