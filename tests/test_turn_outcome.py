import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from personal.turn_outcome import TurnOutcome, append_artifacts


class TurnOutcomeTests(unittest.TestCase):
    def test_created_and_modified_files_survive_a_budget_stop_with_child_links(self):
        with tempfile.TemporaryDirectory() as root:
            old = Path(root, 'old.csv')
            old.write_text('old', encoding='utf-8')
            Path(root, 'untouched.txt').write_text('unchanged', encoding='utf-8')
            turn = TurnOutcome(root, 'child-topic')
            old.write_text('new data', encoding='utf-8')
            Path(root, '成绩[报告].csv').write_text('姓名,成绩\n甲,90', encoding='utf-8')
            turn.record('run_python', {'result': {'ok': True, 'exit_code': 0}})
            files = turn.artifacts()
            self.assertEqual({f['name'] for f in files}, {'old.csv', '成绩[报告].csv'})
            for f in files:
                self.assertEqual(parse_qs(urlsplit(f['url']).query)['topic_id'], ['child-topic'])
            text = append_artifacts(turn.paused_response('Token 预算不足', files), files)
            self.assertIn('成绩\\[报告\\].csv', text)
            self.assertIn('尚未完成最终确认', text)
            self.assertNotIn('工作轮次已用完', text)
            self.assertEqual(append_artifacts(text, files), text)

    def test_failure_reports_no_file_and_keeps_error_across_bookkeeping(self):
        with tempfile.TemporaryDirectory() as root:
            turn = TurnOutcome(root, 'child')
            turn.record('write_file', {'error': '当前对话工作区之外'})
            turn.record('update_task_brief', {'result': {'updated': True}})
            files = turn.artifacts()
            text = turn.paused_response('Token 预算不足', files)
            self.assertEqual(files, [])
            self.assertIn('当前对话工作区之外', text)
            self.assertIn('未检测到', text)

    def test_symlink_targets_and_internal_cache_files_are_not_delivered(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as outside:
            turn = TurnOutcome(root, 'child')
            Path(root, '.secret').write_text('hidden')
            Path(root, '__pycache__').mkdir()
            Path(root, '__pycache__/cache.pyc').write_bytes(b'cache')
            target = Path(outside, 'secret.txt')
            target.write_text('outside')
            try:
                Path(root, 'external.txt').symlink_to(target)
            except OSError:
                pass  # Windows may not grant symlink creation privileges.
            self.assertEqual(turn.artifacts(), [])


if __name__ == '__main__':
    unittest.main()
