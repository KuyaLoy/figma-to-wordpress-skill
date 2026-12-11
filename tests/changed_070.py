"""0.7.0: text changed on purpose. Responsive QA at three widths (1440, 768, the phone frame), one DOM run and one
scaled screenshot per page and width, no pixel diff by default (pixel-perfect only), and a QA scope fixed before pass
1. SKILL.md: the check.mjs row, rule 3, rule 10, the QA pointer, and shorter wording in "In other tools" so it does
not grow. The references: qa.md (sections 1, 3, 4, 5, 6, 8, 10; new 12 and 13), figma.md, phase-steps.md, start.md,
wordpress.md and nextjs.md. Older "nothing lost" tests apply these (after 0.6.0's to 0.6.2's) before comparing."""
from changed_062 import CHANGED_LINES as CHANGED_LINES_062, apply_changes as apply_062_and_older

BLOCKS_070 = (('| `scripts/check.mjs` | Numbers at 1440 and 375 (boxes, pixel diff against Figma, type, colour, images, states) '
  'plus an overflow sweep; summary only | Every section, every phase |\n',
  '| `scripts/check.mjs` | Numbers at the designed widths (boxes, type, colour, images, states; pixels only if '
  'pixel-perfect) plus 768; summary only | Every section, every phase |\n'),
 ('tool (0.9.14 or later: install folders, loading the skill, asking, subagents, the browser, the context meter, '
  'the\n'
  "title) and do what its column says. This skill's own steps there:\n"
  '`references/other-tools.md` (read it once at the start in those tools).\n',
  "tool (0.9.14 or later) and do what its column says. This skill's own steps there: `references/other-tools.md`\n"
  '(read it once, at the start).\n'),
 ('   within 1 px of Figma on desktop and 2 px on mobile, and inside it the pixel diff, type, colours, images and\n'
  '   states within the pass marks (`references/qa.md`). Between and beyond them nothing overflows, is cut, '
  'squashed\n'
  '   or stretched, also with long content. A mismatch is accepted only with numeric proof that Figma itself is\n'
  '   inconsistent; log it as a decision.\n',
  '   within 1 px of Figma on desktop and 2 px on mobile, and inside it type, colours, images and states within '
  'the\n'
  '   pass marks (`references/qa.md`); a pixel diff only when the brief or lead says pixel-perfect. At 768 '
  'nothing\n'
  '   overflows, is cut, squashed or stretched, also with long content. A mismatch is accepted only with numeric '
  'proof\n'
  '   that Figma itself is inconsistent; log it as a decision.\n'),
 ('    cropped to the problem. Figma renders go to disk by URL, never into the chat.\n',
  "    cropped to the problem, and QA's scaled shot per page and width. Figma renders go to disk by URL, never "
  'into\n'
  '    the chat.\n'),
 ('Details: `references/qa.md`. Every phase ends the same way: `check.mjs` over its routes and the code gates '
  '(rule\n'
  '13), one read-only check by a reader that never saw the build (a background subagent), every finding added '
  'once\n'
  "(nothing fixed now, except a blocker), the page published, the phase's stop report (rule 11), and straight on: "
  'no\n'
  'go is needed between phases. After phase 4: one full QA run, then fix passes, each re-checking what it '
  'changed,\n'
  'until a re-check finds 0; then the go-live gate. Open `references/phase-steps.md` > QA (after each phase, and '
  'the\n'
  'loop at the end) at every phase end (the steps with their commands).\n',
  'Details: `references/qa.md` (QA scope: section 13; widths: 12). Every phase ends the same way: `check.mjs` '
  'over\n'
  'its routes and the code gates (rule 13), one read-only check by a reader that never saw the build (a '
  'background\n'
  "subagent), every finding added once (nothing fixed now, except a blocker), the page published, the phase's "
  'stop\n'
  'report (rule 11), and straight on: no go is needed between phases. After phase 4: one full QA run, then fix '
  'passes,\n'
  'each re-checking what it changed, until a re-check finds 0; then the go-live gate. Open '
  '`references/phase-steps.md` >\n'
  'QA (after each phase, and the loop at the end) at every phase end (the steps with their commands).\n'))

