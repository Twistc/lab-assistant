"""Isolated HTTP/browser races. --live additionally checks bounded DeepSeek routing.

No fixture data is written into the user's databases. Delays use explicit gates,
so assertions exercise the stale-response and parent-busy windows deliberately.
"""
import argparse
import asyncio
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

from playwright.async_api import async_playwright, expect


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = r'''
import json
import threading
import time
from pathlib import Path
Path("data").mkdir(exist_ok=True)
import server
import app
from tools.task_context import get_current_user_text, get_request_id
counts = {}
def stream(config, messages, cancel_event=None, **kwargs):
    rid = get_request_id()
    counts[rid] = counts.get(rid, 0) + 1
    step = counts[rid]
    user = get_current_user_text()
    system = messages[0]["content"]
    start = system.index('{', system.index("【个人助手实时状态】"))
    payload, _ = json.JSONDecoder().raw_decode(system[start:])
    tool, args = None, {}
    if user == "这种记忆要一直记住呀" and step == 1:
        tool, args = "personal_memory", dict(action="put",key="user.name",content="刘小雨",kind="fact",category="profile",evidence="我叫刘小雨")
    elif "AMBIGUOUS" in user and step == 1:
        tool, args = "personal_memory", dict(action="put",key="style",content="我喜欢先讨论再行动",scope="ask",evidence=user)
    elif user == "AUTO_DELEGATE" and step == 1:
        tool, args = "delegate_task", dict(action="offer",target_agent_id="engineer",title="异步工程验证",brief="SLOW_CHILD: 设计一个小型任务队列，给出验证结果")
    elif payload.get("handoff") and "ASK_CHILD" in payload["handoff"]["brief"] and step == 1:
        tool, args = "ask_user", dict(question="请确认工程输出格式",options=["Python", "TypeScript"],timeout_seconds=45)
    if tool:
        yield {"type":"tool_call","tool_name":tool,"tool_call_id":"call-"+str(step),"arguments":args}
        yield {"type":"done","finish_reason":"tool_calls"}
        return
    yield {"type":"thinking_delta","delta":"Thinking for " + payload["agent"]["id"]}
    gate = None
    if payload.get("handoff") and "SLOW_CHILD" in payload["handoff"]["brief"]:
        gate = Path("data/release-child")
    elif user == "MAIN_BUSY":
        gate = Path("data/release-main")
    if gate:
        until = time.monotonic() + 45
        while not gate.exists() and time.monotonic() < until and not (cancel_event and cancel_event.is_set()):
            time.sleep(.05)
    answer = "ANSWER " + (user or ("CHILD " + payload["agent"]["id"]))
    if user == "WHO_AM_I":
        answer += " " + " ".join(m["content"] for m in payload["memories"])
    yield {"type":"text_delta","delta":answer}
    yield {"type":"done","finish_reason":"stop","usage":{"prompt_tokens":80,"completion_tokens":40}}
server.chat_stream_cached = stream
original_reply = server.Handler._chat_json
def gated_reply(self, status, payload):
    if self._chat_delivery and self._chat_delivery[1] == "closing-1":
        Path("data/final-started").touch()
        until = time.monotonic() + 15
        while not Path("data/release-final").exists() and time.monotonic() < until:
            time.sleep(.05)
    return original_reply(self, status, payload)
server.Handler._chat_json = gated_reply
original_create_server = server.create_server
original_post = server.Handler.do_POST
servers = []

def fixture_post(handler):
    if handler.path == '/fixture/stop':
        handler._json(200, {'stopping': True})
        threading.Thread(target=servers[0].shutdown, daemon=True).start()
    else:
        original_post(handler)

server.Handler.do_POST = fixture_post

def create_with_gate(*args, **kwargs):
    httpd = original_create_server(*args, **kwargs)
    servers.append(httpd)
    service = server.Handler.delegations
    run_child = service.run_child
    def gated_child(task):
        if "ADMISSION_RACE" in task["brief"]:
            Path("data/child-ready.json").write_text(json.dumps(task), encoding="utf-8")
            until = time.monotonic() + 15
            while not Path("data/start-child").exists() and time.monotonic() < until:
                time.sleep(.05)
        return run_child(task)
    service.run_child = gated_child
    return httpd
server.create_server = create_with_gate
app.main()
'''


