"""0.10.0: text changed on purpose. Item 17, faster QA without lowering quality (the lead, 11 and 12 Dec 2026): the
read-only reader proves the evidence before it re-runs anything, QA is sized to the task, decisions logged before
the pass are "Decisions for the lead", the chat drafts while the reader runs, pass 2 re-checks only pass 1's
findings, and the fix loop stops after two passes (a third only for client-facing errors). SKILL.md's phase table and QA paragraph, qa.md, phase-steps.md
and live.md change; nothing is removed. Older "nothing lost" tests apply these (after 0.9.0's) before comparing."""
from changed_080 import CHANGED_LINES as CHANGED_LINES_090, _gone, apply_changes as apply_090_and_older
from changed_090 import apply_refs_090

# SKILL.md blocks, applied to the 0.9.0 text (the phase table row and the QA paragraph).
BLOCKS_0100 = (
    ('| QA until 0 | Each fix pass re-checked, scoped to what changed (`references/qa.md` section 10), until a '
     're-check finds 0 | Same |',
     '| QA until 0 | Each fix pass re-checked, scoped to what changed (`references/qa.md` section 10), until a '
     're-check finds 0, two passes at most | Same |'),
    ('report (rule 11), and straight on: no go is needed between phases. After phase 4: one full QA run, then fix '
     'passes,\n',
     'report (rule 11), and straight on: no go between phases. After phase 4: one full QA run, then fix passes,\n'),
    ('each re-checking what it changed, until a re-check finds 0; then the go-live gate. Open '
     '`references/phase-steps.md` >\n'
     'QA (after each phase, and the loop at the end) at every phase end (the steps with their commands).\n',
     'each re-checking what it changed, until a re-check finds 0, two passes at most; then the go-live gate. Open\n'
     '`references/phase-steps.md` > QA (after each phase, and the loop at the end) at every phase end.\n'),
)

# The moved QA steps in phase-steps.md, compared with whitespace collapsed (test_slim_030).
STEPS_0100 = [
    ('Repeat until a re-check finds 0 and none is open. Then publish',
     'Repeat until a re-check finds 0 and none is open, at most two passes (`references/qa.md` section 10: not 0, the '
     'lead decides the rest). Then publish'),
]

