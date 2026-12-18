"""Release 0.14.0 (SKILLS-RELEASE-8B-1218) as behaviour: the go-live finish, comments off, the lead-email standard,
edits on live and the three code rules are pointed to by name (convert-to-wordpress 0.22.0, zoho-command-center),
never copied; Duplicator goes last, before the report; SKILL.md is trimmed below its new cap."""
import re
import unittest
from pathlib import Path

import pointers
from caps import SKILL_CAP

SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'figma-to-wordpress'

GO_LIVE = '`references/launch.md` > Go-live finish'
LIVE_EDITS = '`references/launch.md` > Changes on live after launch'
COMMENTS = '`references/build.md` > Comments off'
LEAD_STD = '`references/forms-email.md` > The lead-email standard'
CHECKER = 'lead_email_check.py'
CODE_RULES = '`references/code-quality.md` > DRY, KISS and SOLID (S)'
DUP = 'dup_check.py'
SKILL_TARGET = 17720  # 0.17.0: + 69 bytes, lean rule 8 (400k/240k/320k); bytes: the plan's limit, 5% under 0.13.0's 18,582, after this release's additions


def flat(rel):
    return pointers.flat((SKILL / rel).read_text(encoding='utf-8'))


def part(rel, start, end):
    """The flat text from `start` up to `end` (or the file's end)."""
    t = flat(rel)
    i = t.index(start)
    j = t.find(end, i + len(start))
    return t[i:j if j > 0 else None]


class GoLiveFinish(unittest.TestCase):  # item 33
    def test_wordpress_live_points_to_the_kit(self):
        self.assertIn(GO_LIVE, part('references/live.md', '**WordPress:**', '**Nova'))
        self.assertIn(GO_LIVE, part('references/wordpress.md', '## Live', '\0'))

    def test_live_md_names_the_five_parts(self):
        wp = part('references/live.md', '**WordPress:**', '**Nova')
        for name in ('update', 'Converter for Media', 'LiteSpeed Cache', 'Essentials', 'omments off', 'Duplicator'):
            self.assertIn(name, wp, name)

    def test_duplicator_deleted_last_before_the_report(self):
        for rel in ('SKILL.md', 'references/live.md', 'references/wordpress.md', 'references/phase-steps.md'):
            t = flat(rel)
            self.assertNotRegex(t, r'report (is )?(done|written)[^.]{0,80}Duplicator', rel)
            self.assertNotRegex(t, r'report;? then Duplicator', rel)
            self.assertRegex(t, r'Duplicator[^.|]{0,120}before the report', rel)
        for rel in ('references/live.md', 'references/wordpress.md'):
            self.assertIn('--done', flat(rel), rel)


class CommentsOff(unittest.TestCase):  # item 44
    def test_wordpress_points_to_the_kit(self):
        self.assertIn(COMMENTS, flat('references/wordpress.md'))

    def test_the_plan_decides_comments(self):
        rules = re.search(r'\*\*All rules at the plan:\*\*(.+?)\.\s+They go', flat('references/start.md')).group(1)
        self.assertIn('comments', rules.lower())


class LeadEmailStandard(unittest.TestCase):  # item 37
    def test_pointed_to_with_its_checker(self):
        files = {
            'references/qa-reader.md': part('references/qa-reader.md', '**Forms and email:**', '- **SEO'),
            'references/nextjs.md': part('references/nextjs.md', '## Phase 3', '## Phase 4'),
            'references/live.md': part('references/live.md', '**Live QA:**', '## The report'),
        }
        for rel, t in files.items():
            for name in (LEAD_STD, CHECKER, 'checks.md'):
                self.assertIn(name, t, f'{rel}: {name}')

    def test_proof_per_target(self):
        reader = part('references/qa-reader.md', '**Forms and email:**', '- **SEO')
        self.assertIn('forms-check.py', reader)
        phase3 = part('references/nextjs.md', '## Phase 3', '## Phase 4')
        self.assertIn('lead-test.mjs', phase3)
        self.assertIn(f"convert-to-wordpress's `scripts/report/{CHECKER}", phase3)  # the kit's, not the starter's
        self.assertIn(CHECKER, part('references/nextjs.md', '## Live', '\0'))


class LiveEdits(unittest.TestCase):  # item 38
    def test_wordpress_live_points_to_the_kit(self):
        live = part('references/wordpress.md', '## Live', '\0')
        for name in (LIVE_EDITS, 'max_input_vars', 'File Manager'):
            self.assertIn(name, live, name)


class CodeRules(unittest.TestCase):  # item 31
    def test_rule_13_has_the_three(self):
        rule = part('SKILL.md', '**Clean code', '14. **')
        for name in ('DRY', 'KISS', 'one job per function', 'about 10 lines', CODE_RULES):
            self.assertIn(name, rule, name)

    def test_checks_name_the_three(self):
        for rel, t in (('references/qa-reader.md', part('references/qa-reader.md', '**Code (every phase):**', '- **')),
                       ('references/qa.md', part('references/qa.md', '**Size and shape:**', '## 8.'))):
            for name in (DUP, 'about 10 lines', 'one job per function', 'nobody asked for'):
                self.assertIn(name, t, f'{rel}: {name}')


class Trim(unittest.TestCase):  # the trim
    def test_skill_md_at_or_under_target(self):
        self.assertLessEqual(len((SKILL / 'SKILL.md').read_bytes()), SKILL_TARGET)

    def test_cap_lowered(self):
        self.assertLessEqual(SKILL_CAP, round(SKILL_TARGET * 1.015))


if __name__ == '__main__':
    unittest.main()
