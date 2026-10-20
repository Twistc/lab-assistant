"""Opt-in, bounded real-provider Word/debug reproduction in an isolated app."""
import argparse
from concurrent.futures import ThreadPoolExecutor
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

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from intelligence.history import read_run
from intelligence.config import DEFAULTS

BOOT=r'''
import threading
import server,app
servers=[]
create=server.create_server
post=server.Handler.do_POST
def make(*a,**k):
    h=create(*a,**k);servers.append(h);return h
def stop(h):
    if h.path=='/fixture/stop':
        h._json(200,{'stopping':True})
        threading.Thread(target=servers[0].shutdown,daemon=True).start()
    else:post(h)
server.create_server=make
server.Handler.do_POST=stop
app.main()
'''


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--live',action='store_true',help='Allow bounded paid calls to the configured provider')
    if not parser.parse_args().live:
        parser.error('Specify --live to use the configured provider')
    output=ROOT/'artifacts/local';output.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-live-delivery-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','node_modules','__pycache__','*.pyc',
            'ai_downloads','model_config.json','custom_providers.json','intelligence_config.json','lab_config.json','personal_config.json'))
        # Read/write credentials only inside the disposable configuration; never print them.
        cfg=json.loads((ROOT/'model_config.json').read_text(encoding='utf-8'))
        cfg['max_tokens']=8192
        (sandbox/'model_config.json').write_text(json.dumps(cfg,ensure_ascii=False),encoding='utf-8')
        strategy=json.loads(json.dumps(DEFAULTS))
        strategy.update(routing='off',debug={'enabled':True,'request_reasoning':True})
        (sandbox/'intelligence_config.json').write_text(json.dumps(strategy),encoding='utf-8')
        (sandbox/'personal_config.json').write_text(json.dumps({'max_model_calls':20,'max_total_tokens':200000,'max_seconds':240}),encoding='utf-8')
        (sandbox/'live_fixture.py').write_text(BOOT,encoding='utf-8')
        with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
        base=f'http://127.0.0.1:{port}'
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path,data=None,timeout=10):
            req=urllib.request.Request(base+path,data=None if data is None else json.dumps(data,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=timeout) as response:return json.load(response)
        with (output/'live-delivery-debug.log').open('w',encoding='utf-8') as log:
            process=subprocess.Popen([sys.executable,'-X','utf8','-u','live_fixture.py','--port',str(port)],cwd=sandbox,stdout=log,stderr=subprocess.STDOUT,
                                     creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                deadline=time.monotonic()+45
                while time.monotonic()<deadline:
                    try:request('/api/health');break
                    except OSError:
                        assert process.poll() is None,'Fixture exited'
                        time.sleep(.2)
                topic=request('/api/topic/new',{'agent_id':'general'})['id']
                prompt='你可以帮我完成一个作业，然后把文件发给我吗，题目是，关于巴洛克时期西方的文化思想演变，一千字，没有其他要求'
                print('Started one isolated real-provider Word task with reasoning enabled.',flush=True)
                with ThreadPoolExecutor(max_workers=1) as pool:
                    future=pool.submit(request,'/api/chat',{'topic_id':topic,'request_id':'live-delivery-debug','message':prompt},300)
                    while not future.done():
                        time.sleep(10)
                        if future.done():break
                        state=request('/api/intelligence/state?topic_id='+topic)
                        if state['runs']:
                            detail=read_run(request, '/api/intelligence/run?topic_id='+topic+'&id='+state['runs'][0]['id'])
                            print(json.dumps({'completed_calls':len(detail['traces']),'reasoning_chars':sum(len(t['reasoning']) for t in detail['traces'])}),flush=True)
                    result=future.result()
                detail=read_run(request, '/api/intelligence/run?topic_id='+topic+'&id='+result['intelligence_run_id'])
                summary={k:result.get(k) for k in ('status','verification','budget','artifacts')}
                summary.update(reasoning_chars=[len(t['reasoning']) for t in detail['traces']],
                               protocol_blocks=sum(t['markup_blocked'] for t in detail['traces']),
                               response=result.get('response',''))
                (output/'live-delivery-debug.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
                (output/'live-delivery-trace.json').write_text(json.dumps(detail,ensure_ascii=False,indent=2),encoding='utf-8')
                workspace=sandbox/'data/missions'/topic/'workspace'
                if workspace.exists():shutil.copytree(workspace,output/'live-delivery-files',dirs_exist_ok=True)
                print(json.dumps({'status':result.get('status'),'verification':result.get('verification',{}).get('status'),
                    'budget':result.get('budget'),'reasoning_chars':summary['reasoning_chars'],'protocol_blocks':summary['protocol_blocks'],
                    'files':[a['name'] for a in result.get('artifacts',[])]},ensure_ascii=False),flush=True)
                assert result.get('status')=='done', 'Real-provider task did not finish normally; inspect local report'
                assert any(a['name'].endswith('.docx') for a in result.get('artifacts',[])), 'No Word deliverable'
                assert any(summary['reasoning_chars']), 'Provider returned no reasoning'
                assert not summary['protocol_blocks'], 'Provider emitted malformed tool syntax'
            finally:
                if process.poll() is None:
                    try:request('/fixture/stop',{});process.wait(timeout=8)
                    except (OSError,subprocess.TimeoutExpired):
                        if os.name=='nt':subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
                        else:process.terminate()
                        process.wait(timeout=15)


if __name__=='__main__':main()
