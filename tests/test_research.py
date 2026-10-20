import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import Mock

from research.context import ToolHistory
from research.engine import ResearchEngine
from research.evidence import locate_quote, verify_claims
from research.model import Budget, BudgetExceeded, Cancelled
from research.store import Store
from task.dag import DAG


class FixtureModel:
    """Deterministic protocol fixture, not a model-quality evaluator."""
    def __init__(self, fail_once=False, cancel=None):
        self.fail_once, self.cancel = fail_once, cancel
        self.node_calls = 0

    def charge(self, budget):
        budget.reserve(100, 100)
        budget.record({"prompt_tokens": 100, "completion_tokens": 50})

    def json(self, system, user, budget, max_tokens=2500):
        self.charge(budget)
        payload = json.loads(user)
        if isinstance(payload, dict):
            return {"steps": [{"title": "Find the cache lifetime", "depends_on": []}]}
        return {"reviews": [{"id": r["id"], "verdict": "supported", "reason": "fixture review"} for r in payload]}

    def complete(self, messages, budget, **kwargs):
        self.charge(budget)
        self.node_calls += 1
        if self.fail_once:
            self.fail_once = False
            raise RuntimeError("simulated connection failure")
        if self.cancel is not None:
            self.cancel.set()
            raise Cancelled("cancelled during request")
        initial = json.loads(messages[1]["content"])
        record = initial["memory"][0]
        if messages[-1]["role"] == "tool":
            record = json.loads(messages[-1]["content"])
            memory_id, quote = record["id"], record["content"]
        elif any(t["function"]["name"] == "read_memory" for t in kwargs.get("tools", [])):
            return {"role": "assistant", "content": None, "tool_calls": [{"id": "call_1", "type": "function",
                "function": {"name": "read_memory", "arguments": json.dumps({"memory_id": record["memory_id"]})}}]}
        else:
            memory_id, quote = record["memory_id"], record["text"]
        return {"role": "assistant", "content": json.dumps({"findings": [{"text": "Atlas cache lifetime is 60 seconds.",
            "evidence": [{"memory_id": memory_id, "quote": quote}]}], "uncertainties": []})}


class StoreFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.store = Store(self.root / "test.db")
        self.source = self.store.upsert_source("Atlas.md", "Atlas cache lifetime is 60 seconds.")
        self.sid = self.source["id"]

    def task(self, mode="adaptive"):
        return self.store.create_task("What is the cache lifetime?", [self.sid], mode)

    def engine(self, **kwargs):
        return ResearchEngine(self.root, store=self.store, model=kwargs.pop("model", FixtureModel()),
                              settings={"max_rework_rounds": 0, **kwargs})


class SourceTests(StoreFixture):
    def test_identical_content_does_not_invalidate(self):
        task = self.task()
        result = self.store.upsert_source("Atlas.md", self.store.source(self.sid)["content"], self.sid)
        self.assertFalse(result["changed"])
        self.assertEqual(self.store.task(task["id"])["stale"], 0)

    def test_update_invalidates_tree_and_preserves_snapshot(self):
        tree = self.store.memory(self.sid)
        task = self.task()
        result = self.store.upsert_source("Atlas.md", "Atlas cache lifetime is 90 seconds.", self.sid)
        self.assertIn(task["id"], result["invalidated_tasks"])
        for node in tree:
            with self.assertRaises(ValueError):
                self.store.read_memory(node["id"])
            self.assertFalse(self.store.read_memory(node["id"], allow_stale=True)["current"])
        self.assertIn("60", self.store.source(self.sid, 1)["content"])
        self.assertTrue(all(n["version"] == 2 for n in self.store.memory(self.sid)))

    def test_deleted_source_cannot_be_read_as_current(self):
        memory_id = self.store.retrieve("cache", [self.sid])[0]["memory_id"]
        self.store.delete_source(self.sid)
        with self.assertRaises(ValueError):
            self.store.read_memory(memory_id)
        with self.assertRaises(ValueError):
            self.task()
        self.assertIn("60", self.store.source(self.sid, 1)["content"])

    def test_summary_baseline_can_cite_visible_extracts(self):
        row = self.store.retrieve("cache", [self.sid], "summary")[0]
        record = self.store.read_memory(row["memory_id"])
        self.assertEqual(record["kind"], "chunk")
        self.assertIn(row["text"], record["content"])

    def test_tool_outputs_are_scoped_to_task_and_survive_reopen(self):
        ref = self.store.save_output("a", "node", "read", "12345")
        reopened = Store(self.store.path)
        self.assertEqual(reopened.read_output("a", ref), "12345")
        with self.assertRaises(KeyError):
            reopened.read_output("b", ref)

    def test_finish_cannot_clear_a_concurrent_source_update(self):
        task = self.task()
        self.store.upsert_source("Atlas.md", "changed to 90 seconds", self.sid)
        self.store.finish_task(task["id"], {self.sid: 1}, "done", "", {}, {})
        result = self.store.task(task["id"])
        self.assertEqual((result["status"], result["stale"]), ("partial", 1))

    def test_failed_resume_keeps_old_report_stale(self):
        task = self.task()
        self.store.update_task(task["id"], report={"source_versions": {self.sid: 1}})
        self.store.upsert_source("Atlas.md", "changed to 90 seconds", self.sid)
        self.store.finish_task(task["id"], {self.sid: 2}, "failed", "error", {}, None)
        self.assertEqual(self.store.task(task["id"])["stale"], 1)

    def test_recovery_requires_explicit_resume(self):
        task = self.task()
        self.store.update_task(task["id"], status="running")
        self.store.recover_interrupted()
        self.assertEqual(self.store.task(task["id"])["status"], "interrupted")


