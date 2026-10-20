"""Offline validation on a fresh source-only copy; never reuse an old snapshot."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--suite', choices=['focused', 'unit', 'all'], default='all')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    sandbox = out / 'sandbox'
    shutil.copytree(ROOT, sandbox, ignore=shutil.ignore_patterns('.git', '.venv*', 'data', 'artifacts', 'ai_downloads',
        'logs', 'models', 'node_modules', '__pycache__', '*.pyc', '*_config.json', 'custom_providers.json', '.env', 'reminders.json', 'knowledge_base'))
    manifest = {p.relative_to(sandbox).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sandbox.rglob('*') if p.is_file()}
    (out / 'source-manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    base = [sys.executable, '-X', 'utf8']
    commands = [('python', base + ['-m', 'unittest', 'discover', '-s', 'tests', '-v'] +
                 (['-p', 'test_harness_resilience.py'] if args.suite == 'focused' else [])),
                ('node', ['node', '--test', 'tests/chat_identity.test.js', 'tests/money.test.js']),
                ('javascript', ['node', '--check', 'public/intelligence.js'])]
    if args.suite == 'all':
        commands += [(name, base + ['scripts/' + name + '.py']) for name in ('smoke_execution_contract',
            'smoke_runtime_boundaries', 'smoke_collaboration', 'smoke_shared', 'smoke_task_quality', 'smoke_turn_completion',
            'smoke_harness_resilience')]
    rows = []
    for name, command in commands:
        print('START ' + name, flush=True)
        started = time.monotonic()
        with (out / (name + '.log')).open('w', encoding='utf-8') as log:
            try:
                result = subprocess.run(command, cwd=sandbox, stdout=log, stderr=subprocess.STDOUT, timeout=360,
                    env={**os.environ, 'PYTHONIOENCODING': 'utf-8', 'LAB_PUBLIC_MODE': '0'},
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
                row = {'name': name, 'exit_code': result.returncode}
            except (OSError, subprocess.TimeoutExpired) as error:
                row = {'name': name, 'exit_code': None, 'error': str(error)}
        row['seconds'] = round(time.monotonic() - started, 3)
        rows.append(row)
        (out / 'results.json').write_text(json.dumps(rows, indent=2), encoding='utf-8')
        print(json.dumps(row), flush=True)
    return int(any(row['exit_code'] != 0 for row in rows))


if __name__ == '__main__':
    raise SystemExit(main())
