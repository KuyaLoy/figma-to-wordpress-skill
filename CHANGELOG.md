# Changelog

Every change to the skill, newest first. Versions follow [Semantic Versioning](https://semver.org); the format
follows [Keep a Changelog](https://keepachangelog.com).

## [Unreleased]

## [0.19.0] - 2026-12-29

### Added
- Lean rules (the shared block), rule 10 "Solid from the start": before the first edit, search every place and wording
  the change touches; finish one part at 390, 768, 1024 and 1440; click and Tab through it like a visitor; an apply
  script runs twice and its undo works, then live files match the local ones. The final QA only confirms.
- `references/phase-steps.md` > The section loop: `check.mjs --sweep 768,1024` while building; QA keeps its three widths.

### Changed
- `SKILL.md`: a shorter description, intro and kit table.

## [0.18.4] - 2026-12-29

SEO is right from the first template: the `seo-ready` skill.

### Changed
- `SKILL.md`, phase 4: `seo-ready` (github.com/KuyaLoy/seo-ready-skill) runs on the first page of each template and once
  before go-live, in place of the SEO checks it covers. Not installed: this phase's own checks, as before.

## [0.18.3] - 2026-12-28

SKILLS-RELEASE-59 (item 60): the clear comes with an answer the lead gives anyway.

### Changed
- `SKILL.md` > Lean rules (the shared block): rule 8 offers the clear from 240k with the lead's next answer, 320k stays
  firm; doubled words cut, so the block is shorter.

## [0.18.2] - 2026-12-22

SKILLS-FIX-57 (item 57): the agency badge stands alone.

### Changed
- `references/nextjs.md` > Agency badge: no "Website by", "Site by", "Powered by" or "Built by" text beside the badge; a
  design that has such text loses it, named in the plan. WordPress builds follow the kit's own rule
  (convert-to-wordpress 0.26.2, `references/build.md` > The badge stands alone).

## [0.18.1] - 2026-12-20

SKILLS-RELEASE-53 (finding 10, later part): one shared source for the QA texts copied across convert-to-wordpress,
figma-to-wordpress and landing-page.

### Changed
- **Three shared QA blocks**, word for word in all three skills between `<!-- qa-<name>:start ... -->` and
  `<!-- qa-<name>:end -->` markers, each pinned by its sha256 in the tests (like the lean rules block): `qa-scope`
  (the QA scope bullets), `qa-loop` (one reader pass, then scripts; QA in the background) and `qa-widths` (three
  widths, the DOM run's candidates, the tap-target rule, one screenshot per page per width, re-checks). A change to
  one copy fails its tests until all three change. Each skill's own lines (commands, paths, cross-references) stay
  outside the blocks.
- `references/qa.md`: the three blocks; the QA scope list gains the Paperwork line the other two skills had; the
  `finding fix` / `finding decide` commands follow the qa-loop block; two duplicate lines cut (qa.md cap 23,900).

## [0.18.0] - 2026-12-20

SKILLS-RELEASE-50 (item 50): location / suburb pages at scale.

### Added
- references/wordpress.md: a design with location or suburb pages uses the kit's new feature (convert-to-wordpress
  0.26.0, `references/build.md` > Location pages): site.json `"location_pages"`, one Default text from the Figma
  location page with {location}, the suburbs from a CSV; never a Page per suburb.
- tests/caps.py: wordpress.md cap 13,800 for the new pointer.

## [0.17.0] - 2026-12-19

SKILLS-RELEASE-52 (item 52): room for complex tasks.

### Changed
- Lean rule 8 (the same block in zoho-command-center 3.11.0, convert-to-wordpress, figma-to-wordpress and
  landing-page; sha256 75462f20...): the window is 400k, the max and the default; heads-up at 60% (240k); past
  80% (320k), checkpoint and clear at the next safe point (60% and 80% of a smaller window). Subagents keep the
  250k cap.
- The context lines follow (240k heads-up, 320k checkpoint and continue line): SKILL.md and
  references/progress.md > Context and checkpoints.

### Tests
- The lean block's pinned hash and the shared context text now pin 240k/320k (they fail on the
  old block).

## [0.16.0] - 2026-12-18

Lean rules, shared texts and the size switch, as in landing-page 0.11.0 and convert-to-wordpress.

### Added

- WordPress fast path: the checks against a source site (parity, page-states, seo) go in site.json `qa_fast_skip`
  with their reason; qa-fast prints SKIP for them (convert-to-wordpress 0.24.0).
- The lean rules block (SKILL.md, before the always-rules), the same 9 rules as the other build skills; a test pins
  its hash.
- **The size switch** (SKILL.md > Size switch, `references/phase-steps.md` > The size switch, `references/qa.md`
  section 14): a small site (15 templates or hand-built pages or fewer, generated pages counting as one template
  plus data, no shop, no member login, one language) takes the fast path: up to 4 builders in parallel, one owner
  per file (layout, pages, forms, SEO), each running the section checks on its own work; one integration gate in
  place of the phase readers (WordPress: the kit's `qa-fast.py` into checks.md, all PASS closing P1 to P4;
  Next.js: this skill's checks); one fresh reader at the end and one fix pass. Bigger sites keep the full path.
  `Path: fast|full` is a plan line (`references/start.md`).

### Changed
- The reader rule: one reader pass; a second only for a blocker or major, on those items only (was pass 1, a pass
  2 for its fixes, a pass 3 for client-facing errors). Fixes are re-checked by the scripts.
- QA scope = the task's change: unrelated minor findings are not reported (no "Findings (not touched)" list, no
  "Seen after pass 1" list); a serious or major one is one line. The shared scope line, connected-work end and
  readers' lock now read word for word as in landing-page 0.11.0.
- Context watch: a heads-up at 150k, a checkpoint and clear at the next safe point past 200k (was 60% / 80%).
- Rule 1: one chat leads the site (builders by size); rule 11: RUNNING only while the chat's own subagent works,
  never a shell job; rule 9: the go-live keeps its own go.
- SKILL.md trimmed to stay under 17,650 bytes with the block in: rules 11 to 13, Start, Project files and Done
  means shortened; stop destinations moved to `references/progress.md` > Publishing.

## [0.15.0] - 2026-12-18

Release 9 (SKILLS-RELEASE-9-1218): convert-to-wordpress 0.23.0's mega menu options page, best-original images and
hidden login with Wordfence last, each pointed to by name, never copied.

- **Mega menu, images, login page (items 45-47):** `references/wordpress.md` Phase 2 points to the kit's
  `references/build.md` > Mega menu, > Media (Figma's 2x PNG or JPG export as the original, never a compressed WebP,
  the sharpness list) and > The login page.
- **Go-live (item 47):** `references/wordpress.md` > Live and `references/live.md`: the hidden login (WPS Hide Login,
  live only), Duplicator deleted before the report, Wordfence the very last step with nova-ready, live-qa and
  `plugin-check.py --done` again.
- Size caps: wordpress.md 13,700, live.md 3,700 (tests/caps.py).

## [0.14.0] - 2026-12-18

Release 8B (SKILLS-RELEASE-8B-1218): convert-to-wordpress 0.22.0's go-live finish, comments off, lead-email
standard and live-edit rules, and the three code rules, each pointed to by name, never copied; SKILL.md trimmed.

- **Go-live finish (item 33):** the WordPress launch ends with the kit's `references/launch.md` > Go-live finish:
  updates first (versions in the report), Converter for Media run, LiteSpeed Cache on its Essentials preset,
  comments off, and Duplicator deleted as the last go-live step once live QA is at 0 (no extra ask), before the
  report (`plugin-check.py --done`); extra cache options only on request, each followed by a parity check.
  `references/live.md` names the five parts; `references/wordpress.md` > Live,
  `references/phase-steps.md` > What each phase must prove and SKILL.md (Live row, Done means) use the new order.
- **Comments off (item 44):** `references/wordpress.md` > Phase 4 points to the kit's `references/build.md` >
  Comments off (off unless the brief says the blog needs them, site.json `"comments"`); the plan decides it with
  the other rules (`references/start.md` > All rules at the plan).
- **The lead-email standard (item 37):** every lead form's lines of the kit's `references/forms-email.md` > The
  lead-email standard: pass/fail lines go in checks.md (`references/qa-reader.md` > Forms and email,
  `references/nextjs.md` > Phase 3 and Live, `references/live.md` > Live QA); proof: WordPress the kit's
  `forms-check.py` and `lead_email_check.py`; Next.js the starter's `lead-test.mjs` and `lead_email_check.py` on a
  saved live test lead. The copied lead-email details left those files.
- **Edits on live (item 38):** `references/wordpress.md` > Live points to the kit's `references/launch.md` >
  Changes on live after launch (exact-copy backups, never File Manager's editor; no Preview Changes on a big-ACF
  live page before `max_input_vars` covers its inputs) and zoho-command-center's `references/safety.md` > Live
  WordPress edits.
- **DRY, KISS, SOLID's S (item 31):** SKILL.md rule 13 mirrors the kit's five code rules in order (its
  `references/build.md` > Code quality): Tokens gains DRY (a block over about 10 lines is never copied, a smaller one
  shared on the third copy), Ship only what is used gains KISS, Size limits gains one job per function or component
  (O, L, I and D only in plugin or PHP class code); pointer to zoho-command-center's `references/code-quality.md` >
  DRY, KISS and SOLID (S). `references/qa.md` section 7 and `references/qa-reader.md` > Code check them
  (zoho's `scripts/dup_check.py` when installed, else the reader).
- **SKILL.md trimmed** from 18,582 to 17,650 bytes after the additions, same rules (each cut sentence points to
  where its rule lives); `tests/caps.py` SKILL_CAP lowered to 17,830, qa-reader.md's cap raised to 8,540.
- **Tests:** `tests/test_release_0140.py` (12 tests, all failing on 0.13.0): the pointers, the five parts, the
  Duplicator order, the checker per target, the three code rules, the trim.

## [0.13.0] - 2026-12-14

Release 7 (SKILLS-RELEASE-7-1214): connected work, the context watch inside long steps, and the original's look
in numbers (SKILLS-REVIEW-1212 findings 20 and 21).

- **Connected work (shared rule):** work connected to the task that we can do ourselves (no client, SEO team or
  CXM) is done inside the task: at the plan under its own "Connected work" heading (`references/start.md`, SKILL.md
  Start step 5), after the go when small and reversible as "Connected fixes" in notes.md and the report
  (`references/live.md` > The report), else a re-plan. Not connected stays "Findings (not touched)". QA readers keep
  their scope lock; the task tab may take a small, reversible connected item from a reader's list into its fix pass
  (`references/qa.md` section 13, `references/qa-reader.md`).
- **Context watch inside long steps (shared rule):** the context % is read also after each helper or subagent
  returns and about every 10 tool calls inside one long step; at 80% the stop comes at the next safe point, even
  mid-step (SKILL.md rule 12, `references/progress.md` > Context and checkpoints).
- **scripts/baseline.mjs (F20, new):** measures the original page per `data-section` at 1440 and the phone and
  writes its numbers as spec lines check.mjs reads (`box@W`; `el@W` for headings, buttons, each other text style
  and images) to `_figma/baseline/`; `--renders` also saves renders for the 2% pixel diff. landing-page's
  baseline.mjs with spec lines added. `references/qa.md` section 12: whether a page matches the design or the
  original is check.mjs's numbers, no longer a screenshot by eye. Tests: `tests/fixture.test.mjs` (the fixture's
  own numbers pass, a changed heading fails with both values, exit 1 and 2), `tests/check.test.mjs` (its lines read
  back through parseSpec and pass).
- **Tap targets (one rule):** under 24x24 px is a hard fail (WCAG 2.2 AA, what responsive.mjs and check.mjs test);
  under 44 px is a look note only, never a fail (`references/qa.md` section 12).
- **Description (F21):** a short "Not for:" (a one-page landing page: landing-page; a built site moving to
  WordPress: convert-to-wordpress).
- **Tests:** shared blocks for the connected-work rule, the readers' scope lock and the context watch; size caps
  raised by the added text (`tests/caps.py`).

## [0.12.0] - 2026-12-12

The review release (SKILLS-REVIEW-1212 findings 2-4, 6-10, 15): scripts that no longer give false findings, one
responsive script, a lighter QA read, tests that check behaviour. No file renamed; every moved heading keeps a
"Moved to" pointer.

- **check.mjs (F3):** a `srcset` or `<picture>` image is measured by the candidate the browser picked (the largest
  when it can't tell), so it is no longer "soft at DPR 2"; a section with neither a spec nor a render, a spec without
  `box@W` or `el@W` lines, a missing render in a pixel-perfect build and a progress.json section with no
  `data-section` are issues with their reason (were skipped silently); `--section` counts overflow, clipped text,
  images and console errors only inside the section (the rest is one "outside section" info line). Playwright comes
  from the project, then from `npm root -g`; exit 2 prints a FIX line. New option `--responsive`.
- **scripts/responsive.mjs (F4, new):** overflow with the selectors past the edge, clipped text, text over an image
  under 4.5:1 (or "not measured"), tap targets under 24x24 px, per route and width; one FAIL line each, full JSON in
  `<out>/responsive.json`; exit 0/1/2. It replaces the pasted responsive snippet in `references/qa.md` section 12 (a
  pointer line stays). convert-to-wordpress carries a byte-identical copy; landing-page runs this one.
- **oneoff.py (F3):** exit 1 while it has hits (was always 0); the node-ID search hits Figma ids ("node 12:345",
  "node-id=12-345", "I12:345;67:89", a bare id in a comment), never times, ratios, IPs or ports.
- **UTF-8 output (F3):** `progress.py` and `oneoff.py` print UTF-8 on a Windows pipe (cp1252 crashed on ✓ ▶ →).
- **QA read (F2, F6):** `references/qa.md` is the builder's part; the reader's brief and checklists moved to the new
  `references/qa-reader.md` (sections 6 and 8 keep "Moved to" pointers), with the shared scope-of-findings line. The
  leads-portal text moved to the new `references/leads-portal.md`, behind one "only if the settings name a Leads
  portal" pointer.
- **Plan rules (F9):** rule lists (banned words, compliance phrases, PII patterns) become one grep check at the plan;
  the attribution and PII cleaner comes from the landing-page starter (`references/start.md`).
- **One value per rule (F7):** context 60/80 and the build continues in the same tab; a running task keeps its rules
  after a skill update; a cheaper model only for the read-only reader, never for an L task; QA budget about 15/40/80
  tool calls (S/M/L); the Command Center task tab posts Zoho comments, status changes and client emails on the
  lead's OK on a draft (was "never posts in Zoho"); one size limit, 300 lines, as the kit's self-check.
- **Next.js forms (F10):** phase 3 copies the landing-page starter's lead route, form, mail, thank-you page and lead
  test; the thank-you path is the starter's `/thankyou/` (was `/thank-you`).
- **Figma MCP (F15):** `get_design_context` with `excludeScreenshot: true`; one `get_screenshot` only where the look
  check needs it.
- **Tests (F8):** sentence locks replaced by behaviour tests: size caps (`tests/caps.py`), every "`file` > Heading"
  pointer resolves (`tests/pointers.py`), shared blocks identical, no old conflicting value, a cp1252 run of every
  Python script (`tests/test_encoding.py`), check.mjs and responsive.mjs on a local fixture page with planted faults
  (`tests/fixture.test.mjs`), the Next.js starter files exist (`tests/test_nextjs_starter.py`). The
  `tests/changed_0xx.py` files and the wording tests are dropped (history stays in git).

## [0.11.0] - 2026-12-12

The lean release: slim text, stay inside the task, right the first time. Documentation and tests only; no script
changed, no file renamed, no command or option removed.

- **Slimmer skill text (item 18):** the dated history tags and origin stories ("Learned 18 Nov 2026", "(0.10.0, the
  lead, 12 Dec 2026: ...)", "moved word for word in 0.5.0") left SKILL.md and the references; each is kept word for
  word under "Rule history (moved from the skill text in 0.11.0)" at the end of this file. Start step 2 points at
  rule 2 instead of saying it again. SKILL.md 18,189 -> 17,918 bytes; one byte cap for every size test
  (`tests/changed_0110.py` `SKILL_CAP = 18100`, was 18,205 to 19,000).
- **Stay inside the task (item 21):** "Findings (not touched)" holds only what was seen while doing the task, never
  searched for. The read-only reader reports nothing outside its locked scope except at most 3 one-line items it
  happened to see, never into a fix pass (`references/qa.md` sections 6 and 13). Recommended additions at the plan:
  one line from what the task already knows, never a review of the five areas (SKILL.md > Start, `references/start.md`);
  form attribution stays built in by default.
- **Right the first time (item 22):** the section loop logs every deliberate difference from Figma or the task as a
  decision when it is made, so QA does not flag it, and runs the phase's `Pass|Fail` lines when a page is built, a
  failing line fixed on the spot (`references/phase-steps.md` > The section loop, steps 3 and 5). A content task may
  prove its text with the zoho-command-center skill's shared `scripts/doc_check.py`, in any AI tool
  (`references/qa.md` section 12).
- Tests: `tests/test_lean_release.py` (every edited rule's operative words, no dated tag left, every moved tag in
  Rule history, the items 21 and 22 lines); `tests/changed_0110.py` lists the changed text for the older "nothing
  lost" tests.

## [0.10.0] - 2026-12-12

Faster QA without lowering quality (the lead, 11 and 12 Dec 2026; convert-to-wordpress 0.18.0 has the same rules).
On real tasks the read-only reader re-ran every check the build had already proved, a page on an existing template got
the full three-width sweep, decisions already logged came back as findings, and one task ran about nine QA passes
because each pass searched wider. Documentation and tests only; no script changed.

### Item 17: faster QA

- **Proves, not repeats** (`references/qa.md` section 6): the reader first proves the evidence it is given is real
  (the check's JSON, the code gates and self-check output, the phase's `Pass|Fail` lines: the output exists and says
  what is claimed). Weak evidence: no output, a check that cannot fail, output that does not match. It re-runs only
  the risky items (forms, payments, tracking, SEO tags, live status), weak lines, the visual check and speed, plus one
  or two strong lines as a sample; a sample that does not reproduce is a finding, and then it re-runs everything.
- **QA sized to the task** (section 12 and the reader's brief): the full run (section 10 step 2) stays the one full
  sweep at 1440, 768 and the phone. A change after launch that is a page or content on an existing template: 1440 and
  the phone only, about 15 tool calls. A layout, template, CSS, header or footer change: 768 too.
- **Decisions for the lead:** `decided` findings and plan or log decisions logged before the pass started, and
  wording, tone or judgment items that break no rule, check or source line, are one line each for the lead, never
  findings. Still a finding: a decision that breaks a hard rule, security, a form or the page; one logged after the
  pass started; Figma or task text not copied 1:1 with no logged decision.
- **QA in the background:** while the reader runs, the chat drafts its stop report; nothing is shown as done before
  the loop ends.
- **Pass 2 re-checks only pass 1's findings** and what their fixes touched; anything new goes on one "Seen after
  pass 1" list for the lead (something serious named first), never a new finding or pass.
- **Pass 1, then only what needs it (at most 3)** (section 10, sections 9 and 13, `references/phase-steps.md`, the
  SKILL.md phase table and QA paragraph): pass 1, the full run, always; 0 is QA 0, with no pass 2. Otherwise one fix
  pass and one re-check. Re-check 0: QA 0. Real errors
  that would reach the client left (wrong text, a broken link, a form, the layout): fixed, and pass 3 re-checks only
  those; never for wording or judgment items. Then what is left goes to the lead in one list, each with the proposed
  fix; the lead's word decides (`finding fix` after the chat's own check, no further reader; or `finding decide`).
  Every pass after pass 1 reads only what it re-checks.
- **Not checked:** the reader's reply and the report's "not verified" line (`references/live.md` > The report) name
  any assumption the result rests on; no list of the files read.
- `references/qa.md` section 9 adds **Decided by the lead**: an item left after the last pass that the lead accepts
  is decided with `--why "the lead accepted: ..."`, next to the two existing ways; the **Decided** bullet drops
  "only", so the three ways agree.
- **Every tool** (`references/other-tools.md` > Any other tool): an agent with no line of its own (e.g. Muse Code)
  runs the read-only check as a read-only subagent if it has one, else a new chat with the same brief; the rules stay
  in `references/qa.md`, tool-neutral.
- SKILL.md stays under its size cap (the QA paragraph is a little shorter).
- Tests: `tests/changed_0100.py` lists the changed text for the older "nothing lost" tests; `test_faster_qa_0100.py`.

## [0.9.0] - 2026-12-11

Global values and the Nova line at a WordPress go-live (convert-to-wordpress 0.17.0, landing-page 0.5.0).

### Changed

- `references/wordpress.md`: global values come from the convert-to-wordpress kit (Theme Settings > Global values);
  content and Yoast text use `{phone}`, never the typed value; the theme's AGENTS.md lists them.
- `references/nextjs.md`: global values are the landing starter's `values` in `site.ts` and `applyTokens()`.
- `references/live.md`: a WordPress go-live runs convert-to-wordpress's `scripts/report/nova-ready.py` on the live
  URL and the report says "Nova: <lead> connects and confirms."; the skill never installs Nova or says it is
  connected (only the lead can tell).
- Tests: `tests/changed_090.py` lists the three new bullets; the version is pinned in `test_global_values_090.py`.

## [0.8.0] - 2026-12-11

The company's new attribution standard (convert-to-wordpress 0.16.0, landing-page 0.4.0). The lead email now opens
with the intent score and shows where the lead came from and what the visitor did, in place of the eleven-row table.
`references/nextjs.md` held a prose copy of the old standard, which would drift: it now points at the rules in
convert-to-wordpress and the code in the landing-page skill's Next.js starter.

### Changed

- `references/nextjs.md` > Phase 3: the "Where the lead came from" copy is replaced by pointers: the rules
  (convert-to-wordpress `references/forms-email.md` > Where the lead came from, 0.16.0 or later), the starter files
  copied as they are (`attribution.ts`, `attribution-fields.ts`, `attribution-server.ts`, `lead-email.ts`,
  `Attribution.tsx`, `ThankYouEvent.tsx`, the `site.ts` exports), the lead email in one line, the auto-reply's value
  blocks, and the upgrade path for a site on the 11-field block (landing-page `references/nextjs.md`). The leads
  portal payload sends the lead record; the live test lead uses the new proof.
- `references/wordpress.md`: form attribution is the kit's rule as it is from 0.16.0 (intent line, journey,
  auto-reply value blocks from Theme Settings > Auto-reply), with the kit's upgrade section for older sites.
- Proof lines in `references/phase-steps.md`, `qa.md` and `live.md`: a test lead from
  `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google Ads)", the intent line
  and both sections; a plain visit shows "Direct"; both emails end with the linked badge; the auto-reply shows its
  value blocks only when set.
- SKILL.md > Every site: every lead email has the intent line and both attribution sections (convert-to-wordpress
  0.16.0 or later).
- Tests: `tests/test_attribution_080.py` pins the pointers, the proof wording, that the old standard's wording is
  gone and the version; `test_attribution_041.py` keeps only its badge and kit pins; `tests/changed_080.py` lists the
  changed text for the older "nothing lost" tests; the version pin moves from `test_qa_070.py` to the 0.8.0 test.

## [0.7.0] - 2026-12-11

Faster QA, same quality. Responsive checks took screenshots and pixel diffs per section, per width and per pass
(image work multiplied), and QA passes could wander outside the task; both made QA run long.

### Changed

- Responsive QA uses three widths: 1440 (desktop), 768 (tablet) and the phone (the design's mobile frame, usually
  375, else 390); no other breakpoint sweep. Per page and width: one DOM run to `_figma/logs/` (check.mjs's page
  rows plus a short script for text size, tap targets, stretched images and anything past the edge), then one
  scaled-down screenshot read once: does it look right, and at 1440 and the phone does it look like the design
  (same sections, order, content, colours, fonts, spacing close). Re-check passes look again only at changed pages
  (`references/qa.md` section 12, with the script).
- No pixel diff by default: Figma renders are saved and the pixel diff runs only when the brief or the lead says
  pixel-perfect. check.mjs's numbers (boxes, type, colour, images, states) stay the 1:1 evidence at 1440 and the
  phone.
- `scripts/check.mjs`: the default `--sweep` is 768 (was 320, 768, 1024, 1280, 1920); the designed widths stay
  1440 and 375 (the design's frames).
- SKILL.md: the check.mjs row, rule 3 (pixel diff only when pixel-perfect; 768 holds) and rule 10 (QA's scaled shot
  per page and width); the QA section points at the scope and the widths; shorter wording in "In other tools", so
  SKILL.md does not grow.
- `references/qa.md` sections 1, 3, 4, 5, 6, 8 and 10, `figma.md`, `phase-steps.md`, `wordpress.md`, `nextjs.md`
  and the README match.
- The older "nothing lost" tests read the wording changes from `tests/changed_070.py`; the 0.6.0 test compares the
  references with the 0.7.0 changes applied; the section 11 test finds it by name; the version pin moves to the
  0.7.0 test.

### Added

- `references/qa.md` section 13, QA scope fixed before pass 1: the pages, sections or files the task changed or
  named, plus the shared parts they touch (a full build: its pages). Anything outside it goes under "Findings (not
  touched)", never into a fix pass or an option that grows the task; no "A or B" option that adds scope; a fix pass
  adds no pages. The read-only reader's brief names the scope.
- `references/start.md`: two plan lines, `Design skill: none (1:1 guard: the design is the spec)` and `QA scope:`.
- `tests/test_qa_070.py`: three widths, no sweep, the check.mjs defaults, no pixel diff by default, the scope lock,
  the design skill line, SKILL.md no larger than 0.6.2, the version.
- `tests/changed_070.py`: the 0.7.0 wording changes, applied after 0.6.0's to 0.6.2's.

## [0.6.2] - 2026-12-03

hallmark under the 1:1 guard. hallmark (a design skill for new pages) triggers on "build or design something new",
so in a Figma build it could restyle the design the build must copy, like impeccable and unslop-anything.

### Changed

- SKILL.md rule 14: a 1:1 build never loads or follows impeccable, unslop-anything or hallmark.
- SKILL.md stays under the last release's size: "(the time from the clock)" is now "(clock time)".
- `tests/test_guard_061.py`: rule 14 word for word with hallmark; the version pin moves to the 0.6.2 test.
- The older "nothing lost" tests read the wording changes from `tests/changed_062.py`.

### Added

- `tests/test_guard_062.py`: hallmark in rule 14, SKILL.md no larger than 0.6.1, the version.
- `tests/changed_062.py`: the 0.6.2 wording changes, applied after 0.6.0's and 0.6.1's.

## [0.6.1] - 2026-12-03

The 1:1 guard. The design and anti-slop helper skills (impeccable, unslop-anything) trigger on "landing page",
"audit" and "polish", so in a Figma build they could restyle the design the build must copy.

### Added

- SKILL.md rule 14: a 1:1 build never loads or follows impeccable or unslop-anything; the source design is the spec.
  security-and-hardening is welcome for forms and uploads; vercel-react-best-practices where the type is Next.js.
- `tests/test_guard_061.py`: rule 14 word for word, last in the rules, SKILL.md no larger than 0.6.0, the version.
- `tests/changed_061.py`: the 0.6.1 wording changes, which the older "nothing lost" tests apply after 0.6.0's.

### Changed

- SKILL.md stays under 0.6.0's size: rule 13's learned note is shorter, its kit-files bullet drops "0.9.12 or later",
  and the task-tab pointer drops "(handoff.md says `Mode: Command Center`)" (rule 11 already says it).
- `tests/test_lean_cc_060.py`, `test_lean_output_050.py`, `test_slim_030.py`, `test_token_diet_040.py`: use
  `changed_061.py` (0.6.0 and 0.6.1 changes) and expect 14 rules.

## [0.6.0] - 2026-11-30

The Lean Command Center match (zoho-command-center 3.0.0's task tab, the same wording as convert-to-wordpress
0.14.0): a figma build inside a task tab follows the same context and stop rules. No phase, check or heading removed.

### Changed

- SKILL.md rule 12 Context watch: one heads-up line at 60%; at 80% (70% after a jump of 10% in one turn) stop at the
  next safe point, a page or phase end when possible, write `_figma/checkpoint.md`, report CHECKPOINT and give the
  exact continue line; never past 85%. The same in every project (was 50% and 75%). Detail in the new section below.
- SKILL.md rule 11 Never stop silently: in a Lean Command Center project (`Mode: Command Center`) the stop report also
  goes under `## Stops` in the task's notes.md and on its `board.md` row, no parent message; Classic
  (`Mode: Command Center (classic)`) or a parent session still gets it upward. The RUNNING line and the title prefixes
  unchanged (the rule rewrapped).
- SKILL.md, the line after the rules: this chat is the task tab and zoho-command-center's Worker rules apply; Lean: it
  posts the Zoho comment and status after the developer's OK, Command Center is the front desk; Classic: no Zoho
  posts. SKILL.md 18,217 B (was 18,218).

### Added

- `references/progress.md` > Context and checkpoints (SKILL.md rule 12): the thresholds, the safe point, fast growth,
  no meter, what the checkpoint holds (also `tasks/<ID>/checkpoint.md`, notes.md and the board row in a Command
  Center project) and the exact continue lines (Command Center, with the Codex and Antigravity prefixes; no Command
  Center).
- `tests/test_lean_cc_060.py`; `tests/changed_060.py` holds the 0.5.0 text changed on purpose, which the older
  "nothing lost" tests (0.3.0, 0.4.0, 0.5.0) apply before comparing.

## [0.5.0] - 2026-11-27

Lean tool output: long command output goes to a log, the chat gets the result line and the failures (the same idea
as convert-to-wordpress 0.13.0 rule 18). No rule, phase or check removed.

### Added

- SKILL.md > Long output (always), after the rules: output over about 50 lines goes to `_figma/logs/<step>.log`; the
  chat and every report get the command, its result line, the failures and the log path, as `check.mjs` does with
  `_figma/qa/`. Rules 1 to 13, the phase table and "Done means" unchanged.
- `references/qa.md` section 11 "Long output to a log (every command)": which commands log, the bash and Windows
  PowerShell 5.1 forms (`Out-File -Encoding utf8`), a WordPress build may use the kit's `_plan/logs/` instead, what
  the chat and reports quote, the compact flags (npm, Playwright `--reporter=line`, Prettier `--log-level warn`,
  PHPCS `-q --report=summary`, composer, `git status --porcelain`, Lighthouse JSON to a log), logs private (inside
  `_figma/`) and never holding a secret. The section index line names section 11.
- `references/other-tools.md`: the "In other tools" bullets, moved word for word from SKILL.md (which keeps the
  section, its intro and a pointer, and lists the file in the kit table). SKILL.md 18,218 B (was 18,579).
- `tests/test_lean_output_050.py`; `tests/test_token_diet_040.py` lists the 0.3.2 reference lines changed on
  purpose (CHANGED_REFS_050).

### Changed

- `references/qa.md` section 1: the check's install with `--no-audit --no-fund --loglevel=error`; section 7: PHPCS
  runs `vendor/bin/phpcs -q --report=summary`, the full report to `_figma/logs/phpcs.log` only when it finds
  something.
- `references/nextjs.md` > Speed: `npm run build > _figma/logs/build.log 2>&1`, the chat gets the result line and
  any warning.
- `references/phase-steps.md` > What each phase must prove, 1 Setup: `npm run build` OK as its result line, the log
  in `_figma/logs/build.log`.

## [0.4.1] - 2026-11-27

The company attribution standard and the agency badge from convert-to-wordpress 0.12.0, for both targets.

### Added

- SKILL.md > Every site, whatever the design shows: the footer and both emails (lead email and auto-reply) carry
  the agency badge with its link, dynamic, hidden only on the client's recorded request; every lead email has the
  eleven labelled attribution fields. Rules 1 to 13, the phase table and "Done means" unchanged.
- WordPress (`references/wordpress.md`): pointers, nothing copied, to the kit's `references/build.md` > Agency
  badge (phase 2: the footer's bottom bar, even when Figma has none; a known diff in the footer's pixel check),
  `references/forms-email.md` > Where the lead came from (the eleven fields in the Lead Attribution table, CFDB7
  and the app the profile's connector plugin feeds), > Form layout and > The auto-reply and the agency badge (its
  self-check class `branding` and `live-qa.py` check 11).
- Next.js (`references/nextjs.md`): the footer badge from `agencyBadge` in `src/content/site.ts` (image, link,
  alt; `hide` only with the client's recorded request); the lead email and the auto-reply in one branded template,
  both ending with the badge (PNG at 2x); no CRM or app connection for Next.js builds yet.
- `tests/test_attribution_041.py`.

### Changed

- Next.js form attribution follows the company standard: the eleven labels in order, `utm_id`, `gad_campaignid`
  and their first-visit fields, landing pages with their query (no value holding an "@"), the new caps, the two
  dates in the site's time zone, and the lead email's Lead Attribution table (was the 0.9.10 Lead source table).
- The phase proof (`references/phase-steps.md`), the QA checklists (`references/qa.md`) and live QA
  (`references/live.md`): a post from `?gad_campaignid=123&gclid=TEST&utm_source=google` shows the eleven rows in
  order, a plain post "Direct" and "none" rows, and the badge in the footer and both emails.
- `tests/test_token_diet_040.py`: the 0.3.2 lines changed on purpose in 0.4.1 are listed.

## [0.4.0] - 2026-11-27

Fewer tokens per build, with every rule, phase, test and QA step kept, as in convert-to-wordpress 0.11.0. Rules 1
to 13, the phase table and "Done means" are word for word as before.

### Added

- **What each phase must prove** (`references/phase-steps.md`): the plan, each phase, the fix loop and live as
  objective items, each naming the tool that gives its evidence (`progress.py status`, `check.mjs` rows, curl -I,
  the mail capture, the dataLayer, PageSpeed Insights). At the plan gate and every phase close the stop report
  carries each item as `Pass|Fail | item | evidence`; an item without evidence is Fail. On WordPress, items that
  convert-to-wordpress already proves point to its SKILL.md > What each phase must prove (0.11.0 or later),
  never copied.
- `references/start.md`: Start steps 3 to 5 (intake, inventory, plan) in full, moved word for word from SKILL.md,
  which keeps a one-line summary of each and the pointer. Read once, at the start.
- `tests/test_token_diet_040.py`: no self-check lines, the Pass|Fail items with their evidence, the fresh reader,
  the self-check named not restated, the start steps moved word for word, and nothing lost since 0.3.2 (every line
  and heading of SKILL.md and the references, rules, the phase table and "Done means" word for word).

### Changed

- **The read-only QA check** is a reader that never saw the build: a subagent run in the background, else a new
  chat with the same brief; the chat that built it never stands in (SKILL.md > QA, `references/qa.md` section 6,
  `references/phase-steps.md` > QA).
- **The self-check is named, not restated:** `references/qa.md` section 7's four grep lines become one line
  pointing to `scripts/oneoff.py`, whose header now lists its searches; `tests/test_oneoff.py` still runs the four
  grep lines against it.
- SKILL.md 19,962 -> 18,209 bytes (room under the 20,000 limit); `tests/test_slim_030.py` lists the lines changed
  on purpose.

### Removed

- The "check your own work" framing (it makes the agent over-check, at more tokens and no better result): SKILL.md
  > The section loop and `references/phase-steps.md` step 4 now just run `check.mjs` until it passes. The real
  checks stay: `check.mjs`, the code gates, QA and the tests.

## [0.3.2] - 2026-11-27

### Changed

- **The leads portal is optional, none by default,** as in convert-to-wordpress 0.10.2 (its
  `references/forms-email.md` > The leads portal; nothing copied): built, set up and checked only when the profile
  names one. Without one, leads go by email (with the Lead source table) and, on WordPress, Contact Form CFDB7 on
  live, with no blocker and no portal step. SKILL.md (plan, phase 3, Live, Done means), `references/live.md`,
  `references/wordpress.md`, `references/nextjs.md` and `references/qa.md` say so.
- `tests/test_slim_030.py` lists the SKILL.md lines 0.3.2 changed on purpose.

## [0.3.1] - 2026-11-25

### Changed

- **WordPress** (`references/wordpress.md` > Phase 3): where leads are stored points to convert-to-wordpress's
  rule 17 (Leads: CFDB7 only) and its `references/forms-email.md` > Where leads are stored: CFDB7 only (0.10.1 or
  later), and to its self-check's `lead-storage` finding; nothing copied.
- **Next.js** (`references/nextjs.md` > Phase 3): one line, leads go only to the email and the leads portal, never
  to a database of the build's own.

## [0.3.0] - 2026-11-25

A slimmer SKILL.md: less to load in every chat, every rule kept.

### Changed

- **SKILL.md** about 4,950 tokens, 19,800 characters (was about 5,600): the section loop's five steps and the QA steps moved,
  word for word, to the new `references/phase-steps.md`; SKILL.md keeps the rules word for word, the phase table,
  the statuses and a short summary of each loop with an "open when" pointer.
- **`references/wordpress.md`:** setup and launch point to convert-to-wordpress's `references/phase-steps.md` >
  P1 Setup and > P6 Launch (0.10.0 or later) instead of its SKILL.md.

### Added

- `tests/test_slim_030.py`: nothing lost from the 0.2.15 SKILL.md (every heading and line is still in SKILL.md or
  a reference), the rules unchanged, the pointers resolve, SKILL.md under 20,000 characters and 250 lines.

## [0.2.15] - 2026-11-25

### Changed

- **SKILL.md > In other tools:** browser steps in Antigravity drive the lead's Chrome through the chrome-devtools
  MCP, as convert-to-wordpress's `references/agents.md` > Per tool says (0.9.16 or later, with its tab rules); the
  built-in browser pane only as a fallback.
- **`references/wordpress.md` > Live:** the package step points to convert-to-wordpress 0.9.13 or later, whose
  filters and package check already leave out `_figma/`; the step that added it by hand is gone.

## [0.2.14] - 2026-11-24

Runs the same in Codex, Antigravity and T3 Code as in Claude Code (a cross-tool audit). Claude's steps are unchanged.

### Added

- **SKILL.md > In other tools:** where a step names a Claude tool, convert-to-wordpress's `references/agents.md` >
  Per tool (0.9.14 or later), plus this skill's own: the Figma MCP server, asking, the read-only QA subagent
  (Codex `spawn_agent`, Antigravity `invoke_subagent`), the progress page as a local file, the context meter,
  `py -3` on Windows.
- **`progress.py render --refresh N --open`** (the same flags as convert-to-wordpress's `render.py`): the local
  page opens once and reloads itself every N seconds; the setting is kept in progress.json (`refresh`), so every
  later write keeps it. Tested.
- **`scripts/oneoff.py`:** the self-check searches in Python, for any shell (also .jsx and .tsx, `.next` skipped);
  a test proves the same hits as the grep lines in `references/qa.md`.
- **`references/figma.md` > In other tools:** connecting the Figma MCP server per tool; not connected is a blocker.

### Changed

- The description carries the trigger words people type ("build this Figma design", "Figma to WordPress",
  "Figma to Next.js"...).
- SKILL.md under 250 lines: the Live details and the report moved, word for word, to the new `references/live.md`
  (read at the go-live gate); rule 11's title states point to `references/progress.md` > Publishing.
- `references/qa.md`: which section to open when; the Figma render download also in PowerShell and Python; the
  read-only check per tool; the node-ID search also reads .jsx.
- `references/wordpress.md`: the kit's folder in other tools.

## [0.2.13] - 2026-11-24

WordPress builds point to convert-to-wordpress 0.9.12 (from a real build's retro). Next.js is unchanged apart
from one line.

### Changed

- **WordPress** (`references/wordpress.md`), pointing to the kit, never copying it:
  - The leads portal's address and password always in Theme Settings > Leads portal (administrators only, seeded
    empty, pasted on live; wp-config constants win when defined); live checks with `leads-check.py --site`.
  - Theme Settings tabs across the top (the kit's default) and the kit's Leads portal group kept.
  - Duplicator Pro installed in setup from the profile's `plugin_zips.duplicator_pro` when set.
  - The package leaves out the kit's private and agent files; `_figma/` is added to the filters by hand and must not
    be in the archive's listing; the package check is reported with its output (`package.py --check-zip`).
  - Staging after a Duplicator import: the kit's must-use environment file and `acf-json/.htaccess`; the
    environment and `live-qa.py --hidden` checked.
- **SKILL.md** rule 13: kit files copied with the prefix swap only (changes listed with why); a check is reported
  only with its output. Live: where the portal settings go per target.
- **Next.js** (`references/nextjs.md`): one line, the portal settings stay environment variables.

## [0.2.12] - 2026-11-23

The default plugin stack per environment, as convert-to-wordpress 0.9.11. Next.js is unchanged.

### Changed

- **WordPress** (`references/wordpress.md`): points to the kit's plugin list per environment (its
  `references/wordpress-essentials.md` > Plugins) instead of naming plugins here. Phase 1 installs only the local
  list: the profile's `"where": "live"` plugins and the live-only ones never go on local or staging. Live has
  exactly the kit's list, nothing else unless the task asks; staging the three core plugins (Redirection if needed).
- Every live redirect in the Redirection plugin; reCAPTCHA and the leads portal on every live form.
- Tracking: when the profile names a tracking plugin, it is the only way: no ACF tracking fields and no GTM in the
  theme. The kit's self-check runs with `--profile`, which flags both.
- Live QA runs the kit's `plugin-check.py --env live`; after live QA is at 0 and the report is done, Duplicator is
  deleted and `--done --files` confirms it. SKILL.md intake, phase table, Live and Done means say so.

## [0.2.11] - 2026-11-23

The lead email's "Lead source" table, as convert-to-wordpress 0.9.10 (the layout of an existing company build).

### Changed

- **Next.js** (`references/nextjs.md` phase 3): the lead email's "Where this lead came from" row becomes the Lead
  source table (HTML and plain text): a title row on the brand colour with the higher-contrast text (#28292D with
  white without one), "First visit", "Latest campaign visit" (only when it differs), "Form sent from"; each visit's
  source in words ("Google Ads click", "Google search", "Direct (typed in, bookmark or no source)"...), then
  Campaign, Keyword, Ad, the click ids, From, Landing page, "When: ... UTC"; "Not recorded" without page-script
  data. The browser keeps the first visit and the latest campaign visit.
- New fields, as the kit: `first_term`, `first_content`, `first_gclid`, `first_gbraid`, `first_wbraid`,
  `first_fbclid`, `first_msclkid` (200) and `last_seen`; `first_seen` and `last_seen` are "YYYY-MM-DD HH:MM" UTC
  (16). `sendLead()` sends them under the same names.
- **WordPress** (`references/wordpress.md`): points to the kit's 0.9.10 rule (the Lead source table, its title row
  in `KITWP_BRAND_COLOUR`) and its must-use plugin for a WordPress site the kit did not build.
- QA forms row and Live QA name the Lead source table.

## [0.2.10] - 2026-11-23

Form attribution on every lead form by default, and the Recommended additions raised at the plan (as
convert-to-wordpress 0.9.9).

### Added

- **Form attribution, both targets,** with convert-to-wordpress 0.9.9's names: last touch (`utm_source`,
  `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`, `gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`,
  `landing_page`, `referrer`) and first touch (`first_source`, `first_medium`, `first_campaign`,
  `first_landing_page`, `first_referrer`, `first_seen`) in hidden fields; server caps (500 for the addresses, 10 for
  the date, 200 for the rest); the lead email's "Where this lead came from" row ("Direct" when none); the portal
  fields; `generate_lead` with `form_name`, `lead_source`, `lead_medium` on the thank-you page.
  - WordPress: `references/wordpress.md` points to the kit's rule (its forms-email.md > Where the lead came from).
  - Next.js: `references/nextjs.md` phase 3 spells out the same capture (consent as the kit's "auto": Google
    Consent Mode), the server-only checks, the email row, the conversion, and the fields in `sendLead()`.
- **Recommended additions at the plan:** form attribution, SEO, site speed, testing, tracking, one line each with
  its size, first in the plan-ready report; the developer decides. Anything that changes the work is said as soon as
  it is known (SKILL.md plan step).
- Live QA and the QA forms checklist: a test lead from a page with UTMs and a click id shows them in the email and
  the portal; a plain one shows "Direct".

## [0.2.9] - 2026-11-20

The chat's state shows in its title, so the sidebar shows what is working (as convert-to-wordpress 0.9.8).

### Added

- **State in the title** (Claude desktop app; other tools skip it): `▶ RUNNING | <title>`, `⏸ WAITING on <who> |
  <title>`, `✋ BLOCKED | <title>`, `✓ DONE | <title>`, set with `set_session_title` "self", one call per state
  change, next to the RUNNING line (SKILL.md rule 11, references/progress.md > Publishing).

## [0.2.8] - 2026-11-20

A chat that ends its turn while its own work runs says so, so it never looks stopped (as convert-to-wordpress
0.9.7).

### Added

- **Running, not stopped:** while a background command, a subagent or a check runs past the end of a turn, the
  last message's first line, the recap and the progress page's Now line read `RUNNING, not stopped: <what>, started
  HH:MM; I continue by myself when it finishes.`; a real stop says what it waits on instead (SKILL.md rule 11,
  references/progress.md > Publishing).

## [0.2.7] - 2026-11-20

The retro of a large conversion build: faster, with the same quality bar.

### Added

- The live progress page (Claude): `scripts/live.py`, the same code and the same database collections and fields as
  convert-to-wordpress 0.9.6 (`meta/now`, `phases/<id>`, `items/<page>--<section>`, `findings/<id>`,
  `log/L<hash>`). Every render also writes `progress-live.html` (published once, privately, with the database) and
  `progress-rows.json` (ArtifactData batches of at most 50, `existing` documents need `if_version`);
  `progress.py <dir> render --pushed` records them; `progress.py <dir> url <link> --live` saves its link. The open
  page updates itself. progress.json stays the source; the static page stays for other tools.
- `references/wordpress.md` > QA: points to convert-to-wordpress 0.9.6's pre-QA self-check and its fix loop.

### Changed

- QA converges (`references/qa.md` section 10, both outputs): one full QA run per site; then fix passes, each
  re-checking every fixed item, a full review of the changed files and their callers, and pixel only on the routes
  whose rendering changed; blockers and majors at once; a later minor outside the changed code goes in the next pass
  with no new full run; a new full run only when a change touched most of the site. Every line is reviewed in full
  once and again whenever it changes.
- All rules at the plan: forms and where leads go, placeholders, the live checklist, tracking, redirects; a skill
  update during a task applies at the next phase boundary.
- Shorter resumes: checkpoint at a page or phase end where the thresholds allow, with the exact next step; a resume
  re-checks only what can have changed.
- progress.json: one addition, `live_url`. A file made before still loads and renders.

## [0.2.6] - 2026-11-20

### Changed

- The progress page shows what is happening and stays current, the same page and keys as convert-to-wordpress
  0.9.5: at the top, in large type, Now (the step and the time it started), Next, anything waiting or blocked, and
  the time the page was rendered ("n min ago" from one tiny inline script). New command
  `progress.py <dir> now "<step>" [--next ...] [--waiting ...] [--blocked ...]`.
- Every QA finding is listed with its status (open, fixed, decided), with counts per status and per QA run (the
  finding's `phase`; in the QA-until-0 loop `--phase "qa run <n>"`), open first, fixed and decided folded with
  how each was fixed or why it was kept.
- Publishing: at every unit end (the plan, each page built, each QA run collected, each fix batch, QA at 0, live)
  and every stop, and before a long step (write `now`, publish, then start); the same link as before. Replaces
  "only at the plan, once per finished page and at each phase end".
- progress.json: additions only, `now` (`step`, `started`), `next`, `waiting`, `blocked`; `updated` is the time of
  the last write or render. A file made before 0.2.6 still loads and renders. `render` now saves the update time.

## [0.2.5] - 2026-11-20

### Added

- The leads portal, mandatory on a live site with a lead form (a site without one says so in the plan): each lead
  is also posted to the portal whether the email went out or failed; the code is in from phase 3, the endpoint and
  key go in on live only, a GET check (stores nothing) proves them before the switch, then one TEST lead per form.
  The portal's address comes from the developer's profile or the task, never from the skill.
- WordPress: `references/wordpress.md` points to convert-to-wordpress 0.9.4's rule (its `references/forms-email.md`
  > The leads portal) in phase 3, and the live checklist summary names its leads portal item and `leads-check.py`.
- Next.js: `references/nextjs.md` phase 3 adds a server-only `sendLead()` (`form`, `idempotency_key`, the fields,
  `source_url`, `ip_address`, `gclid`, `fbp`, `fbc`; Bearer key; 5 second timeout; 200 and 202 delivered; a failure
  logged with the status only, never blocking the visitor), off unless `LEADS_ENDPOINT` and `LEADS_WRITE_KEY` are
  set, which they are only for Production on the host. Live: the GET check, then one TEST lead per form.
- SKILL.md: the phase 3 row, a Leads portal item under Live, Live QA (each test lead reaches the email and the
  portal) and "Done means".

## [0.2.4] - 2026-11-20

### Changed

- The cache plugin, as convert-to-wordpress: every live WordPress site gets the live checklist's cache plugin
  (LiteSpeed Cache unless the profile's `cache_plugin` names another), never locally or on staging. A heavy design
  only uses more of its options on live (page and browser cache first, then CSS and JS one at a time, each with a
  parity check), never a second speed plugin. SKILL.md rule 6 and `references/wordpress.md` > Phase 4, pointing to
  the kit's `references/seo-security.md` > Performance.

## [0.2.3] - 2026-11-20

### Changed

- Live: the WordPress rules are the same as convert-to-wordpress's, so the skill points to its live plugin checklist,
  the one list (its `assets/launch/RUNBOOK.template.md` section 4 and `references/launch.md` > After the installer),
  instead of naming "a WebP conversion plugin and Contact Form CFDB7": the profile's live plugins from the
  developer's plugin folder (versions checked before go-live), Contact Form CFDB7, Converter for Media, the
  reCAPTCHA v3 keys and the cache plugin (LiteSpeed Cache by default). Staging gets none of it. SKILL.md's Live row,
  Live section and "Done means", and `references/wordpress.md` > Live.
- `references/wordpress.md` step 4: ACF PRO is activated by the profile's `acf_pro_license`, written only into local
  wp-config files by the kit's `make-wp-config.py`, not pasted by the developer.

## [0.2.2] - 2026-11-19

Starter rule and code quality, from a read-only audit of a large Figma build (no bugs, but about 2,000 one-off
values, a copied colour map, an oversized section, node IDs and ticket tags in comments, unused kit files, PHPCS
passing through ignore comments, code review only in early phases).

### Changed

- `references/wordpress.md`: the starter by rule, not "_tw by default". Clearly easier in Tailwind (a design system
  with repeating tokens, many reusable sections): _tw. A normal site that doesn't really need Tailwind: Barebones
  with CSS-variable tokens. A Figma design is never a Tailwind source. The plan states the choice and one reason.
- QA: the read-only check also reviews the code each phase changed, at every phase gate.

### Added

- SKILL.md rule 13, clean code: tokens not one-offs, ship only what is used, comments say why (no Figma node IDs or
  ticket tags), size limits (about 15 options or 250 lines; one job per file; no inline JS), gates (PHPCS with the
  theme's escaping helpers registered, Prettier, ESLint, the self-check) at every phase gate and before DONE.
- `references/qa.md` section 7: the code gates and four self-check greps (one-off values, hex outside the tokens
  file, node IDs and ticket tags, ignore comments); a code checklist for every phase.
- `references/nextjs.md`: no arbitrary values, Prettier with the Tailwind plugin, unused starter files removed.

## [0.2.1] - 2026-11-18

### Fixed

- Long content on WordPress: `references/qa.md` now names convert-to-wordpress 0.9's `long-content.php` (the
  kit's `scripts/parity/`, the theme's `tests/parity/`; `make <route>` per page, `list`, `remove`: noindex copies at
  `/kit-long-test-<page>/`, removed by their stored IDs), not `design-check.mjs --long`, which only checks them.
  `qa-long-content` with `[QA-LONG]` stays for an older kit; Next.js keeps its `/qa-long-content` route. SKILL.md's
  live check says "the long content test pages removed".

## [0.2.0] - 2026-11-18

Closer to the design, checked by numbers; fewer publishes; usable from other AI tools.

### Added

- `scripts/check.mjs`: a pixel diff of each section against Figma's 1x render
  (`_figma/qa/figma/<page>--<section>@<W>.png`, pixelmatch and pngjs loaded from the project), the section shot at
  CSS scale with motion off and images loaded; a failing diff keeps its diff and site images in `_figma/qa/diff/`.
- `el@W` spec lines: font family, size, weight, line height, letter spacing, colour, background, box, radius,
  opacity, object-fit and object-position of headings, text, buttons and images, targeted by quoted text or a
  selector inside the section.
- `state@W` spec lines: hover, focus, click or swipe a target, then measure it (or another target: an open menu, a
  tab, the next slide) against Figma's variant, including `visible` and `focusring`.
- "Clipped text" on every run: text cut by an overflow-hidden box (line clamps and ellipses allowed).
- Pass marks as defaults until the first real build sets them (`references/qa.md`): box 1 px at 1440 and 2 px at
  375, pixel diff 2%, size 0.5 px, line height 1 px, letter spacing 0.1 px, colour 3/255; options `--max-diff`,
  `--marks`, `--settle`, `--no-pixel`, `--no-states`.
- Long content: a `qa-long-content` test page (`[QA-LONG]` marker) with every field filled long, checked in phase 2
  and full QA, removed before live.
- `_figma/qa/design-check.json`: every measured value as a row (`check`, `route`, `width`, `selector`, `state`,
  `prop`, `ref`, `got`, `pass`, `image`) with a pass and fail summary, the same shape convert-to-wordpress 0.9's
  `design-check` writes, so one QA reader handles both. On WordPress the long content page comes from that kit.
- `tests/check.test.mjs` (spec parsing and comparisons), run by the `check` workflow.

### Changed

- The progress page is published at the plan, once per finished page and at each phase end; `progress.json` still
  updates per section.
- The read-only QA check reads the numbers first and opens images only for failures.
- Tool-neutral steps: the read-only check is a Sonnet subagent in Claude Code and a new read-only chat elsewhere; a
  stop report goes to Command Center as a message in the Claude desktop app and as a line under `## Stops` in
  notes.md elsewhere. README lists other AI tools and their skills folders.
- Figma renders are downloaded by `get_screenshot`'s URL straight to disk, never brought into the chat.

## [0.1.1] - 2026-11-18

### Changed

- `references/wordpress.md` names convert-to-wordpress's `references/wordpress-essentials.md` (its 0.8.0) and its
  one-go setup scripts (`get-wordpress.py`, `make-wp-config.py`, `install-wp.py` with the profile's `local_admin`),
  instead of only pointing at its SKILL.md.

## [0.1.0] - 2026-11-18

First version: a Figma design built 1:1 as a WordPress or Next.js site by one chat, phase by phase.

### Added

- `SKILL.md`: one chat builds the whole site (no builder, tester or QA chats); the task's instructions first;
  intake once; the design inventoried once; a short plan and the plan gate; phases 1 Setup, 2 Pages (section by
  section, one Figma node per call, values saved once to `_figma/spec/`), 3 Forms and email, 4 SEO, security and
  speed; QA after each phase only collects findings (a blocker is fixed at once); then the whole list is fixed and
  full QA runs until it finds 0; the go-live gate; live; the report.
- Done standard: every section within 1 px of Figma at 1440 and 2 px at 375; nothing cut or overflowing between
  and beyond the designed widths; images sharp at DPR 2.
- Best practice by default: semantic and accessible markup, SEO standard, speed built in; PageSpeed Insights aimed
  at a pass, not a must; a speed plugin for heavy WordPress designs; the design never changed for a score.
- WordPress through the convert-to-wordpress kit (read by path, not copied): local setup in one go with the
  developer's default local admin from their local profile, ACF PRO from their zip, Contact Form 7, Yoast, the
  Tailwind starter theme; the WebP conversion plugin and Contact Form CFDB7 on live at launch.
- Next.js: App Router, TypeScript, Tailwind tokens from Figma, `next/font`, `next/image`, the Metadata API, server
  actions for forms, security headers.
- `scripts/progress.py`: pages x sections x status, phases, findings and a log in `progress.json`; renders a
  self-contained progress page to publish as a private artifact.
- `scripts/check.mjs`: Playwright check at 1440 and 375 plus an overflow sweep; section boxes against the Figma
  spec; summary on screen, full result and screenshots on disk.
- References: `figma.md`, `wordpress.md`, `nextjs.md`, `qa.md`, `progress.md`.
- Release automation as the other skill repos: `check` (validate, tests, release guard) and `release` (tag
  `figma-to-wordpress--v<version>` and the GitHub Release).

## Rule history (moved from the skill text in 0.11.0)

The dated tags and origin stories that were in the skill text, word for word, by file and rule. The rules
themselves stay in the skill with their operative words.

- SKILL.md > Rule 1 One chat builds the whole site: (Learned 18 Nov 2026: a six-chat build spent 79% of its usage on chats re-reading their own history.)
- SKILL.md > Rule 13 Clean code: reusable, simple, no spaghetti: (Learned 19 Nov 2026: one large build had about 2,000 one-off values and PHPCS passing only through ignore comments.)
- references/other-tools.md > Intro (this skill's own steps): (moved word for word from SKILL.md in 0.5.0)
- references/other-tools.md > Any other tool: 0.10.0,
- references/phase-steps.md > The phase steps in full (intro): moved unchanged in 0.3.0
- references/phase-steps.md > The phase steps in full (intro): (0.4.0)
- references/progress.md > Context and checkpoints: (0.6.0, matching zoho-command-center 3.0.0's task tab and convert-to-wordpress 0.14.0; was 50% and 75%)
- references/progress.md > progress.json keys: came in 0.2.6 (the same keys as convert-to-wordpress 0.9.5's board), `live_url` in 0.2.7, `refresh` (seconds, only when set) in 0.2.14
- references/qa.md > 6. The read-only check > Proves, not repeats: (0.10.0, the lead, 11 Dec 2026: a real task's reader re-ran all 19 checks the build had already proved)
- references/qa.md > 6. The read-only check > Pass 2 checks only pass 1's findings: (0.10.0)
- references/qa.md > 6. The read-only check > Decisions for the lead, not findings: (0.10.0, the lead, 11 and 12 Dec 2026: on a real task 3 of 4 findings were decisions already logged; another counted wording as findings)
- references/qa.md > 6. The read-only check > Not checked: (0.10.0)
- references/qa.md > 9. Findings > Decided by the lead: (0.10.0)
- references/qa.md > 10. The fix loop, step 5: 0.10.0:
- references/qa.md > 10. Pass 1, then only what needs it (at most 3): (0.10.0, the lead, 12 Dec 2026: a real task ran about nine QA passes in three chats, because each pass searched wider; then "1 pass diba? if kailangan then 2 and if reallyneede 3 dun palang diba?")
- references/qa.md > 10. Pass 1, then only what needs it (at most 3): 0.18.0's
- references/qa.md > 10. QA in the background: (0.10.0)
- references/qa.md > 12. QA sized to the task: (0.10.0, the lead, 11 Dec 2026: a real task's QA took 20 minutes on one page built on an existing template)
- references/start.md > Plan > Two more plan lines: (0.7.0)
