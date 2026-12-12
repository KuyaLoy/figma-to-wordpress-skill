"""Every Python script runs on a Windows pipe (stdout cp1252) with non-ASCII output and no UnicodeEncodeError.
A script with a command line (an `if __name__ == '__main__':` block) must have a case here."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills' / 'figma-to-wordpress' / 'scripts'
ENV = {**os.environ, 'PYTHONIOENCODING': 'cp1252', 'PYTHONUTF8': '0'}


def run(script, *args, cwd=None):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args], capture_output=True, env=ENV, cwd=cwd)


class Cp1252Pipe(unittest.TestCase):
    def ok(self, res):
        err = res.stderr.decode('utf-8', 'replace')
        self.assertNotIn('UnicodeEncodeError', err)
        self.assertNotIn('Traceback', err)

    def test_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = os.path.join(tmp, '_figma')
            res = run('progress.py', d, 'init', '--site', 'Caf\u00e9 \u2713', '--target', 'nextjs')
            self.ok(res)
            self.assertEqual(res.returncode, 0)
            res = run('progress.py', d, 'now', '\u25b6 Home: hero \u2192 next')
            self.ok(res)
            self.assertEqual(res.returncode, 0)
            self.ok(run('progress.py', d, 'status'))

    def test_oneoff(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, 'a.tsx').write_text('// node 12:345 \u2713 done\n', encoding='utf-8')
            res = run('oneoff.py', tmp)
            self.ok(res)
            self.assertIn(b'node 12:345', res.stdout)

    def test_every_script_with_a_command_line_is_covered(self):
        covered = {'progress.py', 'oneoff.py'}
        mains = {p.name for p in SCRIPTS.glob('*.py') if "if __name__ == '__main__':" in p.read_text(encoding='utf-8')}
        self.assertEqual(mains - covered, set())

    def test_every_script_sets_utf8_stdout(self):
        for p in SCRIPTS.glob('*.py'):
            if "if __name__ == '__main__':" in p.read_text(encoding='utf-8'):
                self.assertIn("sys.stdout.reconfigure(encoding='utf-8'", p.read_text(encoding='utf-8'), p.name)


if __name__ == '__main__':
    unittest.main()