# Reference blocks: file name -> ((old, new), ...), applied to the 0.6.2 text (equal to 0.5.0's for these files).
REF_BLOCKS_070 = {'figma.md': [('2. **Breakpoints.** The designed widths (usually 1440 and 375). These are the 1:1 widths; every '
               'other width only\n'
               '   has to look right.\n',
               '2. **Breakpoints.** The designed widths (usually 1440 and 375). These are the 1:1 widths; QA also '
               'checks 768 (tablet) and\n'
               '   no other width (`references/qa.md` section 12).\n'),
              ('Numbers first. The check script compares each section with Figma: its box, a pixel diff against '
               "Figma's 1x render\n"
               '(`_figma/qa/figma/<page>--<section>@<W>.png`, downloaded once by the `get_screenshot` URL, '
               '`references/qa.md`),\n'
               'and the `el@W` and `state@W` values. The read-only QA check opens images only for what failed. '
               'Never request the\n',
               'Numbers first. The check script compares each section with Figma: its box, the `el@W` and '
               '`state@W` values, and only when\n'
               "the brief or the lead says pixel-perfect a pixel diff against Figma's 1x render\n"
               '(`_figma/qa/figma/<page>--<section>@<W>.png`, downloaded once by the `get_screenshot` URL, '
               '`references/qa.md`). The read-only QA check opens images only for what failed. Never request '
               'the\n')],
 'nextjs.md': [('  pixel check (`references/qa.md` section 3).\n',
                '  pixel check (pixel-perfect builds) (`references/qa.md` section 3).\n')],
 'phase-steps.md': [('   `box@W`, `el@W` for each text style, button and image, `state@W` for each variant '
                     '(`references/qa.md`). Save\n'
                     "   Figma's render of the node at 1x to `_figma/qa/figma/<page>--<section>@<W>.png` by its "
                     'URL. Download its\n',
                     '   `box@W`, `el@W` for each text style, button and image, `state@W` for each variant '
                     '(`references/qa.md`). Pixel-perfect\n'
                     "   only (the brief or the lead says so): Figma's render of the node at 1x to\n"
                     '   `_figma/qa/figma/<page>--<section>@<W>.png` by its URL. Download its\n'),
                    ('   <slug>` (1440 and 375: box, pixel diff, elements, states). Make your own mismatches match '
                     'now: that is\n',
                     '   <slug>` (1440 and the phone frame: box, elements, states; pixel diff when pixel-perfect). '
                     'Make your own mismatches match now: that is\n'),
                    ('   routes (and the long content test pages from phase 2) at 1440 and 375 plus the overflow '
                     'sweep (320 to 1920).\n',
                     '   routes inside the QA scope (and the long content test pages from phase 2) at 1440, 768 '
                     'and the phone, then the\n'
                     '   responsive pass (`references/qa.md` sections 12 and 13).\n'),
                    ('their callers, pixel only on the routes whose rendering changed (`references/qa.md` section '
                     '10; WordPress: the\n',
                     'their callers, check.mjs and the responsive pass only on the routes whose rendering changed '
                     '(`references/qa.md` section 10; WordPress: the\n'),
                    ('- **2 Pages:** every section `built` after `check.mjs` exit 0 at 1440 and 375 (box, pixel, '
                     'el, state rows); the\n'
                     '  sweep 320 to 1920 and the long content pages without overflow or clipped text (check.mjs); '
                     'WordPress: a field\n',
                     '- **2 Pages:** every section `built` after `check.mjs` exit 0 at 1440 and the phone (box, '
                     'el, state rows; pixel when\n'
                     '  pixel-perfect); 768 and the long content pages without overflow or clipped text '
                     '(check.mjs); WordPress: a field\n')],
 'qa.md': [('read-only check, 7 at every phase gate, 9 and 10 for findings and the fix loop, 11 for any long '
            'command.\n',
            'read-only check, 7 at every phase gate, 9 and 10 for findings and the fix loop, 11 for any long '
            'command, 12 and 13\n'
            'for the widths and the QA scope.\n'),
           ("- **Pixel diff:** each section against Figma's render of it, when "
            '`_figma/qa/figma/<page>--<section>@<W>.png`\n'
            '  exists (section 3). The section is shot at CSS scale with motion off, lazy images loaded and fonts '
            'ready. A\n',
            "- **Pixel diff** (pixel-perfect only, section 12): each section against Figma's render of it, when\n"
            '  `_figma/qa/figma/<page>--<section>@<W>.png` exists (section 3). The section is shot at CSS scale '
            'with motion off, lazy images loaded and fonts ready. A\n'),
           ('At the sweep widths (default 320, 768, 1024, 1280, 1920, `--sweep`): overflow and clipped text '
            'only.\n',
            'At the tablet width (default 768, `--sweep`): overflow and clipped text only. No other sweep (section '
            '12).\n'),
           ('## 3. Figma renders for the pixel diff\n',
            '## 3. Figma renders for the pixel diff (pixel-perfect only)\n'),
           ("For each section and designed width, once, when its spec is written: Figma's `get_screenshot` for "
            'that node with\n',
            'Only when the brief or the lead says pixel-perfect (section 12). Then for each section and designed '
            'width,\n'
            "once, when its spec is written: Figma's `get_screenshot` for that node with\n"),
           ("| Pixel diff | at most 2% of the section's pixels differ (pixelmatch threshold 0.1, anti-aliasing "
            'ignored) | `--max-diff 0.02` |\n',
            "| Pixel diff (pixel-perfect only) | at most 2% of the section's pixels differ (pixelmatch threshold "
            '0.1, anti-aliasing ignored) | `--max-diff 0.02` |\n'),
           ('Run `check.mjs` on the test pages at the designed and sweep widths; its findings are overflow, '
            'clipped text and\n',
            'Run `check.mjs` on the test pages at the three widths (section 12); its findings are overflow, '
            'clipped text and\n'),
           ('> the site or code does. No style opinions beyond the rules. At most 40 lines.\n',
            "> the site or code does. No style opinions beyond the rules. Check only the QA scope ([the plan's `QA "
            'scope:`\n'
            '> line]); anything outside it goes under "Findings (not touched)". At most 40 lines.\n'),
           ('- **Pages:** the check is clean at 1440 and 375 (boxes, pixels, elements, states); between widths '
            'nothing breaks;\n',
            '- **Pages:** the check is clean at 1440 and the phone (boxes, elements, states; pixels when '
            'pixel-perfect); at 768\n'
            '  nothing breaks; each page looks right on its screenshots (section 12);\n'),
           ('2. **One full run per site,** after phase 4: the check script over every route at every width plus '
            'the overflow\n'
            "   sweep, the long content pages, the code gates, and a fresh read-only review of all the site's code "
            'with the full\n',
            '2. **One full run per site,** after phase 4: the check script over every route of the QA scope '
            '(section 13) at the three\n'
            '   widths (section 12), the long content pages, the code gates, and a fresh read-only review of all '
            "the site's code with the full\n"),
           ("   callers, in full (`git diff` since the last run); the check script's pixel and element checks only "
            'on the\n'
            '   routes whose rendering changed. Which routes: a route renders a changed template, component, '
            'section or\n',
            "   callers, in full (`git diff` since the last run); the check script's element checks (pixel when "
            'pixel-perfect) and the\n'
            '   responsive pass only on the routes whose rendering changed. Which routes: a route renders a '
            'changed template, component, section or\n'),
           ('  holds a password, licence key or API key (rule 8): mask one before it is written.\n',
            '  holds a password, licence key or API key (rule 8): mask one before it is written.\n'
            '\n'
            "## 12. Responsive QA: three widths (every phase's QA)\n"
            '\n'
            'Three widths, no other breakpoint sweep: **1440** (desktop), **768** (tablet) and the phone: the '
            "design's mobile\n"
            'frame width (usually 375), else **390**. Per page in the QA scope (section 13) and per width, in this '
            'order:\n'
            '\n'
            "1. **One DOM run**, output to `_figma/logs/responsive-<page>@<width>.txt`: check.mjs's page rows "
            '(horizontal\n'
            "   overflow, clipped text, console errors; the menu's `state@` line opens and closes it) plus the "
            'script below (in\n'
            "   Playwright's `page.evaluate` or the browser tool's JavaScript) for text at least about 14 px on "
            'the phone, tap\n'
            '   targets about 44 px, stretched images and anything past the edge. Each line is a candidate: the '
            'screenshot\n'
            '   confirms it.\n'
            '2. **One screenshot per page per width**, scaled down (about half size), read once: does it look '
            'right (layout,\n'
            '   spacing, order)? At 1440 and the phone it also looks like the design: the same sections, order, '
            'content,\n'
            '   colours and fonts, spacing close. Never a screenshot per section or per breakpoint.\n'
            '3. **Re-check passes** look again only at the pages that changed (section 10).\n'
            '\n'
            'check.mjs stays the 1:1 evidence in numbers at 1440 and the phone (boxes, type, colour, images, '
            'states; no image\n'
            'tokens). **No pixel diff by default:** the Figma renders (section 3) and the pixel diff with its pass '
            'mark run only\n'
            'when the brief or the lead says pixel-perfect.\n'
            '\n'
            '(() => {\n'
            '  const W = document.documentElement.clientWidth, phone = W < 768, out = [];\n'
            "  const tag = (e) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + "
            "e.classList[0] : '');\n"
            '  if (document.documentElement.scrollWidth > W) out.push(`h-scroll: page '
            '${document.documentElement.scrollWidth} px`);\n'
            "  for (const e of document.body.querySelectorAll('*')) {\n"
            '    const r = e.getBoundingClientRect(), s = getComputedStyle(e);\n'
            "    if (!r.width || !r.height || s.visibility === 'hidden' || r.left >= W) continue;\n"
            '    if (r.right > W + 1) out.push(`past the edge: ${tag(e)}`);\n'
            '    if (/hidden|clip/.test(s.overflow) && e.scrollWidth > e.clientWidth + 1 && e.innerText.trim()) '
            'out.push(`cut off: ${tag(e)}`);\n'
            '    const text = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());\n'
            '    if (phone && text && parseFloat(s.fontSize) < 14) out.push(`text ${s.fontSize}: ${tag(e)}`);\n'
            '    if (phone && e.matches(\'a, button, input, select, textarea, [role="button"]\') && '
            "!e.closest('p')\n"
            '      && (r.width < 44 || r.height < 44)) out.push(`tap '
            '${Math.round(r.width)}x${Math.round(r.height)}: ${tag(e)}`);\n'
            "    if (e.tagName === 'IMG' && e.naturalWidth && s.objectFit === 'fill'\n"
            '      && Math.abs(r.width / r.height - e.naturalWidth / e.naturalHeight) > 0.03) out.push(`stretched: '
            '${tag(e)}`);\n'
            '  }\n'
            "  return [...new Set(out)].slice(0, 40).join('\\n') || 'OK responsive: 0 found';\n"
            '})();\n'
            '\n'
            '## 13. QA scope: fixed before pass 1\n'
            '\n'
            'Before the first QA pass, write the QA scope as the `QA scope:` line in `_figma/plan.md`: the pages, '
            'sections or\n'
            'files the task changed or named, plus the shared parts those changes touch (header, footer, a '
            'template, the tokens or\n'
            "global CSS). A full build's scope is the build's pages: the whole task. A change after launch: only "
            'what it changed\n'
            'and what that shares.\n'
            '\n'
            '- Every QA pass, re-check and read-only reader checks only that list.\n'
            '- Anything found outside it goes under "Findings (not touched)" in the stop report and '
            '`_figma/report.md`: never into\n'
            '  a fix pass, never into an option that grows the task.\n'
            '- No "A or B" option that adds scope: take the in-scope path yourself and list the rest as a '
            'follow-up.\n'
            '- A fix pass never adds pages to the scope. The fix loop still runs until a re-check finds 0, inside '
            'the scope.\n')],
 'start.md': [('   work (a risk, a blocker, a better way) is said in one line as soon as it is known, never first '
               'at done.\n',
               '   work (a risk, a blocker, a better way) is said in one line as soon as it is known, never first '
               'at done.\n'
               '   **Two more plan lines** (0.7.0): `Design skill: none (1:1 guard: the design is the spec)` (rule '
               '14 wins: no\n'
               "   design skill runs on a 1:1 build), and `QA scope:` the build's pages, the whole task "
               '(`references/qa.md` section\n'
               '   13).\n')],
 'wordpress.md': [("  the footer's pixel check (`references/qa.md` section 3): noted in the footer's spec, judged "
                   'by its element lines.\n',
                   "  the footer's pixel check (pixel-perfect builds) (`references/qa.md` section 3): noted in the "
                   "footer's spec, judged by its element lines.\n")]}


def apply_070(text):
    """An older SKILL.md (or one of its sections), already as 0.6.2 words it, as 0.7.0 words it."""
    for a, b in BLOCKS_070:
        text = text.replace(a, b)
    return text


def apply_changes(text):
    """An older SKILL.md (or its Rules section) as the current release words it."""
    return apply_070(apply_062_and_older(text))


def apply_refs_070(name, text):
    """An older reference file as 0.7.0 words it."""
    for a, b in REF_BLOCKS_070.get(name, ()):
        text = text.replace(a, b)
    return text


def _flat(text):
    return ' '.join(text.split())


# The moved phase-steps sections, compared with whitespace collapsed.
STEPS_070 = [(_flat(a), _flat(b)) for a, b in REF_BLOCKS_070.get('phase-steps.md', ()) if a.strip()]


def _gone(pairs):
    return {line.strip() for a, b in pairs for line in a.splitlines()
            if line.strip() and line.strip() not in {x.strip() for x in b.splitlines()}}


LINES_070 = _gone(BLOCKS_070) | _gone(p for v in REF_BLOCKS_070.values() for p in v)
CHANGED_LINES = CHANGED_LINES_062 | LINES_070
