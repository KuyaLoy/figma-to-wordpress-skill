"""0.9.0: global values (cwp kit, landing starter) and the Nova line at a WordPress go-live."""
import json
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
REF = REPO / 'skills' / 'figma-to-wordpress' / 'references'


class Release090Test(unittest.TestCase):
    def test_version(self):
        self.assertEqual(json.loads((REPO / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))['version'],
                         '0.9.0')
        self.assertIn('## [0.9.0] - 2026-12-11', (REPO / 'CHANGELOG.md').read_text(encoding='utf-8'))

    def test_pointers(self):
        self.assertIn('Global values', (REF / 'wordpress.md').read_text(encoding='utf-8'))
        self.assertIn('applyTokens', (REF / 'nextjs.md').read_text(encoding='utf-8'))
        live = (REF / 'live.md').read_text(encoding='utf-8')
        self.assertIn('nova-ready.py', live)
        self.assertIn('Nova: <lead> connects and confirms.', live)
        for path in REF.glob('*.md'):
            self.assertNotIn('Nova is connected', path.read_text(encoding='utf-8'), path.name)


if __name__ == '__main__':
    unittest.main()
