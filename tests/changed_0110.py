"""0.11.0, the lean release: text changed on purpose. The dated history tags left SKILL.md and the references (word
for word in CHANGELOG.md > Rule history); Start step 2 points at rule 2; Recommended additions are one line from what
the task already knows (item 21); the reader reports nothing outside its scope but at most 3 one-liners it happened
to see; the section loop logs each deliberate difference as a decision and runs the phase's lines per page; content
tasks may use zoho-command-center's doc_check.py (item 22). Older "nothing lost" tests apply these (after 0.10.0's)
before comparing. SKILL_CAP is SKILL.md's one byte cap."""
from changed_0100 import CHANGED_LINES as CHANGED_LINES_0100, STEPS_0100, apply_0100, apply_refs_0100
from changed_0100 import apply_changes as apply_0100_and_older
from changed_080 import _gone

SKILL_CAP = 18100  # bytes: the 0.11.0 SKILL.md (17,918) plus about 1%, for every size test

# SKILL.md blocks, applied to the 0.10.0 text.
BLOCKS_0110 = (
    ("   agent is the read-only QA check at the end of each phase. (Learned 18 Nov 2026: a six-chat build spent 79% of\n   its usage on chats re-reading their own history.)\n2. **The task first.** A Zoho (or other tracker) task's instructions win over this skill's defaults. Read all of\n",
     "   agent is the read-only QA check at the end of each phase.\n2. **The task first.** A Zoho (or other tracker) task's instructions win over this skill's defaults. Read all of\n"),
    ('13. **Clean code: reusable, simple, no spaghetti.** (Learned 19 Nov 2026: one large build had about 2,000 one-off\n    values and PHPCS passing only through ignore comments.)\n    - **Tokens, not one-offs:** a design value with no token gets one (`@theme` or a CSS variable), never\n',
     '13. **Clean code: reusable, simple, no spaghetti.**\n    - **Tokens, not one-offs:** a design value with no token gets one (`@theme` or a CSS variable), never\n'),
    ('2. **The task.** Read it in full and save it verbatim to `_figma/brief.md` (rule 2). Note its definition of done.\n',
     '2. **The task** (rule 2): note its definition of done.\n'),
    ('5. **Plan** in `_figma/plan.md`: all rules at the plan and the Recommended additions (form attribution, SEO, site\n   speed, testing, tracking), first in the plan-ready report; then render and publish the progress page.\n',
     '5. **Plan** in `_figma/plan.md`: all rules at the plan and the Recommended additions (one line from what the\n   task already knows, never a five-area review), first in the plan-ready report; then render and publish the progress page.\n'),
)

