# QA: numbers first, per phase, one full run, then re-check what changed

QA after a phase **collects**: it adds findings to the list and fixes nothing, except a blocker. After phase 4: one
full QA run over everything, then one fix pass, its fixes re-checked by the scripts: one reader pass; a second
only for a blocker or major, on those items only (section 10). Numbers come first: the check script measures, and
pictures are opened only for what failed.

This is the builder's part. Open only the section the step needs: 1 to 4 for a section's spec and check, 5 for long
content, 7 at every phase gate, 9 and 10 for findings and the fix loop, 11 for any long command, 12 and 13 for the
widths and the QA scope, 14 for the fast path. The reader's part (sections 6 and 8): `references/qa-reader.md`.

## 1. The check script (every section, every phase)

```
node <kit>/scripts/check.mjs --base <local url> --progress _figma/progress.json
node <kit>/scripts/check.mjs --base <local url> --route <path> --page <slug> --section <slug>   # one section
```

Per route, at the designed widths (default 1440 and 375, `--widths`):

- **Page:** HTTP status, console errors, horizontal overflow, text cut by its box ("clipped text"; line clamps and
  ellipses are allowed), one H1, images without `alt`, broken or soft images at DPR 2, lazy images above the fold,
  temporary Figma asset URLs, title, meta description, canonical, `lang`.
- **Section box:** every `data-section` box against the spec's `box@W` line.
- **Pixel diff** (pixel-perfect only, section 12): each section against Figma's render of it, when
  `_figma/qa/figma/<page>--<section>@<W>.png` exists (section 3). The section is shot at CSS scale with motion off, lazy images loaded and fonts ready. A
  failure keeps `<page>--<section>@<W>-diff.png` and `-site.png` in `_figma/qa/diff/`.
- **Elements:** each `el@W` line in the spec (headings, text, buttons, images), measured from computed styles.
- **States:** each `state@W` line: the script hovers, focuses (keyboard style), clicks or swipes, waits
  `--settle` ms (default 400), then measures. One fresh page load per state.

At the tablet width (default 768, `--sweep`): overflow and clipped text only. No other sweep (section 12).

Nothing is skipped silently: a section with neither a spec nor a render, a spec without `box@W` or `el@W` lines, a
missing render (pixel-perfect only) and a progress.json section (not `todo`) with no `data-section` are issues with
their reason. `--section` counts page-wide rows only inside that section; the rest is one "outside section" info line.

Full JSON in `_figma/qa/check-<time>.json`, full-page shots in `_figma/qa/shots/`; the screen shows one summary
line and at most 30 issue lines. Exit 0 = no issues, 1 = issues, 2 = the check could not run: it prints a FIX line;
follow it, never replace the check with a look.

`_figma/qa/design-check.json` (the latest run) holds every measured value in the row shape convert-to-wordpress's
`design-check` writes too, so one reader handles both: `{"tool": "figma-check", "version": 1, "rows": [{"check":
"box|pixel|el|state|page", "route", "width", "selector", "state", "prop", "ref", "got", "pass", "image"}],
"summary": {"pass": n, "fail": n}}`. `ref` is Figma's value, `image` a diff image for failing pixel rows only.

Needs Playwright: the project's, else the global one (`npm root -g`; once per machine: `npm i -g playwright` and
`npx playwright install chromium`; it falls back to the installed Chrome). A pixel-perfect build also needs `npm i -D
pixelmatch pngjs --no-audit --no-fund --loglevel=error` in the theme or app. In Git Bash a route like `/about/` is
fine.

## 2. Spec lines the script reads

In `_figma/spec/<page>--<section>.md`, one per line (a leading `- ` is fine), values from Figma, never by eye:

```
box@1440: w=1440 h=760
el@1440: "Our services" font=Inter size=40 weight=600 line=48 tracking=-0.8 color=#15202b
el@1440: .services a.button bg=#f5412c color=#ffffff radius=8
el@375: img.hero-photo w=343 h=257 fit=cover pos="50% 30%"
state@1440: hover .services a.button bg=#c2321f
state@1440: focus "Book now" focusring=1
state@375: click .menu-toggle => .mobile-menu visible=1
state@375: swipe .testimonials .swiper => .swiper-slide:nth-child(2) visible=1
```

- **Target:** `"quoted text"` (the innermost element whose text starts with it) or a CSS selector, inside the
  section. `state@W: <hover|focus|click|swipe> <target> [=> <other target>] <props>` acts on the first target and
  measures the second (or the same one).