# Reference blocks: file name -> ((old, new), ...), applied to the 0.9.0 text.
REF_BLOCKS_0100 = {
    'qa.md': [
        ('full QA run over everything, then fix passes, each re-checking what it changed, until a re-check finds 0 '
         '(section\n'
         '10). Numbers come first: the check script measures, and pictures are opened only for what failed.\n',
         'full QA run over everything, then fix passes, each re-checking what it changed, until a re-check finds 0, '
         'at most\n'
         'two passes (section 10). Numbers come first: the check script measures, and pictures are opened only for '
         'what\n'
         'failed.\n'),
        ('> last phase gate) against the code checklist and the self-check output. Return findings only, one line '
         'each:\n',
         '> last phase gate) against the code checklist and the self-check output. Return findings first, one line '
         'each:\n'),
        ('> line]); anything outside it goes under "Findings (not touched)". At most 40 lines.\n',
         '> line]); anything outside it goes under "Findings (not touched)". At most 40 lines.\n'
         '> Pass [1: the full run | 2: re-check of pass 1\'s findings: IDs]. QA size: [the full run: 1440, 768 and '
         'the phone |\n'
         '> a page or content on an existing template: 1440 and the phone, about 15 tool calls | a layout, template, '
         'CSS,\n'
         '> header or footer change: 1440, 768 and the phone]. Prove each check JSON, gate output and `Pass|Fail` '
         'line first;\n'
         '> re-run only the risky, weak, visual and speed items and a sample (section 6). After the findings, one '
         'line each:\n'
         '> Decisions for the lead; Seen after pass 1 (pass 2 only); Not checked (with any assumption the result '
         'rests on).\n'
         '> No list of the files read.\n'),
        ('runs at every phase gate, not only the first ones.\n',
         'runs at every phase gate, not only the first ones.\n'
         '\n'
         '- **Proves, not repeats** (0.10.0, the lead, 11 Dec 2026: a real task\'s reader re-ran all 19 checks the '
         'build had\n'
         '  already proved). First it proves the evidence it is given is real: the check\'s JSON in `_figma/qa/`, the '
         'code\n'
         '  gates and self-check output, the phase\'s `Pass|Fail` lines: the output exists and says what is claimed. '
         'Weak\n'
         '  evidence: no output, a check that cannot fail (a hard-coded pass, a compare that strips what it '
         'compares),\n'
         '  output that does not match the line. Then it re-runs only the risky items (forms, payments, tracking, '
         'SEO tags,\n'
         '  the live status), every weak line, the visual check and speed, and one or two strong lines of its own '
         'choosing\n'
         '  as a sample. A sample that does not reproduce is a finding, and then it re-runs everything. Never a '
         'claim taken\n'
         '  on trust.\n'
         '- **Pass 2 checks only pass 1\'s findings** (0.10.0) and what their fixes touched. Anything new it notices '
         'goes on\n'
         '  one "Seen after pass 1" list for the lead, one line each, never a finding or a new pass; something '
         'serious (a\n'
         '  broken page, a security hole) is named first on that list.\n'
         '- **Decisions for the lead, not findings** (0.10.0, the lead, 11 and 12 Dec 2026: on a real task 3 of 4 '
         'findings\n'
         '  were decisions already logged; another counted wording as findings). A `decided` finding or a decision '
         'in\n'
         '  `_figma/plan.md` or the progress log logged before the QA pass started, and a wording, tone or other '
         'judgment\n'
         '  item that breaks no rule, check or source line, go under "Decisions for the lead", one line each (what, '
         'where it\n'
         '  is logged, what Figma or the task says): never a finding, no fix loop. Still a finding: a decision that '
         'breaks a\n'
         '  hard rule, security, a form or the page; one logged after the pass started; Figma or task text not '
         'copied 1:1\n'
         '  with no logged decision. The stop report carries them under its decisions.\n'
         '- **Not checked** (0.10.0): the reply\'s "Not checked" line names what was not run and any assumption the '
         'result\n'
         '  rests on (e.g. "live files judged from the page output"); no list of the files read.\n'),
        ("- **The loop after phase 4:** section 10. When a re-check finds 0 and no finding is open:\n"
         "  `progress.py <dir> set '*' '*' checked`.\n",
         "- **Decided by the lead** (0.10.0): an item left after pass 2 that the lead accepts is the third way to "
         "decide one\n"
         "  (section 10): `progress.py <dir> finding decide <id> --why \"the lead accepted: ...\"`.\n"
         "- **The loop after phase 4:** section 10. When a re-check finds 0 and no finding is open (or the lead "
         "decided the\n"
         "  pass 2 list): `progress.py <dir> set '*' '*' checked`.\n"),
        ('   the changed code is logged and fixed in the next fix pass, with no new full run for it. Repeat 3 and 4 '
         'until a\n'
         '   re-check finds 0 and no finding is open.\n',
         '   the changed code is logged and fixed in the next fix pass, with no new full run for it. Repeat 3 and 4 '
         'until a\n'
         '   re-check finds 0 and no finding is open, at most two passes (0.10.0: Two passes, then stop, below).\n'),
        ('   that moved most rules): say why in the log.\n',
         '   that moved most rules): say why in the log.\n'
         '\n'
         '**Two passes, then stop** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA passes in three '
         'chats,\n'
         'because each pass searched wider). Pass 1 is the full run (step 2) and the only full sweep; then one fix '
         'pass (step\n'
         '3); pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes touched, nothing else '
         '(`--phase "qa\n'
         'run 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list for the lead (section 6), '
         'never a\n'
         'new finding or a new pass, so step 5\'s "next pass" ends here. A finding marked `decided` in the fix pass '
         'was logged\n'
         'after pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA 0. Not 0: stop; the '
         'remaining items\n'
         'go to the lead in one list, each with the fix you propose, and the lead\'s word decides: fix them and '
         'check them\n'
         'yourself (`finding fix <id> --how`, no third reader), or accept them (`finding decide <id> --why "the lead '
         'accepted:\n'
         '..."`). The same rule as convert-to-wordpress 0.18.0\'s fix loop.\n'
         '\n'
         '**QA in the background** (0.10.0): while the reader runs, draft the stop report (after go-live, '
         '`_figma/report.md`\n'
         'too); show nothing as done before the loop ends (QA 0, or the lead\'s word on the pass 2 list). A finding '
         'updates\n'
         'the drafts.\n'),
        ('3. **Re-check passes** look again only at the pages that changed (section 10).\n',
         '3. **Re-check passes** look again only at the pages that changed (section 10).\n'
         '\n'
         '**QA sized to the task** (0.10.0, the lead, 11 Dec 2026: a real task\'s QA took 20 minutes on one page '
         'built on an\n'
         'existing template). The build\'s full run (section 10 step 2) stays the one full sweep at 1440, 768 and the '
         'phone. A\n'
         'change after launch that is a page or content on an existing template (no layout, template, CSS, header '
         'or footer\n'
         'change): 1440 and the phone only, about 15 tool calls for the reader. A layout, template, CSS, header or '
         'footer\n'
         'change: 768 too. The reader\'s brief names the size (section 6).\n'),
        ('- A fix pass never adds pages to the scope. The fix loop still runs until a re-check finds 0, inside the '
         'scope.\n',
         '- A fix pass never adds pages to the scope. The fix loop still runs until a re-check finds 0, inside the '
         'scope, at\n'
         '  most two passes (section 10).\n'),
    ],
    'phase-steps.md': [
        ('new full run. Repeat until a re-check finds 0 and none is open. Then publish the progress page, write the\n',
         'new full run. Repeat until a re-check finds 0 and none is open, at most two passes (`references/qa.md` '
         'section 10:\n'
         'not 0, the lead decides the rest). Then publish the progress page, write the\n'),
    ],
    'live.md': [
        ('(QA rounds, final 0, routes and widths checked, the pass marks used, live checks); what is not verified; '
         'decisions\n'
         'and defaults taken;\n',
         '(QA rounds, final 0, routes and widths checked, the pass marks used, live checks); what is not verified, '
         'with any\n'
         'assumption the result rests on (no list of the files read); decisions and defaults taken (the reader\'s '
         '"Decisions\n'
         'for the lead" and "Seen after pass 1" lines among them);\n'),
    ],
}


