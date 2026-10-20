"""Save the final deterministic regressions in a new isolated round directory."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.eval_feature_matrix import dump, manifest


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();output=args.output.resolve();output.mkdir(parents=True,exist_ok=False)
    dump(output/'manifest.json',manifest())
    commands=[['-m','unittest','discover','-s','tests'],
              ['scripts/smoke_task_quality.py','--homework'],['scripts/smoke_turn_completion.py']]
    rows=[]
    with tempfile.TemporaryDirectory(prefix='lab-final-regression-') as temp:
        sandbox=Path(temp)/'app'
        shutil.copytree(ROOT,sandbox,ignore=shutil.ignore_patterns('.git','.venv*','data','artifacts','logs',
            'models','node_modules','__pycache__','*.pyc','*_config.json','custom_providers.json','.env','ai_downloads'))
        for index,command in enumerate(commands):
            print('START '+' '.join(command),flush=True);start=time.monotonic()
            with (output/f'command-{index}.log').open('w',encoding='utf-8') as log:
                try:
                    result=subprocess.run([sys.executable,'-X','utf8',*command],cwd=sandbox,
                        stdout=log,stderr=subprocess.STDOUT,timeout=300,
                        env={**os.environ,'PYTHONIOENCODING':'utf-8'},
                        creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0)
                    row={'args':command,'exit_code':result.returncode}
                except subprocess.TimeoutExpired:
                    row={'args':command,'exit_code':None,'error':'timeout_300_seconds'}
            row['elapsed_seconds']=time.monotonic()-start;rows.append(row)
            dump(output/'commands.json',rows);print(json.dumps(row),flush=True)
        if (sandbox/'artifacts').exists():shutil.copytree(sandbox/'artifacts',output/'artifacts')
    if any(row['exit_code']!=0 for row in rows):raise SystemExit(1)


if __name__=='__main__':main()
