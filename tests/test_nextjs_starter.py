"""F10: the Next.js target reuses the landing-page starter's lead pipeline. Every starter file named in
references/nextjs.md > Phase 3 exists in the starter, and the thank-you path is the starter's `/thankyou/`.
The starter is found by LANDING_SKILL (the landing-page skill folder), a sibling checkout or the installed skill;
without one the file check is skipped with a reason."""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'figma-to-wordpress'


def starter():
    tries = [os.environ.get('LANDING_SKILL'), ROOT.parent / 'landing' / 'skills' / 'landing-page',
             ROOT.parent / 'landing-page-skill' / 'skills' / 'landing-page', Path.home() / '.claude' / 'skills' / 'landing-page']
    for t in tries:
        if t and (Path(t) / 'assets' / 'nextjs-starter' / 'src').is_dir():
            return Path(t) / 'assets' / 'nextjs-starter'
    return None


def phase3():
    text = (SKILL / 'references' / 'nextjs.md').read_text(encoding='utf-8')
    return text.split('## Phase 3', 1)[1].split('\n## ', 1)[0]


class NextjsStarter(unittest.TestCase):
    def test_thank_you_path_is_the_starters(self):
        for p in [SKILL / 'SKILL.md', *sorted((SKILL / 'references').glob('*.md'))]:
            self.assertFalse('`/thank-you`' in p.read_text(encoding='utf-8'), f'{p.name} names /thank-you')
        self.assertIn('`/thankyou/`', phase3())

    def test_phase3_names_only_starter_files(self):
        base = starter()
        if base is None:
            self.skipTest('landing-page starter not found (set LANDING_SKILL)')
        names = set(re.findall(r'`((?:src/|scripts/)?[\w./-]+\.(?:ts|tsx|mjs))`', phase3()))
        self.assertTrue(names)
        every = {p.relative_to(base).as_posix() for p in base.rglob('*') if 'node_modules' not in p.parts}
        for n in names:
            ok = n in every if '/' in n else any(e.endswith('/' + n) for e in every)
            self.assertTrue(ok, f'{n} is not in the starter ({base})')
        site = (base / 'src' / 'content' / 'site.ts').read_text(encoding='utf-8')
        self.assertRegex(site, r"thankYouPath[^\n]*'/thankyou/'")


if __name__ == '__main__':
    unittest.main()
