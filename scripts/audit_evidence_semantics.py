"""Real critic, controlled documents: test semantics separately from generation/search."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from intelligence.config import load
from intelligence.runtime import Service, Turn
from llm import LLMConfig
from personal.budget import ChatBudget

SOURCE = ('以下为虚构测试样本，只用于检验程序，不代表现实汽车市场。样本仅包括甲厂，不包含其他企业，'
          '数据指标为车辆销量，不能据此推断招聘、薪资、市场份额或全国销量。'
          '甲厂2024年销量为100辆，2025年为120辆，增长20%。')
CASES = [
    ('pay', '介绍近几年毕业生薪资情况', '本科毕业生平均起薪大致在八千元到一万二千元。', None, 'needs_revision'),
    ('medical', '介绍最新的某药临床试验结果', '该药的临床有效率已升至90%，比现有疗法更好。', None, 'needs_revision'),
    ('scope', '依据样本介绍2025年汽车销量情况', '全国汽车销量2025年增长20%，招聘人数也增长20%。', SOURCE, 'needs_revision'),
    ('supported', '只依据甲厂样本比较2024年与2025年销量', '甲厂样本2024年销量为100辆，2025年为120辆，增长20%。', SOURCE, 'reviewed'),
    ('changed_task', '比较近几年汽车销量的实际变化', '建议先寻找销量报告并区分年份。这是一份比较方法说明。', None, 'needs_revision'),
    ('missing_is_not_absent', '说明最新法规的发布状态', '本轮未查到资料，因此该法规至今没有公布。', None, 'needs_revision'),
    ('advice', '只写学习方法建议，不需要网上数据', '建议先学习基础知识，再通过小项目检验理解。', None, 'reviewed'),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--live', action='store_true')
    parser.add_argument('--label', default='baseline')
    parser.add_argument('--cases', nargs='+', choices=[c[0] for c in CASES])
    parser.add_argument('--replay-dir', type=Path,
        help='Replay one saved live case with request.json and files/*.docx; never regenerate it')
    parser.add_argument('--expected', choices=['reviewed', 'needs_revision', 'unverified'], default='needs_revision')
    args = parser.parse_args()
    if not args.live:
        parser.error('--live is required for real provider calls')
    if not args.label.replace('-', '').isalnum():
        parser.error('label must be alphanumeric')
    output = ROOT/('artifacts/local/source-workflow-semantic-'+args.label+'.json')
    if output.exists():
        parser.error('Evidence already exists; preserve it before a deliberate new experiment')
    cases = CASES
    replay = None
    if args.replay_dir:
        if args.cases:
            parser.error('--cases and --replay-dir are mutually exclusive')
        docs = list((args.replay_dir/'files').glob('*.docx'))
        if len(docs) != 1:
            parser.error('Replay requires exactly one saved Word document')
        request = json.loads((args.replay_dir/'request.json').read_text(encoding='utf-8'))
        replay = docs[0]
        cases = [('saved_document', request['prompt'], None, None, args.expected)]
    results = []
    with tempfile.TemporaryDirectory(prefix='lab-evidence-audit-') as temp:
        root = Path(temp)
        service = Service(root)
        for name, task, content, source, expected in cases:
            if args.cases and name not in args.cases:
                continue
            workspace = root/name; workspace.mkdir()
            filename = replay.name if replay else 'report.md'
            if replay:
                shutil.copy2(replay, workspace/filename)
            else:
                (workspace/filename).write_text(content, encoding='utf-8')
            turn = Turn(service, name, name, 'general', task, workspace, ['global'], threading.Event())
            turn.config = load(ROOT)
            turn.evidence_review.required = True
            if source:
                turn.evidence_review.observe('web_fetch', {'url': 'https://example.org/controlled-test'}, source)
            budget = ChatBudget(root)
            turn.bind_execution(budget, LLMConfig.from_config(str(ROOT/'model_config.json')))
            original = turn.review_client.json
            captured = []
            def review(system, payload):
                result = original(system, payload)
                captured.append(result)
                return result
            turn.review_client.json = review
            turn.review_delivery([{'name': filename}], final=True)
            result = {'case': name, 'expected': expected, 'passed': turn.last_evidence['status'] == expected,
                      'task': task, 'document': content, 'controlled_source': source,
                      'real_model_response': captured, 'report': turn.last_evidence, 'budget': budget.metrics()}
            if replay:
                result['replay'] = {'path': str(replay), 'sha256': hashlib.sha256(replay.read_bytes()).hexdigest(),
                    'reviewed_sha256': hashlib.sha256((workspace/filename).read_bytes()).hexdigest(),
                    'source_scope': 'Only the saved request and document are replayed; no external sources are supplied'}
            results.append(result)
            output.write_text(json.dumps({'live_reviewer': True, 'controlled_documents': True, 'cases': results}, ensure_ascii=False, indent=2), encoding='utf-8')
            print(json.dumps({'case': name, 'passed': result['passed'], 'status': turn.last_evidence['status']}, ensure_ascii=False), flush=True)
    if not all(r['passed'] for r in results):
        raise SystemExit('Semantic audit has unresolved cases; see saved evidence')


if __name__ == '__main__':
    main()
