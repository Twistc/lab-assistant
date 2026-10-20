"""Exercise the real workbench in Edge; --live also creates a real model task."""
import argparse
import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:9890")
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    output = ROOT / "artifacts" / "local"
    output.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 1050}, accept_downloads=True)
        page = context.new_page()
        page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(args.url + "/research")
        page.wait_for_function("document.querySelector('#model-status').textContent !== '正在连接…'")
        page.locator("#demo-button").click()
        page.wait_for_function("document.querySelectorAll('[data-source]').length >= 2")
        page.locator("[data-memory]").first.click()
        page.locator("#inspect-dialog[open]").wait_for()
        page.locator("#inspect-dialog [data-evidence]").last.click()
        page.locator("#inspect-body .original-text").wait_for()
        page.locator("#inspect-dialog [data-close]").click()
        page.locator("#settings-button").click()
        assert page.locator('input[name="api_key"]').input_value() == ""
        assert page.locator("#setting-model").input_value() == "deepseek-v4-pro"
        page.locator("#settings-dialog [data-close]").click()
        if args.live:
            page.locator("#run-button").click()
            page.locator("#workspace:not([hidden])").wait_for()
            task_id = page.evaluate("localStorage.getItem('lab-assistant-current-task')")
            # Reload while executing; execution must survive this disconnect.
            page.reload()
            page.locator("#workspace:not([hidden])").wait_for()
            deadline = time.monotonic() + 180
            while time.monotonic() < deadline:
                response = context.request.get(args.url + "/api/research/task?id=" + task_id)
                task = response.json()
                if task["status"] not in ("queued", "running", "cancelling"):
                    break
                page.wait_for_timeout(1000)
            else:
                raise AssertionError("Live research did not finish in 180 seconds")
            page.locator("#refresh-button").click()
            page.locator(".citation").first.wait_for()
            assert task["status"] in ("done", "partial"), task["error"]
            assert task["claims"], "No claims returned"
            page.locator(".citation summary").first.click()
            page.locator(".citation button").first.click()
            page.locator("#inspect-body .original-text").wait_for()
            page.locator("#inspect-dialog [data-close]").click()
            with page.expect_download() as download:
                page.locator("#export-button").click()
            download.value.save_as(output / "browser-report.md")
            page.locator(".trace-card > summary").click()
            if page.locator("[data-output]").count():
                page.locator("[data-output]").first.click()
                page.locator("#inspect-body .original-text").wait_for()
                page.locator("#inspect-dialog [data-close]").click()
            (output / "browser-result.json").write_text(json.dumps(task, ensure_ascii=False, indent=2), encoding="utf-8")
        page.evaluate("window.scrollTo(0, 0)")
        page.screenshot(path=str(output / "workbench-desktop.png"), full_page=True)
        page.set_viewport_size({"width": 390, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "Mobile horizontal overflow"
        page.screenshot(path=str(output / "workbench-mobile.png"), full_page=True)
        assert context.request.get(args.url + "/chat").status == 200
        assert not errors, errors
        print(json.dumps({"browser": "Edge", "live": args.live, "javascript_errors": errors,
                          "desktop_and_mobile": True, "original_chat_http": 200}, ensure_ascii=False))
        browser.close()


if __name__ == "__main__":
    main()
