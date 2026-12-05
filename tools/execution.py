"""One invocation format and result semantics for every tool entry point."""
import json


class InvocationError(ValueError):
    def __init__(self, message, code='invalid_tool_arguments'):
        super().__init__(message)
        self.code = code

    def result(self):
        return {'error': str(self), 'code': self.code, 'executed': False}


def resolve_call(name, args):
    """Pure normalization; never execute or inspect a model-supplied alias twice."""
    if not isinstance(name, str) or not name:
        raise InvocationError('工具名必须是非空字符串')
    if not isinstance(args, dict) or '__lab_invalid_tool_arguments__' in args:
        message = args.get('__lab_invalid_tool_arguments__') if isinstance(args, dict) else None
        raise InvocationError(message or '工具参数必须为完整合法的 JSON 对象')
    if name != 'execute_advanced_tool':
        return name, dict(args)
    target = args.get('name')
    if not isinstance(target, str) or not target:
        raise InvocationError('缺少有效的内层工具名 name')
    if target in {'execute_advanced_tool', 'discover_tools'}:
        raise InvocationError('元工具不能递归转发，请直接调用 discover_tools', 'tool_unavailable')
    inner = args.get('args')
    if isinstance(inner, str):
        try:
            inner = json.loads(inner) if inner.strip() else {}
        except ValueError:
            raise InvocationError('args 不是完整合法的 JSON 对象') from None
    inner = {} if inner is None else inner
    if not isinstance(inner, dict) or '__lab_invalid_tool_arguments__' in inner:
        raise InvocationError('args 必须是完整合法的 JSON 对象')
    # Explicit inner args take priority over compatible flat arguments.
    normalized = {key: value for key, value in args.items() if key not in {'name', 'args'}}
    normalized.update(inner)
    return target, normalized


def result_value(result):
    return result.get('result', result) if isinstance(result, dict) else result


def result_failed(result):
    """Transport success is not tool success. Never infer failure from user text."""
    if isinstance(result, dict) and (result.get('error') or result.get('source_lookup_blocked')):
        return True
    value = result_value(result)
    return isinstance(value, dict) and bool(
        value.get('error') or value.get('isError') or value.get('ok') is False or value.get('success') is False or value.get('executed') is False
        or value.get('exit_code', 0) not in (None, 0)
        or value.get('status') in ('error', 'failed', 'blocked', 'unavailable', 'access_challenge', 'off_topic', 'search_stopped'))


# Explicit planning permits inspection and plan metadata, never shell/code,
# deliverable writes, task execution, delegation or unknown extension effects.
# This is an application policy, not an OS sandbox or semantic intent model.
PLAN_TOOLS = frozenset({
    'discover_tools', 'execute_advanced_tool', 'ask_user',
    'create_task', 'get_task_dag', 'insert_dag_node', 'remove_dag_node', 'update_node_deps',
    'dynamic_split', 'save_task_template', 'load_task_template', 'get_execution_trace',
    'get_thought_chain', 'update_task_brief', 'write_draft', 'name_task', 'rename_topic',
    'get_workspace', 'get_topic_tree', 'current_topic', 'list_topics', 'system_status', 'list_tools',
    'read_file', 'read_skill', 'grep', 'file_search', 'web_search', 'web_fetch',
    'search_sources', 'read_source_evidence', 'read_evidence', 'restore_tool_result',
    'book_list_pages', 'book_read_page', 'book_search', 'book_turn_to',
    'read_topic_messages', 'read_history_before', 'get_first_message', 'expand_compressed',
    'get_mindmap', 'get_perspective', 'set_focus_level', 'important_matters_list',
    'personal_memory', 'project_state', 'file_history', 'list_templates', 'list_skill_templates',
})
PLAN_ACTIONS = {'personal_memory': {'get', 'history'}, 'project_state': {'get'}}


def planning_block(name):
    return {'error': f'工具 {name} 已注册，但当前仍是等待确认的规划阶段，暂不允许执行。',
            'code': 'planning_only', 'tool': name, 'exists': True, 'phase': 'plan', 'executed': False,
            'next_action': '停止换分组查找该工具；说明当前阶段。明确的用户执行指令应切换阶段，若仍受限应排查阶段识别，不要声称工具缺失或要求重建任务图。'}


def planning_allowed(name, args=None):
    if name not in PLAN_TOOLS:
        return False
    if args is None or name not in PLAN_ACTIONS:
        return True
    action = args.get('action')
    return isinstance(action, str) and action in PLAN_ACTIONS[name]
