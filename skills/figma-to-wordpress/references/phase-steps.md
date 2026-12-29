# The phase steps in full

SKILL.md keeps the rules, the phase table and a short summary of each loop; the steps with their commands are here,
and what each phase must prove. Open a section when its step starts, and only that
section. Paths are relative to the skill folder.

## Contents

- The size switch
- The section loop (phase 2)
- QA (after each phase, and the loop at the end)
- What each phase must prove

## The size switch

Set at the plan from the inventory: `Path: fast|full` in `_figma/plan.md` with its counts (WordPress: also the
kit's site.json `"path"`). The developer's word wins; unsure: the full path.

- **Small, the fast path:** 15 templates or hand-built pages or fewer, no shop, no member login, one language.
  Generated pages (location pages, service areas from one data source) count as one template plus data.
- **Builders run in parallel** (fast path): at most 4 subagents (other tools: theirs, > In other tools; none: this
  chat builds in order), one owner per file: layout (tokens, base styles, header, footer, menus), pages (templates
  and sections), forms (forms, emails, thank-you page), SEO (meta, schema, sitemap, redirects). This chat writes the
  plan and spec files first, hands each builder its files, and merges; no builder edits another's file (it asks
  the owner). Each builder runs the section checks on its own work during the build (> The section loop (phase
  2) step 4, the code gates on its files) and fixes a failure on the spot; it returns its result lines, and this
  chat alone writes `progress.json`.
- **One integration gate replaces the phase readers** (`references/qa.md` section 14): WordPress, the kit's
  `scripts/report/qa-fast.py` (one call, one PASS/FAIL line per check, the lines into checks.md; all PASS or a listed SKIP
  closes P1 to P4, no `gate.py`: it needs the kit's BUILD-MAP.md); Next.js, this skill's checks.
- **The reader rule:** one fresh reader at the end (the full run after phase 4) and one fix pass; a second reader
  only for a blocker or major, on those items only. Next.js the same, with this skill's checks.
- **Bigger, the full path:** as before: this chat builds, a reader after each phase (> QA (after each phase, and
  the loop at the end)), then the same fix loop.

## The section loop (phase 2)

For every section, in page order:

1. `progress.py <dir> set <page> <section> building` and `progress.py <dir> now "<page>: <section>" --next ...`.
2. **Figma:** `get_design_context` with `excludeScreenshot: true` for that section's desktop node and its mobile
   node only (`references/figma.md` > Call discipline). Sparse answer: request its visible child nodes in one
   parallel batch. Save the values to `_figma/spec/<page>--<section>.md`
   (sizes, spacing, type, colours as token names, assets, interactions, copy) with the lines the check reads:
   `box@W`, `el@W` for each text style, button and image, `state@W` for each variant (`references/qa.md`). Pixel-perfect
   only (the brief or the lead says so): Figma's render of the node at 1x to
   `_figma/qa/figma/<page>--<section>@<W>.png` by its URL. Download its
   assets into the project (rule 7). A section that repeats one already built: reuse it, no new call.
3. **Build** from the spec, in the project's own stack: real layout (flex, grid), never Figma's absolute
   positions; tokens, never raw values; the copy verbatim; `data-section="<slug>"` on the section's root (the
   check script finds it there). WordPress: a template part with its ACF fields, seeded
   with the Figma copy (`references/wordpress.md`). Next.js: a component with typed props. Every deliberate
   difference from Figma or the task is logged as a decision when it is made (`progress.py log`, the report's
   Decisions), so QA does not flag it.
4. **Check:** `node <kit>/scripts/check.mjs --base <url> --route <path> --page <page> --section
   <slug>` (1440 and the phone frame: box, elements, states; pixel diff when pixel-perfect). Make your own mismatches match now: that is
   building, not the fix loop. Stop when the section passes (rule 3); open the diff image only if it fails. Exit 2
   (could not run) is a blocker for that check: follow its FIX line, never replace it with a look. Then lean rule 10:
   `--sweep 768,1024` on that call checks overflow and clipped text at the widths between (1024 only while building; QA
   keeps its three), an image opened only for a failure; then click and Tab through the section.
5. `progress.py <dir> set <page> <section> built` (one write per section). When the page's last section is built:
   publish the progress page (`references/progress.md`: at every unit end and every stop). Then run the phase's
   `Pass|Fail` lines that cover the page (> What each phase must prove), not first at the phase end; a failing
   line is fixed on the spot, like step 4.

Statuses: `todo` > `building` > `built` > `checked` (QA passed on it) > `fixed` (it had findings; all fixed and
re-checked). A section with an open finding shows it on the page.

## QA (after each phase, and the loop at the end)

Details: `references/qa.md`.

1. First `progress.py now "QA <phase>"` and publish (a QA run is a long step). Then `check.mjs` over the phase's
   routes inside the QA scope (and the long content test pages from phase 2) at 1440, 768 and the phone, with
   `--responsive` for the responsive rows (`references/qa.md` sections 12 and 13).
   It writes the full result to `_figma/qa/` and prints a summary. Then the code gates (rule 13): PHPCS, Prettier,
   ESLint and the self-check (`references/qa.md`).
