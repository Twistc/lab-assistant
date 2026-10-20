"""Bounded artifact and execution snapshots for reviewing local computation."""
import hashlib
from pathlib import Path

from intelligence.verification import safe_path


class WorkspaceEvidence:
    def __init__(self, root=None):
        self.root = root
        self.executions = []
        self.snapshot = {'artifacts': [], 'executions': []}

    def observe(self, name, args, result):
        value = result.get('result', result) if isinstance(result, dict) else None
        if self.root is None or name != 'run_python' or not isinstance(value, dict) or type(value.get('exit_code')) is not int:
            return
        try:
            path = safe_path(self.root, args.get('path', ''))
            if path.stat().st_size > 1_000_000:
                return
            self.executions.append({'tool': name, 'path': path.relative_to(Path(self.root).resolve()).as_posix(),
                                    'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'exit_code': value['exit_code']})
            self.executions = self.executions[-16:]
        except (OSError, ValueError, TypeError):
            return

    def sync(self, artifacts, ledger):
        # Re-read selected sibling data on every check; never cite the report
        # as proof of itself, inspect unlisted files, or retain deleted inputs.
        for key, source in list(ledger.sources.items()):
            if source.get('kind') == 'workspace_data':
                del ledger.sources[key]
        records, local_count = [], 0
        for item in artifacts[:40] if self.root is not None else []:
            try:
                path = safe_path(self.root, item['name'])
                if not path.is_file():
                    continue
                size = path.stat().st_size
                name = path.relative_to(Path(self.root).resolve()).as_posix()
                data = path.read_bytes() if size <= 1_000_000 else None
                digest = hashlib.sha256(data).hexdigest() if data is not None else None
                records.append({'path': name, 'size': size, 'sha256': digest})
                if path.suffix.lower() not in {'.csv', '.json'} or size > 100000 or local_count >= 8:
                    continue
                content = data.decode('utf-8-sig')
                if not content.strip():
                    continue
                key = 'src_ws_' + hashlib.sha256(name.encode()).hexdigest()[:12]
                ledger.sources[key] = {'id': key, 'kind': 'workspace_data', 'url': 'workspace:' + name,
                    'content': content, 'sha256': hashlib.sha256(content.encode()).hexdigest(), 'file_sha256': digest,
                    'scope': '仅证明本对话工作区数据快照及可据此核算的样本结果，不证明外部世界真实性'}
                local_count += 1
            except (OSError, ValueError, TypeError, KeyError):
                continue
        hashes = {r['path']: r['sha256'] for r in records}
        self.snapshot = {'artifacts': records, 'omitted_artifacts': max(0, len(artifacts)-40),
                         'executions': [{**e, 'matches_current_file': hashes.get(e['path']) == e['sha256']} for e in self.executions],
                         'scope': '文件存在与脚本退出码是运行事实，退出码为0不等于计算必然正确；需核对数据和结论。'}
        return self.snapshot
