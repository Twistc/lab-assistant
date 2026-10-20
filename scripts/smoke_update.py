"""Verify source editing, stale evidence and resume on the last browser demo."""
import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def main():
    local = ROOT / "artifacts" / "local"
    original = json.loads((local / "browser-result.json").read_text(encoding="utf-8"))
    task_id = original["id"]
    base = "http://127.0.0.1:9890"
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1', 'done')")
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(base + "/research")
        page.locator(f'[data-task="{task_id}"]').click()
        page.locator("#task-status").filter(has_text="已完成").wait_for()
        page.locator(".source-item").filter(has_text="atlas.md").locator("[data-edit]").click()
        page.locator("#editor-dialog[open]").wait_for()
        body = page.locator("#source-content").input_value()
        source = page.request.get(base + "/api/research/source?id=demo_atlas").json()
        expected_version = source["version"] + 1
        old_value, new_value = ("1200", "1600") if "1200 Token" in body else ("1600", "1200")
        updated = body.replace(old_value + " Token", new_value + " Token")
        assert updated != body, "Expected Atlas demo source"
        page.locator("#source-content").fill(updated)
        page.locator('#editor-form button[type="submit"]').click()
        page.locator("#stale-banner:not([hidden])").wait_for()
        stale = page.request.get(base + "/api/research/task?id=" + task_id).json()
        assert stale["stale"] == 1
        assert any(c["verdict"] == "stale" for c in stale["claims"])
        with page.expect_response(lambda response: response.url.endswith("/api/research/task/resume") and response.request.method == "POST"):
            page.locator("#resume-button").click()
        deadline = time.monotonic() + 180
        while time.monotonic() < deadline:
            task = page.request.get(base + "/api/research/task?id=" + task_id).json()
            if task["status"] not in ("running", "queued", "cancelling"):
                break
            page.wait_for_timeout(1000)
        else:
            raise AssertionError("Resume timed out")
        assert task["status"] == "done", task["error"]
        assert task["stale"] == 0
        assert new_value in task["report"]["markdown"]
        assert all(e["version"] == expected_version for c in task["claims"] for e in c["evidence"] if e["source_id"] == "demo_atlas")
        page.locator("#refresh-button").click()
        page.wait_for_function("document.querySelector('#stale-banner').hidden")
        page.evaluate("window.scrollTo(0, 0)")
        page.screenshot(path=str(local / "workbench-desktop.png"), full_page=True)
        page.screenshot(path=str(local / "workbench-preview.png"))
        page.set_viewport_size({"width": 390, "height": 844})
        page.evaluate("window.scrollTo(0, 0)")
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
        page.screenshot(path=str(local / "workbench-mobile.png"), full_page=True)
        assert not errors, errors
        report = {"source_version": expected_version, "stale_report_detected": True, "resume_status": task["status"],
                  "updated_value_found": True, "only_current_citations": True, "javascript_errors": errors,
                  "metrics": task["metrics"]}
        output = ROOT / "artifacts" / "eval" / "browser_acceptance.json"
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(json.dumps(report, ensure_ascii=False))
        browser.close()


if __name__ == "__main__":
    main()
