"""0.18.2 (SKILLS-FIX-57): the agency badge stands alone, no "Website by" text beside it."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BadgeAlone(unittest.TestCase):
    def test_the_rule(self):
        flat = ' '.join((ROOT / 'skills/figma-to-wordpress/references/nextjs.md').read_text(encoding='utf-8').split())
        self.assertIn('no "Website by", "Site by", "Powered by" or "Built by" text beside it', flat)

    def test_no_credit_text_in_the_assets(self):
        for p in (ROOT / 'skills').rglob('assets/**/*'):
            if p.suffix in ('.tsx', '.ts', '.php', '.html') and 'node_modules' not in p.parts:
                self.assertIsNone(re.search(r'\b(website|site|powered) by\b', p.read_text(encoding='utf-8'), re.I), str(p))


if __name__ == '__main__':
    unittest.main()
