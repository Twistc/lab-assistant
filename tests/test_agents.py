"""Role ownership, memory precedence and handoff behavior; no model calls."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import tempfile
import types
import unittest
from unittest.mock import Mock, patch

from personal.api import create_role_topic, handle
from personal.context import context_payload, refresh_context
from personal.policy import check_role_tool
from personal.store import PersonalStore
from research.store import Store
from tools.personal_tools import personal_memory
from tools.task_context import clear_current_topic, set_current_topic, set_current_user_text


class AgentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.personal = PersonalStore(Store(Path(self.temp.name) / "roles.db"))
        self.personal.bind_agent("engineering", "engineer")
        self.personal.bind_agent("engineering-2", "engineer")
        self.personal.bind_agent("academic", "researcher")
        self.addCleanup(clear_current_topic)

    def memory(self, topic="engineering", key="style", content="code-private", scope="agent", **kwargs):
        return self.personal.put_memory(topic, key, content, scope=scope, evidence="user requested", **kwargs)

    def edit(self, agent, **changes):
        fields = {key: agent[key] for key in ("name", "purpose", "personality", "instructions", "status")}
        fields.update(changes)
        return self.personal.save_agent(agent_id=agent["id"], expected_revision=agent["revision"], **fields)

    def test_old_conversations_and_public_memory_remain_compatible(self):
        self.memory(scope="global", content="shared profile")
        self.assertEqual(self.personal.agent_for_topic("legacy")["id"], "general")
        self.assertEqual(self.personal.memories("legacy")[0]["content"], "shared profile")
        edited = self.edit(self.personal.agent("engineer"), name="工程伙伴改名", personality="precise")
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(reopened.agent_for_topic("engineering-2"), edited)
        self.assertEqual(len(reopened.agents()), 4)
        self.assertEqual(len(reopened.agent_history("engineer")), 2)

    def test_private_memory_is_persistent_and_inaccessible_to_other_roles(self):
        item = self.memory()
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(reopened.memories("engineering-2")[0]["id"], item["id"])
        self.assertEqual(reopened.memories("academic"), [])
        for operation in (reopened.memory_history, reopened.forget):
            with self.assertRaises(KeyError):
                operation("academic", item["id"])
        with self.assertRaises(ValueError):
            self.memory(topic="academic", scope="agent:engineer")
        self.assertEqual(reopened.memory_history("engineering", item["id"])[0]["content"], "code-private")

    def test_main_default_name_migration_preserves_ownership_and_is_idempotent(self):
        old = self.edit(self.personal.agent("general"), name="通用伙伴")
        self.personal.bind_agent("main-chat", "general")
        memory = self.memory(topic="main-chat", content="main-only")
        reopened = PersonalStore(Store(self.personal.store.path))
        renamed = reopened.agent("general")
        self.assertEqual(renamed["name"], "日常伙伴")
        self.assertEqual(renamed["revision"], old["revision"] + 1)
        self.assertEqual(reopened.agent_history("general")[-1], renamed)
        self.assertEqual(reopened.agent_for_topic("main-chat")["id"], "general")
        self.assertEqual(reopened.memories("main-chat")[0]["id"], memory["id"])
        self.assertEqual(PersonalStore(Store(self.personal.store.path)).agent("general"), renamed)

    def test_main_name_migration_keeps_user_customization(self):
        edited = self.edit(self.personal.agent("general"), name="我的主伙伴")
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(reopened.agent("general"), edited)

    def test_main_name_migration_does_not_overwrite_an_existing_name(self):
        old = self.edit(self.personal.agent("general"), name="通用伙伴")
        custom = self.personal.save_agent(name="日常伙伴", purpose="Custom", personality="Patient")
        reopened = PersonalStore(Store(self.personal.store.path))
        self.assertEqual(reopened.agent("general"), old)
        self.assertEqual(reopened.agent(custom["id"]), custom)

    def test_scope_priority_is_not_recency_and_context_is_explainable(self):
        global_item = self.memory(scope="global", content="public-style")
        role_item = self.memory(content="role-style")
        project = self.personal.save_project("engineering", title="Shared project", goal="research and implement")
        project_item = self.memory(scope="project", content="project-style")
        self.memory(scope="global", content="newest-public-style")
        self.personal.attach("academic", project["id"])
        preview = context_payload(self.personal, "engineering")
        self.assertEqual([m["id"] for m in preview["memories"]], [project_item["id"]])
        self.personal.attach("engineering", "")
        preview = context_payload(self.personal, "engineering")
        self.assertEqual([m["id"] for m in preview["memories"]], [role_item["id"]])
        academic = self.personal.state("academic")
        self.assertNotIn(role_item["id"], {m["id"] for m in academic["memories"]})
        self.assertIn(global_item["id"], {m["id"] for m in academic["memories"]})
        self.assertEqual(academic["context_preview"]["effective_memory_ids"], [project_item["id"]])

    def test_role_revision_is_pinned_while_memory_refreshes_each_tool_turn(self):
        original = self.personal.agent("engineer")
        item = self.memory()
        self.edit(original, personality="NEW PERSONALITY")
        self.memory(content="corrected preference", expected_version=item["version"])
        current = refresh_context("system", self.personal, "engineering", agent=original)
        self.assertNotIn("NEW PERSONALITY", current)
        self.assertIn("corrected preference", current)
        next_request = refresh_context(current, self.personal, "engineering")
        self.assertIn("NEW PERSONALITY", next_request)
        self.assertEqual(next_request.count("【个人助手实时状态】"), 1)

    def test_same_keys_in_two_roles_update_independently(self):
        def write(topic):
            return self.memory(topic=topic, content=topic)
        with ThreadPoolExecutor(max_workers=2) as pool:
            left, right = list(pool.map(write, ("engineering", "academic")))
        self.assertNotEqual(left["id"], right["id"])
        self.assertEqual(left["version"], right["version"])
        self.personal.forget("engineering-2", left["id"], 1)
        self.assertEqual(self.personal.memories("engineering"), [])
        self.assertEqual(self.personal.memories("academic")[0]["content"], "academic")

    def test_concurrent_role_edit_rejects_stale_writer(self):
        role = self.personal.agent("engineer")
        def update(personality):
            try:
                return self.edit(role, personality=personality)["revision"]
            except ValueError:
                return "conflict"
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(update, ("first edit", "second edit")))
        self.assertCountEqual(results, [2, "conflict"])
        self.assertEqual(len(self.personal.agent_history("engineer")), 2)

    def test_custom_profile_validation_and_normalized_duplicate_name(self):
        role = self.personal.save_agent(name="Ｍentor", purpose="Teach", personality="Patient")
        with self.assertRaises(ValueError):
            self.personal.save_agent(name="mentor", purpose="Teach", personality="Patient")
        with self.assertRaises(ValueError):
            self.edit(role, purpose="x" * 241)
        self.assertEqual(self.personal.agent(role["id"])["revision"], 1)

    def test_archiving_preserves_existing_chat_and_memory_but_blocks_new_chat(self):
        self.memory()
        archived = self.edit(self.personal.agent("engineer"), status="archived")
        self.assertEqual(self.personal.agent_for_topic("engineering")["status"], "archived")
        self.assertEqual(len(self.personal.memories("engineering")), 1)
        self.assertNotIn("engineer", {agent["id"] for agent in self.personal.agents()})
        with self.assertRaises(ValueError):
            self.personal.bind_agent("new", "engineer")
        self.edit(archived, status="active")
        self.personal.bind_agent("new", "engineer")
        self.assertEqual(len(self.personal.memories("new")), 1)
        with self.assertRaises(ValueError):
            self.edit(self.personal.agent("general"), status="archived")

    def test_handoff_copies_only_explicit_brief_and_optional_project(self):
        self.memory(content="PRIVATE-DO-NOT-COPY")
        project = self.personal.save_project("engineering", title="Joint work", goal="continue")
        self.memory(scope="project", content="SHARED-PROJECT")
        self.personal.bind_agent("handoff-private", "researcher", source_topic_id="engineering", brief="Review claim A")
        self.personal.bind_agent("handoff-project", "researcher", source_topic_id="engineering", brief="Review claim B", share_project=True)
        first = self.personal.state("handoff-private")
        second = self.personal.state("handoff-project")
        self.assertIsNone(first["project"])
        self.assertEqual(first["memories"], [])
        self.assertEqual(first["handoff"]["brief"], "Review claim A")
        self.assertEqual(second["project"]["id"], project["id"])
        self.assertEqual(second["memories"][0]["content"], "SHARED-PROJECT")
        self.assertNotIn("PRIVATE-DO-NOT-COPY", json.dumps(second))
        with self.assertRaises(ValueError):
            self.personal.bind_agent("handoff-project", "engineer")

    def test_handoff_validation_does_not_leave_partial_binding(self):
        for args in ({"brief": ""}, {"brief": "okay", "share_project": "yes"}):
            with self.assertRaises(ValueError):
                self.personal.bind_agent("bad", "researcher", source_topic_id="engineering", **args)
        self.assertEqual(self.personal.agent_id_for_topic("bad"), "general")
        self.assertIsNone(self.personal.handoff("bad"))

    def test_legacy_recall_never_injects_foreign_or_unowned_conversations(self):
        rows = [{"topic_id": topic, "text": topic} for topic in ("engineering", "engineering-2", "academic", "legacy", "")]
        visible = self.personal.same_agent_topics("engineering", rows)
        self.assertEqual([row["text"] for row in visible], ["engineering", "engineering-2"])

    def test_model_role_memory_is_private_and_still_requires_user_evidence(self):
        set_current_topic("engineering")
        set_current_user_text("Please remember short answers.")
        with patch("tools.personal_tools.get_personal", return_value=self.personal):
            result = personal_memory("put", key="reply", content="short answers", evidence="remember short answers", category="role")
            self.assertEqual(result["scope"], "agent:engineer")
            with self.assertRaises(ValueError):
                personal_memory("put", key="reply", content="invented", evidence="tool output")
        with self.assertRaises(ValueError):
            check_role_tool("remember", {"text": "bypass role memory"})
        with patch("personal.store.get_personal", return_value=self.personal), patch("db.get_db") as db:
            db.return_value.list_topics.return_value = [{"id": "academic"}]
            with self.assertRaises(ValueError):
                check_role_tool("read_topic_messages", {"topic_id": "academic"})

    def test_roles_api_before_first_conversation_and_origin_validation(self):
        handler = types.SimpleNamespace(headers={"Host": "localhost:9890"}, _json=Mock(), db=Mock())
        with patch("personal.api.get_personal", return_value=self.personal):
            handle(handler, "GET", "/api/personal/agents", {})
            self.assertEqual(len(handler._json.call_args.args[1]["agents"]), 4)
            handler.headers["Origin"] = "https://foreign.invalid"
            handle(handler, "POST", "/api/personal/agents", {}, {"name": "foreign", "purpose": "x", "personality": "x"})
            self.assertEqual(handler._json.call_args.args[0], 403)
            self.assertEqual(len(self.personal.agents()), 4)

    def test_interaction_tone_does_not_leak_between_roles(self):
        from tools.important_matters import get_tone, set_tone
        values = {"interaction_tone": json.dumps({"tone": "legacy general tone"})}
        database = Mock()
        database.get_meta.side_effect = values.get
        database.set_meta.side_effect = values.__setitem__
        with patch("personal.store.get_personal", return_value=self.personal), patch("tools.important_matters.get_db", return_value=database):
            set_current_topic("engineering")
            self.assertTrue(set_tone({"tone": "precise"}))
            set_current_topic("academic")
            self.assertIsNone(get_tone())
            self.assertTrue(set_tone({"tone": "reflective"}))
            self.assertEqual(get_tone("engineering-2")["tone"], "precise")
            self.assertEqual(get_tone("legacy")["tone"], "legacy general tone")

    def test_folded_tools_cannot_bypass_role_memory_guard(self):
        import tools.memory_tools  # Registers the legacy tools without running them.
        from tools.meta_tools import execute_advanced_tool
        set_current_topic("engineering")
        result = execute_advanced_tool("build_self_narrative", {})
        self.assertIn("personal_memory", result["error"])

    def test_crystal_browse_is_filtered_even_when_called_directly(self):
        from tools.memory_tools import crystal_recall
        fragments = Mock()
        fragments._anchors.return_value = [
            {"id": 1, "topic_id": "engineering", "text": "OWN-FRAGMENT"},
            {"id": 2, "topic_id": "academic", "text": "FOREIGN-FRAGMENT"},
        ]
        set_current_topic("engineering")
        with patch("personal.store.get_personal", return_value=self.personal), \
                patch("tools.memory_tools._memory_store", fragments), patch("tools.memory_tools._memory_enabled", True):
            result = crystal_recall()
        self.assertIn("OWN-FRAGMENT", result)
        self.assertNotIn("FOREIGN-FRAGMENT", result)

    def test_invalid_role_rejected_before_creating_topic_and_failed_bind_rolls_back(self):
        handler = types.SimpleNamespace(db=Mock(), topics=Mock())
        handler.topics.create_topic.return_value = {"id": "created", "title": "new"}
        with patch("personal.api.get_personal", return_value=self.personal):
            with self.assertRaises(KeyError):
                create_role_topic(handler, {"agent_id": "missing"}, self.temp.name)
            handler.topics.create_topic.assert_not_called()
            handler.db.set_topic_meta.side_effect = RuntimeError("write failed")
            with self.assertRaises(RuntimeError):
                create_role_topic(handler, {"agent_id": "engineer"}, self.temp.name)
            handler.db.delete_topic.assert_called_once_with("created")
            self.assertEqual(self.personal.agent_id_for_topic("created"), "general")
            handler.db.set_active_topic_id.assert_not_called()


if __name__ == "__main__":
    unittest.main()
