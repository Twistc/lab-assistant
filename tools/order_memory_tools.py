# -*- coding: utf-8 -*-
"""
OM 记忆工具 —— 秩学习规则的系统入口 (3 个工具，折叠进 misc 分组)

om_observe  : 记录一次先后/优劣观察 (surprise 门控决定是否真的写入)
om_compare  : 查询两个条目谁在先/谁优 (带未校准的 margin 分数差)
om_stats    : 各域写入率/surprise率/权重范数 (漂移探测器: surprise 长期不归零=域漂移)
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.registry import register_tool
from tools.order_memory_core import DOMAINS, get_om

# 工作区路径解析(bash工具的工作区=任务workspace，OM用绝对路径，不受影响)


@register_tool(
    name="om_observe",
    description=(
        "向OM秩序记忆记录一次观察。timeline域: item_a在item_b之前发生；"
        "preference域: item_a比item_b更优/更重要。surprise门控减少权重更新，所有观察仍记录事件。"
        "冲突不更新权重；不同情境请指定 context。返回更新情况和冲突状态。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "domain": {"type": "string", "enum": ["timeline", "preference"],
                       "description": "关系域"},
            "item_a": {"type": "string", "description": "条目a(先发生/更优)"},
            "item_b": {"type": "string", "description": "条目b(后发生/更次)"},
            "force": {"type": "boolean", "description": "无视门控强制写入(默认false)",
                      "default": False},
            "context": {"type": "string", "description": "情境名称；留空表示默认情境", "default": ""},
        },
        "required": ["domain", "item_a", "item_b"],
    },
)
def om_observe(domain: str, item_a: str, item_b: str, force: bool = False, context: str = ""):
    om = get_om(domain, context=context)
    r = om.observe(item_a, item_b, force=force)
    om.save()
    return {"domain": domain, **r,
            "n_updates": om.n_updates, "n_observed": om.n_observed}


@register_tool(
    name="om_compare",
    description=(
        "查询OM秩序记忆：两个条目谁在先(timeline)/谁更优(preference)。"
        "无关系路径返回 unknown，矛盾关系返回 conflict，未收敛返回 ambiguous。"
        "margin 只是未校准的分数差，不是置信概率。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "domain": {"type": "string", "enum": ["timeline", "preference"],
                       "description": "关系域"},
            "item_a": {"type": "string", "description": "条目a"},
            "item_b": {"type": "string", "description": "条目b"},
            "context": {"type": "string", "description": "与观察时相同的情境名称", "default": ""},
        },
        "required": ["domain", "item_a", "item_b"],
    },
)
def om_compare(domain: str, item_a: str, item_b: str, context: str = ""):
    om = get_om(domain, context=context)
    return {"domain": domain, **om.compare(item_a, item_b)}


@register_tool(
    name="om_stats",
    description=(
        "OM秩序记忆统计：各域事件数/写入率/surprise率/权重范数。"
        "surprise率长期不归零=该域持续漂移(回放需求信号)；权重范数暴涨=学习失稳信号。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "domain": {"type": "string", "enum": ["timeline", "preference"],
                       "description": "只看某域，不传看全部", "default": None},
        },
        "required": [],
    },
)
def om_stats(domain: str = None):
    domains = [domain] if domain else list(DOMAINS)
    out = {}
    for d in domains:
        om = get_om(d)
        st = om.event_stats()
        out[d] = {**st,
                  "write_rate": round(st["writes"] / st["events"], 3) if st["events"] else 0.0,
                  "surprise_rate": round(st["surprises"] / st["events"], 3) if st["events"] else 0.0,
                  "weight_norm": om.weight_norm(),
                  "n_updates": om.n_updates}
    return out