- **Props:** `font` (family name), `size`, `weight`, `line` (line height px), `tracking` (letter spacing px),
  `color`, `bg` (hex, `#rrggbbaa` for alpha), `w`, `h`, `radius`, `opacity`, `fit`, `pos` (object-fit and
  object-position: the crop), `visible` (1 or 0), `focusring` (1 or 0). Quote a value with spaces.
- **Which lines:** every heading level and body text style used in the section, every button (and its hover and
  focus), every image (box and crop), and each interactive state Figma has as a variant or a prototype frame (menu
  open, tab two, accordion open, next slide). Figma has no variant for a state: the gap's built look goes in the
  spec, marked "(gap)".

## 3. Figma renders for the pixel diff (pixel-perfect only)

Only when the brief or the lead says pixel-perfect (section 12). Then for each section and designed width,
once, when its spec is written: Figma's `get_screenshot` for that node with
`maxDimension` set to the node's longer edge (so the render is 1x). Download the returned URL straight to
`_figma/qa/figma/<page>--<section>@<W>.png` with the shell (`curl -L -o <file> "<url>"`; Windows PowerShell 5.1:
`curl.exe`; any shell: `python3 -c "import sys, urllib.request as u; u.urlretrieve(*sys.argv[1:])" "<url>" <file>`);
never ask for the image in the chat. No URL option (an older server): `download_assets` with `defaultScale` 1, or skip
the pixel diff for that section and say so in the spec. Content that differs on purpose (a live date, a map, a carousel
mid-slide) is a known diff: note it in the spec and judge that section by its element lines.

## 4. Pass marks

Defaults until the first real build sets the final ones (those go into this table and the report names them):

| Check | Passes when | Option |
|---|---|---|
| Section box | within 1 px at 1440, 2 px at 375 | `--tol 1440:1,375:2` |
| Pixel diff (pixel-perfect only) | at most 2% of the section's pixels differ (pixelmatch threshold 0.1, anti-aliasing ignored) | `--max-diff 0.02` |
| Font size / line height / letter spacing | within 0.5 / 1 / 0.1 px | `--marks size=0.5,line=1,tracking=0.1` |
| Weight, family, object-fit, object-position, visible, focus ring | exact | |
| Colour and background | each channel within 3 of 255, alpha within 0.02 | `--marks color=3` |
| Element box, radius, opacity | the section box tolerance; 0.5 px; 0.02 | `--marks radius=0.5,opacity=0.02` |

The report lists the marks used. A mark changed for a project is a decision, with its reason.

## 5. Long content (phases 2 and full QA)

A test page shows the design still holds after the client edits: every layout and every field filled long
(headings and buttons about three times the Figma copy, one 30-character word, paragraphs four times, repeaters
at twice the rows, an image of the wrong ratio).

