"""Discover authorized tools by compact group index or exact-name schema.

The gateway also reaches resident tools hidden by a request-specific profile;
it never expands the request's permissions. Discovery progress is bounded.
"""
from .registry import (
    register_tool,
    FOLDED_TOOL_GROUPS,
    execute_tool as _execute_tool_impl,
)


@register_tool(
    name="discover_tools",
    description=(
        "查询本轮已授权工具。已知工具名时传 name，返回该工具的完整参数 schema，包括本轮未直接展示的常驻工具。"
        "不知道工具名时传 group，只返回紧凑索引，再按 name 查参数。拿到 schema 后通过 execute_advanced_tool 执行。"
        "找不到时不要猜参数或遍历无关分组。name 和 group 二选一。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "group": {
                "type": "string",
                "enum": list(FOLDED_TOOL_GROUPS.keys()),
                "description": "要发现的工具分组名",
            },
            "name": {"type": "string", "description": "精确工具名，如 create_task；返回单个完整 schema"},
        },
        "required": [],
    }
)
def discover_tools(group=None, name=None):
    """Return a compact group index or one complete named tool schema."""
    from .capabilities import current, lookup_definition
    session = current()
    query = (('name', name) if isinstance(name, str) and name and not group else
             ('group', group) if isinstance(group, str) and group and not name else ('invalid',))
    if session and not session.lookup(query):
        return {"error": session.stop_reason, "code": "tool_discovery_stalled", "executed": False}
    if query == ('invalid',):
        return {"error": "请提供字符串 name（精确查工具）或 group（分组索引），二选一。", "code": "invalid_discovery_query"}
    if name:
        d, blocked = lookup_definition(name)
        if blocked:
            return blocked
        return {"tool_count": 1, "tools": [{k: d[k] for k in ('name', 'description', 'parameters')}],
                "hint": "按上述完整 schema 调用 execute_advanced_tool(name=工具名,args=参数对象)。"}
    if group not in FOLDED_TOOL_GROUPS:
        return {"error": f"未知分组: {group}。可用分组: {list(FOLDED_TOOL_GROUPS.keys())}"}

    group_info = FOLDED_TOOL_GROUPS[group]
    # Group discovery is an index, not a multi-page dump of JSON schemas.
    slim_defs, restricted = [], []
    for tool_name in group_info['tools']:
        d, blocked = lookup_definition(tool_name)
        if not d:
            if blocked['code'] == 'planning_only':
                restricted.append({'name': tool_name, 'code': 'planning_only'})
            continue
        slim_defs.append({
            "name": d.get("name"),
            "description": d.get("description", "")[:100],
        })

    return {
        "group": group,
        "description": group_info["description"],
        "tool_count": len(slim_defs),
        "tools": slim_defs,
        "restricted_tools": restricted,
        "hint": (
            "这是工具索引，不含参数。选择工具后用 discover_tools(name=工具名) 获取完整 schema；"
            "已知名称可直接精确查询，不需要扫描其他分组。restricted_tools 是存在但受阶段限制的工具，换组查询不能解除。"
        ),
    }


@register_tool(
    name="execute_advanced_tool",
    description=(
        "执行已经获得 schema 的授权工具，包含按需隐藏的常驻工具。"
        "先 discover_tools(name=工具名) 拿到 schema，再把该工具的参数**完整放进 args 对象**："
        "execute_advanced_tool(name=\"工具名\", args={...})。"
        "例：execute_advanced_tool(name=\"ask_user\", args={\"question\": \"选 A 还是 B？\", \"options\": [\"A\", \"B\"]})；"
        "execute_advanced_tool(name=\"name_task\", args={\"name\": \"任务名\"})。"
        "args 的键名必须和 discover_tools 返回的 schema 完全一致；"
        "无参数的工具传 args={} 或省略 args。"
        "也兼容把内层参数平铺在顶层（如 execute_advanced_tool(name=\"book_read_page\", page_id=\"core_rules\")）。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "name": {
                "type": "string",
                "description": "工具名（从 discover_tools 返回结果中获取）",
            },
            "args": {
                "type": "object",
                "description": "内层工具的参数对象，键名按 discover_tools 返回的 schema；无参数工具可省略",
                "additionalProperties": True,
            },
        },
        "required": ["name"],
        "additionalProperties": True,
    }
)
def execute_advanced_tool(name, args=None, **extra):
    """Compatibility callable; normalization/policies live at the dispatcher."""
    return _execute_tool_impl('execute_advanced_tool', {**extra, 'name': name, 'args': args})
