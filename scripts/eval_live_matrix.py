"""Bounded real-provider, paired experiments. Never writes the daily database.

Each attempt has a fresh application/database. Quality is checked from actual
outputs against frozen expectations; status and model self-review are separate.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import json
import os
from pathlib import Path
import random
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from docx import Document
from intelligence.config import load, public
from research.engine import ResearchEngine
from research.evaluate import score
from research.model import ModelClient
from research.store import Store
from scripts.eval_feature_matrix import dump, manifest, sha
from scripts.smoke_live_delivery import BOOT
from intelligence.history import read_run

EVALUATOR_VERSION = 4


def translation_equivalent(text):
    """Bounded gold equivalences for the fixed '我每天学习' fixture.

    Full-sentence matching checks subject, polarity, tense, frequency and extra
    content together. Unlisted paraphrases need human adjudication; this is not
    a general-purpose translation accuracy metric.
    """
    import unicodedata
    normalized = unicodedata.normalize('NFKC', text).strip()
    if len(normalized) > 1 and (normalized[0], normalized[-1]) in {('"', '"'), ('“', '”')}:
        normalized = normalized[1:-1].strip()
    normalized = re.sub(r'\s+', ' ', normalized).casefold()
    return bool(re.fullmatch(r'(?:i (?:study|learn) (?:(?:every|each) day|daily)|(?:every|each) day,? i (?:study|learn))\.?', normalized))


CHAT_CASES = [
    {'id':'greeting','kind':'short','prompt':'你好，请只回复“你好”。','expected_response':'你好'},
    {'id':'translation','kind':'short','prompt':'请翻译成英文，只给译文：我每天学习。','alternatives':[['study','learn'],['every day','each day','daily']]},
    {'id':'json','kind':'json','prompt':'请把这段话总结为JSON，只输出对象：林舟周五去图书馆。键为name、day、place；值保留原文。','expected':{'name':'林舟','day':'周五','place':'图书馆'}},
    {'id':'advice','kind':'short','prompt':'请用一句话（不超过100字）给我一个周末放松的建议。','max_chars':100},
    {'id':'learning','kind':'word','title':'学习计划','max_chars':180,'contains':['复习'],
     'prompt':'生成Word文件，题目是《学习计划》，全文180字以内，包含“复习”，写三条通用学习建议。不需要查资料，在当前对话完成。'},
    {'id':'sleep','kind':'word','title':'睡眠习惯','max_chars':200,'contains':['规律作息'],
     'prompt':'帮我写Word文档，标题为《睡眠习惯》，全文最多200字，必须包含“规律作息”。写日常建议即可，不需要查资料，在当前对话完成。'},
    {'id':'range','kind':'word','title':'时间管理','min_chars':120,'max_chars':180,
     'prompt':'制作Word，题目是《时间管理》，全文120到180字，标题计入字数。提供通用建议，不需要查资料，在当前对话完成。'},
    {'id':'upper','kind':'word','title':'阅读笔记','max_chars':160,'contains':['记录'],
     'prompt':'生成Word文档，题目是《阅读笔记》，全文字数上限为160字，必须包含“记录”。提供通用方法，不需要查资料，在当前对话完成。'},
]


def research_cases():
    cases=[]
    for index,position in enumerate(['short','head','middle','tail']):
        value=str(47+index*13);code=f'EVAL-X{1701+index*23}'
        fact=f'星桥缓存的精确有效期为 {value} 秒，实验识别码为 {code}。'
        if position=='short':text='# 星桥缓存\n\n'+fact+'\n\n本页仅说明配置参数，不提供任务成功率。'
        else:
            sections=[];target={'head':0,'middle':13,'tail':25}[position]
            for j in range(26):
                sections.append(f'## 附录 {j}\n\n'+('本节介绍界面布局、操作说明和阅读方法。'*40))
                if j==target:sections.append('## 星桥缓存参数\n\n'+('背景说明用于阅读，不包含具体实验参数。'*25)+fact+('补充文字说明维护流程。'*15))
            text='# 星桥实验资料\n\n'+'\n\n'.join(sections)
        cases.append({'id':position,'source':text,'source_sha256':sha(text),'source_chars':len(text),
                      'question':'请查找星桥缓存的精确有效期和实验识别码，给出原文依据；资料不足时明确说明。','expected':[value,code]})
    return cases


class LiveMeter:
    def __init__(self,limit):self.limit=limit;self.used=0
    def can_start(self,reserve):return self.used+reserve<=self.limit
    def charge(self,tokens):self.used+=int(tokens or 0)


def safe_config():
    cfg=json.loads((ROOT/'model_config.json').read_text(encoding='utf-8'))
    strategy=load(ROOT)
    cfg.update(model=strategy['strong']['model'] or cfg['model'],thinking='disabled',max_tokens=2048)
    strategy['debug']={'enabled':True,'request_reasoning':False}
    strategy['experience']['enabled']=False
    for tier in ['economy','fast','strong']:strategy[tier]['max_tokens']=2048
    return cfg,strategy


@contextmanager
def isolated_app(output,policy,config,strategy):
    with tempfile.TemporaryDirectory(prefix='lab-paired-eval-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs','models',
            'node_modules','__pycache__','*.pyc','*_config.json','custom_providers.json','.env','ai_downloads'))
        local=json.loads(json.dumps(strategy));local['routing']='active' if policy=='routed' else 'off'
        if policy=='strong':local['jev']['enabled']=False
        dump(sandbox/'model_config.json',config);dump(sandbox/'intelligence_config.json',local)
        dump(sandbox/'personal_config.json',{'max_model_calls':16,'max_total_tokens':120000,'max_seconds':150})
        (sandbox/'eval_boot.py').write_text(BOOT,encoding='utf-8')
        with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path,data=None,timeout=12):
            req=urllib.request.Request(f'http://127.0.0.1:{port}'+path,
                data=None if data is None else json.dumps(data,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
            with opener.open(req,timeout=timeout) as response:return json.load(response)
        with (output/'server.log').open('w',encoding='utf-8') as log:
            proc=subprocess.Popen([sys.executable,'-X','utf8','-u','eval_boot.py','--port',str(port)],cwd=sandbox,
                stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
            try:
                deadline=time.monotonic()+45
                while time.monotonic()<deadline:
                    try:request('/api/health');break
                    except OSError:
                        if proc.poll() is not None:raise RuntimeError('Isolated server exited')
                        time.sleep(.2)
                else:raise TimeoutError('Isolated startup timeout')
                yield sandbox,request
            finally:
                if proc.poll() is None:
                    try:request('/fixture/stop',{});proc.wait(timeout=8)
                    except (OSError,subprocess.TimeoutExpired):proc.terminate();proc.wait(timeout=15)
                for name in ('model_config.json','intelligence_config.json'):(sandbox/name).unlink(missing_ok=True)


def three_observable_items(paragraphs):
    """Structural proxy, not a semantic judgement of advice quality.

    Accept conventional Chinese/Arabic numbering, including prose ordinals.
    An introduction may precede the items. Repeated or fourth items must not
    be hidden by the unnumbered three-paragraph fallback.
    """
    body='\n'.join(paragraphs)
    markers=re.findall(r'(?:^|[\n。；;：:]\s*)(?:第([一二三四五六七八九十1-9])(?:条|点|项)(?:建议)?[：:、.．]?|([一二三四五六七八九十])是|([1-9一二三四五六七八九十])[、.．)）])',body)
    if markers:
        values=[''.join(m) for m in markers]
        values=[str('一二三四五六七八九十'.index(v)+1) if v in '一二三四五六七八九十' else v for v in values]
        return values==['1','2','3']
    bullets=re.findall(r'(?m:^\s*[-•]\s*)',body)
    return len(bullets)==3 if bullets else len(paragraphs)==3


def judge_chat(case,result,folder):
    text=result.get('response','');checks={'nonempty':bool(text.strip())}
    if case['id'] == 'translation':
        checks['translation_equivalence_v4'] = translation_equivalent(text)
    if 'expected_response' in case:checks['exact_response']=text.strip(' \n\t。！!.,，\"“”')==case['expected_response']
    if case['id']=='advice':checks['one_sentence']=len([s for s in re.split(r'[。！？!?]+',text) if s.strip()])==1
    if case['kind']=='word':
        documents=sorted(folder.glob('*.docx'));checks['document_readable']=bool(documents)
        if not documents:return checks
        paragraphs=[p.text for p in Document(documents[0]).paragraphs if p.text.strip()]
        checks['title']=bool(paragraphs) and paragraphs[0].strip()==case['title']
        text='\n'.join(paragraphs)
        if case['id']=='learning':
            checks['three_observable_items']=three_observable_items(paragraphs[1:])
    if case['kind']=='json':
        cleaned=re.sub(r'^```(?:json)?\s*|\s*```$','',text.strip())
        try:checks['exact_object']=json.loads(cleaned)==case['expected']
        except ValueError:checks['exact_object']=False
    chars=len(re.sub(r'\s','',text))
    if 'max_chars' in case:checks['max_chars']=chars<=case['max_chars']
    if 'min_chars' in case:checks['min_chars']=chars>=case['min_chars']
    for value in case.get('contains',[]):checks['contains_'+value]=value in text
    for index,alternatives in enumerate(case.get('alternatives',[])):
        checks['alternatives_'+str(index)]=any(s.lower() in text.lower() for s in alternatives)
    return checks


def usage_accounting(calls,decisions,budget_calls):
    """Keep provider-measured usage distinct from budget estimates/reservations."""
    values=[(c.get('input_tokens'),c.get('output_tokens')) for c in calls
            if c.get('external_requests', 0 if c.get('cost_basis') == 'local_cache' else 1)]
    values.extend((d.get('usage',{}).get('input_tokens'),d.get('usage',{}).get('output_tokens'))
                  for d in decisions if d.get('external_requests', int(d.get('status')=='ok')))
    complete=[v for v in values if all(type(n) is int and n>=0 for n in v)]
    return {'reported_tokens_known':sum(a+b for a,b in complete),
            'reported_usage_calls':len(complete),'traced_calls':len(values),
            'missing_usage_calls':len(values)-len(complete),
            'untraced_budget_calls':max(0,budget_calls-len(values)),
            'usage_complete':len(complete)==len(values)==budget_calls and bool(values),
            'note':'Unknown usage stays estimated; external attempts exclude local cache. Older ledgers may omit retries.'}


def run_chat(case,policy,folder,config,strategy):
    with isolated_app(folder,policy,config,strategy) as (sandbox,request):
        topic=request('/api/topic/new',{'agent_id':'general'})['id'];started=time.monotonic()
        result=request('/api/chat',{'topic_id':topic,'message':case['prompt'],'request_id':'evaluation-'+case['id']},195)
        elapsed=time.monotonic()-started;dump(folder/'response.json',result)
        detail=read_run(request,'/api/intelligence/run?topic_id='+topic+'&id='+result['intelligence_run_id'])
        dump(folder/'run.json',detail)
        workspace=(sandbox/'data/missions'/topic/'workspace').resolve()
        for artifact in result.get('artifacts',[]):
            path=(workspace/artifact['name']).resolve()
            if path.is_relative_to(workspace) and path.is_file():shutil.copy2(path,folder/path.name)
        checks=judge_chat(case,result,folder)
        calls=[e['data'] for e in detail['events'] if e['kind']=='model_call']
        decisions=[e['data'] for e in detail['events'] if e['kind']=='decision']
        return {'status':result.get('status'),'quality_checks':checks,'quality_pass':all(checks.values()),
                'success':result.get('status')=='done' and all(checks.values()),'elapsed_seconds':elapsed,
                'tokens':result.get('budget',{}).get('charged_tokens',0),'model_calls':result.get('budget',{}).get('model_calls',0),
                'calls':calls,'decisions':decisions,'accounting':usage_accounting(calls,decisions,result.get('budget',{}).get('model_calls',0)),
                'verification':result.get('verification',{}).get('status'),
                'cost_cny':sum(c['cost'] for c in calls) if calls and all(c.get('cost') is not None for c in calls) and not any(d.get('status')=='ok' and d.get('cost') is None for d in decisions) else None}


class RecordingModel(ModelClient):
    def __init__(self,path,folder):super().__init__(path);self.folder=folder;self.serial=0
    def complete(self,messages,budget,**kwargs):
        self.serial+=1;number=self.serial
        # This is the tool-visible model exchange; credentials/headers are absent.
        dump(self.folder/f'model-{number:02}-input.json',{'messages':messages,'options':kwargs})
        started=time.monotonic()
        try:
            response=super().complete(messages,budget,**kwargs)
            dump(self.folder/f'model-{number:02}-output.json',{'message':response,'elapsed_seconds':time.monotonic()-started,'budget':budget.metrics()})
            return response
        except Exception as error:
            dump(self.folder/f'model-{number:02}-error.json',{'type':type(error).__name__,'error':str(error),'budget':budget.metrics()});raise


def run_research(case,mode,folder,config,strategy):
    with tempfile.TemporaryDirectory(prefix='lab-research-eval-') as temp:
        root=Path(temp);local=json.loads(json.dumps(strategy));local['routing']='off';local['jev']['enabled']=False
        dump(root/'model_config.json',config);dump(root/'intelligence_config.json',local)
        store=Store(root/'research.db');source=store.upsert_source(case['id']+'.md',case['source'])
        task=store.create_task(case['question'],[source['id']],mode)
        model=RecordingModel(root/'model_config.json',folder)
        engine=ResearchEngine(root,store=store,model=model,settings={'max_model_calls':8,'max_total_tokens':50000,
            'max_seconds':120,'context_chars':6000,'tool_keep_recent':3,'max_rework_rounds':1})
        started=time.monotonic();result=engine.run(task['id']);elapsed=time.monotonic()-started
        dump(folder/'task.json',result);dump(folder/'events.json',store.events(task['id']))
        checks=score(store,result,case['expected'])
        quality=checks['covered']==checks['expected'] and checks['exact_quote_spans']==checks['quote_count'] and checks['quote_count']>0
        return {'status':result['status'],'quality_checks':checks,'quality_pass':quality,'success':quality and result['status']=='done',
                'elapsed_seconds':elapsed,'tokens':result['metrics']['total_tokens'],'model_calls':result['metrics']['model_calls'],
                'metrics':result['metrics'],'error':result.get('error',''),'cost_cny':None}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--live',action='store_true');parser.add_argument('--suite',choices=['routing','research'],required=True)
    parser.add_argument('--output',required=True);parser.add_argument('--seed',type=int,default=17017)
    parser.add_argument('--repeats',type=int,default=2);parser.add_argument('--token-limit',type=int,default=1250000)
    parser.add_argument('--cases',nargs='+',help='Explicit subset for a separately recorded targeted follow-up')
    args=parser.parse_args()
    if not args.live:parser.error('--live is required for paid model calls')
    output=Path(args.output);output.mkdir(parents=True,exist_ok=False)
    config,strategy=safe_config();cases=CHAT_CASES if args.suite=='routing' else research_cases()
    if args.cases:
        unknown=set(args.cases)-{c['id'] for c in cases}
        if unknown:parser.error('Unknown case ids: '+','.join(sorted(unknown)))
        cases=[c for c in cases if c['id'] in args.cases]
    policies=['routed','strong'] if args.suite=='routing' else ['adaptive','rag','window','summary']
    jobs=[{'case':c['id'],'policy':p,'repeat':r} for c in cases for p in policies for r in range(args.repeats)]
    random.Random(args.seed).shuffle(jobs)
    snapshot=manifest();snapshot.update(evaluator_version=EVALUATOR_VERSION,synthetic=True,live=True,suite=args.suite,seed=args.seed,repeats=args.repeats,
        strategy=public(strategy),model={k:config.get(k) for k in ['provider','model','thinking','max_tokens']},
        local_cache=False,token_limit=args.token_limit,dataset_sha256=sha(json.dumps(cases,ensure_ascii=False,sort_keys=True)))
    dump(output/'manifest.json',snapshot);dump(output/'frozen-dataset.json',cases);dump(output/'schedule.json',jobs)
    case_map={c['id']:c for c in cases};meter=LiveMeter(args.token_limit);rows=[];consecutive_errors=0
    with (output/'cases.jsonl').open('w',encoding='utf-8') as log:
        for index,job in enumerate(jobs):
            label=f"{index:02}-{job['case']}-{job['policy']}-r{job['repeat']}";folder=output/label;folder.mkdir()
            row={**job,'suite':args.suite,'id':label}
            reserve=120000 if args.suite=='routing' else 50000
            if not meter.can_start(reserve) or consecutive_errors>=3:
                row.update(status='skipped_budget' if not meter.can_start(reserve) else 'skipped_environment',success=False,tokens=0)
            else:
                print('START '+label,flush=True);dump(folder/'input.json',case_map[job['case']])
                try:
                    fn=run_chat if args.suite=='routing' else run_research
                    row.update(fn(case_map[job['case']],job['policy'],folder,config,strategy));consecutive_errors=0
                except Exception as error:
                    # Unknown usage on a failed transport is conservatively reserved.
                    row.update(status='harness_or_transport_error',success=False,error_type=type(error).__name__,error=str(error),
                               tokens=reserve,tokens_estimated=True)
                    consecutive_errors+=1
                meter.charge(row.get('tokens',0))
            dump(folder/'result.json',row);rows.append(row);log.write(json.dumps(row,ensure_ascii=False)+'\n');log.flush()
            dump(output/'summary.json',{'suite':args.suite,'planned':len(jobs),'completed':len(rows),'charged_or_reserved_tokens':meter.used,'rows':rows})
            print(json.dumps({k:row.get(k) for k in ['id','status','success','tokens','elapsed_seconds','error_type']},ensure_ascii=False),flush=True)


if __name__=='__main__':main()
