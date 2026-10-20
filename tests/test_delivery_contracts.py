import io
import json
from pathlib import Path
import queue
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
import zipfile

from intelligence.contracts import ContractError, normalize
from intelligence.runtime import Service, Turn, annotate
from intelligence.verification import verify, verify_file, CheckLimit
from personal.budget import ChatBudget
from personal.response_guard import ToolMarkupFilter, is_hanging_announcement
from tools.bash import _decode_output, _stream_reader_pipe, bash, set_workspace


class DeliveryContracts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.svc = Service(self.root)
        self.turn = Turn(self.svc, 't', 'r', 'engineer', 'write report at least 10 characters', self.root, [], threading.Event())
        self.spec = {'path': 'report.docx', 'evidence': 'write report at least 10 characters'}

    def docx(self, text=None):
        xml = ('<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>'
               '<w:p><w:r><w:t>标题</w:t></w:r></w:p><w:p><w:r><w:t>你好，世界！</w:t></w:r></w:p>'
               '<w:p><w:r><w:t>第二 段。</w:t></w:r></w:p></w:body></w:document>')
        with zipfile.ZipFile(self.root / 'report.docx', 'w') as z:
            z.writestr('word/document.xml', text if text is not None else xml)

    def legacy(self, spec):
        with self.svc.store.connect() as c:
            c.execute('INSERT INTO contracts VALUES(?,?,?)', (self.turn.id, spec['path'], json.dumps(spec)))

    def test_wrong_file_type_rejected_before_lock_and_valid_registration_still_works(self):
        with self.assertRaises(ContractError):
            self.turn.declare({**self.spec, 'min_rows': 1})
        self.assertEqual(self.svc.store.contracts(self.turn.id), [])
        self.assertTrue(self.turn.declare({**self.spec, 'min_chars': 5})['registered'])

    def test_real_docx_text_counts_and_failed_content(self):
        self.docx()
        spec = {**self.spec, 'min_chars': 10, 'max_chars': 10, 'min_paragraphs': 2,
                'max_paragraphs': 2, 'required_text': ['世界'], 'skip_first_paragraph': True}
        result = verify_file(self.root, 'report.docx', spec)
        self.assertEqual(result['status'], 'contract_pass', result)
        self.assertEqual(result['metrics']['han_chars'], 7)
        self.assertEqual(verify_file(self.root, 'report.docx', {**spec, 'min_chars': 11, 'max_chars': 12})['status'], 'failed')
        self.assertEqual(verify_file(self.root, 'report.docx', self.spec)['status'], 'basic_pass')

    def test_ignored_rejected_contract_cannot_silently_become_basic_success(self):
        self.docx()
        bad = {**self.spec, 'min_rows': 1}
        try:
            self.turn.declare(bad)
        except ContractError as error:
            self.turn.reject_contract(bad, error)
        self.assertEqual(self.turn.verify([{'name':'report.docx'}])['status'], 'invalid_contract')
        self.turn.declare({**self.spec, 'min_chars': 10})
        self.assertEqual(self.turn.verify([])['status'], 'contract_pass')

    def test_legacy_invalid_checklist_is_correctable_without_weakening_effective_rules(self):
        old = {**self.spec, 'min_rows': 1, 'min_chars': 10}
        self.legacy(old)
        self.docx()
        report = self.turn.verify([])
        self.assertEqual(report['status'], 'invalid_contract')
        self.assertIn('不要为清单错误重写文件', self.turn.repair_hint(report, ChatBudget(self.root)))
        self.assertFalse(self.turn.repair_hint(report, ChatBudget(self.root)))
        with self.assertRaises(ContractError):
            self.svc.store.contract(self.turn.id, {**self.spec, 'min_chars': 1}, correction_reason='remove unsupported field')
        new = {**self.spec, 'min_chars': 10, 'required_text': ['世界']}
        result = self.turn.declare(new, correction_reason='Word has no min_rows')
        self.assertEqual(result['corrected_fields'], ['min_rows'])
        self.assertEqual(self.turn.verify([])['status'], 'contract_pass')
        history = self.svc.store.run(self.turn.id, 't')['contract_history']
        self.assertEqual([h['version'] for h in history], [1, 2])
        self.assertEqual(history[0]['spec'], old)
        self.assertEqual(history[1]['spec']['min_chars'], 10)
        self.assertEqual(history[1]['spec']['required_text'], ['世界'])

    def test_valid_requirements_cannot_be_rewritten_even_with_correction_reason(self):
        self.turn.text = 'write report at least 1000 characters'
        self.spec['evidence'] = self.turn.text
        self.turn.declare({**self.spec, 'min_chars': 1000})
        with self.assertRaises(ContractError):
            self.turn.declare({**self.spec, 'min_chars': 10}, correction_reason='easier')
        self.assertEqual(self.svc.store.contracts(self.turn.id)[0]['min_chars'], 1000)

    def test_concurrent_identical_corrections_are_idempotent(self):
        self.legacy({**self.spec, 'min_rows': 1})
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: self.svc.store.contract(self.turn.id, {**self.spec,'min_chars':10}, correction_reason='unsupported'), range(2)))
        self.assertTrue(all(r['registered'] for r in results))
        self.assertEqual(len(self.svc.store.run(self.turn.id, 't')['contract_history']), 2)

    def test_resource_limits_and_entity_xml_are_unverified_not_repairable_files(self):
        self.docx()
        with patch('intelligence.verification.bounded_zip', side_effect=CheckLimit('limit')):
            self.assertEqual(verify_file(self.root, 'report.docx')['status'], 'unverified')
        self.docx('<!DOCTYPE x [<!ENTITY y "content">]><x>&y;</x>')
        self.assertEqual(verify_file(self.root, 'report.docx')['status'], 'unverified')
        self.docx('<broken>')
        self.assertEqual(verify_file(self.root, 'report.docx')['status'], 'failed')

    def test_formula_range_unknown_does_not_claim_success_or_trigger_repair(self):
        from openpyxl import Workbook
        wb = Workbook(); wb.active.title = 'S'; wb.active.append(['score']); wb.active.append(['=40+50'])
        wb.save(self.root / 'x.xlsx'); wb.close()
        spec = {'path':'x.xlsx', 'evidence':'score 0-100', 'ranges':[{'sheet':'S','cells':'A2:A2','min':0,'max':100}]}
        report = verify(self.root, [], [spec])
        self.assertEqual(report['status'], 'unverified')
        self.assertFalse(self.turn.repair_hint(report, ChatBudget(self.root)))

    def test_auxiliary_unverified_is_labeled_separately_from_file_failure(self):
        self.docx(); (self.root / 'generate.py').write_text('print(1)')
        report = verify(self.root, [{'name':'report.docx'}, {'name':'generate.py'}], [])
        self.assertEqual(report['status'], 'basic_pass')
        self.assertIn('未验证 · generate.py', annotate('Done', report))
        self.assertNotIn('文件问题 · generate.py', annotate('Done', report))

    def test_malformed_ranges_empty_requirements_and_path_escape_rejected(self):
        for fields in ({'required_text':[]}, {'min_chars':True}, {'min_chars':10,'max_chars':1}, {'path':'../report.docx'}):
            with self.assertRaises(ContractError): normalize({**self.spec, **fields})
        for cells in ('B3:A2', 'A1:ZZZ999999'):
            with self.assertRaises(ContractError):
                normalize({'path':'x.xlsx','evidence':'request','ranges':[{'sheet':'S','cells':cells,'min':0,'max':1}]})


