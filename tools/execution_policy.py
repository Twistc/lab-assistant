"""Required request policy, independent of optional routing and review setup.

Only the runtime installs this context from user input. Tool arguments cannot
change it. Persistence failure aborts setup instead of granting execution.
"""
import threading

from intelligence.requirements import Requirements, phase_request
from tools.execution import planning_allowed, planning_block

_local = threading.local()


class ExecutionPolicy:
    def __init__(self, store, topic, text, cancel):
        self.store, self.topic, self.cancel = store, topic, cancel
        prior = store.execution_phase(topic)
        self.previous = prior['phase']
        self.signal = phase_request(text)
        self.text = text
        self.requirements = Requirements(text)
        if prior['phase'] == 'plan' and self.signal != 'cancel':
            self.text = prior['source'] + '\n用户补充：' + text
            self.requirements = Requirements.restore(prior['source'], prior.get('requirements', {}))
            self.requirements.update(text)
        self.requirements.planning_only = self.signal == 'plan' or (
            prior['phase'] == 'plan' and self.signal not in {'execute', 'cancel'})
        if self.signal or prior['phase'] == 'plan':
            self._save()

    def _save(self):
        self.store.execution_phase(self.topic, 'plan' if self.requirements.planning_only else 'execute',
                                   self.text, self.requirements.snapshot())

    def accept(self, text):
        previous = self.requirements.planning_only
        self.text += '\n用户补充：' + text
        changed = self.requirements.update(text)
        if phase_request(text) or previous:
            self._save()
        return changed

    def before_tool(self, name, args):
        if self.cancel.is_set():
            return {'error': '本轮已取消', 'code': 'cancelled', 'executed': False}
        if self.requirements.planning_only and not planning_allowed(name, args):
            return planning_block(name)
        return None

    def filter_tools(self, tools):
        if not self.requirements.planning_only:
            return tools
        return [t for t in tools if planning_allowed(t.get('name', (t.get('function') or {}).get('name', '')))]


def begin(store, topic, text, cancel):
    clear()
    policy = ExecutionPolicy(store, topic, text, cancel)
    _local.policy = policy
    return policy


def current():
    return getattr(_local, 'policy', None)


def clear():
    _local.policy = None