# Reference blocks: file name -> [(old, new), ...], applied to the 0.10.0 text.
REF_BLOCKS_0110 = {
    'wordpress.md': [
        ("The plan's\nRecommended additions use the kit's `assets/plan/PLAN.template.md` table.",
         "The plan's\nRecommended additions: one line, as in the kit's `assets/plan/PLAN.template.md`."),  # QA pass 1
    ],
    'other-tools.md': [
        ("Per tool (0.9.14 or later) says what to do instead. This skill's own steps there (moved word for word from SKILL.md\nin 0.5.0):\n- **Figma:** the Figma MCP server connected in this tool (`references/figma.md` > In other tools), else a blocker.\n",
         "Per tool (0.9.14 or later) says what to do instead. This skill's own steps there:\n- **Figma:** the Figma MCP server connected in this tool (`references/figma.md` > In other tools), else a blocker.\n"),
        ('- **Any other tool** (0.10.0, e.g. Muse Code): the read-only QA check is a read-only subagent if it has one, else a\n',
         '- **Any other tool** (e.g. Muse Code): the read-only QA check is a read-only subagent if it has one, else a\n'),
    ],
    'phase-steps.md': [
        ('tracking, the Recommended additions table (plan.md)', 'tracking, the Recommended additions line (plan.md)'),  # QA pass 1
        ('SKILL.md keeps the rules, the phase table and a short summary of each loop; the steps with their commands are here,\nmoved unchanged in 0.3.0, and what each phase must prove (0.4.0). Open a section when its step starts, and only that\n',
         'SKILL.md keeps the rules, the phase table and a short summary of each loop; the steps with their commands are here,\nand what each phase must prove (0.4.0). Open a section when its step starts, and only that\n'),
        ('and what each phase must prove (0.4.0). Open a section when its step starts, and only that\n',
         'and what each phase must prove. Open a section when its step starts, and only that\n'),
        ('   with the Figma copy (`references/wordpress.md`). Next.js: a component with typed props.\n',
         "   with the Figma copy (`references/wordpress.md`). Next.js: a component with typed props. Every deliberate\n   difference from Figma or the task is logged as a decision when it is made (`progress.py log`, the report's\n   Decisions), so QA does not flag it.\n"),
        ('   publish the progress page (`references/progress.md`: at every unit end and every stop).\n',
         "   publish the progress page (`references/progress.md`: at every unit end and every stop). Then run the phase's\n   `Pass|Fail` lines that cover the page (> What each phase must prove), not first at the phase end; a failing\n   line is fixed on the spot, like step 4.\n"),
    ],
    'progress.md': [
        ("## Context and checkpoints (SKILL.md rule 12)\n\nThe same in every project (0.6.0, matching zoho-command-center 3.0.0's task tab and convert-to-wordpress 0.14.0; was\n50% and 75%). Check the context % (the tool's own meter) before each section.\n",
         "## Context and checkpoints (SKILL.md rule 12)\n\nThe same in every project. Check the context % (the tool's own meter) before each section.\n"),
        ("`updated` is the time of the last write or render, ISO with minutes. `now`, `next`, `waiting` and `blocked` came in\n0.2.6 (the same keys as convert-to-wordpress 0.9.5's board), `live_url` in 0.2.7, `refresh` (seconds, only when\nset) in 0.2.14; a file without them still loads and renders. The live page's state lives next to it:\n",
         "`updated` is the time of the last write or render, ISO with minutes. `now`, `next`, `waiting` and `blocked` (the same\nkeys as convert-to-wordpress's board), `live_url` and `refresh` (seconds, only when set) are optional; a file\nwithout them still loads and renders. The live page's state lives next to it:\n"),
    ],
    'qa.md': [
        ("runs at every phase gate, not only the first ones.\n\n- **Proves, not repeats** (0.10.0, the lead, 11 Dec 2026: a real task's reader re-ran all 19 checks the build had\n  already proved). First it proves the evidence it is given is real: the check's JSON in `_figma/qa/`, the code\n",
         "runs at every phase gate, not only the first ones.\n\n- **Proves, not repeats**. First it proves the evidence it is given is real: the check's JSON in `_figma/qa/`, the code\n"),
        ("- **Pass 2 checks only pass 1's findings** (0.10.0) and what their fixes touched; a pass 3 only pass 2's\n",
         "- **Pass 2 checks only pass 1's findings** and what their fixes touched; a pass 3 only pass 2's\n"),
        ('- **Decisions for the lead, not findings** (0.10.0, the lead, 11 and 12 Dec 2026: on a real task 3 of 4 findings\n  were decisions already logged; another counted wording as findings). A `decided` finding or a decision in\n',
         '- **Decisions for the lead, not findings**. A `decided` finding or a decision in\n'),
        ('- **Not checked** (0.10.0): the reply\'s "Not checked" line names what was not run and any assumption the result\n',
         '- **Not checked**: the reply\'s "Not checked" line names what was not run and any assumption the result\n'),
        ('- **Decided by the lead** (0.10.0): an item left after the last pass that the lead accepts is the third way to\n',
         '- **Decided by the lead**: an item left after the last pass that the lead accepts is the third way to\n'),
        ('   errors (0.10.0: Pass 1, then only what needs it, below).\n',
         '   errors (Pass 1, then only what needs it, below).\n'),
        ('**Pass 1, then only what needs it (at most 3)** (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA passes\nin three chats, because each pass searched wider; then "1 pass diba? if kailangan then 2 and if reallyneede 3 dun\npalang diba?"). Pass 1 is the full run (step 2); it always runs, and it is the only full sweep. Pass 1 finds 0: QA 0,\n',
         '**Pass 1, then only what needs it (at most 3)**. Pass 1 is the full run (step 2); it always runs, and it is the only full sweep. Pass 1 finds 0: QA 0,\n'),
        ("tokens). The same rule as convert-to-wordpress 0.18.0's fix loop.\n",
         "tokens). The same rule as convert-to-wordpress's fix loop.\n"),
        ('**QA in the background** (0.10.0): while the reader runs, draft the stop report (after go-live, `_figma/report.md`\n',
         '**QA in the background**: while the reader runs, draft the stop report (after go-live, `_figma/report.md`\n'),
        ("3. **Re-check passes** look again only at the pages that changed (section 10).\n\n**QA sized to the task** (0.10.0, the lead, 11 Dec 2026: a real task's QA took 20 minutes on one page built on an\nexisting template). The build's full run (section 10 step 2) stays the one full sweep at 1440, 768 and the phone. A\n",
         "3. **Re-check passes** look again only at the pages that changed (section 10).\n\n**QA sized to the task**. The build's full run (section 10 step 2) stays the one full sweep at 1440, 768 and the phone. A\n"),
        ('> line]); anything outside it goes under "Findings (not touched)". At most 40 lines.\n',
         '> line]); nothing outside it except at most 3 one-line items you happened to see, under "Findings (not\n> touched)"; never search for them. At most 40 lines.\n'),
        ('  client-facing errors. Anything new it notices goes on one "Seen after pass 1" list for the lead, one line each,\n  never a finding or a new pass; something serious (a broken page, a security hole) is named first on that list.\n',
         '  client-facing errors. Anything new it notices goes on one "Seen after pass 1" list for the lead, one line each\n  (at most 3), never a finding or a new pass; something serious (a broken page, a security hole) is named first on that list.\n'),
        ('- Anything found outside it goes under "Findings (not touched)" in the stop report and `_figma/report.md`: never into\n  a fix pass, never into an option that grows the task.\n',
         '- Anything found outside it goes under "Findings (not touched)" in the stop report and `_figma/report.md`: never into\n  a fix pass, never into an option that grows the task.\n- "Findings (not touched)" holds only what was seen while doing the task, never searched for. The read-only reader\n  reports nothing outside its locked scope except at most 3 one-line items it happened to see; they go there (or\n  on its "Seen after pass 1" list), never into a fix pass.\n'),
        ("change: 768 too. The reader's brief names the size (section 6).\n",
         "change: 768 too. The reader's brief names the size (section 6).\nA content task (a doc into a page, a copy edit) may prove its text with the zoho-command-center skill's shared\nchecker, `python <zoho skill folder>/scripts/doc_check.py --help`, in any AI tool (Claude Code, Codex, Antigravity,\nMuse Code), instead of writing its own checks script.\n"),
    ],
    'start.md': [
        ('   **Two more plan lines** (0.7.0): `Design skill: none (1:1 guard: the design is the spec)` (rule 14 wins: no\n',
         '   **Two more plan lines**: `Design skill: none (1:1 guard: the design is the spec)` (rule 14 wins: no\n'),
        ('   **Recommended additions, raised at the plan** (the plan\'s list, and first in the plan-ready report): form\n   attribution, SEO, site speed, testing, tracking; for each, what the site lacks and what we recommend, one line\n   with its size ("nothing to add" is a valid line), as the table in convert-to-wordpress\'s\n   `assets/plan/PLAN.template.md`. Form attribution is built in by default; the rest are recommendations: the\n',
         '   **Recommended additions, raised at the plan** (the plan\'s list, and first in the plan-ready report): one line\n   from what the task already knows, never a review of the five areas ("nothing to add" is a valid line). Form attribution is built in by default; the rest are recommendations: the\n'),
    ],
}

def _flat(text):
    return ' '.join(text.split())


# The moved steps in phase-steps.md, compared with whitespace collapsed (test_slim_030).
STEPS_0110 = STEPS_0100 + [(_flat(a), _flat(b)) for a, b in REF_BLOCKS_0110.get('phase-steps.md', ())]


def apply_0110(text):
    """An older SKILL.md (or one of its sections), already as 0.10.0 words it, as 0.11.0 words it."""
    text = apply_0100(text)
    for a, b in BLOCKS_0110:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    text = apply_0100_and_older(text)
    for a, b in BLOCKS_0110:
        text = text.replace(a, b)
    return text


def apply_refs_0110(name, text):
    """An older reference file (0.5.0 or later) as 0.11.0 words it."""
    text = apply_refs_0100(name, text)
    for a, b in REF_BLOCKS_0110.get(name, ()):
        text = text.replace(a, b)
    return text


LINES_0110 = _gone(BLOCKS_0110) | _gone(p for v in REF_BLOCKS_0110.values() for p in v)
CHANGED_LINES = CHANGED_LINES_0100 | LINES_0110
