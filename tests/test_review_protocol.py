import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

from docx import Document
from intelligence.evidence_review import EvidenceReview
from intelligence.review_client import ReviewDeferred
from scripts.eval_live_matrix import CHAT_CASES, judge_chat, three_observable_items, usage_accounting


class ReviewProtocolTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name)
        doc=Document();doc.add_paragraph('学习计划');doc.add_paragraph('我计划每天复习。');doc.save(self.root/'plan.docx')
        self.review=EvidenceReview('只写学习建议');self.review.required=True

    def answer(self,payload,verdict='analysis',basis='advice'):
        data=json.loads(payload)
        return {'coverage':{'status':'complete','basis':'creative','reason':'建议任务完整','missing':[]},
                'statements':[{'id':s['id'],'verdict':verdict,'basis':basis,'reason':'建议'} for s in data['statements']]}

    def test_protocol_error_repairs_critic_without_mutating_document(self):
        before=hashlib.sha256((self.root/'plan.docx').read_bytes()).hexdigest();payloads=[]
        def answer(_,payload):
            payloads.append(json.loads(payload))
            return self.answer(payload,basis='creative' if len(payloads)==1 else 'hypothesis')
        result=self.review.review(self.root,['plan.docx'],Mock(json=Mock(side_effect=answer)))
        self.assertEqual(result['status'],'reviewed');self.assertEqual(result['review_calls'],2)
        self.assertIn('protocol_feedback',payloads[1]);self.assertEqual(len(result['files'][0]['protocol_errors']),1)
        self.assertEqual(before,hashlib.sha256((self.root/'plan.docx').read_bytes()).hexdigest())

    def test_repeated_bad_verdict_is_bounded_and_never_content_failure(self):
        client=Mock(json=Mock(side_effect=lambda _,p:self.answer(p,verdict='heading',basis='heading')))
        result=self.review.review(self.root,['plan.docx'],client)
        self.assertEqual(result['status'],'unverified');self.assertEqual(result['files'][0]['issues'],[])
        self.assertEqual(result['review_calls'],2);self.review.review(self.root,['plan.docx'],client)
        self.assertEqual(client.json.call_count,2)

    def test_protocol_retry_deferral_does_not_spend_a_provider_attempt(self):
        calls=[]
        def answer(_,payload):
            calls.append(payload)
            if len(calls)==1:return self.answer(payload,verdict='heading',basis='heading')
            if len(calls)==2:raise ReviewDeferred('review_budget_reserved')
            return self.answer(payload)
        client=Mock(json=Mock(side_effect=answer))
        result=self.review.review(self.root,['plan.docx'],client)
        self.assertEqual(result['status'],'unverified');self.assertEqual(result['review_calls'],1)
        self.assertEqual(self.review.review(self.root,['plan.docx'],client)['status'],'reviewed')
        self.assertEqual(self.review.calls,2)

    def test_inline_numbering_is_accepted_by_independent_evaluator(self):
        # The user asks for three items, not a specific paragraph layout.
        doc=Document();doc.add_paragraph('学习计划');doc.add_paragraph('先安排好学习节奏。')
        doc.add_paragraph('建议：一、每天复习。二、及时练习。三、定期总结。');doc.save(self.root/'plan.docx')
        case=next(c for c in CHAT_CASES if c['id']=='learning')
        self.assertTrue(all(judge_chat(case,{'response':'文件已完成'},self.root).values()))

    def test_common_numbering_layouts_and_counterexamples(self):
        for paragraphs in [
            ['前言。','一是复习。','二是练习。','三是总结。'],
            ['前言。','第一条建议：复习。','第二条建议：练习。','第三条建议：总结。'],
            ['建议：一是复习；二是练习；三是总结。'],
            ['前言。','1. 复习。','2. 练习。','3. 总结。'],
            ['- 复习。','- 练习。','- 总结。'],
        ]:
            with self.subTest(paragraphs=paragraphs):self.assertTrue(three_observable_items(paragraphs))
        for paragraphs in [
            ['一是复习。','二是练习。'],
            ['一是复习。','二是练习。','四是总结。'],
            ['一是复习。','一是练习。','一是总结。'],
            ['一是复习。','二是练习。','三是总结。四是测试。'],
        ]:
            with self.subTest(paragraphs=paragraphs):self.assertFalse(three_observable_items(paragraphs))

    def test_evaluation_keeps_unknown_usage_out_of_measured_totals(self):
        calls=[{'input_tokens':10,'output_tokens':2},{'input_tokens':None,'output_tokens':None}]
        measured=usage_accounting(calls,[],2)
        self.assertEqual(measured['reported_tokens_known'],12)
        self.assertEqual(measured['missing_usage_calls'],1)
        self.assertFalse(measured['usage_complete'])
        self.assertFalse(usage_accounting(calls[:1],[],2)['usage_complete'])
        self.assertTrue(usage_accounting(calls[:1],[],1)['usage_complete'])


if __name__=='__main__':unittest.main()
