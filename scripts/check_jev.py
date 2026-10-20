"""One minimal official Jev request. Reads a hidden key; never saves credentials."""
import getpass
import json
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from intelligence.config import DEFAULTS
from intelligence.jev import CRITERIA, parse_choice


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # A credential probe must stay on the official endpoint.


def main():
    key = getpass.getpass("Jev API key (hidden, not saved): ").strip()
    if not key:
        print(json.dumps({"ok": False, "error": "empty_key"}))
        return 2
    cfg = DEFAULTS["jev"]
    body = {"model": cfg["model"], "state": {"request": "Hello, good morning!", "current_role": "general"},
            "questions": {name: {"type": "choice", "instructions": "Choose the best matching category.",
                                   "criteria": values} for name, values in CRITERIA.items()}}
    request = urllib.request.Request("https://api.typesafe.ai/v1/systemone",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "Authorization": "Bearer " + key}, method="POST")
    started = time.monotonic()
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=20) as response:
            status = response.status
            raw = response.read(1000001)
        if len(raw) > 1000000:
            raise ValueError("oversize_response")
        data = json.loads(raw)
        answers = {name: parse_choice(data.get("answers", {}).get(name), values, cfg["min_confidence"], cfg["min_margin"])
                   for name, values in CRITERIA.items()}
        usage = data.get("usage") or {}
        print(json.dumps({"ok": True, "http_status": status, "model": str(data.get("model", ""))[:80],
                          "elapsed_ms": round((time.monotonic()-started)*1000),
                          "answers": answers, "usage": {k: usage[k] for k in ("input_tokens", "output_tokens")
                                                         if type(usage.get(k)) is int}}, ensure_ascii=False))
        return 0
    except urllib.error.HTTPError as error:
        print(json.dumps({"ok": False, "http_status": error.code, "error": "provider_rejected_request"}))
    except Exception as error:
        print(json.dumps({"ok": False, "error": type(error).__name__,
                          "http_status": locals().get("status"), "elapsed_ms": round((time.monotonic()-started)*1000)}))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
