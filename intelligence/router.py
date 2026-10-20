"""Capability-gated, stage-aware routing. A decision never executes a tool."""
import re
from urllib.parse import urlsplit

from intelligence.config import secret


def sensitive_input(text):
    return bool(re.search(r"密码|密钥|api.?key|password|secret|sk-[a-zA-Z0-9]", text, re.I))


def heuristic(text):
    text = text.strip()
    if re.search(r"代码|编程|工程|excel|公式|脚本|debug|实现|开发|算法", text, re.I):
        return {"role": "engineer", "difficulty": "complex", "source": "rules"}
    if re.search(r"论文|研究|证据|文献|检索|调研", text):
        return {"role": "researcher", "difficulty": "complex", "source": "rules"}
    if len(text) <= 120 and re.search(r"你好|谢谢|早上好|晚安|hello|hi\b|翻译|改写|润色|总结", text, re.I):
        return {"role": "general", "difficulty": "simple", "source": "rules"}
    return {"role": "general", "difficulty": "uncertain", "source": "rules"}


def complete_tool_pairs(messages):
    pending = set()
    for m in messages:
        if m.get("role") == "assistant":
            if pending:
                return False
            pending.update(tc.get("id") for tc in m.get("tool_calls", []))
        elif m.get("role") == "tool":
            if m.get("tool_call_id") not in pending:
                return False
            pending.remove(m["tool_call_id"])
        elif pending:
            return False
    return not pending


def select(config, base, messages, tools, estimate, decision, *, failures=0, stage="chat", json_output=False, failed_tiers=()):
    mode = config["routing"]
    failed_tiers = set(failed_tiers)
    # Never send an ongoing tool chain or a fact review to the economy model.
    # Its first tool call hands subsequent execution back to the ordinary tier.
    tool_history = any(m.get("tool_calls") or m.get("role") == "tool" for m in messages)
    economy = bool(config.get("economy", {}).get("model")) and not tool_history
    if stage in ("summary", "finalize"):
        tier = "economy" if stage == "summary" and economy and not failures else "fast"
    elif stage == "review" or decision.get("difficulty") == "complex" or (failures and not (failures == 1 and failed_tiers == {"economy"})):
        tier = "strong"
    elif failures or decision.get("difficulty") == "routine":
        tier = "fast"
    elif decision.get("difficulty") == "simple":
        tier = "economy" if economy else "fast"
    else:
        tier = "current"
    reason = "finalization_stage" if stage in ("summary", "finalize") else "failure_escalation" if failures else "stage_and_difficulty"
    result = {"mode": mode, "suggested": tier, "selected": "current", "reason": reason,
              "stage": stage, "estimated_input": estimate, "provider": base.provider, "model": base.model,
              "fallbacks": []}
    if mode == "off" or tier == "current":
        result["reason"] = "disabled" if mode == "off" else "uncertain_keep_current"
        return base, result
    images = any(isinstance(m.get("content"), list) and any(p.get("type") == "image_url" for p in m["content"] if isinstance(p, dict)) for m in messages)
    candidates = ("economy", "fast") if tier == "economy" else (tier,)
    for candidate in candidates:
        target = config[candidate]
        url = target["base_url"] or base.base_url
        provider = target["provider"] or base.provider
        same_endpoint = provider == base.provider and url.rstrip("/") == base.base_url.rstrip("/")
        key = secret(target) or (base.api_key if same_endpoint else "")
        blocked = (
            "failed_in_request" if candidate in failed_tiers else
            "unconfigured_keep_current" if not target["model"] else
            "sensitive_context" if candidate == "economy" and not same_endpoint and
                any(sensitive_input(str(m.get("content", ""))) for m in messages if m.get('role') != 'system') else
            "capability_or_context_mismatch" if (
                (tools or tool_history) and not target["tools"] or images and not target["vision"] or
                json_output and target["protocol"] != "openai" or
                estimate + target["max_tokens"] > target["context_window"] or not complete_tool_pairs(messages)) else
            "missing_credentials" if not key and urlsplit(url).hostname not in ("localhost", "127.0.0.1", "::1") else "")
        if blocked:
            result["fallbacks"].append({"tier": candidate, "reason": blocked})
            result["reason"] = blocked
            continue
        if mode == "shadow":
            result["reason"] = "shadow_only"
            return base, result
        chosen = base.clone_with(provider=provider, model=target["model"], base_url=url,
                api_key=key, protocol=target["protocol"], max_tokens=target["max_tokens"],
                extra_headers={}, thinking="disabled",
                request_timeout=30 if candidate == "economy" else base.request_timeout,
                connection_attempts=1)
        # LLMConfig's environment default must not leak a cloud key to a local model.
        chosen.api_key = key
        result.update(selected=candidate, provider=chosen.provider, model=chosen.model,
                      reason="candidate_fallback" if result["fallbacks"] else reason)
        return chosen, result
    return base, result


def call_metrics(route, usage, elapsed_ms, config, error=False, cached=False):
    inp, out = usage.get("input"), usage.get("output")
    inp = inp if type(inp) is int and inp >= 0 else None
    out = out if type(out) is int and out >= 0 else None
    prices = config.get(route["selected"], {})
    cost = None
    if cached:
        cost = 0
    elif (prices.get("currency") in ("CNY", "RMB") and inp is not None and out is not None
          and all(prices.get(p) is not None for p in ("input_price", "output_price"))):
        cost = (inp * prices["input_price"] + out * prices["output_price"]) / 1000000
    # The Qwen preset quotes the <=32K price only, not its larger-input tiers.
    price_tier_exceeded = (route.get('provider') == 'dashscope' and route.get('model', '').startswith('qwen3.7-flash')
                          and inp is not None and inp > 32768 and not cached)
    if price_tier_exceeded:
        cost = None
    return {**route, "input_tokens": inp, "output_tokens": out, "elapsed_ms": round(elapsed_ms),
            "cost": cost, "currency": "CNY" if cost is not None else None,
            "cost_basis": "local_cache" if cached else "pricing_tier_exceeded" if price_tier_exceeded else "configured_list_price" if cost is not None else "unknown",
            "error": bool(error)}
