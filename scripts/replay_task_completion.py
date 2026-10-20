"""Replay a saved real DAG in temporary SQLite; never mutate a user's task."""
import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from task.dag import DAG
from task.executor import TaskExecutor


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('capture', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    captured = json.loads(args.capture.read_text(encoding='utf-8'))['final_graph']['task']
    snapshot = json.loads(captured['dag_snapshot'])
    with tempfile.TemporaryDirectory(prefix='lab-task-finish-replay-') as temp:
        root = Path(temp)
        directory = root / 'missions' / 'fixture'
        directory.mkdir(parents=True)
        payload = {'task_id':captured['id'], 'topic_id':'fixture', 'task':captured,
                   'nodes':snapshot['nodes'], 'edges':snapshot['edges']}
        (directory / 'dag.json').write_text(json.dumps(payload), encoding='utf-8')
        task_id, dag = DAG.load_from_file('fixture', db_path=root/'chat.db')
        assert task_id == captured['id']
        before = dag.get_nodes()
        result = TaskExecutor(dag, None, None).finish_task()
        after = dag.get_nodes()
        assert {n['id'] for n in before} == {n['id'] for n in after}
        assert all(n['status'] == 'done' for n in after)
        assert all(n['status'] == 'done' for n in json.loads(dag.get_task()['dag_snapshot'])['nodes'])
        assert result is False  # Already completed task: reconcile only, no repeated reflection.
        report = {'isolated':True, 'task_id':task_id, 'before':before, 'after':after,
                  'checks':['original IDs preserved', 'all nodes done', 'snapshot consistent', 'no repeated completion side effect']}
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps({'checks':report['checks'], 'nodes':len(after)}))


if __name__ == '__main__':
    main()
