"""Explicit live acceptance; creates one visible, non-private welcome/demo flow."""
import argparse
import json
from pathlib import Path
import time
import urllib.request
import uuid


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', required=True)
    args = parser.parse_args()
    base = args.url.rstrip('/')
    output = Path(__file__).resolve().parents[1] / 'artifacts/local/public-live.json'
    report = {'base': base, 'checks': [], 'responses': []}

    def request(path, data=None):
        req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data, ensure_ascii=False).encode(),
                                     headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(req, timeout=650) as r:
            return json.loads(r.read())

    def checked(name):
        report['checks'].append(name)
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(name, flush=True)

    topic = request('/api/topic/new', {'agent_id': 'general', 'title': '欢迎体验 · lab助手'})
    tid = report['topic_id'] = topic['id']

    def chat(message):
        result = request('/api/chat', {'topic_id': tid, 'request_id': uuid.uuid4().hex, 'message': message})
        assert result.get('response'), result
        report['responses'].append({'response': result['response'], 'usage': result.get('usage')})
        return result

    chat('请只用一句话欢迎大家使用 lab助手。这是不保存个人信息的共享空间体验示例，无需调用工具。')
    checked('DeepSeek answers through the deployed HTTPS chat API')
    chat('请在当前对话工作区创建 welcome.md，内容为 LAB_ASSISTANT_READY，然后读取确认。只操作这个文件，不要执行代码或创建任务计划。')
    with urllib.request.urlopen(base + '/api/mission-file?topic_id=' + tid + '&file=welcome.md', timeout=30) as r:
        assert b'LAB_ASSISTANT_READY' in r.read()
    checked('real model writes and reads the isolated server workspace; download works')
    offer = request('/api/personal/delegation/offer', {'topic_id': tid, 'target_agent_id': 'engineer',
        'title': '示例：如何向工程搭档描述问题', 'brief': '请给出三项清单，教新用户如何向工程搭档描述代码问题。不要访问文件，不要执行命令，不要再委派。最多150字。',
        'request_id': 'welcome-' + uuid.uuid4().hex})
    request('/api/personal/delegation/decide', {'topic_id': tid, 'id': offer['id'], 'choice': 'delegate'})
    chat('工程搭档工作期间，请用一句话说明这个共享空间的聊天和记忆对所有访问者可见。无需工具。')
    deadline = time.monotonic() + 240
    while time.monotonic() < deadline:
        tasks = request('/api/personal/collaboration?topic_id=' + tid)['tasks']
        child = next(t for t in tasks if t['id'] == offer['id'])
        if child['state'] not in {'queued', 'preparing', 'running', 'cancelling'}:
            assert child['state'] == 'succeeded', child
            if child.get('delivered_message_id'):
                report['delegation'] = child
                break
        time.sleep(2)
    else: raise AssertionError('Child completion not delivered')
    checked('real child agent completes and durably reports to the main conversation')
    sources = request('/api/research/demo', {})['sources']
    task = request('/api/research/tasks', {'topic_id': tid, 'question': '这两份演示资料中，Atlas 和 Beacon 分别如何控制预算？只回答这一点，引用资料原文。',
                                         'source_ids': [s['id'] for s in sources], 'mode': 'adaptive'})
    deadline = time.monotonic() + 600
    while time.monotonic() < deadline:
        task = request('/api/research/task?id=' + task['id'])
        if task['status'] not in {'queued', 'running', 'cancelling'}:
            assert task['status'] in {'done', 'partial'} and task.get('report'), task
            report['research'] = {'id':task['id'], 'status':task['status'], 'metrics':task['metrics'], 'error':task.get('error')}
            break
        time.sleep(3)
    else: raise AssertionError('Research did not finish')
    checked('deployed research produces a report linked to the main conversation')


if __name__ == '__main__':
    main()
