"""Local UI adapter. Profile edits are explicit user actions, scoped to a chat."""
import urllib.parse
from pathlib import Path

from personal.store import get_personal


def create_role_topic(handler, data, root_dir, *, activate=True):
    """Create first, bind before publication; clean up on a normal creation failure."""
    from personal.agents import DEFAULT_AGENT
    from personal.store import clean
    personal = get_personal()
    agent_id = data.get("agent_id", DEFAULT_AGENT)
    personal.agent(agent_id, for_new_topic=True)
    title = clean(data.get("title") or "新对话", "对话标题", 160, True)
    source_id = clean(data.get("source_topic_id", ""), "来源对话", 200)
    if source_id and not handler.db.get_topic(source_id):
        raise ValueError("交接来源对话不存在")
    brief = clean(data.get("handoff_brief", ""), "交接内容", 6000, bool(source_id))
    share_project = data.get("share_project", False)
    if not isinstance(share_project, bool):
        raise ValueError("是否共享项目必须为布尔值")
    if not source_id and (brief or share_project):
        raise ValueError("交接缺少来源对话")
    topic = handler.topics.create_topic(title)
    tid = topic["id"]
    try:
        personal.bind_agent(tid, agent_id, source_topic_id=source_id, brief=brief, share_project=share_project)
        workspace = Path(root_dir) / "data" / "missions" / tid / "workspace"
        workspace.mkdir(parents=True, exist_ok=True)
        handler.db.set_topic_meta(tid, "workspace", str(workspace.resolve()))
        personal.decorate_topics([topic])
    except Exception:
        with personal.store.connect() as conn:
            for table in ("personal_topic_agents", "personal_handoffs", "personal_topics"):
                conn.execute(f"DELETE FROM {table} WHERE topic_id=?", (tid,))
        handler.db.delete_topic(tid)
        raise
    if activate:
        handler.db.set_active_topic_id(tid)
    return topic


def handle(handler, method, path, params, body=None):
    if not path.startswith("/api/personal/"):
        return False
    origin = handler.headers.get("Origin")
    if origin and urllib.parse.urlparse(origin).netloc != handler.headers.get("Host"):
        handler._json(403, {"error": "请从本地个人助手页面访问"})
        return True
    data = body or {}
    try:
        personal = get_personal()
        if method == "GET" and path == "/api/personal/agents":
            handler._json(200, {"agents": personal.agents(params.get("include_archived", ["0"])[0] == "1")})
            return True
        if method == "GET" and path == "/api/personal/agents/history":
            handler._json(200, {"history": personal.agent_history(params.get("id", [""])[0])})
            return True
        if method == "POST" and path == "/api/personal/agents":
            result = personal.save_agent(**{k: data[k] for k in (
                "agent_id", "name", "nickname", "purpose", "personality", "instructions", "status", "expected_revision") if k in data})
            handler._json(200, result)
            return True
        tid = data.get("topic_id", "") if method == "POST" else params.get("topic_id", [""])[0]
        if not tid or not handler.db.get_topic(tid):
            raise ValueError("请先新建或选择一个对话")
        if method == "GET" and path == "/api/personal/state":
            result = personal.state(tid)
            result["memory_choices"] = personal.memory_decisions(tid)
        elif method == "GET" and path == "/api/personal/collaboration":
            from personal.delegation import get_delegations
            from tools.ask_user import get_pending_question
            tasks = get_delegations().list(tid)
            for task in tasks:
                task.pop("result", None)  # Poll status, not every completed report on every tick.
                task["pending_question"] = get_pending_question(task["child_topic_id"]) if task["state"] in ("running", "cancelling") else None
            result = {"tasks": tasks, "memory_choices": personal.memory_decisions(tid),
                      "project": personal.current_project(tid)}
        elif method == "POST" and path == "/api/personal/delegation/offer":
            from personal.delegation import get_delegations
            result = get_delegations().offer(tid, data.get("target_agent_id", ""), data.get("title", ""),
                                              data.get("brief", ""), data.get("request_id", "manual"))
        elif method == "POST" and path == "/api/personal/delegation/decide":
            from personal.delegation import get_delegations
            result = get_delegations().decide(tid, data.get("id", ""), data.get("choice", ""),
                                               brief=data.get("brief"), share_project=data.get("share_project", False))
        elif method == "POST" and path == "/api/personal/delegation/cancel":
            from personal.delegation import get_delegations
            result = get_delegations().cancel(tid, data.get("id", ""))
        elif method == "POST" and path == "/api/personal/delegation/answer":
            from personal.delegation import get_delegations
            from tools.ask_user import get_pending_question, submit_answer
            task = get_delegations().get(data.get("id", ""), tid)
            question = get_pending_question(task["child_topic_id"])
            if not question or question["question_id"] != data.get("question_id"):
                raise ValueError("问题已处理或已过期")
            answer = str(data.get("answer", "")).strip()
            if not answer or len(answer) > 4000:
                raise ValueError("回答需为 1 到 4000 字符")
            if not submit_answer(question["question_id"], answer):
                raise ValueError("问题已处理或已过期")
            result = {"answered": True}
        elif method == "POST" and path == "/api/personal/memory/resolve":
            result = personal.resolve_memory(tid, data.get("id", ""), data.get("choice", ""))
        elif method == "GET" and path == "/api/personal/memory/history":
            result = {"history": personal.memory_history(tid, params.get("id", [""])[0])}
        elif method == "POST" and path == "/api/personal/memory":
            result = personal.put_memory(tid, data.get("key", ""), data.get("content", ""), data.get("kind", "preference"),
                                         data.get("scope", "agent"), "用户在记忆面板中保存", data.get("expected_version"))
        elif method == "POST" and path == "/api/personal/memory/delete":
            result = personal.forget(tid, data.get("id", ""), data.get("expected_version"))
        elif method == "POST" and path == "/api/personal/project/attach":
            result = {"project": personal.attach(tid, data.get("project_id", ""))}
        elif method == "POST" and path == "/api/personal/project":
            result = personal.save_project(tid, **{k: data[k] for k in (
                "title", "goal", "phase", "next_step", "status", "expected_revision") if k in data})
        elif method == "GET" and path == "/api/personal/output":
            from personal.context import restore_output
            result = restore_output(personal, tid, params.get("ref", [""])[0], int(params.get("offset", ["0"])[0]))
        else:
            handler._json(404, {"error": "接口不存在"})
            return True
        handler._json(200, result)
    except KeyError as error:
        handler._json(404, {"error": str(error).strip("'")})
    except (ValueError, TypeError) as error:
        handler._json(400, {"error": str(error)})
    except Exception as error:
        handler._json(500, {"error": "操作失败：" + type(error).__name__})
    return True