class CompletionAndDecoding(unittest.TestCase):
    def test_real_delivered_answer_and_optional_offer_do_not_force_tools(self):
        for text in ('文档已经生成，见下方文件。告诉我，我马上改～', '告诉我，我马上改～',
                     '下一步建议：补充参考资料。', '两个选项：', '你好～', '如果需要，我现在写代码。',
                     '文件已经保存，接下来你可以下载。'):
            self.assertFalse(is_hanging_announcement(text), text)
        for text in ('现在写文档：', '我马上运行检查。', '好的，我先读取文件'):
            self.assertTrue(is_hanging_announcement(text), text)

    def test_dsml_is_never_visible_across_any_chunk_boundary(self):
        text = '安全前言。<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke name="run_python">x</｜｜DSML｜｜invoke>'
        for cut in range(len(text)+1):
            guard = ToolMarkupFilter()
            out = guard.feed(text[:cut]) + guard.feed(text[cut:]) + guard.finish()
            self.assertEqual(out, '安全前言。')
            self.assertTrue(guard.blocked)
        guard = ToolMarkupFilter()
        self.assertEqual(''.join(guard.feed(c) for c in text) + guard.finish(), '安全前言。')

    def test_normal_code_html_math_preserved_and_partial_markup_quarantined(self):
        for text in ('a < b && c > d', '<div>你好</div>', '```python\nprint(1)\n```', 'a <'):
            guard = ToolMarkupFilter()
            self.assertEqual(''.join(guard.feed(c) for c in text) + guard.finish(), text)
        guard = ToolMarkupFilter()
        self.assertEqual(guard.feed('OK<||DSM') + guard.finish(), 'OK')
        self.assertTrue(guard.blocked)

    def test_utf8_and_windows_output_are_decoded_before_streaming(self):
        with patch('tools.bash._windows_codepages', return_value=('cp936',)):
            text = '巴洛克文化论文.docx\r\n'
            for encoding in ('utf-8', 'cp936'):
                raw = text.encode(encoding)
                self.assertEqual(_decode_output(raw), text)
                rows, q = [], queue.Queue()
                _stream_reader_pipe(io.BytesIO(raw), rows, q, 'stdout', threading.Event())
                self.assertEqual(''.join(rows), text)
                self.assertEqual(q.get()[1], text)

    @unittest.skipUnless(__import__('os').name == 'nt', 'Windows cmd builtin')
    def test_actual_hidden_cmd_chinese_filename(self):
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, '巴洛克文化论文.docx').write_bytes(b'fixture')
            set_workspace(temp)
            try:
                result = bash('dir /b', timeout=10)
                self.assertEqual(result['exit_code'], 0)
                self.assertIn('巴洛克文化论文.docx', result.get('output','') + result.get('stdout',''))
            finally:
                set_workspace(None)


if __name__ == '__main__':
    unittest.main()
