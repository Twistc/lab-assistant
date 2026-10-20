import io
import json
import tempfile
import threading
import types
import unittest
import urllib.error
import sys
from pathlib import Path
from unittest.mock import Mock, patch

from research.api import handle
from research.engine import ResearchService
from research.model import Budget, ModelClient
from research.store import Store


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name) / "api.db")
        self.service = types.SimpleNamespace(store=self.store)
        self.root = Path(self.temp.name)
        self.api_file = patch("research.api.__file__", str(self.root / "research" / "api.py"))
        self.api_file.start()
        self.addCleanup(self.api_file.stop)
        self.handler = types.SimpleNamespace(headers={"Host": "127.0.0.1:9890"}, _json=Mock())
        self.patch_service = patch("research.api.get_service", return_value=self.service)
        self.patch_service.start()
        self.addCleanup(self.patch_service.stop)

    def invoke(self, method, path, params=None, body=None):
        self.handler._json.reset_mock()
        handle(self.handler, method, "/api/research/" + path, params or {}, body)
        return self.handler._json.call_args.args

    def test_cross_origin_mutation_rejected(self):
        self.handler.headers["Origin"] = "https://example.invalid"
        self.assertEqual(self.invoke("POST", "sources", body={"name": "x", "content": "text"})[0], 403)
        self.assertEqual(self.store.sources(), [])

    def test_import_memory_source_and_output_roundtrip(self):
        code, source = self.invoke("POST", "sources", body={"name": "note.md", "content": "cache = 60 seconds"})
        self.assertEqual(code, 200)
        code, tree = self.invoke("GET", "memory", {"source_id": [source["id"]]})
        self.assertEqual(code, 200)
        self.assertTrue(any(n["kind"] == "summary" for n in tree["nodes"]))
        ref = self.store.save_output("task", "node", "read", "exact output")
        self.assertEqual(self.invoke("GET", "output", {"task_id": ["task"], "ref": [ref]}), (200, {"content": "exact output"}))
        self.assertEqual(self.invoke("GET", "output", {"task_id": ["other"], "ref": [ref]})[0], 404)

    def test_configuration_status_does_not_disclose_secret(self):
        cfg = types.SimpleNamespace(model="test", provider="deepseek", base_url="https://example.invalid", api_key="test-secret")
        self.service.engine = types.SimpleNamespace(_settings=lambda: {"max_model_calls": 12})
        with patch("research.api.LLMConfig.from_config", return_value=cfg):
            code, result = self.invoke("GET", "status")
        self.assertEqual(code, 200)
        self.assertTrue(result["configured"])
        self.assertNotIn("test-secret", json.dumps(result))

    def test_invalid_budget_does_not_partially_save_model(self):
        original = {"model": "before", "base_url": "https://example.invalid", "api_key": "fixture"}
        config = self.root / "model_config.json"
        config.write_text(json.dumps(original), encoding="utf-8")
        code, _ = self.invoke("POST", "settings", body={"model": "after", "max_seconds": "invalid"})
        self.assertEqual(code, 400)
        self.assertEqual(json.loads(config.read_text(encoding="utf-8")), original)
        self.assertFalse((self.root / "lab_config.json").exists())

    def test_settings_validate_save_and_reload_without_echoing_key(self):
        config = self.root / "model_config.json"
        config.write_text(json.dumps({"model": "before", "base_url": "https://example.invalid",
                                      "api_key": "fixture-secret", "extra": "preserved"}), encoding="utf-8")
        fake_server = types.SimpleNamespace(_config_lock=threading.RLock(), _model_config=object())
        with patch.dict(sys.modules, {"server": fake_server}):
            for value in (True, 1.5, -1, 3601):
                with self.subTest(value=value):
                    self.assertEqual(self.invoke("POST", "settings", body={"max_seconds": value})[0], 400)
            code, result = self.invoke("POST", "settings", body={"model": "after", "api_key": "", "max_seconds": "45"})
        self.assertEqual(code, 200)
        self.assertNotIn("fixture-secret", json.dumps(result))
        self.assertIsNone(fake_server._model_config)
        saved = json.loads(config.read_text(encoding="utf-8"))
        self.assertEqual((saved["model"], saved["api_key"], saved["extra"]), ("after", "fixture-secret", "preserved"))
        self.assertEqual(json.loads((self.root / "lab_config.json").read_text())["max_seconds"], 45)

    def test_write_failure_rolls_back_config_and_preserves_cache(self):
        config, settings = self.root / 'model_config.json', self.root / 'lab_config.json'
        config.write_text(json.dumps({'model':'before','base_url':'https://example.invalid'}), encoding='utf-8')
        settings.write_text('{"max_seconds":30}', encoding='utf-8')
        before = {p: p.read_bytes() for p in (config, settings)}
        cached = object()
        fake_server = types.SimpleNamespace(_config_lock=threading.RLock(), _model_config=cached)
        original_replace = Path.replace
        def fail_settings(path, target):
            if Path(target) == settings:
                raise PermissionError('fixture disk failure')
            return original_replace(path, target)
        with patch.dict(sys.modules, {'server':fake_server}), patch.object(Path, 'replace', fail_settings):
            code, _ = self.invoke('POST', 'settings', body={'model':'after', 'max_seconds':90})
        self.assertEqual(code, 500)
        self.assertEqual({p: p.read_bytes() for p in before}, before)
        self.assertIs(fake_server._model_config, cached)
        self.assertEqual(list(self.root.glob('*.tmp')), [])


