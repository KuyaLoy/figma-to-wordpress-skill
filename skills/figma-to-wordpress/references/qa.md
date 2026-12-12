# QA: numbers first, per phase, one full run, then re-check what changed

QA after a phase **collects**: it adds findings to the list and fixes nothing, except a blocker. After phase 4: one
full QA run over everything, then fix passes, each re-checking what it changed, until a re-check finds 0:
pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors (section 10). Numbers come first: the
check script measures, and pictures are opened only for what failed.

Open only the section the step needs: 1 to 4 for a section's spec and check, 5 for long content, 6 and 8 for the
read-only check, 7 at every phase gate, 9 and 10 for findings and the fix loop, 11 for any long command, 12 and 13
for the widths and the QA scope.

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

Full JSON in `_figma/qa/check-<time>.json`, full-page shots in `_figma/qa/shots/`; the screen shows one summary
line and at most 30 issue lines. Exit 0 = no issues, 1 = issues, 2 = the check could not run.

`_figma/qa/design-check.json` (the latest run) holds every measured value in the row shape convert-to-wordpress's
`design-check` writes too, so one reader handles both: `{"tool": "figma-check", "version": 1, "rows": [{"check":
"box|pixel|el|state|page", "route", "width", "selector", "state", "prop", "ref", "got", "pass", "image"}],
"summary": {"pass": n, "fail": n}}`. `ref` is Figma's value, `image` a diff image for failing pixel rows only.

Needs, in the theme or the Next.js app: `npm i -D playwright pixelmatch pngjs --no-audit --no-fund --loglevel=error`
and `npx playwright install chromium` (it falls back to the installed Chrome). In Git Bash a route like `/about/`
is fine.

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
  "Design checks: states, motion, long content" has the details.
- **WordPress, older kit:** one page by hand, `qa-long-content`, title starting `[QA-LONG]`; removed before live
  by its ID (the marker finds it).
- **Next.js:** a route `/qa-long-content` built from a long copy of the content file; deleted before live.

Run `check.mjs` on the test pages at the three widths (section 12); its findings are overflow, clipped text and
broken layout (they have no Figma render).

## 6. The read-only check (every phase)

A read-only check that changes nothing, by a reader that never saw the build: a subagent run in the background
(Claude Code: on a cheaper model such as Sonnet; Codex `spawn_agent`; Antigravity `invoke_subagent`, not a new
conversation); without subagents, a new chat with the same brief. The chat that built it never stands in. Its brief
(fill the brackets):

