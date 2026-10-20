"""Isolated real HTTP/Edge checks for malformed input and startup races; no paid calls."""
import argparse
import concurrent.futures
import http.client
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = r'''
import json, time
from pathlib import Path
Path('model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture',
    'api_key':'','base_url':'http://127.0.0.1:1','max_tokens':4096}), encoding='utf-8')
import server, app
from personal.api import create_role_topic
from research.engine import get_service
class ResearchModel:
    def charge(self, budget):
        budget.reserve(100, 100)
        budget.record({'prompt_tokens':100, 'completion_tokens':50})
    def json(self, system, user, budget, **kwargs):
        self.charge(budget)
        payload = json.loads(user)
        if isinstance(payload, dict):
            return {'steps':[{'title':'Read cache duration', 'depends_on':[]}]}
        return {'reviews':[{'id':item['id'], 'verdict':'supported', 'reason':'fixture exact quote'} for item in payload]}
    def complete(self, messages, budget, **kwargs):
        self.charge(budget)
        initial = json.loads(messages[1]['content'])
        if 'SLOW' in initial['question']:
            budget.cancel.wait(8)
            budget.check()
        time.sleep(.3)
        if messages[-1]['role'] != 'tool':
            return {'role':'assistant', 'content':None, 'tool_calls':[{'id':'fixture-read', 'type':'function',
                'function':{'name':'read_memory', 'arguments':json.dumps({'memory_id':initial['memory'][0]['memory_id']})}}]}
        record = json.loads(messages[-1]['content'])
        return {'role':'assistant', 'content':json.dumps({'findings':[{'text':record['content'],
            'evidence':[{'memory_id':record['id'], 'quote':record['content']}]}], 'uncertainties':[]})}
original = server.create_server
def create(*args, **kwargs):
    http = original(*args, **kwargs)
    topics = []
    for role, title, answer in [('general','Initial conversation','INITIAL_HISTORY'),
                                ('engineer','Selected conversation','SELECTED_HISTORY')]:
        topic = create_role_topic(server.Handler, {'agent_id':role,'title':title}, str(Path.cwd()))
        server.Handler.db.add_message(topic['id'], 'ai', answer)
        topics.append(topic)
    server.Handler.db.set_active_topic_id(topics[0]['id'])
    Path('fixture-topics.json').write_text(json.dumps(topics), encoding='utf-8')
    get_service(Path.cwd()).engine.model = ResearchModel()
    return http
server.create_server = create
app.main()
'''