- **WordPress, convert-to-wordpress kit 0.9 or later:** its `long-content.php` (the kit's `scripts/parity/`, the
  built theme's `tests/parity/`). `php long-content.php make <route>` once per page makes a noindex copy at
  `/kit-long-test-<page>/` (the front page: `kit-long-test-home`), marked by the post meta `_<prefix>_long_test`;
  `list` prints their IDs and paths; `remove` deletes exactly those IDs, before live. Its `references/build.md` >
  Design checks: states, motion, long content has the details.
- **WordPress, older kit:** one page by hand, `qa-long-content`, title starting `[QA-LONG]`; removed before live
  by its ID (the marker finds it).
- **Next.js:** a route `/qa-long-content` built from a long copy of the content file; deleted before live.

Run `check.mjs` on the test pages at the three widths (section 12); its findings are overflow, clipped text and
broken layout (they have no Figma render).

## 6. The read-only check (full path: every phase; fast path: once)

Moved to `references/qa-reader.md` > 6. The read-only check (full path: every phase; fast path: once): the brief,
Proves, not repeats, pass 2, Decisions for the lead, Not checked. The reader opens only that file.

## 7. Code gates and the self-check (every phase gate, and before DONE)

SKILL.md rule 13 in commands. Run in the theme (WordPress) or the app (Next.js); every failure is a finding.

- **PHPCS** (WordPress): `vendor/bin/phpcs -q --report=summary` (the full report to `_figma/logs/phpcs.log` only
  when it finds something) with the theme's `phpcs.xml`, where the theme's own escaping and
  sanitising helpers are registered (`WordPress.Security.EscapeOutput` property `customEscapingFunctions`, and
  `customSanitizingFunctions` where used). No `phpcs:disable` and no blanket `phpcs:ignore`; one narrow ignore only
  with a reason on the same line.
- **Prettier and ESLint:** `npx prettier --check .` and `npx eslint .` (Next.js: `npm run lint`), with the
  project's configs; build output, vendor and node_modules ignored.
- **Self-check** over the theme's or app's source, in any shell: `python3 <kit>/scripts/oneoff.py <theme or app>`
  (what it searches and how to read its hits: the script's own header; a WordPress theme can use
  convert-to-wordpress's `scripts/report/text-check.py oneoff <theme>`). Exit 1 while it has hits: each hit is
  fixed or kept with a one-line reason in the report.
- **Size and shape:** no section template or component over about 300 lines or 15 fields or props (split it); one
  job per function or component (SOLID's S; O, L, I and D only in plugin or PHP class code) and per file (form
  logic, markup and JS apart); no copied block over about 10 lines (zoho-command-center's `scripts/dup_check.py
  <changed files>` exits 0 when installed, else the reader); no option, wrapper or abstraction nobody asked for; no
  inline `<script>` (WordPress: enqueued; Next.js: imported); no kit file, helper, config or seed file the site
  doesn't use.

## 8. Checklists (the read-only check uses the one for the phase)

Moved to `references/qa-reader.md` > 8. Checklists (the read-only check uses the one for the phase).

## 9. Findings

- One list in `progress.json`: `progress.py <dir> finding add --severity <blocker|major|minor> --page <slug>
  --section <slug> --what "..." --expected "<Figma value>" --measured "<site value>"`.
- **Blocker:** the site breaks or the next phase can't start: fix at once, then `finding fix`.
- **Fix step:** work the list top down (blockers, major, minor), one finding at a time; re-run the check for that
  section and width; `progress.py <dir> finding fix <id> --how "<what changed, how verified>"`.
- **Decided:** with numeric proof that Figma itself is inconsistent (two frames disagree), or a client item
  outside the build: `progress.py <dir> finding decide <id> --why "..."`. Listed in the report.
- **Decided by the lead**: an item left after the last pass that the lead accepts is the third way to
  decide one (section 10): `progress.py <dir> finding decide <id> --why "the lead accepted: ..."`.
- **The loop after phase 4:** section 10. When a re-check finds 0 and no finding is open (or the lead decided the
  last list): `progress.py <dir> set '*' '*' checked`.

## 10. The fix loop: one full run, then re-check what changed

Every line of code gets one full review; a fix is re-checked by the scripts. Repeating full runs over code nobody
touched adds nothing: a real build ran four full runs, runs 3 and 4 found only new minors in reviewed code, and a
second full pixel run of 600 shots found nothing.

1. **Before every QA run, the self-check** (section 7; on WordPress also the kit's pre-QA self-check, below). What
   it finds is the build's own work, fixed first, not a finding. It checks less than QA, never instead of it.
2. **One full run per site,** after phase 4: the check script over every route of the QA scope (section 13) at the three
   widths (section 12), the long content pages, the code gates, and a fresh read-only review of all the site's code with the full
   checklist (`progress.py now "Full QA run"` and publish first; findings with `--phase "qa run 1"`). Its findings
   are the fix list.
3. **Fix pass:** every open finding, blockers and majors first; a finding that is right as it is becomes `decided`
   with the reason (section 9). Publish after each fix batch.
4. **Re-check by the scripts, scoped to the change:** every fixed item (the check for its section and widths, then
   `finding fix`); the check script's element checks (pixel when pixel-perfect) and the responsive pass only on the
   routes whose rendering changed. Which routes: a route renders a changed template, component, section or content
   file; a change to global CSS, the tokens, the layout, the header or footer, or a shared script changes every
   route that loads it, so it re-runs them all. WordPress: the kit's `changed-routes.py` proves which (below).
5. **A second reader only for a blocker or major** (lean rule 3): pass 2 (`--phase "qa run 2"`) reads only those
   items and the files their fixes touched (`git diff` since pass 1), never a new sweep.
6. **A new full run** only when a change touched most of the site (a refactor, a new starter, a token or CSS rebuild
   that moved most rules): say why in the log.

<!-- qa-loop:start (SKILLS-RELEASE-53, the same block in cwp, figma, landing; tests keep the copies equal) -->
**One reader pass, then scripts.** Pass 1 is the full run and the only reader sweep; it finds 0: QA 0. Otherwise one
fix pass, its fixes re-checked by the scripts. A pass 2 (a new read-only reader) only when pass 1 found a blocker or
major: it reads only those items (by ID) and what their fixes touched, nothing else; minors get no reader. A finding
marked `decided` in the fix pass was logged after pass 1 started: it stays on the list, with its reason. Then stop:
what pass 2 still finds goes to the lead in one list, each with the fix you propose, and the lead's word decides: fix
them and prove each with its check (no further reader), or accept them (each becomes `decided`, the lead's word its
reason).

**QA in the background**: while the reader runs, draft the stop report (after go-live, the report too); show nothing
as done before the loop ends (QA 0, or the lead's word on the last list). A finding updates the drafts.
<!-- qa-loop:end -->

The commands: fix and check it yourself with `finding fix <id> --how`; accept it with `finding decide <id>
--why "the lead accepted: ..."`. The report after go-live: `_figma/report.md`.

**WordPress:** the convert-to-wordpress kit's pre-QA self-check and its fix loop apply as they are (its
`references/phases-and-qa.md` > The self-check before every QA run, and > The fix loop, 0.9.6 or later; never
copied here); this section is the same rule in this skill's words, and it is the rule for Next.js.

## 11. Long output to a log (every command)

SKILL.md > Long output, in commands. The model is `check.mjs`: the full JSON in `_figma/qa/`, one summary line and at
most 30 issue lines on screen.

- A command that can print more than about 50 lines (npm installs, `next build`, PHPCS, Prettier and ESLint on a
  dirty tree, Playwright, Lighthouse, WP-CLI lists, server logs) writes to `_figma/logs/<step>.log` (`mkdir -p
  _figma/logs` once; `<command> > _figma/logs/build.log 2>&1`; Windows PowerShell 5.1: `<command> *>&1 | Out-File
  -Encoding utf8 _figma/logs/build.log`, as 5.1 writes UTF-16 otherwise). A WordPress build may use the kit's
  `_plan/logs/` instead (convert-to-wordpress rule 18, 0.13.0 or later); one folder per build.
- The chat shows the command, its result line and the failures only (the last 20 lines, or a search for
  `error|warn|fail`); open the log only when they do not explain the problem. A stop report, a QA finding and the
  phase's `Pass|Fail` evidence quote the command, the result line and the log path.
- Compact flags first: `npm install --no-audit --no-fund --loglevel=error` (and `npm i -D ...` the same);
  `npx playwright test --reporter=line`; `npx prettier --check . --log-level warn` (lists only the failing files);
  `vendor/bin/phpcs -q --report=summary`; `composer install --no-interaction --no-progress`; `git status
  --porcelain`; Lighthouse with `--output=json --output-path=_figma/logs/lighthouse.json --quiet`, then only its
  four scores read from the JSON; `-q` or `--quiet` where a tool has it.
- `_figma/logs/` is inside `_figma/`, so it is never served and never committed (SKILL.md > Project files). No log
  holds a password, licence key or API key (rule 8): mask one before it is written.

## 12. Responsive QA: three widths (every phase's QA)

<!-- qa-widths:start (SKILLS-RELEASE-53, the same block in cwp, figma, landing; tests keep the copies equal) -->
Three widths, no other breakpoint sweep: **1440** (desktop), **768** (tablet), **390** (phone; a Figma source: its
mobile frame's width, often 375), for the pages in the QA scope, in this order:

1. **One DOM run** for every page and width at once (its command below). Each FAIL line is a candidate: the
   screenshot confirms it. Tap targets, one rule: under 24x24 px is a hard fail (WCAG 2.2 AA, what responsive.mjs
   and check.mjs test); under 44 px is a look note only, never a fail.
2. **One screenshot per page per width**, scaled down (about half size), read once for "does it look right":
   layout, spacing, order, anything overlapping, text too small on the phone, stretched images. Never a screenshot
   per section or per breakpoint.
3. **Re-check passes** look again only at the pages that changed.
<!-- qa-widths:end -->

The DOM run: `node <kit>/scripts/check.mjs --base <url> --progress _figma/progress.json --sweep 768
--responsive`: check.mjs's page rows (overflow, clipped text, console errors; the menu's `state@` line opens and
closes it) plus `scripts/responsive.mjs`'s rows (overflow with the selectors past the edge, clipped text, text over
images under 4.5:1, tap targets under 24x24 px), full JSON in `_figma/qa/responsive.json`. The screenshot: at 1440
and the phone the same sections, order, content and images as the design; sizes, colours, fonts and spacing are
the numbers' job, not the eye's: check.mjs's spec rows (below). The QA scope: section 13; re-checks: section 10.

**QA sized to the task**. The build's full run (section 10 step 2) stays the one full sweep at 1440, 768 and the phone. A
change after launch that is a page or content on an existing template (no layout, template, CSS, header or footer
change; S): 1440 and the phone only, about 15 tool calls for the reader. A layout, template, CSS, header or footer
change (M): 768 too, about 40. The full run (L): about 80. The reader's brief names the size (section 6).
A content task (a doc into a page, a copy edit) may prove its text with the zoho-command-center skill's shared
checker, `python <zoho skill folder>/scripts/doc_check.py --help`, in any AI tool (Claude Code, Codex, Antigravity,
Muse Code), instead of writing its own checks script.

check.mjs stays the 1:1 evidence in numbers at 1440 and the phone (boxes, type, colour, images, states; no image
tokens). **No pixel diff by default:** the Figma renders (section 3) and the pixel diff with its pass mark run only
when the brief or the lead says pixel-perfect.

**The original's numbers** (a change to a page that already exists, or a page the build must keep looking like):
before the change, `scripts/baseline.mjs` (`node <kit>/scripts/baseline.mjs --base <url> --route <path> --page
<slug>`) measures each `data-section` at 1440 and the phone and writes its spec lines (`box@W`; `el@W` for
headings, buttons, each other text style and images) to `_figma/baseline/`; after it, `check.mjs ... --spec-dir
_figma/baseline` compares them with section 4's marks. A difference the task asked for is a decision with its
number. `--renders` also saves the original's renders for the pixel diff (at most 2%), as landing-page does.

convert-to-wordpress carries the same `scripts/responsive.mjs`; landing-page runs this one.

## 13. QA scope: fixed before pass 1

Before the first QA pass, write the QA scope as the `QA scope:` line in `_figma/plan.md`: the pages, sections or
files the task changed or named, plus the shared parts those changes touch (header, footer, a template, the tokens or
global CSS). A full build's scope is the build's pages: the whole task. A change after launch: only what it changed
and what that shares.

<!-- qa-scope:start (SKILLS-RELEASE-53, the same block in cwp, figma, landing; tests keep the copies equal) -->
- Every QA pass, re-check and read-only reader checks only that list.
- Connected work: work connected to the task that we can do ourselves (no client, SEO team or CXM needed) is done
  inside the task, even when it is not badly needed (fewer edit rounds). Seen at the plan: list it under its own plan
  heading "Connected work", so the go covers it. Seen after the go, small and reversible: do it, log it in notes.md and
  in the report under "Connected fixes". Big, live-risky or needing a new decision: RE-PLAN first. Not connected:
  not reported (lean rule 1), unless serious or major (one line). Needs the client, SEO team or CXM: the comment or
  reply draft. A hacked site or malware: unchanged.
- Anything else found outside it is not reported (lean rule 1): never into a fix pass, never into an option that
  grows the task; a serious or major one (a hacked site, a broken page, a security hole) is one line to the lead.
  Paperwork (task-file wording, file layout, log style) is never a finding.
- QA readers keep their scope lock (they report; they never fix). The task tab may take a connected item a reader
  named into its fix pass when it is small and reversible; its script re-checks it like any fix.
- No "A or B" option that adds scope: take the in-scope path yourself and list the rest as a follow-up.
- A fix pass never adds pages to the scope (a connected item above is logged as a connected fix): one reader pass;
  a second only for a blocker or major, on those items only.
<!-- qa-scope:end -->

## 14. The fast path: one gate, one reader (a small site)

The size switch (`references/phase-steps.md` > The size switch) puts a small site here. Each builder runs the section
checks (`check.mjs` for its sections, the code gates on its files) on its own work during the build and fixes a
failure on the spot. No reader after a phase: one integration gate closes it.
- **WordPress:** the kit's `scripts/report/qa-fast.py <wp_root>` (one call; one `PASS|FAIL <check>` line per
  check, the full output in its log), run through `checks.py run` so its lines go into checks.md; all PASS closes
  P1 to P4 (not the kit's `gate.py`: it needs a BUILD-MAP.md). Its checks against a source
  site (parity, page-states, seo) have no source here: list each in site.json `qa_fast_skip` with its reason
  (`"parity": "no source; 1:1 = check.mjs"`); qa-fast prints `SKIP` for them, which counts as closed.
  `check.mjs --responsive` is the 1:1 proof, its result line in checks.md too.
- **Next.js:** this skill's checks as the gate: `check.mjs --responsive` over every route, `npm run build`, `npx tsc
  --noEmit`, the code gates (section 7) and `npm run test:lead`; one PASS or FAIL line each in checks.md.
- **Then one fresh reader at the end** (after phase 4, the full run of section 10 step 2) and one fix pass; a
  second reader only for a blocker or major, on those items only.
