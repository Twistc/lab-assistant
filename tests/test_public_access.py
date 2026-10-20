import concurrent.futures
import io
import json
import os
from pathlib import Path
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

import public_access as access
from db import Database


class PublicAccessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.db = Database(str(self.root / 'chat.db'))
        self.addCleanup(self.db.close_thread)
        self.tid = self.db.create_topic('public-test')['id']
        self.env = patch.dict(os.environ, {'LAB_PUBLIC_MODE': '1', 'LAB_PUBLIC_ORIGIN': 'https://lab.test'})
        self.env.start()
        self.addCleanup(self.env.stop)
        self.handler = types.SimpleNamespace(command='GET', path='/', headers={}, db=self.db,
                                             _json=Mock(), send_response=Mock(), send_header=Mock(),
                                             end_headers=Mock(), wfile=io.BytesIO())

    def test_admin_apis_closed_for_all_methods(self):
        for method, path in [('GET', 'models/fallback-chain'), ('POST', 'model-key'),
                             ('DELETE', 'model-key'), ('POST', 'research/settings'),
                             ('POST', 'workspace'), ('GET', 'list-dir'), ('GET', 'raw-api-logs'),
                             ('POST', 'generate-image'), ('GET', 'web-proxy')]:
            self.handler.command, self.handler.path = method, '/api/' + path
            self.handler.headers = {'Content-Type': 'application/json'}
            self.assertTrue(access.guard(self.handler, self.root), path)
            self.assertEqual(self.handler._json.call_args.args[0], 403)

    def test_origin_and_body_length(self):
        self.handler.command, self.handler.path = 'POST', '/api/chat'
        for headers, status in [({'Origin': 'https://other.test'}, 403),
                                ({'Content-Length': '-1'}, 413),
                                ({'Content-Length': str(access.MAX_BODY+1)}, 413),
                                ({'Content-Length': 'NaN'}, 400),
                                ({'Content-Type': 'text/plain'}, 415)]:
            self.handler.headers = headers
            self.assertTrue(access.guard(self.handler, self.root))
            self.assertEqual(self.handler._json.call_args.args[0], status)

    def test_friends_can_follow_external_links_but_cross_site_api_is_rejected(self):
        self.handler.headers = {'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'navigate'}
        for path in ['/', '/research', '/assistant-avatar.jpg']:
            self.handler.path = path
            self.assertFalse(access.guard(self.handler, self.root))
        self.handler.path = '/api/topics'
        self.assertTrue(access.guard(self.handler, self.root))
        self.assertEqual(self.handler._json.call_args.args[0], 403)

    def test_workspace_boundary_traversal_prefix_and_symlink(self):
        base = access.workspace(self.root, self.tid, self.db)
        self.assertEqual(access.resolve_file(base, 'notes/a.md'), base / 'notes/a.md')
        for path in ['../secret', str(base) + '-other/key', str(self.root / 'model_config.json')]:
            with self.assertRaises(ValueError): access.resolve_file(base, path)
        with self.assertRaises(ValueError): access.workspace(self.root, '../escape', self.db)
        try:
            (base / 'link').symlink_to(self.root, target_is_directory=True)
        except OSError:
            return  # Windows may require symlink privileges; Linux acceptance covers it.
        with self.assertRaises(ValueError): access.resolve_file(base, 'link/chat.db')

    def test_upload_download_and_escape_do_not_touch_secret(self):
        secret = self.root / 'secret.txt'
        secret.write_text('private', encoding='utf-8')
        self.handler.path, self.handler.command = '/api/upload', 'POST'
        data = {'topic_id': self.tid, 'filename': 'note.md', 'data': 'aGVsbG8='}
        self.assertTrue(access.handle_body(self.handler, self.root, data))
        self.assertEqual(self.handler._json.call_args.args[0], 200)
        base = access.workspace(self.root, self.tid, self.db)
        self.assertEqual((base / 'note.md').read_text(), 'hello')
        for change in [{'filename': '../secret.txt'}, {'dest_dir': str(self.root)}, {'data': '!!!!'}]:
            self.assertTrue(access.handle_body(self.handler, self.root, {**data, **change}))
            self.assertEqual(self.handler._json.call_args.args[0], 400)
        self.handler.command = 'GET'
        access.files(self.handler, self.root, 'mission-file', {'topic_id': [self.tid], 'file': ['note.md']})
        self.assertEqual(self.handler.wfile.getvalue(), b'hello')
        access.files(self.handler, self.root, 'mission-file', {'topic_id': [self.tid], 'file': [str(secret)]})
        self.assertEqual(self.handler._json.call_args.args[0], 400)
        self.assertEqual(secret.read_text(), 'private')

    def test_attachment_paths_and_arbitrary_json_rejected(self):
        self.handler.path = '/api/chat'
        for payload in [[], {'message': 'x', 'topic_id': self.tid, 'attachments': ['../../model_config.json']}]:
            self.assertTrue(access.handle_body(self.handler, self.root, payload))
            self.assertEqual(self.handler._json.call_args.args[0], 400)

    def test_tool_guard_applies_even_without_role_context_and_to_nested_calls(self):
        from tools.registry import execute_tool
        import tools.meta_tools
        for name in ['bash', 'run_python', 'mcp_arbitrary', 'hot_reload', 'web_fetch']:
            self.assertIn('error', execute_tool(name, {}))
            result = execute_tool('execute_advanced_tool', {'name': name, 'args': {}})
            self.assertIn('error', json.dumps(result))

    def test_daily_allowance_atomic_persistent_and_shared(self):
        def reserve(_):
            try:
                access.reserve_model_call([{'role': 'user', 'content': 'hello'}], max_output=8)
                return True
            except ValueError:
                return False
        with patch.object(access, 'ROOT', self.root), patch.dict(os.environ, {'LAB_DAILY_CALLS': '5', 'LAB_DAILY_TOKENS': '100000'}):
            with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
                self.assertEqual(sum(pool.map(reserve, range(15))), 5)
            self.assertFalse(reserve(0))

    def test_local_edition_not_restricted(self):
        with patch.dict(os.environ, {'LAB_PUBLIC_MODE': '0'}):
            self.handler.path = '/api/model-key'
            self.assertFalse(access.guard(self.handler, self.root))
            self.assertTrue(access.tool_allowed('bash'))
            self.assertFalse(access.app_info()['shared'])


if __name__ == '__main__':
    unittest.main()
