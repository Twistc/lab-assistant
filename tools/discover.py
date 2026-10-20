#!/usr/bin/env python3
"""Self-discovery: AI can ask what tools it has."""
from .registry import register_tool


@register_tool(
    name="list_tools",
    description="查看本次请求的工具能力：实际直接工具、可按名称发现的工具、规划阶段暂受限的工具与可用分组。受限不代表工具不存在，不需要换组查找。",
    parameters={"type": "object", "properties": {}, "required": []}
)
def list_tools():
    from .capabilities import inventory
    return inventory()
