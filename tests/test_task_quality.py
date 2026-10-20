import copy
import json
from pathlib import Path
import tempfile
import threading
import unittest
import zipfile
from unittest.mock import Mock, patch
from xml.sax.saxutils import escape

from intelligence.config import DEFAULTS
from intelligence.evidence_review import EvidenceReview
from intelligence.requirements import Requirements
from intelligence.runtime import Service, Turn
from intelligence.search_quality import SearchProgress, assess
from personal.budget import ChatBudget


def docx(path, paragraphs):
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('word/document.xml', '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>' +
            ''.join('<w:p><w:r><w:t>' + escape(p) + '</w:t></w:r></w:p>' for p in paragraphs) + '</w:body></w:document>')


def review_answer(payload, verdict='analysis', basis='advice', evidence=None, checks=None, coverage=None):
    data = json.loads(payload)
    return {'coverage': coverage or {'status': 'complete', 'basis': 'analysis', 'reason': 'fixture coverage', 'missing': []},
            'statements': [{'id': s['id'], 'verdict': verdict, 'basis': basis, 'reason': 'fixture judgment',
                'evidence': evidence or [], 'checks': checks if checks is not None else {k: True for k in ('subject','metric','period','scope')}}
                for s in data['statements']]}


class TaskQualityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name); self.workspace = self.root/'workspace'; self.workspace.mkdir()
        self.service = Service(self.root)

    def turn(self, text='帮我写一个文档，字数两千字以内，文档题目是，计算机2026年就业情况'):
        return Turn(self.service, 'topic', 'request', 'general', text, self.workspace, ['global'], threading.Event())

    def test_explicit_requirements_checked_even_without_declare(self):
        turn = self.turn(); docx(self.workspace/'report.docx', ['计算机2026年就业情况', '文'*2100])
        (self.workspace/'build_doc.py').write_text('print(1)')
        report = turn.verify([{'name':'report.docx'}, {'name':'build_doc.py'}])
        self.assertEqual(report['status'], 'failed')
        self.assertEqual(report['contract_count'], 1)
        self.assertIn('max_chars=2000', str(report['files']))
        self.assertEqual(report['files'][1]['purpose'], 'auxiliary')

    def test_upper_bound_does_not_invent_minimum_and_checks_title(self):
        turn = self.turn(); docx(self.workspace/'report.docx', ['计算机2026年就业情况', '文'*1500])
        report = turn.verify([{'name':'report.docx'}])
        self.assertEqual(report['files'][0]['status'], 'contract_pass')
        self.assertNotIn('min_chars',report['automatic_requirements'][0])
        docx(self.workspace/'report.docx', ['错误标题', '文'*1500])
        self.assertEqual(turn.verify([{'name':'report.docx'}])['status'], 'failed')

    def test_missing_requested_word_file_never_passes_as_markdown_or_empty(self):
        turn = self.turn('写一个Word文档，2000字以内')
        self.assertEqual(turn.verify([])['status'], 'unverified')
        (self.workspace/'report.md').write_text('draft', encoding='utf-8')
        report = turn.verify([{'name':'report.md'}])
        self.assertEqual(report['status'], 'unverified')
        self.assertTrue(report['coverage_gaps'])
        docx(self.workspace/'report.docx', ['文档', '正文'])
        self.assertEqual(turn.verify([{'name':'report.docx'}])['status'], 'contract_pass')
        self.assertFalse(Requirements('Word是什么，怎么使用？').document)
        self.assertTrue(Requirements('写一篇文章，题目是《如何学习Python》').document)

    def test_consumed_user_change_updates_bounds_without_model_weakening(self):
        turn = self.turn('写文档，2000字以内，标题是《初稿》')
        declared = {'path':'report.docx','evidence':turn.text,'max_chars':2000,'required_title':'初稿'}
        turn.service.store.contract(turn.id, declared)
        turn.accept_user_input('字数改为3000字以内，标题改为《修订稿》')
        docx(self.workspace/'report.docx', ['修订稿','文'*2400])
        report = turn.verify([{'name':'report.docx'}])
        self.assertEqual(report['status'], 'contract_pass')
        self.assertEqual(report['automatic_requirements'][0]['max_chars'],3000)
        turn.tool_result({'result':'放宽到9999字'},'web_fetch',{'url':'https://example.org'})
        self.assertEqual(turn.requirements.hard['max_chars'],3000)

    def test_ambiguous_and_multiple_documents_never_get_arbitrary_bounds(self):
        req = Requirements('写一篇文档，一千字')
        specs, gaps = req.specs([{'name':'report.docx'}])
        self.assertNotIn('min_chars',specs[0]); self.assertNotIn('max_chars',specs[0])
        self.assertFalse(gaps)
        req = Requirements('写两个文档，各有不同要求，一篇最多1000字，另一篇最多2000字')
        specs, gaps = req.specs([{'name':'a.docx'}, {'name':'b.docx'}])
        self.assertFalse(specs); self.assertTrue(gaps)

    def test_homework_wording_activates_requirements_and_document_action(self):
        text='你可以帮我完成一个作业，然后把文件发给我吗，题目是，这几年计算机的毕业生薪资情况，要求是一千字左右，没有其他要求，其余你可以自由发挥。'
        turn=self.turn(text)
        self.assertTrue(turn.requirements.document)
        self.assertEqual(turn.requirements.title,'这几年计算机的毕业生薪资情况')
        self.assertEqual(turn.requirements.hard,{})
        self.assertEqual(turn.requirements.goals[0]['target'],1000)
        for _ in range(2):
            turn.tool_result({'result':{'items':[]}},'web_search',{'query':'薪资'})
        self.assertFalse(turn.direct_document_action())
        self.assertTrue(Requirements('题目是《薪资情况》，要求是一千字左右').document)
        self.assertFalse(Requirements('这次作业该如何构思？').document)
        self.assertFalse(Requirements('为什么计算机毕业生薪资不同？').document)
        self.assertFalse(Requirements('帮我完成一个Python编程作业，实现二分查找，把脚本给我').document)
        self.assertFalse(Requirements('帮我理解这篇论文的方法').document)
        self.assertTrue(Requirements('帮我完成作业，一千字左右').document)

    def test_actual_document_cannot_bypass_review_when_intent_classifier_misses(self):
        turn=self.turn('谈谈毕业生薪资')
        self.assertFalse(turn.requirements.document)
        self.assertEqual(turn.verify([])['status'],'not_applicable')
        docx(self.workspace/'report.docx',['本科毕业生起薪普遍在八千元到一万二千元。'])
        client=Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload)))
        turn.review_client=client
        turn.review_delivery([{'name':'report.docx'}])
        client.json.assert_called_once()
        report=turn.verify([{'name':'report.docx'}])
        self.assertEqual(report['evidence']['status'],'needs_revision')
        self.assertEqual(report['status'],'unverified')
        self.assertFalse(turn.direct_document_action())

    def test_actual_document_binds_explicit_constraints_after_intent_miss(self):
        req=Requirements('这个文件的标题是《薪资情况》')
        self.assertFalse(req.document)
        specs,gaps=req.specs([{'name':'report.docx'}])
        self.assertFalse(gaps)
        self.assertEqual(specs[0]['required_title'],'薪资情况')
        self.assertEqual(req.specs([]),([],[]))

    def test_no_progress_blocks_more_network_searches_without_counting_as_provider_failure(self):
        turn=self.turn()
        for query in ('就业2026','计算机招聘'):
            turn.tool_result({'result':{'status':'no_relevant_results','items':[]}},'web_search',{'query':query})
        self.assertIsNotNone(turn.before_tool('web_search', {'query':'再试一次'}))
        self.assertIsNone(turn.before_tool('web_fetch', {'url':'https://example.org'}))
        self.assertEqual(turn.failures,0)
        self.assertEqual(turn.request_tools([{'name':'web_search'}, {'name':'write_file'}]),[{'name':'write_file'}])
        self.assertFalse(turn.direct_document_action())
        turn.config['quality']['enabled']=False
        self.assertFalse(turn.direct_document_action())
        self.assertFalse(self.turn('帮我调试代码').direct_document_action())

    def test_only_verified_document_skips_more_reasoning(self):
        turn = self.turn()
        turn.last_report = {'status': 'contract_pass'}
        turn.last_evidence = {'status': 'needs_revision'}
        self.assertFalse(turn.direct_document_action())
        turn.last_evidence = {'status': 'reviewed'}
        self.assertTrue(turn.direct_document_action())
        from intelligence.delivery_feedback import incomplete_document_response
        text = incomplete_document_response({'evidence': {'status': 'unverified', 'files': []}})
        self.assertIn('部分完成', text)
        self.assertIn('为空也不代表通过', text)

    def test_writing_cannot_evade_search_stop_by_fetching_index_or_repeating_failed_urls(self):
        turn = self.turn()
        denied = turn.before_tool('web_fetch', {'url': 'https://www.bing.com/search?q=salary'})
        self.assertTrue(denied['source_lookup_blocked'])
        turn.tool_result(denied, 'web_fetch', {'url': 'https://www.bing.com/search?q=salary'})
        self.assertEqual(turn.page_progress.calls, 0)
        for i in range(3):
            url = f'https://example.org/report/{i}'
            self.assertIsNone(turn.before_tool('web_fetch', {'url': url}))
            turn.tool_result({'result': '抓取失败: 无正文'}, 'web_fetch', {'url': url})
            self.assertIsNotNone(turn.before_tool('web_fetch', {'url': url}))
        self.assertTrue(turn.page_progress.stopped)
        self.assertIsNotNone(turn.before_tool('web_fetch', {'url': 'https://example.org/report/new'}))
        self.assertEqual(turn.request_tools([{'name': 'web_fetch'}, {'name': 'write_document'}]), [{'name': 'write_document'}])
        self.assertIsNone(self.turn('调试项目代码').before_tool('web_fetch', {'url': 'https://www.bing.com/search?q=debug'}))

    def test_exhausted_semantic_reviews_do_not_request_an_unverifiable_extra_rewrite(self):
        from intelligence.delivery_feedback import next_action
        turn = self.turn()
        report = {'status': 'unverified', 'evidence': {'status': 'needs_revision', 'remaining_reviews': 0}}
        self.assertEqual(turn.repair_hint(report, ChatBudget(self.root)), '')
        self.assertIn('停止新增修订', next_action(report))
        self.assertEqual(turn.quality_repairs, 0)
        turn.evidence_review.calls = turn.evidence_review.max_reviews
        turn.last_evidence = {'status': 'needs_revision', 'files': [{'path': 'report.docx'}]}
        self.assertTrue(turn.review_terminal())
        turn.last_evidence['status'] = 'reviewed'
        self.assertFalse(turn.review_terminal())

    def test_unsourced_draft_is_retained_but_cannot_be_declared_a_completed_report(self):
        turn = self.turn('写报告，题目是《新能源汽车2026年销量情况》')
        docx(self.workspace/'report.docx', ['新能源汽车2026年销量情况', '本轮未获取数据，建议比较统计口径。'])
        turn.review_client = Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload)))
        report = turn.check_delivery([{'name': 'report.docx'}])
        self.assertEqual(report['status'], 'unverified')
        self.assertEqual(report['evidence']['status'], 'needs_revision')
        self.assertEqual(report['evidence']['files'][0]['coverage']['status'], 'partial')
        self.assertFalse(turn.direct_document_action())
        self.assertTrue((self.workspace/'report.docx').exists())

    def test_document_tool_scope_keeps_writing_and_discovery_without_changing_other_chats(self):
        tools = [{'name': name} for name in ('write_document', 'bash', 'web_fetch', 'delivery_check',
            'discover_tools', 'execute_advanced_tool', 'book_read_page', 'get_mindmap', 'mcp_custom_lookup')]
        turn = self.turn()
        names = {t['name'] for t in turn.request_tools(tools)}
        self.assertTrue({'write_document', 'bash', 'delivery_check', 'discover_tools', 'execute_advanced_tool', 'mcp_custom_lookup'} <= names)
        self.assertNotIn('book_read_page', names)
        self.assertNotIn('get_mindmap', names)
        self.assertEqual(self.turn('帮我调试项目代码').request_tools(tools), tools)
        turn.config['quality']['enabled'] = False
        self.assertEqual(turn.request_tools(tools), tools)

    def test_repeated_urls_are_not_new_progress(self):
        progress=SearchProgress(max_stalled=2)
        data={'items':[{'url':'https://example.org/report#one'}]}
        self.assertEqual(progress.observe(data)['new_sources'],1)
        data['items'][0]['url']='https://example.org/report#two'
        self.assertEqual(progress.observe(data)['new_sources'],0)
        progress.observe(data);self.assertTrue(progress.stopped)

    def test_irrelevant_encyclopedia_falls_back_to_next_engine(self):
        import tools.web_search as search
        rows=[{'title':'2026年_百度百科','snippet':'公历平年','url':'https://example.org/year'}]
        good=[{'title':'2026 software graduate employment report','snippet':'Hiring jobs and salaries','url':'https://example.org/jobs'}]
        with patch.object(search,'_cache',{}),patch.object(search,'_search_one',side_effect=[(rows,None),(good,None)]) as call:
            result=search.web_search('2026计算机就业招聘')
        self.assertEqual(result['engine'],'bing-rss');self.assertEqual(call.call_count,2)
        self.assertEqual(result['items'],good)
        self.assertEqual(assess('计算机就业',[rows[0]])['status'],'no_relevant_results')

    def test_sogou_preserves_article_links_after_other_engines_return_irrelevant_rows(self):
        import tools.web_search as search
        raw = '<a href="/web">导航</a><h3 class="vr-title"><a href="/link?url=abc&amp;x=1">计算机毕业生薪资报告</a></h3><div>本科毕业生月收入调查</div>'
        rows = search._extract_sogou(raw, 5)
        self.assertEqual(rows[0]['url'], 'https://www.sogou.com/link?url=abc&x=1')
        self.assertIn('月收入', rows[0]['snippet'])
        bad = [{'title': '2026年百科', 'url': 'https://example.org/year', 'snippet': '平年'}]
        with patch.object(search, '_cache', {}), patch.object(search, '_search_one', side_effect=[(bad, None), (bad, None), (rows, None)]) as call:
            result = search.web_search('计算机毕业生薪资报告')
        self.assertEqual(result['engine'], 'sogou')
        self.assertEqual(call.call_count, 3)

    def test_quality_decision_is_bounded_and_uses_current_result(self):
        turn=self.turn();turn.chat_budget=ChatBudget(self.root)
        uncertain={'result':{'status':'uncertain','query':'query','items':[],
            'uncertain_items':[{'title':'employment report','snippet':'jobs','url':'https://example.org'}]}}
        with patch('intelligence.jev.decide',return_value={'status':'ok','answers':{'relevance':{'accepted':True,'choice':'relevant'}}}) as call:
            turn.tool_result(uncertain,'web_search',{'query':'query'})
        self.assertEqual(uncertain['result']['progress']['new_sources'],1)
        self.assertIn('relevance', call.call_args.kwargs['questions'])
        self.assertNotIn('memories',call.call_args.kwargs['state'])

    def test_budget_calibration_preserves_reserve_and_last_call(self):
        budget=ChatBudget(self.root)
        for _ in range(2):budget.observe_estimate(45000,21000,'model:chat')
        estimate=budget.estimate_input(46000,'model:chat')
        self.assertGreater(estimate,21000);self.assertLess(estimate,30000)
        budget.calls=8;budget.tokens=122769
        self.assertFalse(budget.should_finalize(estimate))
        self.assertLessEqual(budget.output_allowance(estimate,90000),budget.max_tokens-budget.tokens-estimate-budget.final_reserve)
        budget.calls=budget.max_calls-1;self.assertTrue(budget.should_finalize(estimate))

    def test_reviewer_reserves_the_actual_generation_input(self):
        from intelligence.review_client import ReviewClient
        from llm import LLMConfig
        turn=self.turn();turn.generation_input_estimate=32000
        budget=ChatBudget(self.root);budget.calls=2;budget.tokens=163000
        stream=Mock()
        client=ReviewClient(turn,LLMConfig(provider='deepseek',api_key='fixture'),budget,stream)
        with self.assertRaisesRegex(ValueError,'review_budget_reserved'):
            client.json('review','small document')
        stream.assert_not_called()
        self.assertEqual(budget.calls,2)

    def test_last_review_needs_only_delivery_reserve_after_repair(self):
        from intelligence.review_client import ReviewClient
        from llm import LLMConfig
        turn=self.turn();turn.generation_input_estimate=32000;turn.quality_repairs=1
        budget=ChatBudget(self.root);budget.calls=10;budget.tokens=170000
        def stream(*args,**kwargs):
            yield {'type':'text_delta','delta':'{"paragraphs":[]}'}
            yield {'type':'done','finish_reason':'stop','usage':{'prompt_tokens':100,'completion_tokens':10}}
        client=ReviewClient(turn,LLMConfig(provider='deepseek',api_key='fixture'),budget,stream)
        self.assertEqual(client.json('review','small document'),{'paragraphs':[]})
        self.assertEqual(budget.calls,11)

    def test_deterministic_title_failure_keeps_review_for_repaired_document(self):
        turn = self.turn('写Word文档，标题是《基础概念》，2000字以内')
        docx(self.workspace/'report.docx', ['错误标题', '本轮未核实数据。'])
        client = Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload)))
        turn.review_client = client
        report = turn.check_delivery([{'name': 'report.docx'}])
        self.assertEqual(report['status'], 'failed')
        self.assertEqual(turn.evidence_review.calls, 0)
        client.json.assert_not_called()
        docx(self.workspace/'report.docx', ['基础概念', '建议先学习基础。'])
        report = turn.check_delivery([{'name': 'report.docx'}])
        self.assertEqual(report['status'], 'contract_pass')
        self.assertEqual(report['evidence']['status'], 'reviewed')
        client.json.assert_called_once()

    def test_contract_error_points_to_evidence_and_preserves_real_quote(self):
        from intelligence.contracts import ContractError
        turn = self.turn('写作业，标题是《薪资情况》，一千字左右')
        spec = {'path': 'report.docx', 'evidence': '题目：薪资情况', 'min_chars': 1000}
        try:
            turn.declare(spec)
        except ContractError as error:
            result = turn.reject_contract(spec, error)
        self.assertEqual(result['invalid_fields'], ['evidence'])
        self.assertEqual(result['expected_evidence'], turn.text)
        self.assertEqual(turn.service.store.contracts(turn.id), [])
        fixed = turn.declare({**spec, 'evidence': result['expected_evidence']})
        self.assertTrue(fixed['registered'])
        self.assertIn('min_chars', fixed['spec']['_policy']['advisory_fields'])

    def test_archived_delivery_keeps_factual_errors_and_restores_exact_report(self):
        from personal.context import archive_result
        report = {'status': 'unverified', 'files': [{'path': 'report.docx', 'status': 'contract_pass',
            'checks': ['容器完整'], 'limitations': ['说明' * 2500]}],
            'evidence': {'status': 'needs_revision', 'files': [{'path': 'report.docx', 'issues': [
                {'paragraph': 'p3', 'text': '起薪普遍增长', 'reason': '缺少来源'}]}]}}
        raw = json.dumps({'result': report}, ensure_ascii=False)
        personal = Mock()
        personal.store.save_output.return_value = 'ref-1'
        compact = json.loads(archive_result(personal, 'topic', 'call', 'delivery_check', raw))
        self.assertEqual(personal.store.save_output.call_args.args[-1], raw)
        self.assertLess(len(json.dumps(compact, ensure_ascii=False)), 2200)
        feedback = compact['verification']
        self.assertEqual(feedback['evidence']['status'], 'needs_revision')
        self.assertEqual(feedback['evidence']['issues'][0]['paragraph'], 'p3')
        self.assertIn('重新生成', feedback['next_action'])

    def test_delivery_schema_matches_title_and_gives_nested_argument_example(self):
        import tools.intelligence_tools
        from tools.registry import _tools, execute_tool
        definition = _tools['delivery_check']['definition']
        self.assertIn('required_title', definition['parameters']['properties']['spec']['properties'])
        with patch('personal.policy.check_role_tool'), patch('public_access.check_tool'):
            result = execute_tool('delivery_check', {'action': 'declare', 'path': 'report.docx', 'evidence': 'task'})
        self.assertEqual(result['examples'][0], {'action': 'verify'})
        self.assertIn('spec', result['examples'][1])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.root = Path(self.temp.name)
        self.review = EvidenceReview('核对资料中的数据')
        self.source = '背景资料。'*20+'软件收入增长13.2%。'
        self.review.observe('web_fetch', {'url': 'https://example.org/stats'}, {'result': self.source})
        self.sid = next(iter(self.review.sources))

    def client(self, verdict='supported', quote='软件收入增长13.2%。', checks=None):
        return Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload, verdict,
            'external_fact' if verdict == 'supported' else 'advice',
            [{'source_id': self.sid, 'quote': quote}], checks=checks)))

    def test_wrong_metric_scope_cannot_pass_just_because_verdict_says_supported(self):
        docx(self.root/'x.docx', ['计算机行业招聘需求增长13.2%。'])
        checks = {k: True for k in ('subject','metric','period','scope')}; checks['metric'] = False
        result = self.review.review(self.root, ['x.docx'], self.client(checks=checks))
        self.assertEqual(result['status'], 'needs_revision')
        self.assertIn('指标', str(result['files'][0]['issues']))

    def test_missing_scope_check_and_truthy_string_are_not_success(self):
        for checks in ({}, {'subject': True, 'metric': 'true', 'period': True, 'scope': True}):
            review = EvidenceReview('报告'); review.observe('web_fetch', {'url': 'https://example.org/stats'}, self.source)
            docx(self.root/'x.docx', ['软件收入增长13.2%。'])
            self.assertEqual(review.review(self.root, ['x.docx'], self.client(checks=checks))['status'], 'needs_revision')

    def test_exact_source_reference_and_file_changes_invalidate_review(self):
        docx(self.root/'x.docx', ['软件收入增长13.2%。'])
        client = self.client()
        self.assertEqual(self.review.review(self.root, ['x.docx'], client)['status'], 'reviewed')
        self.assertEqual(self.review.review(self.root, ['x.docx'])['status'], 'reviewed')
        docx(self.root/'x.docx', ['软件收入增长50%。'])
        self.assertEqual(self.review.review(self.root, ['x.docx'])['status'], 'unverified')
        self.assertEqual(self.review.review(self.root, ['x.docx'], self.client(quote='软件收入增长50%。'))['status'], 'unverified')

    def test_source_updates_invalidate_cached_review_but_identical_refetch_does_not(self):
        docx(self.root/'x.docx', ['软件收入增长13.2%。'])
        self.review.review(self.root, ['x.docx'], self.client())
        self.review.observe('web_fetch', {'url': 'https://example.org/stats'}, self.source)
        self.assertEqual(self.review.review(self.root, ['x.docx'])['status'], 'reviewed')
        self.review.observe('web_fetch', {'url': 'https://example.org/stats'}, self.source.replace('13.2', '7.0'))
        self.assertEqual(self.review.review(self.root, ['x.docx'])['status'], 'unverified')

    def test_all_statements_and_task_coverage_are_required(self):
        docx(self.root/'x.docx', ['第一句。第二句。'])
        for mutation in ('missing', 'duplicate', 'coverage'):
            with self.subTest(mutation=mutation):
                review = EvidenceReview('现状')
                def answer(_, payload):
                    result = review_answer(payload)
                    if mutation == 'missing': result['statements'].pop()
                    if mutation == 'duplicate': result['statements'][1] = result['statements'][0]
                    if mutation == 'coverage': del result['coverage']
                    return result
                result = review.review(self.root, ['x.docx'], Mock(json=Mock(side_effect=answer)))
                self.assertEqual(result['status'], 'unverified')

    def test_deferred_review_never_counts_as_provider_call(self):
        from intelligence.review_client import ReviewDeferred
        docx(self.root/'x.docx', ['软件收入增长13.2%。'])
        result = self.review.review(self.root, ['x.docx'], Mock(json=Mock(side_effect=ReviewDeferred('review_budget_reserved'))))
        self.assertEqual(result['review_calls'], 0)
        self.assertEqual(self.review.review(self.root, ['x.docx'])['files'][0]['reason'], 'review_budget_reserved')
        self.assertEqual(self.review.review(self.root, ['x.docx'], self.client())['status'], 'reviewed')
        self.assertEqual(self.review.calls, 1)

    def test_advice_does_not_complete_empirical_tasks_across_subjects(self):
        for task, text in [
            ('这几年计算机毕业生薪资情况', '本科毕业生平均起薪大致在八千元到一万二千元。'),
            ('2026年毕业生就业情况', '实习经历越来越被用人单位看重。'),
            ('2026年新能源汽车销量情况', '建议先比较统计口径。'),
            ('最新药品临床试验结果', '本轮没有获取原文，建议查阅研究。'),
            ('近几年旅游市场变化', '网络上的各类数据都没有可靠来源。')]:
            review = EvidenceReview(task)
            docx(self.root/'x.docx', [text])
            # Deliberately permissive model: the objective-coverage invariant,
            # not subject-specific sentence rules, still rejects completion.
            result = review.review(self.root, ['x.docx'], self.client(verdict='analysis'))
            self.assertEqual(result['status'], 'needs_revision', task)
            self.assertEqual(result['files'][0]['coverage']['status'], 'partial')

    def test_task_partial_is_independent_of_correct_facts(self):
        docx(self.root/'x.docx', ['软件收入增长13.2%。'])
        def answer(_, payload):
            result = review_answer(payload, 'supported', 'external_fact',
                [{'source_id': self.sid, 'quote': '软件收入增长13.2%。'}])
            result['coverage'] = {'status': 'partial', 'basis': 'external_sources',
                'reason': '用户要求比较两个年份，只回答一年', 'missing': ['另一年的数据']}
            return result
        result = self.review.review(self.root, ['x.docx'], Mock(json=Mock(side_effect=answer)))
        self.assertEqual(result['status'], 'needs_revision')
        self.assertEqual(result['files'][0]['statements'][0]['verdict'], 'supported')
        self.assertEqual(result['files'][0]['issues'][0]['paragraph'], 'task')

    def test_negative_judgments_survive_unknown_descriptive_labels(self):
        docx(self.root/'x.docx', ['缺少依据的数字。'])
        def answer(_, payload):
            result = review_answer(payload, 'insufficient', 'empirical_statistics')
            result['coverage'] = {'status': 'partial', 'basis': 'source_missing', 'reason': '缺少资料'}
            return result
        result = self.review.review(self.root, ['x.docx'], Mock(json=Mock(side_effect=answer)))
        self.assertEqual(result['status'], 'needs_revision')
        self.assertTrue(result['files'][0]['issues'])

    def test_protocol_failure_reason_survives_readonly_and_exhausted_checks(self):
        docx(self.root/'x.docx', ['原文'])
        review = EvidenceReview('调研', max_reviews=1)
        review.review(self.root, ['x.docx'], Mock(json=Mock(return_value={'broken': True})))
        result = review.review(self.root, ['x.docx'])
        self.assertIn('原任务完成度', result['files'][0]['reason'])

    def test_explicit_advice_and_hypothesis_can_pass_without_sources(self):
        for task, text, basis in [('只写薪资比较方法建议', '应比较统计口径。', 'advice'),
                                  ('假设月薪为1万元计算年度收入', '假设月薪为1万元，发12个月。', 'hypothesis')]:
            review = EvidenceReview(task); review.required = True
            docx(self.root/'x.docx', [text])
            client = Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload, basis=basis)))
            self.assertEqual(review.review(self.root, ['x.docx'], client)['status'], 'reviewed')

    def test_fact_kind_cannot_be_laundered_as_analysis(self):
        review = EvidenceReview('文档'); review.required = True
        docx(self.root/'x.docx', ['这一疗法有效率为90%。'])
        client = Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload, basis='external_fact')))
        self.assertEqual(review.review(self.root, ['x.docx'], client)['status'], 'needs_revision')

    def test_search_pages_and_challenges_never_become_evidence(self):
        review = EvidenceReview('报告')
        for url in ('https://www.sogou.com/web?query=x', 'https://www.bing.com/search?q=x'):
            review.observe('web_fetch', {'url': url}, self.source)
        review.observe('web_fetch', {'url': 'https://example.org/report'}, 'SourceVerifyCode: '+'验证。'*40)
        self.assertFalse(review.sources)
        review.observe('web_fetch', {'url': 'https://www.sogou.com/link?url=article'}, self.source)
        self.assertEqual(len(review.sources), 1)

    def test_verbatim_excerpts_retrieve_late_data_with_bounded_context(self):
        from intelligence.evidence_review import source_excerpts
        source = {'id': 's1', 'url': 'https://example.org/report', 'sha256': 'fixture',
                  'content': '导航栏目。'*1800+'2024届信息安全专业毕业生月收入为7599元。'+'网站尾部。'*80}
        other = [{'id': 's'+str(i), 'content': '无关站点广告。'*1700} for i in range(2, 9)]
        excerpts = source_excerpts([source, *other], [{'text': '2024届信息安全专业毕业生月收入7599元。'}])
        self.assertIn('7599元', next(s for s in excerpts if s['id'] == 's1')['content'])
        originals = {s['id']: s for s in [source, *other]}
        total = 0
        for item in excerpts:
            for span in item['spans']:
                text = originals[item['id']]['content'][span['start']:span['end']]
                self.assertIn(text, item['content']); total += len(text)
        self.assertLessEqual(total, 9000)

    def test_markdown_single_line_breaks_do_not_exhaust_paragraph_limit(self):
        review = EvidenceReview('只写学习建议'); review.required = True
        (self.root/'report.md').write_text('报告\n\n'+'\n'.join('建议学习基础知识。' for _ in range(50)), encoding='utf-8')
        client = Mock(json=Mock(side_effect=lambda _, payload: review_answer(payload)))
        result = review.review(self.root, ['report.md'], client)
        self.assertEqual(result['status'], 'reviewed')
        self.assertEqual(len(result['files'][0]['paragraphs']), 2)
        self.assertEqual(len(result['files'][0]['statements']), 51)

    def test_malformed_office_file_cannot_crash_review(self):
        (self.root/'bad.docx').write_bytes(b'not a zip')
        result = self.review.review(self.root, ['bad.docx'], self.client())
        self.assertEqual(result['status'], 'unverified')
        self.assertEqual(result['files'][0]['reason'], 'BadZipFile')


if __name__=='__main__':unittest.main()
