import copy
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from intelligence.source_ledger import SourceLedger
from personal.context import archive_result
from research.store import Store
from tools import web_fetch, web_search, search_providers


class SourceWorkflowTests(unittest.TestCase):
    def test_newly_located_evidence_invalidates_review_but_repeated_reads_reuse_it(self):
        from intelligence.evidence_review import EvidenceReview
        from tests.test_task_quality import review_answer
        from tools.research_tools import read_evidence
        from unittest.mock import Mock
        for mode in ('query', 'offset'):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                (root/'report.md').write_text('子任务失败后会取消剩余任务。', encoding='utf-8')
                review = EvidenceReview('依据提供的文档解释子任务失败后的行为')
                text = 'Unrelated introduction. '*1000+'TaskGroup cancels remaining tasks after an exception.'+' Tail material.'*800
                source = review.observe('web_fetch', {'url': 'https://example.org/docs'}, text)
                def answer(_, payload):
                    data = json.loads(payload)
                    for item in data['sources']:
                        for span in item['spans']:
                            if 'TaskGroup cancels' in span['text']:
                                return review_answer(payload, 'supported', 'external_fact',
                                    [{'source_id': item['id'], 'span_id': span['id']}])
                    return review_answer(payload, 'insufficient', 'external_fact')
                client = Mock(json=Mock(side_effect=answer))
                self.assertEqual(review.review(root, ['report.md'], client)['status'], 'needs_revision')
                turn = Mock(); turn.evidence_review = review
                args = {'query': 'TaskGroup cancels exception'} if mode == 'query' else {'offset': text.index('TaskGroup')}
                with patch('intelligence.runtime.current', return_value=turn):
                    read_evidence(source['id'], **args)
                    self.assertEqual(review.review(root, ['report.md'], client)['status'], 'reviewed')
                    read_evidence(source['id'], **args)
                    self.assertEqual(review.review(root, ['report.md'], client)['status'], 'reviewed')
                self.assertEqual(client.json.call_count, 2)

    def test_review_reuses_english_evidence_focused_by_chinese_writer(self):
        ledger = SourceLedger()
        source = ledger.observe('web_fetch', {'url': 'https://example.org/docs'},
            'Unrelated introduction. '*600+'TaskGroup cancels remaining tasks after an exception.'+' Tail material.'*800)
        focus = ledger.context('TaskGroup cancels exception', source_id=source['id'])
        review = ledger.review_context([{'text': '子任务失败后会取消剩余任务。'}])
        self.assertIn('TaskGroup cancels', focus[0]['content'])
        self.assertIn('TaskGroup cancels', review[0]['content'])

    def test_source_version_lookup_outage_never_turns_stale_cached_success_into_pass(self):
        from intelligence.runtime import Service, Turn
        from tests.test_task_quality import docx
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); workspace = root/'workspace'; workspace.mkdir()
            docx(workspace/'report.docx', ['正文'])
            turn = Turn(Service(root), 't', 'r', 'general', '写文档', workspace, [], threading.Event())
            turn.evidence_review.sources['s'] = {'kind': 'imported_original', 'memory_id': 'm'}
            with patch('research.engine.get_service', side_effect=OSError('fixture outage')):
                turn.review_delivery([{'name': 'report.docx'}])
                self.assertEqual(turn.last_evidence['status'], 'unverified')
                self.assertEqual(turn.verify([{'name': 'report.docx'}])['status'], 'unverified')

    def test_title_only_edits_compare_actual_body_and_do_not_ask_critic_to_guess(self):
        from intelligence.runtime import Service, Turn
        from tests.test_task_quality import docx
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); workspace = root/'workspace'; workspace.mkdir()
            docx(workspace/'old.docx', ['旧标题', '应当保留的正文。'])
            turn = Turn(Service(root), 't', 'r', 'general', '只把标题改成《新标题》，正文一字不改，发Word给我', workspace, [], threading.Event())
            turn.review_client = Mock()
            docx(workspace/'new.docx', ['新标题', '应当保留的正文。'])
            result = turn.check_delivery([{'name': 'new.docx'}])
            self.assertEqual(result['document_edit']['status'], 'passed')
            turn.review_client.json.assert_not_called()
            docx(workspace/'new.docx', ['新标题', '我顺便润色了正文。'])
            self.assertEqual(turn.check_delivery([{'name': 'new.docx'}])['status'], 'failed')

    def test_title_edit_uses_the_named_original_instead_of_a_newer_unrelated_file(self):
        import os
        from intelligence.document_edit import DocumentEdit
        from tests.test_task_quality import docx
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            docx(root/'original.docx', ['原标题', '应当保留的正文。'])
            docx(root/'unrelated.docx', ['别的标题', '不相关的正文。'])
            os.utime(root/'original.docx', (1, 1))
            edit = DocumentEdit('只把标题改成《新标题》，正文一字不改。原文件是 original.docx。', root)
            docx(root/'new.docx', ['新标题', '应当保留的正文。'])
            self.assertEqual(edit.verify(root, ['new.docx'])['status'], 'passed')
            self.assertEqual(edit.source, 'original.docx')
            ambiguous = DocumentEdit('只把标题改成《新标题》，正文一字不改：original.docx 和 unrelated.docx。', root)
            self.assertEqual(ambiguous.verify(root, ['new.docx'])['status'], 'unverified')

    def test_source_tools_are_in_the_real_always_on_and_discovery_manifests(self):
        import tools.research_tools
        from tools.registry import get_always_on_tool_defs, get_folded_group_defs
        from intelligence.runtime import DOCUMENT_TOOLS
        required = {'search_sources', 'read_source_evidence', 'read_evidence'}
        self.assertTrue(required <= {t['name'] for t in get_always_on_tool_defs()})
        self.assertTrue(required <= {t['name'] for t in get_folded_group_defs('research')})
        self.assertTrue(required <= DOCUMENT_TOOLS)

    def test_targeted_evidence_read_is_bound_to_current_turn(self):
        from tools.research_tools import read_evidence
        from unittest.mock import Mock
        ledger = SourceLedger()
        item = ledger.observe('web_fetch', {'url': 'https://example.org/report'}, '无关内容。'*1800+'\n实验组96千瓦时。')
        turn = Mock(); turn.evidence_review.ledger = ledger; turn.evidence_review.sources = ledger.sources
        with patch('intelligence.runtime.current', return_value=turn):
            result = read_evidence(item['id'], '实验组96千瓦时')
            self.assertIn('实验组96', result['source_context'][0]['content'])
            with self.assertRaises(ValueError): read_evidence('another_turn_id')
            self.assertFalse(read_evidence(item['id'], offset=50000)['has_more'])
        with patch('intelligence.runtime.current', return_value=None), self.assertRaises(ValueError):
            read_evidence(item['id'])

    def test_redirect_provenance_and_text_beyond_old_8000_limit_survive(self):
        text = '<title>试验报告</title><main>'+'无关背景。'*1800+'\n项目乙耗电从120降为96千瓦时。'+'</main>'
        with patch.object(web_fetch, '_try_httpx', return_value={'raw': text, 'url': 'https://example.org/report-v2'}):
            result = web_fetch.web_fetch('https://example.org/link')
        self.assertEqual(result['url'], 'https://example.org/report-v2')
        self.assertIn('120降为96', result['content'])
        ledger = SourceLedger(); entry = ledger.observe('web_fetch', {'url': 'https://example.org/link'}, {'result': result})
        excerpts = ledger.context('项目乙耗电120降为96千瓦时')
        self.assertIn('120降为96', excerpts[0]['content'])
        self.assertEqual(excerpts[0]['sha256'], entry['sha256'])
        self.assertGreater(len(entry['content']), 8000)

    def test_redirect_to_search_is_not_an_article(self):
        with patch.object(web_fetch, '_try_httpx', return_value={'raw': '结果摘要。'*100, 'url': 'https://www.bing.com/search?q=test'}):
            result = web_fetch.web_fetch('https://example.org/link')
        self.assertEqual(result['status'], 'search_index')
        self.assertFalse(SourceLedger().observe('web_fetch', {'url': 'https://example.org/link'}, result))

    def test_source_library_original_is_readable_but_summary_and_stale_are_not(self):
        with tempfile.TemporaryDirectory() as temp:
            store = Store(Path(temp)/'lab.db')
            source = store.upsert_source('试验资料', '试验组耗电从120降至96千瓦时。'*12)
            hits = store.retrieve('试验组耗电', [source['id']])
            ledger = SourceLedger()
            ledger.observe('search_sources', {}, hits)
            self.assertFalse(ledger.sources)
            memory = store.read_memory(hits[0]['memory_id'])
            entry = ledger.observe('read_source_evidence', {'memory_id': memory['id']}, memory)
            self.assertEqual(entry['version'], 1)
            self.assertEqual(entry['library_source_id'], source['id'])
            self.assertNotIn('source_id', entry)  # Avoid confusing library IDs with citation IDs.
            self.assertEqual(entry['content'], memory['content'])
            store.upsert_source('试验资料', '试验组耗电已修订为90千瓦时。'*12, source['id'])
            stale = store.read_memory(memory['id'], allow_stale=True)
            self.assertIsNone(SourceLedger().observe('read_source_evidence', {}, stale))
            self.assertEqual(len(ledger.validate_imports(store.read_memory)), 1)
            self.assertFalse(ledger.sources)

    def test_archived_article_preserves_relevant_excerpt_and_full_restore(self):
        from unittest.mock import Mock
        personal = Mock(); personal.store.save_output.return_value = 'article-ref'
        value = {'status': 'ok', 'content': '导航。'*2500, 'source_context': [{'id': 'src_1', 'content': '尾部有效数据'}]}
        raw = json.dumps({'result': value}, ensure_ascii=False)
        compact = json.loads(archive_result(personal, 't1', 'c1', 'web_fetch', raw))
        self.assertEqual(compact['source_context'][0]['content'], '尾部有效数据')
        self.assertEqual(personal.store.save_output.call_args.args[-1], raw)
        self.assertEqual(compact['archived_result'], 'article-ref')

    def test_search_failures_are_shared_by_concurrent_callers(self):
        calls = []
        started, release = threading.Event(), threading.Event()
        def work():
            calls.append(1); started.set(); release.wait(2)
            return {'status': 'unavailable', 'items': []}
        with patch.object(web_search, '_cache', {}), patch.object(web_search, '_inflight', {}), ThreadPoolExecutor(max_workers=6) as pool:
            leader = pool.submit(web_search._run_single_flight, 'same', work)
            self.assertTrue(started.wait(1))
            followers = [pool.submit(web_search._run_single_flight, 'same', work) for _ in range(5)]
            release.set()
            results = [leader.result(3), *(p.result(3) for p in followers)]
        self.assertEqual(len(calls), 1)
        results[0]['items'].append('local change')
        self.assertTrue(all(r['items'] == [] for r in results[1:]))

    def test_different_queries_do_not_repeat_known_challenge_until_cooldown_expires(self):
        with patch.object(web_search, '_cache', {}), patch.object(web_search, '_cooldowns', {}), \
                patch.object(web_search, 'ENGINE_ORDER', ('sogou',)), \
                patch.object(web_search, '_search_one', return_value=(None, 'access_challenge')) as engine:
            first = web_search.web_search('新能源销量')
            second = web_search.web_search('大学生薪资')
        self.assertEqual(engine.call_count, 1)
        self.assertEqual(first['status'], 'unavailable')
        self.assertEqual(second['attempts'][0]['status'], 'cooldown')
        with patch.object(web_search, '_cooldowns', {}), patch.object(web_search.time, 'monotonic', side_effect=[0, 301]):
            self.assertEqual(web_search._cooldown('x', 'access_challenge'), 300)
            self.assertEqual(web_search._cooldown('x'), 0)

    def test_optional_api_failure_falls_back_and_configuration_scopes_cache(self):
        config = {'provider': 'tavily', 'endpoint': 'https://example.org', 'key': 'fixture', 'fallback': True}
        rows = [{'title': '新能源汽车销量报告', 'url': 'https://example.org/report', 'snippet': '销量数据'}]
        with patch.object(search_providers, 'configuration', return_value=config), \
                patch.object(search_providers, 'search', return_value=(None, 'http_429')), \
                patch.object(web_search, '_search_one', return_value=(rows, None)), \
                patch.object(web_search, '_cache', {}), patch.object(web_search, '_cooldowns', {}):
            result = web_search.web_search('新能源汽车销量')
        self.assertEqual(result['engine'], 'bing')
        self.assertEqual(result['attempts'][0]['reason'], 'http_429')
        self.assertNotEqual(search_providers.identity(config), search_providers.identity({**config, 'key': 'updated'}))
        self.assertNotIn('fixture', json.dumps(result))

    def test_generic_navigation_links_cannot_be_parsed_as_search_results(self):
        html = '<html><a href="https://example.org/login">登录查看最新数据报告</a></html>'
        with patch.object(web_search, '_fetch', return_value=html):
            rows, reason = web_search._search_one('bing', '数据', 5)
        self.assertIsNone(rows)
        self.assertIn('no results', reason)

    def test_search_uses_remaining_deadline_for_last_provider(self):
        with patch.object(web_search, '_cache', {}), patch.object(web_search, '_cooldowns', {}), \
                patch.object(web_search, 'ENGINE_ORDER', ('bing',)), \
                patch.object(web_search, '_search_one', return_value=([], None)) as engine, \
                patch.object(web_search.time, 'monotonic', side_effect=[0, 13.5, 13.5, 13.6]):
            web_search.web_search('fixture deadline unique')
        self.assertEqual(engine.call_args.kwargs['timeout'], .5)

    def test_structured_provider_http_contracts_without_external_credentials(self):
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
        from urllib.parse import urlsplit, parse_qs
        seen = []
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args): pass
            def respond(self):
                raw = json.dumps({'results': [{'title': '试验结果', 'url': 'https://example.org/report', 'content': '来源摘要'}]}).encode()
                self.send_response(200); self.send_header('Content-Length', str(len(raw))); self.end_headers(); self.wfile.write(raw)
            def do_GET(self):
                seen.append(('get', parse_qs(urlsplit(self.path).query)))
                self.respond()
            def do_POST(self):
                seen.append(('post', json.loads(self.rfile.read(int(self.headers['Content-Length']))), self.headers.get('Authorization')))
                self.respond()
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        worker = threading.Thread(target=server.serve_forever, daemon=True); worker.start()
        try:
            base = 'http://127.0.0.1:'+str(server.server_port)
            for provider in ('searxng','tavily'):
                rows, reason = search_providers.search({'provider': provider, 'endpoint': base, 'key': 'fixture'}, '中文查询', 5, 2)
                self.assertIsNone(reason); self.assertEqual(rows[0]['snippet'], '来源摘要')
            self.assertEqual(seen[0][1]['q'], ['中文查询'])
            self.assertFalse(seen[1][1]['include_answer'])
            self.assertEqual(seen[1][2], 'Bearer fixture')
            self.assertNotIn('api_key', seen[1][1])
        finally:
            server.shutdown(); server.server_close(); worker.join(2)


if __name__ == '__main__':
    unittest.main()
