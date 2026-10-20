"""Real local HTTP + Edge acceptance, fake model/Jev, isolated database/files."""
import concurrent.futures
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
FIXTURE = r'''
from pathlib import Path
import json, threading, http.server
Path('data').mkdir(exist_ok=True)
Path('model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture-original','api_key':'fixture','max_tokens':4096}),encoding='utf-8')
Path('personal_config.json').write_text(json.dumps({'max_model_calls':60,'max_total_tokens':600000,'max_seconds':900}),encoding='utf-8')
import server, app
from tools.task_context import get_current_topic
original_create=server.create_server
original_post=server.Handler.do_POST
servers=[]
def create(*args,**kwargs):
    http=original_create(*args,**kwargs);servers.append(http);return http
def post(handler):
    if handler.path=='/fixture/stop':
        handler._json(200,{'stopping':True})
        threading.Thread(target=servers[0].shutdown,daemon=True).start()
    else: original_post(handler)
server.create_server=create
server.Handler.do_POST=post
class Jev(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        assert self.path=='/v1/systemone'
        answers={}
        for name,q in body['questions'].items():
            selected='engineer' if name=='role' else 'complex'
            probs={k:.97 if k==selected else .03/(len(q['criteria'])-1) for k in q['criteria']}
            answers[name]={'type':'choice','choice':selected,'confidence':.97,'probabilities':probs}
        data={'model':'jev-fixture','answers':answers,'usage':{'input_tokens':120,'output_tokens':0}}
        if 'BAD_JEV' in body['state']['request']:data={'bad':'response'}
        raw=json.dumps(data).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(raw)
jev=http.server.ThreadingHTTPServer(('127.0.0.1',0),Jev)
threading.Thread(target=jev.serve_forever,daemon=True).start()
Path('jev-port.json').write_text(json.dumps(jev.server_address[1]))
def code(correct):
    return "from openpyxl import Workbook\nw=Workbook()\ns=w.active\ns.title='Grades'\ns.append(['name','score'])\ns.append(['Ada',90])\n"+("s.append(['Lin',80])\n" if correct else '')+"w.save('grades.xlsx')\nw.close()\n"
def stream(config,messages,tools=None,**kwargs):
    user='\n'.join(str(m.get('content','')) for m in messages if m['role']=='user')
    if config.model=='fixture-economy' and 'FAIL_ECONOMY' in user or config.model=='fixture-fast' and 'FAIL_FAST' in user:
        yield {'type':'error','error':'HTTP 429: fixture unavailable'}
        return
    tid=get_current_topic()
    count=sum(1 for m in messages if m.get('tool_calls'))
    if 'make workbook' not in user:
        yield {'type':'text_delta','delta':'你好，今天一起做点什么？'}
        yield {'type':'done','finish_reason':'stop','usage':{'prompt_tokens':120,'completion_tokens':20}}
        return
    steps=[('delivery_check',{'action':'declare','spec':{'path':'grades.xlsx','sheets':['Grades'],'columns':['name','score'],'min_rows':2,'max_rows':2,'evidence':'make workbook'}}),
           ('write_file',{'path':'make.py','content':code(False)}),('run_python',{'path':'make.py'})]
    repair='[程序验收反馈]' in user
    if repair and 'FAIL_FILE' not in user:
        steps += [('write_file',{'path':'make.py','content':code(True)}),('run_python',{'path':'make.py'}),
                  ('delivery_check',{'action':'verify'}),('experience_note',{'title':'Excel delivery checks','content':'For generated workbooks, check required sheets, columns and rows. This does not recalculate formulas.','tags':['excel','workbook']})]
    if count<len(steps):
        name,args=steps[count]
        assert tools
        yield {'type':'tool_call','tool_call_id':f'call_{tid}_{count}','tool_name':name,'arguments':args}
        finish='tool_calls'
    else:
        yield {'type':'text_delta','delta':'Workbook generated.'}
        finish='stop'
    yield {'type':'done','finish_reason':finish,'usage':{'prompt_tokens':1500,'completion_tokens':120}}
server.chat_stream_cached=stream
app.main()
'''


