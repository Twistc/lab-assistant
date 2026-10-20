"""Isolated HTTP/Edge regression for task planning and tool-discovery loops.

Default uses a deterministic model with real tool dispatch, SQLite and UI.
--live repeats only the user's planning request against configured providers.
"""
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

ROOT = Path(__file__).resolve().parents[1]
REQUEST = '''请帮我完成一个学生成绩统计小项目，使用 Python 标准库即可：

1. 生成 students.csv，包含20名虚构学生的姓名、语文、数学、英语成绩。
2. 编写 stats.py，计算每位学生的总分、平均分，以及各科班级平均分。
3. 运行脚本，生成 report.md 统计报告。
4. 核对计算结果，检查生成的文件并交付。

任务依赖：
第1步和第2步可以分别准备；
第3步依赖第1、2步完成；
第4步依赖第3步完成。

现在先只做任务规划：请实际调用 create_task，把任务节点和依赖登记到当前对话的系统任务图中。
登记成功后告诉我，等待我回复“开始执行”，再实际生成文件。'''
FIXTURE = r'''
import json,threading
from pathlib import Path
Path('data').mkdir(exist_ok=True)
import server,app
from tools.task_context import get_current_topic
from intelligence.runtime import Turn
from tools.capabilities import MARKER,END,tool_name
instances=[]
original_create=server.create_server
original_post=server.Handler.do_POST
def create(*args,**kwargs):
    httpd=original_create(*args,**kwargs);instances.append(httpd);return httpd
def post(handler):
    if handler.path=='/fixture/stop':
        handler._json(200,{'ok':True})
        threading.Thread(target=instances[0].shutdown,daemon=True).start()
    else:original_post(handler)
server.create_server=create
server.Handler.do_POST=post
if not LIVE:
    original_tools=Turn.request_tools
    def request_tools(self,tools):
        result=original_tools(self,tools)
        return [t for t in result if tool_name(t)!='create_task'] if 'HIDDEN_CASE' in self.text else result
    Turn.request_tools=request_tools
    counts={}
    nodes=[{'id':'data','task':'Generate students.csv','dependencies':[]},
           {'id':'script','task':'Write stats.py','dependencies':[]},
           {'id':'run','task':'Run stats.py and generate report.md','dependencies':['data','script']},
           {'id':'check','task':'Check calculations and deliver files','dependencies':['run']}]
    def stream(config,messages,tools=None,**kwargs):
        tid=get_current_topic();n=counts.get(tid,0);counts[tid]=n+1
        user='\n'.join(str(m.get('content','')) for m in messages if m['role']=='user')
        manifest=messages[0]['content'].split(MARKER)[-1].split(END)[0]
        direct=manifest.splitlines()[1].partition(chr(0xff1a))[2]
        if tools:
            assert set(direct.split(', '))=={tool_name(t) for t in tools}, (direct,tools)
        if not tools:
            assert 'create_task' not in direct
            text='Tool discovery stopped without completing the task.';action=None
        elif 'DISCOVERY_STALL' in user:
            groups=['task_management','task_dag_advanced','memory_advanced','rules_engine','mindmap_advanced','misc','domain_book']
            action=('discover_tools',{'group':groups[min(n,6)]});text=''
        else:
            create_args={'request':'Student statistics project','nodes':nodes}
            sequence=([('discover_tools',{'name':'create_task'}),('execute_advanced_tool',{'name':'create_task','args':create_args})]
                      if 'HIDDEN_CASE' in user else [('create_task',create_args)])
            sequence.append(('get_task_dag',{}))
            action=sequence[n] if n<len(sequence) else None
            text='PLAN_SAVED: waiting for confirmation. No deliverable files were generated.'
        if action:
            name,args=action
            assert name in {tool_name(t) for t in tools}, name
            yield {'type':'tool_call','tool_call_id':f'fixture_{tid}_{n}','tool_name':name,'arguments':args}
        else:yield {'type':'text_delta','delta':text}
        yield {'type':'done','finish_reason':'tool_calls' if action else 'stop',
               'usage':{'prompt_tokens':1200,'completion_tokens':200}}
    server.chat_stream_cached=stream
app.main()
'''


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--live',action='store_true')
    args=parser.parse_args()
    output=ROOT/'artifacts/local/tool-capabilities-20261017'
    output.mkdir(parents=True,exist_ok=True)
    mode='live' if args.live else 'http'
    report={'mode':mode,'isolated':True,'checks':[],'cases':[]}
    def save():
        (output/f'{mode}.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    def checked(name):
        report['checks'].append(name);save();print(name,flush=True)
    with tempfile.TemporaryDirectory(prefix='lab-tool-capabilities-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs','models','node_modules',
            '__pycache__','*.pyc','*_config.json','custom_providers.json','.env'))
        if args.live:
            for name in ('model_config.json','intelligence_config.json'):
                shutil.copy2(ROOT/name,sandbox/name)
        else:
            (sandbox/'model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture','api_key':'fixture',
                'thinking':'enabled','max_tokens':4096}),encoding='utf-8')
            (sandbox/'intelligence_config.json').write_text(json.dumps({'routing':'off','jev':{'enabled':False},
                'debug':{'enabled':True,'request_reasoning':False}}),encoding='utf-8')
        (sandbox/'personal_config.json').write_text(json.dumps({'max_model_calls':12,'max_total_tokens':120000,'max_seconds':150}),encoding='utf-8')
        (sandbox/'capabilities_fixture.py').write_text('LIVE='+repr(args.live)+'\n'+FIXTURE,encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
        base=f'http://127.0.0.1:{port}'
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path,data=None,timeout=15):
            req=urllib.request.Request(base+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=timeout) as res:return json.load(res)
        with (output/f'{mode}.log').open('w',encoding='utf-8') as log:
            process=subprocess.Popen([sys.executable,'-u','capabilities_fixture.py','--port',str(port)],cwd=sandbox,
                stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                deadline=time.monotonic()+40
                while True:
                    try:request('/api/health');break
                    except OSError:
                        assert process.poll() is None and time.monotonic()<deadline, 'Fixture startup failed'
                        time.sleep(.2)
                modes=['PLAN_CASE'] if args.live else ['PLAN_CASE','HIDDEN_CASE','DISCOVERY_STALL']
                for case in modes:
                    tid=request('/api/topic/new',{'agent_id':'general'})['id']
                    message=REQUEST if args.live else ('Find tools for an operation: DISCOVERY_STALL' if case=='DISCOVERY_STALL' else REQUEST+'\n'+case)
                    started=time.monotonic()
                    result=request('/api/chat',{'topic_id':tid,'request_id':case,'message':message},timeout=210)
                    graph=request('/api/topic/'+tid+'/dag')
                    row={'case':case,'topic_id':tid,'seconds':round(time.monotonic()-started,3),'result':result,'graph':graph}
                    report['cases'].append(row);save()
                    if case=='DISCOVERY_STALL':
                        assert result['status']=='partial',result
                        assert result['budget']['model_calls']<=8,result['budget']
                        assert not graph.get('task'),graph
                        checked('Unproductive discovery stops within eight model calls, including its final explanation')
                        continue
                    assert result['status']=='done',result
                    assert not result.get('artifacts'),result.get('artifacts')
                    assert graph.get('task'),graph
                    tree=request('/api/task/'+graph['task']['id']+'/tree')
                    nodes=[n for n in tree['nodes'] if n.get('parent_id')]
                    row['nodes']=nodes;save()
                    assert len(nodes)==4,nodes
                    assert sorted(len(json.loads(n['dependencies'])) for n in nodes)==[0,0,1,2],nodes
                    assert all(n['status']=='pending' for n in nodes),nodes
                    node_ids={n['id'] for n in nodes}
                    assert len([e for e in graph['x6']['edges'] if e['source'] in node_ids and e['target'] in node_ids])==3,graph
                    checked(case+': four persisted steps, parallel dependencies and no premature file execution')
                from playwright.sync_api import sync_playwright
                with sync_playwright() as pw:
                    browser=pw.chromium.launch(channel='msedge',headless=True)
                    page=browser.new_page(viewport={'width':1440,'height':1000})
                    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
                    page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                    tid=report['cases'][0]['topic_id']
                    page.goto(base+'/?topic_id='+tid)
                    page.wait_for_function('tid => currentTopic?.id === tid',arg=tid)
                    page.locator('#topicTitleText').click()
                    page.wait_for_function('() => typeof _fcGraph !== "undefined" && _fcGraph && _fcGraph.getNodes().length === 5')
                    page.screenshot(path=str(output/f'{mode}-dag.png'))
                    assert not errors,errors
                    browser.close()
                checked('Edge: clicking the chat title renders the saved task graph with five nodes including its root')
            finally:
                if process.poll() is None:
                    try:request('/fixture/stop',{});process.wait(timeout=8)
                    except (OSError,subprocess.TimeoutExpired):
                        process.terminate();process.wait(timeout=15)
    save()


if __name__=='__main__':main()
