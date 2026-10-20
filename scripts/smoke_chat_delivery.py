"""Isolated regression for repeated greetings and delivery retries.

Uses an identical deterministic model reply by default. --live uses the locally
configured model for four greetings; no fixture conversations enter the user DB.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

from playwright.sync_api import sync_playwright, expect


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = '''import time
from pathlib import Path
Path("data").mkdir(exist_ok=True)
import server
import app

def stream(*args, **kwargs):
    with Path("data/fixture-calls.txt").open("a", encoding="utf-8") as log:
        log.write("call\\n")
    yield {"type": "thinking_delta", "delta": "Checking the greeting."}
    time.sleep(0.8)
    yield {"type": "text_delta", "delta": "你好！我在这里，每次收到你的问候都会正常回复。今天有什么想聊的？"}
    yield {"type": "done", "finish_reason": "stop", "usage": {"prompt_tokens": 20, "completion_tokens": 30}}

server.chat_stream_cached = stream
app.main()
'''


def run(args, sandbox, output):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    kind = "live" if args.live else "fixture"
    report = {"isolated": True, "model_mode": kind, "checks": [], "turns": []}
    report_path = output / f"chat_delivery_{kind}.json"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def checked(name):
        report["checks"].append(name)
        report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(name, flush=True)

    def request(path, data=None):
        body = None if data is None else json.dumps(data, ensure_ascii=False).encode()
        req = urllib.request.Request(base + path, data=body, headers={"Content-Type": "application/json"})
        try:
            response = opener.open(req, timeout=240)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            return response.status, json.loads(response.read())

    def rows(tid):
        code, payload = request("/api/messages?exclude_thinking=1&topic_id=" + tid)
        assert code == 200, payload
        return payload["messages"]

    def calls():
        path = sandbox / "data" / "fixture-calls.txt"
        return len(path.read_text(encoding="utf-8").splitlines()) if path.exists() else 0

    entry = "app.py"
    if not args.live:
        entry = "delivery_fixture.py"
        (sandbox / entry).write_text(FIXTURE, encoding="utf-8")
    with (ROOT / "artifacts" / "local" / f"chat-delivery-{kind}.log").open("w", encoding="utf-8") as log:
        process = subprocess.Popen([sys.executable, "-u", entry, "--port", str(port)], cwd=sandbox,
                                   stdout=log, stderr=subprocess.STDOUT,
                                   creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        try:
            deadline = time.monotonic() + 45
            while time.monotonic() < deadline:
                try:
                    assert request("/api/health")[0] == 200
                    break
                except OSError:
                    assert process.poll() is None, "Isolated server exited; inspect local log"
                    time.sleep(.2)
            else:
                raise AssertionError("Isolated server did not become ready")

            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(channel="msedge", headless=True)
                context = browser.new_context(viewport={"width": 1440, "height": 1050})
                page = context.new_page()
                page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base)
                page.locator("#btnNew").click()
                page.locator("#agent-start").click()
                page.wait_for_function("!!window.currentTopic?.id")
                tid = page.evaluate("window.currentTopic.id")

                def assert_visible(count):
                    page.wait_for_function("tid => !_sendingTopics[tid]", arg=tid, timeout=240000)
                    expect(page.locator(".row.you .bubble")).to_have_count(count)
                    expect(page.locator(".row.ai:not(.proc) .bubble")).to_have_count(count)

                for turn in range(4):
                    page.locator("#msgInput").fill("你好")
                    with page.expect_response(lambda r: r.url.endswith("/api/chat") and r.request.method == "POST", timeout=240000) as pending:
                        page.locator("#btnSend").click()
                    response = pending.value.json()
                    assert response.get("response") and response.get("assistant_message_id"), response
                    report["turns"].append({key: response.get(key) for key in (
                        "request_id", "user_message_id", "assistant_message_id", "response", "usage", "budget")})
                    assert_visible(turn + 1)
                assert len({turn["request_id"] for turn in report["turns"]}) == 4
                if not args.live:
                    assert len({turn["response"] for turn in report["turns"]}) == 1
                checked("Four consecutive identical greetings each display a separate reply")

                # The old history mapper also removed identical replies across turns.
                page.goto(base + "/?topic_id=" + tid)
                page.wait_for_function("tid => window.currentTopic?.id === tid", arg=tid)
                assert_visible(4)
                page.locator("#btnNew").click()
                page.locator("#agent-start").click()
                page.wait_for_function("tid => window.currentTopic?.id !== tid", arg=tid)
                page.goto(base + "/?topic_id=" + tid)
                page.wait_for_function("tid => window.currentTopic?.id === tid", arg=tid)
                assert_visible(4)
                checked("Refresh and switching conversations preserve all four turns")

                first = report["turns"][0]
                payload = {"topic_id": tid, "message": "你好", "request_id": first["request_id"], "attachments": []}
                before, before_calls = rows(tid), calls()
                status, replay = request("/api/chat", payload)
                assert status == 200 and replay["replayed"]
                assert replay["assistant_message_id"] == first["assistant_message_id"]
                assert replay["response"] == first["response"]
                assert rows(tid) == before and calls() == before_calls
                status, conflict = request("/api/chat", {**payload, "message": "changed"})
                assert status == 409 and conflict.get("error")
                assert rows(tid) == before and calls() == before_calls
                checked("Retry replays the original reply; changed payload is rejected without another execution")

                if not args.live:
                    dropped = {}

                    def lose_completed_response(route):
                        upstream = route.fetch(timeout=240000)
                        dropped.update(upstream.json())
                        context.set_offline(True)
                        route.abort("connectionreset")

                    # Server completes, but the browser loses the response bytes.
                    page.route("**/api/chat", lose_completed_response, times=1)
                    page.locator("#msgInput").fill("你好")
                    page.locator("#btnSend").click()
                    try:
                        page.locator(".resend-link").wait_for()
                    except Exception:
                        print(page.evaluate("JSON.stringify({messages, sending:_sendingTopics})"), flush=True)
                        raise
                    context.set_offline(False)
                    before_calls = calls()
                    with page.expect_response(lambda r: r.url.endswith("/api/chat") and r.request.method == "POST") as pending:
                        page.locator(".resend-link").click()
                    recovered = pending.value.json()
                    assert recovered["replayed"] and recovered["request_id"] == dropped["request_id"]
                    assert recovered["assistant_message_id"] == dropped["assistant_message_id"]
                    assert_visible(5)
                    assert calls() == before_calls and len(rows(tid)) == 10
                    checked("Lost response plus UI retry restores one turn without repeating the model call")

                    status, external = request("/api/chat", {"topic_id": tid, "message": "你好", "request_id": "other-client"})
                    assert status == 200 and external.get("response")
                    expect(page.locator(".row.ai:not(.proc) .bubble")).to_have_count(6, timeout=15000)
                    assert_visible(6)
                    checked("Background sync displays a new identical reply sent by another client")

                    legacy_tid = request("/api/topic/new", {})[1]["id"]
                    for _ in range(2):
                        status, response = request("/api/chat", {"topic_id": legacy_tid, "message": "你好"})
                        assert status == 200 and response.get("response")
                    assert len(rows(legacy_tid)) == 4
                    checked("Legacy clients without request IDs can repeat the same text")

                    active_tid = request("/api/topic/new", {})[1]["id"]
                    active_payload = {"topic_id": active_tid, "message": "你好", "request_id": "pending-first"}
                    with ThreadPoolExecutor(max_workers=1) as pool:
                        running = pool.submit(request, "/api/chat", active_payload)
                        deadline = time.monotonic() + 10
                        while time.monotonic() < deadline:
                            if request("/api/working?topic_id=" + active_tid)[1].get("status") != "idle":
                                break
                            time.sleep(.05)
                        status, waiting = request("/api/chat", active_payload)
                        assert status == 202 and waiting["status"] == "processing"
                        status, injected = request("/api/chat", {**active_payload, "request_id": "pending-second"})
                        assert status == 200 and injected["status"] == "injected"
                        assert running.result(timeout=30)[0] == 200
                    assert len([row for row in rows(active_tid) if row["role"] == "user"]) == 2
                    checked("In-flight retry is not duplicated; a new equal-text interjection is saved")

                assert not errors, errors
                report["javascript_errors"] = errors
                page.screenshot(path=str(ROOT / "artifacts" / "local" / f"chat-delivery-{kind}.png"), full_page=True)
                checked("No browser JavaScript errors")
                browser.close()
        finally:
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], capture_output=True, check=False)
            else:
                process.terminate()
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=10)
            # Windows can release the terminated SQLite WAL mappings slightly late.
            data_dir = (sandbox / 'data').resolve()
            assert data_dir.is_relative_to(sandbox.resolve())
            for attempt in range(12):
                try:
                    if data_dir.exists(): shutil.rmtree(data_dir)
                    break
                except PermissionError:
                    time.sleep(.25)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Use the configured model for four greetings")
    args = parser.parse_args()
    output = ROOT / "artifacts" / "eval"
    output.mkdir(exist_ok=True, parents=True)
    (ROOT / "artifacts" / "local").mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(prefix="lab-assistant-chat-delivery-") as temp:
        sandbox = Path(temp).resolve() / "app"
        ignored = [".git", ".venv*", "data", "artifacts", "logs", "models", "node_modules", "__pycache__", "*.pyc"]
        if not args.live:
            ignored.extend(["model_config.json", "intelligence_config.json"])
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(*ignored))
        run(args, sandbox, output)


if __name__ == "__main__":
    main()
