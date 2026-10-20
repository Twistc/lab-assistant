"""Settings edits must survive recreation of a container with mounted config."""
import json
from pathlib import Path
import tempfile
import unittest

from config_files import save_json_files
from custom_providers import upsert
from intelligence.config import save


class PortableConfigTests(unittest.TestCase):
    def test_atomic_saves_keep_persistent_configuration_symlinks(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            persistent = root / 'config'
            persistent.mkdir()
            for name in ('model_config', 'intelligence_config', 'custom_providers'):
                try:
                    (root / (name + '.json')).symlink_to(persistent / (name + '.json'))
                except OSError:
                    self.skipTest('Creating file symlinks requires OS permission')
            save_json_files({root/'model_config.json': {'model': 'configured-model'}})
            save(root, {}, expected_revision=0)
            upsert(root, {'name': 'Persistent provider', 'api_base': 'https://example.com/v1'})
            for name in ('model_config', 'intelligence_config', 'custom_providers'):
                self.assertTrue((root / (name + '.json')).is_symlink())
                self.assertTrue((persistent / (name + '.json')).is_file())
            self.assertEqual(json.loads((persistent/'model_config.json').read_text())['model'], 'configured-model')
            self.assertEqual(json.loads((persistent/'intelligence_config.json').read_text())['revision'], 1)