# 0.10.0 re-plan (the lead, 12 Dec 2026): a third pass only for client-facing errors; section 9's Decided bullet
# drops "only" (the lead's OK is the third way). Applied to the new side of the blocks above.
REPLAN_0100 = {'qa.md': [('until a re-check finds 0, at most\ntwo passes (section 10). Numbers come first: the check script measures, and pictures are opened only for what\nfailed.\n', 'until a re-check finds 0, two\npasses, a third only for client-facing errors (section 10). Numbers come first: the check script measures, and\npictures are opened only for what failed.\n'), ("> Pass [1: the full run | 2: re-check of pass 1's findings: IDs]. QA size: [the full run: 1440, 768 and the phone |\n", "> Pass [1: the full run | 2: re-check of pass 1's findings: IDs | 3: client-facing errors left after pass 2: IDs].\n> QA size: [the full run: 1440, 768 and the phone |\n"), ('Seen after pass 1 (pass 2 only); Not checked (with any assumption the result rests on).\n> No list of the files read.\n', 'Seen after pass 1 (passes 2 and 3); Not checked (with any assumption the result rests\n> on). No list of the files read.\n'), ('- **Pass 2 checks only pass 1\'s findings** (0.10.0) and what their fixes touched. Anything new it notices goes on\n  one "Seen after pass 1" list for the lead, one line each, never a finding or a new pass; something serious (a\n  broken page, a security hole) is named first on that list.\n', '- **Pass 2 checks only pass 1\'s findings** (0.10.0) and what their fixes touched; a pass 3 only pass 2\'s\n  client-facing errors. Anything new it notices goes on one "Seen after pass 1" list for the lead, one line each,\n  never a finding or a new pass; something serious (a broken page, a security hole) is named first on that list.\n'), ('- **Decided by the lead** (0.10.0): an item left after pass 2 that the lead accepts is the third way to decide one\n  (section 10):', '- **Decided by the lead** (0.10.0): an item left after the last pass that the lead accepts is the third way to\n  decide one (section 10):'), ('(or the lead decided the\n  pass 2 list)', '(or the lead decided the\n  last list)'), ('re-check finds 0 and no finding is open, at most two passes (0.10.0: Two passes, then stop, below).\n', 're-check finds 0 and no finding is open, two passes, a third only for client-facing errors (0.10.0:\n   below).\n'), ('**Two passes, then stop** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA passes in three chats,\nbecause each pass searched wider). Pass 1 is the full run (step 2) and the only full sweep; then one fix pass (step\n3); pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes touched, nothing else (`--phase "qa\nrun 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list for the lead (section 6), never a\nnew finding or a new pass, so step 5\'s "next pass" ends here. A finding marked `decided` in the fix pass was logged\nafter pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA 0. Not 0: stop; the remaining items\ngo to the lead in one list, each with the fix you propose, and the lead\'s word decides: fix them and check them\nyourself (`finding fix <id> --how`, no third reader), or accept them (`finding decide <id> --why "the lead accepted:\n..."`). The same rule as convert-to-wordpress 0.18.0\'s fix loop.\n', '**Two passes, a third only for client-facing errors** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA\npasses in three chats, because each pass searched wider). Pass 1 is the full run (step 2) and the only full sweep;\nthen one fix pass (step 3); pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes touched,\nnothing else (`--phase "qa run 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list for the\nlead (section 6), never a new finding or a new pass, so step 5\'s "next pass" ends here. A finding marked `decided` in\nthe fix pass was logged after pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA 0. Pass 2\nstill finds real errors that would reach the client (wrong text, a broken link, a form, the layout): fix them, and\npass 3 (`--phase "qa run 3"`) re-checks only those items; never a third pass for wording or judgment items. Then\nstop: what is left goes to the lead in one list, each with the fix you propose, and the lead\'s word decides: fix them\nand check them yourself (`finding fix <id> --how`, no further reader), or accept them (`finding decide <id> --why\n"the lead accepted: ..."`). Every pass after pass 1 reads only what it re-checks (fewer tokens). The same rule as\nconvert-to-wordpress 0.18.0\'s fix loop.\n'), ("(QA 0, or the lead's word on the pass 2 list)", "(QA 0, or the lead's word on the last list)"), ('inside the scope, at\n  most two passes (section 10).\n', 'inside the scope,\n  two passes, a third only for client-facing errors (section 10).\n')], 'phase-steps.md': [('none is open, at most two passes (`references/qa.md` section 10:\nnot 0, the lead decides the rest). Then publish the progress page, write the\n', 'none is open, two passes, a third only for client-facing\nerrors (`references/qa.md` section 10; then the lead decides the rest). Then publish the progress page, write the\n')], 'SKILL.md': [('re-check finds 0, two passes at most | Same |', 're-check finds 0, 2 or 3 passes | Same |'), ('until a re-check finds 0, two passes at most; then the go-live gate. Open\n', 'until a re-check finds 0, 2 or 3 passes; then the go-live gate. Open\n')]}
STEP_REPLAN_0100 = ('at most two passes (`references/qa.md` section 10: not 0, the lead decides the rest)', 'two passes, a third only for client-facing errors (`references/qa.md` section 10; then the lead decides the rest)')


