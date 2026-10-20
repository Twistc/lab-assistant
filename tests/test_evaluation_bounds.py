import tempfile
import unittest
import json
from pathlib import Path

from docx import Document
from intelligence.requirements import Requirements
from intelligence.text_requirements import parsed_requirements
from intelligence.verification import verify_file


class ExplicitBoundaryRegression(unittest.TestCase):
    def test_named_and_prohibitive_bounds_keep_their_direction(self):
        examples = [
            ('上限为100字', {'max_chars':100}), ('字数下限为八十字', {'min_chars':80}),
            ('字数上限：120字', {'max_chars':120}), ('下限设为3段', {'min_paragraphs':3}),
            ('不能超过100个字符', {'max_chars':100}), ('不得多于一百个汉字', {'max_han_chars':100}),
            ('最少80字', {'min_chars':80}), ('上限是120字', {'max_chars':120}),
        ]
        for text, expected in examples:
            with self.subTest(text=text):self.assertEqual(parsed_requirements(text)[0],expected)

    def test_distant_or_approximate_bound_is_not_an_exact_limit(self):
        for text in ['上限以后再定，本次写100字左右','下限不作要求，大约100字','上限为约100字']:
            with self.subTest(text=text):self.assertEqual(parsed_requirements(text)[0],{})

    def test_real_word_is_rejected_when_named_limit_is_exceeded(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);doc=Document();doc.add_paragraph('学'*101);doc.save(root/'out.docx')
            requirement=Requirements('请生成Word，字数上限为100字')
            specs,gaps=requirement.specs([{'name':'out.docx'}])
            self.assertEqual(gaps,[])
            self.assertEqual(verify_file(root,'out.docx',specs[0])['status'],'failed')

    def test_cancelled_conditions_differ_from_prohibitive_bounds(self):
        fixture=Path(__file__).resolve().parents[1]/'examples/evaluation_bounds_challenge.json'
        for row in json.loads(fixture.read_text(encoding='utf-8')):
            with self.subTest(case=row['id']):self.assertEqual(parsed_requirements(row['prompt'])[0],row['expected'])


if __name__=='__main__':unittest.main()
