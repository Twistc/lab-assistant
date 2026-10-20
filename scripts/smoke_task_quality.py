"""Isolated HTTP/browser exercise of search -> document -> review -> repair -> delivery."""
import argparse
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

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = '''import json,time
from pathlib import Path
Path('data').mkdir(exist_ok=True)
import server,app,llm
import tools.web_search as search
import tools.web_fetch as fetch
from tools.registry import _tools

SOURCE='国家统计公报。' * 20 + '2025年软件业务收入增长13.2%。'
TITLE='计算机2026年就业情况'
WRONG=TITLE+'\\n\\n计算机行业招聘需求增长13.2%。'
RIGHT=TITLE+'\\n\\n2025年软件业务收入增长13.2%。\\n\\n目前缺少直接的2026年招聘数据，产业收入增长不能用于推断招聘或薪资增长。'
HOMEWORK=False
if HOMEWORK:
    TITLE='这几年计算机的毕业生薪资情况'
    WRONG=TITLE+'\\n\\n一线城市本科毕业生起薪普遍在八千元到一万二千元，硕士毕业生普遍在一万五千元以上。'
    RIGHT=TITLE+'\\n\\n本轮尚未读取可靠的薪资调查，无法确定具体起薪范围。建议比较同一年份、同一城市、同一岗位的调查样本，再区分基本工资与总包。'

def search_one(engine,query,n,timeout=3):
    if HOMEWORK:return [],None
    return ([{'title':'2026年百科','snippet':'平年节日','url':'https://example.org/year'}] if engine=='bing' else
            [{'title':'计算机就业招聘报告','snippet':'软件行业与就业的区别','url':'https://example.org/stats'}]),None
search._search_one=search_one
_tools['web_fetch']['fn']=lambda url:'['+url+']\\n'+SOURCE

def review(config,messages,**kwargs):
    data=json.loads(messages[-1]['content']);source=data['sources'][0]['id'] if data['sources'] else ''
    rows=[]
    for p in data['statements']:
        verdict='insufficient' if '招聘需求增长' in p['text'] else 'supported' if p['text'].startswith('2025年') else 'limitation' if '缺少直接' in p['text'] else 'analysis'
        if HOMEWORK:verdict='analysis'  # Deliberately permissive; source-free report still cannot complete.
        rows.append({'id':p['id'],'verdict':verdict,'reason':'收入不能证明招聘增长' if verdict=='insufficient' else 'fixture',
            'basis':'external_fact' if verdict in ('supported','insufficient') else 'limitation' if verdict=='limitation' else 'advice',
            'checks':dict(subject=True,metric=True,period=True,scope=True),
            'evidence':[{'source_id':source,'quote':'2025年软件业务收入增长13.2%。'}] if verdict=='supported' else []})
    coverage={'status':'partial','basis':'analysis','reason':'尚未回答原题要求的现实情况','missing':['原题的事实资料']}
    yield {'type':'text_delta','delta':json.dumps({'coverage':coverage,'statements':rows},ensure_ascii=False)}
    yield {'type':'done','finish_reason':'stop','usage':{'prompt_tokens':500,'completion_tokens':200}}
llm.chat_stream=review

counter=0
def stream(config,messages,**kwargs):
    global counter
    n=counter;counter+=1
    yield {'type':'thinking_delta','delta':'THOUGHT_'+str(n)+'_END'}
    time.sleep(2)
    actions=[('web_search',{'query':'计算机就业2026'}),('web_fetch',{'url':'https://example.org/stats'}),
             ('write_file',{'path':'report.md','content':WRONG}),None,('write_file',{'path':'report.md','content':RIGHT})]
    if HOMEWORK:actions[1]=('web_search',{'query':'计算机毕业生薪资'})
    action=actions[n] if n<len(actions) else None
    if action:
        name,args=action
        yield {'type':'tool_call','tool_name':name,'tool_call_id':'fixture_'+str(n),'arguments':args}
    else:
        yield {'type':'text_delta','delta':'文档已生成，检查结果见下方。'}
    yield {'type':'done','finish_reason':'tool_calls' if action else 'stop','usage':{'prompt_tokens':1000,'completion_tokens':100}}
server.chat_stream_cached=stream
app.main()
'''


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--live',action='store_true');parser.add_argument('--budget-finalize',action='store_true');parser.add_argument('--homework',action='store_true');args=parser.parse_args()
    if sum((args.live,args.budget_finalize,args.homework))>1:parser.error('Use one scenario at a time')
    mode='live' if args.live else 'finalize' if args.budget_finalize else 'homework' if args.homework else 'http'
    output=ROOT/'artifacts'/'local';output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-quality-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs','models','node_modules','__pycache__','*.pyc','*_config.json'))
        if args.live:
            for name in ('model_config.json','intelligence_config.json'):
                shutil.copy2(ROOT/name,sandbox/name)
            (sandbox/'personal_config.json').write_text(json.dumps({'max_model_calls':18,'max_total_tokens':180000,'max_seconds':300}))
        else:
            fixture=FIXTURE
            if args.homework:fixture=fixture.replace('HOMEWORK=False','HOMEWORK=True')
            if args.budget_finalize:
                fixture=fixture.replace('app.main()', 'from personal.budget import ChatBudget\noriginal_finalize=ChatBudget.should_finalize\nChatBudget.should_finalize=lambda self,n:(self.calls>=6 and n>8000) or original_finalize(self,n)\napp.main()')
            (sandbox/'quality_fixture.py').write_text(fixture,encoding='utf-8')
            (sandbox/'model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture-current','api_key':'fixture-key'}))
            (sandbox/'intelligence_config.json').write_text(json.dumps({'routing':'active','fast':{'model':'fixture-fast'},'strong':{'model':'fixture-strong'},'debug':{'enabled':True,'request_reasoning':True}}))
        with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
        base=f'http://127.0.0.1:{port}'
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path,data=None):
            req=urllib.request.Request(base+path,data=None if data is None else json.dumps(data,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=360) as response:return json.load(response)
        with (output/f'task-quality-{mode}.log').open('w',encoding='utf-8') as log:
            process=subprocess.Popen([sys.executable,'-u','app.py' if args.live else 'quality_fixture.py','--port',str(port)],cwd=sandbox,stdout=log,stderr=subprocess.STDOUT,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                for _ in range(150):
                    try:request('/api/health');break
                    except OSError:
                        if process.poll() is not None:raise RuntimeError('fixture server exited')
                        time.sleep(.2)
                else:raise RuntimeError('fixture startup timeout')
                routing_probe = None
                probe_topic = request('/api/topic/new', {})['id']
                if args.live:
                    probe = request('/api/chat', {'topic_id':probe_topic,'message':'你好','request_id':'quality-fast-probe'})
                    probe_run = request('/api/intelligence/run?topic_id='+probe_topic+'&id='+probe['intelligence_run_id'])
                    routing_probe = {'status':probe['status'], 'calls':[e['data'] for e in probe_run['events'] if e['kind']=='model_call']}
                    assert any(c['selected']=='fast' and c['model']=='deepseek-flash' for c in routing_probe['calls']),routing_probe
                with sync_playwright() as p:
                    browser=p.chromium.launch(channel='msedge',headless=True)
                    context=browser.new_context(viewport={'width':1440,'height':1000},permissions=['clipboard-read','clipboard-write'])
                    page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                    if not args.live:
                        def late_reply(route):
                            response=route.fetch(timeout=360000)
                            page.evaluate("()=>messages.forEach(m=>{if(m.live)m._wdSince=Date.now()-30000})")
                            time.sleep(4)  # Let the existing watchdog/history poll win the race.
                            route.fulfill(response=response)
                        page.route('**/api/chat',late_reply)
                    page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                    page.goto(base)
                    original_clipboard=page.evaluate('navigator.clipboard.readText()')
                    page.locator('#btnNew').click()
                    with page.expect_response(lambda r:r.url.endswith('/api/topic/new') and r.request.method=='POST') as created:
                        page.locator('#agent-start').click()
                    topic=created.value.json()['id']
                    page.wait_for_function('tid=>currentTopic?.id===tid && !window._creatingTopic',arg=topic)
                    prompt=('你可以帮我完成一个作业，然后把文件发给我吗，题目是，这几年计算机的毕业生薪资情况，要求是一千字左右，没有其他要求，其余你可以自由发挥。' if args.homework else
                            '帮我写一个文档，字数两千字以内，文档题目是，计算机2026年就业情况' + ('。请生成可下载的Word文档。' if args.live else ''))
                    page.locator('#msgInput').fill(prompt)
                    with page.expect_response(lambda r:r.url.endswith('/api/chat') and r.request.method=='POST',timeout=360000) as pending:
                        page.locator('#btnSend').click()
                    result=pending.value.json()
                    (output/f'task-quality-{mode}-response.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
                    assert result['topic_id']==topic, 'New-conversation selection did not finish before sending'
                    run=request('/api/intelligence/run?topic_id='+topic+'&id='+result['intelligence_run_id'])
                    (output/f'task-quality-{mode}-run.json').write_text(json.dumps(run,ensure_ascii=False,indent=2),encoding='utf-8')
                    if args.live:
                        dest=output/'task-quality-live-files';dest.mkdir(exist_ok=True)
                        workspace=sandbox/'data'/'missions'/topic/'workspace'
                        for item in result.get('artifacts',[]):
                            source=(workspace/item['name']).resolve()
                            if source.is_relative_to(workspace.resolve()) and source.is_file():shutil.copy2(source,dest/source.name)
                    if not args.live:
                        assert result['status']=='partial',result.get('verification')
                        assert result['verification']['evidence']['status']=='needs_revision',result['verification']
                        assert result['verification']['contract_count']==1
                    page.wait_for_function('tid=>!_sendingTopics[tid]',arg=topic)
                    expected='\n\n'.join(step['text'] for step in result['thinking_steps'])
                    for sync_mode in ('post','incremental','reload'):
                        if sync_mode=='incremental':page.evaluate('async()=>{await loadNewMessages(currentTopic.id);render();}')
                        if sync_mode=='reload':
                            page.reload();page.wait_for_function('tid=>currentTopic?.id===tid',arg=topic)
                        page.evaluate("navigator.clipboard.writeText('fixture-not-copied')")
                        page.locator('.proc-copy').first.click()
                        deadline=time.monotonic()+10
                        copied=''
                        while time.monotonic()<deadline:
                            copied=page.evaluate('navigator.clipboard.readText()').replace('\r\n','\n')
                            if copied==expected:break
                            time.sleep(.1)
                        if copied!=expected:
                            diagnostic=page.evaluate("()=>({buttons:Array.from(document.querySelectorAll('.proc-copy')).map(b=>({text:b.textContent,title:b.title})),messages:messages.map(m=>({role:m.role,type:m.type,id:m.id,uid:m.uid,live:m.live,steps:(m.steps||[]).map(s=>({kind:s.kind,mid:s.mid,chars:(s.text||'').length}))}))})")
                            diagnostic.update(phase=sync_mode,expected_chars=len(expected),clipboard_chars=len(page.evaluate('navigator.clipboard.readText()')))
                            (output/f'task-quality-{mode}-copy-error.json').write_text(json.dumps(diagnostic,ensure_ascii=False,indent=2),encoding='utf-8')
                        assert copied==expected, {'mode':sync_mode,'expected_chars':len(expected),'actual_chars':len(copied)}
                    if not args.live:
                        assert any(e['kind']=='evidence_review' and e['data']['status']=='needs_revision' for e in run['events'])
                        assert len([e for e in run['events'] if e['kind']=='review_call'])==2
                    assert not errors,errors
                    checks=['thinking_copy_after_post_sync_reload','no_javascript_errors']
                    if not args.live:checks+=['search_stopped_without_sources' if args.homework else 'search_relevance_fallback','automatic_constraints_without_declare','unsupported_claim_repair','review_after_revision']
                    if args.homework:
                        assert run['report']['search_progress']['stop_search']
                        assert result['verification']['evidence']['source_count']==0
                        issue_index=next(i for i,e in enumerate(run['events']) if e['kind']=='evidence_review' and e['data']['status']=='needs_revision')
                        repair_call=next(e['data'] for e in run['events'][issue_index+1:] if e['kind']=='model_call' and e['data']['stage']=='chat')
                        assert repair_call['thinking_policy']=='configured'
                        assert not any(k in result['verification']['automatic_requirements'][0] for k in ('min_chars','max_chars'))
                        checks+=['homework_intent_and_no_fake_bounds','preserve_reasoning_during_evidence_repair']
                    if args.budget_finalize:
                        assert any(e['kind']=='model_call' and e['data']['stage']=='finalize' for e in run['events'])
                        checks+=['final_review_before_budget_summary']
                    report={'isolated':True,'mode':mode,'checks':checks,
                        'status':result['status'],'budget':result['budget'],'verification':result['verification'],
                        'model_calls':[e['data'] for e in run['events'] if e['kind']=='model_call'],'events':run['events'],'routing_probe':routing_probe}
                    (output/f'task-quality-{mode}.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
                    page.screenshot(path=str(output/f'task-quality-{mode}.png'),full_page=True)
                    print(json.dumps({'checks':report['checks'],'status':report['status'],'budget':report['budget']},ensure_ascii=False))
                    page.evaluate('text=>navigator.clipboard.writeText(text)',original_clipboard)
                    browser.close()
            finally:
                if os.name=='nt':subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,check=False)
                else:process.terminate()
                try:process.wait(timeout=10)
                except subprocess.TimeoutExpired:process.kill();process.wait(timeout=10)
                # Windows may release SQLite shared-memory handles shortly after exit.
                for sensitive in ('model_config.json','intelligence_config.json'):
                    (sandbox/sensitive).unlink(missing_ok=True)
                data_dir=(sandbox/'data').resolve()
                assert data_dir.is_relative_to(Path(temp).resolve())
                for attempt in range(12):
                    try:
                        if data_dir.exists():shutil.rmtree(data_dir)
                        break
                    except PermissionError:
                        time.sleep(.25)


if __name__=='__main__':main()
