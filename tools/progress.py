"""Bound repeated failures and unchanged observations without limiting useful reads."""
import hashlib
import json

from .execution import result_failed, result_value

BOOKKEEPING = frozenset({'discover_tools', 'update_task_brief', 'write_draft',
                        'system_status', 'current_topic', 'list_tools', 'continue_task'})
WRITES = frozenset({'write_file', 'edit_file', 'write_document', 'write_workbook', 'retitle_document', 'create_task',
                    'insert_dag_node', 'remove_dag_node', 'update_node_deps', 'complete_node', 'finish_task',
                    'start_node', 'delegate_task'})
WRITE_ACTIONS = {'personal_memory': {'put', 'forget'}, 'project_state': {'create', 'attach', 'update'}}
VOLATILE = frozenset({'elapsed_ms', 'elapsed_seconds', 'timestamp', 'updated_at', 'created_at', 'retrieved_at',
                      'request_id', 'call_id', 'source_context', 'progress'})


def stable(value):
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k not in VOLATILE}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def digest(value):
    return hashlib.sha256(json.dumps(stable(value), sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


class Progress:
    def __init__(self):
        self.seen = set()
        self.failures = {}
        self.stalled = 0
        self.stop_reason = ''

    def observe(self, name, args, result):
        if self.stop_reason:
            return False
        failed = result_failed(result)
        call_key = digest([name, args])
        if failed:
            self.failures[call_key] = self.failures.get(call_key, 0) + 1
            if self.failures[call_key] >= 3:
                self.stop_reason = '同一工具和参数已失败三次，停止重复尝试；保留已有成果并说明需要修正的条件'
        else:
            self.failures.pop(call_key, None)
        # A successful changed write counts; repeated reads require new data.
        # Bookkeeping never erases a failure or discovery loop.
        value = result_value(result)
        if name == 'restore_tool_result' and isinstance(value, dict):
            # New archive pages are legitimate data progress; changing only an
            # offset at EOF is not. Discovery has its own independent counter.
            value = {'ref': value.get('ref'), 'text': value.get('text', '')}
        action = args.get('action')
        writes = name in WRITES or (isinstance(action, str) and action in WRITE_ACTIONS.get(name, ()))
        key = digest([name, args if writes else None, value])
        progress = not failed and name not in BOOKKEEPING and key not in self.seen
        if name == 'restore_tool_result' and isinstance(value, dict) and not value['text']:
            progress = False
        if progress:
            self.seen.add(key)
            self.stalled = 0
            if writes:
                self.failures.clear()  # A real repair allows the same check to run again.
        else:
            self.stalled += 1
        if self.stalled >= 10:
            self.stop_reason = self.stop_reason or '连续十次工具调用没有新的可用结果或实际操作，已停止重复执行；请说明阻塞和已有成果'
        return progress
