"""Offline HTTP/Edge fault integration using real tools and the real LLM adapter."""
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

ROOT = Path(__file__).resolve().parents[1]
BOOT = r'''
import io,json,threading
from pathlib import Path
Path('data').mkdir(exist_ok=True)
import app,server,llm,llm_cache
from tools.task_context import get_request_id,get_current_topic
from intelligence.runtime import Service
from intelligence.store import Store
servers=[];counts={};optional_failure=False
original_create=server.create_server
original_post=server.Handler.do_POST
original_begin=Service.begin
original_get=llm_cache.LLMCache.get
original_urlopen=llm.urllib.request.urlopen

def create(*a,**kw):
    httpd=original_create(*a,**kw);servers.append(httpd)
    llm.set_cache_enabled(True)
    return httpd
def begin(self,*a,**kw):
    if optional_failure:raise RuntimeError('fixture optional initialization failed')
    return original_begin(self,*a,**kw)
def cache_get(self,key):
    if get_request_id()=='CACHE':return {'full_text':'fixture cached answer','full_thinking':''}
    return original_get(self,key)
def post(handler):
    global optional_failure
    if handler.path=='/fixture/stop':
        handler._json(200,{'ok':True});threading.Thread(target=servers[0].shutdown,daemon=True).start()
    elif handler.path=='/fixture/state':
        data=json.loads(handler.rfile.read(int(handler.headers.get('Content-Length',0))))
        optional_failure=data.get('optional_failure',False)
        if data.get('seed_history'):
            store=Store('.')
            rid=store.start(data['topic'],'long-history','general')
            with store.connect() as c:
                c.executemany('INSERT INTO events(run_id,kind,data,created) VALUES(?,?,?,0)',
                    [(rid,'tool_execution','{}')]*1001+[(rid,'model_trace','{"call":1,"model":"fixture"}')]*201)
            store.event(rid,'model_call',{'model':'latest-visible-model','input_tokens':3,'output_tokens':2})
            store.finish(rid,'done',{})
            handler._json(200,{'rid':rid,'counts':counts})
        else:handler._json(200,{'counts':counts})
    else:original_post(handler)

def urlopen(request,*a,**kw):
    from urllib.parse import urlsplit
    url=request if isinstance(request,str) else request.full_url
    if urlsplit(url).hostname in {'localhost','127.0.0.1','::1'}:
        return original_urlopen(request,*a,**kw)
    if urlsplit(url).hostname != 'model.fixture.invalid':
        raise AssertionError('Unexpected external request in offline fixture')
    rid=get_request_id();n=counts.get(rid,0);counts[rid]=n+1
    if rid in {'RETRY','LIMIT'} and n<2:raise ConnectionResetError('connection reset')
    if rid=='CANCEL':
        server._cancel_events[get_current_topic()].set()
        raise ConnectionResetError('connection reset')
    body=json.loads(request.data)
    steps=[('write_file',{'path':'calculate.py','content':"from pathlib import Path\nPath('output.csv').write_text('sum\\n'+str(sum(range(1,6)))+'\\n',encoding='utf-8')\nprint('COMPUTED_15')\n"}),
           ('run_python',{'path':'calculate.py'}),('read_file',{'path':'output.csv','read_full':True})]
    action=steps[n] if rid in {'PLAN','EXECUTE','NO_OPTIONAL'} and n<len(steps) and body.get('tools') else None
    delta={'content':'fixture completed'}
    if action:
        delta={'tool_calls':[{'index':0,'id':rid+str(n),'type':'function',
            'function':{'name':action[0],'arguments':json.dumps(action[1])}}]}
    chunks=[{'choices':[{'delta':delta,'finish_reason':None}]},
            {'choices':[{'delta':{},'finish_reason':'tool_calls' if action else 'stop'}]},
            {'choices':[],'usage':{'prompt_tokens':1000,'completion_tokens':100}}]
    return io.BytesIO((''.join('data: '+json.dumps(c)+'\n\n' for c in chunks)+'data: [DONE]\n\n').encode())
server.create_server=create;server.Handler.do_POST=post;Service.begin=begin
llm_cache.LLMCache.get=cache_get
llm.urllib.request.urlopen=urlopen
app.main()
'''


