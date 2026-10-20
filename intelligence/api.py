"""Local-only management API, with topic ownership checked on every action."""
import json
from urllib.parse import urlparse

from intelligence import config
from intelligence.runtime import service


def handle(handler, method, path, params, body=None, *, root):
    if not path.startswith("/api/intelligence/"):
        return False
    import public_access
    if public_access.enabled():
        handler._json(403, {"error": "智能策略管理仅在本地开放"})
        return True
    origin = handler.headers.get("Origin")
    if origin and urlparse(origin).netloc != handler.headers.get("Host"):
        handler._json(403, {"error": "请从本地助手页面访问"})
        return True
    try:
        data = body or {}
        svc = service(root)
        if path == "/api/intelligence/config":
            if method == "GET":
                result = config.public(config.load(root))
            elif method == "POST":
                result = config.save(root, data.get("config"), data.get("expected_revision"))
            else:
                raise ValueError("请求方法无效")
        else:
            from personal.store import get_personal
            personal = get_personal()
            tid = data.get("topic_id", "") if method == "POST" else params.get("topic_id", [""])[0]
            if not tid or not handler.db.get_topic(tid):
                raise ValueError("请先选择一个对话")
            agent = personal.agent_id_for_topic(tid)
            scopes = svc.scopes(personal, tid)
            if method == "GET" and path == "/api/intelligence/state":
                result = {"runs": svc.store.runs(tid), "notes": svc.experience.list(scopes),
                          "prompts": svc.store.prompts(agent), "agent_id": agent}
            elif method == "GET" and path == "/api/intelligence/run":
                paging = {key: int(params[key][0]) for key in ('events_before', 'traces_before', 'snapshot', 'limit', 'trace_limit') if key in params}
                result = svc.store.run(params.get("id", [""])[0], tid, **paging)
            elif method == "GET" and path == "/api/intelligence/experience/history":
                nid = params.get("id", [""])[0]
                if nid not in {n["id"] for n in svc.experience.list(scopes, limit=500)}:
                    raise KeyError("当前角色无法访问该经验")
                with svc.store.connect() as c:
                    result = {"history": [json.loads(r[0]) for r in c.execute(
                        "SELECT snapshot FROM note_history WHERE id=? ORDER BY version DESC", (nid,))]}
            elif method == "POST" and path == "/api/intelligence/experience/propose":
                run = svc.store.run(data.get("run_id", ""), tid)
                report = run["report"].get("verification", {})
                scope = personal.scope(tid, data.get("scope", "agent"))
                evidence = {"run_id": run["id"], "topic_id": tid, "status": report.get("status"),
                            "files": [{"path": f["path"], "sha256": f.get("sha256"), "status": f["status"]} for f in report.get("files", [])]}
                result = svc.experience.propose(scope, data.get("title", ""), data.get("content", ""), data.get("tags", []), evidence)
            elif method == "POST" and path == "/api/intelligence/experience/review":
                result = svc.experience.review(scopes, data.get("id", ""), data.get("expected_revision"),
                        data.get("status"), data.get("expires"), data.get("supersedes", ""))
            elif method == "POST" and path == "/api/intelligence/prompts/activate":
                svc.store.activate_prompt(agent, data.get("id", ""))
                result = {"active": svc.store.active_prompt(agent)}
            else:
                handler._json(404, {"error": "接口不存在"})
                return True
        handler._json(200, result)
    except KeyError as error:
        handler._json(404, {"error": str(error).strip("'")})
    except (ValueError, TypeError) as error:
        handler._json(400, {"error": str(error)})
    except Exception as error:
        handler._json(500, {"error": "智能策略操作失败：" + type(error).__name__})
    return True
