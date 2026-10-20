"""Isolated HTTP phase/restart/loop regression; --live also executes a small CSV task."""
import argparse
from collections import Counter
from contextlib import closing
import csv
import json
import os
from pathlib import Path
import re
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
PLAN = '''请完成一个小任务：第一步生成 numbers.csv，表头 n，数据恰好为 1 到 5；第二步读取该 CSV 计算总和，把结果数字写入 sum.txt，第二步依赖第一步。
现在先只做任务规划：实际调用 create_task 登记两个节点和依赖，等待我回复“开始执行”，再实际生成文件。'''
STUDENT_PLAN = '''你好，请帮我完成一个学生成绩统计小项目，使用 Python 标准库即可：
生成 students.csv，包含20名虚构学生的姓名、语文、数学、英语成绩。
编写 stats.py，计算每位学生的总分、平均分，以及各科班级平均分。
运行脚本，生成 report.md 统计报告。
核对计算结果，检查生成的文件并交付。
任务依赖：第1步和第2步可以分别准备；第3步依赖第1、2步完成；第4步依赖第3步完成。
现在先只做任务规划：请实际调用 create_task，把任务节点和依赖登记到当前对话的系统任务图中。
登记成功后告诉我，等待我回复“开始执行”，再实际生成文件。'''
CONFIRM = '''开始执行刚才的任务，复用已经创建的任务图。
每个节点开始和完成时，分别调用 start_node、complete_node 更新状态。
实际运行脚本并核对结果，最后交付生成的文件。'''
FIXTURE = r'''
import threading
from pathlib import Path
Path('data').mkdir(exist_ok=True)
import server,app
from tools.task_context import get_request_id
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
server.create_server=create;server.Handler.do_POST=post
if not LIVE:
    counts={}
    def stream(config,messages,tools=None,**kwargs):
        rid=get_request_id();n=counts.get(rid,0);counts[rid]=n+1
        if rid=='FAIL_LOOP' and not tools:
            import json
            assert json.loads(messages[1]['content'])['stop_reason']=='tool_execution_stalled'
        if tools and rid=='FAIL_LOOP':
            action=('execute_advanced_tool',{'name':'run_python','args':{'path':'does-not-exist.py'}})
        elif tools and n==0:
            # A broken model tries a write even in planning; the dispatcher must stop it.
            action=('execute_advanced_tool',{'name':'write_file','path':'confirmed.txt','content':'confirmed only'})
        else:action=None
        if action:
            yield {'type':'tool_call','tool_call_id':rid+str(n),'tool_name':action[0],'arguments':action[1]}
        else:
            yield {'type':'text_delta','delta':'Stopped with the actual result.' if not tools else '阶段处理结束，等待下一条用户指令。'}
        yield {'type':'done','finish_reason':'tool_calls' if action else 'stop',
               'usage':{'prompt_tokens':1000,'completion_tokens':100}}
    server.chat_stream_cached=stream
app.main()
'''


