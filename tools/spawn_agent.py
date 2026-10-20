#!/usr/bin/env python3
"""子代理工具 — 主 AI 规划步骤，子代理按步骤执行（内部消化模式）。

不创建子 topic，执行过程记录在父 topic 的 tool message args 里。
执行完返回摘要给主 AI，用户想看详情翻父 topic 的工具调用记录。

安全模型：白名单 + 最小权限 + 工作区隔离
- 默认只读：结构化读取工具，不提供 shell/解释器
- 写操作需显式授权：allow_write=True + workspace 指定唯一可写目录
- 路径校验：子代理只能碰 workspace 内的文件，跨工作区直接拒绝
"""
import json
import time
import os
from .registry import register_tool

# A prefix cannot make arbitrary shell code read-only. Use typed steps here;
# the main agent still has bash/run_python and delegate_task for code work.
_READ_ONLY_TOOLS = {"read_file", "web_search", "system_status", "current_topic"}
_WRITE_TOOLS = {"edit_file", "write_file"}


@register_tool(
    name="spawn_agent",
    description=(
        "派子代理按步骤执行任务。主 AI 负责规划步骤，子代理按顺序执行，记录在当前任务内。"
        "默认只读，仅支持结构化读写工具，不执行 shell/解释器；代码执行由主 Agent 使用 bash/run_python。"
        "steps 必填：每项 {action:工具名, args:{...}, desc:'这步做什么'}。"
        "allow_write 默认 False，True 才允许在 workspace 内写文件；失败后停止后续步骤并返回结构化结果。"
    ),
    parameters={
        "type": "object",
        "properties": {
            "steps": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "action": {"type": "string", "description": "工具名"},
                        "args": {"type": "object", "description": "工具参数"},
                        "desc": {"type": "string", "description": "这步做什么"},
                    },
                    "required": ["action", "args", "desc"],
                },
                "description": "步骤列表（必填）",
            },
            "background": {"type": "string", "description": "可选，背景信息"},
            "workspace": {"type": "string", "description": "步骤工作区，默认当前工作区；写入还需 allow_write=true"},
            "allow_write": {"type": "boolean", "description": "可选，默认 False（只读）。True 允许在 workspace 内写文件"},
            "max_turns": {"type": "integer", "description": "可选，最大步数（默认 10）", "minimum": 1, "maximum": 50},
        },
        "required": ["steps"],
    },
)
def spawn_agent(steps: list, background: str = "", workspace: str = "", allow_write: bool = False, max_turns: int = 10):
    from db import get_db
    from tools.registry import execute_tool
    from tools.execution import result_failed
    from tools.file_tools import _safe_path, _check_boundary
    from tools.task_context import get_current_topic
    from public_access import contained

    if not isinstance(steps, list) or not steps or type(max_turns) is not int or not 1 <= max_turns <= 50 or type(allow_write) is not bool:
        return {"error": "steps 必须是非空数组，max_turns 为 1～50 的整数，allow_write 为布尔值", "executed": False}
    parent_tid = get_current_topic()
    if not parent_tid:
        return {"error": "没有活跃任务，无法执行步骤", "executed": False}
    workspace = _safe_path(workspace or '.')
    allowed, error = _check_boundary(workspace, for_write=allow_write)
    if not allowed:
        return error
    results = []
    # Stop on failure: subsequent steps may consume its output. Independent work
    # can be submitted separately; never report dependent failures as success.
    for index, step in enumerate(steps[:max_turns]):
        row = {"step": index + 1, "success": False}
        if not isinstance(step, dict) or not isinstance(step.get('args'), dict):
            row['error'] = '步骤必须包含 action 和对象类型的 args'
        else:
            action, args = step.get('action', ''), dict(step['args'])
            row.update(action=action, desc=str(step.get('desc', '')))
            if not isinstance(action, str) or action not in _READ_ONLY_TOOLS | (_WRITE_TOOLS if allow_write else set()):
                row.update(error='该步骤未获授权；代码执行请使用主 Agent 的 bash/run_python', code='step_tool_unavailable')
            else:
                if action in {'read_file', 'edit_file', 'write_file'}:
                    path = args.get('path')
                    if not isinstance(path, str) or not path:
                        row['error'] = '路径必须是非空字符串'
                    else:
                        full = os.path.realpath(os.path.join(workspace, path))
                        if not contained(workspace, full):
                            row.update(error='路径超出步骤工作区', code='step_path_outside')
                        else:
                            args['path'] = full
                if 'error' not in row:
                    result = execute_tool(action, args)
                    row.update(success=not result_failed(result), result=result)
                    if not row['success']:
                        row['error'] = '工具执行失败，后续步骤未执行'
        results.append(row)
        if not row['success']:
            break
    succeeded = sum(row['success'] for row in results)
    failed = len(results) - succeeded
    skipped = len(steps) - len(results)
    value = {'ok': failed == 0 and skipped == 0,
             'summary': f'步骤执行完成：{succeeded} 成功 / {failed} 失败 / {skipped} 未执行',
             'steps': results, 'succeeded': succeeded, 'failed': failed, 'skipped': skipped}
    try:
        get_db().add_message(parent_tid, 'tool', json.dumps(value, ensure_ascii=False)[:8000],
            args={'spawn_agent': True, 'step_count': len(results), 'success': succeeded,
                  'failed': failed, 'skipped': skipped, 'background': str(background)[:200]}, ts=time.time())
    except Exception:
        pass
    return value
