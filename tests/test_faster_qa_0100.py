"""0.10.0: faster QA without lowering quality (the lead, 11 and 12 Dec 2026). The read-only reader proves the
evidence it is given and re-runs only what can be wrong; QA is sized to the task; decisions logged before the pass
and judgment items are "Decisions for the lead", never findings; the chat drafts while the reader runs; pass 1 is the
only full sweep and pass 2 re-checks only its findings; pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors, then the lead decides; "not checked" names its
assumptions."""
import json
import os
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / 'skills' / 'figma-to-wordpress'
from changed_0110 import SKILL_CAP as SIZE_070  # one byte cap since 0.11.0; was 18205 (bytes of the 0.7.0 SKILL.md: still the cap)


def read(*p):
    return SKILL.joinpath(*p).read_text(encoding='utf-8')


def flat(text):
    return ' '.join(text.split())


def part(text, n):
    m = re.search(rf'(?ms)^## {n}\. .*?(?=^## |\Z)', text)
    return flat(m.group(0)) if m else ''


class FasterQA0100(unittest.TestCase):
    qa = read('references', 'qa.md')

    def test_version(self):
        v = json.loads((REPO / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))['version']
        self.assertGreaterEqual(tuple(map(int, v.split('.'))), (0, 10, 0))  # 0.10.0 or a later release
        self.assertIn('## [0.10.0] - 2026-12-12', (REPO / 'CHANGELOG.md').read_text(encoding='utf-8'))
        self.assertIn('### Item 17: faster QA', (REPO / 'CHANGELOG.md').read_text(encoding='utf-8'))

    def test_proves_not_repeats(self):
        s = part(self.qa, 6)
        for p in ('**Proves, not repeats**', 'proves the evidence it is given is real',
                  'a check that cannot fail (a hard-coded pass, a compare that strips what it compares)',
                  're-runs only the risky items (forms, payments, tracking, SEO tags, the live status)',
                  'one or two strong lines of its own choosing as a sample',
                  'A sample that does not reproduce is a finding, and then it re-runs everything',
                  'Never a claim taken on trust', 'Return findings first'):
            self.assertIn(p, s)

    def test_sized_to_the_task(self):
        s = part(self.qa, 12)
        for p in ('**QA sized to the task**', 'stays the one full sweep at 1440, 768 and the phone',
                  'no layout, template, CSS, header or footer change): 1440 and the phone only, about 15 tool calls',
                  'A layout, template, CSS, header or footer change: 768 too'):
            self.assertIn(p, s)
        self.assertIn('a page or content on an existing template: 1440 and the phone, about 15 tool calls', part(self.qa, 6))

    def test_decisions_for_the_lead(self):
        s = part(self.qa, 6)
        for p in ('**Decisions for the lead, not findings**', 'logged before the QA pass started',
                  'breaks no rule, check or source line', 'never a finding, no fix loop',
                  'Still a finding: a decision that breaks a hard rule, security, a form or the page; one logged after '
                  'the pass started; Figma or task text not copied 1:1 with no logged decision'):
            self.assertIn(p, s)

    def test_two_passes_then_stop(self):
        s = part(self.qa, 10)
        for p in ('Repeat 3 and 4 until a re-check finds 0 and no finding is open: pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors',
                  '**Pass 1, then only what needs it (at most 3)**', 'it always runs, and it is the only full sweep',
                  'Pass 1 finds 0: QA 0, no pass 2.', 'Pass 3 only when pass 2 still finds real errors',
                  '(Pass 1, then only what needs it, below)',
                  'pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes touched, nothing else',
                  '"Seen after pass 1"', 'Pass 2 finds 0: QA 0.', 'each with the fix you propose', 'no further reader',
                  'pass 3 (`--phase "qa run 3"`) re-checks only those items',
                  'never a third pass for wording or judgment items', 'Every pass after pass 1 reads only what it re-checks',
                  '**QA in the background**', 'show nothing as done before the loop ends'):
            self.assertIn(p, s)
        self.assertIn('inside the scope: pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors (section 10)', part(self.qa, 13))
        self.assertIn('or the lead decided the last list', part(self.qa, 9))
        self.assertIn('a pass 3 only for client-facing errors (`references/qa.md` section 10; then the lead decides the rest)',
                      flat(read('references', 'phase-steps.md')))
        skill = read('SKILL.md')
        self.assertIn('until a re-check finds 0, 1 to 3 passes | Same |', skill)
        self.assertIn('until a re-check finds 0, 1 to 3 passes; then the go-live gate', flat(skill))
        self.assertLessEqual(len(skill.encode('utf-8')), SIZE_070)

    def test_pass_2_and_not_checked(self):
        s = part(self.qa, 6)
        self.assertIn('**Pass 2 checks only pass 1\'s findings**', s)
        self.assertIn('something serious (a broken page, a security hole) is named first on that list', s)
        self.assertIn('names what was not run and any assumption the result rests on', s)
        self.assertIn('no list of the files read', s)
        self.assertIn('what is not verified, with any assumption the result rests on', flat(read('references', 'live.md')))

    def test_no_task_ids(self):
        text = self.qa + (REPO / 'CHANGELOG.md').read_text(encoding='utf-8').split('## [0.9.0]')[0]
        self.assertIsNone(re.search(r'\b[A-Z]{2,5}-{1,2}T\d+\b', text))  # "a real task", never its ID



class DecidedByTheLead(unittest.TestCase):
    def test_section_9_names_the_third_way(self):  # 0.10.0 QA pass 1
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skills',
                               'figma-to-wordpress', 'references', 'qa.md'), encoding='utf-8') as f:
            text = ' '.join(f.read().split())
        self.assertIn('**Decided by the lead**: an item left after the last pass '
                      'that the lead accepts', text)
        self.assertIn('- **Decided:** with numeric proof that Figma itself is inconsistent', text)  # re-plan: no "only"
        self.assertNotIn('**Decided:** only with', text)


class EveryTool(unittest.TestCase):
    def test_any_other_tool(self):  # 0.10.0 re-plan: Muse Code and other tools
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skills',
                               'figma-to-wordpress', 'references', 'other-tools.md'), encoding='utf-8') as f:
            text = ' '.join(f.read().split())
        self.assertIn('**Any other tool** (e.g. Muse Code): the read-only QA check is a read-only subagent if '
                      'it has one, else a new chat with the same brief', text)


if __name__ == '__main__':
    unittest.main()
