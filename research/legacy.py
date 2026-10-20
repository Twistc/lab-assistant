"""Real bounded model/tool execution for the original run_task entry point."""
import json
from pathlib import Path

from research.model import Budget, ModelClient


def task_callback(max_calls=20):
    from tools.registry import _tools, execute_tool
    allowed = {"read_file", "grep", "web_search", "web_fetch", "search_sources", "read_source_evidence"}
    definitions = [{"type": "function", "function": value["definition"]}
                   for name, value in _tools.items() if name in allowed]
    model = ModelClient(Path(__file__).resolve().parents[1] / "model_config.json")
    budget = Budget(max_calls=min(30, max_calls), max_tokens=60000, max_seconds=600)

    def prompt(system, user):
        messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        for _ in range(5):
            response = model.complete(messages, budget, tools=definitions)
            calls = response.get("tool_calls") or []
            if not calls:
                return response.get("content", "")
            messages.append({"role": "assistant", "content": response.get("content"), "tool_calls": calls})
            for call in calls:
                name = call["function"]["name"]
                args = json.loads(call["function"].get("arguments") or "{}")
                result = execute_tool(name, args) if name in allowed else {"error": "此执行入口不提供该工具"}
                messages.append({"role": "tool", "tool_call_id": call["id"],
                                 "content": json.dumps(result, ensure_ascii=False, default=str)[:14000]})
        raise RuntimeError("节点达到工具调用上限，未伪造完成状态")
    return prompt
