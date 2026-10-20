from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from intelligence.verification import docx_paragraphs, verify_file
from tools.document_tools import write_document, retitle_document
from tools.file_tools import set_workspace


class DocumentToolTests(unittest.TestCase):
    def test_retitle_preserves_body_tables_styles_and_original_when_saving_as(self):
        from docx import Document
        document = Document()
        document.add_paragraph('原标题', style='Title')
        document.add_paragraph().add_run('正文原样保留').bold = True
        document.add_table(rows=1, cols=1).cell(0, 0).text = '表格原样保留'
        source = self.root/'source.docx'; document.save(source)
        original_bytes = source.read_bytes()
        result = retitle_document('source.docx', '新标题', 'new.docx')
        actual = Document(self.root/'new.docx')
        self.assertTrue(result['body_unchanged'])
        self.assertEqual(source.read_bytes(), original_bytes)
        self.assertEqual(docx_paragraphs(self.root/'new.docx'), ['新标题', '正文原样保留', '表格原样保留'])
        self.assertTrue(actual.paragraphs[1].runs[0].bold)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        set_workspace(str(self.root))
        self.addCleanup(set_workspace, None)

    def test_quotes_multiline_and_code_text_stay_exact_data(self):
        title = '为什么学习“基础”'
        paragraphs = ['他说"不必转义"，也可以用单引号\'。', '第一行\n第二行\t括号 (x) 与反斜杠 \\。',
                      'import os; os.remove("sentinel.txt")']
        (self.root/'sentinel.txt').write_text('keep')
        result = write_document('nested/report.docx', title, paragraphs)
        path = self.root/'nested/report.docx'
        self.assertTrue(result['ok'])
        self.assertEqual(docx_paragraphs(path), [title, *paragraphs])
        self.assertTrue((self.root/'sentinel.txt').exists())
        report = verify_file(self.root, 'nested/report.docx')
        self.assertEqual(report['status'], 'basic_pass')
        self.assertEqual(report['metrics']['chars'], result['metrics']['chars'])
        self.assertEqual(report['sha256'], result['sha256'])

    def test_failed_replace_keeps_previous_document_and_cleans_staging_file(self):
        write_document('report.docx', '旧标题', ['旧正文'])
        before = (self.root/'report.docx').read_bytes()
        with patch('tools.document_tools.os.replace', side_effect=PermissionError('file open')):
            with self.assertRaises(PermissionError):
                write_document('report.docx', '新标题', ['新正文'])
        self.assertEqual((self.root/'report.docx').read_bytes(), before)
        self.assertEqual([p.name for p in self.root.iterdir()], ['report.docx'])

    def test_invalid_input_and_paths_never_write(self):
        cases = [('report.txt', '标题', ['正文']), ('../escape.docx', '标题', ['正文']),
                 (str(self.root/'absolute.docx'), '标题', ['正文']), ('x.docx', '', ['正文']),
                 ('x.docx', '标题', []), ('x.docx', '标题', [1]), ('x.docx', '标题', ['x'*20001])]
        for args in cases:
            with self.subTest(args=str(args)[:80]), self.assertRaises(ValueError):
                write_document(*args)
        self.assertEqual(list(self.root.iterdir()), [])
        set_workspace(None)
        with self.assertRaises(ValueError):
            write_document('x.docx', '标题', ['正文'])

    def test_revision_replaces_the_actual_word_and_uses_no_script(self):
        first = write_document('report.docx', '原题', ['旧内容'])
        second = write_document('report.docx', '原题', ['本轮未核实最新资料。', '可以比较统计口径。'])
        self.assertNotEqual(first['sha256'], second['sha256'])
        self.assertEqual(docx_paragraphs(self.root/'report.docx'), ['原题', '本轮未核实最新资料。', '可以比较统计口径。'])
        self.assertEqual([p.name for p in self.root.iterdir()], ['report.docx'])


if __name__ == '__main__':
    unittest.main()
