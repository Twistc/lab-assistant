"""Request-level chat limits independent of long-lived project/DAG progress."""
import json
import time
from pathlib import Path


class ChatBudget:
    def __init__(self, root):
        path = Path(root) / "personal_config.json"
        config = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        self.max_calls = max(1, min(int(config.get("max_model_calls", 60)), 200))
        self.max_tokens = max(1000, min(int(config.get("max_total_tokens", 200000)), 2000000))
        self.max_seconds = max(10, min(int(config.get("max_seconds", 900)), 7200))
        self.calls = self.tokens = 0
        self.logical_calls = 0
        self.started = time.monotonic()
        self.input_ratios = {}
        self.recent_outputs = []
        self.final_reserve = 4096

    def estimate_input(self, raw, namespace='chat'):
        samples = self.input_ratios.get(namespace, [])
        # Need multiple observations; leave a margin and never extrapolate below 45%.
        ratio = max(.45, max(samples[-4:]) * 1.2) if len(samples) >= 2 else 1.0
        return max(1, int(raw * ratio) + (128 if samples else 0))

    def observe_estimate(self, raw, actual, namespace='chat'):
        if raw > 0 and type(actual) is int and actual > 0:
            self.input_ratios.setdefault(namespace, []).append(actual / raw)
            self.input_ratios[namespace] = self.input_ratios[namespace][-6:]

    def output_allowance(self, next_input, requested, finalizing=False):
        remaining = self.max_tokens - self.tokens - next_input - (0 if finalizing else self.final_reserve)
        return max(128, min(requested, remaining))

    def reason(self, next_input=0):
        if time.monotonic() - self.started >= self.max_seconds:
            return "本轮已达到执行时间上限"
        if self.calls >= self.max_calls or self.logical_calls >= self.max_calls:
            return "本轮已达到模型调用上限"
        if self.tokens + next_input + 128 >= self.max_tokens:
            return "本轮剩余 Token 预算不足"
        return ""

    def begin(self, next_input, max_output):
        reason = self.reason(next_input)
        if reason:
            raise ValueError(reason)
        self.calls += 1
        # Charge the estimate first so failed calls/retries cannot bypass the budget.
        self.tokens += next_input
        return max(1, min(max_output, self.max_tokens - self.tokens))

    def record(self, estimated_input, usage, estimated_output=0):
        # Reconcile only this call's reservation. Failed calls without usage
        # retain their estimate; a later successful retry cannot refund them.
        def measured(key, fallback):
            value = usage.get(key)
            return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else fallback
        actual_input = measured("input", estimated_input)
        output = measured("output", estimated_output)
        self.tokens += actual_input - estimated_input + output
        self.recent_outputs.append(output)

    def should_finalize(self, next_input):
        """Use the last affordable call for a response, with no new tools."""
        return max(self.calls, self.logical_calls) > 0 and (self.max_calls - max(self.calls, self.logical_calls) <= 1 or
                self.max_tokens - self.tokens < next_input + max(2048, max(self.recent_outputs[-4:], default=0)) + self.final_reserve or
                self.max_seconds - (time.monotonic() - self.started) < 30)

    def metrics(self):
        return {"model_calls": self.calls, "charged_tokens": self.tokens,
                "logical_calls": self.logical_calls,
                "elapsed_seconds": round(time.monotonic() - self.started, 3)}

    def hint(self, next_input):
        remaining_tokens = max(0, self.max_tokens - self.tokens)
        remaining_calls = max(0, self.max_calls - max(self.calls, self.logical_calls))
        remaining_seconds = max(0, int(self.max_seconds - (time.monotonic() - self.started)))
        near_limit = remaining_calls <= 3 or remaining_tokens < max(10000, next_input * 3) or remaining_seconds < 60
        return (f"\n本轮预算还剩约 {remaining_calls} 次调用、{remaining_tokens} Token、{remaining_seconds} 秒。" +
                ("接近预算边界：优先交付已经完成的成果并说明未完成事项；不要为了更新草稿或任务锚点再花一轮调用。" if near_limit else ""))

    def call(self, estimated_input, max_output):
        return BudgetedCall(self, estimated_input, max_output)


class BudgetedCall:
    """One logical generation with individually reserved HTTP attempts.

    The initial reservation supports single-attempt adapters too. The real
    transport explicitly reports entry, so cancellation before network and local
    cache replay refund it. Failed attempts retain unknown-usage estimates.
    """
    def __init__(self, budget, estimate, max_output):
        self.budget, self.estimate = budget, estimate
        self.max_output = budget.begin(estimate, max_output)
        budget.logical_calls += 1
        self.transport_entered = False
        self.attempts = []
        self.cached = False

    def remaining_seconds(self):
        return self.budget.max_seconds - (time.monotonic() - self.budget.started)

    def check_attempt(self):
        # The logical call was already admitted. Check only transport limits
        # during its retries; the last permitted logical call may still run.
        if self.remaining_seconds() <= 0:
            raise ValueError('本轮已达到执行时间上限')
        if self.attempts:
            if self.budget.calls >= self.budget.max_calls:
                raise ValueError('本轮已达到模型调用上限')
            if self.budget.tokens + self.estimate + 128 >= self.budget.max_tokens:
                raise ValueError('本轮剩余 Token 预算不足')

    def start_attempt(self):
        self.check_attempt()
        if self.attempts:
            self.budget.calls += 1
            self.budget.tokens += self.estimate
            self.max_output = max(1, min(self.max_output, self.budget.max_tokens - self.budget.tokens))
        self.attempts.append({'error': False, 'usage': {}, 'started': time.monotonic()})
        return self.max_output

    def attempt_failed(self):
        row = self.attempts[-1]
        row.update(error=True, elapsed_ms=(time.monotonic() - row.pop('started')) * 1000)

    def stream(self, stream, config, messages, **kwargs):
        from llm_transport import active_call
        token = active_call.set(self)
        usage, output_chars, error = {}, 0, False
        try:
            for event in stream(config, messages, **kwargs):
                kind = event.get('type')
                if kind in {'text_delta', 'thinking_delta'}:
                    output_chars += len(event.get('delta', ''))
                elif kind == 'tool_call':
                    output_chars += len(json.dumps(event.get('arguments', {}), ensure_ascii=False))
                elif kind == 'done':
                    self.cached = bool(event.get('cache_hit', event.get('_cache_hit', False)))
                    raw = event.get('usage') or {}
                    usage = {k: raw[v] for k, v in (('input', 'prompt_tokens'), ('output', 'completion_tokens')) if v in raw}
                elif kind == 'error':
                    error = True
                yield event
        except BaseException:
            error = True
            raise
        finally:
            active_call.reset(token)
            if self.cached or (self.transport_entered and not self.attempts):
                self.budget.calls -= 1
                self.budget.tokens -= self.estimate
            else:
                self.budget.record(self.estimate, usage, (output_chars + 1) // 2)
                if not self.attempts:
                    self.attempts.append({'error': error, 'usage': usage, 'elapsed_ms': 0})
                row = self.attempts[-1]
                row.update(error=bool(error or row['error']), usage=usage)
                if 'started' in row:
                    row['elapsed_ms'] = (time.monotonic() - row.pop('started')) * 1000