def run(sandbox, output, match=''):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    report = {'isolated': True, 'external_model_calls': 0, 'checks': []}
    def request(path, body=None, headers=None, timeout=8, method=None):
        conn = http.client.HTTPConnection('127.0.0.1', port, timeout=timeout)
        try:
            conn.request(method or ('GET' if body is None else 'POST'), path, body, headers or {'Content-Type':'application/json'})
            response = conn.getresponse()
            return response.status, json.loads(response.read())
        finally:
            conn.close()

    def check(name, operation):
        if match and match not in name:
            return
        try:
            operation()
            result = {'name': name, 'passed': True}
        except Exception as error:
            result = {'name': name, 'passed': False, 'error': str(error)}
        report['checks'].append(result)
        (output / 'runtime-boundaries.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(('PASS ' if result['passed'] else 'FAIL ') + name + (': ' + result['error'] if not result['passed'] else ''), flush=True)

    (sandbox / 'runtime_fixture.py').write_text(FIXTURE, encoding='utf-8')
    with (output / 'runtime-boundaries.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([sys.executable, '-u', 'runtime_fixture.py', '--port', str(port)], cwd=sandbox,
            stdout=log, stderr=subprocess.STDOUT, creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        try:
            deadline = time.monotonic() + 40
            while time.monotonic() < deadline:
                try:
                    if request('/api/health')[0] == 200:
                        break
                except OSError:
                    assert process.poll() is None, 'Fixture exited during startup'
                    time.sleep(.2)
            else:
                raise AssertionError('Fixture startup timeout')

            def malformed():
                before = len(request('/api/topics')[1]['topics'])
                codes = [request('/api/topic/new', raw)[0] for raw in (b'{broken', b'\xff', b'[]', b'null')]
                after = len(request('/api/topics')[1]['topics'])
                assert codes == [400] * 4 and before == after, f'codes={codes}, topic count {before}->{after}'
                assert request('/api/topic/new', b'{}')[0] == 200, 'Valid empty object should still create a topic'
            check('Malformed JSON/UTF8 cannot create conversations; valid empty object still works', malformed)

            def framing():
                for length, expected in [('NaN',400), ('-1',400), ('12000001',413)]:
                    code, _ = request('/api/research/demo', b'', {'Content-Length':length}, timeout=3)
                    assert code == expected, f'length={length}: {code}'
                assert request('/api/health')[0] == 200
            check('Invalid/oversized Content-Length fails promptly with JSON error', framing)

            def settings():
                config = sandbox / 'model_config.json'
                before = config.read_bytes()
                code, _ = request('/api/research/settings', json.dumps({'model':'unexpected','max_seconds':'bad'}).encode())
                assert code == 400 and config.read_bytes() == before, 'Rejected budget changed model configuration'
            check('Invalid research settings leave both configuration files unchanged', settings)

            def concurrent_settings():
                payloads = [{'max_seconds':120}, {'max_model_calls':8}, {'context_chars':10000}]
                with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
                    responses = list(pool.map(lambda p: request('/api/research/settings', json.dumps(p).encode()), payloads))
                assert all(code == 200 for code, _ in responses), [code for code, _ in responses]
                saved = json.loads((sandbox / 'lab_config.json').read_text(encoding='utf-8'))
                assert all(saved.get(k) == v for p in payloads for k, v in p.items()), saved
            check('Concurrent settings patches preserve independent fields', concurrent_settings)

            def navigation():
                seeded = json.loads((sandbox / 'fixture-topics.json').read_text())
                request('/api/topic/switch', json.dumps({'topic_id':seeded[0]['id']}).encode())
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(channel='msedge', headless=True)
                    page = browser.new_page()
                    errors, held = [], []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                    def route_messages(route):
                        query = urllib.parse.parse_qs(urllib.parse.urlsplit(route.request.url).query)
                        if not held and query.get('topic_id') == [seeded[0]['id']]:
                            held.append(route)
                        else:
                            route.continue_()
                    page.route('**/api/messages?*', route_messages)
                    page.goto(f'http://127.0.0.1:{port}/')
                    deadline = time.monotonic() + 20
                    while not held and time.monotonic() < deadline:
                        page.wait_for_timeout(50)
                    assert held, 'Initial history request was not intercepted'
                    page.evaluate('(tid) => { void switchTopic(tid); }', seeded[1]['id'])
                    page.wait_for_function("document.querySelector('#chatBox').textContent.includes('SELECTED_HISTORY')", timeout=10000)
                    held[0].continue_()
                    try:
                        page.wait_for_function('window._loadN === 0', timeout=8000)
                    except Exception:
                        state = page.evaluate("({load:window._loadN, switching:window._switching, topic:currentTopic?.id, text:chatBox.textContent.slice(0,500)})")
                        browser.close()
                        raise AssertionError('Initial-load state: ' + json.dumps(state, ensure_ascii=False))
                    assert page.evaluate('currentTopic.id') == seeded[1]['id']
                    assert 'SELECTED_HISTORY' in page.locator('#chatBox').inner_text()
                    assert page.evaluate('!!chatBox._scrollBound'), 'Startup aborted before binding history scrolling'
                    assert not errors, errors
                    browser.close()
            check('Switching chats during initial history load does not abort initialization', navigation)

            def research_ui():
                from playwright.sync_api import expect
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(channel='msedge', headless=True)
                    page = browser.new_page(viewport={'width':1440,'height':1000}, accept_downloads=True)
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                    page.goto(f'http://127.0.0.1:{port}/research')
                    page.locator('#run-button').click()
                    expect(page.locator('#notice')).to_contain_text('至少一份资料')
                    page.locator('#file-input').set_input_files({'name':'cache.txt','mimeType':'text/plain',
                        'buffer':b'Cache duration is 60 seconds.'})
                    expect(page.locator('[data-source]')).to_have_count(1)
                    page.locator('[data-source]').check()
                    page.locator('#question').fill('What is the cache duration?')
                    page.locator('#run-button').click()
                    page.locator('#workspace:not([hidden])').wait_for()
                    task_id = page.evaluate("localStorage.getItem('lab-assistant-current-task')")
                    page.reload()
                    expect(page.locator('#task-status')).to_have_text('已完成', timeout=20000)
                    task = request('/api/research/task?id=' + task_id)[1]
                    assert task['status'] == 'done'
                    page.locator('.citation summary').first.click()
                    page.locator('.citation button').first.click()
                    expect(page.locator('.original-text')).to_contain_text('60 seconds')
                    page.locator('#inspect-dialog [data-close]').click()
                    with page.expect_download() as download:
                        page.locator('#export-button').click()
                    destination = output / 'runtime-research-report.md'
                    download.value.save_as(destination)
                    assert '60 seconds' in destination.read_text(encoding='utf-8')
                    page.locator('[data-edit]').first.click()
                    page.locator('#source-content').fill('Cache duration is 91 seconds.')
                    page.locator('#editor-form [type=submit]').click()
                    expect(page.locator('#stale-banner')).to_be_visible()
                    assert request('/api/research/task?id=' + task_id)[1]['stale'] == 1
                    page.locator('#resume-button').click()
                    expect(page.locator('#stale-banner')).to_be_hidden(timeout=20000)
                    expect(page.locator('#task-status')).to_have_text('已完成')
                    updated = request('/api/research/task?id=' + task_id)[1]
                    assert '91 seconds' in updated['report']['markdown']
                    assert all(e['version'] == 2 for c in updated['claims'] for e in c['evidence'])
                    page.locator('#question').fill('SLOW: what is the cache duration?')
                    page.locator('#run-button').click()
                    expect(page.locator('#cancel-button')).to_be_visible()
                    page.locator('#cancel-button').click()
                    expect(page.locator('#task-status')).to_have_text('已取消', timeout=15000)
                    page.locator('#settings-button').click()
                    assert page.locator('[name=api_key]').input_value() == ''
                    page.locator('#setting-seconds').fill('60')
                    page.locator('#settings-form [type=submit]').click()
                    expect(page.locator('#settings-dialog')).not_to_be_visible()
                    assert request('/api/research/status')[1]['settings']['max_seconds'] == 60
                    page.locator('[data-edit]').first.click()
                    page.once('dialog', lambda dialog: dialog.accept())
                    page.locator('#delete-source').click()
                    expect(page.locator('[data-source]')).to_have_count(0)
                    assert request('/api/research/task?id=' + task_id)[1]['stale'] == 1
                    page.set_viewport_size({'width':390, 'height':844})
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
                    assert not errors, errors
                    browser.close()
            check('Research UI imports, reloads, cites, exports, invalidates, resumes and cancels', research_ui)

            def switch_after_settings():
                assert request('/api/research/settings', b'{"max_seconds":60}')[0] == 200
                code, result = request('/api/switch-model', b'{"provider":"deepseek","model_id":"fixture-next"}', timeout=3)
                assert code == 200 and result.get('success'), code
            check('Switching model after research settings cache invalidation cannot deadlock', switch_after_settings)

            def delete_key():
                request('/api/research/settings', b'{"api_key":"fixture-only"}')
                before = (sandbox / 'model_config.json').read_bytes()
                assert request('/api/model-key', b'{broken', method='DELETE')[0] == 400
                assert (sandbox / 'model_config.json').read_bytes() == before
                assert request('/api/model-key', b'{"all":true}', method='DELETE')[0] == 200
                assert not json.loads((sandbox / 'model_config.json').read_text())['api_key'], 'Deletion was not persisted'
                assert not request('/api/research/status')[1]['configured']
            check('Key deletion rejects malformed input and persists valid deletion', delete_key)
        finally:
            if os.name == 'nt':
                subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,check=False)
            else:
                process.terminate()
            process.wait(timeout=15)
            data_dir = (sandbox / 'data').resolve()
            assert data_dir.is_relative_to(sandbox.resolve())
            for attempt in range(16):
                try:
                    if data_dir.exists():
                        shutil.rmtree(data_dir)
                    break
                except PermissionError:
                    time.sleep(.25)
    return all(item['passed'] for item in report['checks'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--match', default='')
    args = parser.parse_args()
    output = ROOT / 'artifacts' / 'local'
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-runtime-boundaries-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs',
            'models','node_modules','__pycache__','*.pyc','model_config.json','custom_providers.json',
            'intelligence_config.json','server_config.json'))
        success = run(sandbox, output, args.match)
    return 0 if success else 1


if __name__ == '__main__':
    sys.exit(main())
