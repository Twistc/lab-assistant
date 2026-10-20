"""Isolated HTTP/browser regression: real tools and files, deterministic model.

Never sends model requests or changes the user's conversations. Covers normal
delivery, the last affordable summary, and a stop with no budget for a summary.
"""
import json
from contextlib import closing
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.request

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = r'''
from pathlib import Path
import threading
Path('data').mkdir(exist_ok=True)
import server, app
from tools.task_context import get_current_topic
original_create = server.create_server
original_post = server.Handler.do_POST
servers = []

def create(*args, **kwargs):
    httpd = original_create(*args, **kwargs)
    servers.append(httpd)
    return httpd

def post(handler):
    if handler.path == '/fixture/stop':
        handler._json(200, {'stopping': True})
        threading.Thread(target=servers[0].shutdown, daemon=True).start()
    else:
        original_post(handler)

server.create_server = create
server.Handler.do_POST = post
recovery_counts = {}

def stream(config, messages, tools=None, **kwargs):
    user = '\n'.join(str(m.get('content', '')) for m in messages if m['role'] == 'user')
    tid = get_current_topic()
    if 'THINKING_RECOVERY_FILE' in user:
        n = recovery_counts.get(tid, 0)
        recovery_counts[tid] = n + 1
        assert config.thinking == ('enabled' if n == 0 else 'disabled'), (n, config.thinking)
        assert tools, 'Reasoning recovery must retain tools'
        if n == 0:
            yield {'type':'thinking_delta','delta':'Planning repeatedly without executing.'}
            finish = 'length'
        elif n in (1, 2):
            name = 'write_file' if n == 1 else 'read_file'
            args = {'path':'recovery.csv','content':'name,score\nAlice,90\n'} if n == 1 else {'path':'recovery.csv'}
            yield {'type':'tool_call','tool_call_id':f'recover_{n}','tool_name':name,'arguments':args}
            finish = 'tool_calls'
        else:
            yield {'type':'text_delta','delta':'RECOVERY_DONE: file written and read.'}
            finish = 'stop'
        yield {'type':'done','finish_reason':finish,'usage':{'prompt_tokens':1200,'completion_tokens':200}}
        return
    turn = sum(1 for m in messages if m.get('tool_calls')) if tools else 1
    normal = 'NORMAL_FILE' in user
    hard_stop = 'HARD_STOP_FILE' in user
    sequence = [
        ('write_file', {'path':'gen_report.py', 'content':"from pathlib import Path\nPath('report.csv').write_text('name,score\\nAlice,90\\n', encoding='utf-8')\nprint('CSV_CREATED')\n"}),
        ('run_python', {'path':'gen_report.py'}),
        ('read_file', {'path':'report.csv'}),
        ('update_task_brief', {'content':'CSV generated; checking delivery.'}),
        ('read_file', {'path':'report.csv'}),
        ('read_file', {'path':'report.csv'}),
        ('read_file', {'path':'report.csv'}),
        ('update_task_brief', {'content':'File exists and was read successfully. Deliver now.'}),
    ] if normal else [('write_file', {'path':'report.csv','content':'name,score\nAlice,90\n'})]
    if turn < len(sequence):
        assert tools, 'Tool execution must have an available schema'
        name, arguments = sequence[turn]
        yield {'type':'text_delta','delta':'Processing the current step.'}
        yield {'type':'tool_call','tool_call_id':f'fixture_{tid}_{turn}', 'tool_name':name,'arguments':arguments}
        finish = 'tool_calls'
    else:
        if not normal: assert tools == [], 'Closing call must not expose tools'
        yield {'type':'text_delta','delta':'NORMAL_DONE: CSV created and read back.' if normal else '已保存表格，本轮在这里收尾。'}
        finish = 'stop'
    yield {'type':'done','finish_reason':finish,'usage':{'prompt_tokens':200000 if hard_stop else 1200,'completion_tokens':80}}

server.chat_stream_cached = stream
app.main()
'''


