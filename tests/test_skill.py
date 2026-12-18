"""The skill text as behaviour, not wording: size caps, every "`file` > Heading" pointer resolves, the blocks that
are shared across files (and with landing-page and convert-to-wordpress) are identical, the version is one value,
no dated history tag sits in the skill text, and a short must-keep list of hard-rule phrases."""
import json
import os
import re
import unittest
from pathlib import Path

import pointers
from caps import REF_CAPS, SKILL_CAP

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'figma-to-wordpress'

# Shared with landing-page and convert-to-wordpress, word for word (SKILLS-RELEASE-6-1212, F2 and F9).
SCOPE_LINE = (  # 0.16.0: the task's change only, no unrelated minor findings, a pass 2 for a blocker or major
    'Scope of findings: the task\'s change only; report only what breaks a check, the plan, the source or a hard rule. '
    'Unrelated minor findings are not reported; paperwork (task-file wording, code comments, style, Info-level items) '
    'is never a finding. A pass 2 (a blocker or major only) re-checks only those items plus `scripts/checks.py` '
    '(zoho-command-center) where the task has a task folder; a one-off script that already ran gets no QA pass.')
RULE_LISTS = (
    'Rule lists at plan time: when the task has a rule list (banned words, compliance phrases, PII patterns), the plan '
    'writes the full list into checks.md as one grep check over the whole scope, run after each section. The '
    'attribution and PII cleaner comes from the landing-page starter (its attribution code and lead-test cases), never '
    'rewritten per project.')
# Shared with zoho-command-center, convert-to-wordpress and landing-page, word for word (SKILLS-RELEASE-7-1214).
CONNECTED = (
    'Connected work: work connected to the task that we can do ourselves (no client, SEO team or CXM needed) is done '
    'inside the task, even when it is not badly needed (fewer edit rounds). Seen at the plan: list it under its own '
    'plan heading "Connected work", so the go covers it. Seen after the go, small and reversible: do it, log it in '
    'notes.md and in the report under "Connected fixes". Big, live-risky or needing a new decision: RE-PLAN first. '
    'Not connected: not reported (lean rule 1), unless serious or major (one line). Needs the client, SEO team or '
    'CXM: the comment or reply draft. A hacked site or malware: unchanged.')  # 0.16.0: the end changed
READERS_LOCK = (
    'QA readers keep their scope lock (they report; they never fix). The task tab may take a connected item a reader '
    'named into its fix pass when it is small and reversible; its script re-checks it like any fix.')
CONTEXT_LONG = (
    'Read the context also after each helper or subagent returns and about every 10 tool calls inside one long '
    'step, not only between plan steps; past 320k stop at the next safe point, even mid-step (helpers first reach a '
    'safe point).')  # 0.16.0: was 80%
# 0.16.0: one reader pass, a second only for a blocker or major (lean rule 3); was pass 1, 2 and 3.
READER_PASSES = 'one reader pass; a second only for a blocker or major, on those items only'
TAP_RULE = 'under 44 px is a look note only, never a fail'
RESPONSIVE_POINTER = '`scripts/responsive.mjs`'
LEADS_PORTAL = 'only if the settings name a Leads portal: `references/leads-portal.md`'
# Blocks that must read the same wherever they stand: (text, files).
SHARED = [
    (SCOPE_LINE, ['references/qa-reader.md']),
    (RULE_LISTS, ['references/start.md']),
    ('Statuses: `todo` > `building` > `built` > `checked` (QA passed on it) > `fixed` (it had findings; all fixed and '
     're-checked). A section with an open finding shows it on the page.', ['SKILL.md', 'references/phase-steps.md']),
    (READER_PASSES, ['references/qa.md', 'references/phase-steps.md']),
    (LEADS_PORTAL, ['SKILL.md', 'references/nextjs.md', 'references/wordpress.md', 'references/live.md']),
    (CONNECTED, ['references/qa.md']),
    (READERS_LOCK, ['references/qa.md', 'references/qa-reader.md']),
    (CONTEXT_LONG, ['references/progress.md']),
    (TAP_RULE, ['references/qa.md']),
    ('every 10 tool calls inside one long step', ['SKILL.md']),
    ('"Connected work"', ['SKILL.md', 'references/start.md']),
    ('"Connected fixes"', ['references/live.md']),
]
# Hard rules: the operative phrase of each must stay (rules can move, not vanish).
MUST_KEEP = [
    ('SKILL.md', '**One chat leads the whole site.**'),  # 0.16.0: small sites build in parallel
    ('SKILL.md', '**The task first.**'),
    ('SKILL.md', '**1:1 from real values, checked by numbers.**'),
    ('SKILL.md', '**Small Figma calls.**'),
    ('SKILL.md', '**Straightforward.**'),
    ('SKILL.md', '**Best practice by default.**'),
    ('SKILL.md', '**Assets exactly as in Figma.**'),
    ('SKILL.md', '**Secrets stay out.**'),
    ('SKILL.md', "**Live only after the developer's go.**"),
    ('SKILL.md', '**Spend less.**'),
    ('SKILL.md', '**Never stop silently.**'),
    ('SKILL.md', '**Context watch.**'),
    ('SKILL.md', '**Clean code: reusable, simple, no spaghetti.**'),
    ('SKILL.md', 'never load or follow impeccable, unslop-anything or hallmark'),
    ('SKILL.md', 'Nothing is built before it.'),
]
# Values that conflicted with zoho-command-center (SKILLS-RELEASE-6-1212 F7): none may come back.
OLD_VALUES = [
    re.compile(r'Context (50|75)%|\b(50|75)%:'),           # context is 240k/320k (lean rule 8)
    re.compile(r'\b(60|70|80|85)%'),                        # 0.16.0: the old context percentages
    re.compile(r'"Findings \(not touched\)"(?! list)'),     # 0.16.0: not reported (lean rule 1)
    re.compile(r'Seen after pass 1|\bpass 3\b|qa run 3'),   # 0.16.0: a second reader only for a blocker or major
    re.compile(r'Open a new (tab|chat)', re.I),             # the build continues in the same tab
    re.compile(r'never posts in Zoho', re.I),               # the task tab posts on the lead's OK on a draft
    re.compile(r'applies at the next phase boundary'),      # a running task keeps its rules
    re.compile(r'on a cheaper model such as Sonnet'),       # allowed for the read-only reader, never for an L task
    re.compile(r'\b250 lines'),                             # one size value with the kit's self-check: 300
    re.compile(r'review of the five areas, one line each'), # Recommended additions: one line
    re.compile(r'tap targets? about 44', re.I),             # 24 px is the fail, 44 px a look note (release 7)
]
DATED = re.compile(r'learned \d|\b\d{1,2} (Nov|Dec) 2026|2026-1\d-\d\d(?!T)', re.I)  # an ISO time is sample data


