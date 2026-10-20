"""Recoverable tool-result offloading followed by bounded summarization."""
import json

from research.model import BudgetExceeded


class ToolHistory:
    def __init__(self, store, task_id, node_id, keep_recent=3, char_budget=18000):
        self.store, self.task_id, self.node_id = store, task_id, node_id
        self.keep_recent, self.char_budget = keep_recent, char_budget
        self.metrics = {"offloaded_chars": 0, "restored_results": 0, "summaries": 0}

    def append(self, messages, tool_call_id, name, result):
        content = json.dumps(result, ensure_ascii=False)
        ref = self.store.save_output(self.task_id, self.node_id, name, content)
        messages.append({"role": "tool", "tool_call_id": tool_call_id,
                         "content": content, "_output_ref": ref})
        return ref

    def restore(self, ref, offset=0, limit=8000):
        content = self.store.read_output(self.task_id, ref)
        offset, limit = max(0, int(offset)), max(1, min(int(limit), 12000))
        self.metrics["restored_results"] += 1
        return {"ref": ref, "text": content[offset:offset + limit], "total_chars": len(content),
                "next_offset": offset + limit if offset + limit < len(content) else None}

    def compact(self, messages, keep_recent=None):
        keep = self.keep_recent if keep_recent is None else keep_recent
        results = [m for m in messages if m.get("role") == "tool" and m.get("_output_ref")]
        old = results[:-keep] if keep else results
        for item in old:
            if item.get("_offloaded") or len(item["content"]) < 900:
                continue
            previous = len(item["content"])
            item["content"] = json.dumps({"archived_result": item["_output_ref"],
                "preview": item["content"][:240],
                "instruction": "需要精确细节时调用 restore_result，可按 offset 分页读取。"}, ensure_ascii=False)
            item["_offloaded"] = True
            self.metrics["offloaded_chars"] += previous - len(item["content"])
        return messages

    def prepare(self, messages, model, budget):
        self.compact(messages)
        size = sum(len(m.get("content") or "") for m in messages)
        if size > self.char_budget:
            groups = [i for i, m in enumerate(messages) if i >= 2 and m["role"] == "assistant"]
            if len(groups) > 2 and self.metrics["summaries"] < 2:
                cut = groups[-2]
                prior = [{k: v for k, v in m.items() if not k.startswith("_")} for m in messages[2:cut]]
                summary = model.complete([
                    {"role": "system", "content": "压缩已执行步骤。保留约束、来源 ID、版本、未解决问题、工具归档 ID。不要添加事实。"},
                    {"role": "user", "content": json.dumps(prior, ensure_ascii=False)}], budget, max_tokens=800)
                if summary.get("content"):
                    messages[:] = messages[:2] + [{"role": "user", "content": "先前步骤摘要：\n" + summary["content"]}] + messages[cut:]
                    self.metrics["summaries"] += 1
            self.compact(messages, keep_recent=0)
        if sum(len(m.get("content") or "") for m in messages) > self.char_budget * 1.5:
            raise BudgetExceeded("上下文仍超出预算，请缩小研究问题或提高 context_chars")
        return [{k: v for k, v in m.items() if not k.startswith("_")} for m in messages]
