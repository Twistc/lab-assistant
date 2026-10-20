"""Bounded model calls shared by planning, execution and evidence review."""
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field

from llm import LLMConfig, generation_options, wire_messages


class BudgetExceeded(RuntimeError):
    pass


class Cancelled(RuntimeError):
    pass


def parse_json(text):
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end + 1])
        raise ValueError("模型没有返回有效 JSON") from None


def estimate_tokens(value):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return sum(1 if ord(ch) > 127 else 0.35 for ch in text).__ceil__()


@dataclass
class Budget:
    max_calls: int = 12
    max_tokens: int = 60000
    max_seconds: int = 600
    cancel: threading.Event = field(default_factory=threading.Event)
    calls: int = 0
    retries: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    started: float = field(default_factory=time.monotonic)

    def check(self):
        if self.cancel.is_set():
            raise Cancelled("任务已取消")
        if time.monotonic() - self.started >= self.max_seconds:
            raise BudgetExceeded("已达到任务时间上限")
        if self.calls >= self.max_calls or self.input_tokens + self.output_tokens >= self.max_tokens:
            raise BudgetExceeded("已达到模型调用或 Token 上限")

    def reserve(self, prompt_tokens, requested):
        self.check()
        remaining = self.max_tokens - self.input_tokens - self.output_tokens - prompt_tokens
        if remaining < 128:
            raise BudgetExceeded("剩余 Token 预算不足以完成下一次调用")
        self.calls += 1
        return min(requested, remaining)

    def record(self, usage, estimated_input=0):
        self.input_tokens += int(usage.get("prompt_tokens", estimated_input))
        self.output_tokens += int(usage.get("completion_tokens", 0))

    def metrics(self):
        return {"model_calls": self.calls, "retries": self.retries, "input_tokens": self.input_tokens,
                "output_tokens": self.output_tokens,
                "total_tokens": self.input_tokens + self.output_tokens,
                "elapsed_seconds": round(time.monotonic() - self.started, 3)}


class ModelClient:
    def __init__(self, config_path):
        self.config_path = config_path

    def complete(self, messages, budget, tools=None, json_output=False, max_tokens=2500):
        config = getattr(budget, "model_snapshot", None) or LLMConfig.from_config(str(self.config_path))
        trace = getattr(budget, "intelligence_trace", None)
        if trace and not getattr(budget, "model_snapshot", None):
            budget.model_snapshot = config
        base_config = config
        route = None
        if trace:
            config, route = trace.choose(config, messages, tools, estimate_tokens(messages) + estimate_tokens(tools or []),
                       stage=getattr(budget, "intelligence_stage", "research"), json_output=True)
        if not config.api_key and urllib.parse.urlsplit(config.base_url).hostname not in ("localhost", "127.0.0.1", "::1"):
            raise ValueError("请在 model_config.json 中填写 api_key")
        if config.protocol != "openai":
            raise ValueError("研究工作台目前使用 OpenAI 兼容协议，请配置 DeepSeek")
        estimated = estimate_tokens(messages) + estimate_tokens(tools or [])
        body = {"model": config.model, "messages": wire_messages(config, messages), "stream": False,
                "temperature": 0.1}
        body.update(generation_options(config, 'disabled'))
        if tools:
            body["tools"] = tools
        if json_output:
            body["response_format"] = {"type": "json_object"}
        headers = {"Content-Type": "application/json"}
        if config.api_key:
            headers["Authorization"] = "Bearer " + config.api_key
        headers.update(config.extra_headers)
        attempts = 3 if route and route['selected'] == 'economy' else 2
        for attempt in range(attempts):
            if attempt and trace:
                config, route = trace.choose(base_config, messages, tools, estimated,
                          stage=getattr(budget, "intelligence_stage", "research"), json_output=True)
                body["model"] = config.model
                body['messages'] = wire_messages(config, messages)
                body.pop("thinking", None)
                body.pop('enable_thinking', None)
                body.update(generation_options(config, 'disabled'))
                headers = {"Content-Type": "application/json"}
                if config.api_key:
                    headers["Authorization"] = "Bearer " + config.api_key
                headers.update(config.extra_headers)
            body["max_tokens"] = budget.reserve(estimated, min(config.max_tokens, max_tokens))
            from public_access import reserve_model_call
            reserve_model_call(messages, tools, body["max_tokens"])
            req = urllib.request.Request(config.base_url + "/chat/completions",
                                         data=json.dumps(body).encode(), headers=headers, method="POST")
            timeout = max(1, min(90, getattr(config, 'request_timeout', 120), budget.max_seconds - (time.monotonic() - budget.started)))
            retryable = False
            started = time.monotonic()
            response_usage = {}
            try:
                with urllib.request.urlopen(req, timeout=timeout) as response:
                    data = json.loads(response.read())
                if not isinstance(data, dict):
                    raise ValueError('invalid_response')
                response_usage = data.get('usage') if isinstance(data.get('usage'), dict) else {}
                choice = data.get('choices', [{}])[0]
                message = choice.get('message', {})
                if choice.get('finish_reason') == 'length':
                    raise ValueError('incomplete_response')
                if not message.get('content') and not message.get('tool_calls'):
                    raise ValueError('empty_response')
                if json_output and not message.get('tool_calls'):
                    parse_json(message['content'])
                if trace:
                    usage = data.get("usage") or {}
                    trace.record_call(route, {"input": usage.get("prompt_tokens"), "output": usage.get("completion_tokens")},
                                      (time.monotonic() - started) * 1000)
                break
            except urllib.error.HTTPError as error:
                budget.record(response_usage, estimated)
                message = f"模型接口 HTTP {error.code}；请检查配置、额度或请求限制"
                retryable = error.code in (429, 500, 502, 503, 504)
            except (OSError, ValueError, TypeError, AttributeError, IndexError) as error:
                budget.record(response_usage, estimated)
                message = f"模型连接或响应失败：{type(error).__name__}"
                retryable = isinstance(error, OSError)
            if trace:
                trace.record_call(route, {'input': response_usage.get('prompt_tokens'), 'output': response_usage.get('completion_tokens')},
                                  (time.monotonic() - started) * 1000, error=True)
                retryable = retryable or route["selected"] in ("economy", "fast", "strong")
            if not retryable or attempt == attempts - 1:
                raise RuntimeError(message) from None
            budget.retries += 1
            budget.cancel.wait(0.5)
        budget.record(data.get("usage") or {}, estimated)
        if budget.cancel.is_set():
            raise Cancelled("任务已取消，已收到的模型响应未提交")
        choice = data.get("choices", [{}])[0]
        if choice.get("finish_reason") == "length":
            raise RuntimeError("模型输出达到长度上限，请缩小任务或提高 max_tokens")
        message = choice.get("message", {})
        if not message.get("content") and not message.get("tool_calls"):
            raise RuntimeError("模型返回了空结果")
        return message

    def json(self, system, user, budget, max_tokens=2500):
        message = self.complete([{"role": "system", "content": system},
                                 {"role": "user", "content": user}],
                                budget, json_output=True, max_tokens=max_tokens)
        return parse_json(message.get("content", ""))
