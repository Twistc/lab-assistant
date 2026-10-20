import sqlite3
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from context_focus import consume_focus_round, read_focus_state
from custom_providers import public_list, runtime_config, upsert
from memory.file_crystal_store import FileCrystalStore, SCHEMA_FILE_CRYSTALS, _compute_hash
from memory.file_slicer import Slice
from task.executor import TaskExecutor
from tools.focus_tools import set_focus_level
from tools.order_memory_core import OrderMemory


class FocusLifetimeTests(unittest.TestCase):
    def setUp(self):
        self.values = {}
        self.db = types.SimpleNamespace(
            get_topic_meta=lambda topic, key: self.values.get((topic, key)),
            set_topic_meta=lambda topic, key, value: self.values.__setitem__((topic, key), value))

    def configure(self, rounds):
        with patch.dict("sys.modules", {"db": types.SimpleNamespace(get_db=lambda: self.db)}), patch(
                "tools.task_context.get_current_topic", return_value="t"):
            set_focus_level(13, auto_rounds=rounds, memo="keep task")

    def test_countdown_survives_separate_request_reads(self):
        self.configure(2)
        first = read_focus_state(self.db, "t")
        self.assertEqual(first["level"], 13)
        consume_focus_round(self.db, "t", first["revision"])
        second = read_focus_state(self.db, "t")
        self.assertEqual((second["level"], second["remaining"]), (13, 1))
        consume_focus_round(self.db, "t", second["revision"])
        restored = read_focus_state(self.db, "t")
        self.assertEqual((restored["level"], restored["remaining"], restored["explicit"]), (15, -1, "0"))
        self.assertEqual(restored["memo"], "")

    def test_new_setting_is_not_consumed_by_previous_call(self):
        self.configure(1)
        old_revision = read_focus_state(self.db, "t")["revision"]
        self.configure(3)
        consume_focus_round(self.db, "t", old_revision)
        self.assertEqual(read_focus_state(self.db, "t")["remaining"], 3)


class CrystalInvalidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "source.txt"
        self.path.write_text("old", encoding="utf-8")
        self.store = FileCrystalStore.__new__(FileCrystalStore)
        self.store.db_path = str(Path(self.temp.name) / "crystals.db")
        with sqlite3.connect(self.store.db_path) as conn:
            conn.executescript(SCHEMA_FILE_CRYSTALS)
            for node, layer, index, parent in (("leaf", 0, 0, "parent"), ("parent", 1, 0, "root"), ("root", 2, 0, None)):
                conn.execute("INSERT INTO file_crystals(id,source_path,source_type,slice_index,slice_hash,content,layer,crystal_parent_id,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,0,0)",
                             (node, str(self.path), "knowledge_base", index, _compute_hash("old"), "old", layer, parent))
        conn.close()

    def states(self):
        conn = sqlite3.connect(self.store.db_path)
        try:
            return dict(conn.execute("SELECT id,status FROM file_crystals"))
        finally:
            conn.close()

    def test_changed_leaf_invalidates_all_ancestors(self):
        with patch("memory.file_crystal_store.slice_file", return_value=[Slice(0, "new", 0, 3)]):
            self.store.detect_hash_changes(str(self.path))
        self.assertEqual(set(self.states().values()), {"stale"})

    def test_append_invalidates_summaries_but_keeps_original_leaf(self):
        with patch("memory.file_crystal_store.slice_file", return_value=[Slice(0, "old", 0, 3), Slice(1, "extra", 4, 9)]):
            self.store.detect_hash_changes(str(self.path))
        self.assertEqual(self.states(), {"leaf": "active", "parent": "stale", "root": "stale"})

    def test_file_deletion_invalidates_old_tree(self):
        self.path.unlink()
        result = self.store.detect_hash_changes(str(self.path))
        self.assertTrue(result["file_missing"])
        self.assertEqual(result["missing_slices"], 1)
        self.assertEqual(set(self.states().values()), {"stale"})


class OrderMemoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = str(Path(self.temp.name) / "order.db")
        self.om = OrderMemory("timeline", db_path=self.path)

    def test_unknown_is_not_arbitrarily_ordered(self):
        result = self.om.compare("unknown A", "unknown B")
        self.assertEqual(result["status"], "unknown")
        self.assertIsNone(result["first"])

    def test_normalization_and_persistence(self):
        self.om.observe("  ALPHA  Task ", "Beta")
        reopened = OrderMemory("timeline", db_path=self.path)
        self.assertEqual(reopened.compare("alpha task", "BETA")["first"], "alpha task")
        self.assertFalse(reopened.compare("alpha task", "BETA")["margin_is_confidence"])

    def test_repetition_reduces_updates_but_not_event_writes(self):
        for _ in range(20):
            self.om.observe("a", "b")
        self.assertEqual(self.om.n_updates, 1)
        self.assertEqual(self.om.event_stats()["events"], 20)

    def test_cycle_is_recorded_without_overwriting_weights(self):
        self.om.observe("a", "b")
        self.om.observe("b", "c")
        before = self.om.n_updates
        self.assertEqual(self.om.observe("c", "a")["status"], "conflict")
        self.assertEqual(self.om.n_updates, before)
        self.assertEqual(self.om.compare("a", "c")["status"], "conflict")

    def test_contexts_allow_opposite_preferences(self):
        day = OrderMemory("preference", db_path=self.path, context="day")
        night = OrderMemory("preference", db_path=self.path, context="night")
        day.observe("a", "b")
        night.observe("b", "a")
        self.assertEqual(day.compare("a", "b")["first"], "a")
        self.assertEqual(night.compare("a", "b")["first"], "b")


class LegacyExecutionTests(unittest.TestCase):
    def test_missing_model_cannot_mark_nodes_done(self):
        executor = TaskExecutor.__new__(TaskExecutor)
        executor.init_task = Mock()
        with self.assertRaises(ValueError):
            executor.run("Do work", llm_prompt_fn=None)
        executor.init_task.assert_not_called()

    def test_provider_update_preserves_models_and_redacts_key(self):
        with tempfile.TemporaryDirectory() as root:
            upsert(root, {"id": "custom_a", "name": "a", "api_base": "https://example.invalid/v1",
                          "api_key": "fixture-secret", "models": [{"id": "a"}], "ctx_window": 8192})
            row, _, _ = upsert(root, {"id": "custom_a", "models": None})
            self.assertEqual(row["models"], [{"id": "a"}])
            self.assertEqual(runtime_config(root, "custom_a")["ctx_window"], 8192)
            self.assertNotIn("fixture-secret", str(public_list(root)))


if __name__ == "__main__":
    unittest.main()
