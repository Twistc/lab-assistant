"""Local artifact evidence is scoped, versioned, and never external truth."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock

from intelligence.runtime import Service, Turn


class WorkspaceEvidenceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.workspace = self.root / 'workspace'
        self.workspace.mkdir()
        (self.workspace / 'data.csv').write_text('a,b\n1,2\n', encoding='utf-8')
        (self.workspace / 'stats.py').write_text('print(3)', encoding='utf-8')
        (self.workspace / 'report.md').write_text('该虚构样本中两项数值之和为3。', encoding='utf-8')
        self.artifacts = [{'name':n} for n in ('data.csv', 'stats.py', 'report.md')]
        self.turn = Turn(Service(self.root), 't', 'r', 'general', '使用虚构数据计算结果并生成报告', self.workspace, [], threading.Event())
        self.payloads = []
        self.basis = 'local_data'
        self.turn.review_client = Mock(json=Mock(side_effect=self.answer))

    def answer(self, system, payload):
        data = json.loads(payload)
        self.payloads.append(data)
        sources = data['sources']
        refs = [{'source_id':sources[0]['id'], 'span_id':sources[0]['spans'][0]['id']}] if sources else []
        return {'coverage': {'status':'complete', 'basis':'analysis', 'reason':'fixture', 'missing':[]},
                'statements':[{'id':s['id'], 'verdict':'supported', 'basis':self.basis, 'reason':'fixture',
                               'checks':dict.fromkeys(('subject','metric','period','scope'), True), 'evidence':refs}
                              for s in data['statements']]}

    def test_companion_data_and_execution_evidence_reach_reviewer(self):
        self.turn.tool_result({'result':{'exit_code':0}}, 'run_python', {'path':'stats.py'})
        self.turn.review_delivery(self.artifacts)
        self.assertEqual(self.turn.last_evidence['status'], 'reviewed')
        payload = self.payloads[0]
        self.assertEqual([s['kind'] for s in payload['sources']], ['workspace_data'])
        self.assertIn('1,2', payload['sources'][0]['spans'][0]['text'])
        self.assertEqual({a['path'] for a in payload['workspace']['artifacts']}, {'data.csv','stats.py','report.md'})
        self.assertEqual(payload['workspace']['executions'][0]['path'], 'stats.py')
        self.assertTrue(payload['workspace']['executions'][0]['matches_current_file'])

    def test_changed_or_missing_input_invalidates_review_and_old_execution(self):
        self.turn.tool_result({'result':{'exit_code':0}}, 'run_python', {'path':'stats.py'})
        self.turn.review_delivery(self.artifacts)
        (self.workspace / 'data.csv').write_text('a,b\n4,5\n', encoding='utf-8')
        (self.workspace / 'stats.py').write_text('print(9)', encoding='utf-8')
        self.turn.review_delivery(self.artifacts)
        self.assertEqual(len(self.payloads), 2)
        self.assertTrue(self.payloads[0]['sources'])
        self.assertTrue(self.payloads[1]['sources'])
        self.assertNotEqual(self.payloads[0]['sources'][0]['sha256'], self.payloads[1]['sources'][0]['sha256'])
        self.assertFalse(self.payloads[1]['workspace']['executions'][0]['matches_current_file'])
        (self.workspace / 'data.csv').unlink()
        self.turn.review_delivery(self.artifacts)
        self.assertFalse(self.turn.evidence_review.sources)
        self.assertNotEqual(self.turn.last_evidence['status'], 'reviewed')

    def test_local_samples_cannot_certify_external_world_facts(self):
        self.basis = 'external_fact'
        self.turn.review_delivery(self.artifacts)
        self.assertEqual(self.turn.last_evidence['status'], 'needs_revision')
        self.assertIn('外部', str(self.turn.last_evidence['files'][0]['issues']))
        self.turn.evidence_review.cache.clear()
        self.turn.evidence_review.requires_sources = True
        self.basis = 'local_data'
        self.turn.review_delivery(self.artifacts)
        self.assertEqual(self.turn.last_evidence['status'], 'needs_revision')

    def test_report_and_unlisted_or_outside_files_cannot_become_supporting_sources(self):
        (self.workspace / 'secret.json').write_text('{"secret":1}')
        (self.root / 'outside.csv').write_text('private')
        self.turn.review_delivery(self.artifacts + [{'name':'../outside.csv'}])
        self.assertEqual([s['url'] for s in self.payloads[0]['sources']], ['workspace:data.csv'])
        self.assertNotIn('secret.json', json.dumps(self.payloads[0]))
        self.assertNotIn('private', json.dumps(self.payloads[0]))


if __name__ == '__main__':
    unittest.main()
