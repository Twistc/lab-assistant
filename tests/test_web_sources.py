import unittest
from unittest.mock import patch

from intelligence.web_sources import access_challenge, search_index
from intelligence.search_quality import PageProgress
from tools import web_fetch as fetch
from tools import web_search as search


class WebSourceTests(unittest.TestCase):
    def test_challenge_page_stops_backend_retries_and_search_has_explicit_diagnostic(self):
        raw = '<title>搜狗搜索</title><form id="seccodeForm">验证码</form>'
        with patch.object(fetch, '_try_httpx', return_value=raw), patch.object(fetch, '_try_requests') as alternative:
            result = fetch.web_fetch('https://example.org/article')
        self.assertEqual(result['status'], 'access_challenge')
        self.assertIn('人工验证', result['error'])
        alternative.assert_not_called()
        with patch.object(search, '_fetch', return_value=raw):
            rows, reason = search._search_one('sogou', 'fixture', 5)
        self.assertIsNone(rows)
        self.assertIn('access_challenge', reason)
        self.assertFalse(access_challenge('<article>如何设计 CAPTCHA 验证码</article>'))
        self.assertTrue(search_index('https://cn.bing.com/search?q=fixture'))
        self.assertFalse(search_index('https://example.org/search-engine-paper'))

    def test_backends_share_one_time_allowance(self):
        with patch.object(fetch.time, 'monotonic', side_effect=[0, 0, 21]), \
                patch.object(fetch, '_try_httpx', return_value=None) as first, \
                patch.object(fetch, '_try_requests') as second:
            result = fetch.web_fetch('https://example.org/article')
        self.assertEqual(result['status'], 'unavailable')
        self.assertEqual(first.call_args.kwargs['timeout'], 20)
        second.assert_not_called()

    def test_same_page_under_new_urls_is_not_new_fetch_progress(self):
        progress = PageProgress(max_stalled=2)
        for i in range(3):
            progress.observe(f'https://example.org/{i}', {'result': f'[https://example.org/{i}]\n'+'重复首页。'*30})
        self.assertTrue(progress.stopped)
        self.assertEqual(progress.stalled, 2)


if __name__ == '__main__':
    unittest.main()
