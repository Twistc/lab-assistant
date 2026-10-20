"""A proposal is deliberately separate from permission to start a child."""
from tools.registry import register_tool
from tools.personal_tools import require_topic
from tools.task_context import get_request_id
from personal.delegation import get_delegations


@register_tool("delegate_task", "主助手向专职伙伴提议后台派工。offer 显示用户选择卡（当前继续/交给伙伴），不立即启动；不要再用 ask_user 重复问。只有用户点击确认才启动，主对话可继续聊天。list 列伙伴和任务；status 查结果；cancel 取消。子助手不能再派工。", {
    "type": "object", "properties": {
        "action": {"type": "string", "enum": ["offer", "list", "status", "cancel"]},
        "target_agent_id": {"type": "string"}, "title": {"type": "string"},
        "brief": {"type": "string", "description": "用户可审阅的交接说明：目标、必要上下文、约束、验收标准；不复制私密记忆"},
        "task_id": {"type": "string"}}, "required": ["action"]})
def delegate_task(action, target_agent_id="", title="", brief="", task_id=""):
    tid, service = require_topic(), get_delegations()
    if action == "list":
        return {"agents": [{k: a[k] for k in ("id", "name", "nickname", "purpose")} for a in service.personal.agents()],
                "tasks": service.list(tid)}
    if action == "offer":
        return {"task": service.offer(tid, target_agent_id, title, brief, get_request_id()),
                "note": "选择卡已显示。尚未启动，请结束本轮等待选择，不能自行执行或循环查询。"}
    if action == "status":
        return service.get(task_id, tid)
    if action == "cancel":
        return service.cancel(tid, task_id)
    raise ValueError("未知协作操作")
