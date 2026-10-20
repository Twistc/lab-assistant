"""Fault and positive-path contracts for the October harness audit fixes."""
import io
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch
from urllib.parse import parse_qs, urlsplit

import llm
from llm_cache import LLMCache
from personal.budget import ChatBudget
from intelligence.history import read_run
from intelligence.runtime import Service, detach
from intelligence.store import Store
from tools import execution_policy, file_tools, registry
from tools.spawn_agent import spawn_agent
from tools.task_context import clear_current_topic


def response(protocol='openai', reason='stop', text='complete answer'):
    if protocol == 'anthropic':
        rows = [
            {'type': 'message_start', 'message': {'usage': {'input_tokens': 10}}},
            {'type': 'content_block_delta', 'delta': {'type': 'text_delta', 'text': text}},
            {'type': 'message_delta', 'delta': {'stop_reason': {'stop': 'end_turn', 'length': 'max_tokens'}.get(reason, reason)}, 'usage': {'output_tokens': 5}},
            {'type': 'message_stop'},
        ]
    else:
        rows = [
            {'choices': [{'delta': {'content': text}, 'finish_reason': None}]},
            {'choices': [{'delta': {}, 'finish_reason': reason}]},
            {'choices': [], 'usage': {'prompt_tokens': 10, 'completion_tokens': 5}},
        ]
    return io.BytesIO((''.join('data: ' + json.dumps(row) + '\n\n' for row in rows) + 'data: [DONE]\n\n').encode())


