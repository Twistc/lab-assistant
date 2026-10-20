"""Natural confirmation and truthful discovery across persisted workflow phases."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from intelligence.requirements import phase_request
from intelligence.runtime import Service, detach
from personal.context import archive_result
from tools import capabilities, registry
from tools.discover import list_tools
from tools.meta_tools import discover_tools
from tools.task_context import clear_current_topic
import tools.file_tools
import tools.task_v4_tools


PLAN = '请生成学生成绩统计报告。现在先只做任务规划，等待我回复“开始执行”，再实际生成文件。'
CONFIRM = ('开始执行刚才的任务，复用已经创建的任务图。\n'
           '每个节点开始和完成时，分别调用 start_node、complete_node 更新状态。\n'
           '实际运行脚本并核对结果，最后交付生成的文件。')


class PhaseTransitionTests(unittest.TestCase):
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
        self.service = Service(self.root)

    def turn(self, text, request='r1'):
        capabilities.clear()
        return self.service.begin('topic', request, 'general', text, self.workspace, ['global'], threading.Event())

    def test_confirmation_accepts_objects_and_normal_imperatives(self):
        for text in (CONFIRM, '开始执行', '请开始执行刚才的任务。', '现在开始实际执行这个项目。',
                     '好的，那就按刚才的计划执行吧。', '我确认开始执行已有任务。',
                     '请按已经创建的任务图执行。', '继续执行剩下的节点。',
                     '请执行一下刚才的任务。', '现在开始执行第一步。',
                     '按计划执行，不要重新创建任务图。', '计划没问题。请开始执行刚才的任务。'):
            with self.subTest(text=text):
                self.assertEqual(phase_request(text), 'execute')

    def test_questions_quotes_conditions_and_negation_do_not_authorize(self):
        for text in ('不要开始执行刚才的任务。', '请先不要执行，解释一下计划。',
                     '“开始执行刚才的任务”是什么意思？', '开始执行吗？', '开始执行？', '按计划执行?',
                     '开始执行之前需要准备什么？', '开始执行后会发生什么？',
                     '开始执行了没有？', '如果开始执行，是否会生成文件？',
                     '执行结果在哪里', '开始执行的前提是准备好文件',
                     '等我回复开始执行后再运行。', '你刚才说开始执行任务。',
                     '```\n开始执行刚才的任务\n```\n先解释一下。',
                     '> 开始执行刚才的任务\n这句话是什么意思？',
                     '开始执行刚才的任务。不过先不要执行，等我确认。',
                     '开始执行刚才的任务。但不要执行任何任务。',
                     '现在先只做规划，等待我确认后开始执行。'):
            with self.subTest(text=text):
                self.assertNotEqual(phase_request(text), 'execute')

    def test_persisted_plan_accepts_original_user_confirmation_and_opens_tools(self):
        self.turn(PLAN)
        self.service = Service(self.root)
        turn = self.turn(CONFIRM, 'confirm')
        self.assertFalse(turn.requirements.planning_only)
        self.assertEqual(self.service.store.execution_phase('topic')['phase'], 'execute')
        tools = [{'name': n} for n in ('start_node', 'complete_node', 'write_file', 'run_python')]
        self.assertEqual(turn.request_tools(tools), tools)
        self.assertIsNone(turn.before_tool('start_node', {'task_id': 't', 'node_id': 'n'}))

    def test_discovery_reports_existing_tools_restricted_by_phase(self):
        self.turn(PLAN)
        capabilities.begin({'read_file', 'write_file', 'start_node', 'complete_node', 'list_tools'})
        capabilities.sync_manifest('system', [{'name': 'read_file'}, {'name': 'list_tools'}])
        result = discover_tools(name='start_node')
        self.assertEqual(result['code'], 'planning_only')
        self.assertTrue(result['exists'])
        self.assertEqual(result['phase'], 'plan')
        self.assertNotIn('不存在', result['error'])
        self.assertEqual(registry.execute_tool('start_node', {'task_id': 't', 'node_id': 'n'})['code'], result['code'])
        group = discover_tools(group='task_dag_advanced')
        self.assertIn('start_node', [t['name'] for t in group['restricted_tools']])
        inventory = list_tools()
        self.assertEqual(inventory['phase'], 'plan')
        self.assertEqual(inventory['direct_tools'], ['read_file', 'list_tools'])
        self.assertNotIn('write_file', inventory['on_demand_tools'])
        self.assertIn('write_file', inventory['phase_restricted_tools'])

    def test_inventory_uses_request_authorization_and_actual_schema_visibility(self):
        self.turn('查看工具')
        capabilities.begin({'read_file', 'write_file', 'list_tools'})
        capabilities.sync_manifest('system', [{'name': 'read_file'}, {'name': 'list_tools'}])
        inventory = list_tools()
        self.assertIsInstance(inventory, dict)
        self.assertEqual(inventory['direct_tools'], ['read_file', 'list_tools'])
        self.assertIn('write_file', inventory['on_demand_tools'])
        self.assertNotIn('bash', json.dumps(inventory))
        self.assertLess(len(json.dumps(inventory, ensure_ascii=False)), 4000)
        self.assertEqual(discover_tools(name='bash')['code'], 'tool_unavailable')
        self.assertEqual(discover_tools(name='write_file')['tool_count'], 1)

    def test_tool_inventory_is_not_split_into_archive_pages(self):
        personal = Mock()
        personal.store.save_output.return_value = 'archive'
        content = json.dumps({'direct_tools': ['tool-' + str(i) for i in range(1000)]})
        self.assertEqual(archive_result(personal, 'topic', 'call', 'list_tools', content), content)
        personal.store.save_output.assert_not_called()

    def test_finalization_preserves_actual_stop_code_and_known_restriction(self):
        from personal.response_guard import finalize_messages
        from tools.execution import planning_block
        session = capabilities.Capabilities([])
        session.executed('discover_tools', planning_block('start_node'))
        messages = finalize_messages(CONFIRM, [], {}, stop_reason='tool_discovery_stalled',
                                     execution_state={'phase': 'plan', 'last_restriction': session.last_restriction})
        snapshot = json.loads(messages[1]['content'])
        self.assertEqual(snapshot['stop_reason'], 'tool_discovery_stalled')
        self.assertTrue(snapshot['execution_state']['last_restriction']['exists'])
        self.assertEqual(snapshot['execution_state']['last_restriction']['tool'], 'start_node')


if __name__ == '__main__':
    unittest.main()
