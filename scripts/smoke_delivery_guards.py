"""Real HTTP/tool/file regression; deterministic model, no user data or API calls."""
from contextlib import closing
import io
import json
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
import zipfile

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = r'''
from pathlib import Path
import json, threading
Path('data').mkdir(exist_ok=True)
Path('model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture','api_key':'fixture','max_tokens':4096}))
import server, app
from intelligence import config as intelligence_config
intelligence_config.save(Path('.'), {'debug':{'enabled':True,'request_reasoning':True}}, 0)
from intelligence.runtime import current
original_create, original_post = server.create_server, server.Handler.do_POST
servers = []
observed = []
original_working = server.set_working
def working(*args, **kwargs):
    observed.append({k:v for k,v in kwargs.items() if k in ('response','thinking','intermediate')})
    return original_working(*args, **kwargs)
server.set_working = working
def create(*args, **kwargs):
    httpd = original_create(*args, **kwargs); servers.append(httpd); return httpd
def post(handler):
    if handler.path == '/fixture/stop':
        handler._json(200, {'stopping':True})
        threading.Thread(target=servers[0].shutdown, daemon=True).start()
    elif handler.path == '/fixture/observed':
        handler._json(200, observed)
    else:
        original_post(handler)
server.create_server, server.Handler.do_POST = create, post

WORD_CODE = """import zipfile
xml = '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>标题</w:t></w:r></w:p><w:p><w:r><w:t>你好，世界！</w:t></w:r></w:p><w:p><w:r><w:t>第二 段。</w:t></w:r></w:p></w:body></w:document>'
with zipfile.ZipFile('report.docx', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
    z.writestr('_rels/.rels', '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
    z.writestr('word/document.xml', xml)
print('WORD_SAVED')
"""
DSML = '<｜｜DSML｜｜tool_calls><｜｜DSML｜｜invoke name="write_file"><｜｜DSML｜｜parameter name="path" string="true">should_not_exist.txt</｜｜DSML｜｜parameter></｜｜DSML｜｜invoke></｜｜DSML｜｜tool_calls>'

def stream(config, messages, tools=None, **kwargs):
    user = '\n'.join(str(m.get('content','')) for m in messages if m['role'] == 'user')
    active = current()
    assert config.thinking == 'enabled'
    # The next tool round must replay the actual provider reasoning, not a
    # truncated UI string, when DeepSeek thinking mode is enabled.
    for m in messages:
        if m.get('tool_calls'):
            assert m.get('reasoning_content','').startswith('TRACE_START')
    yield {'type':'thinking_delta','delta':'TRACE_START '+('thinking detail '*200)+' TRACE_END'}
    count = sum(1 for m in messages if m.get('tool_calls')) if tools else 1
    mode = next(m for m in ('WORD_VALID','WORD_LEGACY','WORD_IGNORED','DSML_FINAL','DSML_RETRY','DSML_STUCK') if m in user)
    if mode.startswith('WORD'):
        base = {'path':'report.docx','evidence':mode+' at least 10 characters'}
        valid = {**base,'min_chars':10,'skip_first_paragraph':True}
        steps = [('write_file',{'path':'make_word.py','content':WORD_CODE}),('run_python',{'path':'make_word.py'})]
        if mode == 'WORD_LEGACY':
            if not getattr(active,'fixture_seeded',False):
                with active.service.store.connect() as c:
                    c.execute('INSERT INTO contracts VALUES(?,?,?)',(active.id,'report.docx',json.dumps({**valid,'min_rows':1})))
                active.fixture_seeded = True
            if '[程序清单反馈]' in user:
                steps += [('delivery_check',{'action':'correct','spec':valid,'reason':'Word 不适用 min_rows，保留正文要求'})]
        else:
            declarations = [('delivery_check',{'action':'declare','spec':{**base,'min_rows':1}})]
            if mode == 'WORD_VALID':
                declarations += [('delivery_check',{'action':'declare','spec':valid})]
            steps = declarations + steps
        if count < len(steps):
            assert tools
            name, arguments = steps[count]
            yield {'type':'tool_call','tool_call_id':f'{active.topic}_{count}','tool_name':name,'arguments':arguments}
            finish = 'tool_calls'
        else:
            yield {'type':'text_delta','delta':'文档已经生成。告诉我，我马上改～'}
            finish = 'stop'
    elif mode == 'DSML_FINAL' and count == 0:
        yield {'type':'tool_call','tool_call_id':f'{active.topic}_save','tool_name':'write_file','arguments':{'path':'kept.txt','content':'actual saved result'}}
        finish = 'tool_calls'
    else:
        if mode == 'DSML_FINAL': assert tools == []
        if mode == 'DSML_RETRY' and '[协议反馈]' in user:
            yield {'type':'text_delta','delta':'Recovered ordinary answer.'}
        else:
            for char in DSML:
                yield {'type':'text_delta','delta':char}
        finish = 'stop'
    yield {'type':'done','finish_reason':finish,'usage':{'prompt_tokens':1000,'completion_tokens':100}}
server.chat_stream_cached = stream
app.main()
'''


