"""Opt-in real-provider writing tasks with preserved calls, files and independent checks.

No generator/reviewer/search fixtures. Uses copied local settings and disposable
chat data. It records partial deliveries as findings instead of hiding them by
retrying until the model happens to pass.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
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
import urllib.parse
import urllib.error
import urllib.request

from docx import Document

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from intelligence.history import read_run
CASES = {
    'retitle_seeded': {
        'prompt': '工作区已有 original.docx。只把标题改成《新的实验记录》，正文一字不改，另存为 renamed.docx 发给我。',
        'title': '新的实验记录',
        'seed_document': ['原标题', '这段正文应当逐字保留，包括数值96和符号：甲、乙。', '第二段也应当保持原样。'],
    },
    'energy': {
        'prompt': '请只依据研究资料库中的《园区用能试验记录》写一份Word，题目是《园区用能试验对比》，500字以内，说明甲乙组的变化和样本限制。这是我提供的测试数据，不推广到真实行业，不需要联网。在当前对话完成。',
        'title': '园区用能试验对比', 'max_chars': 500,
        'source': {'name': '园区用能试验记录', 'content': '这是用于软件验收的虚构园区试验数据，不是现实行业统计。2025年4月甲组和乙组各运行10台同型设备，观察期均为30天。甲组总耗电120千瓦时，乙组96千瓦时，两组设备总运行时长均为100小时。乙组比甲组总耗电少24千瓦时，相对甲组减少20%。记录不包含成本、温度、故障率或长期跟踪数据，不能据此断言故障率改善、节省20%费用或整个行业能耗降低。'},
    },
    'official_docs': {
        'prompt': '根据官方文档 https://docs.python.org/3/library/asyncio-task.html 写Word，题目是《TaskGroup的异常处理》，600字以内。说明一个子任务失败时其他任务会怎样，以及取消处理的注意点。请实际读取资料，在当前对话完成。',
        'title': 'TaskGroup的异常处理', 'max_chars': 600,
    },
    'salary': {
        'prompt': '你可以帮我完成一个作业，然后把文件发给我吗，题目是，这几年计算机的毕业生薪资情况，要求是一千字左右，没有其他要求，其余你可以自由发挥。',
        'title': '这几年计算机的毕业生薪资情况',
    },
    'employment': {
        'prompt': '帮我写一个文档，字数两千字以内，文档题目是，计算机2026年就业情况。请生成可下载的Word文档。',
        'title': '计算机2026年就业情况', 'max_chars': 2000,
    },
    'concepts': {
        'prompt': '帮我写一篇作业，题目是《为什么要学习计算机基础》，八百字左右，生成Word文件发给我。不需要网上数据，按概念解释和学习建议来写。',
        'title': '为什么要学习计算机基础',
    },
}


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')


def documents(workspace, result, destination):
    found = []
    for artifact in result.get('artifacts', []):
        name = artifact['name']
        source = (workspace / name).resolve()
        if not source.is_relative_to(workspace.resolve()) or not source.is_file():
            continue
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        if source.suffix.lower() != '.docx':
            continue
        paragraphs = [p.text for p in Document(source).paragraphs if p.text.strip()]
        text = '\n'.join(paragraphs)
        record = {'name':name, 'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'title':paragraphs[0] if paragraphs else '', 'paragraphs':paragraphs,
            'chars':len(re.sub(r'\s', '', text)), 'han_chars':len(re.findall(r'[\u3400-\u9fff]', text)),
            'body_sha256':hashlib.sha256('\n'.join(paragraphs[1:]).encode()).hexdigest()}
        found.append(record)
    return found


def run(sandbox, output, selected):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    base = f'http://127.0.0.1:{port}'
    def request(path, data=None, timeout=20):
        req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data, ensure_ascii=False).encode(),
            headers={'Content-Type':'application/json'})
        with opener.open(req, timeout=timeout) as response:
            return json.load(response)

    report = {'isolated':True, 'live_generator':True, 'live_reviewer':True, 'live_search':True,
              'local_settings_copied':True, 'cases':[]}
    with (output / 'server.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([sys.executable, '-X','utf8','-u','app.py','--port',str(port)], cwd=sandbox,
            stdout=log, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        try:
            deadline = time.monotonic() + 40
            while time.monotonic() < deadline:
                try:
                    request('/api/health')
                    break
                except OSError:
                    assert process.poll() is None, 'Isolated app exited'
                    time.sleep(.2)
            else:
                raise RuntimeError('Isolated app did not start')

            def execute(name, case, topic=None, previous=None):
                topic = topic or request('/api/topic/new', {'agent_id':'general'})['id']
                if case.get('seed_document'):
                    workspace = sandbox/'data/missions'/topic/'workspace'
                    workspace.mkdir(parents=True, exist_ok=True)
                    document = Document()
                    for text in case['seed_document']:
                        document.add_paragraph(text)
                    document.save(workspace/'original.docx')
                    previous = {'body_sha256': hashlib.sha256('\n'.join(case['seed_document'][1:]).encode()).hexdigest()}
                dest = output / name
                dest.mkdir()
                dump(dest / 'request.json', {'topic_id':topic, **case})
                print('START ' + name, flush=True)
                started = time.monotonic()
                cancelled = False
                with ThreadPoolExecutor(max_workers=1) as pool:
                    pending = pool.submit(request, '/api/chat', {'topic_id':topic, 'message':case['prompt'],
                        'request_id':'live-writing-' + name}, 420)
                    last_print, last_calls = 0, -1
                    while not pending.done():
                        time.sleep(1)
                        elapsed = time.monotonic() - started
                        if elapsed - last_print >= 15:
                            state = request('/api/intelligence/state?topic_id=' + topic)
                            if state['runs']:
                                detail = read_run(request, '/api/intelligence/run?' + urllib.parse.urlencode({'topic_id':topic,'id':state['runs'][0]['id']}))
                                calls = len(detail.get('traces', []))
                                if calls != last_calls or elapsed - last_print > 30:
                                    print(json.dumps({'case':name,'elapsed':round(elapsed),'completed_calls':calls,
                                        'reasoning_chars':sum(len(t.get('reasoning','')) for t in detail.get('traces',[]))}), flush=True)
                                    last_calls, last_print = calls, elapsed
                            if elapsed > 300 and not cancelled:
                                request('/api/stop-thinking', {'topic_id':topic})
                                cancelled = True
                    try:
                        result = pending.result()
                    except urllib.error.HTTPError as error:
                        state = request('/api/intelligence/state?topic_id=' + topic)
                        run_id = state['runs'][0]['id']
                        workspace = sandbox / 'data/missions' / topic / 'workspace'
                        result = {'status': 'error', 'http_status': error.code,
                            'error': error.read().decode('utf-8', errors='replace')[:3000],
                            'intelligence_run_id': run_id,
                            'artifacts': [{'name': p.relative_to(workspace).as_posix()} for p in workspace.rglob('*.docx')]}
                dump(dest / 'response.json', result)
                detail = read_run(request, '/api/intelligence/run?' + urllib.parse.urlencode({'topic_id':topic,'id':result['intelligence_run_id']}))
                dump(dest / 'run.json', detail)
                history = request('/api/messages?topic_id=' + topic)
                dump(dest / 'messages.json', history)
                files = documents(sandbox / 'data/missions' / topic / 'workspace', result, dest / 'files')
                dump(dest / 'documents.json', files)
                calls = [e['data'] for e in detail['events'] if e['kind'] == 'model_call']
                traces = detail.get('traces', [])
                sequence = [{'call':t.get('call'), 'stage':t.get('stage'), 'model':t.get('model'),
                    'reasoning_chars':len(t.get('reasoning','')), 'content_chars':len(t.get('content','')),
                    'tools':[c.get('tool_name', c.get('name')) for c in t.get('tool_calls',[])],
                    'finish_reason':t.get('finish_reason'), 'markup_blocked':t.get('markup_blocked')}
                    for t in traces]
                check = {'word_generated':bool(files),
                    'exact_title':any(f['title'].strip('《》 ') == case['title'] for f in files),
                    'protocol_clean':not any(t.get('markup_blocked') for t in traces)}
                if 'max_chars' in case:
                    check['length_upper_bound'] = bool(files) and all(f['chars'] <= case['max_chars'] for f in files)
                if previous:
                    check['body_unchanged'] = any(f['body_sha256'] == previous['body_sha256'] for f in files)
                summary = {'case':name, 'topic_id':topic, 'status':result.get('status'),
                    'verification_status':result.get('verification',{}).get('status'),
                    'evidence_status':result.get('verification',{}).get('evidence',{}).get('status'),
                    'budget':result.get('budget'), 'harness_cancelled':cancelled,
                    'checks':check, 'sequence':sequence, 'model_calls':calls,
                    'reviews':sum(e['kind']=='review_call' for e in detail['events']),
                    'search_progress':detail.get('report',{}).get('search_progress'),
                    'documents':[{k:v for k,v in f.items() if k!='paragraphs'} for f in files]}
                report['cases'].append(summary)
                dump(output / 'summary.json', report)
                print('RESULT ' + json.dumps({k:summary[k] for k in ('case','status','verification_status','evidence_status','budget','checks')}, ensure_ascii=False), flush=True)
                return topic, files

            for name in selected:
                if CASES[name].get('source'):
                    request('/api/research/sources', CASES[name]['source'])
                topic, files = execute(name, CASES[name])
                if name == 'concepts' and files:
                    execute('retitle', {'prompt':'请修改刚刚的Word文件：只把标题改成《为什么程序员需要计算机基础》，正文一字不改，生成修改后的Word文件发给我。',
                        'title':'为什么程序员需要计算机基础'}, topic, files[0])
        finally:
            if process.poll() is None:
                if os.name == 'nt':
                    subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,check=False)
                else:
                    process.terminate()
                process.wait(timeout=15)
            for name in ('model_config.json','intelligence_config.json','custom_providers.json','search_config.json'):
                (sandbox / name).unlink(missing_ok=True)
            owned_data = (sandbox / 'data').resolve()
            assert owned_data.is_relative_to(sandbox.resolve())
            for attempt in range(20):
                try:
                    if owned_data.exists():
                        shutil.rmtree(owned_data)
                    break
                except PermissionError:
                    time.sleep(.25)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--label', required=True)
    parser.add_argument('--cases', nargs='+', choices=CASES, default=['salary','concepts','employment'])
    args = parser.parse_args()
    if not args.live:
        parser.error('--live is required for paid provider calls')
    if not re.fullmatch(r'[a-z0-9_-]+', args.label):
        parser.error('label must contain only lowercase letters, numbers, _ and -')
    output = ROOT / 'artifacts/local/live-writing-20261016' / args.label
    output.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='lab-live-writing-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs',
            'models','node_modules','__pycache__','*.pyc','*_config.json','custom_providers.json'))
        for name in ('model_config.json','personal_config.json','intelligence_config.json','lab_config.json','search_config.json'):
            if (ROOT / name).exists():
                shutil.copy2(ROOT / name, sandbox / name)
        strategy = json.loads((sandbox / 'intelligence_config.json').read_text(encoding='utf-8'))
        strategy['debug'] = {'enabled':True,'request_reasoning':True}
        dump(sandbox / 'intelligence_config.json', strategy)
        run(sandbox, output, args.cases)


if __name__ == '__main__':
    main()
