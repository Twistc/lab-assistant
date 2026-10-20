"""Persist editable configuration separately from the container image."""
import os
from pathlib import Path
import shutil

root = Path('/app')
config = root / 'config'
config.mkdir(exist_ok=True)
for name in ('model_config', 'lab_config', 'personal_config', 'intelligence_config', 'search_config',
             'custom_providers', 'mcp_servers', 'reminders'):
    saved = config / (name + '.json')
    template = root / (name + '.example.json')
    if not saved.exists() and template.exists():
        shutil.copyfile(template, saved)
    link = root / (name + '.json')
    if not link.is_symlink():
        link.symlink_to(saved)
os.execvp('python', ['python', '-u', 'app.py', '--host', '0.0.0.0', '--port', '9890'])