> Read-only QA of [site] after phase [n]. Change nothing. Read `_figma/progress.json`, the phase checklist below
> and the check's latest JSON in `_figma/qa/`. Start from the numbers: every failing line there is a finding. Open
> images only for those failures (`_figma/qa/diff/`, the Figma render in `_figma/qa/figma/`), to say what differs.
> Then the checklist items the script can't measure. Then review the code the phase changed (`git diff` since the
> last phase gate) against the code checklist and the self-check output. Return findings first, one line each:
> severity (blocker, major, minor), page/section or file:line, what is wrong, what Figma or the rule says, what
> the site or code does. No style opinions beyond the rules. Check only the QA scope ([the plan's `QA scope:`
> line]); nothing outside it except at most 3 one-line items you happened to see, under "Findings (not
> touched)"; never search for them. At most 40 lines.
> Pass [1: the full run | 2: re-check of pass 1's findings: IDs | 3: client-facing errors left after pass 2: IDs].
> QA size: [the full run: 1440, 768 and the phone |
> a page or content on an existing template: 1440 and the phone, about 15 tool calls | a layout, template, CSS,
> header or footer change: 1440, 768 and the phone]. Prove each check JSON, gate output and `Pass|Fail` line first;
> re-run only the risky, weak, visual and speed items and a sample (section 6). After the findings, one line each:
> Decisions for the lead; Seen after pass 1 (passes 2 and 3); Not checked (with any assumption the result rests
> on). No list of the files read.

It returns findings; the building chat adds them (`progress.py finding add`), merging duplicates. The code review
runs at every phase gate, not only the first ones.

- **Proves, not repeats**. First it proves the evidence it is given is real: the check's JSON in `_figma/qa/`, the code
  gates and self-check output, the phase's `Pass|Fail` lines: the output exists and says what is claimed. Weak
  evidence: no output, a check that cannot fail (a hard-coded pass, a compare that strips what it compares),
  output that does not match the line. Then it re-runs only the risky items (forms, payments, tracking, SEO tags,
  the live status), every weak line, the visual check and speed, and one or two strong lines of its own choosing
  as a sample. A sample that does not reproduce is a finding, and then it re-runs everything. Never a claim taken
  on trust.
- **Pass 2 checks only pass 1's findings** and what their fixes touched; a pass 3 only pass 2's
  client-facing errors. Anything new it notices goes on one "Seen after pass 1" list for the lead, one line each
  (at most 3), never a finding or a new pass; something serious (a broken page, a security hole) is named first on that list.
- **Decisions for the lead, not findings**. A `decided` finding or a decision in
  `_figma/plan.md` or the progress log logged before the QA pass started, and a wording, tone or other judgment
  item that breaks no rule, check or source line, go under "Decisions for the lead", one line each (what, where it
  is logged, what Figma or the task says): never a finding, no fix loop. Still a finding: a decision that breaks a
  hard rule, security, a form or the page; one logged after the pass started; Figma or task text not copied 1:1
  with no logged decision. The stop report carries them under its decisions.
- **Not checked**: the reply's "Not checked" line names what was not run and any assumption the result
  rests on (e.g. "live files judged from the page output"); no list of the files read.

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
  convert-to-wordpress's `scripts/report/text-check.py oneoff <theme>`). Each hit is fixed or kept with a one-line
  reason in the report.
- **Size and shape:** no section template or component over about 250 lines or 15 fields or props (split it); one
  job per file (form logic, markup and JS apart); no inline `<script>` (WordPress: enqueued; Next.js: imported);
  no kit file, helper, config or seed file the site doesn't use.

## 8. Checklists (the read-only check uses the one for the phase)

- **Setup:** site loads, admin or dev server works, plugins or packages as planned, tokens and fonts render, no
  notices or console errors, private files answer 403 (WordPress) or are outside `public/` (Next.js); the starter
  chosen by the rule and the reason in the plan; only the kit files the site uses.
- **Pages:** the check is clean at 1440 and the phone (boxes, elements, states; pixels when pixel-perfect); at 768
  nothing breaks; each page looks right on its screenshots (section 12);
  the long content test pages hold; menus and mobile menu work by mouse, touch and keyboard; sliders drag; video
  plays as designed; every page editable in ACF and the edit shows on the page (WordPress); no hard-coded content
  that belongs in a field; every section has its el and state lines; the footer carries the agency badge with its
  image and link on every page (WordPress: the kit's self-check, class `branding`).
- **Code (every phase):** section 7 is clean; values come from tokens; a shared map (colours, variants) exists once;
  sections reuse parts instead of copying them; comments say why, with no Figma node IDs or ticket tags.
- **Forms and email:** every form submits locally, validation and error states, thank-you redirect, the email arrives
  (local mail capture) with the right layout, recipients and reply-to; the lead email and the auto-reply in one
  branded template, each ending with the linked agency badge; a form Figma lacks in the kit's default layout
  (WordPress: the kit's `form-layout.mjs`); spam protection on; form attribution: a post from a page opened with
  `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google Ads)", the intent
  line and both sections in the email (the record in CFDB7 on WordPress and the portal payload when there is a
  portal), a plain post shows "Direct", the auto-reply shows its value blocks only when set, a tampered or
  oversized value is cut or dropped, and `/thank-you` pushes one `generate_lead`.
- **SEO, security, speed:** one H1 and heading order, titles and descriptions, canonicals, Open Graph, sitemap,
  robots, schema valid, thank-you noindex, 404 real; no secrets in code; headers and hardening; LCP image preloaded,
  images sized, fonts swap, little JS; local Lighthouse as a regression guard only.
- **Full QA (the loop):** all of the above over every route.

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

Every line of code gets one full review, and a review again whenever it changes. That is what keeps the quality,
not repeating full runs over code nobody touched: a real build ran four full runs, runs 3 and 4 found new minor
items in code already reviewed, and a second full pixel run of 600 shots found nothing.

1. **Before every QA run, the self-check** (section 7; on WordPress also the kit's pre-QA self-check, below). What
   it finds is the build's own work, fixed first, not a finding. It checks less than QA, never instead of it.
2. **One full run per site,** after phase 4: the check script over every route of the QA scope (section 13) at the three
   widths (section 12), the long content pages, the code gates, and a fresh read-only review of all the site's code with the full
   checklist (`progress.py now "Full QA run"` and publish first; findings with `--phase "qa run 1"`). Its findings
   are the fix list.
3. **Fix pass:** every open finding, blockers and majors first; a finding that is right as it is becomes `decided`
   with the reason (section 9). Publish after each fix batch.
4. **Re-check, scoped to the change** (`--phase "qa run <n>"` for what it finds): re-check every fixed item (the
   check for its section and widths, then `finding fix`); a fresh read-only review of the changed files and their
   callers, in full (`git diff` since the last run); the check script's element checks (pixel when pixel-perfect) and the
   responsive pass only on the routes whose rendering changed. Which routes: a route renders a changed template, component, section or
   content file; a change to global CSS, the tokens, the layout, the header or footer, or a shared script changes
   every route that loads it, so it re-runs them all. WordPress: the kit's `changed-routes.py` proves which
   (below).
5. **Blockers and majors** found by a re-check are fixed at once, in the next pass. A **minor** found later outside
   the changed code is logged and fixed in the next fix pass, with no new full run for it. Repeat 3 and 4 until a
   re-check finds 0 and no finding is open: pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing
   errors (Pass 1, then only what needs it, below).
6. **A new full run** only when a change touched most of the site (a refactor, a new starter, a token or CSS rebuild
   that moved most rules): say why in the log.

**Pass 1, then only what needs it (at most 3)**. Pass 1 is the full run (step 2); it always runs, and it is the only full sweep. Pass 1 finds 0: QA 0,
no pass 2. Otherwise one fix pass (step 3); pass 2 is the re-check (step 4) of pass 1's findings and what their fixes
touched, nothing else (`--phase "qa run 2"`). What pass 2 notices outside them goes on its "Seen after pass 1" list
for the lead (section 6), never a new finding or a new pass, so step 5's "next pass" ends here. A finding marked
`decided` in the fix pass was logged after pass 1 started: it stays on the list, with its reason. Pass 2 finds 0: QA
0. Pass 3 only when pass 2 still finds real errors that would reach the client (wrong text, a broken link, a form,
the layout): fix them, and pass 3 (`--phase "qa run 3"`) re-checks only those items; never a third pass for wording
or judgment items. Then stop: what is left goes to the lead in one list, each with the fix you propose, and the
lead's word decides: fix them and check them yourself (`finding fix <id> --how`, no further reader), or accept them
(`finding decide <id> --why "the lead accepted: ..."`). Every pass after pass 1 reads only what it re-checks (fewer
tokens). The same rule as convert-to-wordpress's fix loop.

**QA in the background**: while the reader runs, draft the stop report (after go-live, `_figma/report.md`
too); show nothing as done before the loop ends (QA 0, or the lead's word on the last list). A finding updates
the drafts.

**WordPress:** the convert-to-wordpress kit's pre-QA self-check and its fix loop apply as they are (its
`references/phases-and-qa.md` > The self-check before every QA run, and > The fix loop, 0.9.6 or later; never
copied here); this section is the same rule in this skill's words, and it is the rule for Next.js.

## 11. Long output to a log (every command)

SKILL.md > Long output in commands. The model is `check.mjs`: the full JSON in `_figma/qa/`, one summary line and at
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

Three widths, no other breakpoint sweep: **1440** (desktop), **768** (tablet) and the phone: the design's mobile
frame width (usually 375), else **390**. Per page in the QA scope (section 13) and per width, in this order:

1. **One DOM run**, output to `_figma/logs/responsive-<page>@<width>.txt`: check.mjs's page rows (horizontal
   overflow, clipped text, console errors; the menu's `state@` line opens and closes it) plus the script below (in
   Playwright's `page.evaluate` or the browser tool's JavaScript) for text at least about 14 px on the phone, tap
   targets about 44 px, stretched images and anything past the edge. Each line is a candidate: the screenshot
   confirms it.
2. **One screenshot per page per width**, scaled down (about half size), read once: does it look right (layout,
   spacing, order)? At 1440 and the phone it also looks like the design: the same sections, order, content,
   colours and fonts, spacing close. Never a screenshot per section or per breakpoint.
3. **Re-check passes** look again only at the pages that changed (section 10).

**QA sized to the task**. The build's full run (section 10 step 2) stays the one full sweep at 1440, 768 and the phone. A
change after launch that is a page or content on an existing template (no layout, template, CSS, header or footer
change): 1440 and the phone only, about 15 tool calls for the reader. A layout, template, CSS, header or footer
change: 768 too. The reader's brief names the size (section 6).
A content task (a doc into a page, a copy edit) may prove its text with the zoho-command-center skill's shared
checker, `python <zoho skill folder>/scripts/doc_check.py --help`, in any AI tool (Claude Code, Codex, Antigravity,
Muse Code), instead of writing its own checks script.

check.mjs stays the 1:1 evidence in numbers at 1440 and the phone (boxes, type, colour, images, states; no image
tokens). **No pixel diff by default:** the Figma renders (section 3) and the pixel diff with its pass mark run only
when the brief or the lead says pixel-perfect.

(() => {
  const W = document.documentElement.clientWidth, phone = W < 768, out = [];
  const tag = (e) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : '');
  if (document.documentElement.scrollWidth > W) out.push(`h-scroll: page ${document.documentElement.scrollWidth} px`);
  for (const e of document.body.querySelectorAll('*')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (!r.width || !r.height || s.visibility === 'hidden' || r.left >= W) continue;
    if (r.right > W + 1) out.push(`past the edge: ${tag(e)}`);
    if (/hidden|clip/.test(s.overflow) && e.scrollWidth > e.clientWidth + 1 && e.innerText.trim()) out.push(`cut off: ${tag(e)}`);
    const text = [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (phone && text && parseFloat(s.fontSize) < 14) out.push(`text ${s.fontSize}: ${tag(e)}`);
    if (phone && e.matches('a, button, input, select, textarea, [role="button"]') && !e.closest('p')
      && (r.width < 44 || r.height < 44)) out.push(`tap ${Math.round(r.width)}x${Math.round(r.height)}: ${tag(e)}`);
    if (e.tagName === 'IMG' && e.naturalWidth && s.objectFit === 'fill'
      && Math.abs(r.width / r.height - e.naturalWidth / e.naturalHeight) > 0.03) out.push(`stretched: ${tag(e)}`);
  }
  return [...new Set(out)].slice(0, 40).join('\n') || 'OK responsive: 0 found';
})();

## 13. QA scope: fixed before pass 1

Before the first QA pass, write the QA scope as the `QA scope:` line in `_figma/plan.md`: the pages, sections or
files the task changed or named, plus the shared parts those changes touch (header, footer, a template, the tokens or
global CSS). A full build's scope is the build's pages: the whole task. A change after launch: only what it changed
and what that shares.

- Every QA pass, re-check and read-only reader checks only that list.
- Anything found outside it goes under "Findings (not touched)" in the stop report and `_figma/report.md`: never into
  a fix pass, never into an option that grows the task.
- "Findings (not touched)" holds only what was seen while doing the task, never searched for. The read-only reader
  reports nothing outside its locked scope except at most 3 one-line items it happened to see; they go there (or
  on its "Seen after pass 1" list), never into a fix pass.
- No "A or B" option that adds scope: take the in-scope path yourself and list the rest as a follow-up.
- A fix pass never adds pages to the scope. The fix loop still runs until a re-check finds 0, inside the scope:
  pass 1, a pass 2 only for its fixes, a pass 3 only for client-facing errors (section 10).