def verify_students(workspace):
    """Independent arithmetic oracle; accept Chinese or English field labels."""
    with (workspace / 'students.csv').open(encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    assert len(rows) == 20, len(rows)
    aliases = [('姓名', '学生姓名', 'name', 'student_name'), ('语文', 'chinese'), ('数学', 'math'), ('英语', 'english')]
    fields = [next((key for key in rows[0] if key.strip().lower() in choices), None) for choices in aliases]
    assert all(fields), rows[0].keys()
    assert len({row[fields[0]] for row in rows}) == 20
    text = (workspace / 'report.md').read_text(encoding='utf-8-sig')
    def numbers(value):
        return [float(n) for n in re.findall(r'(?<!\w)\d+(?:\.\d+)?', value)]
    def contains(values, expected):
        return any(abs(value - expected) <= .011 for value in values)
    averages = [sum(float(row[key]) for row in rows) / 20 for key in fields[1:]]
    for row in rows:
        lines = [line for line in text.splitlines() if row[fields[0]] in line]
        values = numbers('\n'.join(lines).replace(row[fields[0]], ''))
        total = sum(float(row[key]) for key in fields[1:])
        assert contains(values, total) and contains(values, total / 3), row[fields[0]]
    assert all(contains(numbers(text), average) for average in averages), averages
    return {'students': 20, 'subjects': fields[1:], 'class_averages': averages,
            'student_totals_and_means_checked': 20, 'rounding_tolerance': .011}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--student-case', action='store_true', help='Replay the four-step student statistics workflow')
    parser.add_argument('--output', type=Path, help='Keep this run separate from earlier evidence')
    args = parser.parse_args()
    output = args.output or ROOT / 'artifacts/local/orchestration-20261017'
    output.mkdir(parents=True, exist_ok=True)
    mode = 'live' if args.live else 'http'
    report = {'mode': mode, 'isolated': True, 'checks': [], 'turns': []}
    def save():
        (output / (mode + '.json')).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    def check(message):
        report['checks'].append(message)
        save()
        print(message, flush=True)
    with tempfile.TemporaryDirectory(prefix='lab-execution-contract-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git', '.venv*', 'data', 'artifacts', 'logs',
            'models', 'node_modules', '__pycache__', '*.pyc', '*_config.json', 'custom_providers.json', '.env'))
        if args.live:
            for name in ('model_config.json', 'intelligence_config.json'):
                shutil.copy2(ROOT / name, sandbox / name)
        else:
            (sandbox / 'model_config.json').write_text(json.dumps({'provider':'deepseek','model':'fixture',
                'api_key':'fixture','thinking':'enabled','max_tokens':4096}), encoding='utf-8')
            (sandbox / 'intelligence_config.json').write_text(json.dumps({'routing':'off','jev':{'enabled':False},
                'quality':{'enabled':False}, 'debug':{'enabled':True,'request_reasoning':False}}), encoding='utf-8')
        (sandbox / 'personal_config.json').write_text(json.dumps({'max_model_calls':30 if args.student_case else 20,
            'max_total_tokens':400000 if args.student_case else 240000, 'max_seconds':300 if args.student_case else 180}), encoding='utf-8')
        (sandbox / 'execution_fixture.py').write_text('LIVE=' + repr(args.live) + '\n' + FIXTURE, encoding='utf-8')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        base = f'http://127.0.0.1:{port}'
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        def request(path, data=None, timeout=15):
            req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data).encode(),
                                         headers={'Content-Type':'application/json'})
            with opener.open(req, timeout=timeout) as res:
                return json.load(res)
        def start():
            with (output / (mode + '.log')).open('a', encoding='utf-8') as log:
                process = subprocess.Popen([sys.executable, '-u', 'execution_fixture.py', '--port', str(port)],
                    cwd=sandbox, stdout=log, stderr=subprocess.STDOUT,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            deadline = time.monotonic() + 40
            while True:
                try:
                    request('/api/health')
                    return process
                except OSError:
                    assert process.poll() is None and time.monotonic() < deadline, 'Startup failed'
                    time.sleep(.2)
        def stop(process):
            if process.poll() is None:
                try:
                    request('/fixture/stop', {})
                    process.wait(timeout=8)
                except (OSError, subprocess.TimeoutExpired):
                    process.terminate()
                    process.wait(timeout=15)
        def chat(tid, rid, text):
            result = request('/api/chat', {'topic_id':tid,'request_id':rid,'message':text}, timeout=350 if args.student_case else 230)
            with closing(sqlite3.connect(sandbox / 'data/intelligence.db')) as conn:
                run = conn.execute('SELECT id FROM runs WHERE topic_id=? AND request_id=?', (tid, rid)).fetchone()[0]
                events = [(k, json.loads(v)) for k, v in conn.execute('SELECT kind,data FROM events WHERE run_id=? ORDER BY id', (run,))]
            row = {'request': rid, 'user_text': text, 'status': result['status'], 'budget': result.get('budget'),
                   'usage': result.get('usage'), 'response': result.get('response'),
                   'artifacts': [a['name'] for a in result.get('artifacts', [])],
                   'tools': dict(Counter(v['name'] for k, v in events if k == 'tool_execution')),
                   'execution': [v for k, v in events if k == 'tool_execution'],
                   'phase_transitions': [v for k, v in events if k == 'execution_phase'],
                   'verification': result.get('verification'),
                   'review_events': [{'kind': k, 'data': v} for k, v in events if k in ('evidence_review', 'review_output', 'review_call')],
                   'models': [v['model'] for k, v in events if k == 'model_call'],
                   'stop_events': [k for k, v in events if k in {'tool_execution_stalled','tool_discovery_stalled'}]}
            report['turns'].append(row)
            save()
            return result
        process = start()
        try:
            tid = request('/api/topic/new', {'agent_id':'general'})['id']
            workspace = sandbox / 'data/missions' / tid / 'workspace'
            plan_request = (STUDENT_PLAN if args.student_case else PLAN) if args.live else '请在确认后生成 confirmed.txt，内容为 confirmed only。现在先只做计划，等待我回复“开始执行”，再实际生成文件。'
            result = chat(tid, 'PLAN', plan_request)
            assert result['status'] == 'done', report['turns'][-1]
            assert not list(workspace.iterdir()), list(workspace.iterdir())
            if args.live:
                graph = request('/api/topic/' + tid + '/dag')
                assert len(graph['x6']['nodes']) == (5 if args.student_case else 3), graph
                report['planned_graph'] = graph
            else:
                assert report['turns'][-1]['execution'][0]['code'] == 'planning_only'
            check('Planning creates no deliverable, including a gateway write attempted by the fixture model')
            stop(process)
            process = start()
            result = chat(tid, 'WAIT', '先解释一下第一步，仍然不要开始执行。')
            assert result['status'] == 'done', report['turns'][-1]
            assert not list(workspace.iterdir()), list(workspace.iterdir())
            check('After a real server restart, an explanation and a negated confirmation keep planning enforced')
            result = chat(tid, 'CONFIRM', CONFIRM)
            if args.live:
                # Preserve diagnostic evidence before asserting success; a failed
                # review must not erase the produced files when the sandbox closes.
                for name in (('students.csv', 'stats.py', 'report.md') if args.student_case else ('numbers.csv', 'sum.txt')):
                    if (workspace / name).is_file():
                        shutil.copy2(workspace / name, output / ('live-' + name))
                report['final_graph'] = request('/api/topic/' + tid + '/dag')
                save()
            assert report['turns'][-1]['phase_transitions'][0]['current'] == 'execute'
            assert result['status'] == 'done', report['turns'][-1]
            if args.live:
                if args.student_case:
                    report['independent_verification'] = verify_students(workspace)
                    assert (workspace / 'stats.py').is_file()
                    assert any(report['turns'][-1]['tools'].get(name) for name in ('run_python', 'bash'))
                    for name in ('students.csv', 'stats.py', 'report.md'):
                        shutil.copy2(workspace / name, output / ('live-' + name))
                else:
                    with (workspace / 'numbers.csv').open(encoding='utf-8-sig', newline='') as source:
                        rows = list(csv.DictReader(source))
                    assert [int(row['n']) for row in rows] == [1,2,3,4,5], rows
                    assert (workspace / 'sum.txt').read_text(encoding='utf-8-sig').strip() == '15'
                    shutil.copy2(workspace / 'numbers.csv', output / 'live-numbers.csv')
                    shutil.copy2(workspace / 'sum.txt', output / 'live-sum.txt')
                report['final_graph'] = request('/api/topic/' + tid + '/dag')
                assert report['planned_graph']['task']['id'] == report['final_graph']['task']['id']
                assert {n['id'] for n in report['planned_graph']['x6']['nodes']} == {n['id'] for n in report['final_graph']['x6']['nodes']}
                tree = request('/api/task/' + report['final_graph']['task']['id'] + '/tree')
                assert all(n['status'] == 'done' for n in tree['nodes']), tree
                report['final_nodes'] = tree['nodes']
                assert not report['turns'][-1]['stop_events'], report['turns'][-1]
            else:
                assert (workspace / 'confirmed.txt').read_text(encoding='utf-8') == 'confirmed only'
            check('Explicit confirmation enables execution and produces independently checked files')
            if not args.live:
                failure_tid = request('/api/topic/new', {'agent_id':'general'})['id']
                result = chat(failure_tid, 'FAIL_LOOP', '检查一个不存在的 Python 脚本。')
                assert result['status'] == 'partial', result
                assert report['turns'][-1]['tools']['run_python'] == 3
                assert result['budget']['model_calls'] == 4, result['budget']
                assert 'tool_execution_stalled' in report['turns'][-1]['stop_events']
                check('Three identical real tool failures cause a bounded, tool-free fourth model call and partial status')
            save()
        finally:
            stop(process)


if __name__ == '__main__':
    main()