class TransportContracts(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.messages = [{'role': 'user', 'content': 'fixture'}]
        for name in ('llm._log_raw_request', 'llm._log_raw_response', 'public_access.reserve_model_call', 'llm_transport.time.sleep'):
            target = patch(name)
            target.start()
            self.addCleanup(target.stop)

    def generate(self, budget, config, **kwargs):
        call = budget.call(100, 128)
        config.max_tokens = call.max_output
        events = list(call.stream(llm.chat_stream_cached, config, self.messages, **kwargs))
        return events, call

    def test_transport_retries_spend_individual_calls_in_both_protocols(self):
        for protocol in ('openai', 'anthropic'):
            with self.subTest(protocol=protocol):
                budget = ChatBudget(self.root)
                with patch('llm.urllib.request.urlopen', side_effect=[ConnectionResetError('connection reset'), ConnectionResetError('connection reset'), response(protocol)]) as send:
                    events, call = self.generate(budget, llm.LLMConfig(api_key='fixture', protocol=protocol))
                self.assertEqual(send.call_count, 3)
                self.assertEqual(budget.calls, 3)
                self.assertEqual(budget.tokens, 215)  # Two unknown inputs + measured 10/5.
                self.assertEqual([r['error'] for r in call.attempts], [True, True, False])
                self.assertEqual(events[-1]['type'], 'done')

    def test_last_call_never_hides_extra_attempts(self):
        for protocol in ('openai', 'anthropic'):
            with self.subTest(protocol=protocol):
                budget = ChatBudget(self.root)
                budget.max_calls = 1
                with patch('llm.urllib.request.urlopen', side_effect=ConnectionResetError('connection reset')) as send:
                    events, _ = self.generate(budget, llm.LLMConfig(api_key='fixture', protocol=protocol))
                self.assertEqual(send.call_count, 1)
                self.assertEqual((budget.calls, budget.tokens), (1, 100))
                self.assertEqual(events[-1]['type'], 'error')

    def test_cancellation_before_connection_and_between_retries(self):
        for protocol in ('openai', 'anthropic'):
            for initially_cancelled in (True, False):
                with self.subTest(protocol=protocol, initially_cancelled=initially_cancelled):
                    cancel = threading.Event()
                    if initially_cancelled:
                        cancel.set()
                    def fail(*args, **kwargs):
                        cancel.set()
                        raise ConnectionResetError('connection reset')
                    budget = ChatBudget(self.root)
                    with patch('llm.urllib.request.urlopen', side_effect=fail) as send:
                        events, _ = self.generate(budget, llm.LLMConfig(api_key='fixture', protocol=protocol), cancel_event=cancel)
                    expected = 0 if initially_cancelled else 1
                    self.assertEqual(send.call_count, expected)
                    self.assertEqual(budget.calls, expected)
                    self.assertEqual(events[-1]['error'], 'cancelled')

    def test_deadline_caps_socket_timeout_and_stops_the_next_attempt(self):
        budget = ChatBudget(self.root)
        budget.max_seconds = 1
        def fail(*args, **kwargs):
            self.assertLessEqual(kwargs['timeout'], 1)
            budget.started -= 10
            raise TimeoutError('timed out')
        with patch('llm.urllib.request.urlopen', side_effect=fail) as send:
            events, _ = self.generate(budget, llm.LLMConfig(api_key='fixture', request_timeout=120))
        self.assertEqual(send.call_count, 1)
        self.assertEqual(events[-1]['type'], 'error')

    def test_backoff_wait_is_interruptible(self):
        cancel = threading.Event()
        def cancel_during_wait(delay):
            cancel.set()
            return True
        with patch.object(cancel, 'wait', side_effect=cancel_during_wait) as wait, patch('llm.urllib.request.urlopen', side_effect=ConnectionResetError('connection reset')) as send:
            events = list(llm.chat_stream(llm.LLMConfig(api_key='fixture'), self.messages, cancel_event=cancel))
        wait.assert_called_once()
        self.assertEqual(send.call_count, 1)
        self.assertEqual(events[-1]['error'], 'cancelled')

    def test_cache_replay_is_free_but_still_has_a_logical_limit(self):
        budget = ChatBudget(self.root)
        budget.max_calls = 3
        cache = LLMCache(str(self.root / 'cache.db'))
        config = llm.LLMConfig(api_key='fixture', max_tokens=128)
        with patch.object(llm, '_LLM_CACHE_ENABLED', True), patch('llm_cache.get_cache', return_value=cache), patch('llm.urllib.request.urlopen', side_effect=lambda *a, **k: response()) as send:
            first, _ = self.generate(budget, config)
            second, call = self.generate(budget, config)
            self.generate(budget, config)
            with self.assertRaises(ValueError):
                self.generate(budget, config)
        self.assertEqual(send.call_count, 1)
        self.assertEqual((budget.calls, budget.tokens, budget.logical_calls), (1, 15, 3))
        self.assertTrue(second[-1]['cache_hit'])
        self.assertEqual(second[-1]['usage']['total_tokens'], 0)
        self.assertEqual(call.attempts, [])
        self.assertEqual(first[-1]['full_text'], second[-1]['full_text'])

    def test_truncated_filtered_or_interrupted_answers_are_never_cached(self):
        for protocol, reason in [('openai', 'length'), ('openai', 'content_filter'), ('anthropic', 'length')]:
            with self.subTest(protocol=protocol, reason=reason):
                cache = LLMCache(str(self.root / (protocol + reason + '.db')))
                config = llm.LLMConfig(api_key='fixture', protocol=protocol)
                with patch.object(llm, '_LLM_CACHE_ENABLED', True), patch('llm_cache.get_cache', return_value=cache), patch('llm.urllib.request.urlopen', side_effect=lambda *a, **k: response(protocol, reason)) as send:
                    first = list(llm.chat_stream_cached(config, self.messages))
                    second = list(llm.chat_stream_cached(config, self.messages))
                self.assertEqual(send.call_count, 2)
                self.assertEqual(first[-1]['finish_reason'], reason)
                self.assertEqual(second[-1]['finish_reason'], reason)
                self.assertEqual(cache.stats()['entries'], 0)
        with patch('llm.urllib.request.urlopen', return_value=io.BytesIO(b'')):
            self.assertEqual(list(llm.chat_stream(llm.LLMConfig(api_key='fixture'), self.messages))[-1]['finish_reason'], 'interrupted')

    def test_failed_attempt_accounting_is_visible_in_run_history(self):
        service = Service(self.root)
        self.addCleanup(detach)
        turn = service.begin('topic', 'request', 'general', 'hello', self.root, [], threading.Event())
        route = {'selected': 'default', 'model': 'fixture', 'provider': 'fixture', 'reason': 'base'}
        budget = ChatBudget(self.root)
        with patch('llm.urllib.request.urlopen', side_effect=[ConnectionResetError('connection reset'), response()]):
            _, call = self.generate(budget, llm.LLMConfig(api_key='fixture'))
        turn.record_call(route, {'input': 10, 'output': 5}, 1, attempts=call.attempts)
        detail = service.store.run(turn.id, 'topic')
        self.assertEqual(detail['usage_summary']['external_requests'], 2)
        self.assertEqual(detail['usage_summary']['missing_usage_calls'], 1)
        self.assertFalse(detail['usage_summary']['usage_complete'])

    def test_anthropic_completed_text_survives_accounting_tail_loss(self):
        class BrokenTail(io.BytesIO):
            def __next__(self):
                line = self.readline()
                if not line:
                    raise ConnectionResetError('connection reset')
                return line
        lines = [
            {'type': 'message_start', 'message': {'usage': {'input_tokens': 10}}},
            {'type': 'content_block_delta', 'delta': {'type': 'text_delta', 'text': 'complete'}},
            {'type': 'message_delta', 'delta': {'stop_reason': 'end_turn'}},
        ]
        wire = ''.join('data: ' + json.dumps(row) + '\n\n' for row in lines).encode()
        with patch('llm.urllib.request.urlopen', return_value=BrokenTail(wire)) as send:
            events, call = self.generate(ChatBudget(self.root), llm.LLMConfig(api_key='fixture', protocol='anthropic'))
        self.assertEqual(send.call_count, 1)
        self.assertEqual(events[-1]['finish_reason'], 'stop')
        self.assertTrue(events[-1]['usage_incomplete'])
        self.assertNotIn('completion_tokens', events[-1]['usage'])
        self.assertNotIn('output', call.attempts[-1]['usage'])
        self.assertEqual(events[-1]['full_text'], 'complete')

    def test_incomplete_anthropic_tool_arguments_never_execute(self):
        lines = [
            {'type': 'content_block_start', 'index': 0, 'content_block': {'type': 'tool_use', 'id': 'x', 'name': 'write_file'}},
            {'type': 'content_block_delta', 'index': 0, 'delta': {'type': 'input_json_delta', 'partial_json': '{"path":"x"}'}},
        ]
        wire = ''.join('data: ' + json.dumps(row) + '\n\n' for row in lines).encode()
        with patch('llm.urllib.request.urlopen', return_value=io.BytesIO(wire)):
            events = list(llm.chat_stream(llm.LLMConfig(api_key='fixture', protocol='anthropic'), self.messages))
        self.assertFalse(any(e['type'] == 'tool_call' for e in events))
        self.assertEqual(events[-1]['finish_reason'], 'interrupted')

    def test_unknown_usage_accounts_for_tool_arguments(self):
        budget = ChatBudget(self.root)
        def adapter(*args, **kwargs):
            yield {'type': 'tool_call', 'arguments': {'content': 'x' * 500}}
            yield {'type': 'done', 'finish_reason': 'tool_calls', 'usage': {}}
        call = budget.call(100, 1000)
        list(call.stream(adapter, llm.LLMConfig(api_key='fixture'), self.messages))
        self.assertGreaterEqual(budget.tokens, 350)

    def test_anthropic_zero_usage_is_known_and_missing_usage_is_unknown(self):
        self.assertEqual(llm._norm_usage_anthropic({'output_tokens': 0}), {'output_tokens': 0, 'completion_tokens': 0})
        self.assertEqual(llm._norm_usage_anthropic({'input_tokens': False}), {})


class ExecutionFaultContracts(unittest.TestCase):
    def setUp(self):
        clear_current_topic()
        detach()
        self.addCleanup(clear_current_topic)
        self.addCleanup(detach)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        for attr, value in [('path', str(self.workspace)), ('allow_outside', False)]:
            target = patch.object(file_tools._ws, attr, value, create=True)
            target.start()
            self.addCleanup(target.stop)

    def test_bad_optional_configuration_keeps_planning_then_accepts_confirmation(self):
        (self.root / 'intelligence_config.json').write_text('{broken', encoding='utf-8')
        service = Service(self.root)
        turn = service.begin('topic', 'plan', 'general', '先只做规划，等我确认后再执行。', self.workspace, [], threading.Event())
        self.assertEqual(registry.execute_tool('write_file', {'path': 'blocked.txt', 'content': 'x'})['code'], 'planning_only')
        self.assertFalse((self.workspace / 'blocked.txt').exists())
        self.assertEqual(turn.config['routing'], 'off')
        detach()
        service = Service(self.root)
        service.begin('topic', 'confirm', 'general', '开始执行刚才的任务。', self.workspace, [], threading.Event())
        result = registry.execute_tool('write_file', {'path': 'allowed.txt', 'content': 'real work'})
        self.assertNotIn('error', result)
        self.assertEqual((self.workspace / 'allowed.txt').read_text(), 'real work')

    def test_core_policy_works_without_any_optional_turn(self):
        policy = execution_policy.begin(Store(self.root), 'topic', '先只做规划，等我确认。', threading.Event())
        self.assertEqual(registry.execute_tool('execute_advanced_tool', {'name': 'write_file', 'args': {'path': 'x', 'content': 'x'}})['code'], 'planning_only')
        policy.accept('开始执行')
        self.assertNotIn('error', registry.execute_tool('write_file', {'path': 'x', 'content': 'x'}))
        policy.cancel.set()
        self.assertEqual(registry.execute_tool('write_file', {'path': 'y', 'content': 'x'})['code'], 'cancelled')
        self.assertFalse((self.workspace / 'y').exists())

    def test_legacy_steps_cannot_use_shell_even_with_write_flag(self):
        with patch('tools.task_context.get_current_topic', return_value='topic'), patch('db.get_db', return_value=Mock()):
            for command in ['echo proof > escaped.txt', 'python -c "open(\'escaped.txt\',\'w\').write(\'x\')"', 'git status & echo proof > escaped.txt']:
                for allow_write in (False, True):
                    result = spawn_agent([{'action': 'bash', 'args': {'command': command}}], workspace=str(self.workspace), allow_write=allow_write)
                    self.assertFalse(result['ok'])
                    self.assertEqual(result['failed'], 1)
        self.assertFalse((self.workspace / 'escaped.txt').exists())

    def test_legacy_failure_stops_dependent_write_and_success_still_works(self):
        with patch('tools.task_context.get_current_topic', return_value='topic'), patch('db.get_db', return_value=Mock()):
            result = spawn_agent([{'action': 'read_file', 'args': {'path': 'missing.txt'}},
                                  {'action': 'write_file', 'args': {'path': 'dependent.txt', 'content': 'bad'}}],
                                 workspace=str(self.workspace), allow_write=True)
            self.assertEqual((result['succeeded'], result['failed'], result['skipped']), (0, 1, 1))
            self.assertFalse((self.workspace / 'dependent.txt').exists())
            result = spawn_agent([{'action': 'write_file', 'args': {'path': 'good.txt', 'content': 'good'}}],
                                 workspace=str(self.workspace), allow_write=True)
            self.assertTrue(result['ok'])
            self.assertEqual((self.workspace / 'good.txt').read_text(), 'good')
            escaped = spawn_agent([{'action': 'write_file', 'args': {'path': '../outside.txt', 'content': 'bad', 'confirm': True}}],
                                  workspace=str(self.workspace), allow_write=True)
            self.assertFalse(escaped['ok'])

    def test_model_confirmation_cannot_grant_workspace_permission(self):
        external = self.root / 'outside.txt'
        self.assertIn('error', file_tools.write_file(str(external), 'bad', confirm=True))
        self.assertFalse(external.exists())
        with patch.object(file_tools._ws, 'allow_outside', True):
            self.assertTrue(file_tools.write_file(str(external), 'user enabled')['success'])
        self.assertEqual(external.read_text(), 'user enabled')


class HistoryAndEvaluatorContracts(unittest.TestCase):
    def test_decision_provider_failures_remain_visible_in_full_usage_totals(self):
        import copy
        from intelligence.config import DEFAULTS
        from intelligence.jev import decide
        with tempfile.TemporaryDirectory() as temp:
            cfg = copy.deepcopy(DEFAULTS['jev'])
            cfg.update(enabled=True, api_key='fixture')
            budget = ChatBudget(temp)
            result = decide(cfg, 'fixture', 'general', budget, threading.Event(),
                            transport=Mock(side_effect=TimeoutError('fixture')))
            self.assertEqual(result['external_requests'], 1)
            store = Store(temp)
            rid = store.start('topic', 'request', 'general')
            store.event(rid, 'decision', result)
            usage = store.run(rid, 'topic')['usage_summary']
            self.assertEqual(usage['external_requests'], budget.calls)
            self.assertEqual(usage['missing_usage_calls'], 1)
            self.assertFalse(usage['usage_complete'])

    def test_long_run_pagination_covers_snapshot_without_duplicates_or_leaks(self):
        with tempfile.TemporaryDirectory() as temp:
            store = Store(temp)
            rid = store.start('topic', 'request', 'general')
            with store.connect() as c:
                c.executemany('INSERT INTO events(run_id,kind,data,created) VALUES(?,?,?,0)',
                              [(rid, 'tool_execution', '{}')] * 1001 + [(rid, 'model_trace', '{"call":1}')] * 401)
            store.event(rid, 'model_call', {'input_tokens': 10, 'output_tokens': 5})
            first = store.run(rid, 'topic')
            self.assertEqual(first['events'][-1]['kind'], 'model_call')
            self.assertTrue(first['pages']['events']['has_more'])
            store.event(rid, 'after_snapshot', {})
            requested = []
            def fetch(path):
                query = parse_qs(urlsplit(path).query)
                requested.append(path)
                if len(requested) == 1:
                    return first
                return store.run(rid, 'topic', **{key: int(query[key][0]) for key in ('snapshot', 'events_before', 'traces_before')})
            detail = read_run(fetch, '/api/intelligence/run?id=' + rid + '&topic_id=topic')
            self.assertEqual(len(detail['events']), 1002)
            self.assertEqual(len(detail['traces']), 401)
            self.assertEqual(len({r['id'] for r in detail['events']}), 1002)
            self.assertFalse(any(r['kind'] == 'after_snapshot' for r in detail['events']))
            self.assertEqual(detail['usage_summary']['reported_tokens_known'], 15)
            with self.assertRaises(KeyError):
                store.run(rid, 'other-topic', events_before=first['snapshot'])

    def test_translation_gold_checks_meaning_and_not_only_keywords(self):
        from scripts.eval_live_matrix import CHAT_CASES, judge_chat
        case = next(row for row in CHAT_CASES if row['id'] == 'translation')
        for text in ['I study every day.', 'I learn each day.', 'Every day, I study.', 'I study daily.', '“I study every day.”']:
            with self.subTest(positive=text):
                self.assertTrue(all(judge_chat(case, {'response': text}, Path('.')).values()))
        for text in ['I do not study every day.', 'I never study daily.', 'You study every day.',
                     'I studied every day.', 'I will study every day.', 'I sometimes study every day.',
                     'I study every day, except on Sundays.', 'I study every day. This is false.',
                     'Translation: I study every day.', 'I study every other day.', 'Do I study every day?']:
            with self.subTest(negative=text):
                self.assertFalse(all(judge_chat(case, {'response': text}, Path('.')).values()))


if __name__ == '__main__':
    unittest.main()