def skill_files():
    refs = sorted(p.name for p in (SKILL / 'references').glob('*.md'))
    return ['SKILL.md'] + [f'references/{r}' for r in refs]


def text(rel):
    return (SKILL / rel).read_text(encoding='utf-8')


class Sizes(unittest.TestCase):
    def test_skill_cap(self):
        self.assertLessEqual(len(text('SKILL.md').encode('utf-8')), SKILL_CAP)

    def test_reference_caps(self):
        for name, cap in REF_CAPS.items():
            self.assertLessEqual(len(text(f'references/{name}').encode('utf-8')), cap, name)


class Pointers(unittest.TestCase):
    def test_every_pointer_resolves(self):
        files = skill_files() + [f'scripts/{p.name}' for p in sorted((SKILL / 'scripts').iterdir())
                                 if p.suffix in ('.py', '.mjs')]
        unresolved, _ = pointers.scan(str(SKILL), files)
        self.assertEqual(unresolved, [])

    def test_every_kit_file_named_exists(self):
        for rel in re.findall(r'^\| `((?:references|scripts)/[A-Za-z0-9_.-]+)`', text('SKILL.md'), re.M):
            self.assertTrue((SKILL / rel).exists(), rel)
        for ref in (SKILL / 'references').glob('*.md'):
            self.assertIn(f'references/{ref.name}', text('SKILL.md'), f'{ref.name} is never named in SKILL.md')


class SharedBlocks(unittest.TestCase):
    def test_shared_blocks_identical(self):
        for block, files in SHARED:
            for rel in files:
                self.assertIn(pointers.flat(block), pointers.flat(text(rel)), f'{rel}: {block[:60]}')

    def test_responsive_snippet_replaced_by_the_script(self):
        qa = text('references/qa.md')
        self.assertIn(RESPONSIVE_POINTER, qa)
        self.assertNotIn('document.body.querySelectorAll', qa)
        self.assertTrue((SKILL / 'scripts' / 'responsive.mjs').is_file())

    def test_design_context_without_screenshot(self):  # F15: no default screenshot per section
        for rel in ('references/figma.md', 'references/phase-steps.md'):
            for line in pointers.flat(text(rel)).split('. '):
                if '`get_design_context`' in line and ('section' in line or 'Always' in line):
                    self.assertIn('excludeScreenshot: true', line, f'{rel}: {line[:80]}')
        self.assertIn('one `get_screenshot`', pointers.flat(text('references/figma.md')))

    def test_look_check_uses_baseline_numbers(self):  # F20: the original's numbers, not an eyeballed look
        self.assertTrue((SKILL / 'scripts' / 'baseline.mjs').is_file())
        qa = pointers.flat(text('references/qa.md'))
        self.assertIn('`scripts/baseline.mjs`', qa)
        self.assertNotIn('colours and fonts, spacing close', qa)

    def test_description_says_what_it_is_not_for(self):  # F21: a short "Not for:" as landing-page has
        desc = re.search(r'^description: (.+)$', text('SKILL.md'), re.M).group(1)
        self.assertIn('Not for:', desc)
        self.assertLess(len(desc), 1024)

    def test_reader_brief_points_only_to_the_reader_part(self):
        reader = text('references/qa-reader.md')
        self.assertNotIn('`references/qa.md` section', reader)
        self.assertIn('references/qa-reader.md', text('references/phase-steps.md'))


class Hygiene(unittest.TestCase):
    def test_must_keep_hard_rules(self):
        for rel, phrase in MUST_KEEP:
            self.assertIn(phrase, pointers.flat(text(rel)), f'{rel}: {phrase}')

    def test_no_old_conflicting_values(self):
        for rel in skill_files():  # 0.17.0: the pinned lean block (60% and 80% of the window) is left out
            flat = pointers.flat(re.sub(r'<!-- lean-rules:start.*?<!-- lean-rules:end -->', '', text(rel), flags=re.S))
            for pat in OLD_VALUES:
                self.assertIsNone(pat.search(flat), f'{rel}: {pat.pattern}')

    def test_no_dated_tag_in_skill_text(self):
        for rel in skill_files():
            for n, line in enumerate(text(rel).splitlines(), 1):
                self.assertIsNone(DATED.search(line), f'{rel}:{n}: {line}')

    def test_one_version(self):
        plugin = json.loads((ROOT / '.claude-plugin' / 'plugin.json').read_text(encoding='utf-8'))
        top = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8').split('## [Unreleased]', 1)[1]
        self.assertTrue(top.lstrip().startswith(f'## [{plugin["version"]}] - '), 'the newest CHANGELOG entry')


if __name__ == '__main__':
    unittest.main()
