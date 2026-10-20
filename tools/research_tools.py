"""Expose the research source library to the Lab Assistant chat agent."""
from research.engine import get_service
from tools.registry import register_tool
from tools.personal_tools import require_topic
from personal.store import get_personal


@register_tool("search_sources", "检索研究工作台中已导入资料的当前版本，返回可展开的原文 ID。", {
    "type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]})
def search_sources(query):
    store = get_service().store
    ids = [s["id"] for s in store.sources() if s["status"] == "active"]
    return store.retrieve(query, ids, "adaptive")


@register_tool("read_source_evidence", "按 memory_id 读取研究资料原文及来源版本，过期记忆会明确报错。", {
    "type": "object", "properties": {"memory_id": {"type": "string"}}, "required": ["memory_id"]})
def read_source_evidence(memory_id):
    return get_service().store.read_memory(memory_id)


@register_tool('read_evidence', '在本轮已读取原文中定位内容，无需再次联网。source_id 来自 source_context；query 用原文语言关键词选取片段，或用 offset 按字符读取。不读取其他对话的证据。', {
    'type': 'object', 'properties': {'source_id': {'type': 'string'},
        'query': {'type': 'string', 'description': '可选，原文关键词；例如英文文档使用 exception cancellation'},
        'offset': {'type': 'integer', 'default': 0}}, 'required': ['source_id']})
def read_evidence(source_id, query='', offset=0):
    from intelligence.runtime import current
    turn = current()
    if not turn:
        raise ValueError('没有绑定当前请求')
    source = turn.evidence_review.sources.get(source_id)
    if not source:
        raise ValueError('该 source_id 不属于本轮已读取原文，请先读取来源')
    if not isinstance(query, str) or len(query) > 500 or type(offset) is not int or offset < 0:
        raise ValueError('query 最多 500 字符，offset 必须为非负整数')
    if query.strip():
        return {'source_context': turn.evidence_review.ledger.context(query, limit=3000, source_id=source_id),
                'scope': '关键词匹配原文选段，未命中不代表全文没有相关内容'}
    content = source['content'][offset:offset+3000]
    turn.evidence_review.ledger.focus_range(source_id, offset, offset+len(content))
    return {'source_id': source_id, 'sha256': source['sha256'], 'url': source['url'],
            'version': source.get('version'), 'offset': offset, 'next_offset': offset+len(content),
            'content': content, 'has_more': offset+len(content) < len(source['content']),
            'source_truncated': source.get('truncated', False)}


@register_tool("research_task", "个人助手的研究模块。list_sources 列资料；start 根据选定资料启动后台研究并关联当前对话/项目（不传 source_ids 使用全部有效资料）；status 获取已关联任务及报告；resume 重新核查/恢复；cancel 取消。启动后不要循环查询，下一用户轮次再读状态。", {
    "type": "object", "properties": {
        "action": {"type": "string", "enum": ["list_sources", "start", "status", "resume", "cancel"]},
        "question": {"type": "string"}, "task_id": {"type": "string"},
        "source_ids": {"type": "array", "items": {"type": "string"}}}, "required": ["action"]})
def research_task(question="", action="start", task_id="", source_ids=None):
    service = get_service()
    personal, tid = get_personal(service.store), require_topic()
    if action == "list_sources":
        return {"sources": [s for s in service.store.sources() if s["status"] == "active"]}
    if action == "start":
        ids = source_ids if source_ids is not None else [s["id"] for s in service.store.sources() if s["status"] == "active"]
        if not isinstance(ids, list):
            raise ValueError("source_ids 必须是列表")
        task = service.start(question, ids)
        personal.link_research(tid, task["id"])
        return {"id": task["id"], "status": task["status"], "source_ids": ids,
                "url": "/research?topic_id=" + tid + "&task_id=" + task["id"],
                "message": "后台研究已启动，可以继续个人任务。下次用户询问时再取 status，无需循环轮询。"}
    if action == "status" and not task_id:
        return {"tasks": personal.research_tasks(tid)}
    task = personal.require_research(tid, task_id)
    if action == "status":
        return {k: task[k] for k in ("id", "question", "status", "stale", "report", "claims", "metrics", "error")}
    if action == "resume":
        return service.resume(task_id)
    if action == "cancel":
        return service.cancel(task_id)
    raise ValueError("未知研究操作")
