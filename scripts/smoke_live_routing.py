"""Opt-in real Jev/DeepSeek chat and Word checks in a disposable application."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

from docx import Document

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from intelligence.history import read_run
from intelligence.config import load, public
from scripts.smoke_live_delivery import BOOT


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--label', required=True)
    args = parser.parse_args()
    if not args.live or not re.fullmatch(r'[a-z0-9_-]+', args.label):
        parser.error('Use --live and a lowercase alphanumeric label for paid calls')
    output = ROOT/'artifacts/local'/args.label
    output.mkdir(exist_ok=False, parents=True)
    report = {'isolated':True, 'live_jev':True, 'live_deepseek':True, 'cases':[]}
    with tempfile.TemporaryDirectory(prefix='lab-live-routing-') as temp:
        sandbox = Path(temp)/'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs','models',
            'node_modules','__pycache__','*.pyc','*_config.json','custom_providers.json','.env','ai_downloads'))
        for name in ('model_config.json','lab_config.json','search_config.json'):
            if (ROOT/name).exists():
                shutil.copy2(ROOT/name, sandbox/name)
        strategy = load(ROOT)
        if not strategy['economy']['model']:
            strategy['economy'] = json.loads((ROOT/'intelligence_config.example.json').read_text(encoding='utf-8'))['economy']
        strategy.update(routing='active', debug={'enabled':True,'request_reasoning':False})
        dump(sandbox/'intelligence_config.json', strategy)
        report['strategy'] = public(strategy)
        report['qwen_live_available'] = report['strategy']['economy']['has_api_key']
        dump(sandbox/'personal_config.json', {'max_model_calls':20,'max_total_tokens':180000,'max_seconds':240})
        (sandbox/'live_routing_boot.py').write_text(BOOT, encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
        base = f'http://127.0.0.1:{port}'
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path, data=None, timeout=15):
            req = urllib.request.Request(base+path, data=None if data is None else json.dumps(data,ensure_ascii=False).encode(),
                headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=timeout) as response:
                return json.load(response)
        cases = [
            ('greeting', '你好', None),
            ('decision', '请用一句话给我一个周末放松的建议。', None),
            ('word', '生成Word文件，题目是《学习计划》，300字以内，直接写三条通用学习建议，不需要查资料，在当前对话完成。', '学习计划'),
        ]
        with (output/'server.log').open('w',encoding='utf-8') as log:
            process = subprocess.Popen([sys.executable,'-X','utf8','-u','live_routing_boot.py','--port',str(port)],
                cwd=sandbox,stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                deadline=time.monotonic()+45
                while time.monotonic()<deadline:
                    try:
                        request('/api/health'); break
                    except OSError:
                        assert process.poll() is None, 'Isolated app exited'
                        time.sleep(.2)
                else:
                    raise AssertionError('Isolated app startup timeout')
                for name,prompt,title in cases:
                    topic=request('/api/topic/new',{'agent_id':'general'})['id']
                    started=time.monotonic()
                    print('START '+name,flush=True)
                    with ThreadPoolExecutor(max_workers=1) as pool:
                        pending=pool.submit(request,'/api/chat',{'topic_id':topic,'message':prompt,'request_id':'live-routing-'+name},300)
                        last=0
                        while not pending.done():
                            time.sleep(.5)
                            if time.monotonic()-started-last>=15:
                                last=round(time.monotonic()-started)
                                print(json.dumps({'case':name,'elapsed':last}),flush=True)
                        result=pending.result()
                    detail=read_run(request, '/api/intelligence/run?topic_id='+topic+'&id='+result['intelligence_run_id'])
                    dump(output/(name+'-result.json'),result)
                    dump(output/(name+'-run.json'),detail)
                    events=detail['events']
                    calls=[e['data'] for e in events if e['kind']=='model_call']
                    decisions=[e['data'] for e in events if e['kind']=='decision']
                    checks={'done':result.get('status')=='done','nonempty_response':bool(result.get('response','').strip()),
                        'no_provider_error':not any(c['error'] for c in calls),
                        'no_protocol_markup':not any(e['kind']=='invalid_tool_markup' for e in events)}
                    if name=='greeting':
                        checks['rules_skip_jev']=decisions[0]['status']=='rules_sufficient'
                        if report['qwen_live_available']:
                            checks['qwen_used']=calls[0]['selected']=='economy' and calls[0]['provider']=='dashscope' and calls[0]['model']==strategy['economy']['model']
                        else:
                            checks['missing_qwen_falls_back']=calls[0]['selected']=='fast' and any(
                                f['tier']=='economy' and f['reason']=='missing_credentials' for f in calls[0]['fallbacks'])
                    if name=='decision':
                        checks['jev_returned']=decisions[0]['status']=='ok'
                    if title:
                        docs=[]
                        workspace=(sandbox/'data/missions'/topic/'workspace').resolve()
                        for artifact in result.get('artifacts',[]):
                            path=(workspace/artifact['name']).resolve()
                            if path.suffix.lower()!='.docx' or not path.is_relative_to(workspace):
                                continue
                            text=[p.text for p in Document(path).paragraphs if p.text.strip()]
                            docs.append(text)
                            shutil.copy2(path,output/path.name)
                        checks.update(word_readable=bool(docs),exact_title=bool(docs) and docs[0][0]==title,
                            length=bool(docs) and len(re.sub(r'\s','',''.join(docs[0])))<=300,
                            verified=result.get('verification',{}).get('status') in ('basic_pass','contract_pass'),
                            strong_review=any(c['stage']=='review' and c['selected']=='strong' for c in calls))
                    summary={'case':name,'status':result.get('status'),'checks':checks,'decisions':decisions,'calls':calls,
                        'invalid_tool_argument_calls':sum('__lab_invalid_tool_arguments__' in tc.get('arguments',{})
                            for t in detail.get('traces',[]) for tc in t.get('tool_calls',[])),
                        'budget':result.get('budget'),'elapsed':round(time.monotonic()-started,2)}
                    report['cases'].append(summary); dump(output/'summary.json',report)
                    print(json.dumps({'case':name,'status':summary['status'],'checks':checks,'elapsed':summary['elapsed']},ensure_ascii=False),flush=True)
            finally:
                if process.poll() is None:
                    try:
                        request('/fixture/stop',{}); process.wait(timeout=10)
                    except (OSError,subprocess.TimeoutExpired):
                        process.terminate(); process.wait(timeout=15)
                for name in ('model_config.json','intelligence_config.json','search_config.json'):
                    (sandbox/name).unlink(missing_ok=True)
    assert all(all(c['checks'].values()) for c in report['cases']) and len(report['cases'])==len(cases), 'Inspect preserved live results'


if __name__=='__main__':
    main()
