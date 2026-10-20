import os
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools.bash import _check_danger, bash


class ShellContractTests(unittest.TestCase):
    def test_python_tool_uses_app_environment_for_office_files(self):
        from tools.check_python import run_python
        from tools import file_tools
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            script = root / 'generate.py'
            script.write_text("import json,sys\nfrom docx import Document\nfrom openpyxl import Workbook,load_workbook\n"
                              "d=Document();d.add_paragraph('environment-test');d.save('output.docx')\n"
                              "w=Workbook();w.active.append(['value',42]);w.save('output.xlsx');w.close()\n"
                              "assert Document('output.docx').paragraphs[0].text=='environment-test'\n"
                              "w=load_workbook('output.xlsx');assert w.active.cell(1,2).value==42;w.close()\n"
                              "print(json.dumps({'executable':sys.executable}))\n", encoding='utf-8')
            with patch.object(file_tools._ws, 'path', str(root), create=True):
                result = run_python('generate.py')
            self.assertTrue(result.get('ok'), result)
            self.assertEqual(Path(json.loads(result['stdout'])['executable']).resolve(), Path(sys.executable).resolve())
            self.assertGreater((root / 'output.docx').stat().st_size, 0)
            self.assertGreater((root / 'output.xlsx').stat().st_size, 0)

    def test_shell_python_uses_app_environment(self):
        result = bash('python -c "import sys; print(sys.executable)"')
        self.assertEqual(result['exit_code'], 0)
        self.assertIn(sys.executable.lower(), result['stdout'].lower())

    def test_null_redirection_does_not_count_as_writing_a_device(self):
        self.assertEqual(_check_danger('ls /missing 2>/dev/null; pwd')[0], 'safe')
        for command in ('echo data > /dev/sda', 'echo data >/dev/null-disk'):
            self.assertEqual(_check_danger(command)[0], 'dangerous')

    @unittest.skipUnless(os.name == 'nt', 'Windows command parsing regression')
    def test_multiline_python_is_rejected_before_a_process_can_falsely_succeed(self):
        with patch('tools.bash.subprocess.Popen') as spawn:
            for confirm in (False, True):
                result = bash('python -c "\nprint(123)\n"', confirm=confirm)
                self.assertEqual(result['code'], 'unsupported_multiline_command')
                self.assertFalse(result['executed'])
                self.assertIsNone(result['exit_code'])
            spawn.assert_not_called()

    @unittest.skipUnless(os.name == 'nt', 'Windows shell output regression')
    def test_single_line_command_still_returns_output(self):
        result = bash('echo LAB_SHELL_OK')
        self.assertEqual(result['exit_code'], 0)
        self.assertIn('LAB_SHELL_OK', result['stdout'])


if __name__ == '__main__':
    unittest.main()
