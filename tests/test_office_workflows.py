from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock, patch

from openpyxl import load_workbook

from intelligence.evidence_review import EvidenceReview
from intelligence.runtime import Service, Turn
from intelligence.search_quality import assess
from personal.budget import ChatBudget
from task.dag import DAG
from tools.document_tools import write_workbook
from tools.file_tools import set_workspace


class OfficeWorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.ws = self.root / 'workspace'
        self.ws.mkdir()
        set_workspace(str(self.ws))
        self.addCleanup(set_workspace, None)

    def test_workbook_readback_replacement_and_rejected_revision(self):
        sheets = [{'name': '工单', 'headers': ['项目', '成本'], 'rows': [['=原文', 32], ['汇总', {'formula': '=SUM(B2:B2)'}]]},
                  {'name': '空模板', 'headers': ['负责人'], 'rows': []}]
        first = write_workbook('sub/工单.xlsx', sheets)
        path = self.ws / 'sub/工单.xlsx'
        book = load_workbook(path, read_only=True)
        try:
            self.assertEqual(book.sheetnames, ['工单', '空模板'])
            self.assertEqual(book['工单']['A2'].data_type, 's')
            self.assertEqual(book['工单']['B3'].data_type, 'f')
            self.assertEqual(list(book['空模板'].values), [('负责人',)])
        finally:
            book.close()
        original = path.read_bytes()
        with self.assertRaises(ValueError):
            write_workbook('sub/工单.xlsx', sheets, expected_sha256='old')
        sheets[0]['rows'][1][1] = {'formula': '=#REF!'}
        with self.assertRaises(ValueError):
            write_workbook('sub/工单.xlsx', sheets, expected_sha256=first['sha256'])
        self.assertEqual(path.read_bytes(), original)
        sheets[0]['rows'] = []
        self.assertNotEqual(write_workbook('sub/工单.xlsx', sheets, first['sha256'])['sha256'], first['sha256'])

    def test_user_columns_are_checked_even_if_the_model_skips_its_checklist(self):
        turn = Turn(Service(self.root), 't', 'r', 'general', '设计一个 Excel，表头为日期、事项、负责人。', self.ws, [], threading.Event())
        artifacts = [{'name': '工单.xlsx'}]
        self.assertEqual(turn.check_delivery([])['status'], 'unverified')
        first = write_workbook('工单.xlsx', [{'name': '工单', 'headers': ['日期', '事项'], 'rows': []}])
        report = turn.check_delivery(artifacts)
        self.assertEqual(report['status'], 'failed')
        self.assertIn('负责人', str(report['files'][0]['errors']))
        write_workbook('工单.xlsx', [{'name': '工单', 'headers': ['日期', '事项', '负责人'], 'rows': []}], first['sha256'])
        self.assertEqual(turn.check_delivery(artifacts)['status'], 'contract_pass')

    def test_irrelevant_page_never_supplies_evidence_to_a_permissive_critic(self):
        from tests.test_task_quality import review_answer
        task = '联网搜资料写一份关于计算机的文档'
        review = EvidenceReview(task)
        bad = {'result': {'status': 'ok', 'kind': 'web_original', 'url': 'https://example.org/travel', 'content': '春季赏花旅游景区门票。'*25}}
        review.observe('web_fetch', {'url': bad['result']['url']}, bad)
        self.assertEqual(bad['result']['status'], 'off_topic')
        self.assertNotIn('content', bad['result'])
        self.assertFalse(review.sources)
        (self.ws / 'doc.md').write_text('该行业的就业率为99%。', encoding='utf-8')
        client = Mock()
        client.json.side_effect = lambda _, data: review_answer(data, 'analysis', 'general_knowledge')
        checked = review.review(self.ws, ['doc.md'], client)
        self.assertEqual(checked['status'], 'needs_revision')
        self.assertEqual(checked['files'][0]['coverage']['status'], 'partial')

    def test_sample_rows_must_be_labeled_in_the_file(self):
        turn = Turn(Service(self.root), 't', 'r', 'general', '做一个 Excel，给两行明确标注为示例的数据。', self.ws, [], threading.Event())
        book = [{'name':'工作', 'headers':['负责人'], 'rows':[['甲'],['乙']]}]
        artifact = [{'name':'工作.xlsx'}]
        first = write_workbook('工作.xlsx', book)
        self.assertEqual(turn.check_delivery(artifact)['status'], 'failed')
        book[0]['name'] = '工作（示例）'
        write_workbook('工作.xlsx', book, first['sha256'])
        self.assertEqual(turn.check_delivery(artifact)['status'], 'contract_pass')

    def test_specific_terms_locate_a_cross_language_quote_and_generic_results_stay_leads(self):
        from intelligence.search_quality import subject_matches
        query = 'Python collections deque 官方文档'
        generic = {'title': 'Python documentation', 'url': 'https://example.org', 'snippet': 'Python 入门教程'}
        specific = {**generic, 'title': 'Python collections.deque documentation'}
        self.assertEqual(assess(query, [generic, specific])['items'], [specific])
        self.assertTrue(subject_matches('写关于计算机数据结构的 Word，用 Python 的 deque 作例子',
                                        'To implement a queue, use collections.deque.'))
        self.assertFalse(subject_matches('写关于计算机的 Word', 'This article discusses word puzzles.'))

    def test_each_alternative_condition_requires_its_own_supported_verdict(self):
        from intelligence.evidence_review import statements_for
        text = '如果断电、或者关闭了文件，未保存的数据都无法恢复。'
        claims = statements_for([{'id':'p1', 'text':text}])
        self.assertEqual([c['text'] for c in claims],
                         ['如果断电，未保存的数据都无法恢复。', '如果关闭了文件，未保存的数据都无法恢复。'])
        self.assertTrue(all(c['original'] == text for c in claims))
        review = EvidenceReview('只解释两个条件')
        content = '断电可能使未保存的数据丢失。'
        review.sources['src'] = {'id':'src','kind':'web_original','content':content,'sha256':'hash','url':'https://example.org'}
        span = {'s': {'source_id':'src','start':0,'end':len(content)}}
        checks = {k:True for k in ('subject','metric','period','scope')}
        raw = {'coverage':{'status':'complete','reason':'test'}, 'statements':[
            {'id':c['id'],'verdict':'supported','basis':'external_fact','checks':checks,
             'evidence':[{'source_id':'src','span_id':'s'}]} for c in claims]}
        self.assertEqual([r['verdict'] for r in review._check(raw, claims, span)[0]], ['insufficient','insufficient'])

    def test_web_document_blocks_writing_until_an_original_is_read(self):
        turn = Turn(Service(self.root), 't', 'r', 'general', '请联网写一份关于计算机的 Word 文档', self.ws, [], threading.Event())
        from tools.registry import execute_tool
        args = {'path': 'report.docx', 'title': '计算机', 'paragraphs': ['报告正文']}
        with patch('intelligence.runtime.current', return_value=turn):
            for name, params in [('write_document', args), ('execute_advanced_tool', {'name':'write_document', 'args':args})]:
                self.assertEqual(execute_tool(name, params)['code'], 'source_required')
                self.assertFalse((self.ws / 'report.docx').exists())
            # A file from some other generation route still gets a failed delivery check.
            from tests.test_task_quality import docx
            docx(self.ws / 'other.docx', ['计算机', '无来源的声明'])
            report = turn.check_delivery([{'name':'other.docx'}])
            self.assertEqual(report['status'], 'unverified')
            self.assertTrue(report['source_gap'])
            turn.tool_result({'result': {'kind':'web_original', 'status':'ok', 'url':'https://example.org/cpu',
                                         'content':'计算机处理器承担运算工作。' * 12}}, 'web_fetch', {'url':'https://example.org/cpu'})
            self.assertTrue(execute_tool('write_document', args)['result']['ok'])

    def test_new_discovered_page_after_a_stall_still_respects_the_hard_cap(self):
        turn = Turn(Service(self.root), 't', 'r', 'general', '请联网写关于计算机的文档', self.ws, [], threading.Event())
        progress = turn.page_progress
        untried = 'https://example.org/computer'
        turn.evidence_review.ledger.leads[untried] = {'url': untried}
        progress.calls = progress.stalled = progress.max_stalled
        self.assertIsNone(turn.before_tool('web_fetch', {'url':untried}))
        self.assertTrue(turn.before_tool('web_fetch', {'url':'https://example.org/guess'})['source_lookup_blocked'])
        progress.calls = progress.max_fetches
        self.assertTrue(turn.before_tool('web_fetch', {'url':untried})['source_lookup_blocked'])

    def test_invalid_insert_and_revised_parent_dependency(self):
        dag = DAG('g', str(self.root / 'tasks.db'))
        dag.create_task('执行')
        a = dag.create_node('前置')['id']
        b = dag.create_node('中间')['id']
        dag.set_status(b, 'running')
        step = dag.split_node(b, ['子步骤'])[0]['id']
        dag.update_dependencies(b, [a])
        with self.assertRaises(ValueError):
            dag.set_status(step, 'running')
        n = len(dag.get_nodes())
        with self.assertRaises(ValueError):
            dag.insert_node(parent_id=b, task_text='错误插入', dependencies=[b])
        self.assertEqual(len(dag.get_nodes()), n)
        dag.update_dependencies(b, [])
        dag.set_status(step, 'running')
        self.assertEqual(dag.get_node(step)['status'], 'running')

    def test_final_review_can_spend_one_remaining_call(self):
        from intelligence.review_client import ReviewClient, ReviewDeferred
        from llm import LLMConfig
        turn = Turn(Service(self.root), 't', 'r', 'general', '联网写文档', self.ws, [], threading.Event())
        budget = ChatBudget(self.root)
        budget.calls = budget.max_calls - 1
        def stream(*args, **kwargs):
            yield {'type': 'text_delta', 'delta': '{"checked":true}'}
            yield {'type': 'done', 'finish_reason': 'stop', 'usage': {'prompt_tokens': 10, 'completion_tokens': 8}}
        client = ReviewClient(turn, LLMConfig(api_key='fixture'), budget, stream)
        with self.assertRaises(ReviewDeferred):
            client.json('review', 'evidence')
        client.delivery_only = True
        self.assertTrue(client.json('review', 'evidence')['checked'])
        self.assertEqual(budget.calls, budget.max_calls)
        with self.assertRaises(ReviewDeferred):
            client.json('review', 'evidence')

    def test_split_rollback_forward_dependencies_and_transitive_rework(self):
        dag = DAG('t', str(self.root / 'tasks.db'))
        dag.create_task('核验后交付')
        a = dag.create_node('核验')['id']
        b = dag.create_node('交付', dependencies=[a])['id']
        with self.assertRaises(ValueError):
            dag.set_status(b, 'running')
        with self.assertRaises(ValueError):
            dag.update_dependencies(a, [b])
        dag.set_status(a, 'running')
        with self.assertRaises(ValueError):
            dag.split_node(a, [{'task': 'A'}, {'task': 'B', 'dependencies': ['missing']}])
        self.assertEqual(dag.get_children(a), [])
        self.assertEqual(dag.get_node(a)['status'], 'running')
        later, first = dag.split_node(a, [{'id': 'later', 'task': '复核', 'dependencies': ['first']}, {'id': 'first', 'task': '取证'}])
        self.assertEqual([n['id'] for n in dag.get_runnable_nodes()], [first['id']])
        for nid in (first['id'], later['id'], b):
            dag.set_status(nid, 'running')
            dag.set_status(nid, 'done', result='v1')
        dag.complete_task()
        dag.rework([first['id']])
        self.assertEqual(dag.get_node(b)['status'], 'pending')
        self.assertIsNone(dag.get_node(later['id'])['result'])
        self.assertEqual([n['id'] for n in dag.get_runnable_nodes()], [first['id']])
        for nid in (first['id'], later['id']):
            dag.set_status(nid, 'running')
            dag.set_status(nid, 'done', result='v2')
        self.assertEqual([n['id'] for n in dag.get_runnable_nodes()], [b])

    def test_skill_can_be_read_from_a_fresh_workspace(self):
        from skills_scanner import build_skill_index
        from tools.registry import execute_tool
        skills = self.root / 'skills'
        skills.mkdir()
        (skills / 'csv.md').write_text('---\nname: CSV流程\n---\n按列求和', encoding='utf-8')
        with patch('skills_scanner.SKILLS_DIR', str(skills)):
            self.assertIn('csv', build_skill_index())
            result = execute_tool('read_skill', {'id':'csv'})
            self.assertIn('按列求和', result['result']['content'])
            self.assertIn('error', execute_tool('read_skill', {'id':'../csv'}))

    def test_an_old_relevant_memory_beats_unrelated_recent_items(self):
        from personal.context import context_payload
        from personal.store import PersonalStore
        from research.store import Store
        personal = PersonalStore(Store(self.root / 'personal.db'))
        value = '我的工单报表使用大字号'
        personal.put_memory('t', 'font', value, scope='global', evidence=value)
        for n in range(13):
            value = f'偏好颜色{n}'
            personal.put_memory('t', f'color{n}', value, scope='global', evidence=value)
        chosen = context_payload(personal, 'new', query='做工单报表')['memories']
        self.assertEqual(chosen[0]['key'], 'font')
        self.assertLessEqual(len(chosen), 12)
