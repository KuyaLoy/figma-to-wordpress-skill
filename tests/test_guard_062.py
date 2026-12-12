"""0.6.2: hallmark under the 1:1 guard. hallmark designs new pages ("build or design something new"), so on a 1:1
build it could restyle the Figma design, like impeccable and unslop-anything. SKILL.md does not grow."""
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(REPO, 'skills', 'figma-to-wordpress', 'SKILL.md')
from changed_0110 import SKILL_CAP as SIZE_061  # one byte cap since 0.11.0; was 18215 (bytes of the 0.6.1 SKILL.md)


def read(p):
    with open(p, encoding='utf-8') as fh:
        return fh.read()


class HallmarkGuard(unittest.TestCase):
    skill = read(SKILL)

    def test_rule_14_names_hallmark(self):
        self.assertIn('14. **1:1 build:** never load or follow impeccable, unslop-anything or hallmark; the source '
                      'design is the spec.', ' '.join(self.skill.split()))

    def test_skill_not_larger_than_061(self):
        self.assertLessEqual(len(self.skill.encode('utf-8')), SIZE_061)

    def test_changelog(self):
        self.assertIn('## [0.6.2] - 2026-12-03', read(os.path.join(REPO, 'CHANGELOG.md')))


if __name__ == '__main__':
    unittest.main()
