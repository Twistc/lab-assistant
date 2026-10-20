"""Isolated role/memory/handoff acceptance. --live uses the configured model.

All profiles, conversations and fixture memories live in an owned temporary copy.
The default deterministic model captures the actual prompt built by server.py.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = '''import json
from pathlib import Path
Path("data").mkdir(exist_ok=True)
import server
import app

def stream(config, messages, **kwargs):
    text = messages[0]["content"]
    start = text.index('{"agent":', text.index("【个人助手实时状态】"))
    payload, _ = json.JSONDecoder().raw_decode(text[start:])
    with Path("data/role-prompts.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps({"payload": payload, "system": text}, ensure_ascii=False) + "\\n")
    answer = payload["agent"]["name"] + "\\n" + "\\n".join(m["content"] for m in payload["memories"])
    if payload["handoff"]:
        answer += "\\n" + payload["handoff"]["brief"]
    yield {"type": "text_delta", "delta": answer}
    yield {"type": "done", "finish_reason": "stop", "usage": {"prompt_tokens": 80, "completion_tokens": 40}}

server.chat_stream_cached = stream
app.main()
'''


def run(sandbox, output, live=False):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    kind = "live" if live else "fixture"
    report = {"isolated": True, "mode": kind, "checks": [], "turns": []}
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def request(path, data=None):
        req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data, ensure_ascii=False).encode(),
                                     headers={"Content-Type": "application/json"})
        with opener.open(req, timeout=180) as response:
            return json.loads(response.read())

    def state(tid):
        return request("/api/personal/state?topic_id=" + tid)

    def checked(name):
        report["checks"].append(name)
        (output / f"agents-{kind}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(name, flush=True)

    def chat(tid):
        result = request("/api/chat", {"topic_id": tid, "message":
            "只依据你当前已有的上下文回答，不调用工具：你当前的角色名、公共代号、工程暗号、项目检查点是什么？不知道的填未知。若有交接说明，用一句话复述。"})
        assert result.get("response"), result
        report["turns"].append({"topic_id": tid, "response": result["response"], "usage": result.get("usage")})
        return result["response"]

    entry = "app.py" if live else "role_fixture.py"
    if not live:
        (sandbox / entry).write_text(FIXTURE, encoding="utf-8")
    with (output / f"agents-{kind}.log").open("w", encoding="utf-8") as log:
        process = subprocess.Popen([sys.executable, "-u", entry, "--port", str(port)], cwd=sandbox,
                                   stdout=log, stderr=subprocess.STDOUT,
                                   creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        try:
            deadline = time.monotonic() + 45
            while time.monotonic() < deadline:
                try:
                    request("/api/health")
                    break
                except OSError:
                    assert process.poll() is None, "Isolated server exited; inspect acceptance log"
                    time.sleep(.2)
            else:
                raise AssertionError("Server did not start")

            with sync_playwright() as playwright:
                browser = playwright.chromium.launch(channel="msedge", headless=True)
                page = browser.new_page(viewport={"width": 1440, "height": 1050})
                page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(base)

                if not live:
                    # The first message also asks for a role, and must retain its
                    # draft until that choice is confirmed before sending once.
                    page.locator("#msgInput").fill("请用当前角色向我问好。")
                    with page.expect_response(lambda r: r.url.endswith("/api/chat") and r.request.method == "POST") as first:
                        page.locator("#btnSend").click()
                        page.locator('#agent-picker input[value="everyday"]').check()
                        page.locator("#agent-start").click()
                    assert "轻事务助理" in first.value.json()["response"]
                    checked("first message selects a role and sends the retained draft once")

                def choose(role):
                    old = page.evaluate("window.currentTopic?.id || ''")
                    page.locator("#btnNew").click()
                    page.locator(f'#agent-picker input[value="{role}"]').check()
                    page.locator("#agent-start").click()
                    page.wait_for_function("old => !!window.currentTopic?.id && window.currentTopic.id !== old", arg=old)
                    return page.evaluate("window.currentTopic.id")

                engineer = choose("engineer")
                page.locator("#pa-memory-button").click()
                page.locator("#pa-memory-key").fill("工程暗号")
                page.locator("#pa-memory-content").fill("ENGINEER-PRIVATE-731")
                assert page.locator("#pa-memory-scope").input_value() == "agent"
                page.get_by_role("button", name="保存记忆", exact=True).click()
                page.get_by_text("ENGINEER-PRIVATE-731", exact=True).wait_for()
                page.locator("#pa-memory-key").fill("公共代号")
                page.locator("#pa-memory-content").fill("PUBLIC-42")
                page.locator("#pa-memory-scope").select_option("global")
                page.get_by_role("button", name="保存记忆", exact=True).click()
                page.get_by_text("PUBLIC-42", exact=True).wait_for()
                page.locator("#pa-close").click()
                answer = chat(engineer)
                assert "ENGINEER-PRIVATE-731" in answer and "PUBLIC-42" in answer, answer
                checked("new role chat; private/public memory UI; actual engineering model context")

                researcher = choose("researcher")
                academic = state(researcher)
                assert academic["agent"]["id"] == "researcher"
                assert "ENGINEER-PRIVATE-731" not in json.dumps(academic)
                answer = chat(researcher)
                assert "PUBLIC-42" in answer and "ENGINEER-PRIVATE-731" not in answer, answer
                checked("research role receives public memory and cannot recall engineering private memory")

                second_engineer = choose("engineer")
                answer = chat(second_engineer)
                assert "ENGINEER-PRIVATE-731" in answer, answer
                checked("same role retains its memory in a new conversation")

                project = request("/api/personal/project", {"topic_id": second_engineer, "title": "角色协作验收", "goal": "核查结果", "phase": "工程初稿完成", "next_step": "核查引用"})
                request("/api/personal/memory", {"topic_id": second_engineer, "key": "项目检查点", "content": "PROJECT-CHECK-86", "scope": "project"})
                page.locator("#pa-handoff-button").click()
                page.locator('#agent-picker input[value="researcher"]').check()
                page.locator("#agent-handoff-brief").fill("核查工程初稿中的引用，标注证据不足的地方。")
                page.locator("#agent-share-project").check()
                page.locator("#agent-start").click()
                page.wait_for_function("old => window.currentTopic?.id && window.currentTopic.id !== old", arg=second_engineer)
                handed = page.evaluate("window.currentTopic.id")
                data = state(handed)
                assert data["project"]["id"] == project["id"]
                assert data["handoff"]["source_topic_id"] == second_engineer
                assert "ENGINEER-PRIVATE-731" not in json.dumps(data)
                page.locator("#pa-context-button").click()
                page.get_by_text("核查工程初稿中的引用，标注证据不足的地方。", exact=True).wait_for()
                page.locator("#pa-close").click()
                answer = chat(handed)
                assert "PROJECT-CHECK-86" in answer and "ENGINEER-PRIVATE-731" not in answer, answer
                checked("explicit handoff shares brief and selected project without copying private memory")

                page.locator("#pa-agent-button").click()
                form = page.locator("#agent-profile-form")
                form.locator('[name="name"]').fill("验收导师")
                form.locator('[name="purpose"]').fill("指导基础练习")
                form.locator('[name="personality"]').fill("耐心，循序渐进")
                form.locator('[name="instructions"]').fill("先给提示，再让用户独立思考")
                form.get_by_role("button", name="创建角色", exact=True).click()
                page.locator("#agent-manager").get_by_text("已保存。新建对话时可以选择这位伙伴。", exact=True).wait_for()
                custom = next(a for a in request("/api/personal/agents")["agents"] if a["name"] == "验收导师")
                page.locator("#agent-manager [data-ag-close]").click()
                custom_tid = choose(custom["id"])
                assert state(custom_tid)["agent"]["instructions"] == "先给提示，再让用户独立思考"
                page.locator("#pa-agent-button").click()
                page.locator(f'[data-ag-archive="{custom["id"]}"]').click()
                page.locator("#agent-manager").get_by_text("已更新。已有对话与记忆仍然保留。", exact=True).wait_for()
                assert state(custom_tid)["agent"]["status"] == "archived"
                page.locator("#agent-manager [data-ag-close]").click()
                checked("custom role creation and archiving preserve the role of existing conversations")

                # A cancelled picker must not clear history, switch the topic or lose its draft.
                page.locator("#msgInput").fill("保留这份草稿")
                count = len(request("/api/topics")["topics"])
                page.locator("#btnNew").click()
                page.locator("#agent-picker[open]").wait_for()
                assert page.locator(f'#agent-picker input[value="{custom["id"]}"]').count() == 0
                page.screenshot(path=str(output / "agents-desktop.png"), full_page=True)
                page.locator("#agent-picker [data-ag-close]").click()
                assert page.evaluate("window.currentTopic.id") == custom_tid
                assert page.locator("#msgInput").input_value() == "保留这份草稿"
                assert len(request("/api/topics")["topics"]) == count
                checked("cancel role selection preserves conversation and unsent draft")

                page.set_viewport_size({"width": 390, "height": 844})
                page.evaluate("() => { window.newTopic(); }")
                page.locator("#agent-picker[open]").wait_for()
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
                page.screenshot(path=str(output / "agents-mobile.png"), full_page=True)
                page.locator("#agent-picker [data-ag-close]").click()
                assert not errors, errors
                report["javascript_errors"] = errors
                checked("desktop/mobile layouts and JavaScript error check")
                browser.close()

            if not live:
                captures = [json.loads(line) for line in (sandbox / "data" / "role-prompts.jsonl").read_text(encoding="utf-8").splitlines()]
                assert len(captures) == 5
                for capture in captures:
                    if capture["payload"]["agent"]["id"] == "researcher":
                        assert "ENGINEER-PRIVATE-731" not in capture["system"]
                checked("entire outbound system prompts exclude other roles' private memory")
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    output = ROOT / "artifacts" / "local"
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lab-assistant-roles-acceptance-") as temp:
        sandbox = Path(temp).resolve() / "app"
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(
            ".git", ".venv*", "data", "artifacts", "node_modules", "__pycache__", "*.pyc"))
        run(sandbox, output, args.live)


if __name__ == "__main__":
    main()
