import unittest
from urllib.parse import quote

from file_delivery import file_headers


class FileDeliveryTests(unittest.TestCase):
    def test_chinese_excel_download_has_real_name_and_type(self):
        name = '课程成绩表.xlsx'
        headers = file_headers('workspace/' + name)
        self.assertEqual(headers['Content-Type'], 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        self.assertIn("filename*=UTF-8''" + quote(name, safe=''), headers['Content-Disposition'])
        self.assertIn('filename="download.xlsx"', headers['Content-Disposition'])
        self.assertTrue(headers['Content-Disposition'].startswith('attachment;'))

    def test_preview_media_stays_inline_but_html_is_downloaded(self):
        for name in ('preview.png', 'report.pdf', 'clip.mp4'):
            self.assertTrue(file_headers(name)['Content-Disposition'].startswith('inline;'))
        self.assertTrue(file_headers('report.html')['Content-Disposition'].startswith('attachment;'))

    def test_header_never_contains_raw_control_characters(self):
        headers = file_headers('report"\r\nX-Test: injected.xlsx')
        for value in headers.values():
            self.assertNotIn('\r', value)
            self.assertNotIn('\n', value)
            value.encode('ascii')


if __name__ == '__main__':
    unittest.main()
