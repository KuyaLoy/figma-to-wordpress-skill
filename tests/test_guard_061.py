"""0.6.1: the 1:1 guard. impeccable and unslop-anything trigger on "landing page", "audit" and "polish", so on a 1:1
build they could restyle the Figma design. Rule 14 keeps them off it; security-and-hardening stays welcome for forms
and uploads, vercel-react-best-practices for the Next.js type. SKILL.md does not grow."""
import json
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(REPO, 'skills', 'figma-to-wordpress', 'SKILL.md')
SIZE_060 = 18217  # bytes of the 0.6.0 SKILL.md


def read(p):
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def section(text, heading):
    m = re.search(rf'(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)', text)
    return m.group(1) if m else ''


class Guard(unittest.TestCase):
    skill = read(SKILL)

    def test_rule_14_is_the_guard(self):
        rules = section(self.skill, 'Rules (always)')
        m = re.search(r'(?ms)^14\. (.*?)(?=^\d+\. |\n\n|\Z)', rules)
        self.assertIsNotNone(m, 'no rule 14')
        self.assertEqual(' '.join(m.group(1).split()),
                         '**1:1 build:** never load or follow impeccable or unslop-anything; the source design is the '
                         'spec. security-and-hardening is welcome for forms and uploads; vercel-react-best-practices '
                         'where the type is Next.js.')

    def test_rule_14_is_the_last_rule(self):
        nums = re.findall(r'(?m)^(\d+)\. \*\*', section(self.skill, 'Rules (always)'))
        self.assertEqual(nums[-1], '14')

    def test_skill_not_larger_than_060(self):
        self.assertLessEqual(len(self.skill.encode('utf-8')), SIZE_060)

    def test_version(self):
        self.assertEqual(json.loads(read(os.path.join(REPO, '.claude-plugin', 'plugin.json')))['version'], '0.6.1')
        self.assertIn('## [0.6.1] - 2026-12-03', read(os.path.join(REPO, 'CHANGELOG.md')))


if __name__ == '__main__':
    unittest.main()
