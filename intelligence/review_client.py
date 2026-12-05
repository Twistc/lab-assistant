"""Small JSON review calls charged to the same personal-chat budget."""
import copy
import time

from research.model import parse_json


class ReviewDeferred(ValueError):
    """The provider was never called; do not spend a semantic review attempt."""


class ReviewProtocolError(ValueError):
    """A critic response is malformed; this does not establish a document defect."""


class ReviewClient:
    def __init__(self, turn, base, budget, stream=None):
        self.turn, self.base, self.budget, self.stream = turn, base, budget, stream

    def json(self, system, user, max_tokens=6000):
        from llm import chat_stream
        from research.model import estimate_tokens
        messages = [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}]
        estimate = estimate_tokens(messages)
        # Keep a generation/repair call and its input available after reviewing.
        if self.turn.cancel.is_set() or self.budget.reason(estimate):
            raise ReviewDeferred('review_budget_reserved')
        if getattr(self, 'delivery_only', False):
            # The server can deliver a verified file without another model
            # summary. Spend the last affordable call on its outstanding check.
            max_tokens = min(max_tokens, self.budget.max_tokens - self.budget.tokens - estimate - 128)
            if max_tokens < 128:
                raise ReviewDeferred('review_budget_reserved')
        else:
            last_review = self.turn.evidence_review.calls >= self.turn.evidence_review.max_reviews or self.turn.quality_repairs > 0
            reserve = self.budget.final_reserve if last_review else max(4096, getattr(self.turn, 'generation_input_estimate', 0) + 2048) + self.budget.final_reserve
            if (self.budget.max_calls - self.budget.calls < (2 if last_review else 3)
                    or self.budget.should_finalize(estimate + reserve) or self.budget.reason(estimate + max_tokens + reserve)):
                raise ReviewDeferred('review_budget_reserved')
        config, route = self.turn.choose(self.base, messages, [], estimate, stage='review', json_output=True)
        config = copy.copy(config)
        config.thinking = 'disabled'
        call = self.budget.call(estimate, min(8192, max_tokens))
        config.max_tokens = call.max_output
        started = time.monotonic()
        usage, text, failure, finish = {}, '', None, ''
        try:
            for event in call.stream(self.stream or chat_stream, config, messages, tools=[], cancel_event=self.turn.cancel):
                if event['type'] == 'text_delta':
                    text += event['delta']
                elif event['type'] == 'tool_call':
                    failure = 'review_tool_call_rejected'
                elif event['type'] == 'error':
                    failure = 'review_provider_error'
                elif event['type'] == 'done':
                    finish = event.get('finish_reason', 'stop')
                    raw = event.get('usage') or {}
                    usage = {k: raw[v] for k, v in (('input', 'prompt_tokens'), ('output', 'completion_tokens')) if v in raw}
            if failure or finish != 'stop' or self.turn.cancel.is_set():
                raise ValueError(failure or 'review_incomplete')
            try:
                parsed = parse_json(text)
            except ValueError as error:
                raise ReviewProtocolError('审阅 JSON 格式无效') from error
            if self.turn.config.get('debug', {}).get('enabled'):
                self.turn.event('review_output', {'result': parsed})
            return parsed
        except Exception:
            failure = failure or 'review_incomplete_or_invalid'
            raise
        finally:
            self.turn.record_call(route, usage, (time.monotonic() - started) * 1000, error=bool(failure or finish != 'stop'), attempts=call.attempts)
            self.turn.event('review_call', {'model': config.model, 'stage': 'review', 'finish_reason': finish,
                'reasoning_requested': False, 'usage': usage, 'budget': self.budget.metrics()})
