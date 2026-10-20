"""Request-scoped tool catalog, truthful manifests and bounded discovery."""
import re
import threading

from .progress import Progress

_local = threading.local()
MARKER = '\n【本次调用工具清单】'
END = '\n【工具清单结束】'


def tool_name(tool):
    return tool.get('name') or (tool.get('function') or {}).get('name', '')


class Capabilities:
    def __init__(self, catalog):
        self.catalog = {tool_name(d): d for d in catalog if tool_name(d)}
        self.lookups = {}
        self.lookup_count = 0
        self.stop_reason = ''
        self.stop_code = ''
        self.progress = Progress()
        self.visible_names = []
        self.last_restriction = None

    def lookup(self, key):
        if self.stop_reason:
            return False
        self.lookup_count += 1
        self.lookups[key] = self.lookups.get(key, 0) + 1
        if self.lookup_count > 6 or self.lookups[key] > 2:
            self.stop_code = 'tool_discovery_stalled'
            self.stop_reason = '连续查找工具但未执行实际操作，已停止重复发现；请根据已获得的工具定义操作或说明缺少的能力'
            return False
        return True

    def executed(self, name, result, args=None):
        if isinstance(result, dict) and result.get('code') in {'planning_only', 'tool_unavailable'}:
            self.last_restriction = {k: result[k] for k in ('code', 'tool', 'phase', 'exists', 'error') if k in result}
        # A stop is latched for this request, including the rest of a tool batch.
        if self.stop_reason:
            return False
        advanced = self.progress.observe(name, args or {}, result)
        if advanced and name != 'restore_tool_result':
            self.lookups.clear()
            self.lookup_count = 0
        if self.progress.stop_reason:
            self.stop_code = 'tool_execution_stalled'
            self.stop_reason = self.progress.stop_reason
        return advanced


def begin(enabled=None, role_scoped=True):
    from tools.registry import get_tool_defs, META_TOOLS
    from personal.policy import UNSCOPED_MEMORY_TOOLS
    from public_access import tool_allowed
    allowed = None if enabled is None else set(enabled) | META_TOOLS
    catalog = [d.get('function', d) for d in get_tool_defs()
               if tool_allowed(tool_name(d)) and (allowed is None or tool_name(d) in allowed)
               and (not role_scoped or tool_name(d) not in UNSCOPED_MEMORY_TOOLS)]
    _local.session = Capabilities(catalog)
    return _local.session


def current():
    return getattr(_local, 'session', None)


def clear():
    _local.session = None


def authorized_definition(name):
    """Authorization and workflow availability are separate questions."""
    session = current()
    if session is not None:
        return session.catalog.get(name)
    from tools.registry import get_tool_def_by_name
    from tools.task_context import has_explicit_context
    from personal.policy import UNSCOPED_MEMORY_TOOLS
    if has_explicit_context() and name in UNSCOPED_MEMORY_TOOLS:
        return None
    return get_tool_def_by_name(name)


def lookup_definition(name):
    from tools.execution_policy import current as current_turn
    from tools.execution import planning_allowed, planning_block
    value = authorized_definition(name)
    if value is None:
        return None, {'error': f'工具 {name} 不存在或本轮未授权，不能通过换分组或猜参数使用。',
                      'code': 'tool_unavailable', 'executed': False}
    turn = current_turn()
    if turn and turn.requirements.planning_only and not planning_allowed(name):
        return None, planning_block(name)
    return value, None


def definition(name):
    return lookup_definition(name)[0]


def inventory():
    """Compact, live view shared by list_tools and the request manifest."""
    from tools.registry import FOLDED_TOOL_GROUPS, get_tool_defs
    from tools.execution_policy import current as current_turn
    session, turn = current(), current_turn()
    names = list(session.catalog) if session else [tool_name(t) for t in get_tool_defs()]
    available, restricted = [], []
    for name in names:
        value, blocked = lookup_definition(name)
        if value:
            available.append(name)
        elif blocked['code'] == 'planning_only':
            restricted.append(name)
    direct = [n for n in session.visible_names if n in available] if session else []
    groups = {group: {'available': len(set(info['tools']) & set(available)),
                      'phase_restricted': len(set(info['tools']) & set(restricted))}
              for group, info in FOLDED_TOOL_GROUPS.items() if set(info['tools']) & set(available + restricted)}
    return {'phase': 'plan' if turn and turn.requirements.planning_only else 'execute',
            'direct_tools': direct, 'on_demand_tools': [n for n in available if n not in direct],
            'phase_restricted_tools': restricted, 'groups': groups,
            'hint': 'direct_tools 对应本次实际 schema；on_demand_tools 用 discover_tools(name=名称) 查询。'
                    'phase_restricted_tools 已存在但暂受阶段限制，换分组无效。'}


def filter_tools(tools):
    """Pin visibility to the same authorization snapshot used by execution."""
    session = current()
    return [t for t in tools if tool_name(t) in session.catalog] if session else tools


def sync_manifest(system, tools):
    """Replace the manifest after all filters, including delivery-only mode."""
    system = re.sub(re.escape(MARKER) + r'.*?' + re.escape(END), '', system, flags=re.S)
    names = list(dict.fromkeys(tool_name(t) for t in tools if tool_name(t)))
    session = current()
    if session:
        session.visible_names = names
    lines = ['本次可直接调用：' + (', '.join(names) if names else '无；本次只说明实际结果与未完成事项。')]
    if 'discover_tools' in names:
        from tools.execution_policy import current as current_turn
        turn = current_turn()
        if turn and turn.requirements.planning_only:
            lines.append('当前为规划阶段：写文件、运行代码和执行任务节点暂受限。工具存在但受限时会返回 planning_only，不代表工具缺失，不要换组重查。')
        from tools.registry import FOLDED_TOOL_GROUPS
        groups = [name for name, group in FOLDED_TOOL_GROUPS.items()
                  if any(definition(n) for n in group['tools'])]
        lines += ['未直接提供 schema 的工具：已知名称时用 discover_tools(name="工具名") 精确查询；'
                  '不确定名称时用 discover_tools(group="分组名") 先看索引，再按名称查询。',
                  '可用分组：' + ', '.join(groups),
                  '取得 schema 后用 execute_advanced_tool(name=工具名,args=参数对象) 执行。'
                  '找不到或被禁用时如实说明，不猜参数、不遍历无关分组。历史提示中的工具列表可能已过期，以本清单和实际 schema 为准。']
    return system + MARKER + '\n' + '\n'.join(lines) + END