class EvidenceTests(StoreFixture):
    def test_whitespace_normalization_maps_to_exact_original(self):
        content = "前言：Atlas\n cache 60 seconds."
        start, end = locate_quote(content, "Atlas cache 60 seconds.")
        self.assertEqual(content[start:end], "Atlas\n cache 60 seconds.")

    def test_fabricated_quote_cannot_be_upgraded_by_model(self):
        model = Mock()
        task = self.task()
        mid = self.store.retrieve("cache", [self.sid])[0]["memory_id"]
        claims = verify_claims(self.store, task, [{"text": "99% success", "evidence": [
            {"memory_id": mid, "quote": "success rate 99 percent"}]}], model, Budget())
        self.assertEqual(claims[0]["verdict"], "insufficient")
        model.json.assert_not_called()

    def test_unselected_source_is_rejected(self):
        other = self.store.upsert_source("Other.txt", "Other cache is 300 seconds.")
        mid = self.store.retrieve("cache", [other["id"]])[0]["memory_id"]
        claims = verify_claims(self.store, self.task(), [{"text": "300 seconds", "evidence": [
            {"memory_id": mid, "quote": "Other cache is 300 seconds."}]}], Mock(), Budget())
        self.assertEqual(claims[0]["evidence"], [])

    def test_stale_evidence_is_rejected(self):
        mid = self.store.retrieve("cache", [self.sid])[0]["memory_id"]
        self.store.upsert_source("Atlas.md", "Updated cache is 90 seconds.", self.sid)
        claims = verify_claims(self.store, self.task(), [{"text": "60 seconds", "evidence": [
            {"memory_id": mid, "quote": "Atlas cache lifetime is 60 seconds."}]}], Mock(), Budget())
        self.assertEqual(claims[0]["verdict"], "insufficient")


class EngineTests(StoreFixture):
    def test_interrupted_partial_plan_is_rebuilt(self):
        task, engine = self.task(), self.engine()
        dag = engine.dag(task["id"])
        dag.create_task(task["question"])
        orphan = dag.create_node("incomplete plan")
        result = engine.run(task["id"])
        self.assertEqual(result["status"], "done", result["error"])
        self.assertNotIn(orphan["id"], [n["id"] for n in dag.get_nodes()])

    def test_invalid_evidence_triggers_bounded_rework(self):
        model = FixtureModel()
        original_complete = model.complete
        invalidated = []
        def complete(*args, **kwargs):
            result = original_complete(*args, **kwargs)
            if result.get("content") and not invalidated:
                content = json.loads(result["content"])
                content["findings"][0]["evidence"][0]["quote"] = "this quote does not exist"
                result["content"] = json.dumps(content)
                invalidated.append(True)
            return result
        model.complete = complete
        task, engine = self.task(), self.engine(model=model, max_rework_rounds=1)
        result = engine.run(task["id"])
        self.assertEqual(result["status"], "done", result["error"])
        self.assertEqual(sum(e["kind"] == "rework" for e in self.store.events(task["id"])), 1)

    def test_real_dag_tool_loop_review_and_checkpoint(self):
        task, engine = self.task(), self.engine()
        result = engine.run(task["id"])
        self.assertEqual(result["status"], "done", result["error"])
        self.assertEqual(result["metrics"]["model_calls"], 4)
        self.assertEqual(len(result["claims"]), 1)
        self.assertEqual(engine.dag(task["id"]).get_nodes()[0]["status"], "done")
        events = self.store.events(task["id"])
        self.assertIn("tool_result", [e["kind"] for e in events])
        before = engine.model.node_calls
        resumed = engine.run(task["id"])
        self.assertEqual(engine.model.node_calls, before)
        self.assertEqual(resumed["metrics"]["attempt"], 2)

    def test_failure_is_not_fake_completion_and_can_resume(self):
        task, engine = self.task(), self.engine(model=FixtureModel(fail_once=True))
        failed = engine.run(task["id"])
        self.assertEqual(failed["status"], "failed")
        self.assertNotEqual(engine.dag(task["id"]).get_nodes()[0]["status"], "done")
        self.assertEqual(engine.run(task["id"])["status"], "done")

    def test_cancellation_does_not_commit_a_node(self):
        cancellation = threading.Event()
        task, engine = self.task(), self.engine(model=FixtureModel(cancel=cancellation))
        result = engine.run(task["id"], cancellation)
        self.assertEqual(result["status"], "cancelled")
        self.assertFalse(any(n["status"] == "done" for n in engine.dag(task["id"]).get_nodes()))

    def test_budget_stops_without_fake_answer(self):
        task, engine = self.task(), self.engine(max_model_calls=2)
        result = engine.run(task["id"])
        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["metrics"]["model_calls"], 2)
        self.assertEqual(result["claims"], [])

    def test_source_change_resets_only_affected_branch(self):
        other = self.store.upsert_source("Beacon.txt", "Beacon uses a different cache.")
        task = self.store.create_task("Compare", [self.sid, other["id"]])
        engine = self.engine()
        dag = engine.dag(task["id"])
        dag.create_task("Compare")
        a, b = dag.create_node("Atlas"), dag.create_node("Beacon")
        downstream = dag.create_node("Summarize Atlas", dependencies=[a["id"]])
        for node in (a, b, downstream):
            dag.set_status(node["id"], "running")
            dag.set_status(node["id"], "done", result="{}")
        self.store.track_sources(task["id"], a["id"], [{"source_id": self.sid, "version": 1}])
        self.store.track_sources(task["id"], b["id"], [{"source_id": other["id"], "version": 1}])
        self.store.upsert_source("Atlas.md", "Atlas changed.", self.sid)
        engine._resume_nodes(self.store.task(task["id"]), dag)
        statuses = {n["id"]: n["status"] for n in dag.get_nodes()}
        self.assertEqual(statuses, {a["id"]: "pending", b["id"]: "done", downstream["id"]: "pending"})

    def test_initial_context_dependencies_are_tracked_even_without_citation(self):
        task, engine = self.task("rag"), self.engine()
        engine.run(task["id"])
        self.store.upsert_source("Atlas.md", "Atlas now uses 90 seconds.", self.sid)
        self.assertEqual(len(self.store.changed_nodes(task["id"])), 1)


