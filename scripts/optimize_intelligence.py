"""Run bounded offline GEPA; --demo uses a temporary app and no external APIs."""
import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=ROOT / "examples/intelligence_eval.jsonl")
    parser.add_argument("--agent", default="engineer")
    parser.add_argument("--max-calls", type=int, default=80)
    parser.add_argument("--metric-calls", type=int, default=35)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if not 10 <= args.max_calls <= 200 or not 5 <= args.metric_calls <= 100:
        parser.error("调用上限范围：max-calls=10..200，metric-calls=5..100")
    from intelligence.optimizer import optimize
    with tempfile.TemporaryDirectory(prefix="lab-gepa-demo-") as temp:
        root = temp if args.demo else ROOT
        if not args.demo:
            from personal.store import get_personal
            get_personal().agent(args.agent)
        result = optimize(root, args.dataset, agent=args.agent, max_calls=args.max_calls,
                          metric_calls=args.metric_calls, demo=args.demo)
    output = ROOT / "artifacts/local" / ("gepa-demo.json" if args.demo else "gepa-evaluation.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"report": str(output), "prompt_id": result["prompt_id"], "demo": args.demo,
                      "activated": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
