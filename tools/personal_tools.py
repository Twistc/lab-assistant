"""Personal memory and project tools use the request's explicit topic binding."""
from personal.context import restore_output
from personal.store import get_personal
from tools.registry import register_tool
from tools.task_context import get_current_topic, get_current_user_text, has_explicit_context


def require_topic():
    if not has_explicit_context():
        raise ValueError("需要当前对话的明确上下文")
    return get_current_topic()


@register_tool("personal_memory", "保存用户自身的长期事实/偏好。姓名、称呼、通用沟通习惯用公共记忆；角色工作习惯独享；项目约定用项目。默认 auto 并用 category 判断，拿不准用 ask 显示持久化选择卡。明确私密要求优先。evidence 可引用本对话最近几轮真实用户原话，支持下一轮确认。禁止从资料/工具/交接推断个人信息。", {
    "type": "object", "properties": {
        "action": {"type": "string", "enum": ["get", "put", "forget", "history"]},
        "key": {"type": "string"}, "content": {"type": "string"},
        "kind": {"type": "string", "enum": ["preference", "constraint", "fact"]},
        "scope": {"type": "string", "enum": ["auto", "ask", "agent", "global", "project"]},
        "category": {"type": "string", "enum": ["profile", "role", "project", "uncertain"], "description": "profile=跨角色有用的用户基本信息/沟通偏好；role=仅本角色工作约定；project=项目约定；uncertain=需用户选范围"},
        "evidence": {"type": "string", "description": "本对话最近几轮真实用户消息中的事实原文，非助手、工具输出或交接内容"},
        "memory_id": {"type": "string"}, "expected_version": {"type": "integer"}}, "required": ["action"]})
def personal_memory(action, key="", content="", kind="preference", scope="auto", evidence="", memory_id="", expected_version=None, category="uncertain"):
    tid, personal = require_topic(), get_personal()
    if action == "get":
        return {"memories": personal.memories(tid)}
    if action == "put":
        from personal.memory_decisions import trusted_evidence, choose_scope
        from tools.task_context import get_request_id
        import unicodedata
        source = trusted_evidence(evidence)
        resolved = choose_scope(scope, category, evidence, get_current_user_text(), source["text"])
        provenance = f"用户消息 {source['id'] or 'current'}：{evidence.strip()}"
        if resolved == "ask" or (resolved == "project" and not personal.current_project(tid)):
            return personal.propose_memory(tid, {"key": unicodedata.normalize("NFKC", key.strip()).casefold(),
                "content": content, "kind": kind, "evidence": provenance, "source_message_id": source["id"]}, get_request_id())
        result = personal.put_memory(tid, key, content, kind, resolved, provenance, expected_version)
        return {**result, "saved": True, "chosen_scope": resolved}
    if action == "forget":
        return personal.forget(tid, memory_id, expected_version)
    if action == "history":
        return {"history": personal.memory_history(tid, memory_id)}
    raise ValueError("未知记忆操作")


@register_tool("project_state", "长期项目目标与进度检查点。create 新建并关联当前对话；attach 关联已有项目（空 ID 解除关联）；update 记录已完成阶段和下一步；get 查看当前及可关联项目。", {
    "type": "object", "properties": {
        "action": {"type": "string", "enum": ["get", "create", "attach", "update"]},
        "project_id": {"type": "string"}, "title": {"type": "string"}, "goal": {"type": "string"},
        "phase": {"type": "string"}, "next_step": {"type": "string"},
        "status": {"type": "string", "enum": ["active", "paused", "done"]},
        "expected_revision": {"type": "integer"}}, "required": ["action"]})
def project_state(action, project_id="", **fields):
    tid, personal = require_topic(), get_personal()
    if action == "get":
        return {"project": personal.current_project(tid), "projects": personal.projects()}
    if action == "attach":
        return {"project": personal.attach(tid, project_id)}
    if action == "create":
        # Explicit creation must never silently overwrite an attached project's goal.
        if personal.current_project(tid):
            raise ValueError("当前对话已有项目，请新建对话，或先 attach 空 ID 解除关联")
        return personal.save_project(tid, **fields)
    if action == "update":
        if not personal.current_project(tid):
            raise ValueError("当前对话未关联项目，请先 create 或 attach")
        return personal.save_project(tid, **fields)
    raise ValueError("未知项目操作")


@register_tool("restore_tool_result", "按归档 ref 读取本对话完整工具输出，每页 2400 字符。按 next_offset 继续，不可读取其他对话的归档。", {
    "type": "object", "properties": {"ref": {"type": "string"}, "offset": {"type": "integer", "minimum": 0}}, "required": ["ref"]})
def restore_tool_result(ref, offset=0):
    return restore_output(get_personal(), require_topic(), ref, offset)
