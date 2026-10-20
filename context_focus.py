"""Shared context selection policy, independent of the server and database."""

import re
import json


FULL_CONTEXT = 15
BLOCK_LEVELS = {
    "【对我很重要的事】": 15,
    "【我现在在做什么】": 15,
    "【我在做的事】": 15,
    "【心智锚点】": 14,
    "【我心里记着的】": 14,
    "【任务流程图】": 14,
    "【我的计划】": 14,
    "【工具使用】": 13,
    "【我的思考】": 12,
    "【我的思绪】": 12,
    "【我的技能】": 11,
    "【我会的】": 11,
    "【我的系统状态】": 10,
    "【我的状态】": 10,
    "【我的叙事记忆】": 9,
    "【我的故事】": 9,
    "【相关记忆碎片】": 8,
    "【我想起的】": 8,
    "【关联对话】": 7,
    "【临时缓存区】": 6,
    "【我的草稿本】": 6,
    "【我的工具书】": 5,
    "【思维导图】": 4,
    "【系统时间】": 3,
    "【现在】": 3,
}


def extract_title(block: str) -> str:
    match = re.match(r"【([^】]+)】", block)
    return match.group(0) if match else ""


def apply_focus_filter(
    blocks: list[str], focus_level: int, custom_blocks: list[str] | None = None,
) -> tuple[list[str], list[str]]:
    if focus_level >= FULL_CONTEXT and not custom_blocks:
        return list(blocks), []
    kept, removed = [], []
    for block in blocks:
        title = extract_title(block)
        selected = (
            title in custom_blocks if custom_blocks
            else BLOCK_LEVELS.get(title, 5) >= focus_level
        )
        if selected:
            kept.append(block)
        else:
            removed.append(title)
    return kept, removed


def pressure_focus_level(
    focus_level: int, custom_blocks: list[str] | None = None, explicit: bool = False,
) -> int | None:
    """Return a stricter threshold; 15 is the legacy full-context sentinel."""
    if explicit or custom_blocks:
        return None
    if focus_level >= FULL_CONTEXT:
        return 13
    if focus_level >= 14:
        return None
    return min(14, focus_level + 2)


def read_focus_state(db, topic_id):
    def integer(key, default):
        try:
            return int(db.get_topic_meta(topic_id, key) or default)
        except (TypeError, ValueError):
            return default
    remaining = integer("focus_rounds_remaining", -1)
    if remaining == 0:
        for key, value in {"focus_level": "15", "focus_rounds_remaining": "-1",
                           "focus_restore_at": "-1", "focus_custom_blocks": "[]",
                           "focus_explicit": "0", "focus_memo": ""}.items():
            db.set_topic_meta(topic_id, key, value)
        remaining = -1
    try:
        custom = json.loads(db.get_topic_meta(topic_id, "focus_custom_blocks") or "[]")
        if not isinstance(custom, list):
            custom = []
    except (TypeError, ValueError):
        custom = []
    return {"level": integer("focus_level", 15), "custom": custom,
            "explicit": db.get_topic_meta(topic_id, "focus_explicit") or "0",
            "memo": db.get_topic_meta(topic_id, "focus_memo") or "",
            "revision": db.get_topic_meta(topic_id, "focus_revision") or "",
            "remaining": remaining}


def consume_focus_round(db, topic_id, revision):
    if (db.get_topic_meta(topic_id, "focus_revision") or "") != revision:
        return
    try:
        remaining = int(db.get_topic_meta(topic_id, "focus_rounds_remaining") or "-1")
    except (TypeError, ValueError):
        return
    if remaining > 0:
        db.set_topic_meta(topic_id, "focus_rounds_remaining", str(remaining - 1))