2. **Full path:** one read-only check by a reader that never saw the build (a subagent run in the background; a
   cheaper model is allowed for this read-only reader, never for an L task; other tools: > In other tools; without
   subagents, a new chat with the same brief; the chat that built it never stands in): the check's numbers first,
   images only for its failures, then the phase's checklist, then a code review of the files the phase changed. Its
   brief and checklists: `references/qa-reader.md` (the reader opens only that). It changes nothing and returns
   findings. **Fast path:** no reader here; the integration gate (`references/qa.md` section 14) instead.
3. Every finding goes into the list once: `progress.py <dir> finding add ...` (severity, page, section, what,
   expected from Figma, measured). Duplicates are merged. Nothing is fixed now, except a blocker.
4. Publish the progress page (the run's findings with their status), report the phase's stop (rule 11) with the
   phase's `Pass|Fail` lines (> What each phase must prove) and go straight on to the next phase. No go is needed
   between phases.

After phase 4: **one full QA run** over every route (findings with `--phase "qa run 1"`; on the fast path this is
its one reader), then **one fix pass**: fix every open finding (`progress.py finding fix <id>` after each, with how
it was verified; publish after each fix batch), each fix re-checked by the scripts, check.mjs and the responsive
pass only on the routes whose rendering changed (`references/qa.md` section 10; WordPress: the kit's fix loop):
one reader pass; a second only for a blocker or major, on those items only (then the lead decides the rest). Then
publish the progress page, write the pre-launch part of the report (`references/live.md` > The report), and ask
for the go-live gate.

## What each phase must prove

At the plan gate and each phase close, report every item as `Pass|Fail | item | evidence`; the evidence (in
brackets) is the tool's output, pasted (SKILL.md rule 13); an item without it is Fail. "cwp" means that item of
convert-to-wordpress's SKILL.md > What each phase must prove (0.11.0 or later), with its evidence, never copied
here. Every phase close also carries the code gates (PHPCS 0 on WordPress, `npx prettier --check .` and ESLint 0,
each `oneoff.py` hit fixed or kept with a reason: `references/qa.md` section 7) and the full path's reader
findings logged (`progress.py status`) or the fast path's gate lines PASS (or a listed SKIP) in checks.md.

- **Plan (no code):** `_figma/brief.md`, `inventory.md`, `tokens.json`, `plan.md` (ls); every page and section on
  the board (`progress.py status`); forms and where leads go, placeholders, the live plugin checklist (WordPress),
  tracking, the Recommended additions line (plan.md); the developer's OK (quoted in notes.md, `progress.py log`).
- **1 Setup:** WordPress: cwp's P1 `setup.py` and PHPCS 0 items; Next.js: `npm run build` OK (result line; log in
  `_figma/logs/build.log`), `npx tsc --noEmit` 0;
  both: the type scale and colours from `tokens.json` on a test page (check.mjs el rows), no PHP notices (debug.log)
  and no console errors (check.mjs page rows), `_figma/` 403 or outside `public/` (curl -I).
- **2 Pages:** every section `built` after `check.mjs` exit 0 at 1440 and the phone (box, el, state rows; pixel when
  pixel-perfect); 768 and the long content pages without overflow or clipped text (check.mjs); WordPress: a field
  edit shows on its page (wp-cli or wp-admin, then curl); Next.js: every route reads its `src/content/` file
  (grep); thank-you 200 noindex, 404 page 404 (curl -I); the footer's agency badge with its image and link on
  every page (WordPress: cwp's self-check, class `branding`; Next.js: curl and grep).
- **3 Forms and email:** WordPress: cwp's P3 items; Next.js: every form answers with the thank-you redirect (curl),
  the email in the local mail capture, honeypot and the task's spam protection (the markup); both: a post from a
  page opened with `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google
  Ads)", the intent line and both sections, a plain post "Direct", both emails end with the linked agency badge, the
  auto-reply's value blocks only when set (mail capture); the thank-you page (Next.js: the starter's `/thankyou/`)
  pushes one `generate_lead` (the browser's dataLayer); Next.js: `npm run test:lead` and the landing-page skill's
  `form-check.mjs` result lines.
- **4 SEO, security, speed:** title, description, canonical, one H1, alt and `lang` with 0 failing rows, the LCP
  image not lazy (check.mjs page rows); sitemap and robots 200, the thank-you page noindex, private files 403 or outside
  `public/`, security headers (curl -I); each `application/ld+json` block parses (JSON.parse); local Lighthouse
  scores (as measured, a regression guard).
- **Fix and QA loop:** one full run logged (`--phase "qa run 1"`); the last re-check found 0, none open, every
  section `checked` or `fixed` (`progress.py status`); the report's pre-launch part (`_figma/report.md`);
  **Go-live:** the developer's go (quoted in notes.md, `progress.py log`).
- **Live:** WordPress: cwp's P6 Launch and P6 Live QA items (`plugin-check.py --env live`, `live-qa.py`, track.mjs,
  PageSpeed Insights, the test leads), its go-live finish with Duplicator deleted last, before the report
  (`plugin-check.py --done`); Next.js: the live address 200 (curl -I), `check.mjs --base <live url>` exit 0, one
  test lead per form (`lead_email_check.py` on each saved lead, the lead-email standard's lines in checks.md), the
  footer badge and its link (curl and grep),
  `generate_lead` fires (the browser's dataLayer), PageSpeed Insights mobile and desktop (scores as measured); both:
  `_figma/`, private files and the long content pages not reachable (curl -I), `_figma/report.md` with DONE first,
  the progress page republished (its URL).
