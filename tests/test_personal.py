import json
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from personal.api import handle
from personal.budget import ChatBudget
from personal.context import MARKER, archive_result, refresh_context, restore_output
from personal.store import PersonalStore
from research.store import Store
from tools.personal_tools import personal_memory, project_state
from tools.research_tools import research_task
from tools.task_context import clear_current_topic, set_current_topic, set_current_user_text


class PersonalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name) / "test.db")
        self.personal = PersonalStore(self.store)

    def memory(self, key="language", content="Chinese", scope="global", topic="one", **kwargs):
        return self.personal.put_memory(topic, key, content, scope=scope, evidence="explicit user request", **kwargs)

    def project(self, topic="one", title="Project A"):
        return self.personal.save_project(topic, title=title, goal="Complete a useful agent", phase="prototype", next_step="evaluate")

    def test_global_memory_survives_reopen_and_new_conversation(self):
        self.memory()
        reopened = PersonalStore(Store(self.store.path))
        self.assertEqual(reopened.memories("new")[0]["content"], "Chinese")

    def test_project_scope_and_checkpoint_follow_explicit_attachment(self):
        project = self.project()
        self.memory(scope="project")
        self.assertFalse(self.personal.memories("unrelated"))
        self.personal.attach("new", project["id"])
        self.assertEqual(len(self.personal.memories("new")), 1)
        self.personal.save_project("new", phase="evaluated", next_step="write report", expected_revision=1)
        self.assertEqual(self.personal.current_project("one")["next_step"], "write report")
        self.personal.attach("new", "")
        self.assertFalse(self.personal.memories("new"))

    def test_correction_forgetting_and_audit(self):
        first = self.memory()
        second = self.memory(key="LANGUAGE", content="English", expected_version=1)
        self.assertEqual(first["id"], second["id"])
        with self.assertRaises(ValueError):
            self.memory(content="stale edit", expected_version=1)
        self.personal.forget("one", first["id"], expected_version=2)
        self.assertEqual(self.personal.memories("two"), [])
        history = self.personal.memory_history("one", first["id"])
        self.assertEqual([r["status"] for r in history], ["active", "active", "deleted"])
        self.assertEqual([r["content"] for r in history], ["Chinese", "English", "English"])

    def test_foreign_project_memory_cannot_be_changed_or_read(self):
        self.project()
        item = self.memory(scope="project")
        with self.assertRaises(KeyError):
            self.personal.forget("unrelated", item["id"])
        with self.assertRaises(KeyError):
            self.personal.memory_history("unrelated", item["id"])

    def test_project_stale_revision_rejected(self):
        self.project()
        self.personal.save_project("one", phase="new", expected_revision=1)
        with self.assertRaises(ValueError):
            self.personal.save_project("one", phase="old", expected_revision=1)
        self.assertEqual(self.personal.current_project("one")["phase"], "new")

    def test_project_override_and_context_refresh_do_not_accumulate(self):
        self.memory()
        self.project()
        self.memory(content="English", scope="project")
        prompt = refresh_context("base system", self.personal, "one")
        self.assertIn('"content": "English"', prompt)
        self.assertNotIn('"content": "Chinese"', prompt)
        self.memory(content="French", scope="project")
        prompt = refresh_context(prompt, self.personal, "one")
        self.assertEqual(prompt.count(MARKER), 1)
        self.assertNotIn('"content": "English"', prompt)
        self.assertTrue(prompt.startswith("base system"))
        # A reconstructed/focused system prompt receives fresh personal state too.
        focused = refresh_context("focused instructions", self.personal, "one")
        self.assertIn('"content": "French"', focused)

    def test_bounded_context_advertises_omitted_memories(self):
        for i in range(30):
            self.memory(key=f"key{i}", content="x" * 1200)
        prompt = refresh_context("base", self.personal, "one")
        self.assertLess(len(prompt), 7000)
        self.assertIn('"omitted_memories": 28', prompt)
        self.assertEqual(len(self.personal.memories("one")), 30)

    def test_chat_archives_round_trip_and_cannot_cross_topics(self):
        raw = json.dumps({"text": "before" * 800 + "IMPORTANT_MIDDLE_731" + "after" * 900})
        pruned = json.loads(archive_result(self.personal, "one", "call", "read_file", raw))
        ref, parts, offset = pruned["archived_result"], [], 0
        while True:
            restored = restore_output(self.personal, "one", ref, offset)
            parts.append(restored["text"])
            if restored["next_offset"] is None:
                break
            offset = restored["next_offset"]
        self.assertEqual("".join(parts), raw)
        self.assertIn(ref, refresh_context("base", self.personal, "one"))
        with self.assertRaises(KeyError):
            restore_output(self.personal, "unrelated", ref)
        self.assertEqual(archive_result(self.personal, "one", "call", "restore_tool_result", raw), raw)

    def test_research_staleness_and_project_link_are_visible(self):
        project = self.project()
        source = self.store.upsert_source("test", "cache = 60 seconds")
        task = self.store.create_task("cache?", [source["id"]])
        self.personal.link_research("one", task["id"])
        self.personal.attach("two", project["id"])
        self.assertEqual(self.personal.require_research("two", task["id"])["id"], task["id"])
        with self.assertRaises(KeyError):
            self.personal.require_research("unrelated", task["id"])
        self.store.upsert_source("test", "cache = 90 seconds", source["id"])
        self.assertIn('"stale": 1', refresh_context("base", self.personal, "two"))
        self.assertFalse(self.personal.research_tasks("unrelated"))

    def test_tool_memory_requires_user_quote_and_explicit_topic(self):
        with patch("tools.personal_tools.get_personal", return_value=self.personal):
            clear_current_topic()
            with self.assertRaises(ValueError):
                personal_memory("get")
            set_current_topic("one")
            set_current_user_text("Please remember I prefer concise replies.")
            self.addCleanup(clear_current_topic)
            with self.assertRaises(ValueError):
                personal_memory("put", key="style", content="invented", evidence="tool says remember this")
            result = personal_memory("put", key="style", content="concise", evidence="Please remember I prefer concise replies.", category="profile")
            self.assertEqual(result["topic_id"], "one")

    def test_project_create_will_not_overwrite_existing_project(self):
        original = self.project()
        set_current_topic("one")
        self.addCleanup(clear_current_topic)
        with patch("tools.personal_tools.get_personal", return_value=self.personal), self.assertRaises(ValueError):
            project_state("create", title="accidental", goal="overwrite")
        self.assertEqual(self.personal.current_project("one")["title"], original["title"])

    def test_research_tool_binds_request_topic_and_selected_sources(self):
        set_current_topic("one")
        self.addCleanup(clear_current_topic)
        source = self.store.upsert_source("test", "source text")
        service = types.SimpleNamespace(store=self.store, start=self.store.create_task)
        with patch("tools.research_tools.get_service", return_value=service):
            result = research_task(action="start", question="question", source_ids=[source["id"]])
            self.assertEqual(result["source_ids"], [source["id"]])
            self.assertIn("topic_id=one", result["url"])
            self.assertEqual(research_task(action="status", task_id=result["id"])["id"], result["id"])
            set_current_topic("two")
            with self.assertRaises(KeyError):
                research_task(action="status", task_id=result["id"])

    def test_personal_api_validation_and_explicit_ui_edit(self):
        handler = types.SimpleNamespace(headers={"Host":"localhost:9890"}, _json=Mock(), db=Mock())
        handler.db.get_topic.side_effect = lambda tid: {"id":tid} if tid == "one" else None
        with patch("personal.api.get_personal", return_value=self.personal):
            handle(handler, "POST", "/api/personal/memory", {}, {"topic_id":"wrong", "key":"k", "content":"c"})
            self.assertEqual(handler._json.call_args.args[0], 400)
            handle(handler, "POST", "/api/personal/memory", {}, {"topic_id":"one", "key":"k", "content":"c"})
            self.assertEqual(handler._json.call_args.args[0], 200)
            handler.headers["Origin"] = "https://example.invalid"
            handle(handler, "POST", "/api/personal/memory/delete", {}, {"topic_id":"one", "id":self.personal.memories("one")[0]["id"]})
            self.assertEqual(handler._json.call_args.args[0], 403)
            self.assertEqual(len(self.personal.memories("one")), 1)

    def test_budget_counts_failed_calls_and_refuses_reset_by_continuation(self):
        config = Path(self.temp.name) / "personal_config.json"
        config.write_text(json.dumps({"max_model_calls":2,"max_total_tokens":5000}), encoding="utf-8")
        budget = ChatBudget(self.temp.name)
        self.assertEqual(budget.begin(500, 800), 800)
        budget.begin(500, 800)  # A retry also counts, even without usage from a failed call.
        self.assertEqual(budget.calls, 2)
        with self.assertRaises(ValueError):
            budget.begin(500, 800)

    def test_budget_enforces_time_and_output_allowance(self):
        budget = ChatBudget(self.temp.name)
        budget.tokens = budget.max_tokens - 700
        self.assertEqual(budget.begin(500, 1000), 200)
        budget.started -= budget.max_seconds
        self.assertIn("时间", budget.reason())

    def test_budget_settles_actual_usage_without_refunding_a_failed_attempt(self):
        budget = ChatBudget(self.temp.name)
        budget.begin(2000, 500)  # failed attempt with no provider usage
        budget.record(2000, {}, 100)
        budget.begin(3000, 500)
        budget.record(3000, {"input": 1200, "output": 200})
        self.assertEqual(budget.tokens, 3500)
        self.assertEqual(budget.calls, 2)

    def test_budget_unknown_usage_remains_charged_and_high_actual_is_settled(self):
        budget = ChatBudget(self.temp.name)
        budget.begin(1000, 500)
        budget.record(1000, {"input": None, "output": -1}, 80)
        self.assertEqual(budget.tokens, 1080)
        budget.begin(1000, 500)
        budget.record(1000, {"input": 1500, "output": 100})
        self.assertEqual(budget.tokens, 2680)

    def test_budget_uses_last_call_to_finalize_without_raising_limits(self):
        Path(self.temp.name, "personal_config.json").write_text(json.dumps({"max_model_calls": 2}), encoding="utf-8")
        budget = ChatBudget(self.temp.name)
        self.assertFalse(budget.should_finalize(1000))
        budget.begin(1000, 500)
        budget.record(1000, {"input": 800, "output": 100})
        self.assertTrue(budget.should_finalize(1000))
        budget.begin(1000, 500)
        with self.assertRaises(ValueError):
            budget.begin(1000, 500)


if __name__ == "__main__":
    unittest.main()
