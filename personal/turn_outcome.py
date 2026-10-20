"""Deliver files independently of a model's final prose, including budget stops."""
import os
from pathlib import Path
from urllib.parse import urlencode


def workspace_snapshot(workspace, limit=4000):
    base = Path(workspace).resolve()
    result = {}
    visited = 0
    for directory, folders, files in os.walk(base, followlinks=False):
        folders[:] = sorted(f for f in folders if not f.startswith('.') and
                            f not in {'node_modules', '__pycache__'} and
                            not (Path(directory) / f).is_symlink())
        for name in sorted(files):
            visited += 1
            if visited > limit:
                return result
            path = Path(directory) / name
            try:
                if name.startswith('.') or path.is_symlink() or not path.resolve().is_relative_to(base):
                    continue
                stat = path.stat()
                result[path.relative_to(base).as_posix()] = (stat.st_mtime_ns, stat.st_size)
            except OSError:
                continue
    return result


class TurnOutcome:
    def __init__(self, workspace, topic_id):
        self.workspace, self.topic_id = workspace, topic_id
        self.before = workspace_snapshot(workspace)
        self.last_error = ''

    def record(self, name, result):
        value = result.get('result', result) if isinstance(result, dict) else {}
        if not isinstance(value, dict):
            return
        error = value.get('error') or value.get('warning')
        if not error and (value.get('ok') is False or value.get('exit_code', 0) not in (None, 0)):
            error = value.get('stderr') or '工具执行未成功'
        if error:
            self.last_error = name + '：' + str(error)[:400]
        elif name not in {'write_draft', 'update_task_brief', 'project_state'}:
            self.last_error = ''

    def artifacts(self):
        after = workspace_snapshot(self.workspace)
        names = [name for name, stamp in after.items() if self.before.get(name) != stamp]
        # Deliver documents first, but retain generated source files as well.
        names.sort(key=lambda name: (Path(name).suffix.lower() not in {
            '.xlsx', '.csv', '.pdf', '.docx', '.pptx', '.html', '.md'}, name))
        return [{'name': name, 'size': after[name][1], 'topic_id': self.topic_id,
                 'url': '/api/mission-file?' + urlencode({'topic_id': self.topic_id, 'file': name})}
                for name in names[:20]]

    def paused_response(self, reason, artifacts):
        text = '本轮已暂停：' + (reason or '达到本轮执行上限') + '。'
        if artifacts:
            text += '\n\n工作区已有本轮新增或更新的文件，可从下方下载；任务尚未完成最终确认。'
        else:
            text += '\n\n本轮未检测到新增或更新的可下载文件。'
        if self.last_error:
            text += '\n\n最近遇到的问题：' + self.last_error
        text += '\n\n可以在当前任务对话继续，已有文件会保留。'
        return text


def append_artifacts(text, artifacts):
    links = []
    for artifact in artifacts:
        if artifact['url'] in text:
            continue
        label = artifact['name'].replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]').replace('\n', ' ').replace('\r', ' ')
        links.append('- [' + label + '](' + artifact['url'] + ')')
    return text + ('\n\n本轮文件：\n\n' + '\n'.join(links) if links else '')