def main():
    output = ROOT / 'artifacts/local/harness-resilience'
    output.mkdir(parents=True, exist_ok=True)
    checks = []
    def checked(message):
        checks.append(message)
        (output / 'result.json').write_text(json.dumps({'checks': checks, 'paid_calls': 0}, ensure_ascii=False, indent=2), encoding='utf-8')
        print(message, flush=True)
    with tempfile.TemporaryDirectory(prefix='lab-harness-fixes-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git', '.venv*', 'data', 'artifacts', 'logs',
            'models', 'node_modules', '__pycache__', '*.pyc', '*_config.json', 'custom_providers.json', '.env', 'ai_downloads'))
        (sandbox / 'fixture.py').write_text(BOOT, encoding='utf-8')
        (sandbox / 'model_config.json').write_text(json.dumps({'provider': 'fixture', 'model': 'fixture',
            'base_url': 'https://model.fixture.invalid', 'api_key': 'fixture', 'max_tokens': 1024}), encoding='utf-8')
        limits = {'max_model_calls': 16, 'max_total_tokens': 400000, 'max_seconds': 120}
        (sandbox / 'personal_config.json').write_text(json.dumps(limits), encoding='utf-8')
        (sandbox / 'intelligence_config.json').write_text('{broken', encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0)); port = sock.getsockname()[1]
        base = f'http://127.0.0.1:{port}'
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path, data=None):
            req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data).encode(), headers={'Content-Type': 'application/json'})
            with opener.open(req, timeout=60) as response:
                return json.load(response)
        def chat(tid, rid, message):
            result = request('/api/chat', {'topic_id': tid, 'request_id': rid, 'message': message})
            (output / (rid + '.json')).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
            return result
        with (output / 'server.log').open('w', encoding='utf-8') as log:
            process = subprocess.Popen([sys.executable, '-X', 'utf8', '-u', 'fixture.py', '--port', str(port)],
                cwd=sandbox, stdout=log, stderr=subprocess.STDOUT,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            try:
                deadline = time.monotonic() + 40
                while True:
                    try:
                        request('/api/health'); break
                    except OSError:
                        assert process.poll() is None and time.monotonic() < deadline, 'Fixture startup failed'
                        time.sleep(.2)
                tid = request('/api/topic/new', {'agent_id': 'engineer'})['id']
                work = sandbox / 'data/missions' / tid / 'workspace'
                plan = chat(tid, 'PLAN', '计算1到5的总和，保存CSV。先只做规划，等待我确认后再执行。')
                assert not (work / 'calculate.py').exists()
                assert plan['verification']['status'] != 'disabled'
                checked('Malformed optional config preserves planning restrictions')
                done = chat(tid, 'EXECUTE', '开始执行刚才的任务')
                assert done['status'] == 'done', done
                assert (work / 'output.csv').read_text(encoding='utf-8') == 'sum\n15\n'
                checked('Confirmation runs the real Python tool and delivers independently checked CSV')
                request('/fixture/state', {'optional_failure': True})
                other = request('/api/topic/new', {'agent_id': 'engineer'})['id']
                partial = chat(other, 'NO_OPTIONAL', '先只做规划，等待我确认。')
                assert partial['status'] == 'partial' and partial['verification']['status'] == 'unverified'
                assert not (sandbox / 'data/missions' / other / 'workspace/calculate.py').exists()
                checked('Optional runtime outage cannot bypass core policy or claim verified completion')
                request('/fixture/state', {})
                (sandbox / 'intelligence_config.json').write_text(json.dumps({'routing': 'off', 'quality': {'enabled': False}}), encoding='utf-8')
                retried = chat(other, 'RETRY', '回复一句话')
                assert retried['budget']['model_calls'] == 3, retried
                detail = request('/api/intelligence/run?topic_id=' + other + '&id=' + retried['intelligence_run_id'])
                assert detail['usage_summary']['missing_usage_calls'] == 2
                checked('Real streaming retries and missing usage appear individually in HTTP budget and ledger')
                limits['max_model_calls'] = 1
                (sandbox / 'personal_config.json').write_text(json.dumps(limits), encoding='utf-8')
                limited = chat(other, 'LIMIT', '回复另一句话')
                assert limited['status'] == 'partial' and limited['budget']['model_calls'] == 1, limited
                checked('One-call limit stops before a hidden retry and returns a partial result')
                limits['max_model_calls'] = 16
                (sandbox / 'personal_config.json').write_text(json.dumps(limits), encoding='utf-8')
                cached = chat(other, 'CACHE', '缓存测试')
                assert cached['budget']['model_calls'] == 0 and cached['budget']['charged_tokens'] == 0, cached
                detail = request('/api/intelligence/run?topic_id=' + other + '&id=' + cached['intelligence_run_id'])
                calls = [e['data'] for e in detail['events'] if e['kind'] == 'model_call']
                assert calls[0]['cost_basis'] == 'local_cache' and calls[0]['external_requests'] == 0
                checked('Main chat recognizes local cache and records zero external requests and tokens')
                cancelled = chat(other, 'CANCEL', '取消测试')
                assert cancelled['status'] == 'cancelled'
                assert request('/fixture/state', {})['counts']['CANCEL'] == 1
                checked('Cancellation during connection failure creates no subsequent HTTP attempt')
                history_topic = request('/api/topic/new', {'agent_id': 'general'})['id']
                request('/fixture/state', {'seed_history': True, 'topic': history_topic})
                from playwright.sync_api import sync_playwright, expect
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(channel='msedge', headless=True)
                    page = browser.new_page(viewport={'width': 1400, 'height': 1000})
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                    page.goto(base + '/?topic_id=' + history_topic)
                    page.locator('#pa-intelligence-button').click()
                    page.locator('[data-run] summary').click()
                    expect(page.locator('.ix-run-detail')).to_contain_text('latest-visible-model')
                    expect(page.locator('.ix-run-detail')).to_contain_text('500/1002')
                    page.locator('.ix-load-history').click()
                    expect(page.locator('.ix-run-detail')).to_contain_text('1000/1002')
                    page.locator('.ix-load-history').click()
                    expect(page.locator('.ix-run-detail')).to_contain_text('1002/1002')
                    expect(page.locator('.ix-load-history')).to_have_count(0)
                    assert not errors, errors
                    page.screenshot(path=str(output / 'history.png'))
                    browser.close()
                checked('Edge shows latest events first and loads all 1002 events and 201 traces')
            finally:
                if process.poll() is None:
                    try:
                        request('/fixture/stop', {}); process.wait(timeout=8)
                    except (OSError, subprocess.TimeoutExpired):
                        process.terminate(); process.wait(timeout=15)


if __name__ == '__main__':
    main()
