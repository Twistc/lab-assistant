"""Role navigation acceptance in an isolated copy, without paid model calls."""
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

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = '''from pathlib import Path
import json
Path('data').mkdir(exist_ok=True)
import server, app
from personal.api import create_role_topic
original_create = server.create_server
def create(port, host='127.0.0.1'):
    http = original_create(port, host)
    topics = []
    for agent, title, answer in [
        ('general', '把这周的计划理清楚', '可以先把目标分成学习、项目和求职三部分，每天保留一项最重要的事。'),
        ('general', '我的 Agent 实习准备', '我们一起梳理项目亮点，再准备一份可以反复练习的面试讲解。'),
        ('engineer', '文件下载接口的设计', '先确认文件归属和下载响应，再核对中文文件名以及扩展名。'),
        ('researcher', '比较检索与记忆方案', '我们从原始资料出发，分别核对检索范围、上下文成本与更新机制。'),
    ]:
        topic = create_role_topic(server.Handler, {'agent_id':agent, 'title':title}, str(Path.cwd()))
        topics.append(topic)
        server.Handler.db.add_message(topic['id'], 'user', title)
        server.Handler.db.add_message(topic['id'], 'ai', answer)
    server.Handler.db.set_active_topic_id(topics[0]['id'])
    Path('fixture-topics.json').write_text(json.dumps(topics, ensure_ascii=False), encoding='utf-8')
    return http
def stream(*args, **kwargs):
    yield {'type':'text_delta', 'delta':'收到，我们可以在这段对话里继续。'}
    yield {'type':'done', 'finish_reason':'stop', 'usage':{'prompt_tokens':20, 'completion_tokens':12}}
server.create_server = create
server.chat_stream_cached = stream
app.main()
'''


