"""Read-only validation and candidate learning within an explicitly bound turn."""
from tools.registry import register_tool
from intelligence.contracts import ContractError, capabilities


def turn():
    from intelligence.runtime import current
    from tools.task_context import get_current_topic, has_explicit_context
    value = current()
    if not value or not has_explicit_context() or value.topic != get_current_topic():
        raise ValueError("需要当前运行回合的明确上下文")
    return value


@register_tool("delivery_check", "检查当前交付文件。单篇文档的原始标题和字数要求自动绑定，直接 action=verify，无需先 declare。复杂要求再 declare，path/evidence 必须放在 spec 对象内。仅访问本对话工作区；不会执行代码。basic_pass 只代表可读，contract_pass 只代表已列检查通过。", {
    "type": "object", "properties": {
        "action": {"type": "string", "enum": ["capabilities", "declare", "correct", "verify"]},
        "reason": {"type": "string", "description": "correct 必填：旧清单字段不适用的原因；不能降低有效标准"},
        "spec": {"type": "object", "properties": {
            "path": {"type": "string"}, "evidence": {"type": "string", "description": "当前任务或用户补充的原话"},
            "sheets": {"type": "array", "items": {"type": "string"}},
            "columns": {"type": "array", "items": {"type": "string"}},
            "min_rows": {"type": "integer", "description": "仅 XLSX/CSV 数据行数，不含表头，禁止用于 Word"}, "max_rows": {"type": "integer"},
            "min_chars": {"type": "integer", "description": "仅 DOCX/TXT/MD：非空白字符，包含标点"}, "max_chars": {"type": "integer"},
            "min_han_chars": {"type": "integer", "description": "仅纯汉字数，适用于用户明确的汉字数量要求"}, "max_han_chars": {"type": "integer"},
            "min_paragraphs": {"type": "integer"}, "max_paragraphs": {"type": "integer"},
            "required_text": {"type": "array", "items": {"type": "string"}},
            "required_title": {"type": "string", "description": "仅 DOCX/TXT/MD：逐字使用用户指定标题，不增删字或空格"},
            "skip_first_paragraph": {"type": "boolean", "description": "排除第一个非空段落，适合明确不含标题的正文要求"},
            "json_keys": {"type": "array", "items": {"type": "string"}},
            "ranges": {"type": "array", "items": {"type": "object", "properties": {
                "sheet": {"type": "string"}, "cells": {"type": "string"},
                "min": {"type": "number"}, "max": {"type": "number"}}, "required": ["sheet", "cells", "min", "max"]}}
        }, "required": ["path", "evidence"]}
    }, "required": ["action"]})
def delivery_check(action, spec=None, reason=""):
    active = turn()
    if not active.config["verification"]["enabled"]:
        return {"status": "disabled"}
    if action == "capabilities":
        return capabilities(spec.get("path", "") if isinstance(spec, dict) else "")
    if action in ("declare", "correct"):
        try:
            if action == "correct" and (not isinstance(reason, str) or not reason.strip()):
                raise ContractError("清单纠错须说明 reason")
            return active.declare(spec, correction_reason=reason if action == "correct" else "")
        except ContractError as error:
            return active.reject_contract(spec, error)
    if action == "verify":
        # Include changes since the start of the request, not unrelated old files.
        artifacts = active.artifacts()
        from intelligence.delivery_feedback import next_action
        report = active.check_delivery(artifacts)
        return {**report, 'next_action': next_action(report)}
    raise ValueError("未知验收操作")


@register_tool("experience_note", "从本轮已通过程序验收的任务提议可复用方法，包含适用条件、步骤、验证和限制。只保存角色独享候选，用户审核后才生效；不要保存个人隐私和原始数据。", {
    "type": "object", "properties": {"title": {"type": "string"}, "content": {"type": "string"},
    "tags": {"type": "array", "items": {"type": "string"}}}, "required": ["title", "content"]})
def experience_note(title, content, tags=None):
    active = turn()
    if not active.config["experience"]["enabled"]:
        return {"status": "disabled"}
    return active.propose_note(title, content, tags or [])
