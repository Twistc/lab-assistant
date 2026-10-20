"""Behavioral regressions for scope decisions and asynchronous role work."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import sqlite3
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from db import Database
from personal.chat_requests import ChatRequests
from personal.delegation import DelegationService
from personal.memory_decisions import user_sources
from personal.store import PersonalStore
from research.store import Store
from tools.personal_tools import personal_memory
from tools.task_context import (clear_current_topic, set_current_topic, set_current_user_text,
                                set_memory_sources, set_request_id)


class CollaborationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Database(str(Path(self.temp.name) / "chat.db"))
        self.requests = ChatRequests(self.db.path)
        self.personal = PersonalStore(Store(Path(self.temp.name) / "research.db"))
        self.db.create_topic(topic_id="parent")
        self.db.create_topic(topic_id="other")
        self.personal.bind_agent("parent", "general")
        self.personal.bind_agent("other", "researcher")
        self.db.set_active_topic_id("parent")
        self.lock = threading.RLock()
        self.busy = set()
        self.started, self.release = threading.Event(), threading.Event()
        self.created, self.runs, self.cancelled = [], [], []
        self.service = DelegationService(self.db, self.personal, self.create_child, self.run_child,
            self.cancelled.append, self.lock, lambda tid: tid in self.busy, workers=2)
        self.addCleanup(self.cleanup)
        self.addCleanup(clear_current_topic)

    def cleanup(self):
        self.release.set()
        self.service.close()
        self.service.pool.shutdown(wait=True)
        self.db._get_conn().close()

    def create_child(self, task):
        child_id = "child-" + task["id"]
        self.db.create_topic(topic_id=child_id)
        self.personal.bind_agent(child_id, task["target_agent_id"], source_topic_id=task["parent_topic_id"], brief=task["brief"])
        self.created.append(child_id)
        return child_id

    def run_child(self, task):
        self.runs.append(task["id"])
        self.started.set()
        if not self.release.wait(5):
            return 500, {"error": "fixture gate timed out"}
        return 200, {"response": "RESULT-" + task["title"]}

    def offer(self, title="build", request="turn-1"):
        return self.service.offer("parent", "engineer", title, "Design and verify a small API", request)

    def complete(self, task):
        self.service.decide("parent", task["id"], "delegate")
        self.service.tick()
        self.assertTrue(self.started.wait(3))
        self.release.set()
        self.service.futures[task["id"]].result(timeout=5)

    def evidence(self, current="这种记忆要一直记住呀", original="我叫刘小雨"):
        user_id = self.db.add_message("parent", "user", original)
        self.db.add_message("parent", "ai", "Should I save it?")
        current_id = self.db.add_message("parent", "user", current)
        set_current_topic("parent")
        set_current_user_text(current)
        set_request_id("request-memory")
        set_memory_sources(user_sources(self.db, "parent", through_id=current_id))
        return user_id

    def save(self, **kwargs):
        with patch("tools.personal_tools.get_personal", return_value=self.personal):
            return personal_memory("put", key="user.name", content="刘小雨", evidence="我叫刘小雨", **kwargs)

    def test_name_auto_shares_and_later_confirmation_uses_original_user_row(self):
        user_id = self.evidence()
        saved = self.save()
        self.assertEqual(saved["scope"], "global")
        self.assertIn(str(user_id), saved["evidence"])
        self.assertEqual(self.personal.memories("other")[0]["content"], "刘小雨")

    def test_explicit_private_request_overrides_model_public_guess(self):
        self.evidence(original="只告诉你，我叫刘小雨，不要告诉其他助手")
        saved = self.save(scope="global", category="profile")
        self.assertEqual(saved["scope"], "agent:general")
        self.assertEqual(self.personal.memories("other"), [])

    def test_role_and_project_auto_scope_are_distinct(self):
        self.evidence()
        with patch("tools.personal_tools.get_personal", return_value=self.personal):
            role = personal_memory("put", key="checks", content="tests", evidence="一直记住", category="role")
            self.assertEqual(role["scope"], "agent:general")
            project = self.personal.save_project("parent", title="demo", goal="ship")
            item = personal_memory("put", key="target", content="local", evidence="一直记住", category="project")
            self.assertEqual(item["scope"], project["id"])

    def test_assistant_tool_other_topic_and_synthetic_rows_cannot_be_evidence(self):
        self.db.add_message("parent", "ai", "Assistant invented name")
        self.db.add_message("parent", "tool", "Tool invented name")
        self.db.add_message("other", "user", "Other role private fact")
        last = self.db.add_message("parent", "user", "Synthetic brief", args={"trusted_user": False})
        set_current_topic("parent")
        set_current_user_text("")
        set_memory_sources(user_sources(self.db, "parent", through_id=last))
        with patch("tools.personal_tools.get_personal", return_value=self.personal):
            for bad in ("Assistant invented name", "Tool invented name", "Other role private fact", "Synthetic brief"):
                with self.assertRaises(ValueError):
                    personal_memory("put", key="bad", content=bad, evidence=bad, scope="global")

    def test_future_unconsumed_user_messages_do_not_enter_evidence_snapshot(self):
        first = self.db.add_message("parent", "user", "consumed")
        self.db.add_message("parent", "user", "future")
        self.assertEqual([r["text"] for r in user_sources(self.db, "parent", first)], ["consumed"])

    def test_uncertain_scope_is_durable_and_not_saved_until_user_selects(self):
        self.evidence()
        proposal = self.save(scope="ask")
        self.assertFalse(proposal["saved"])
        self.assertEqual(self.personal.memories("parent"), [])
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(len(reopened.memory_decisions("parent")), 1)
        saved = reopened.resolve_memory("parent", proposal["decision_id"], "global")
        self.assertTrue(saved["saved"])
        self.assertEqual(reopened.resolve_memory("parent", proposal["decision_id"], "global"), saved)
        self.assertEqual(len(reopened.memory_history("parent", saved["memory"]["id"])), 1)
        with self.assertRaises(ValueError):
            reopened.resolve_memory("parent", proposal["decision_id"], "agent")
        with self.assertRaises(KeyError):
            reopened.resolve_memory("other", proposal["decision_id"], "global")

    def test_sensitive_info_requires_choice_even_if_model_predicts_profile(self):
        self.evidence(original="我叫刘小雨，我的住址是某街道")
        self.assertEqual(self.save(category="profile")["status"], "pending")

    def test_skip_never_saves_and_concurrent_scope_choices_only_write_once(self):
        self.evidence()
        proposal = self.save(scope="ask")
        def select(_):
            return self.personal.resolve_memory("parent", proposal["decision_id"], "global")
        with ThreadPoolExecutor(max_workers=4) as pool:
            answers = list(pool.map(select, range(4)))
        self.assertEqual(len({a["memory"]["id"] for a in answers}), 1)
        self.assertEqual(self.personal.memories("parent")[0]["version"], 1)
        set_request_id("next-turn")
        skipped = self.save(scope="ask")
        self.personal.resolve_memory("parent", skipped["decision_id"], "skip")
        self.assertEqual(self.personal.memories("parent")[0]["version"], 1)

    def test_scope_card_rejects_stale_memory_revision(self):
        self.evidence()
        proposal = self.save(scope="ask")
        self.personal.put_memory("parent", "user.name", "newer", scope="global", evidence="UI")
        with self.assertRaises(ValueError):
            self.personal.resolve_memory("parent", proposal["decision_id"], "global")

    def test_offer_is_nonblocking_and_repeat_offer_is_idempotent(self):
        offered = self.offer()
        self.assertEqual(self.offer()["id"], offered["id"])
        self.service.tick()
        self.assertEqual(self.created, [])
        self.assertEqual(self.service.get(offered["id"])["state"], "offered")

    def test_two_concurrent_confirmations_start_one_child_without_switching_parent(self):
        task = self.offer()
        with ThreadPoolExecutor(max_workers=6) as pool:
            list(pool.map(lambda _: self.service.decide("parent", task["id"], "delegate"), range(6)))
        self.service.tick()
        self.assertTrue(self.started.wait(3))
        self.assertEqual(len(self.runs), 1)
        self.assertEqual(self.db.get_active_topic_id(), "parent")
        self.assertEqual(self.service.get(task["id"])["state"], "running")
        self.assertTrue(self.service.get(task["id"])["child_topic_id"])

    def test_main_busy_defers_delivery_and_idle_delivers_once_only_to_origin(self):
        task = self.offer()
        self.busy.add("parent")
        self.complete(task)
        self.service.deliver()
        self.assertEqual(self.db.message_count("parent"), 0)
        self.db.add_message("parent", "ai", "MAIN FINISHED")
        self.busy.clear()
        self.db.set_active_topic_id("other")
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda _: self.service.deliver(), range(4)))
        self.assertEqual(self.db.message_count("parent"), 2)
        self.assertEqual(self.db.message_count("other"), 0)
        rows = self.db.get_messages("parent")
        self.assertEqual(rows[0]["text"], "MAIN FINISHED")
        self.assertIn("RESULT-build", rows[1]["text"])
        self.assertEqual(rows[1]["args"]["event"], "delegation_result")

    def test_restart_replays_undelivered_result_but_not_execution_or_notification(self):
        task = self.offer()
        self.complete(task)
        self.service.recover()
        self.service.deliver()
        self.service.recover()
        self.service.deliver()
        self.assertEqual(len(self.runs), 1)
        self.assertEqual(self.db.message_count("parent"), 1)

    def test_restart_marks_active_interrupted_and_preserves_queued_work(self):
        running = self.offer("running")
        queued = self.offer("queued")
        self.service.decide("parent", queued["id"], "delegate")
        with self.service.connect() as conn:
            conn.execute("UPDATE agent_delegations SET state='running' WHERE id=?", (running["id"],))
        self.service.recover()
        self.assertEqual(self.service.get(running["id"])["state"], "interrupted")
        self.assertEqual(self.service.get(queued["id"])["state"], "queued")
        self.assertEqual(self.runs, [])

    def test_recovery_adopts_completed_request_before_job_commit(self):
        task = self.offer()
        child = self.create_child(task)
        rid = "delegate:" + task["id"]
        self.requests.claim(child, rid, "brief", [])
        self.requests.finish(child, rid, 200, {"response": "ALREADY FINISHED"})
        with self.service.connect() as conn:
            conn.execute("UPDATE agent_delegations SET state='running',child_topic_id=? WHERE id=?", (child, task["id"]))
        self.service.recover()
        recovered = self.service.get(task["id"])
        self.assertEqual(recovered["state"], "succeeded")
        self.assertEqual(recovered["result"], "ALREADY FINISHED")
        self.assertEqual(self.runs, [])

    def test_cancel_queued_never_starts_and_cancel_running_wins_finish_race(self):
        queued = self.offer("queued")
        self.service.decide("parent", queued["id"], "delegate")
        self.service.cancel("parent", queued["id"])
        self.service.tick()
        self.assertEqual(self.runs, [])
        running = self.offer("running")
        self.service.decide("parent", running["id"], "delegate")
        self.service.tick()
        self.assertTrue(self.started.wait(3))
        self.service.cancel("parent", running["id"])
        self.release.set()
        self.service.futures[running["id"]].result(timeout=5)
        self.assertEqual(self.service.get(running["id"])["state"], "cancelled")
        self.assertEqual(len(self.cancelled), 1)

    def test_deleted_origin_never_retargets_completion_to_active_topic(self):
        task = self.offer()
        self.complete(task)
        self.db.delete_topic("parent")
        self.db.set_active_topic_id("other")
        self.service.deliver()
        self.assertEqual(self.db.message_count("other"), 0)
        self.assertEqual(self.service.get(task["id"])["delivered_message_id"], -1)

    def test_cancellation_during_child_creation_prevents_first_model_call(self):
        task = self.offer()
        create = self.service.create_child
        def cancel_before_return(item):
            child = create(item)
            self.service.cancel("parent", item["id"])
            return child
        self.service.create_child = cancel_before_return
        self.service.decide("parent", task["id"], "delegate")
        self.service.tick()
        self.service.futures[task["id"]].result(timeout=5)
        self.assertEqual(self.runs, [])
        self.assertEqual(self.service.get(task["id"])["state"], "cancelled")

    def test_outbox_failure_rolls_back_message_and_delivery_marker_together(self):
        task = self.offer()
        self.complete(task)
        with self.service.connect() as conn:
            conn.execute("CREATE TRIGGER fail_delivery BEFORE UPDATE OF delivered_message_id ON agent_delegations BEGIN SELECT RAISE(ABORT, 'injected failure'); END")
        with self.assertRaises(sqlite3.IntegrityError):
            self.service.deliver()
        self.assertEqual(self.db.message_count("parent"), 0)
        self.assertIsNone(self.service.get(task["id"])["delivered_message_id"])
        with self.service.connect() as conn:
            conn.execute("DROP TRIGGER fail_delivery")
        self.service.deliver()
        self.assertEqual(self.db.message_count("parent"), 1)

    def test_budget_exhaustion_is_partial_not_success(self):
        self.service.run_child = lambda _: (200, {"response": "saved progress", "status": "partial"})
        task = self.offer()
        self.service.decide("parent", task["id"], "delegate")
        self.service.tick()
        self.service.futures[task["id"]].result(timeout=5)
        self.assertEqual(self.service.get(task["id"])["state"], "partial")
        self.service.deliver()
        self.assertIn("需继续", self.db.get_messages("parent")[0]["text"])

    def test_long_child_report_retains_download_links_in_parent_delivery(self):
        def run(task):
            request_id = 'delegate:' + task['id']
            self.requests.claim(task['child_topic_id'], request_id, 'generate', [])
            payload = {'status': 'done', 'response': 'Report. ' * 3000,
                       'artifacts': [{'name': 'report.csv', 'url': '/api/mission-file?topic_id=' + task['child_topic_id'] + '&file=report.csv'}]}
            self.requests.finish(task['child_topic_id'], request_id, 200, payload)
            return 200, payload
        self.service.run_child = run
        task = self.offer()
        self.service.decide('parent', task['id'], 'delegate')
        self.service.tick()
        self.service.futures[task['id']].result(timeout=5)
        self.service.deliver()
        text = self.db.get_messages('parent')[0]['text']
        self.assertIn('[report.csv](/api/mission-file?', text)
        self.assertIn(self.service.get(task['id'])['child_topic_id'], text)
        self.service.deliver()
        self.assertEqual(self.db.message_count('parent'), 1)

    def test_nickname_schema_migration_preserves_custom_profile_and_adds_history(self):
        from personal.agents import AGENT_SCHEMA
        old_store = Store(Path(self.temp.name) / "old.db")
        with old_store.connect() as conn:
            conn.executescript(AGENT_SCHEMA)
            conn.execute("INSERT INTO personal_agents VALUES('engineer','custom name','custom name','custom purpose','custom tone','rules','active',7,1,0)")
        migrated = PersonalStore(old_store)
        role = migrated.agent("engineer")
        self.assertEqual((role["name"], role["personality"], role["nickname"], role["revision"]), ("custom name", "custom tone", "小希", 8))
        self.assertEqual(migrated.agent_history("engineer")[-1]["nickname"], "小希")

    def test_only_main_can_offer_and_child_or_foreign_topic_cannot_confirm(self):
        with self.assertRaises(ValueError):
            self.service.offer("other", "engineer", "bad", "bad", "turn")
        task = self.offer()
        with self.assertRaises(KeyError):
            self.service.decide("other", task["id"], "delegate")
        self.complete(task)
        child = self.service.get(task["id"])["child_topic_id"]
        with self.assertRaises(ValueError):
            self.service.decide(child, task["id"], "delegate")

    def test_worker_bound_and_failure_are_persisted(self):
        tasks = [self.offer(str(i), str(i)) for i in range(3)]
        for task in tasks:
            self.service.decide("parent", task["id"], "delegate")
        self.service.tick()
        self.assertEqual(len(self.service.futures), 2)
        self.assertEqual(self.service.get(tasks[2]["id"])["state"], "queued")
        self.release.set()
        for future in self.service.futures.values():
            future.result(timeout=5)
        self.service.run_child = lambda _: (500, {"error": "model failure"})
        self.service.tick()
        self.service.futures[tasks[2]["id"]].result(timeout=5)
        self.assertEqual(self.service.get(tasks[2]["id"])["state"], "failed")

    def test_nickname_edit_preserves_role_identity_memory_and_history(self):
        agent = self.personal.agent("engineer")
        edited = self.personal.save_agent(agent_id=agent["id"], name=agent["name"], purpose=agent["purpose"],
            personality=agent["personality"], nickname="小溪", expected_revision=agent["revision"])
        self.assertEqual(edited["id"], "engineer")
        self.assertEqual(self.personal.agent_history("engineer")[-1]["nickname"], "小溪")
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(reopened.agent("engineer")["nickname"], "小溪")


if __name__ == "__main__":
    unittest.main()
