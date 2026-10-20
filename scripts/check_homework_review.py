"""Recheck a recorded document task in an isolated workspace.

Default uses an intentionally permissive review fixture to exercise the program
guard. --live spends one actual review call, without regenerating the document.
No original files, chat rows or run records are changed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from intelligence.config import load
from intelligence.runtime import Service, Turn
from llm import LLMConfig
from personal.budget import ChatBudget


class PermissiveReviewer:
    def json(self, system, payload):
        data = json.loads(payload)
        return {'coverage': {'status': 'complete', 'basis': 'analysis', 'reason': 'permissive fixture', 'missing': []},
                'statements': [{'id': p['id'], 'verdict': 'analysis', 'basis': 'advice', 'evidence': []}
                               for p in data['statements']]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--topic', required=True)
    parser.add_argument('--live', action='store_true')
    args = parser.parse_args()
    with sqlite3.connect((ROOT/'data/intelligence.db').as_uri()+'?mode=ro', uri=True) as db:
        db.row_factory = sqlite3.Row
        run = dict(db.execute('SELECT * FROM runs WHERE topic_id=? ORDER BY created DESC LIMIT 1', (args.topic,)).fetchone())
        recorded = json.loads(run['report'])
        events = [(kind, json.loads(data)) for kind, data in db.execute('SELECT kind,data FROM events WHERE run_id=? ORDER BY id', (run['id'],))]
    with sqlite3.connect((ROOT/'data/chat.db').as_uri()+'?mode=ro', uri=True) as db:
        users = db.execute("SELECT text,args FROM messages WHERE topic_id=? AND role='user' ORDER BY id", (args.topic,)).fetchall()
        text = next(text for text, meta in users if json.loads(meta or '{}').get('request_id') == run['request_id'])
    origin = (ROOT/'data/missions'/args.topic/'workspace').resolve()
    assert origin.is_relative_to((ROOT/'data/missions').resolve())
    documents = [item for item in recorded['verification']['files'] if item['path'].endswith('.docx')]
    with tempfile.TemporaryDirectory(prefix='lab-homework-review-') as temp:
        root = Path(temp); workspace = root/'workspace'; workspace.mkdir()
        artifacts = []
        for item in documents:
            source = (origin/item['path']).resolve()
            assert source.is_relative_to(origin)
            assert hashlib.sha256(source.read_bytes()).hexdigest() == item['sha256'], 'Original document has changed'
            shutil.copy2(source, workspace/source.name)
            artifacts.append({'name': source.name})
        turn = Turn(Service(root), 'fixture', 'fixture', 'general', text, workspace, ['global'], threading.Event())
        budget = ChatBudget(root)
        if args.live:
            turn.config = load(ROOT)
            turn.bind_execution(budget, LLMConfig.from_config(str(ROOT/'model_config.json')))
        else:
            turn.review_client = PermissiveReviewer()
        turn.review_delivery(artifacts, final=True)
        report = turn.verify(artifacts)
        result = {'isolated': True, 'mode': 'live' if args.live else 'fixture', 'original_request_id': run['request_id'],
                  'original_status': run['status'], 'original_verification': recorded['verification'],
                  'original_search_progress': recorded.get('search_progress'),
                  'original_model_calls': [data for kind, data in events if kind == 'model_call'],
                  'original_review_calls': sum(kind == 'review_call' for kind, _ in events),
                  'original_decisions': [data for kind, data in events if kind == 'decision'],
                  'requirements': turn.requirements.public(), 'verification': report, 'budget': budget.metrics()}
        output = ROOT/'artifacts/local'; output.mkdir(parents=True, exist_ok=True)
        (output/('homework-quality-'+result['mode']+'.json')).write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        assert turn.requirements.document
        assert report['evidence']['status'] == 'needs_revision', report['evidence']
        assert report['status'] == 'failed', 'The original document changed the required title'
        if args.live:
            assert budget.calls == 1
        for item in documents:
            assert hashlib.sha256((origin/item['path']).read_bytes()).hexdigest() == item['sha256']
        print(json.dumps({'original_status': run['status'], 'requirements': turn.requirements.public(),
                          'status': report['status'], 'evidence': report['evidence']['status'],
                          'issues': [f.get('issues', []) for f in report['evidence']['files']],
                          'budget': budget.metrics()}, ensure_ascii=False))


if __name__ == '__main__':
    main()
