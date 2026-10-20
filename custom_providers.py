"""Local provider registry used by the original settings screen."""
import json
import threading
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

BUILTIN_IDS = {"deepseek", "zhipu", "openrouter", "ollama"}
PROTOCOLS = ("openai", "anthropic")
_lock = threading.RLock()


def load_all(root):
    path = Path(root) / "custom_providers.json"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("providers", [])


def get(root, provider_id):
    return next((p for p in load_all(root) if p["id"] == provider_id), None)


def runtime_config(root, provider_id):
    item = get(root, provider_id)
    if not item or not item.get("enabled", True):
        return None
    return {"base_url": item["api_base"], "api_key": item.get("api_key", ""),
            "protocol": item.get("protocol", "openai"),
            "extra_headers": item.get("headers", {}),
            "ctx_window": item.get("ctx_window", 0)}


def public_list(root):
    result = []
    for item in load_all(root):
        row = dict(item)
        row["api_key"] = "••••••" if item.get("api_key") else ""
        row["headers"] = {key: "••••••" for key in item.get("headers", {})}
        result.append(row)
    return result


def _save(root, items):
    path = (Path(root) / "custom_providers.json").resolve()
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def upsert(root, item):
    with _lock:
        items = load_all(root)
        provider_id = item.get("id") or "custom_" + uuid.uuid4().hex[:10]
        previous = next((p for p in items if p["id"] == provider_id), {})
        row = {**previous, **{k: v for k, v in item.items() if v is not None}, "id": provider_id}
        if row["id"] in BUILTIN_IDS:
            raise ValueError("内置模型源 ID 不可覆盖")
        row["api_base"] = str(item.get("api_base") or item.get("base_url") or row.get("api_base") or "").rstrip("/")
        row["base_url"] = row["api_base"]
        if urllib.parse.urlparse(row["api_base"]).scheme not in ("http", "https"):
            raise ValueError("Base URL 必须是 HTTP 或 HTTPS 地址")
        row["name"] = str(row.get("name") or row["id"]).strip()
        row.setdefault("api_key", "")
        row.setdefault("headers", {})
        row.setdefault("models", [])
        if not isinstance(row["models"], list):
            raise ValueError("models 必须是数组")
        row.setdefault("protocol", "openai")
        if row["protocol"] not in PROTOCOLS:
            raise ValueError("不支持的模型协议")
        for old in items:
            if old["id"] != row["id"] and old["name"] == row["name"]:
                return row, False, "模型源名称已存在"
        created = not any(p["id"] == row["id"] for p in items)
        _save(root, [p for p in items if p["id"] != row["id"]] + [row])
        return row, created, None


def remove(root, provider_id):
    with _lock:
        items = load_all(root)
        kept = [p for p in items if p["id"] != provider_id]
        _save(root, kept)
        return len(kept) != len(items)


def probe(base_url, api_key, protocol="openai", headers=None, timeout=15,
          probe_chat=False, model=""):
    base = str(base_url).rstrip("/")
    selected = "openai" if protocol == "auto" else protocol
    request_headers = {"Authorization": "Bearer " + api_key, **(headers or {})}
    if selected == "anthropic":
        request_headers.update({"x-api-key": api_key, "anthropic-version": "2023-06-01"})
    try:
        req = urllib.request.Request(base + "/models", headers=request_headers)
        with urllib.request.urlopen(req, timeout=min(timeout, 30)) as response:
            data = json.loads(response.read())
        return {"ok": True, "base_url": base, "api_base": base, "protocol": selected,
                "models": [{"id": m["id"], "name": m.get("name", m["id"])} for m in data.get("data", [])],
                "chat_probed": False}
    except urllib.error.HTTPError as error:
        return {"ok": False, "error": f"模型列表接口 HTTP {error.code}", "models": []}
    except Exception as error:
        return {"ok": False, "error": f"连接失败：{type(error).__name__}", "models": []}


def query_balance(base_url, api_key, protocol="openai", headers=None, timeout=10, **kwargs):
    if urllib.parse.urlparse(base_url).hostname != "api.deepseek.com":
        return {"ok": False, "error": "此模型源暂未接入余额查询", "tried": []}
    try:
        req = urllib.request.Request("https://api.deepseek.com/user/balance",
                                     headers={"Authorization": "Bearer " + api_key})
        with urllib.request.urlopen(req, timeout=min(timeout, 30)) as response:
            data = json.loads(response.read())
        balances = data.get("balance_infos", [])
        first = next((b for b in balances if str(b.get("currency", "")).upper() in ("CNY", "RMB")),
                     balances[0] if balances else {})
        amount = first.get("total_balance")
        amount = float(amount) if amount is not None else None
        return {"ok": True, "available": data.get("is_available"), "balance_infos": balances,
                "balance": amount, "remaining": amount, "provider": "DeepSeek",
                "currency": first.get("currency", ""), "tried": []}
    except urllib.error.HTTPError as error:
        return {"ok": False, "error": f"余额接口 HTTP {error.code}", "tried": []}
    except Exception as error:
        return {"ok": False, "error": type(error).__name__, "tried": []}