def run(sandbox, output):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    report = {'isolated': True, 'checks': []}

    def checked(text):
        report['checks'].append(text)
        (output / 'turn-completion.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(text, flush=True)

    def request(path, data=None):
        req = urllib.request.Request(base + path,
            data=None if data is None else json.dumps(data).encode(),
            headers={'Content-Type': 'application/json'})
        with opener.open(req, timeout=60) as response:
            return json.load(response)

    def until(probe, predicate):
        deadline = time.monotonic() + 50
        while time.monotonic() < deadline:
            value = probe()
            if predicate(value):
                return value
            time.sleep(.15)
        raise AssertionError('Timed out waiting for task completion')

    def delegate(parent, mode, calls):
        (sandbox / 'personal_config.json').write_text(json.dumps({
            'max_model_calls': calls, 'max_total_tokens': 200000, 'max_seconds': 600}), encoding='utf-8')
        task = request('/api/personal/delegation/offer', {'topic_id':parent,
            'target_agent_id':'engineer', 'title':mode, 'brief':mode + ': generate report.csv in your own workspace.'})
        request('/api/personal/delegation/decide', {'topic_id':parent,'id':task['id'],'choice':'delegate'})
        def state():
            return next(t for t in request('/api/personal/collaboration?topic_id=' + parent)['tasks'] if t['id'] == task['id'])
        finished = until(state, lambda t: t.get('delivered_message_id'))
        with closing(sqlite3.connect(sandbox / 'data/chat.db')) as conn:
            row = conn.execute('SELECT response FROM chat_requests WHERE topic_id=?', (finished['child_topic_id'],)).fetchone()
        return finished, json.loads(row[0])

    (sandbox / 'completion_fixture.py').write_text(FIXTURE, encoding='utf-8')
    with (output / 'turn-completion.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([sys.executable, '-u', 'completion_fixture.py', '--port', str(port)],
            cwd=sandbox, stdout=log, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        try:
            for _ in range(150):
                try:
                    request('/api/health')
                    break
                except OSError:
                    assert process.poll() is None, 'Isolated fixture server exited'
                    time.sleep(.2)
            parent = request('/api/topic/new', {'agent_id':'general'})['id']
            normal, result = delegate(parent, 'NORMAL_FILE', 12)
            assert normal['state'] == 'succeeded', normal
            assert result['status'] == 'done' and 'NORMAL_DONE' in result['response'], result
            assert result['budget']['model_calls'] == 9, result['budget']
            assert result['budget']['charged_tokens'] == 9 * 1280, result['budget']
            assert {a['name'] for a in result['artifacts']} == {'report.csv', 'gen_report.py'}, result
            checked('Nine model rounds complete with actual usage, real Python execution and downloadable files')

            paused, result = delegate(parent, 'FINALIZE_FILE', 2)
            assert paused['state'] == 'partial' and result['status'] == 'partial', paused
            assert result['budget']['model_calls'] == 2 and result['artifacts'], result
            checked('Last affordable call uses no tools and delivers a summary plus the saved file')

            stopped, result = delegate(parent, 'HARD_STOP_FILE', 20)
            assert stopped['state'] == 'partial' and result['budget']['model_calls'] == 1, stopped
            assert '本轮已暂停' in result['response'] and '工作轮次已用完' not in result['response'], result
            artifact = next(a for a in result['artifacts'] if a['name'] == 'report.csv')
            assert artifact['topic_id'] == stopped['child_topic_id']
            with opener.open(base + artifact['url']) as response:
                assert b'Alice,90' in response.read()
            checked('No remaining model budget still yields the correct pause reason and the child file')

            recovery = request('/api/topic/new', {'agent_id':'general'})['id']
            result = request('/api/chat', {'topic_id':recovery,'request_id':'thinking-recovery',
                'message':'THINKING_RECOVERY_FILE: create and read recovery.csv.'})
            assert result['status'] == 'done' and result['budget']['model_calls'] == 4, result
            assert any(a['name'] == 'recovery.csv' for a in result['artifacts'])
            checked('Length-truncated reasoning recovers with tools and keeps this tool chain compatible with the provider')

            with sync_playwright() as pw:
                browser = pw.chromium.launch(channel='msedge', headless=True)
                context = browser.new_context(viewport={'width':1440,'height':1000})
                context.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                page = context.new_page()
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.goto(base + '/?topic_id=' + parent)
                expect(page.locator('.row.ai:not(.proc) a[href*="mission-file"][href*="report.csv"]')).to_have_count(3)
                checked('Parent conversation renders download links for successful and paused child tasks')
                page.goto(base + '/?topic_id=' + normal['child_topic_id'])
                page.wait_for_function("tid => currentTopic?.id === tid && _loadN === 0 && messages.some(m => m.final_answer && (m.text || '').startsWith('NORMAL_DONE'))", arg=normal['child_topic_id'])
                counts = page.evaluate('''async () => {
                    const counts = [];
                    for (let i=0; i<5; i++) {
                        await loadNewMessages(currentTopic.id);
                        counts.push(messages.flatMap(m=>m.steps||[]).filter(s=>s.kind==='tool').length);
                    }
                    render(); return counts;
                }''')
                assert counts == [8] * 5, counts
                page.screenshot(path=str(output / 'turn-completion-desktop.png'))
                assert not errors, errors
                browser.close()
                checked('Repeated real HTTP history sync keeps eight tool steps without duplicates or browser errors')
        finally:
            # Let SQLite release WAL mappings before TemporaryDirectory cleanup.
            if process.poll() is None:
                try:
                    request('/fixture/stop', {})
                    process.wait(timeout=8)
                except (OSError, subprocess.TimeoutExpired):
                    # Only terminate the fixture process created above.
                    if os.name == 'nt':
                        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                                       capture_output=True, check=False, creationflags=subprocess.CREATE_NO_WINDOW)
                    else:
                        process.terminate()
                    process.wait(timeout=15)


def main():
    output = ROOT / 'artifacts/local'
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-completion-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(
            '.git', '.venv*', 'data', 'artifacts', 'logs', 'models', 'node_modules', '__pycache__', '*.pyc',
            'model_config.json', 'custom_providers.json', 'intelligence_config.json'))
        (sandbox/'model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture',
            'api_key':'fixture','thinking':'enabled','max_tokens':4096}), encoding='utf-8')
        run(sandbox, output)


if __name__ == '__main__':
    main()
