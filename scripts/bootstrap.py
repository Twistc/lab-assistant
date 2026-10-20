"""Create local configuration without overwriting an existing installation."""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIGS = ('model_config', 'lab_config', 'personal_config', 'intelligence_config', 'search_config')


def bootstrap(root=ROOT):
    if sys.version_info < (3, 11):
        raise SystemExit('Python 3.11 or newer is required; Python 3.13 is recommended.')
    for name in CONFIGS:
        target = root / (name + '.json')
        if not target.exists():
            shutil.copyfile(root / (name + '.example.json'), target)
    (root / 'data').mkdir(exist_ok=True)


if __name__ == '__main__':
    bootstrap()
    print('Lab Assistant is ready. Configure your API key in model_config.json, then start the app.')