class ContextTests(StoreFixture):
    def messages(self, history, count=5):
        messages = [{"role": "system", "content": "Keep original instructions"}, {"role": "user", "content": "Original question"}]
        refs = []
        for i in range(count):
            messages.append({"role": "assistant", "content": None, "tool_calls": [
                {"id": str(i), "type": "function", "function": {"name": "read", "arguments": "{}"}}]})
            refs.append(history.append(messages, str(i), "read", {"text": "detail " * 500, "n": i}))
        return messages, refs

    def assert_protocol(self, messages):
        pending = set()
        for m in messages:
            if m["role"] == "assistant":
                self.assertFalse(pending)
                pending = {c["id"] for c in m.get("tool_calls", [])}
            elif m["role"] == "tool":
                self.assertIn(m["tool_call_id"], pending)
                pending.remove(m["tool_call_id"])
            else:
                self.assertFalse(pending)
            self.assertFalse(any(k.startswith("_") for k in m))
        self.assertFalse(pending)

    def test_offload_can_restore_exact_result_after_restart(self):
        history = ToolHistory(self.store, "task", "node", keep_recent=1)
        messages, refs = self.messages(history)
        prepared = history.prepare(messages, Mock(), Budget())
        self.assert_protocol(prepared)
        self.assertIn("archived_result", prepared[3]["content"])
        reopened = ToolHistory(Store(self.store.path), "task", "node")
        restored = reopened.restore(refs[0], 0, 12000)
        self.assertEqual(json.loads(restored["text"])["n"], 0)
        self.assertGreater(history.metrics["offloaded_chars"], 0)

    def test_summary_preserves_task_and_complete_tool_pairs(self):
        history = ToolHistory(self.store, "task", "node", keep_recent=4, char_budget=2800)
        messages, _ = self.messages(history)
        model = Mock()
        model.complete.return_value = {"content": "Prior reads are saved; original task remains."}
        prepared = history.prepare(messages, model, Budget())
        self.assert_protocol(prepared)
        self.assertEqual(prepared[1]["content"], "Original question")
        self.assertEqual(history.metrics["summaries"], 1)


class BudgetTests(unittest.TestCase):
    def test_cancel_and_call_limit(self):
        budget = Budget(max_calls=1)
        budget.reserve(10, 100)
        with self.assertRaises(BudgetExceeded):
            budget.reserve(10, 100)
        budget.cancel.set()
        with self.assertRaises(Cancelled):
            budget.check()

    def test_token_reservation_leaves_room_for_response(self):
        budget = Budget(max_tokens=200)
        with self.assertRaises(BudgetExceeded):
            budget.reserve(150, 100)
        self.assertEqual(budget.calls, 0)


class DagTests(StoreFixture):
    def test_missing_and_cross_task_dependencies_are_blocked(self):
        one, two = DAG("one", self.store.path), DAG("two", self.store.path)
        one.create_task("one")
        two.create_task("two")
        foreign = two.create_node("foreign")
        two.set_status(foreign["id"], "running")
        two.set_status(foreign["id"], "done")
        one.create_node("missing", dependencies=["does-not-exist"])
        one.create_node("foreign", dependencies=[foreign["id"]])
        self.assertEqual(one.get_runnable_nodes(), [])


if __name__ == "__main__":
    unittest.main()
