"""Release 0.16.0 as behaviour: the lean rules block is the same in every skill (this hash pins it), the shared
texts stand where they belong, and the size switch with its reader rule is written in SKILL.md, references/qa.md
and references/phase-steps.md."""
import hashlib
import re
import unittest
from pathlib import Path

import pointers
from test_skill import CONNECTED, CONTEXT_LONG, READERS_LOCK, SCOPE_LINE

SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'figma-to-wordpress'
LEAN_SHA = '75462f200e96a32124497f32ac70d96a5ca14825f7c62eb6ddb2279e3ab49786'  # the master copy's sha256
LEAN = re.compile(r'<!-- lean-rules:start.*?<!-- lean-rules:end -->', re.S)

SIZE_SWITCH = [  # (phrase, files): the fast path and its reader rule
    ('15 templates or hand-built pages or fewer', ['SKILL.md', 'references/phase-steps.md']),
    ('count as one template plus data', ['SKILL.md', 'references/phase-steps.md']),
    ('no shop, no member login, one language', ['SKILL.md', 'references/phase-steps.md']),
    ('at most 4', ['SKILL.md', 'references/phase-steps.md']),
    ('one owner per file', ['SKILL.md', 'references/phase-steps.md']),
    ('layout (', ['references/phase-steps.md']),
    ('layout, pages, forms, SEO', ['SKILL.md']),
    ('runs the section checks on its own work during the build', ['SKILL.md', 'references/phase-steps.md']),
    ('integration gate replaces the phase readers', ['SKILL.md', 'references/phase-steps.md']),
    ('scripts/report/qa-fast.py', ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ('qa-fast.py', ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ('qa_fast_skip', ['references/qa.md']),
    ('P1 to P4', ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ("this skill's checks", ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ('one fresh reader at the end', ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ('a second reader only for a blocker or major, on those items only',
     ['SKILL.md', 'references/phase-steps.md', 'references/qa.md']),
    ('the full path', ['SKILL.md', 'references/phase-steps.md']),
    ('`Path: fast|full`', ['SKILL.md', 'references/phase-steps.md', 'references/start.md']),
]


def text(rel):
    return (SKILL / rel).read_text(encoding='utf-8').replace('\r\n', '\n')


def flat(rel):
    return pointers.flat(text(rel))


def flat_outside_block(rel):
    return pointers.flat(LEAN.sub('', text(rel)))


class LeanRules(unittest.TestCase):
    def test_block_equals_the_master(self):
        blocks = LEAN.findall(text('SKILL.md'))
        self.assertEqual(len(blocks), 1)
        self.assertEqual(hashlib.sha256(blocks[0].encode('utf-8')).hexdigest(), LEAN_SHA)

    def test_block_sits_before_the_always_rules(self):
        t = text('SKILL.md')
        self.assertLess(t.index('<!-- lean-rules:end -->'), t.index('## Rules (always)'))

    def test_no_old_context_percent_or_reader_per_phase_as_a_rule(self):
        t = flat('SKILL.md')
        self.assertNotIn('The only other agent is the read-only QA check at the end of each phase', t)
        self.assertNotRegex(flat_outside_block('SKILL.md'), r'\b(60|80|85)%')  # 0.17.0: the block's own 60%/80% pinned


class SharedTexts(unittest.TestCase):
    def test_each_shared_text_is_present(self):
        for block, rel in ((SCOPE_LINE, 'references/qa-reader.md'), (CONNECTED, 'references/qa.md'),
                           (READERS_LOCK, 'references/qa.md'), (READERS_LOCK, 'references/qa-reader.md'),
                           (CONTEXT_LONG, 'references/progress.md')):
            self.assertIn(pointers.flat(block), flat(rel), f'{rel}: {block[:60]}')


class SizeSwitch(unittest.TestCase):
    def test_size_switch_and_reader_rule_lines(self):
        for phrase, files in SIZE_SWITCH:
            for rel in files:
                self.assertTrue(phrase in flat(rel), f'{rel}: {phrase}')

    def test_headings_the_pointers_use(self):
        self.assertIn('\n## Size switch\n', text('SKILL.md'))
        self.assertIn('\n## The size switch\n', text('references/phase-steps.md'))
        self.assertIn('\n## 14. The fast path', text('references/qa.md'))

    def test_reader_brief_knows_both_paths(self):
        reader = flat('references/qa-reader.md')
        self.assertIn('(fast path)', reader)
        self.assertIn("2: re-check of pass 1's blockers and majors only", reader)


if __name__ == '__main__':
    unittest.main()
