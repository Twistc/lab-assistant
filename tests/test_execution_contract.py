"""Cross-entrypoint invariants: capabilities, policy, results and task phase."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from intelligence.runtime import Service, detach
from intelligence.requirements import Requirements
from tools import capabilities, registry
from tools.task_context import clear_current_topic
import tools.meta_tools


PLAN = '请生成一份报告。现在先只做任务规划，登记后等待我回复“开始执行”，再实际生成文件。'


class ExecutionContractTests(unittest.TestCase):
    def setUp(self):
        clear_current_topic()
        detach()
        self.addCleanup(clear_current_topic)
        self.addCleanup(detach)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        self.service = Service(self.root)

    def turn(self, text='写一篇报告', request='r1', topic='topic'):
        capabilities.clear()
        return self.service.begin(topic, request, 'general', text, self.workspace, ['global'], threading.Event())

    def install(self, name, result):
        fn = Mock(return_value=result)
        self.enterContext(patch.dict(registry._tools, {name: {'fn': fn, 'definition': {
            'name': name, 'description': 'fixture',
            'parameters': {'type': 'object', 'properties': {}}}}}))
        return fn

    @staticmethod
    def forms(name, args):
        return [(name, args),
                ('execute_advanced_tool', {'name': name, 'args': args}),
                ('execute_advanced_tool', {'name': name, 'args': json.dumps(args)}),
                ('execute_advanced_tool', {'name': name, **args})]

    def test_disabled_tool_cannot_execute_directly(self):
        fn = self.install('write_file', {'written': True})
        capabilities.begin(set())
        for name, args in self.forms('write_file', {'path': 'forbidden.txt', 'content': 'x'}):
            result = registry.execute_tool(name, args)
            self.assertEqual(result.get('code'), 'tool_unavailable', result)
        fn.assert_not_called()

    def test_all_call_forms_share_policy_and_one_result_envelope(self):
        payload = {'content': 'evidence', 'sha256': 'fixture'}
        fn = self.install('read_file', payload)
        turn = self.turn('检查一个文件')
        turn.before_tool = Mock(return_value=None)
        turn.tool_result = Mock()
        capabilities.begin({'read_file'})
        for name, args in self.forms('read_file', {'path': 'data.txt'}):
            self.assertEqual(registry.execute_tool(name, args), {'result': payload})
        self.assertEqual(fn.call_count, 4)
        self.assertEqual(turn.before_tool.call_count, 4)
        self.assertEqual(turn.tool_result.call_count, 4)
        for call in turn.before_tool.call_args_list:
            self.assertEqual(call.args, ('read_file', {'path': 'data.txt'}))

    def test_gateway_cannot_bypass_fetch_policy_with_flat_or_json_args(self):
        fn = self.install('web_fetch', 'should not run')
        turn = self.turn()
        capabilities.begin({'web_fetch'})
        for name, args in self.forms('web_fetch', {'url': 'https://www.bing.com/search?q=test'}):
            result = registry.execute_tool(name, args)
            self.assertTrue(result.get('source_lookup_blocked'), result)
        self.assertEqual(turn.page_progress.calls, 0)
        fn.assert_not_called()

    def test_failed_execution_and_bookkeeping_do_not_reset_discovery(self):
        for name, result in [('write_file', {'result': {'ok': False}}),
                             ('run_python', {'result': {'exit_code': 1}}),
                             ('update_task_brief', {'result': {'saved': True}}),
                             ('system_status', {'result': {'status': 'ok'}})]:
            session = capabilities.Capabilities([])
            self.assertTrue(session.lookup(('name', 'missing')))
            self.assertTrue(session.lookup(('name', 'missing')))
            session.executed(name, result)
            self.assertFalse(session.lookup(('name', 'missing')), name)

    def test_planning_phase_is_enforced_at_execution_and_survives_new_turn(self):
        fn = self.install('run_python', {'exit_code': 0})
        self.turn(PLAN)
        capabilities.begin({'run_python'})
        for name, args in self.forms('run_python', {'code': 'print(1)'}):
            self.assertEqual(registry.execute_tool(name, args).get('code'), 'planning_only')
        # Recreate service to simulate a fresh worker after restart.
        self.service = Service(self.root)
        followup = self.turn('再解释一下第二步', request='r2')
        self.assertTrue(followup.requirements.planning_only)
        fn.assert_not_called()
        self.turn('开始执行', request='r3')
        capabilities.begin({'run_python'})
        result = registry.execute_tool('run_python', {'code': 'print(1)'})
        self.assertEqual(result, {'result': {'exit_code': 0}})
        fn.assert_called_once()

    def test_quoted_or_negated_confirmation_does_not_release_planning(self):
        req = Requirements(PLAN)
        req.update('先只做规划，等待我回复“开始执行”再生成文件')
        self.assertTrue(req.planning_only)
        req.update('不要开始执行，先解释一下步骤')
        self.assertTrue(req.planning_only)
        req.update('好的，开始执行')
        self.assertFalse(req.planning_only)

    def test_actual_gateway_sources_are_observed_once_with_the_right_url(self):
        payload = {'kind': 'web_original', 'status': 'ok', 'url': 'https://example.org/article',
                   'requested_url': 'https://example.org/article', 'title': 'Test article',
                   'content': 'A concrete observation from a source. ' * 40}
        self.install('web_fetch', payload)
        for i, (name, args) in enumerate(self.forms('web_fetch', {'url': payload['url']})):
            turn = self.turn(request=f'source-{i}')
            capabilities.begin({'web_fetch'})
            result = registry.execute_tool(name, args)
            self.assertEqual(turn.page_progress.calls, 1)
            self.assertTrue(turn.page_progress.duplicate(payload['url']))
            self.assertEqual(len(turn.evidence_review.ledger.sources), 1)
            self.assertIn('source_context', result['result'])

    def test_failed_tool_cannot_keep_running_or_clear_stop_with_a_later_success(self):
        fail = self.install('run_python', {'exit_code': 1, 'stderr': 'fixture failure'})
        ok = self.install('read_file', 'new evidence')
        self.turn('检查 Python 脚本')
        capabilities.begin({'run_python', 'read_file'})
        for _ in range(3):
            registry.execute_tool('run_python', {'code': 'broken'})
        result = registry.execute_tool('read_file', {'path': 'other.txt'})
        self.assertEqual(result['code'], 'tool_execution_stalled')
        self.assertEqual(fail.call_count, 3)
        ok.assert_not_called()

    def test_new_read_results_allow_long_research_but_identical_reads_are_bounded(self):
        from tools.progress import Progress
        progress = Progress()
        for i in range(40):
            self.assertTrue(progress.observe('read_file', {'offset': i}, {'result': f'page-{i}'}))
        self.assertFalse(progress.stop_reason)
        for i in range(10):
            self.assertFalse(progress.observe('read_file', {'offset': i}, {'result': 'page-39'}))
        self.assertTrue(progress.stop_reason)

    def test_real_different_writes_are_progress_but_repeated_checkpoints_are_not(self):
        from tools.progress import Progress
        progress = Progress()
        for i in range(20):
            self.assertTrue(progress.observe('write_file', {'path': f'{i}.txt', 'content': 'x'}, {'result': 'saved'}))
        for i in range(10):
            self.assertFalse(progress.observe('update_task_brief', {'text': str(i)}, {'result': 'saved'}))
        self.assertTrue(progress.stop_reason)

    def test_memory_reads_allowed_while_planning_but_writes_and_extensions_are_not(self):
        memory = self.install('personal_memory', {'memories': []})
        self.install('mcp_fixture_write', {'written': True})
        turn = self.turn(PLAN)
        capabilities.begin({'personal_memory', 'mcp_fixture_write'})
        self.assertEqual(registry.execute_tool('personal_memory', {'action': 'get'}), {'result': {'memories': []}})
        self.assertEqual(registry.execute_tool('personal_memory', {'action': 'put'})['code'], 'planning_only')
        for action in ([], {}, None):
            self.assertEqual(registry.execute_tool('personal_memory', {'action': action})['code'], 'planning_only')
        self.assertEqual(registry.execute_tool('mcp_fixture_write', {})['code'], 'planning_only')
        memory.assert_called_once()
        self.assertIsNone(capabilities.definition('mcp_fixture_write'))
        self.assertEqual(turn.request_tools([{'name': 'run_python'}, {'name': 'create_task'}]), [{'name': 'create_task'}])

    def test_mcp_tools_use_the_same_capability_snapshot_and_preserve_error_flag(self):
        definition = {'name': 'mcp_fixture_read', 'description': 'fixture', 'parameters': {'type': 'object'}}
        with patch('mcp_client.get_mcp_tool_defs', return_value=[definition]), \
                patch('mcp_client.execute_mcp_tool', return_value={'result': 'value'}) as call:
            capabilities.begin({'mcp_fixture_read'})
            self.assertEqual(tools.meta_tools.discover_tools(name='mcp_fixture_read')['tool_count'], 1)
            self.assertEqual(registry.execute_tool('execute_advanced_tool', {'name': 'mcp_fixture_read'}), {'result': 'value'})
            capabilities.begin(set())
            self.assertEqual(registry.execute_tool('mcp_fixture_read', {})['code'], 'tool_unavailable')
            call.assert_called_once()
        from mcp_client import MCPServer
        server = object.__new__(MCPServer)
        server.name = 'fixture'
        server._call = Mock(return_value={'result': {'isError': True, 'content': [{'type': 'text', 'text': 'failed'}]}})
        self.assertEqual(server.call_tool('read', {})['code'], 'mcp_tool_error')

    def test_two_topics_have_independent_planning_gates_and_cancel_is_explicit(self):
        self.turn(PLAN, topic='a')
        self.assertFalse(self.turn('写一个文件', topic='b').requirements.planning_only)
        self.assertTrue(self.turn('继续解释', request='r2', topic='a').requirements.planning_only)
        self.assertFalse(self.turn('退出规划模式', request='r3', topic='a').requirements.planning_only)

    def test_visibility_and_execution_use_the_same_frozen_enabled_snapshot(self):
        self.install('read_file', 'data')
        self.install('write_file', 'saved')
        capabilities.begin({'read_file'})
        self.assertEqual(capabilities.filter_tools([{'name': 'read_file'}, {'name': 'write_file'}]), [{'name': 'read_file'}])
        self.assertEqual(registry.execute_tool('write_file', {})['code'], 'tool_unavailable')

    def test_latest_requirements_survive_planning_revisions_and_confirmation(self):
        self.turn('写 Word，题目“初稿”，2000字以内。现在先只做任务规划，等待我确认再实际生成文件。')
        revised = self.turn('题目改为“新稿”，1000字以内', request='r2')
        self.assertTrue(revised.requirements.planning_only)
        self.assertEqual(revised.requirements.title, '新稿')
        self.service = Service(self.root)
        confirmed = self.turn('开始执行', request='r3')
        self.assertFalse(confirmed.requirements.planning_only)
        self.assertEqual(confirmed.requirements.title, '新稿')
        self.assertEqual(confirmed.requirements.hard, {'max_chars': 1000})
        self.assertEqual(confirmed.requirements.format, '.docx')

    def test_repair_then_retry_is_not_mistaken_for_an_identical_failure_loop(self):
        from tools.progress import Progress
        progress = Progress()
        for i in range(8):
            progress.observe('run_python', {'path': 'test.py'}, {'result': {'exit_code': 1}})
            self.assertTrue(progress.observe('edit_file', {'path': 'test.py', 'new_text': f'revision-{i}'}, {'result': 'edited'}))
            self.assertFalse(progress.stop_reason)

    def test_archive_pagination_is_progress_but_cannot_reset_discovery(self):
        session = capabilities.Capabilities([])
        session.lookup(('name', 'missing'))
        session.lookup(('name', 'missing'))
        for i in range(40):
            value = {'result': {'ref': 'archive', 'text': f'page-{i}', 'offset': i * 100}}
            self.assertTrue(session.executed('restore_tool_result', value, {'ref': 'archive', 'offset': i * 100}))
            self.assertFalse(session.stop_reason)
        self.assertFalse(session.lookup(('name', 'missing')))
        from tools.progress import Progress
        progress = Progress()
        for i in range(10):
            self.assertFalse(progress.observe('restore_tool_result', {'offset': i},
                                             {'result': {'ref': 'archive', 'text': '', 'offset': i}}))
        self.assertTrue(progress.stop_reason)

    def test_multiaction_reads_do_not_reset_failed_execution_or_count_changed_arguments(self):
        from tools.progress import Progress
        for action in ([], {}, None):
            self.assertTrue(Progress().observe('personal_memory', {'action': action}, {'result': {'status': {}}}))
        for name, action in [('personal_memory', 'get'), ('personal_memory', 'history'), ('project_state', 'get')]:
            with self.subTest(name=name, action=action):
                progress = Progress()
                for i in range(3):
                    progress.observe('run_python', {'path': 'broken.py'}, {'result': {'exit_code': 1}})
                    if i < 2:
                        # New information is progress, but reading cannot repair a failed command.
                        self.assertTrue(progress.observe(name, {'action': action}, {'result': {'value': i}}))
                self.assertTrue(progress.stop_reason)
                repeated = Progress()
                for i in range(11):
                    advanced = repeated.observe(name, {'action': action, 'key': str(i)}, {'result': {'value': 'same'}})
                    self.assertEqual(advanced, i == 0)
                self.assertTrue(repeated.stop_reason)

    def test_legacy_loop_warnings_do_not_leak_into_the_next_request(self):
        import loop_detector
        from tools.task_context import set_current_topic
        set_current_topic('loop-scope')
        for _ in range(12):
            loop_detector.record_call('loop-scope', 'read_file', {}, {'result': 'same'})
        clear_current_topic()
        self.assertIsNone(loop_detector.check_spinning('loop-scope'))


if __name__ == '__main__':
    unittest.main()
