import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from intelligence.requirements import Requirements
from intelligence.runtime import Service, Turn
from personal.context import archive_result
from tools import capabilities, registry
from tools.meta_tools import discover_tools, execute_advanced_tool
from tools.task_context import clear_current_topic
from task.dag import DAG
from task.executor import TaskExecutor
from task.planner import structured_plan
from task.work_memory import WorkMemory
from task.attention_focus import AttentionFocus


REQUEST = '''请完成学生成绩统计项目：生成 students.csv，编写 Python 脚本 stats.py，运行生成 report.md 统计报告，再核对文件。
现在先只做任务规划：实际调用 create_task 登记节点和依赖。登记后等待我回复“开始执行”，再实际生成文件。'''
NODES = [{'id': 'data', 'task': '生成学生成绩 CSV', 'dependencies': []},
         {'id': 'script', 'task': '编写统计脚本', 'dependencies': []},
         {'id': 'run', 'task': '运行脚本生成报告', 'dependencies': ['data', 'script']},
         {'id': 'check', 'task': '核对结果并交付', 'dependencies': ['run']}]


class ToolCapabilitiesTests(unittest.TestCase):
    def setUp(self):
        clear_current_topic()
        self.addCleanup(clear_current_topic)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.workspace = self.root/'workspace'
        self.workspace.mkdir()

    def turn(self, text):
        return Turn(Service(self.root), 'test', 'request', 'general', text, self.workspace, ['global'], threading.Event())

    def test_engineering_report_keeps_task_tools_and_plan_does_not_require_future_files(self):
        tools = [{'name': n} for n in ('write_document','create_task','get_task_dag','discover_tools','execute_advanced_tool')]
        turn = self.turn(REQUEST)
        self.assertTrue(turn.requirements.document)
        self.assertEqual(turn.request_tools(tools), tools[1:])
        report = turn.verify([])
        self.assertEqual(report['coverage_gaps'], [])
        self.assertNotIn('文档流程', turn.context())
        self.assertIn('"phase": "plan"', turn.context())

    def test_explicit_tool_survives_compact_document_profile(self):
        turn = self.turn('写一篇文章，调用 get_mindmap 查看现有思维导图。')
        self.assertTrue(turn.compact_document)
        tools = [{'name': 'write_document'}, {'name': 'get_mindmap'}, {'name': 'book_read_page'}]
        self.assertEqual(turn.request_tools(tools), tools[:2])
        turn = self.turn('写一篇文章')
        turn.accept_user_input('补充：调用 get_mindmap 查看现有思维导图')
        self.assertEqual(turn.request_tools(tools), tools[:2])

    def test_plan_confirmation_reactivates_artifact_checks(self):
        req = Requirements(REQUEST)
        self.assertTrue(req.planning_only)
        self.assertEqual(req.specs([]), ([], []))
        req.update('开始执行')
        self.assertFalse(req.planning_only)
        self.assertTrue(req.specs([])[1])
        self.assertFalse(Requirements('请生成一份项目计划报告，2000字以内').planning_only)
        for text in ('先只做项目计划书，2000字以内，等待我确认再实施',
                     '现在先只写规划报告，等待审核后再实施'):
            req = Requirements(text)
            self.assertFalse(req.planning_only, text)
            self.assertTrue(req.specs([])[1], text)

    def test_manifest_matches_filtered_tools_and_finalization_clears_it(self):
        system = capabilities.sync_manifest('system', [{'name': 'create_task'}, {'name': 'write_file'}])
        system = capabilities.sync_manifest(system, [{'type': 'function', 'function': {'name': 'write_file'}}])
        self.assertNotIn('create_task', system)
        self.assertEqual(system.count(capabilities.MARKER), 1)
        self.assertIn('write_file', system)
        self.assertNotIn('write_file', capabilities.sync_manifest(system, []))

    def test_named_discovery_and_gateway_reach_hidden_resident_tool(self):
        fn = Mock(return_value={'created': True})
        definition = {'name': 'create_task', 'description': 'Create', 'parameters': {'type': 'object', 'properties': {'request': {'type': 'string'}}, 'required': ['request']}}
        with patch.dict(registry._tools, {'create_task': {'fn': fn, 'definition': definition}}):
            capabilities.begin({'create_task'})
            result = discover_tools(name='create_task')
            self.assertEqual(result['tools'][0]['parameters']['required'], ['request'])
            self.assertEqual(execute_advanced_tool('create_task', {'request': 'test'})['result'], {'created': True})
            fn.assert_called_once_with(request='test')

    def test_disabled_tool_cannot_be_discovered_or_executed_through_gateway(self):
        fn = Mock()
        definition = {'name': 'create_task', 'description': 'Create', 'parameters': {}}
        with patch.dict(registry._tools, {'create_task': {'fn': fn, 'definition': definition}}):
            capabilities.begin(set())
            self.assertEqual(discover_tools(name='create_task')['code'], 'tool_unavailable')
            self.assertEqual(execute_advanced_tool('create_task', {})['code'], 'tool_unavailable')
            fn.assert_not_called()

    def test_discovery_is_bounded_but_successful_actions_reset_the_phase(self):
        session = capabilities.Capabilities([])
        for index in range(6):
            self.assertTrue(session.lookup(('group', str(index))))
        self.assertFalse(session.lookup(('group', 'seventh')))
        session.executed('restore_tool_result', {'result': 'schema'})
        self.assertTrue(session.stop_reason)
        session.executed('create_task', {'error': 'failed'})
        self.assertTrue(session.stop_reason)
        session.executed('create_task', {'result': {'task_id': 'saved'}})
        self.assertTrue(session.stop_reason)  # A stopped request cannot resume through another tool in the batch.
        session = capabilities.Capabilities([])
        self.assertTrue(session.lookup(('name', 'start_node')))
        self.assertTrue(session.lookup(('name', 'start_node')))
        session.executed('create_task', {'result': {'task_id': 'saved'}})
        self.assertFalse(session.stop_reason)
        self.assertTrue(session.lookup(('name', 'start_node')))
        self.assertTrue(session.lookup(('name', 'start_node')))
        self.assertFalse(session.lookup(('name', 'start_node')))

    def test_schema_is_not_archived_into_partial_json_pages(self):
        personal = Mock()
        content = json.dumps({'tools': [{'name':'test','parameters':{'description':'x'*5000}}]})
        self.assertEqual(archive_result(personal, 't', 'c', 'discover_tools', content), content)
        personal.store.save_output.assert_not_called()

    def test_invalid_discovery_arguments_cannot_escape_loop_guard(self):
        capabilities.begin()
        self.assertEqual(discover_tools(name=['create_task'])['code'], 'invalid_discovery_query')
        self.assertEqual(discover_tools()['code'], 'invalid_discovery_query')
        self.assertEqual(discover_tools(name='create_task', group='task_management')['code'], 'tool_discovery_stalled')

    def test_group_index_is_small_and_thread_context_is_cleared(self):
        import tools.task_v4_tools
        capabilities.begin()
        index = discover_tools(group='task_dag_advanced')
        self.assertTrue(index['tools'])
        self.assertTrue(all('parameters' not in t for t in index['tools']))
        self.assertLess(len(json.dumps(index, ensure_ascii=False)), 4000)
        clear_current_topic()
        self.assertIsNone(capabilities.current())

    def test_graph_matches_parallel_dependencies_in_rendering_and_scheduler(self):
        path = self.root/'task.db'
        dag = DAG('test-task', db_path=path)
        executor = TaskExecutor(dag, WorkMemory('test-task', db_path=path), AttentionFocus(), None)
        executor.init_task('Student statistics', plan=structured_plan(NODES))
        rows = {n['task']: n for n in dag.get_nodes() if n['parent_id']}
        data, script, run, check = [rows[n['task']] for n in NODES]
        self.assertEqual(set(json.loads(run['dependencies'])), {data['id'], script['id']})
        self.assertEqual(json.loads(check['dependencies']), [run['id']])
        self.assertEqual({(e['source'], e['target']) for e in dag.get_edges()},
                         {(data['id'],run['id']), (script['id'],run['id']), (run['id'],check['id'])})
        ready = {n['id'] for n in dag.get_runnable_nodes() if n['parent_id']}
        self.assertEqual(ready, {data['id'], script['id']})

    def test_invalid_graph_is_rejected_before_creating_task(self):
        import tools.task_v4_tools as task_tools
        for nodes in ([{'id':'a','task':'A','dependencies':['missing']}],
                      [{'id':'a','task':'A','dependencies':['b']},{'id':'b','task':'B','dependencies':['a']}],
                      [{'id':'a','task':'A','dependencies':[]},{'id':'a','task':'B','dependencies':[]}]):
            with patch.object(task_tools, '_get_active_topic_id', return_value=None), patch.object(task_tools, 'DAG') as dag:
                result = task_tools.create_task('test', nodes=nodes)
                self.assertEqual(result['code'], 'invalid_task_plan')
                dag.assert_not_called()


if __name__ == '__main__':
    unittest.main()
