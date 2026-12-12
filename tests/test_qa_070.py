"""0.7.0: responsive QA at three widths and a fixed QA scope. QA ran long because screenshots (image tokens) were
taken per section, per breakpoint and per pass, and because passes checked pages outside the task. Now: 1440, 768
and the phone (the design's mobile frame, else 390), one DOM run and one scaled screenshot per page and width, no
other sweep, no pixel diff unless the brief or the lead says pixel-perfect; check.mjs's numbers stay the 1:1
evidence; the QA scope is fixed before pass 1; the plan names its design skill (none: the 1:1 guard)."""
import os
import re
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(REPO, 'skills', 'figma-to-wordpress')
from changed_0110 import SKILL_CAP as SIZE_062  # one byte cap since 0.11.0; was 18212 (bytes of the 0.6.2 SKILL.md)


def read(*p):
    with open(os.path.join(*p), encoding='utf-8') as fh:
        return fh.read()


def flat(text):
    return ' '.join(text.split())


class QA070(unittest.TestCase):
    skill = read(SKILL_DIR, 'SKILL.md')
    qa = read(SKILL_DIR, 'references', 'qa.md')

    def test_three_widths_no_sweep(self):
        q = flat(self.qa)
        self.assertIn('## 12. Responsive QA: three widths', self.qa)
        self.assertIn('Three widths, no other breakpoint sweep: **1440** (desktop), **768** (tablet) and the phone: the '
                      "design's mobile frame width (usually 375), else **390**.", q)
        self.assertIn('**One DOM run**, output to `_figma/logs/responsive-<page>@<width>.txt`', q)
        self.assertIn('**One screenshot per page per width**, scaled down', q)
        self.assertIn('**Re-check passes** look again only at the pages that changed', q)
        self.assertIn('the same sections, order, content, colours and fonts, spacing close', q)
        self.assertNotIn('320 to 1920', flat(read(SKILL_DIR, 'references', 'phase-steps.md')))
        self.assertNotIn('1024, 1280, 1920', q)

    def test_check_script_defaults(self):
        src = read(SKILL_DIR, 'scripts', 'check.mjs')
        self.assertIn("widths: '1440,375', sweep: '768',", src)  # the designed frames stay; one tablet width
        self.assertNotIn('320,768,1024,1280,1920', src)

    def test_no_pixel_diff_by_default(self):
        q = flat(self.qa)
        self.assertIn('**No pixel diff by default:** the Figma renders (section 3) and the pixel diff with its pass mark '
                      'run only when the brief or the lead says pixel-perfect.', q)
        self.assertIn('## 3. Figma renders for the pixel diff (pixel-perfect only)', self.qa)
        self.assertIn('a pixel diff only when the brief or lead says pixel-perfect.', flat(self.skill))

    def test_scope_lock(self):
        q = flat(self.qa)
        self.assertIn('## 13. QA scope: fixed before pass 1', self.qa)
        self.assertIn('goes under "Findings (not touched)" in the stop report and `_figma/report.md`: never into a fix '
                      'pass, never into an option that grows the task.', q)
        self.assertIn('No "A or B" option that adds scope', q)
        self.assertIn('A fix pass never adds pages to the scope.', q)
        self.assertIn('(QA scope: section 13; widths: 12)', flat(self.skill))

    def test_design_skill_line(self):
        self.assertIn('`Design skill: none (1:1 guard: the design is the spec)`',
                      flat(read(SKILL_DIR, 'references', 'start.md')))
        rule14 = re.search(r'(?ms)^14\. (.*?)(?=\n\n)', self.skill).group(1)
        self.assertIn('never load or follow impeccable, unslop-anything or hallmark', flat(rule14))

    def test_skill_not_larger_than_062(self):
        self.assertLessEqual(len(self.skill.encode('utf-8')), SIZE_062)

    def test_changelog_section(self):  # the version pin moved to test_attribution_080.py
        self.assertIn('## [0.7.0] - 2026-12-11', read(REPO, 'CHANGELOG.md'))


if __name__ == '__main__':
    unittest.main()