def run(sandbox, output):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    report = {'isolated': True, 'model': 'deterministic fixture', 'checks': []}

    def request(path, data=None):
        req = urllib.request.Request(base + path, data=None if data is None else json.dumps(data).encode(),
                                     headers={'Content-Type': 'application/json'})
        with opener.open(req, timeout=20) as response:
            return json.loads(response.read())

    def checked(text):
        report['checks'].append(text)
        (output / 'companion-ui.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(text, flush=True)

    (sandbox / 'companion_fixture.py').write_text(FIXTURE, encoding='utf-8')
    with (output / 'companion-ui.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([sys.executable, '-u', 'companion_fixture.py', '--port', str(port)], cwd=sandbox,
                                   stdout=log, stderr=subprocess.STDOUT,
                                   creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        try:
            deadline = time.monotonic() + 40
            while time.monotonic() < deadline:
                try:
                    request('/api/health')
                    break
                except OSError:
                    assert process.poll() is None, 'Fixture exited; check companion-ui.log'
                    time.sleep(.2)
            else:
                raise AssertionError('Fixture startup timed out')
            seeded = json.loads((sandbox / 'fixture-topics.json').read_text(encoding='utf-8'))
            with sync_playwright() as pw:
                browser = pw.chromium.launch(channel='msedge', headless=True)
                page = browser.new_page(viewport={'width':1440, 'height':1000})
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.add_init_script("localStorage.setItem('lab-assistant:onboarding:v1','done')")
                page.goto(base)
                expect(page.locator('.companion-group')).to_have_count(4)
                expect(page.locator('.companion-group').first).to_have_attribute('data-agent-id', 'general')
                expect(page.locator('.companion-primary .companion-badge')).to_have_text('主助手')
                expect(page.locator('.companion-primary .topic-item')).to_have_count(2)
                engineering = page.locator('.companion-group[data-agent-id="engineer"]')
                expect(engineering.locator('.topic-item')).to_have_count(1)
                assert engineering.get_by_text(seeded[0]['title']).count() == 0
                checked('Main companion is first and each conversation appears only under its owner')

                engineering.locator('.companion-toggle').click()
                engineering.locator('.topic-item').click()
                page.wait_for_function('id => window.currentTopic?.id === id', arg=seeded[2]['id'])
                expect(page.locator('#pa-active-role')).to_contain_text('工程搭档')
                expect(page.locator('#pa-main-tag')).to_be_hidden()
                page.locator('#msgInput').fill('这份草稿留给工程伙伴')
                page.locator('.companion-primary .topic-item').first.click()
                page.wait_for_function("window.currentTopic?.agent_id === 'general'")
                engineering.locator('.topic-item').click()
                expect(page.locator('#msgInput')).to_have_value('这份草稿留给工程伙伴')
                checked('Opening role histories preserves per-conversation drafts and current role identity')

                research_toggle = page.locator('[data-companion-action="toggle"][data-agent-id="researcher"]')
                research_toggle.click()
                research_toggle.click()
                page.evaluate('loadTopics()')
                expect(research_toggle).to_have_attribute('aria-expanded', 'false')
                page.reload()
                expect(research_toggle).to_have_attribute('aria-expanded', 'false')
                checked('Collapsed groups survive topic refreshes and browser reloads')

                page.locator('[data-companion-action="toggle"][data-agent-id="everyday"]').click()
                page.locator('[data-companion-action="new"][data-agent-id="everyday"]').click()
                page.wait_for_function("window.currentTopic?.agent_id === 'everyday'")
                tid = page.evaluate('window.currentTopic.id')
                assert request('/api/personal/state?topic_id=' + tid)['agent']['id'] == 'everyday'
                expect(page.locator('#agent-picker')).not_to_be_visible()
                expect(page.locator('.workspace-welcome')).to_be_visible()
                page.locator('[data-starter]').first.click()
                expect(page.locator('#msgInput')).not_to_be_empty()
                page.locator('#msgInput').fill('保留原先输入的内容')
                page.locator('[data-starter]').last.click()
                expect(page.locator('#msgInput')).to_have_value('保留原先输入的内容')
                checked('Direct new-chat binds the selected role; welcome prompts do not overwrite existing drafts')

                page.locator('#searchInput').fill('文件下载')
                expect(page.locator('#topicList .ss-status')).to_contain_text('全部伙伴')
                expect(page.locator('#topicList .t-role')).to_contain_text('工程搭档')
                page.locator('#searchClearBtn').click()
                expect(page.locator('.companion-group')).to_have_count(4)
                checked('Global search identifies the owning role and restores grouped navigation when cleared')

                custom = request('/api/personal/agents', {'name':'写作伙伴', 'nickname':'小墨', 'purpose':'整理表达', 'personality':'清晰耐心', 'instructions':''})
                page.evaluate("window.dispatchEvent(new Event('lab-assistant:roles-changed'))")
                custom_group = page.locator(f'.companion-group[data-agent-id="{custom["id"]}"]')
                expect(custom_group).to_be_visible()
                custom_group.locator('.companion-toggle').click()
                custom_group.locator('.companion-new').click()
                page.wait_for_function('id => window.currentTopic?.agent_id === id', arg=custom['id'])
                request('/api/personal/agents', {**custom, 'agent_id':custom['id'], 'status':'archived', 'expected_revision':custom['revision']})
                page.evaluate("window.dispatchEvent(new Event('lab-assistant:roles-changed'))")
                expect(custom_group).to_have_class('companion-group is-current is-archived')
                expect(custom_group.locator('.topic-item')).to_have_count(1)
                expect(custom_group.locator('.companion-new')).to_have_count(0)
                checked('New custom companions appear; archived companions keep history and disallow new chats')

                # Exercise retained row actions inside the new nested conversation list.
                engineering.locator('.topic-item').press('Enter')
                page.wait_for_function('id => window.currentTopic?.id === id', arg=seeded[2]['id'])
                engineering.locator('.topic-swipe').hover()
                engineering.locator('.act-rename').click()
                page.locator('.ui-dlg-field').fill('文件下载接口与命名设计')
                page.locator('.ui-dlg-btn.primary').click()
                expect(engineering.locator('.t-title')).to_have_text('文件下载接口与命名设计')
                assert next(t for t in request('/api/topics')['topics'] if t['id'] == seeded[2]['id'])['agent_id'] == 'engineer'
                engineering.locator('.companion-new').click()
                page.wait_for_function('id => window.currentTopic?.id !== id', arg=seeded[2]['id'])
                disposable = page.evaluate('window.currentTopic.id')
                current_row = engineering.locator('.topic-swipe').filter(has=page.locator('.topic-item.active'))
                current_row.hover()
                current_row.locator('.act-delete').click()
                page.locator('.ui-dlg-btn.danger').click()
                expect(engineering.locator('.topic-item')).to_have_count(1)
                page.wait_for_function('id => window.currentTopic?.id === id', arg=seeded[2]['id'])
                assert all(t['id'] != disposable for t in request('/api/topics')['topics'])
                checked('Keyboard opens histories; rename and delete retain ownership and stay with the same companion')

                primary_toggle = page.locator('.companion-primary .companion-toggle')
                if primary_toggle.get_attribute('aria-expanded') == 'false':
                    primary_toggle.click()
                page.locator('.companion-primary .companion-new').click()
                page.wait_for_function("window.currentTopic?.agent_id === 'general'")
                expect(page.locator('#pa-main-tag')).to_be_visible()
                page.locator('#msgInput').fill('你好')
                with page.expect_response(lambda r: r.url.endswith('/api/chat') and r.request.method == 'POST', timeout=45000):
                    page.locator('#btnSend').click()
                expect(page.locator('#chatBox')).to_contain_text('收到，我们可以在这段对话里继续。')
                page.wait_for_function('Object.keys(window._sendingTopics).length === 0')
                checked('Chat still runs through real HTTP with a deterministic model')

                # Finished task cards are a dismissible view of durable task records.
                parent = page.evaluate('window.currentTopic.id')
                page.locator('#pa-collaboration-button').click()
                collaboration_dialog = page.locator('#collaboration-dialog')
                collaboration_dialog.locator('[name="title"]').fill('生成一学期课堂成绩 Excel 表格')
                collaboration_dialog.locator('[name="brief"]').fill('整理课程与成绩。这里使用固定响应验证任务卡交互。')
                collaboration_dialog.locator('[type="submit"]').click()
                task_card = page.locator('#collaboration-panel .co-card').filter(has_text='生成一学期课堂成绩 Excel 表格')
                expect(task_card.locator('[data-choice="delegate"]')).to_be_visible()
                expect(task_card.locator('[data-dismiss]')).to_have_count(0)
                task_card.locator('[data-choice="delegate"]').click()
                expect(task_card.locator('[data-dismiss]')).to_be_visible(timeout=30000)
                completed = request('/api/personal/collaboration?topic_id=' + parent)['tasks'][0]
                assert completed['state'] == 'succeeded'
                task_card.locator('[data-dismiss]').click()
                expect(page.locator('#collaboration-panel')).to_be_hidden()
                page.reload()
                expect(page.locator('#pa-active-role')).to_contain_text('日常伙伴')
                page.locator('#pa-collaboration-button').click()
                history = collaboration_dialog.locator(f'[data-task-id="{completed["id"]}"]')
                expect(history).to_contain_text('卡片已收起')
                expect(page.locator('#collaboration-panel')).to_be_hidden()
                history.locator('[data-card-visibility="show"]').click()
                expect(task_card.locator('[data-dismiss]')).to_be_visible()
                history.locator('[data-card-visibility="hide"]').click()
                expect(page.locator('#collaboration-panel')).to_be_hidden()
                history.locator('[data-open]').click()
                page.wait_for_function('id => window.currentTopic?.id === id', arg=completed['child_topic_id'])
                expect(task_card.locator('[data-dismiss]')).to_be_visible()
                page.locator('#pa-collaboration-button').click()
                expect(collaboration_dialog.locator('[data-task-history]')).to_contain_text(completed['title'])
                expect(collaboration_dialog.locator('form')).to_have_count(0)
                collaboration_dialog.locator('[data-open]').click()
                page.wait_for_function('id => window.currentTopic?.id === id', arg=parent)
                page.locator('#pa-collaboration-button').click()
                expect(history).to_contain_text('卡片已收起')
                collaboration_dialog.locator('[data-close]').click()
                expect(page.locator('#collaboration-panel')).to_be_hidden()
                retained = next(t for t in request('/api/personal/collaboration?topic_id=' + parent)['tasks'] if t['id'] == completed['id'])
                assert retained['state'] == 'succeeded' and retained['child_topic_id'] == completed['child_topic_id']
                checked('Finished cards stay dismissed after reload and switching; history restores cards and opens results without changing task state')

                page.locator('.companion-primary .companion-new').click()
                expect(page.locator('.workspace-welcome')).to_be_visible()
                page.wait_for_function('document.querySelector("#topicList").scrollTop === 0')
                expect(page.locator('#pa-role-detail')).not_to_be_empty()
                # Present the overview with main history open and peers ready to expand.
                opened_peers = page.locator('.companion-group:not(.companion-primary) .companion-toggle[aria-expanded="true"]')
                for _ in range(opened_peers.count()):
                    opened_peers.first.click()
                page.locator('#topicList').evaluate('el => el.scrollTop = 0')
                page.screenshot(path=str(output / 'companions-desktop.png'), full_page=True, animations='disabled')
                page.evaluate("setTheme('black')")
                expect(page.locator('html')).to_have_attribute('data-theme', 'black')
                page.screenshot(path=str(output / 'companions-dark.png'), animations='disabled')
                page.evaluate("setTheme('white')")

                page.set_viewport_size({'width':390, 'height':844})
                page.evaluate('closeSidebar(false)')
                page.wait_for_function('getComputedStyle(document.querySelector("#overlay")).opacity === "0"')
                page.wait_for_function('document.querySelector("#sidebar").getBoundingClientRect().right <= 1')
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
                page.screenshot(path=str(output / 'companions-mobile.png'), animations='disabled')
                page.locator('#btnMenu').click()
                expect(page.locator('.companion-primary')).to_be_visible()
                page.wait_for_function('Math.abs(document.querySelector("#sidebar").getBoundingClientRect().x) < 1')
                page.screenshot(path=str(output / 'companions-mobile-sidebar.png'), animations='disabled')
                # Drawer width must follow responsive CSS, not the old 280px constant.
                page.locator('.companion-primary').evaluate('''el => el.dispatchEvent(new TouchEvent('touchstart', {
                    bubbles:true, touches:[new Touch({identifier:1, target:el, clientX:30, clientY:180})]
                }))''')
                assert abs(page.evaluate('SIDEBAR_W - sidebar.getBoundingClientRect().width')) < 1
                page.locator('.companion-primary').dispatch_event('touchcancel')
                checked('Desktop, dark theme and mobile at 390px render without horizontal overflow')

                page.evaluate('closeSidebar(false)')
                page.locator('#pa-memory-button').click()
                expect(page.locator('#personal-dialog')).to_be_visible()
                page.locator('#pa-close').click()
                page.locator('#pa-research-button').click()
                page.wait_for_url('**/research?topic_id=*')
                expect(page.locator('#personal-return')).to_be_visible()
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
                page.set_viewport_size({'width':1440, 'height':1000})
                page.screenshot(path=str(output / 'companions-research.png'), full_page=True, animations='disabled')
                page.locator('#personal-return').click()
                page.wait_for_url('**/?topic_id=*')
                expect(page.locator('.companion-group')).to_have_count(5)
                assert not errors, errors
                checked('Memory dialog and research return work with no browser JavaScript errors')
                browser.close()
        finally:
            if os.name == 'nt':
                subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'], capture_output=True, check=False,
                               creationflags=subprocess.CREATE_NO_WINDOW)
            else:
                process.terminate()
            process.wait(timeout=15)


def main():
    output = ROOT / 'artifacts/local'
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='lab-companion-ui-') as temp:
        sandbox = Path(temp) / 'app'
        shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns(
            '.git', '.venv*', 'data', 'artifacts', 'logs', 'models', 'node_modules', '__pycache__', '*.pyc',
            'model_config.json', 'server_config.json', 'intelligence_config.json', 'custom_providers.json'))
        run(sandbox, output)


if __name__ == '__main__':
    main()