def run(sandbox, output):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    base=f'http://127.0.0.1:{port}'
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    report={'isolated':True,'model':'deterministic fixture','jev':'loopback wire-protocol fixture','checks':[]}
    def request(path,data=None):
        req=urllib.request.Request(base+path,data=None if data is None else json.dumps(data,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
        with opener.open(req,timeout=90) as r:return json.load(r)
    def checked(message):
        report['checks'].append(message)
        (output/'intelligence-smoke.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        print(message,flush=True)
    def state(tid):return request('/api/intelligence/state?topic_id='+tid)
    def chat(tid,text,rid):return request('/api/chat',{'topic_id':tid,'message':text,'request_id':rid})
    (sandbox/'intelligence_fixture.py').write_text(FIXTURE,encoding='utf-8')
    with (output/'intelligence-smoke.log').open('w',encoding='utf-8') as log:
        process=subprocess.Popen([sys.executable,'-u','intelligence_fixture.py','--port',str(port)],cwd=sandbox,stdout=log,stderr=subprocess.STDOUT,
                                 creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
        try:
            deadline=time.monotonic()+45
            while time.monotonic()<deadline:
                try:request('/api/health');break
                except OSError:
                    assert process.poll() is None,'Fixture exited; see intelligence-smoke.log'
                    time.sleep(.2)
            else:raise AssertionError('Startup timeout')
            a=request('/api/topic/new',{'agent_id':'engineer'})['id']
            b=request('/api/topic/new',{'agent_id':'general'})['id']
            first=chat(b,'你好','hello-1')
            assert first['status']=='done'
            assert first['verification']['status']=='not_applicable'
            assert state(b)['runs'][0]['status']=='done'
            checked('Unconfigured intelligence preserves normal chat and original model')
            cfg=request('/api/intelligence/config')
            request('/api/intelligence/config',{'expected_revision':cfg['revision'],'config':{'routing':'active','fast':{'model':'fixture-fast'},'strong':{'model':'fixture-strong'}}})
            chat(b,'你好','hello-2')
            rid=state(b)['runs'][0]['id']
            detail=request('/api/intelligence/run?topic_id='+b+'&id='+rid)
            assert next(e['data']['model'] for e in detail['events'] if e['kind']=='model_call')=='fixture-fast'
            checked('Active routing uses configured fast model and records actual model usage')
            cfg=request('/api/intelligence/config')
            request('/api/intelligence/config',{'expected_revision':cfg['revision'],'config':{
                'economy':{'model':'fixture-economy','provider':'dashscope','base_url':'https://fixture.invalid','api_key_env':''}}})
            result=chat(b,'你好','economy-missing-key')
            detail=request('/api/intelligence/run?topic_id='+b+'&id='+result['intelligence_run_id'])
            call=next(e['data'] for e in detail['events'] if e['kind']=='model_call')
            assert call['selected']=='fast' and call['fallbacks'][0]['reason']=='missing_credentials'
            cfg=request('/api/intelligence/config')
            request('/api/intelligence/config',{'expected_revision':cfg['revision'],'config':{'economy':{'api_key':'fixture-economy-key'}}})
            for suffix,expected in [('', ['economy']),(' FAIL_ECONOMY',['economy','fast']),(' FAIL_ECONOMY FAIL_FAST',['economy','fast','strong'])]:
                tid=request('/api/topic/new',{'agent_id':'general'})['id']
                result=chat(tid,'你好'+suffix,'route-fallback')
                detail=request('/api/intelligence/run?topic_id='+tid+'&id='+result['intelligence_run_id'])
                calls=[e['data'] for e in detail['events'] if e['kind']=='model_call']
                assert result['status']=='done',result
                assert [c['selected'] for c in calls]==expected,calls
                assert result['budget']['model_calls']==len(expected)
            checked('Economy credentials are optional; HTTP failures escalate economy -> fast -> strong within the same budget')
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                work=pool.submit(chat,a,'工程任务 make workbook REPAIR_FILE','repair-1')
                casual=pool.submit(chat,b,'你好','hello-3')
                repaired,other=work.result(),casual.result()
            assert other['topic_id']==b and repaired['topic_id']==a
            assert repaired['status']=='done',repaired
            assert repaired['verification']['status']=='contract_pass',repaired['verification']
            detail=request('/api/intelligence/run?topic_id='+a+'&id='+repaired['intelligence_run_id'])
            assert detail['report']['repairs']==1
            assert all(e['data']['model']=='fixture-strong' for e in detail['events'] if e['kind']=='model_call')
            assert any(e['kind']=='verification' and e['data']['status']=='failed' for e in detail['events'])
            assert len(state(a)['notes'])==1 and state(a)['notes'][0]['status']=='candidate'
            assert not state(b)['notes']
            before=len(state(a)['runs'])
            replay=chat(a,'工程任务 make workbook REPAIR_FILE','repair-1')
            assert replay['assistant_message_id']==repaired['assistant_message_id'] and len(state(a)['runs'])==before
            checked('Concurrent chats stay isolated; real workbook is repaired once, verified and replayed idempotently')
            c=request('/api/topic/new',{'agent_id':'engineer'})['id']
            failed=chat(c,'工程任务 make workbook FAIL_FILE','fail-1')
            assert failed['status']=='partial' and failed['verification']['status']=='failed'
            assert state(c)['runs'][0]['report']['repairs']==1
            checked('Unrepaired artifact returns partial status with bounded retry and preserved download')
            cfg=request('/api/intelligence/config')
            jev_port=json.loads((sandbox/'jev-port.json').read_text())
            request('/api/intelligence/config',{'expected_revision':cfg['revision'],'config':{'jev':{'enabled':True,'api_key':'fixture-jev','base_url':f'http://127.0.0.1:{jev_port}'}}})
            result=chat(b,'请帮我拿个主意','jev-ok')
            detail=request('/api/intelligence/run?topic_id='+b+'&id='+result['intelligence_run_id'])
            assert next(e['data']['status'] for e in detail['events'] if e['kind']=='decision')=='ok'
            assert result['budget']['model_calls']==2
            result=chat(b,'请帮我拿个主意 BAD_JEV','jev-bad')
            detail=request('/api/intelligence/run?topic_id='+b+'&id='+result['intelligence_run_id'])
            assert next(e['data']['status'] for e in detail['events'] if e['kind']=='decision')=='fallback'
            assert result['status']=='done'
            checked('Jev wire integration counts shared budget and malformed responses fall back to normal chat')
            with sync_playwright() as pw:
                browser=pw.chromium.launch(channel='msedge',headless=True)
                page=browser.new_page(viewport={'width':1440,'height':1050})
                errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                page.goto(base+'/?topic_id='+a)
                expect(page.locator('#pa-intelligence-button')).to_be_visible()
                page.locator('#pa-intelligence-button').click()
                expect(page.locator('[data-run]')).to_have_count(1)
                page.locator('[data-run] summary').click()
                expect(page.locator('.ix-run-detail')).to_contain_text('fixture-strong')
                page.locator('[data-tab="notes"]').click()
                expect(page.locator('[data-note]')).to_have_count(1)
                page.locator('[data-approve]').click()
                expect(page.locator('[data-note] .ix-badge')).to_contain_text('已启用')
                page.locator('[data-history]').click()
                expect(page.locator('.ix-notice')).to_contain_text('v2')
                page.locator('[data-tab="config"]').click()
                expect(page.locator('[name="routing"]')).to_have_value('active')
                expect(page.locator('[name="jev.api_key"]')).to_have_value('')
                expect(page.locator('[name="economy.api_key"]')).to_have_value('')
                page.locator('#ix-qwen-preset').click()
                expect(page.locator('[name="economy.model"]')).to_have_value('qwen3.7-flash')
                page.locator('[name="economy.api_key"]').fill('fixture-replacement-qwen')
                page.locator('[name="routing"]').select_option('shadow')
                page.locator('[name="jev.enabled"]').uncheck()
                page.locator('#ix-config-form button[type="submit"]').click()
                expect(page.locator('[name="routing"]')).to_have_value('shadow')
                assert request('/api/intelligence/config')['jev']['has_api_key']
                saved=request('/api/intelligence/config')
                assert saved['economy']['has_api_key'] and saved['economy']['provider']=='dashscope'
                assert 'fixture-replacement-qwen' not in json.dumps(saved)
                assert json.loads((sandbox/'intelligence_config.json').read_text(encoding='utf-8'))['economy']['api_key']=='fixture-replacement-qwen'
                expect(page.locator('[name="economy.api_key"]')).to_have_value('')
                page.locator('[data-tab="prompts"]').click()
                expect(page.locator('.ix-empty')).to_contain_text('还没有')
                page.locator('#ix-prompt-reset').click()
                expect(page.locator('#ix-prompt-reset')).to_be_enabled()
                page.locator('[data-tab="notes"]').click()
                expect(page.locator('[data-note] .ix-badge')).to_contain_text('已启用')
                note=page.locator('[data-note]')
                note.locator('details summary').click()
                note.locator('[data-expiry]').fill(time.strftime('%Y-%m-%dT%H:%M',time.localtime(time.time()+86400*30)))
                note.locator('[data-review="active"]').click()
                expect(page.locator('[data-note] .ix-badge')).to_contain_text('v3')
                assert request('/api/intelligence/state?topic_id='+a)['notes'][0]['expires']
                page.screenshot(path=str(output/'intelligence-desktop.png'),animations='disabled')
                page.set_viewport_size({'width':390,'height':844})
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
                page.screenshot(path=str(output/'intelligence-mobile.png'),animations='disabled')
                page.locator('#ix-close').click()
                page.set_viewport_size({'width':1440,'height':1050})
                page.locator('#pa-intelligence-button').click()
                page.evaluate('id => switchTopic(id)',b)
                expect(page.locator('#intelligence-dialog')).not_to_be_visible()
                page.locator('#pa-intelligence-button').click()
                page.locator('[data-tab="notes"]').click()
                expect(page.locator('[data-note]')).to_have_count(0)
                assert not errors,errors
                browser.close()
            checked('Desktop/mobile controls save safely; review is scoped, secret inputs stay blank, topic switch closes old panel')
        finally:
            if process.poll() is None:
                try:
                    request('/fixture/stop',{})
                    process.wait(timeout=8)
                except (OSError, subprocess.TimeoutExpired):
                    if os.name=='nt':subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
                    else:process.terminate()
                    process.wait(timeout=15)


def main():
    output=ROOT/'artifacts/local';output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-intelligence-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','node_modules','__pycache__','*.pyc',
            'ai_downloads','model_config.json','custom_providers.json','intelligence_config.json','lab_config.json','personal_config.json'))
        run(sandbox,output)


if __name__=='__main__':main()
