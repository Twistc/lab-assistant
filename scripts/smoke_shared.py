"""Shared-edition browser/HTTP acceptance in an isolated copy, or --url for a live site."""
import argparse
import base64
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
FIXTURE = '''from pathlib import Path
Path("data").mkdir(exist_ok=True)
import server,app
def stream(*args, **kwargs):
    yield {"type":"thinking_delta","delta":"Checking the request."}
    import time
    time.sleep(.2)
    yield {"type":"text_delta","delta":"你好，我是 lab助手。"}
    yield {"type":"done","finish_reason":"stop","usage":{"prompt_tokens":20,"completion_tokens":20}}
server.chat_stream_cached=stream
app.main()
'''


def inspect(base, output, live):
    report = {"base": base, "live": live, "checks": []}
    def checked(name):
        report['checks'].append(name)
        (output / 'shared-acceptance.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(name, flush=True)

    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge', headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 1050})
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        # A shared link is normally opened from another site/chat, not typed in
        # the address bar. This must remain navigable under cross-site guards.
        page.route('https://friend.example.invalid/', lambda route: route.fulfill(
            content_type='text/html', body='<a href="' + base + '">Open Lab Assistant</a>'))
        page.goto('https://friend.example.invalid/')
        page.get_by_role('link', name='Open Lab Assistant').click()
        expect(page.locator('#lab-guide')).to_be_visible()
        checked('friend link from an external site can open the public document')
        expect(page.locator('#lab-shared-note')).to_contain_text('共享')
        expect(page).to_have_title('lab助手')
        page.screenshot(path=str(output / 'shared-onboarding-desktop.png'))
        for _ in range(3): page.locator('#lab-guide-next').click()
        expect(page.locator('#lab-guide-title')).to_contain_text('依据')
        page.locator('#lab-guide-next').click()
        page.reload(wait_until='domcontentloaded')
        page.wait_for_function('!!window.LabAssistant')
        page.evaluate('window.LabAssistant.ready')
        expect(page.locator('#lab-guide')).not_to_be_visible()
        page.locator('#lab-guide-open').click()
        page.keyboard.press('Escape')
        expect(page.locator('#lab-guide')).not_to_be_visible()
        checked('first visit, four steps, persistence, manual replay and Escape')

        if not live:
            page.locator('#btnNew').click()
            page.locator('#agent-start').click()
            page.wait_for_function('!!window.currentTopic?.id')
            tid = page.evaluate('window.currentTopic.id')
            page.locator('#msgInput').fill('你好')
            with page.expect_response(lambda r: r.url.endswith('/api/chat') and r.request.method == 'POST', timeout=60000) as pending:
                page.locator('#btnSend').click()
            assert pending.value.ok, pending.value.text()
            page.wait_for_function('document.querySelectorAll(".row.ai .av img").length >= 2')
            avatars = page.locator('.row.ai .av img').evaluate_all('(images) => images.map(i => ({src:new URL(i.src).pathname, loaded:i.complete && i.naturalWidth>0}))')
            assert all(a['src'] == '/assistant-avatar.jpg' and a['loaded'] for a in avatars), avatars
            checked('real chat renderer uses the same supplied avatar for thought and final reply')
            r = context.request.post(base + '/api/upload', data={'topic_id':tid,'filename':'hello.md','data':base64.b64encode(b'hello').decode()})
            assert r.ok, r.text()
            assert context.request.get(base + '/api/mission-file', params={'topic_id':tid,'file':'hello.md'}).body() == b'hello'
            r = context.request.get(base + '/api/mission-file', params={'topic_id':tid,'file':'../../../../model_config.json'})
            assert r.status == 400
            checked('workspace upload/download works and traversal is rejected')
        for method, path in [('get','/api/models/fallback-chain'), ('post','/api/model-key'), ('delete','/api/model-key'), ('post','/api/workspace')]:
            response = getattr(context.request, method)(base + path, **({'data':{}} if method=='post' else {}))
            assert response.status == 403, (path, response.status)
        checked('public configuration/key/workspace endpoints cannot be bypassed')
        page.goto(base + '/research')
        expect(page.locator('#lab-guide-open')).to_be_visible()
        expect(page.locator('#settings-button')).not_to_be_visible()
        expect(page.locator('.brand')).to_contain_text('lab助手')
        page.locator('#lab-guide-open').click()
        page.set_viewport_size({'width':390,'height':844})
        page.screenshot(path=str(output / 'shared-onboarding-mobile.png'))
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
        page.locator('#lab-guide-skip').click()
        page.locator('#personal-return').click()
        expect(page.locator('#personal-bar')).to_be_visible()
        checked('research navigation, shared notice, mobile guide and brand')
        assert not errors, errors
        checked('no browser JavaScript exceptions')
        browser.close()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--url')
    args=parser.parse_args()
    output=ROOT/'artifacts/local' / ('shared-live' if args.url else 'shared-fixture')
    output.mkdir(parents=True,exist_ok=True)
    if args.url:
        inspect(args.url.rstrip('/'),output,True)
        return
    with tempfile.TemporaryDirectory(prefix='lab-shared-') as temporary:
        sandbox=Path(temporary)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','__pycache__','*.db','model_config.json'))
        (sandbox/'fixture.py').write_text(FIXTURE,encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
        base=f'http://127.0.0.1:{port}'
        with (output/'server.log').open('w',encoding='utf-8') as log:
            process=subprocess.Popen([sys.executable,'-u','fixture.py','--port',str(port)],cwd=sandbox,
                                     env={**os.environ,'LAB_PUBLIC_MODE':'1','LAB_PUBLIC_ORIGIN':base},stdout=log,stderr=log,
                                     creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                for _ in range(100):
                    try:
                        with urllib.request.urlopen(base+'/api/health',timeout=1): break
                    except OSError: time.sleep(.3)
                else: raise AssertionError('Fixture did not start')
                inspect(base,output,False)
            finally:
                if os.name=='nt': subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True)
                else: process.terminate()
                process.wait(timeout=20)


if __name__=='__main__': main()