def _replan(pairs, name):
    out = []
    for a, b in pairs:
        for x, y in REPLAN_0100.get(name, ()):
            b = b.replace(x, y)
        out.append((a, b))
    return out


BLOCKS_0100 = tuple(_replan(BLOCKS_0100, 'SKILL.md'))
REF_BLOCKS_0100 = {k: _replan(v, k) for k, v in REF_BLOCKS_0100.items()}
REF_BLOCKS_0100['qa.md'].append(('- **Decided:** only with numeric proof that Figma itself is inconsistent (two frames disagree), or a client item\n', '- **Decided:** with numeric proof that Figma itself is inconsistent (two frames disagree), or a client item\n'))
REF_BLOCKS_0100.setdefault('other-tools.md', []).append(('- **The read-only QA check:** a subagent (Codex `spawn_agent`, Antigravity `invoke_subagent`), not a new chat.\n', '- **The read-only QA check:** a subagent (Codex `spawn_agent`, Antigravity `invoke_subagent`), not a new chat.\n- **Any other tool** (0.10.0, e.g. Muse Code): the read-only QA check is a read-only subagent if it has one, else a\n  new chat with the same brief; the QA rules stay in `references/qa.md`, the same in every tool.\n'))
STEPS_0100 = [(a, b.replace(*STEP_REPLAN_0100)) for a, b in STEPS_0100]


def _sub(text, pairs):
    for x, y in pairs:
        text = text.replace(x, y)
    return text


