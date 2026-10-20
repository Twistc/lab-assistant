"""Deterministic, paired feature experiments; synthetic data, no model calls.

Gold expectations are defined separately from product parsers. Every run gets a
new directory; development failures remain available after fixes.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import platform
import statistics
import sys
import tempfile
import time
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from docx import Document
from intelligence.requirements import Requirements
from intelligence.text_requirements import ground
from intelligence.verification import verify_file
from intelligence.router import complete_tool_pairs
from personal.context import resolve_memories
from personal.store import PersonalStore
from research.context import ToolHistory
from research.store import Store


DEVELOPMENT = [
    ('max_suffix', '请生成Word，100字以内', {'max_chars':100}),
    ('max_chinese', '请生成Word，不超过一百字', {'max_chars':100}),
    ('upper_bound', '请生成Word，字数上限为100字', {'max_chars':100}),
    ('max_control', '请生成Word，字数控制在100字以内', {'max_chars':100}),
    ('min_explicit', '请生成Word，不少于80字', {'min_chars':80}),
    ('lower_bound', '请生成Word，字数下限为80字', {'min_chars':80}),
    ('range_word', '请生成Word，80到100字', {'min_chars':80,'max_chars':100}),
    ('range_dash', '请生成Word，80-100字', {'min_chars':80,'max_chars':100}),
    ('exact', '请生成Word，恰好90字', {'min_chars':90,'max_chars':90}),
    ('title', '请生成Word，题目是《复盘手记》，100字以内', {'required_title':'复盘手记','max_chars':100}),
    ('paragraph', '请生成Word，至少3段', {'min_paragraphs':3}),
    ('characters', '请生成Word，最多100个字符', {'max_chars':100}),
]
HOLDOUT = [
    ('cannot_exceed', '请生成Word，字数不能超过120字', {'max_chars':120}),
    ('must_not_more', '请生成Word，字数不得多于120字', {'max_chars':120}),
    ('fewest', '请生成Word，最少80字', {'min_chars':80}),
    ('han_min', '请生成Word，保证不少于八十个汉字', {'min_han_chars':80}),
    ('range_wave', '请生成Word，80～120字', {'min_chars':80,'max_chars':120}),
    ('upper_is', '请生成Word，上限是120字', {'max_chars':120}),
    ('lower_is', '请生成Word，下限是80字', {'min_chars':80}),
    ('title_variant', '请写Word，标题为《边界练习》，最多120字', {'required_title':'边界练习','max_chars':120}),
]


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def manifest():
    excluded = {'.git','.venv','data','artifacts','logs','models','node_modules','__pycache__','ai_downloads'}
    sources = {}
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in excluded and not d.startswith('.venv')]
        for name in names:
            p = Path(folder)/name
            if p.suffix in {'.py','.js','.css','.html'} and 'vendor' not in p.parts:
                sources[p.relative_to(ROOT).as_posix()] = sha(p.read_bytes())
    return {'created_at_utc':datetime.now(timezone.utc).isoformat(), 'timezone':'Asia/Shanghai',
            'python':platform.python_version(),'platform':platform.platform(),
            'source_hash':sha(json.dumps(sources,sort_keys=True)), 'sources':sources,
            'synthetic':True,'model_calls':0}


def wilson(success, total):
    if not total: return None
    z=1.96; p=success/total; denom=1+z*z/total
    center=(p+z*z/(2*total))/denom
    half=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/denom
    return [round(center-half,4), round(center+half,4)]


def confusion(rows, field):
    tp=sum(not r['expected_pass'] and not r[field] for r in rows)
    fn=sum(not r['expected_pass'] and r[field] for r in rows)
    fp=sum(r['expected_pass'] and not r[field] for r in rows)
    tn=sum(r['expected_pass'] and r[field] for r in rows)
    return {'defects_detected':tp,'defects_missed':fn,'good_rejected':fp,'good_accepted':tn,
            'defect_recall':tp/(tp+fn) if tp+fn else None,
            'defect_recall_wilson95':wilson(tp,tp+fn),
            'false_rejection_rate':fp/(fp+tn) if fp+tn else None}


def context_matrix(root, emit):
    rows=[]
    for number,size,language,keep in itertools.product([4,8,16,32],[256,1024,4096,16384],['zh','en','mixed'],[1,3]):
        label=f'{number}-{size}-{language}-{keep}'
        store=Store(root/(label+'.db'))
        history=ToolHistory(store,'task','node',keep_recent=keep)
        messages=[{'role':'system','content':'test'},{'role':'user','content':'retrieve exact codes'}]
        unit={'zh':'这是背景资料。','en':'background text. ','mixed':'学习 Python 3.13 and data. '}[language]
        originals=[];refs=[];markers=[]
        for i in range(number):
            marker=f'FACT_{i:03}_VALUE_{(i+1)*379}'
            # Put gold near the end so previews cannot accidentally contain it.
            result={'text':(unit*(size//len(unit)+1))[:size]+'\n'+marker}
            originals.append(json.dumps(result,ensure_ascii=False));markers.append(marker)
            messages.append({'role':'assistant','content':None,'tool_calls':[{'id':str(i),'type':'function','function':{'name':'read','arguments':'{}'}}]})
            refs.append(history.append(messages,str(i),'read',result))
        full='\n'.join(m.get('content') or '' for m in messages)
        before=sum(len(m.get('content') or '') for m in messages)
        started=time.perf_counter();history.compact(messages)
        compact_ms=(time.perf_counter()-started)*1000
        after=sum(len(m.get('content') or '') for m in messages)
        restored=[];pages=0
        # Reopen storage to evaluate persistence, not just an in-process cache.
        restore=ToolHistory(Store(store.path),'task','node')
        started=time.perf_counter()
        for ref in refs:
            chunks=[];offset=0
            while True:
                page=restore.restore(ref,offset,limit=1000);pages+=1;chunks.append(page['text'])
                if page['next_offset'] is None: break
                offset=page['next_offset']
            restored.append(''.join(chunks))
        restore_ms=(time.perf_counter()-started)*1000
        try: store.read_output('different-task',refs[0]);blocked=False
        except KeyError: blocked=True
        row={'suite':'context','id':label,'outputs':number,'size':size,'language':language,'keep':keep,
             'before_chars':before,'after_chars':after,'reduction':1-after/before,
             'tail_only_markers':sum(m in full[-after:] for m in markers),
             'full_markers':number,'restored_exact':sum(a==b for a,b in zip(originals,restored)),
             'restore_pages':pages,'compact_ms':compact_ms,'restore_ms':restore_ms,
             'tool_pairs':complete_tool_pairs(messages),'cross_task_blocked':blocked,
             'original_hashes':[sha(v) for v in originals]}
        rows.append(row);emit(row)
    return {'cases':len(rows),'outputs':sum(r['outputs'] for r in rows),
            'restored_exact':sum(r['restored_exact'] for r in rows),
            'pair_checks_passed':sum(r['tool_pairs'] for r in rows),
            'cross_task_blocks':sum(r['cross_task_blocked'] for r in rows),
            'weighted_reduction':1-sum(r['after_chars'] for r in rows)/sum(r['before_chars'] for r in rows),
            'median_reduction':statistics.median(r['reduction'] for r in rows),
            'min_reduction':min(r['reduction'] for r in rows),'max_reduction':max(r['reduction'] for r in rows),
            'tail_only_markers':sum(r['tail_only_markers'] for r in rows),
            'small_payload_no_compaction':sum(r['before_chars']==r['after_chars'] for r in rows)}


def contract_matrix(root, emit, split):
    rows=[]
    cases=DEVELOPMENT if split=='development' else HOLDOUT
    for cid,prompt,gold in cases:
        for good in [True,False]:
            name=f'{split}-{cid}-{good}.docx'
            title=gold.get('required_title','')
            low=gold.get('min_chars',gold.get('min_han_chars',50));high=gold.get('max_chars',max(100,low))
            count=(low+high)//2;paragraphs=gold.get('min_paragraphs',1)
            if not good:
                if title: title='错误题目'
                elif 'min_paragraphs' in gold: paragraphs=1
                elif 'max_chars' in gold: count=gold['max_chars']+1
                else: count=low-1
            texts=([title] if title else [])
            bodycount=count-len(title)
            if title: texts.append('学'*bodycount)
            else: texts=['学'*(bodycount//paragraphs)]*paragraphs; texts[-1]+='学'*(bodycount%paragraphs)
            doc=Document()
            for text in texts: doc.add_paragraph(text)
            doc.save(root/name)
            # Independent labels and counts, never using product parse output as gold.
            actualchars=sum(len(t) for t in texts)
            independent=all((actualchars>=v if k.startswith('min_') else actualchars<=v)
                for k,v in gold.items() if k.endswith(('chars','han_chars')))
            independent &= not gold.get('required_title') or texts[0]==gold['required_title']
            independent &= len(texts)>=gold.get('min_paragraphs',0)
            assert bool(independent)==good,(cid,good,texts)
            req=Requirements(prompt);specs,gaps=req.specs([{'name':name}])
            report=verify_file(root,name,specs[0] if specs else None)
            row={'suite':'contracts','id':cid+'-'+str(good),'split':split,'prompt':prompt,'gold':gold,
                 'expected_pass':good,'basic_pass':verify_file(root,name)['status']=='basic_pass',
                 'candidate_pass':not gaps and report['status'] in ('basic_pass','contract_pass'),
                 'parsed':req.public(),'result':report,'artifact':name}
            rows.append(row);emit(row)
    for i,prompt in enumerate(['请写Word，一千字左右','请写Word，大约一千字','请写Word，一千字']):
        name=f'{split}-soft-{i}.docx';doc=Document();doc.add_paragraph('学'*900);doc.save(root/name)
        spec=ground({'path':name,'evidence':prompt,'min_chars':950,'max_chars':1050},prompt)
        r=verify_file(root,name,spec)
        row={'suite':'contracts','id':'soft-'+str(i),'split':split,'prompt':prompt,'expected_pass':True,
             'basic_pass':True,'candidate_pass':r['status'] in ('basic_pass','contract_pass'),'result':r,'artifact':name}
        rows.append(row);emit(row)
    return {'cases':len(rows),'baseline':confusion(rows,'basic_pass'),'candidate':confusion(rows,'candidate_pass'),
            'failures':[r['id'] for r in rows if r['expected_pass']!=r['candidate_pass']]}


def memory_matrix(root,emit):
    personal=PersonalStore(Store(root/'memory.db'))
    roles=['general','engineer','researcher'];projects={}
    for p in ['P1','P2']:
        personal.bind_agent('owner'+p,'general')
        projects[p]=personal.save_project('owner'+p,title=p,goal='synthetic')['id']
    topics={}
    for role,p in itertools.product(roles,['none','P1','P2']):
        tid=f'{role}-{p}';personal.bind_agent(tid,role)
        if p!='none': personal.attach(tid,projects[p])
        topics[tid]=(role,p)
    facts=[]
    def put(tid,scope,key):
        m=personal.put_memory(tid,key,key,scope=scope,evidence='synthetic test input')
        facts.append(m);return m
    for i in range(2): put('general-none','global',f'public-{i}')
    for role in roles:
        for i in range(2): put(role+'-none','agent',f'{role}-{i}')
    for p in ['P1','P2']:
        for i in range(2): put('general-'+p,'project',f'{p}-{i}')
    rows=[]
    for tid,(role,p) in topics.items():
        allowed={'global','agent:'+role}|({projects[p]} if p!='none' else set())
        gold={m['id'] for m in facts if m['scope'] in allowed}
        actual={m['id'] for m in personal.memories(tid)}
        row={'suite':'memory','id':tid,'expected_ids':sorted(gold),'actual_ids':sorted(actual),
             'allowed':len(gold),'forbidden':len(facts)-len(gold),'matched':len(gold&actual),
             'leaked':len(actual-gold),'all_shared_leaked':len(facts)-len(gold)}
        emit(row);rows.append(row)
    global_item=put('general-none','global','collision')
    agent_item=put('engineer-none','agent','collision')
    project_item=put('engineer-P1','project','collision')
    priority=resolve_memories(personal.memories('engineer-P1'))['collision']['id']==project_item['id']
    def write(value):
        try:
            personal.put_memory('general-none','collision',value,scope='global',evidence='synthetic',expected_version=global_item['version'])
            return 'saved'
        except ValueError: return 'conflict'
    with ThreadPoolExecutor(max_workers=2) as pool: race=list(pool.map(write,['one','two']))
    emit({'suite':'memory_extra','project_priority':priority,'parallel_updates':race})
    return {'contexts':len(rows),'allowed':sum(r['allowed'] for r in rows),'visible':sum(r['matched'] for r in rows),
            'forbidden_opportunities':sum(r['forbidden'] for r in rows),'leaked':sum(r['leaked'] for r in rows),
            'all_shared_leaked':sum(r['all_shared_leaked'] for r in rows),'project_priority':priority,
            'version_conflict_rejected':race.count('conflict')==1 and race.count('saved')==1}


def freshness_matrix(root,emit):
    rows=[]
    for i,action in itertools.product(range(6),['same','update','delete','unchanged']):
        store=Store(root/f'fresh-{i}-{action}.db')
        text=f'Cache {i} lifetime is {31+i} seconds.'
        source=store.upsert_source('source.md',text);sid=source['id']
        task=store.create_task('cache lifetime',[sid]);version=source['version']
        if action=='same':store.upsert_source('source.md',text,sid)
        elif action=='update':store.upsert_source('source.md',text.replace(str(31+i),str(131+i)),sid)
        elif action=='delete':store.delete_source(sid)
        store.finish_task(task['id'],{sid:version},'done','',{},report={'source_versions':{sid:version}})
        final=store.task(task['id']);good=action in ('same','unchanged')
        row={'suite':'freshness','id':f'{i}-{action}','action':action,'expected_pass':good,
             'basic_pass':True,'candidate_pass':final['status']=='done' and not final['stale'],
             'status':final['status'],'stale':final['stale']}
        rows.append(row);emit(row)
    return {'cases':len(rows),'baseline':confusion(rows,'basic_pass'),'candidate':confusion(rows,'candidate_pass')}


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--split',choices=['development','holdout'],default='development')
    p.add_argument('--suites',nargs='+',choices=['context','contracts','memory','freshness'],default=['context','contracts','memory','freshness'])
    args=p.parse_args();output=Path(args.output);output.mkdir(parents=True,exist_ok=False)
    dump(output/'manifest.json',manifest())
    dump(output/'frozen-dataset.json',{'development':DEVELOPMENT,'holdout':HOLDOUT,'context_parameters':[[4,8,16,32],[256,1024,4096,16384],['zh','en','mixed'],[1,3]]})
    summary={'split':args.split,'synthetic':True,'results':{},'errors':{}}
    with (output/'cases.jsonl').open('w',encoding='utf-8') as log, tempfile.TemporaryDirectory(prefix='lab-feature-eval-') as temp:
        def emit(row):log.write(json.dumps(row,ensure_ascii=False)+'\n');log.flush()
        for suite in args.suites:
            print('START '+suite,flush=True);start=time.perf_counter()
            root=Path(temp)/suite;root.mkdir()
            try:
                fn={'context':context_matrix,'contracts':contract_matrix,'memory':memory_matrix,'freshness':freshness_matrix}[suite]
                result=fn(root,emit,args.split) if suite=='contracts' else fn(root,emit)
                result['elapsed_seconds']=round(time.perf_counter()-start,3);summary['results'][suite]=result
                if suite=='contracts':
                    import shutil
                    shutil.copytree(root,output/'documents')
                print(json.dumps({suite:result},ensure_ascii=False),flush=True)
            except Exception as error:
                import traceback
                summary['errors'][suite]=traceback.format_exc();print(type(error).__name__,str(error),flush=True)
            dump(output/'summary.json',summary)
    if summary['errors']:sys.exit(1)


if __name__=='__main__':main()
