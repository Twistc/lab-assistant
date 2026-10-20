"""Re-evaluate immutable saved outputs; never calls a provider or edits artifacts."""
import argparse
import copy
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.eval_feature_matrix import dump, sha
from scripts.eval_live_matrix import judge_chat, EVALUATOR_VERSION


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--input',type=Path,required=True)
    parser.add_argument('--output-name',default='rescored-v4.json')
    args=parser.parse_args();dest=args.input/args.output_name
    if dest.exists():raise SystemExit('Refusing to overwrite an existing score report')
    original=args.input/'summary.json';data=copy.deepcopy(json.loads(original.read_text(encoding='utf-8')))
    frozen=json.loads((args.input/'frozen-dataset.json').read_text(encoding='utf-8'))
    snapshot=json.loads((args.input/'manifest.json').read_text(encoding='utf-8'))
    if sha(json.dumps(frozen,ensure_ascii=False,sort_keys=True))!=snapshot['dataset_sha256']:
        raise SystemExit('Frozen dataset hash mismatch')
    cases={c['id']:c for c in frozen}
    changes=[];hashes={}
    for row in data['rows']:
        folder=args.input/row['id'];response=folder/'response.json'
        if not response.exists():continue
        for path in [response,*sorted(folder.glob('*.docx'))]:hashes[path.relative_to(args.input).as_posix()]=sha(path.read_bytes())
        old={key:row.get(key) for key in ('quality_checks','quality_pass','success')}
        checks=judge_chat(cases[row['case']],json.loads(response.read_text(encoding='utf-8')),folder)
        row.update(quality_checks=checks,quality_pass=all(checks.values()),success=row['status']=='done' and all(checks.values()))
        new={key:row[key] for key in old}
        if old!=new:changes.append({'id':row['id'],'before':old,'after':new})
    data['rescoring']={'version':EVALUATOR_VERSION,'original_summary_sha256':sha(original.read_bytes()),
        'evaluator_sha256':sha((ROOT/'scripts/eval_live_matrix.py').read_bytes()),
        'reason':'Full-sentence gold equivalences for fixed translation; no changes to prompts, saved outputs or budgets',
        'artifact_sha256':hashes,'changes':changes,'new_provider_calls':0}
    dump(dest,data)
    print(json.dumps({'saved':str(dest),'changed_rows':len(changes),'success':sum(r.get('success',False) for r in data['rows']),
                      'total':len(data['rows'])},ensure_ascii=False))


if __name__=='__main__':main()
