"""Versioned local configuration; secrets never leave the settings write path."""
import copy
import json
import math
import os
from pathlib import Path
import re
import tempfile
import threading
from urllib.parse import urlsplit

_lock = threading.RLock()
MODEL_TIERS = ("economy", "fast", "strong")


def slot():
    return dict(model="", provider="", base_url="", api_key="", api_key_env="",
                protocol="openai", tools=True, vision=False, context_window=65536,
                max_tokens=4096, input_price=None, output_price=None, currency="CNY")


DEFAULTS = {
    "revision": 0, "routing": "shadow", "economy": slot(), "fast": slot(), "strong": slot(),
    "jev": {"enabled": False, "base_url": "https://api.typesafe.ai", "model": "jev-1.13.0",
            "api_key": "", "api_key_env": "TYPESAFE_API_KEY", "timeout": 3,
            "min_confidence": .85, "min_margin": .2, "input_price": None, "currency": "CNY"},
    "verification": {"enabled": True, "repair_attempts": 1},
    "experience": {"enabled": True, "max_items": 4},
    "debug": {"enabled": False, "request_reasoning": False},
    "quality": {"enabled": True, "max_searches": 6, "max_stalled_searches": 2, "max_reviews": 2},
}


def number(value, low, high, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
        raise ValueError(f"{name} 必须在 {low} 到 {high} 之间")
    return value


def validate(value):
    if not isinstance(value, dict) or set(value) - set(DEFAULTS):
        raise ValueError("未知智能配置字段")
    if value["routing"] not in ("off", "shadow", "active"):
        raise ValueError("路由模式无效")
    for section in (*MODEL_TIERS, "jev", "verification", "experience", "debug", "quality"):
        item = value[section]
        if not isinstance(item, dict) or set(item) != set(DEFAULTS[section]):
            raise ValueError(section + " 配置字段无效")
        for key, val in item.items():
            if isinstance(DEFAULTS[section][key], bool) and type(val) is not bool:
                raise ValueError(key + " 必须为布尔值")
            if isinstance(DEFAULTS[section][key], str) and (not isinstance(val, str) or len(val) > 2048):
                raise ValueError(key + " 必须为短文本")
        if "base_url" in item and item["base_url"]:
            url = urlsplit(item["base_url"])
            if url.scheme not in ("http", "https") or not url.hostname or url.username or url.password or url.query or url.fragment:
                raise ValueError("模型地址必须是无账号、无查询参数的 HTTP(S) 地址")
        if item.get("api_key_env") and not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,99}", item["api_key_env"]):
            raise ValueError("环境变量名称无效")
        for field in ("input_price", "output_price"):
            if item.get(field) is not None:
                number(item[field], 0, 100000, field)
        if "currency" in item and not re.fullmatch(r"[A-Z]{3}", item["currency"]):
            raise ValueError("金额单位使用 CNY 三位代码")
    for name in MODEL_TIERS:
        item = value[name]
        if item["protocol"] not in ("openai", "anthropic"):
            raise ValueError("未知模型协议")
        for key, lo, hi in (("context_window", 1024, 2000000), ("max_tokens", 128, 65536)):
            number(item[key], lo, hi, key)
            if type(item[key]) is not int:
                raise ValueError(key + " 必须为整数")
    number(value["jev"]["timeout"], .2, 10, "Jev 超时")
    number(value["jev"]["min_confidence"], .5, 1, "置信度")
    number(value["jev"]["min_margin"], 0, 1, "概率间隔")
    for section, key, lo, hi in (("verification", "repair_attempts", 0, 2), ("experience", "max_items", 0, 6)):
        number(value[section][key], lo, hi, key)
        if type(value[section][key]) is not int:
            raise ValueError(key + " 必须为整数")
    for key, lo, hi in (('max_searches', 2, 20), ('max_stalled_searches', 1, 5), ('max_reviews', 1, 3)):
        number(value['quality'][key], lo, hi, key)
        if type(value['quality'][key]) is not int:
            raise ValueError(key + ' 必须为整数')
    return value


def load(root):
    result = copy.deepcopy(DEFAULTS)
    path = Path(root) / "intelligence_config.json"
    if path.exists():
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or set(raw) - set(DEFAULTS):
            raise ValueError("智能配置格式错误")
        for key, value in raw.items():
            if isinstance(result[key], dict) and isinstance(value, dict):
                result[key].update(value)
            else:
                result[key] = value
    return validate(result)


def secret(item):
    return item.get("api_key", "") or os.environ.get(item.get("api_key_env", ""), "")


def public(config):
    result = copy.deepcopy(config)
    for name in (*MODEL_TIERS, "jev"):
        result[name]["has_api_key"] = bool(secret(result[name]))
        result[name]["api_key"] = ""
    return result


def save(root, patch, expected_revision):
    if not isinstance(patch, dict) or set(patch) - (set(DEFAULTS) - {"revision"}):
        raise ValueError("未知智能配置字段")
    with _lock:
        current = load(root)
        if expected_revision != current["revision"]:
            raise ValueError("配置已变更，请刷新后保存")
        for key, value in patch.items():
            if isinstance(current[key], dict):
                if not isinstance(value, dict):
                    raise ValueError(key + " 必须是对象")
                value = dict(value)
                value.pop("has_api_key", None)
                # Empty secret inputs mean keep; explicit clear removes a saved key.
                clear = value.pop("clear_api_key", False)
                if value.get("api_key") == "" and not clear:
                    value.pop("api_key")
                if clear:
                    value["api_key"] = ""
                current[key].update(value)
            else:
                current[key] = value
        current["revision"] += 1
        validate(current)
        path = (Path(root) / "intelligence_config.json").resolve()
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as f:
            json.dump(current, f, ensure_ascii=False, indent=2)
            temp = f.name
        try:
            os.replace(temp, path)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)
        return public(current)