class QueueTests(unittest.TestCase):
    def test_failure_before_engine_loop_has_terminal_status(self):
        with tempfile.TemporaryDirectory() as temp:
            service = ResearchService(temp)
            source = service.store.upsert_source('note', 'some text')
            task = service.store.create_task('question', [source['id']])
            with patch.object(service.engine, '_settings', side_effect=ValueError('fixture invalid settings')):
                service.resume(task['id'])
                service.pool.shutdown(wait=True)
            self.assertEqual(service.store.task(task['id'])['status'], 'failed')
            self.assertIn('fixture invalid settings', service.store.task(task['id'])['error'])
            self.assertNotIn(task['id'], service.active)
            service.close()

    def test_cancelled_queue_does_not_start_model_work(self):
        from concurrent.futures import ThreadPoolExecutor
        with tempfile.TemporaryDirectory() as temp:
            service = ResearchService(temp)
            service.pool.shutdown(wait=True)
            service.pool = ThreadPoolExecutor(max_workers=1)
            release = threading.Event()
            service.pool.submit(release.wait, 5)
            source = service.store.upsert_source('note', 'some text')
            task = service.store.create_task('question', [source['id']])
            with patch.object(service.engine, 'model') as model:
                try:
                    service.resume(task['id'])
                    self.assertEqual(service.cancel(task['id'])['status'], 'cancelling')
                finally:
                    release.set()
                    service.pool.shutdown(wait=True)
                self.assertEqual(service.store.task(task['id'])['status'], 'cancelled')
                model.complete.assert_not_called()
                model.json.assert_not_called()
            service.close()

    def test_cancel_during_completion_cannot_revert_terminal_state(self):
        with tempfile.TemporaryDirectory() as temp:
            service = ResearchService(temp)
            self.addCleanup(service.close)
            source = service.store.upsert_source("note", "some text")
            task = service.store.create_task("question", [source["id"]])
            finished, release = threading.Event(), threading.Event()

            def complete(task_id, cancel):
                service.store.finish_task(task_id, {source["id"]: 1}, "done", "", {}, {"markdown": "report"})
                finished.set()
                if not release.wait(5):
                    raise AssertionError("test did not release completed worker")

            try:
                with patch.object(service.engine, "run", side_effect=complete):
                    service.resume(task["id"])
                    self.assertTrue(finished.wait(5))
                    self.assertEqual(service.cancel(task["id"])["status"], "done")
                    self.assertEqual(service.store.task(task["id"])["status"], "done")
            finally:
                release.set()
                service.pool.shutdown(wait=True)

    def test_duplicate_resume_and_queue_limit(self):
        with tempfile.TemporaryDirectory() as temp:
            store = Store(Path(temp) / "queue.db")
            source = store.upsert_source("note", "some text")
            service = ResearchService.__new__(ResearchService)
            service.store = store
            service.lock, service.active, service.pool = threading.Lock(), {}, Mock()
            tasks = [store.create_task("question", [source["id"]]) for _ in range(7)]
            service.resume(tasks[0]["id"])
            self.assertTrue(service.resume(tasks[0]["id"])["already_running"])
            for task in tasks[1:6]:
                service.resume(task["id"])
            with self.assertRaises(ValueError):
                service.resume(tasks[6]["id"])
            self.assertEqual(service.pool.submit.call_count, 6)
            service.cancel(tasks[0]["id"])
            self.assertTrue(service.active[tasks[0]["id"]].is_set())


class ModelTransportTests(unittest.TestCase):
    def setUp(self):
        self.config = types.SimpleNamespace(api_key="fixture", protocol="openai", provider="deepseek", model="test",
                                            max_tokens=4000, base_url="https://example.invalid", extra_headers={})
        self.client = ModelClient("unused.json")

    def test_transient_retry_consumes_shared_budget(self):
        response = io.BytesIO(json.dumps({"choices": [{"message": {"role": "assistant", "content": "ok"}}],
                                          "usage": {"prompt_tokens": 10, "completion_tokens": 3}}).encode())
        budget = Budget()
        with patch("research.model.LLMConfig.from_config", return_value=self.config), patch(
                "research.model.urllib.request.urlopen", side_effect=[ConnectionResetError(), response]) as request:
            result = self.client.complete([{"role": "user", "content": "hello"}], budget)
        self.assertEqual(result["content"], "ok")
        self.assertEqual((budget.calls, budget.retries, request.call_count), (2, 1, 2))

    def test_authentication_error_is_not_retried_or_echoed(self):
        error = urllib.error.HTTPError("https://example.invalid", 401, "private error", {}, None)
        with patch("research.model.LLMConfig.from_config", return_value=self.config), patch(
                "research.model.urllib.request.urlopen", side_effect=error) as request:
            with self.assertRaises(RuntimeError) as raised:
                self.client.complete([{"role": "user", "content": "hello"}], Budget())
        self.assertEqual(request.call_count, 1)
        self.assertNotIn("private error", str(raised.exception))
        self.assertNotIn("fixture", str(raised.exception))


if __name__ == "__main__":
    unittest.main()