# 0.10.0 re-plan wording (the lead, 12 Dec 2026: "1 pass diba? if kailangan then 2 and if reallyneede 3 dun palang
# diba?"): the passes as a ladder, applied on top of REPLAN_0100.
REPLAN2_0100 = {'qa.md': [('until a re-check finds 0, two\npasses, a third only for client-facing errors (section 10). Numbers come first: the check script measures, and\npictures are opened only for what failed.\n', 'until a re-check finds 0:\npass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors (section 10). Numbers come first: the\ncheck script measures, and pictures are opened only for what failed.\n'), ('re-check finds 0 and no finding is open, two passes, a third only for client-facing errors (0.10.0:\n   below).\n', 're-check finds 0 and no finding is open: pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing\n   errors (0.10.0: Pass 1, then only what needs it, below).\n'), ('**Two passes, a third only for client-facing errors** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA\npasses in three chats, because each pass searched wider). Pass 1 is the full run (step 2) and the only full sweep;\nthen one fix pass (step 3); pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes touched,\nnothing else (`--phase "qa run 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list for the\nlead (section 6), never a new finding or a new pass, so step 5\'s "next pass" ends here. A finding marked `decided` in\nthe fix pass was logged after pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA 0. Pass 2\nstill finds real errors that would reach the client (wrong text, a broken link, a form, the layout): fix them, and\npass 3 (`--phase "qa run 3"`) re-checks only those items; never a third pass for wording or judgment items. Then\nstop: what is left goes to the lead in one list, each with the fix you propose, and the lead\'s word decides: fix them\nand check them yourself (`finding fix <id> --how`, no further reader), or accept them (`finding decide <id> --why\n"the lead accepted: ..."`). Every pass after pass 1 reads only what it re-checks (fewer tokens). The same rule as\nconvert-to-wordpress 0.18.0\'s fix loop.\n', '**Pass 1, then only what needs it (at most 3)** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA passes\nin three chats, because each pass searched wider; then "1 pass diba? if kailangan then 2 and if reallyneede 3 dun\npalang diba?"). Pass 1 is the full run (step 2); it always runs, and it is the only full sweep. Pass 1 finds 0: QA 0,\nno pass 2. Otherwise one fix pass (step 3); pass 2 is the re-check (step 4) of pass 1\'s findings and what their fixes\ntouched, nothing else (`--phase "qa run 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list\nfor the lead (section 6), never a new finding or a new pass, so step 5\'s "next pass" ends here. A finding marked\n`decided` in the fix pass was logged after pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA\n0. Pass 3 only when pass 2 still finds real errors that would reach the client (wrong text, a broken link, a form,\nthe layout): fix them, and pass 3 (`--phase "qa run 3"`) re-checks only those items; never a third pass for wording\nor judgment items. Then stop: what is left goes to the lead in one list, each with the fix you propose, and the\nlead\'s word decides: fix them and check them yourself (`finding fix <id> --how`, no further reader), or accept them\n(`finding decide <id> --why "the lead accepted: ..."`). Every pass after pass 1 reads only what it re-checks (fewer\ntokens). The same rule as convert-to-wordpress 0.18.0\'s fix loop.\n'), ('inside the scope,\n  two passes, a third only for client-facing errors (section 10).\n', 'inside the scope:\n  pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors (section 10).\n')], 'phase-steps.md': [('none is open, two passes, a third only for client-facing\nerrors (`references/qa.md` section 10; then the lead decides the rest). Then publish the progress page, write the\n', 'none is open: pass 1, a pass 2 only for its fixes,\na pass 3 only for client-facing errors (`references/qa.md` section 10; then the lead decides the rest). Then\npublish the progress page, write the\n')], 'SKILL.md': [('re-check finds 0, 2 or 3 passes | Same |', 're-check finds 0, 1 to 3 passes | Same |'), ('until a re-check finds 0, 2 or 3 passes; then the go-live gate. Open\n', 'until a re-check finds 0, 1 to 3 passes; then the go-live gate. Open\n')]}
BLOCKS_0100 = tuple((a, _sub(b, REPLAN2_0100.get('SKILL.md', ()))) for a, b in BLOCKS_0100)
REF_BLOCKS_0100 = {k: [(a, _sub(b, REPLAN2_0100.get(k, ()))) for a, b in v] for k, v in REF_BLOCKS_0100.items()}
STEPS_0100 = [(a, b.replace(*('open, two passes, a third only for client-facing errors', 'open: pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors'))) for a, b in STEPS_0100]


def apply_0100(text):
    """An older SKILL.md (or one of its sections), already as 0.9.0 words it, as 0.10.0 words it."""
    for a, b in BLOCKS_0100:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    return apply_0100(apply_090_and_older(text))


def apply_refs_0100(name, text):
    """An older reference file (0.5.0 or later) as 0.10.0 words it."""
    text = apply_refs_090(name, text)
    for a, b in REF_BLOCKS_0100.get(name, ()):
        text = text.replace(a, b)
    return text


LINES_0100 = _gone(BLOCKS_0100) | _gone(p for v in REF_BLOCKS_0100.values() for p in v)
CHANGED_LINES = CHANGED_LINES_090 | LINES_0100
