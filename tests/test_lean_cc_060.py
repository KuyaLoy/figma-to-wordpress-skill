"""0.6.0: the Lean Command Center match (zoho-command-center 3.0.0, convert-to-wordpress 0.14.0). Context: a heads-up
at 60%, a checkpoint and the exact continue line at 80%, never past 85%, the same in every project. Stops in a Lean
project go to the developer, notes.md and the board row, never to a parent chat; Classic still reports upward. The
task-tab pointer names the Lean task tab. SKILL.md is not larger than 0.5.0 and nothing else is lost."""
import os
import re
import shutil
import subprocess
import unittest

from changed_0110 import CHANGED_LINES, SKILL_CAP, apply_0110, apply_refs_0110

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SKILL_DIR = os.path.join(ROOT, 'skills', 'figma-to-wordpress')
OLD_TAG = 'figma-to-wordpress--v0.5.0'
from changed_0110 import SKILL_CAP as SIZE_050  # one byte cap since 0.11.0; was 18218 (bytes of the 0.5.0 SKILL.md)
CONTINUE_CC = ('`⚠ Context 80%: checkpoint saved. Open a new tab and paste: Continue task <ID>: read '
               'tasks/<ID>/checkpoint.md and notes.md, then carry on.`')


def read(*parts):
    with open(os.path.join(SKILL_DIR, *parts), encoding='utf-8') as fh:
        return fh.read()


def flat(text):
    return ' '.join(text.split())


def section(text, heading):
    m = re.search(rf'(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)', text)
    return m.group(1) if m else None


def rule(text, n):
    m = re.search(rf'(?ms)^{n}\. \*\*.*?(?=^{n + 1}\. \*\*|^\S)', section(text, 'Rules (always)'))
    return flat(m.group(0))


def old(path):
    if not shutil.which('git'):
        return None
    r = subprocess.run(['git', 'show', f'{OLD_TAG}:skills/figma-to-wordpress/{path}'], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8')
    return r.stdout if r.returncode == 0 else None


REFS = sorted(x for x in os.listdir(os.path.join(SKILL_DIR, 'references')) if x.endswith('.md'))


class LeanCC(unittest.TestCase):
    skill = read('SKILL.md')
    progress = read('references', 'progress.md')

    def test_skill_not_larger(self):
        self.assertLessEqual(len(self.skill.encode('utf-8')), SIZE_050)
        self.assertEqual(re.findall(r'(?m)^(\d+)\. \*\*', section(self.skill, 'Rules (always)')),
                         [str(n) for n in range(1, 15)])

    def test_context_rule(self):
        r12 = rule(self.skill, 12)
        for s in ('60%: one heads-up line', '80% (70% after a jump of 10% in one turn)', 'next safe point',
                  'a page or phase end when possible', '`_figma/checkpoint.md`', 'exact continue line',
                  'Never past 85%', '`references/progress.md` > Context and checkpoints'):
            self.assertIn(s, r12)
        self.assertNotIn('50%', r12)
        self.assertNotIn('75%', r12)

    def test_context_reference(self):
        ctx = flat(section(self.progress, 'Context and checkpoints (SKILL.md rule 12)') or '')
        for s in ('Under 60%:', '60%:', '"Context <n>%: I stop and save at 80%."', '80%:', 'Never work on past 85%',
                  'Fast growth', 'from 70%', 'No meter', 'every page and phase end', '`tasks/<ID>/checkpoint.md`',
                  CONTINUE_CC, '`$zoho-command-center `', '`/zoho-command-center `',
                  'Continue the Figma build: read _figma/checkpoint.md, then carry on.',
                  'no subagent still working', 'not "continue QA"'):
            self.assertIn(s, ctx)

    def test_stop_routing(self):
        r11 = rule(self.skill, 11)
        for s in ('Lean Command Center (handoff.md `Mode: Command Center`)', '`## Stops`', '`board.md` row',
                  'no parent message', 'Classic (`(classic)`) or a parent session: also upward', 'RUNNING, not stopped',
                  '`▶ RUNNING | `', '`✓ DONE | `'):
            self.assertIn(s, r11)
        self.assertNotIn('a message to the parent chat', r11)

    def test_task_tab_pointer(self):
        p = flat(re.search(r'(?ms)^In a Command Center project.*?(?=\n\n)', self.skill).group(0))
        for s in ('this chat is the task tab', "zoho-command-center's Worker rules", 'Lean: it posts the Zoho comment '
                  "and status after the developer's OK", 'Command Center is the front desk', 'Classic: no Zoho posts'):
            self.assertIn(s, p)

    def test_nothing_lost_since_050(self):
        before = old('SKILL.md')
        if before is None:
            self.skipTest('no git or no 0.5.0 tag here')
        have = {line.strip() for text in [self.skill] + [read('references', r) for r in REFS]
                for line in text.splitlines()}
        for line in before.splitlines():
            t = line.strip()
            if t and t not in CHANGED_LINES:
                self.assertIn(t, have, f'lost from 0.5.0 SKILL.md: {t}')
        for h in re.findall(r'(?m)^#{1,3} .+$', before):
            self.assertIn(h, self.skill, f'heading lost from SKILL.md: {h}')
        for name in ('The phases', 'Done means', 'Long output (always)', 'Start'):
            self.assertEqual(section(self.skill, name), apply_0110(section(before, name)), name)  # 0.10.0: the QA row; 0.11.0
        for r in REFS:
            prev = old(f'references/{r}')
            if not prev:
                continue
            now = read('references', r)
            for h in re.findall(r'(?m)^#{1,3} .+$', prev):
                self.assertIn(h, now, f'heading lost from {r}: {h}')
            if r == 'progress.md':
                self.assertTrue(now.startswith(apply_refs_0110(r, prev.split('## The live page')[0])))  # a section added; 0.11.0's listed
            else:
                self.assertEqual(now, apply_refs_0110(r, prev), r)  # 0.7.0 to 0.11.0 changed some, listed


if __name__ == '__main__':
    unittest.main()