def run(sandbox, output):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0)); port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    report = {'isolated': True, 'model': 'deterministic fixture', 'checks': []}
    def request(path, data=None):
        req = urllib.request.Request(base+path, data=None if data is None else json.dumps(data,ensure_ascii=False).encode(), headers={'Content-Type':'application/json'})
        with opener.open(req, timeout=75) as response: return json.load(response)
    def checked(message):
        report['checks'].append(message)
        (output/'delivery-guards.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(message, flush=True)
    def chat(mode, calls=20):
        (sandbox/'personal_config.json').write_text(json.dumps({'max_model_calls':calls,'max_total_tokens':600000,'max_seconds':900}))
        tid = request('/api/topic/new', {'agent_id':'engineer'})['id']
        result = request('/api/chat', {'topic_id':tid,'request_id':mode,'message':mode+' at least 10 characters'})
        detail = request('/api/intelligence/run?topic_id='+tid+'&id='+result['intelligence_run_id'])
        return tid, result, detail
    (sandbox/'delivery_fixture.py').write_text(FIXTURE,encoding='utf-8')
    with (output/'delivery-guards.log').open('w',encoding='utf-8') as log:
        process = subprocess.Popen([sys.executable,'-X','utf8','-u','delivery_fixture.py','--port',str(port)],cwd=sandbox,stdout=log,stderr=subprocess.STDOUT,
                                   creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
        try:
            deadline = time.monotonic()+45
            while time.monotonic()<deadline:
                try: request('/api/health'); break
                except OSError:
                    assert process.poll() is None, 'Fixture exited; see delivery-guards.log'
                    time.sleep(.2)
            else: raise AssertionError('Startup timeout')
            tid, result, detail = chat('WORD_VALID')
            assert result['status']=='done' and result['verification']['status']=='contract_pass', result
            assert result['budget']['model_calls']==5, result['budget']
            assert any(e['kind']=='contract_rejected' for e in detail['events'])
            assert detail['report']['repairs']==0 and len(detail['contract_history'])==1
            assert len(detail['traces'])==5 and all(t['reasoning'].endswith('TRACE_END') for t in detail['traces'])
            file = next(a for a in result['artifacts'] if a['name']=='report.docx')
            with opener.open(base+file['url']) as response: content=response.read()
            with zipfile.ZipFile(io.BytesIO(content)) as archive:
                assert archive.testzip() is None and '世界' in archive.read('word/document.xml').decode()
            checked('Invalid Word table fields rejected before save; corrected text contract passes; optional offer causes no extra call')
            legacy_tid, result, detail = chat('WORD_LEGACY')
            assert result['status']=='done', result
            assert detail['report']['repairs']==0 and detail['report']['contract_corrections']==1
            assert [h['version'] for h in detail['contract_history']]==[1,2]
            checked('Legacy invalid contract corrected once with full history and no rewrite of the Word file')
            _, result, detail = chat('WORD_IGNORED')
            assert result['status']=='partial' and result['verification']['status']=='invalid_contract', result
            assert not detail['contracts'] and detail['report']['contract_corrections']==1
            checked('Ignoring a rejected checklist cannot turn into a false successful delivery or an endless repair loop')
            _, result, detail = chat('DSML_FINAL', 2)
            assert result['status']=='partial' and '未执行正文中的工具指令' in result['response'], result
            assert [a['name'] for a in result['artifacts']]==['kept.txt']
            assert 'DSML' not in result['response']
            checked('Tool-free budget finalization quarantines raw DSML and preserves the actual saved download')
            _, result, _ = chat('DSML_RETRY')
            assert result['status']=='done' and result['budget']['model_calls']==2 and 'Recovered ordinary' in result['response'], result
            _, result, _ = chat('DSML_STUCK')
            assert result['status']=='partial' and result['budget']['model_calls']==2, result
            observed = request('/fixture/observed', {})
            assert 'DSML' not in json.dumps(observed,ensure_ascii=False), 'Internal markup leaked through live status'
            with closing(sqlite3.connect(sandbox/'data/chat.db')) as c:
                assert not c.execute("SELECT 1 FROM messages WHERE role='ai' AND text LIKE '%DSML%' LIMIT 1").fetchone()
            checked('Malformed plain-text tool output retries at most once and never enters live response or saved assistant messages')
            with sync_playwright() as pw:
                browser = pw.chromium.launch(channel='msedge',headless=True)
                page = browser.new_page(viewport={'width':1440,'height':1000})
                errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
                page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                page.goto(base+'/?topic_id='+legacy_tid)
                page.locator('#pa-intelligence-button').click()
                expect(page.locator('[data-run]')).to_have_count(1)
                page.locator('[data-run] > summary').click()
                expect(page.locator('.ix-run-detail')).to_contain_text('清单版本与纠错记录')
                page.get_by_text('清单版本与纠错记录',exact=True).click()
                expect(page.locator('.ix-run-detail')).to_contain_text('v2')
                page.locator('.ix-traces > summary').click()
                expect(page.locator('.ix-trace-text').first).to_contain_text('TRACE_END')
                page.screenshot(path=str(output/'delivery-guards.png'))
                assert not errors,errors
                browser.close()
            checked('Browser exposes checklist correction history and retained requirements without script errors')
        finally:
            if process.poll() is None:
                try:
                    request('/fixture/stop',{}); process.wait(timeout=8)
                except (OSError,subprocess.TimeoutExpired):
                    if os.name=='nt': subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
                    else: process.terminate()
                    process.wait(timeout=15)


def main():
    output=ROOT/'artifacts/local';output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-delivery-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','node_modules','__pycache__','*.pyc',
            'ai_downloads','model_config.json','custom_providers.json','intelligence_config.json','lab_config.json','personal_config.json'))
        run(sandbox,output)


if __name__=='__main__': main()
