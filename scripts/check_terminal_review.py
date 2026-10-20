"""Review an isolated copy of the captured real document with delivery-only reserve.

Uses the locally configured provider once; never changes the user's chat database.
"""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import threading
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from intelligence.config import load
from intelligence.runtime import Service, Turn
from llm import LLMConfig
from personal.budget import ChatBudget


def main():
    output=ROOT/'artifacts'/'local'
    captured=json.loads((output/'task-quality-live-response.json').read_text(encoding='utf-8'))
    documents=[f for f in captured['verification']['files'] if f['path'].endswith('.docx')]
    with tempfile.TemporaryDirectory(prefix='lab-terminal-review-') as temp:
        root=Path(temp); workspace=root/'workspace';workspace.mkdir()
        artifacts=[]
        for item in documents:
            source=output/'task-quality-live-files'/Path(item['path']).name
            assert hashlib.sha256(source.read_bytes()).hexdigest()==item['sha256'], 'Captured file changed'
            shutil.copy2(source,workspace/source.name);artifacts.append({'name':source.name})
        (root/'personal_config.json').write_text(json.dumps({'max_model_calls':18,'max_total_tokens':180000,'max_seconds':300}))
        turn=Turn(Service(root),'fixture','fixture','general','写一个Word文档，2000字以内，题目是《计算机2026年就业情况》',workspace,['global'],threading.Event())
        turn.config=load(ROOT)
        budget=ChatBudget(root);budget.calls=captured['budget']['model_calls'];budget.tokens=captured['budget']['charged_tokens']
        turn.generation_input_estimate=32000
        turn.bind_execution(budget,LLMConfig.from_config(str(ROOT/'model_config.json')))
        before=budget.calls
        turn.review_delivery(artifacts,final=True)
        assert budget.calls==before+1, 'Terminal review was skipped'
        report=turn.verify(artifacts)
        assert report['evidence']['status'] in ('reviewed','needs_revision'),report['evidence']
        assert budget.max_tokens-budget.tokens>=budget.final_reserve
        result={'isolated':True,'original_request_status':captured['status'],'verification':report,'budget':budget.metrics()}
        (output/'task-quality-terminal-review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({'status':report['status'],'evidence':report['evidence']['status'],'remaining_tokens':budget.max_tokens-budget.tokens}))


if __name__=='__main__':main()
