"""Reproducible probes: python -m research.evaluate [--live --case demo]."""
import argparse
import hashlib
import json
import platform
import re
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from research.context import ToolHistory
from research.engine import ResearchEngine
from research.model import ModelClient
from research.store import Store
from tools.order_memory_core import OrderMemory

ROOT = Path(__file__).resolve().parents[1]
MODES = ("adaptive", "rag", "window", "summary")


def fixtures(case):
    if case == "demo":
        docs = [(p.name, p.read_text(encoding="utf-8")) for p in sorted((ROOT / "examples").glob("*.md"))]
        question = "比较 Atlas 和 Beacon 的检索预算与缓存有效期，给出原文依据。资料是否足以判断谁的任务成功率更高？"
        expected = ["1200", "800", "60", "120"]
    else:
        paragraphs = ["# Atlas 实验资料\n\n这是虚构文档，用于测试早期信息能否找回。"]
        paragraphs.append("## 历史缓存约束\n\n缓存用于减少重复读取。它只影响读取成本。缓存过期后需要重新查询。"
                          "Atlas 的缓存有效期精确为 73 秒，实验识别码为 KESTREL-731。\n" + "这里记录读取流程与缓存维护说明。" * 70)
        paragraphs.extend(f"## 附录 {i}\n\n" + "本节讨论界面布局、按钮颜色与示例文本，不提供历史缓存的数值。" * 60 for i in range(1, 17))
        docs = [("long-atlas.md", "\n\n".join(paragraphs))]
        question = "请查找 Atlas 历史缓存约束中的精确有效期和实验识别码，并给出原文。"
        expected = ["73", "KESTREL-731"]
    return docs, question, expected


def score(store, task, expected):
    supported = [c for c in task["claims"] if c["verdict"] == "supported"]
    text = "\n".join(c["text"] for c in supported)
    quotes = "\n".join(e["quote"] for c in supported for e in c["evidence"])
    checks = {}
    for value in expected:
        # Exact-string coverage, not semantic answer accuracy.
        pattern = r"(?<![\dA-Za-z])" + re.escape(value) + r"(?![\dA-Za-z])"
        checks[value] = bool(re.search(pattern, text) and re.search(pattern, quotes))
    evidence = [e for c in task["claims"] for e in c["evidence"]]
    valid = sum(store.source(e["source_id"], e["version"])["content"][e["start"]:e["end"]] == e["quote"] for e in evidence)
    return {"expected_literal_coverage": checks, "covered": sum(checks.values()), "expected": len(expected),
            "exact_quote_spans": valid, "quote_count": len(evidence),
            "supported_claims": len(supported), "claim_count": len(task["claims"])}


def live(case, modes):
    docs, question, expected = fixtures(case)
    settings = {"max_model_calls": 12, "max_total_tokens": 60000, "max_seconds": 600,
                "context_chars": 18000 if case == "demo" else 6000,
                "tool_keep_recent": 3, "max_rework_rounds": 1}
    folder = ROOT / "artifacts" / "local" / ("live-" + str(time.time_ns()))
    folder.mkdir(parents=True)
    store = Store(folder / "research.db")
    source_ids = [store.upsert_source(name, content)["id"] for name, content in docs]
    model = ModelClient(ROOT / "model_config.json")
    engine = ResearchEngine(folder, store=store, model=model, settings=settings)
    rows = []
    for mode in modes:
        print(f"Running {case}/{mode}", flush=True)
        task = store.create_task(question, source_ids, mode)
        result = engine.run(task["id"])
        row = {"mode": mode, "status": result["status"], "error": result["error"], "metrics": result["metrics"],
               "checks": score(store, result, expected), "report": result["report"],
               "claims": result["claims"], "events": store.events(task["id"])}
        rows.append(row)
        print(json.dumps({k: row[k] for k in ("mode", "status", "metrics", "checks")}, ensure_ascii=False), flush=True)
    return {"case": case, "question": question, "settings": settings,
            "fixtures": [{"name": n, "chars": len(c), "sha256": hashlib.sha256(c.encode()).hexdigest()} for n, c in docs], "runs": rows}


def offline():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        repeated = {}
        for gate in (True, False):
            om = OrderMemory("timeline", gate_on=gate, db_path=str(root / f"repeat-{gate}.db"))
            for _ in range(20):
                om.observe("A", "B")
            repeated[str(gate)] = {"weight_updates": om.n_updates, **om.event_stats()}
        chain = {}
        items = [f"item{i}" for i in range(10)]
        pairs = [(i, j) for i in range(10) for j in range(i + 2, 10)]
        for epochs in (1, 20):
            om = OrderMemory("timeline", db_path=str(root / f"chain-{epochs}.db"))
            for _ in range(epochs):
                for a, b in zip(items, items[1:]):
                    om.observe(a, b)
            raw_correct = sum(om.rank(items[i]) < om.rank(items[j]) for i, j in pairs)
            answers = [om.compare(items[i], items[j]) for i, j in pairs]
            chain[str(epochs)] = {"raw_rank_correct": raw_correct, "pairs": len(pairs),
                                  "guarded_answered": sum(a["first"] is not None for a in answers),
                                  "guarded_correct": sum(a["first"] == items[i] for a, (i, j) in zip(answers, pairs)),
                                  "weight_updates": om.n_updates}
        graph = {a: {b} for a, b in zip(items, items[1:])}
        graph_correct = sum(OrderMemory._reachable(graph, items[i], items[j]) for i, j in pairs)
        om.observe("item9", "item0")
        conflict = om.compare("item0", "item9")["status"]
        unknown = om.compare("unseen-a", "unseen-b")["status"]
        store = Store(root / "context.db")
        history = ToolHistory(store, "task", "node", keep_recent=1)
        messages = [{"role": "system", "content": "task"}, {"role": "user", "content": "question"}]
        refs = []
        for i in range(8):
            messages.append({"role": "assistant", "tool_calls": [{"id": str(i), "type": "function",
                "function": {"name": "read", "arguments": "{}"}}], "content": None})
            refs.append(history.append(messages, str(i), "read", {"text": "fixture data " * 1000, "value": i}))
        before = sum(len(m.get("content") or "") for m in messages)
        history.compact(messages)
        after = sum(len(m.get("content") or "") for m in messages)
        full = store.read_output("task", refs[0])
        restored, offset = [], 0
        while True:
            page = history.restore(refs[0], offset)
            restored.append(page["text"])
            if page["next_offset"] is None:
                break
            offset = page["next_offset"]
        return {"order_memory": {"repeated_fact_20": repeated, "chain": chain,
                                 "graph_one_ingest": {"correct": graph_correct, "pairs": len(pairs)},
                                 "cycle_status": conflict, "unseen_status": unknown},
                "context_ablation": {"synthetic": True, "before_chars": before, "after_chars": after,
                                     "restored_exactly": "".join(restored) == full,
                                     "note": "Payload-character reduction only, not measured model Token savings."}}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Use configured API; incurs model usage")
    parser.add_argument("--case", choices=("demo", "long"), default="demo")
    parser.add_argument("--modes", nargs="+", choices=MODES, default=list(MODES))
    parser.add_argument("--output", default="artifacts/eval/offline.json")
    args = parser.parse_args()
    result = {"created_at": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
              "kind": "live" if args.live else "offline"}
    if args.live:
        config = json.loads((ROOT / "model_config.json").read_text(encoding="utf-8"))
        result["model"] = config["model"]
        result.update(live(args.case, args.modes))
    else:
        result.update(offline())
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Saved " + str(output), flush=True)


if __name__ == "__main__":
    main()
