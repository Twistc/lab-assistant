import ast
import contextlib
import io
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from context_focus import BLOCK_LEVELS, apply_focus_filter, pressure_focus_level
from tools.focus_tools import set_focus_level


class FocusSelectionTests(unittest.TestCase):
    def setUp(self):
        self.blocks = [
            "【我现在在做什么】\n完成当前任务",
            "【任务流程图】\n先查证，再回答",
            "【工具使用】\n读取文件",
            "【我的思考】\n一个假设",
            "【相关记忆碎片】\n旧任务的资料",
        ]

    def test_default_keeps_all_blocks_without_mutating_input(self):
        original = list(self.blocks)
        kept, removed = apply_focus_filter(self.blocks, 15)
        self.assertEqual(kept, original)
        self.assertEqual(removed, [])
        kept.append("extra")
        self.assertEqual(self.blocks, original)

    def test_focused_context_keeps_task_plan_and_tools(self):
        kept, removed = apply_focus_filter(self.blocks, 13)
        self.assertEqual(kept, self.blocks[:3])
        self.assertIn("【相关记忆碎片】", removed)

    def test_pressure_never_reintroduces_removed_blocks(self):
        blocks = [title + "\ncontent" for title in BLOCK_LEVELS]
        blocks += ["Unclassified content"]
        for level in range(1, 16):
            with self.subTest(level=level):
                candidate = pressure_focus_level(level)
                if candidate is None:
                    continue
                before, _ = apply_focus_filter(blocks, level)
                after, _ = apply_focus_filter(blocks, candidate)
                self.assertTrue(set(after).issubset(before))
                self.assertIn("【我现在在做什么】\ncontent", after)

    def test_pressure_at_level_13_reduces_selected_blocks(self):
        before, _ = apply_focus_filter(self.blocks, 13)
        after, _ = apply_focus_filter(self.blocks, pressure_focus_level(13))
        self.assertLess(len(after), len(before))

    def test_strictest_threshold_does_not_restore_full_context(self):
        self.assertIsNone(pressure_focus_level(14))

    def test_explicit_and_custom_choices_are_not_automatically_changed(self):
        self.assertIsNone(pressure_focus_level(10, explicit=True))
        self.assertIsNone(pressure_focus_level(15, ["【相关记忆碎片】"]))

    def test_custom_selection_overrides_the_default_full_context(self):
        kept, _ = apply_focus_filter(self.blocks, 15, ["【相关记忆碎片】"])
        self.assertEqual(kept, [self.blocks[-1]])


class FocusToolTests(unittest.TestCase):
    def setUp(self):
        self.values = {}
        self.db = types.SimpleNamespace(
            set_topic_meta=lambda topic, key, value: self.values.__setitem__((topic, key), value)
        )

    def test_manual_focus_does_not_import_the_server(self):
        modules = {"db": types.SimpleNamespace(get_db=lambda: self.db), "server": None}
        with patch.dict("sys.modules", modules), patch(
            "tools.task_context.get_current_topic", return_value="topic-a"
        ):
            result = set_focus_level(13, memo="专注当前任务")
        self.assertEqual(self.values[("topic-a", "focus_level")], "13")
        self.assertIn("【相关记忆碎片】", result)

    def test_no_topic_does_not_write_state(self):
        with patch.dict("sys.modules", {"db": types.SimpleNamespace(get_db=lambda: self.db)}), patch(
            "tools.task_context.get_current_topic", return_value=None
        ):
            set_focus_level(13)
        self.assertEqual(self.values, {})


class ServerPressureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Execute the production branch without importing the legacy server's services.
        path = Path(__file__).resolve().parents[1] / "server.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        branch = next(
            node for node in ast.walk(tree)
            if isinstance(node, ast.If)
            and isinstance(node.test, ast.Compare)
            and isinstance(node.test.left, ast.Name)
            and node.test.left.id == "loop_total_tokens"
        )
        wrapper = ast.Module(body=[ast.While(
            test=ast.Constant(value=True), body=[branch, ast.Break()], orelse=[]
        )], type_ignores=[])
        cls.branch = compile(ast.fix_missing_locations(wrapper), str(path), "exec")

    def run_pressure(self, replacement, explicit="0"):
        namespace = {
            "loop_total_tokens": 12000,
            "loop_msgs_tokens": 12000,
            "loop_tools_tokens": 0,
            "eff_limit": 6000,
            "TOKEN_LIMIT": 6000,
            "ESTIMATE_SAFETY": 1,
            "_auto_downgraded": False,
            "_focus_level": 13,
            "_focus_custom": [],
            "_focus_explicit": explicit,
            "_rule_block": "Remember the original task constraint.",
            "_compose_system": lambda *args: (replacement, ["old memory"]),
            "_estimate_tokens": lambda messages: sum(len(m["content"]) for m in messages),
            "_trim_context_to_budget": lambda messages, *args, **kwargs: (messages, 0),
            "pressure_focus_level": pressure_focus_level,
            "blocks": [], "store": None, "tid": "topic-a",
            "msgs": [{"role": "system", "content": "original " * 100}],
        }
        with contextlib.redirect_stdout(io.StringIO()):
            exec(self.branch, namespace)
        return namespace

    def test_recomposition_preserves_rule_reminders(self):
        state = self.run_pressure("shorter task context")
        self.assertEqual(state["_focus_level"], 14)
        self.assertIn(state["_rule_block"], state["msgs"][0]["content"])
        self.assertTrue(state["_auto_downgraded"])

    def test_larger_recomposition_is_rejected(self):
        state = self.run_pressure("larger context " * 1000)
        self.assertEqual(state["msgs"][0]["content"], "original " * 100)
        self.assertEqual(state["_focus_level"], 13)
        self.assertFalse(state["_auto_downgraded"])

    def test_explicit_focus_is_preserved_by_server(self):
        state = self.run_pressure("shorter context", explicit="1")
        self.assertEqual(state["msgs"][0]["content"], "original " * 100)
        self.assertEqual(state["_focus_level"], 13)


if __name__ == "__main__":
    unittest.main()
