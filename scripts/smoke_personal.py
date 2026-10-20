"""Isolated UI acceptance; --live explicitly enables real model calls.

Copies the application (including local model config) into an owned temporary
directory, then removes it on exit. No fixture profiles enter the user's DB.
"""
import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]


def run(args, sandbox, output):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    base = f"http://127.0.0.1:{port}"
    report = {"isolated": True, "live": args.live, "browser": "Edge", "checks": [], "chat_usage": []}

    def request(path, data=None):
        req = urllib.request.Request(base + path, data=json.dumps(data, ensure_ascii=False).encode() if data is not None else None,
                                     headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req, timeout=500) as response:
            return json.loads(response.read())

    def checked(name):
        report["checks"].append(name)
        print(name, flush=True)
        filename = "personal-live-acceptance.json" if args.live else "personal-ui-acceptance.json"
        (output / filename).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    def chat(tid, text):
        result = request("/api/chat", {"topic_id":tid,"message":text})
        with (output / "personal-chat-transcript.jsonl").open("a", encoding="utf-8") as transcript:
            transcript.write(json.dumps({"user":text,"result":result}, ensure_ascii=False) + "\n")
        assert result.get("response"), result
        report["chat_usage"].append({"usage": result["usage"], "budget":result.get("budget", {})})
        return result["response"]

    def wait_task(task_id):
        deadline = time.monotonic() + 240
        while time.monotonic() < deadline:
            task = request("/api/research/task?id=" + task_id)
            if task["status"] not in ("queued", "running", "cancelling"):
                assert task["status"] in ("done", "partial"), task.get("error")
                assert task["claims"] and not task["stale"], task
                return task
            time.sleep(1)
        raise AssertionError("Research did not complete within 240 seconds")

    log = (output / ("personal-live-server.log" if args.live else "personal-ui-server.log")).open("w", encoding="utf-8")
    process = subprocess.Popen([sys.executable, "-u", "app.py", "--port", str(port)], cwd=sandbox,
                               stdout=log, stderr=subprocess.STDOUT,
                               creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
    try:
        deadline = time.monotonic() + 45
        while time.monotonic() < deadline:
            try:
                request("/api/health")
                break
            except OSError:
                if process.poll() is not None:
                    raise AssertionError("Isolated server exited; inspect personal-server.log")
                time.sleep(.25)
        else:
            raise AssertionError("Server did not become ready")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel="msedge", headless=True)
            context = browser.new_context(viewport={"width":1440,"height":1050})
            page = context.new_page()
            page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.goto(base)
            page.locator("#personal-bar").wait_for()
            page.locator("#btnNew").click()
            page.locator("#agent-start").click()
            page.wait_for_function("!!window.currentTopic?.id")
            tid = page.evaluate("window.currentTopic.id")
            page.locator("#pa-memory-button").click()
            page.locator("#personal-dialog[open]").wait_for()
            page.locator("#pa-memory-key").fill("界面验收偏好")
            page.locator("#pa-memory-content").fill("偏好短句解释")
            page.get_by_role("button", name="保存记忆", exact=True).click()
            page.get_by_text("偏好短句解释", exact=True).wait_for()
            page.locator("[data-pa-edit]").click()
            page.locator("#pa-memory-content").fill("偏好先给结论")
            page.get_by_role("button", name="保存记忆", exact=True).click()
            page.get_by_text("偏好先给结论", exact=True).wait_for()
            page.locator("[data-pa-history]").click()
            page.wait_for_function("document.querySelector('#pa-memory-history').textContent.includes('偏好短句解释')")
            page.locator("[data-pa-forget]").click()
            page.wait_for_function("document.querySelectorAll('[data-pa-forget]').length === 0")
            page.locator("#pa-close").click()
            checked("memory UI: add, correct, history, stop using")

            page.locator("#pa-project-button").click()
            page.locator("#pa-project-title").fill("界面验收项目")
            page.locator("#pa-project-goal").fill("验证跨对话继续任务")
            page.locator("#pa-project-phase").fill("初稿已写完")
            page.locator("#pa-project-next").fill("检查引用")
            page.get_by_role("button", name="保存项目进度").click()
            page.wait_for_function("document.querySelector('#pa-message').textContent.includes('已保存')")
            page.locator("#pa-close").click()
            project = request("/api/personal/state?topic_id=" + tid)["project"]
            page.locator("#btnNew").click()
            page.locator("#agent-start").click()
            page.wait_for_function("window.currentTopic?.id && window.currentTopic.id !== " + json.dumps(tid))
            second_tid = page.evaluate("window.currentTopic.id")
            page.locator("#pa-project-button").click()
            page.locator("#pa-project-select").select_option(project["id"])
            page.locator("#pa-attach").click()
            page.wait_for_function("document.querySelector('#pa-project-next').value === '检查引用'")
            page.locator("#pa-close").click()
            page.locator("#pa-research-button").click()
            page.wait_for_url("**/research?topic_id=*")
            assert page.locator("#conversation-link").is_visible()
            page.locator("#personal-return").click()
            page.wait_for_function("window.currentTopic?.id === " + json.dumps(second_tid))
            checked("project UI: save, attach new chat, research navigation returns to same chat")

            assert page.evaluate("""() => {
                const container = document.createElement('div');
                container.style.cssText = 'width:600px;height:400px';
                document.body.append(container);
                const graph = buildFlowChartX6(container, {
                    nodes:[{id:'a',task:'Plan',status:'done'},{id:'b',task:'Execute',status:'pending'}],
                    edges:[{source:'a',target:'b'}]
                }, false);
                const ok = graph && graph.getNodes().length === 2 && graph.getEdges().length === 1;
                if (graph) graph.dispose();
                container.remove();
                return !!ok && typeof marked.parse === 'function' && typeof DOMPurify.sanitize === 'function';
            }"""), "Local frontend bundles failed to render task graph"
            checked("local Markdown, sanitizer and X6 task graph bundles available")

            if args.live:
                # Send through the real chat UI, including its streaming/polling path.
                page.locator("#btnNew").click()
                page.locator("#agent-start").click()
                page.wait_for_function("window.currentTopic?.id && window.currentTopic.id !== " + json.dumps(second_tid))
                live_tid = page.evaluate("window.currentTopic.id")
                page.locator("#msgInput").fill("请记住，我在这个测试环境中的验收暗号是 KESTREL-731，记忆键叫 acceptance_code，适用于所有对话。再新建一个长期项目，名字叫个人助手验收，目标是验证跨对话协作；当前阶段写成原型已完成，下一步写成补充评测。请实际保存。")
                with page.expect_response(lambda response: response.url.endswith("/api/chat") and response.request.method == "POST", timeout=240000) as pending:
                    page.locator("#btnSend").click()
                response = pending.value.json()
                assert response.get("response"), response
                report["chat_usage"].append({"usage":response["usage"],"budget":response.get("budget", {})})
                live_state = request("/api/personal/state?topic_id=" + live_tid)
                assert any("KESTREL-731" in m["content"] for m in live_state["memories"]), live_state
                assert live_state["project"] and "补充评测" in live_state["project"]["next_step"], live_state
                checked("live chat tools save explicit global memory and project checkpoint")

                new_tid = request("/api/topic/new", {})["id"]
                request("/api/personal/project/attach", {"topic_id":new_tid,"project_id":live_state["project"]["id"]})
                answer = chat(new_tid, "我的验收暗号是什么？这个项目当前做到哪了，下一步要做什么？用三句话回答。")
                assert "KESTREL-731" in answer and "补充评测" in answer, answer
                checked("live new conversation recalls memory and attached project progress")

                answer = chat(new_tid, "请在当前工作区创建 acceptance.md，内容为：个人助手可以继续长期项目。保存后读取文件确认，并告诉我是否一致。")
                candidates = list((sandbox / "data" / "missions" / new_tid).rglob("acceptance.md"))
                assert candidates and "个人助手可以继续长期项目" in candidates[0].read_text(encoding="utf-8"), answer
                checked("live personal agent writes and reads a workspace file")

                source = request("/api/research/sources", {"name":"验收缓存说明.md","content":"本验收方案的缓存有效期为73秒。方案代号是KESTREL-731。"})
                chat(new_tid, "请启动后台研究，只使用资料 ID " + source["id"] + "，核查本验收方案缓存有效期和代号。启动后告诉我已开始即可，先不要反复查询。")
                state = request("/api/personal/state?topic_id=" + new_tid)
                assert state["research"], "No linked task after chat launch"
                task_id = state["research"][0]["id"]
                task = wait_task(task_id)
                assert "73" in task["report"].get("markdown", ""), task["report"]
                checked("live chat launches linked background research with verified report")

                request("/api/research/sources", {"source_id":source["id"],"name":source["name"],"content":"本验收方案的缓存有效期已改为91秒。方案代号仍是KESTREL-731。"})
                assert request("/api/personal/state?topic_id=" + new_tid)["research"][0]["stale"]
                chat(new_tid, "资料刚刚改了。请恢复研究任务 " + task_id + " 重新核查，启动后就可以结束回复。")
                task = wait_task(task_id)
                assert "91" in task["report"].get("markdown", ""), task["report"]
                answer = chat(new_tid, "请读取刚才的研究结果，告诉我缓存现在是多少秒，并说明证据来源和版本。")
                assert "91" in answer, answer
                report["research"] = {"status":task["status"],"stale":task["stale"],"source_versions":task["report"].get("source_versions"),"metrics":task["metrics"]}
                checked("live source edit invalidates report; chat resumes and reads current evidence")
                page.goto(base + "/?topic_id=" + new_tid)
                page.wait_for_function("window.currentTopic?.id === " + json.dumps(new_tid))
                page.locator("[data-pa-task]").wait_for()

            page.screenshot(path=str(output / "personal-desktop.png"), full_page=True)
            page.set_viewport_size({"width":390,"height":844})
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Mobile horizontal overflow"
            page.locator("#pa-memory-button").click()
            page.locator("#personal-dialog[open]").wait_for()
            page.screenshot(path=str(output / "personal-mobile.png"), full_page=True)
            assert not errors, errors
            report["javascript_errors"] = errors
            checked("desktop and mobile layout; no page JavaScript errors")
            browser.close()
    finally:
        if os.name == "nt":
            # Windows venv python can be a launcher with a child interpreter.
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], capture_output=True, check=False)
        else:
            process.terminate()
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)
        log.close()
        for name in ('model_config.json', 'intelligence_config.json', 'custom_providers.json'):
            (sandbox / name).unlink(missing_ok=True)
        # Windows can briefly retain SQLite WAL mappings after the process exits.
        # Retry cleanup only inside this invocation's disposable application copy.
        data_dir = (sandbox / 'data').resolve()
        assert data_dir.is_relative_to(sandbox.resolve())
        for attempt in range(16):
            try:
                if data_dir.exists():
                    shutil.rmtree(data_dir)
                break
            except PermissionError:
                time.sleep(.25)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    output = ROOT / "artifacts" / "local"
    output.mkdir(exist_ok=True, parents=True)
    if args.live:
        (output / "personal-chat-transcript.jsonl").write_text("", encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="lab-assistant-personal-acceptance-") as temp:
        # This path is created and owned by this invocation; only its copy is removed.
        sandbox = Path(temp).resolve() / "app"
        assert sandbox.parent == Path(temp).resolve()
        ignored = [".git", ".venv*", "data", "artifacts", "logs", "models", "node_modules", "__pycache__", "*.pyc"]
        if not args.live:
            ignored += ['model_config.json', 'custom_providers.json', 'intelligence_config.json', 'server_config.json']
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(*ignored))
        run(args, sandbox, output)


if __name__ == "__main__":
    main()
