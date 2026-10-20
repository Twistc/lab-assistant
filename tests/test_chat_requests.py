import concurrent.futures
from contextlib import closing
import sqlite3
import tempfile
import unittest
from pathlib import Path

from personal.chat_requests import ChatRequests, RequestConflict


class ChatRequestTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "chat.db"
        with closing(sqlite3.connect(self.path)) as conn, conn:
            conn.execute("CREATE TABLE topics(id TEXT PRIMARY KEY)")
            conn.executemany("INSERT INTO topics VALUES(?)", [("one",), ("two",)])
        self.requests = ChatRequests(self.path)

    def test_equal_messages_are_new_turns_with_different_ids(self):
        for request_id in ("send-1", "send-2", "send-3"):
            self.assertIsNone(self.requests.claim("one", request_id, "你好", []))
            self.requests.finish("one", request_id, 200, {"response": "你好！", "request_id": request_id})
        with self.requests.connect() as conn:
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM chat_requests").fetchone()[0], 3)

    def test_same_id_replays_its_own_reply_not_a_later_turn(self):
        self.requests.claim("one", "old", "你好", [])
        original = {"response": "first reply", "assistant_message_id": 7, "request_id": "old"}
        self.requests.finish("one", "old", 200, original)
        self.requests.claim("one", "later", "你好", [])
        self.requests.finish("one", "later", 200, {"response": "later reply", "assistant_message_id": 9})
        self.assertEqual(self.requests.claim("one", "old", "你好", []), (200, {**original, "replayed": True}))

    def test_running_request_has_explicit_processing_state(self):
        self.requests.claim("one", "same", "hello", [])
        code, payload = self.requests.claim("one", "same", "hello", [])
        self.assertEqual(code, 202)
        self.assertEqual(payload["status"], "processing")
        self.assertEqual(payload["request_id"], "same")

    def test_same_id_with_changed_text_or_attachment_is_rejected(self):
        self.requests.claim("one", "same", "read", ["a.md"])
        for message, attachments in (("changed", ["a.md"]), ("read", ["b.md"])):
            with self.assertRaises(RequestConflict):
                self.requests.claim("one", "same", message, attachments)

    def test_concurrent_retries_claim_exactly_one_execution(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: self.requests.claim("one", "concurrent", "hello", []), range(8)))
        self.assertEqual(results.count(None), 1)
        self.assertTrue(all(r is None or r[0] == 202 for r in results))

    def test_request_ids_are_scoped_to_topic(self):
        self.assertIsNone(self.requests.claim("one", "same", "hello", []))
        self.assertIsNone(self.requests.claim("two", "same", "hello", []))

    def test_restart_marks_incomplete_requests_but_preserves_completed_reply(self):
        self.requests.claim("one", "pending", "hello", [])
        self.requests.claim("one", "done", "hello", [])
        self.requests.finish("one", "done", 200, {"response": "saved"})
        restarted = ChatRequests(self.path)
        restarted.recover_interrupted()
        code, payload = restarted.claim("one", "pending", "hello", [])
        self.assertEqual((code, payload["status"]), (409, "interrupted"))
        self.assertEqual(restarted.claim("one", "done", "hello", [])[1]["response"], "saved")
        self.assertIsNone(restarted.claim("one", "new-send", "hello", []))

    def test_legacy_clients_get_new_ids_and_invalid_ids_are_rejected(self):
        self.assertNotEqual(ChatRequests.request_id(), ChatRequests.request_id())
        for invalid in ("a" * 129, [], "bad id", "你好"):
            with self.assertRaises(ValueError):
                ChatRequests.request_id(invalid)

    def test_deleting_topic_removes_delivery_records(self):
        self.requests.claim("one", "r", "hello", [])
        with self.requests.connect() as conn:
            conn.execute("DELETE FROM topics WHERE id='one'")
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM chat_requests").fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
