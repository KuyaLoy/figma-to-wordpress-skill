import io
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'skills', 'figma-to-wordpress', 'scripts'))
import oneoff  # noqa: E402

FILES = {
    'components/Hero.tsx': 'export const Hero = () => <h1 className="text-[19px] bg-[#fff]">Hi</h1>;\n'
                           '// node 12:345 from ABC1-T8\nconst ok = "text-lg";\n',
    'components/Card.jsx': 'const c = "mt-[3px]";\n',
    'template-parts/hero.php': '<?php // phpcs:ignore WordPress.Security\n$x = 1;\n',
    'assets/site.css': '.a { color: #1c1c1a; }\n.b { color: var(--ink); }\n',
    'assets/tokens.css': ':root { --ink: #1c1c1a; } /* tokens */\n',
    'node_modules/x/y.js': 'const z = "w-[1px]";\n',
    '.next/static/chunk.js': 'const z = "w-[1px]";\n',
    'vendor/a.php': '// phpcs:disable\n',
    'notes.md': 'text-[19px] in a doc is not code\n',
}
EXPECTED = {
    ('components/Hero.tsx', 1, 'one-off value'),
    ('components/Card.jsx', 1, 'one-off value'),
    ('assets/site.css', 1, 'raw hex'),
    ('components/Hero.tsx', 2, 'node ID or ticket tag'),
    ('template-parts/hero.php', 1, 'phpcs ignore'),
}
# Not node IDs: times, ratios, IPs and ports (0.12.0: the pattern no longer hits them).
NOISE = (
    'const at = "10:30";\n'
    'const late = "9:05 PM";\n'
    '<div className="aspect-[16:9]" />\n'
    'const api = "http://127.0.0.1:3000/x";\n'
    'const dev = "localhost:3000";\n'
    '// 16:9 ratio, opens at 08:00\n'
    'const t = "12:30:45";\n'
)
REAL = (
    '// from Figma node 1:2\n'
    '// node-id=12-345 in the link\n'
    '/* instance I12:345;67:89 */\n'
    '// 123:4567 hero\n'
)


class OneoffTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        for rel, text in FILES.items():
            p = os.path.join(self.root, *rel.split('/'))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)

    def tearDown(self):
        self.tmp.cleanup()

    def test_hits_skips_and_tokens(self):
        got = {(rel, n, label) for rel, n, label, _ in oneoff.scan(self.root)}
        self.assertEqual(got, EXPECTED)

    def test_output_and_exit(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = oneoff.main([self.root])
        self.assertEqual(code, 1)  # 0.12.0: hits fail the gate (exit 1)
        out = buf.getvalue().splitlines()
        self.assertIn('components/Card.jsx:1:[one-off value] const c = "mt-[3px]";', out)
        self.assertEqual(out[-1], 'FAIL oneoff: 5 hits; each one fixed or given a one-line reason in the report')
        with redirect_stdout(io.StringIO()):
            self.assertEqual(oneoff.main([os.path.join(self.root, 'missing')]), 2)

    def test_tight_node_id_pattern(self):
        with open(os.path.join(self.root, 'noise.tsx'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(NOISE)
        with open(os.path.join(self.root, 'real.tsx'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(REAL)
        hits = {(rel, n) for rel, n, label, _ in oneoff.scan(self.root) if label == 'node ID or ticket tag'}
        self.assertNotIn('noise.tsx', {rel for rel, _ in hits})
        self.assertEqual({n for rel, n in hits if rel == 'real.tsx'}, {1, 2, 3, 4})

    def test_clean_folder_exits_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, 'ok.tsx'), 'w', encoding='utf-8') as f:
                f.write('export const A = () => <p className="text-lg">Hi</p>;\n')
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(oneoff.main([tmp]), 0)
            self.assertEqual(buf.getvalue().splitlines()[-1], 'OK oneoff: 0 hits')


if __name__ == '__main__':
    unittest.main()
