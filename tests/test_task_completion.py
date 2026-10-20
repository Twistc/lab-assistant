"""Task completion is a database invariant, not a model bookkeeping convention."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from task.dag import DAG
from task.executor import TaskExecutor


class TaskCompletionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dag = DAG('task', db_path=Path(temp.name)/'chat.db')
        self.dag.create_task('test')
        self.dag.create_node('aggregate', node_id='root')
        self.dag.create_node('actual work', parent_id='root', node_id='leaf')
        self.executor = TaskExecutor(self.dag, None, None)

    def set_leaf_done(self):
        with self.dag._conn() as c:
            c.execute("UPDATE task_nodes SET status='done' WHERE id='leaf'")
        c.close()

    def test_finish_aggregates_root_and_snapshot_and_is_idempotent(self):
        self.set_leaf_done()
        self.assertTrue(self.executor.finish_task())
        self.assertEqual({n['status'] for n in self.dag.get_nodes()}, {'done'})
        before = self.dag.get_task()
        self.assertEqual({n['status'] for n in json.loads(before['dag_snapshot'])['nodes']}, {'done'})
        self.assertFalse(self.executor.finish_task())
        self.assertEqual(self.dag.get_task(), before)

    def test_pending_or_failed_leaf_cannot_mark_task_finished(self):
        for state in ('pending', 'running', 'failed', 'blocked', 'split'):
            with self.subTest(state=state):
                with self.dag._conn() as c:
                    c.execute('UPDATE task_nodes SET status=? WHERE id=?', (state, 'leaf'))
                c.close()
                with self.assertRaises(ValueError):
                    self.executor.finish_task()
                self.assertNotEqual(self.dag.get_task()['status'], 'done')
                self.assertEqual(self.dag.get_node('root')['status'], 'pending')

    def test_snapshot_failure_rolls_back_all_state_changes(self):
        self.set_leaf_done()
        with patch.object(self.dag, '_save_snapshot', side_effect=RuntimeError('fixture failure')):
            with self.assertRaises(RuntimeError):
                self.executor.finish_task()
        self.assertEqual(self.dag.get_node('root')['status'], 'pending')
        self.assertIsNone(self.dag.get_task()['finished_at'])

    def test_legacy_done_task_with_pending_root_is_reconciled_without_reflection(self):
        self.set_leaf_done()
        self.dag.update_task_status('done')
        self.assertFalse(self.executor.finish_task())
        self.assertEqual(self.dag.get_node('root')['status'], 'done')
        self.assertTrue(all(n['status'] == 'done' for n in json.loads(self.dag.get_task()['dag_snapshot'])['nodes']))

    def test_repeated_finish_refreshes_legacy_file_without_repeating_reflection(self):
        from tools import task_v4_tools

        self.set_leaf_done()
        with self.dag._conn() as c:
            c.execute("UPDATE task_instances SET topic_id='topic' WHERE id='task'")
        c.close()
        self.dag.update_task_status('done')
        finished_at = self.dag.get_task()['finished_at']
        saved_path = Path(self.dag.save_to_file('topic'))
        self.assertEqual(json.loads(saved_path.read_text(encoding='utf-8'))['tree']['status'], 'pending')
        with patch.object(task_v4_tools, 'DAG', return_value=self.dag), \
             patch.object(task_v4_tools, 'WorkMemory', return_value=None), \
             patch.object(task_v4_tools, 'AttentionFocus', return_value=None), \
             patch.object(task_v4_tools, '_get_memory_store', return_value=None), \
             patch.object(task_v4_tools, 'reflect_and_sediment') as reflect:
            for _ in range(2):
                self.assertTrue(task_v4_tools.finish_task('task')['already_finished'])
                saved = json.loads(saved_path.read_text(encoding='utf-8'))
                self.assertTrue(all(node['status'] == 'done' for node in saved['nodes']))
                self.assertEqual(saved['task']['finished_at'], finished_at)
            reflect.assert_not_called()


if __name__ == '__main__':
    unittest.main()