async def run(sandbox, output, live):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0)); port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    report = {"isolated": True, "mode": "live" if live else "fixture", "checks": []}
    def checked(text):
        report["checks"].append(text)
        (output / ("collaboration-live.json" if live else "collaboration-fixture.json")).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(text, flush=True)
    def sync_request(path, data=None):
        req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data, ensure_ascii=False).encode(), headers={"Content-Type":"application/json"})
        try:
            response = opener.open(req, timeout=240)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            payload = json.loads(response.read())
            if response.status >= 400:
                raise AssertionError((response.status, payload))
            return payload
    async def request(path, data=None):
        return await asyncio.to_thread(sync_request, path, data)
    async def until(probe, predicate, seconds=30):
        deadline = time.monotonic() + seconds
        while time.monotonic() < deadline:
            value = await probe()
            if predicate(value): return value
            await asyncio.sleep(.15)
        raise AssertionError("timed out waiting for condition")
    async def chat(tid, message, **kwargs):
        return await request("/api/chat", {"topic_id":tid,"message":message, **kwargs})
    async def new(role="general"):
        return (await request("/api/topic/new", {"agent_id":role}))["id"]
    async def collaboration(tid):
        return await request("/api/personal/collaboration?topic_id=" + tid)
    async def rows(tid):
        return (await request("/api/messages?topic_id=" + tid + "&exclude_thinking=1"))["messages"]
    async def offer(tid, brief, title="工程任务"):
        return await request("/api/personal/delegation/offer", {"topic_id":tid,"target_agent_id":"engineer","title":title,"brief":brief})

    entry = "app.py" if live else "collaboration_fixture.py"
    if not live: (sandbox / entry).write_text(FIXTURE, encoding="utf-8")
    with (output / ("collaboration-live.log" if live else "collaboration-fixture.log")).open("w", encoding="utf-8") as log:
        process = subprocess.Popen([sys.executable, "-u", entry, "--port", str(port)], cwd=sandbox, stdout=log, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        try:
            for _ in range(100):
                try: await request("/api/health"); break
                except OSError: assert process.poll() is None; await asyncio.sleep(.2)
            parent = await new()
            if live:
                reply = await chat(parent, "我叫林沐。")
                state = await request("/api/personal/state?topic_id=" + parent)
                assert any(m["scope"] == "global" and "林沐" in m["content"] for m in state["memories"]), reply
                other = await new("researcher")
                recalled = await chat(other, "我叫什么名字？请依据你能读取的记忆回答。")
                assert "林沐" in recalled["response"], recalled
                checked("Real DeepSeek saves shared profile and another role recalls it")
                proposed = await chat(parent, "请让工程搭档用150字比较 Python queue.Queue 与 asyncio.Queue 的适用场景，只需直接回复文字，禁止读写文件或调用其他工具。先调用 delegate_task 的 offer 展示选择卡，交接说明保留上述限制。")
                data = await collaboration(parent)
                task = next((t for t in data["tasks"] if t["state"] == "offered"), None)
                assert task, proposed
                await request("/api/personal/delegation/decide", {"topic_id":parent,"id":task["id"],"choice":"delegate"})
                free = await chat(parent, "等待伙伴期间，请简单解释 Python 元组与列表的一个区别，三句话以内。")
                assert free.get("response")
                completed = await until(lambda: collaboration(parent), lambda d: any(t["id"] == task["id"] and t["delivered_message_id"] for t in d["tasks"]), 240)
                job = next(t for t in completed["tasks"] if t["id"] == task["id"])
                assert job["state"] == "succeeded", job
                assert len([m for m in await rows(parent) if m.get("args", {}).get("delegation_id") == task["id"]]) == 1
                checked("Real DeepSeek proposes delegation; child executes while main answers; one result returns")
                return

            # Real tool invocation against trusted prior user-message rows.
            await chat(parent, "我叫刘小雨")
            await chat(parent, "这种记忆要一直记住呀")
            other = await new("researcher")
            assert "刘小雨" in (await chat(other, "WHO_AM_I"))["response"]
            checked("Cross-turn confirmation saves public memory; other role sees it")

            async with async_playwright() as playwright:
                browser = await playwright.chromium.launch(channel="msedge", headless=True)
                page = await browser.new_page(viewport={"width":1440,"height":1080})
                await page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                async def view(tid):
                    await page.goto(base + "/?topic_id=" + tid)
                    await page.wait_for_function("tid => window.currentTopic?.id === tid", arg=tid)
                await view(parent)
                await chat(parent, "AMBIGUOUS 我喜欢先讨论再行动")
                await page.locator('[data-memory="global"]').wait_for()
                await page.reload()
                await page.locator('[data-memory="global"]').click()
                await until(lambda: collaboration(parent), lambda d: not d["memory_choices"])
                assert any(m["key"] == "style" and m["scope"] == "global" for m in (await request("/api/personal/state?topic_id=" + other))["memories"])
                checked("Uncertain memory card survives reload and selected public scope takes effect")

                await chat(parent, "AUTO_DELEGATE")
                await page.locator('[data-choice="delegate"]').wait_for()
                await page.locator('[data-choice="delegate"]').click()
                jobs = await until(lambda: collaboration(parent), lambda d: any(t["state"] == "running" for t in d["tasks"]))
                task = jobs["tasks"][0]
                assert await page.evaluate("window.currentTopic.id") == parent
                assert (await request("/api/topics"))["active"] == parent
                assert (await chat(parent, "FREE_MAIN"))["response"] == "ANSWER FREE_MAIN"
                main = asyncio.create_task(chat(parent, "MAIN_BUSY"))
                await until(lambda: request("/api/working?topic_id=" + parent), lambda d: d["status"] != "idle")
                (sandbox / "data/release-child").touch()
                await until(lambda: collaboration(parent), lambda d: d["tasks"][0]["state"] == "succeeded")
                assert not [m for m in await rows(parent) if m.get("args", {}).get("delegation_id") == task["id"]]
                (sandbox / "data/release-main").touch()
                await main
                await until(lambda: collaboration(parent), lambda d: bool(d["tasks"][0]["delivered_message_id"]))
                parent_rows = await rows(parent)
                assert parent_rows[-1]["args"]["event"] == "delegation_result"
                assert "MAIN_BUSY" in parent_rows[-2]["text"]
                await expect(page.locator('.row.ai:not(.proc) .bubble').filter(has_text="ANSWER MAIN_BUSY")).to_have_count(1, timeout=15000)
                await expect(page.locator('.row.ai:not(.proc) .bubble').filter(has_text="ANSWER CHILD engineer")).to_have_count(1)
                await page.locator('[data-open="' + task["child_topic_id"] + '"]').click()
                await page.wait_for_function("tid => window.currentTopic?.id === tid", arg=task["child_topic_id"])
                checked("Main remains free; child result waits for active main turn; child link opens correct conversation")

                await view(parent)
                question_task = await offer(parent, "ASK_CHILD: 请确认输出格式后给出一个例子", "提问转交")
                await request("/api/personal/delegation/decide", {"topic_id":parent,"id":question_task["id"],"choice":"delegate"})
                await page.locator('[data-answer="Python"]').click(timeout=15000)
                await until(lambda: collaboration(parent), lambda d: any(t["id"] == question_task["id"] and t["state"] == "succeeded" for t in d["tasks"]))
                checked("Child question can be answered in its originating main conversation")
                await page.reload()
                await expect(page.locator('.row.ai:not(.proc) .bubble').filter(has_text="ANSWER CHILD engineer")).to_have_count(2, timeout=15000)
                checked("Consecutive main replies and partner reports stay visible after reload, outside process bubbles")

                local_task = await offer(parent, "给出一个简单的工程建议", "留在主对话")
                await page.locator('[data-id="' + local_task["id"] + '"] [data-choice="here"]').click()
                await until(lambda: rows(parent), lambda rr: any(m.get("args", {}).get("request_id") == "local:" + local_task["id"] and m["role"] == "ai" for m in rr))
                await page.locator('[data-id="' + local_task["id"] + '"] [data-local]').click()
                await asyncio.sleep(.5)
                assert len([m for m in await rows(parent) if m.get("args", {}).get("request_id") == "local:" + local_task["id"] and m["role"] == "user"]) == 1
                checked("Continue-here button executes in main topic and replay does not repeat the turn")

                # Gate fetch AFTER the server response, BEFORE the JS callback resumes.
                async def gate(match, count=1):
                    await page.evaluate("""([match, count]) => {
                      const original = window.fetch;
                      window.testGate = {hit:false};
                      window.fetch = async function(url, options) {
                        const caller = new Error().stack;
                        const response = await original(url, options);
                        if(String(url).includes(match) && (match !== '/api/topics' || caller.includes('_doSendInner')) && --count === 0) {
                          window.testGate.hit=true;
                          await new Promise(resolve => { window.testGate.release=resolve; });
                        }
                        return response;
                      };
                    }""", [match, count])
                async def switch_to(tid):
                    await page.evaluate("tid => { window.switchTopic(tid); }", tid)
                    await page.wait_for_function("tid => currentTopic?.id === tid && !window._switching", arg=tid)
                async def release_gate():
                    await page.evaluate("window.testGate.release()")
                    await asyncio.sleep(.7)
                late_a, late_b = await new(), await new("everyday")
                await chat(late_b, "B_ONLY")
                await view(late_a)
                await gate("/api/chat")
                await page.locator("#msgInput").fill("OLD_POST")
                await page.locator("#btnSend").click()
                await page.wait_for_function("window.testGate.hit")
                await switch_to(late_b)
                await release_gate()
                assert await page.evaluate("currentTopic.id") == late_b
                assert "OLD_POST" not in await page.locator("#chatBox").inner_text()
                checked("Late chat POST response cannot leak previous reply into a switched conversation")

                await view(late_a)
                # _doSendInner first awaits loadTopics, then its final /api/topics fetch.
                await gate("/api/topics", 2)
                await page.locator("#msgInput").fill("OLD_FINAL")
                await page.locator("#btnSend").click()
                await page.wait_for_function("window.testGate.hit")
                await switch_to(late_b)
                await release_gate()
                assert await page.evaluate("currentTopic.id") == late_b
                assert "OLD_FINAL" not in await page.locator("#chatBox").inner_text()
                checked("Delayed final topic refresh cannot reset the selected topic to the old one")

                await view(late_a)
                (sandbox / "data/release-main").unlink()
                await gate("/api/working?topic_id=" + late_a)
                await page.locator("#msgInput").fill("MAIN_BUSY")
                await page.locator("#btnSend").click()
                await page.wait_for_function("window.testGate.hit")
                await switch_to(late_b)
                await release_gate()
                assert await page.evaluate("currentTopic.id") == late_b
                await expect(page.locator(".proc-live")).to_have_count(0)
                (sandbox / "data/release-main").touch()
                await until(lambda: request("/api/working?topic_id=" + late_a), lambda d: d["status"] == "idle")
                checked("Delayed working-state poll cannot create a ghost reply or process bubble in another topic")

                first = asyncio.create_task(chat(late_a, "CLOSING_FIRST", request_id="closing-1"))
                for _ in range(100):
                    if (sandbox / "data/final-started").exists(): break
                    await asyncio.sleep(.05)
                assert (sandbox / "data/final-started").exists()
                second = asyncio.create_task(chat(late_a, "CLOSING_SECOND", request_id="closing-2"))
                await asyncio.sleep(.25)
                assert not second.done(), "New turn must wait for finalization, not become a lost interjection"
                (sandbox / "data/release-final").touch()
                first_result, second_result = await asyncio.gather(first, second)
                assert first_result["response"] == "ANSWER CLOSING_FIRST"
                assert second_result["response"] == "ANSWER CLOSING_SECOND"
                checked("A new message arriving during final reply commit gets its own subsequent answer")

                # User enters the child before its worker has acquired the first turn.
                (sandbox / "data/release-main").unlink()
                admission = await offer(parent, "ADMISSION_RACE: 给出简短工程建议", "子对话准入验证")
                await request("/api/personal/delegation/decide", {"topic_id":parent,"id":admission["id"],"choice":"delegate"})
                for _ in range(100):
                    if (sandbox / "data/child-ready.json").exists(): break
                    await asyncio.sleep(.05)
                child_info = json.loads((sandbox / "data/child-ready.json").read_text(encoding="utf-8"))
                child_user = asyncio.create_task(chat(child_info["child_topic_id"], "MAIN_BUSY"))
                await until(lambda: request("/api/working?topic_id=" + child_info["child_topic_id"]), lambda d: d["status"] != "idle")
                (sandbox / "data/start-child").touch()
                await asyncio.sleep(.25)
                (sandbox / "data/release-main").touch()
                assert (await child_user)["response"] == "ANSWER MAIN_BUSY"
                await until(lambda: collaboration(parent), lambda d: any(t["id"] == admission["id"] and t["state"] == "succeeded" for t in d["tasks"]))
                checked("Background initial turn waits behind a simultaneous child user turn instead of being lost as an interjection")

                # Cancellation while a child is already executing.
                (sandbox / "data/release-child").unlink()
                cancelled = await offer(parent, "SLOW_CHILD: 等待取消", "取消验证")
                await request("/api/personal/delegation/decide", {"topic_id":parent,"id":cancelled["id"],"choice":"delegate"})
                await until(lambda: collaboration(parent), lambda d: any(t["id"] == cancelled["id"] and t["state"] == "running" for t in d["tasks"]))
                await request("/api/personal/delegation/cancel", {"topic_id":parent,"id":cancelled["id"]})
                await until(lambda: collaboration(parent), lambda d: any(t["id"] == cancelled["id"] and t["state"] == "cancelled" for t in d["tasks"]))
                checked("Cancelling an executing child ends the child without cancelling main chat")
                await view(parent)
                await page.locator("#collaboration-panel .co-card").first.wait_for()
                await page.screenshot(path=str(output / "collaboration-desktop.png"), full_page=True)
                await page.set_viewport_size({"width":390,"height":844})
                assert await page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
                await page.screenshot(path=str(output / "collaboration-mobile.png"), full_page=True)
                assert not errors, errors
                checked("Desktop/mobile collaboration UI has no page errors or horizontal overflow")
                await browser.close()
        finally:
            if process.poll() is None and not live:
                try:
                    await request('/fixture/stop', {})
                    process.wait(timeout=8)
                except (OSError, subprocess.TimeoutExpired):
                    pass
            if process.poll() is None:
                if os.name == "nt":
                    subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                        capture_output=True, check=False, creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    process.terminate()
                process.wait(timeout=15)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    output = ROOT / "artifacts/local"
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lab-assistant-collaboration-") as temp:
        sandbox = Path(temp) / "app"
        ignored = [".git", ".venv*", "data", "artifacts", "logs", "models", "node_modules", "__pycache__", "*.pyc"]
        if not args.live:
            ignored.extend(["model_config.json", "custom_providers.json", "intelligence_config.json"])
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(*ignored))
        asyncio.run(run(sandbox, output, args.live))


if __name__ == "__main__":
    main()
