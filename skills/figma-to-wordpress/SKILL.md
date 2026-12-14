---
name: figma-to-wordpress
description: Builds a Figma design 1:1 as a WordPress site (every page editable in ACF PRO, forms in Contact Form 7, Yoast SEO) or as a Next.js site (App Router, TypeScript, Tailwind), in one chat. The task's instructions come first, the design is inventoried once, then the build runs phase by phase (setup, pages section by section, forms and email, SEO, security and speed) with QA that only collects findings, one fix loop until QA finds 0, the developer's go, then live. A progress page shows what is done and what is not. Use whenever a Figma file or link has to become a website, for requests like "build this Figma design", "Figma to WordPress", "Figma to Next.js", "turn this Figma into a website", "code this design from Figma" or "make this Figma page in WordPress". Not for: a one-page landing page with a lead form (landing-page) or a built site moving to WordPress (convert-to-wordpress).
license: MIT
---

# Figma to WordPress (or Next.js), 1:1

A Figma design becomes a real website that matches it at the designed widths, works at every width in between,
and is fast, findable and safe. WordPress by default: every page editable in ACF PRO, every form in Contact Form 7.
Next.js when the task asks for it. One chat does the whole build; the developer sees progress on one page.

**The yardstick:** 1:1 with Figma, built the way a senior developer would, straight to the point, low on usage.

## The kit

Paths are relative to this file's folder. Read a reference only when its step comes up.

| Path | What | Read when |
|---|---|---|
| `references/figma.md` | Figma MCP calls, the inventory, tokens, assets, design gaps | Start, once |
| `references/wordpress.md` | The WordPress target: what comes from convert-to-wordpress, what differs | Target WordPress |
| `references/nextjs.md` | The Next.js target: stack, tokens, images, fonts, metadata, deploy | Target Next.js |
| `references/qa.md` | The builder's QA: the check script, spec lines, pass marks, long content, gates, the fix loop | First section; end of each phase |
| `references/qa-reader.md` | The read-only reader's brief and checklists | The reader only |
| `references/progress.md` | progress.json and the progress page | Start; when publishing |
| `references/start.md` | Intake, inventory and plan in full | Start, once |
| `references/phase-steps.md` | The section loop, the QA steps with their commands, what each phase must prove | Phase 2's start; every phase end |
| `references/other-tools.md` | This skill's own steps in Codex, Antigravity and other tools | Not in Claude Code |
| `references/live.md` | The launch per target, live QA, the report | Go-live gate; the report |
| `scripts/progress.py` | Now/Next, pages, sections, statuses, findings, log; renders the progress page | Every step |
| `scripts/live.py` | The live progress page and its database rows (called by progress.py) | Never by hand |
| `scripts/oneoff.py` | The self-check searches in Python, for any shell | Every phase gate |
| `scripts/check.mjs` | Numbers at the designed widths (boxes, type, colour, images, states; pixels only if pixel-perfect) plus 768; summary only | Every section, every phase |
| `scripts/baseline.mjs` | The original page's numbers as spec lines, before a change (`references/qa.md` section 12) | A change to an existing page |
| `scripts/responsive.mjs` | Overflow, clipping, contrast over images, tap targets (`check.mjs --responsive`) | Phase QA |

WordPress builds also use the **convert-to-wordpress** skill's kit (setup scripts, theme, fields, forms, SEO,
launch): `references/wordpress.md` says which parts and where to find it. Never copy its rules here; read them there.

## In other tools (Codex, Antigravity, T3 Code and others)

The steps are plain words. Where one names a Claude tool, open convert-to-wordpress's `references/agents.md` > Per
tool (0.9.14 or later) and do what its column says. This skill's own steps there: `references/other-tools.md`
(read it once, at the start).

## Rules (always)

1. **One chat builds the whole site.** No builder, tester or QA chats, no helpers for building. The only other
   agent is the read-only QA check at the end of each phase.
2. **The task first.** A Zoho (or other tracker) task's instructions win over this skill's defaults. Read all of
   it (description, linked docs, comments, attachments) before the inventory and save it verbatim to
   `_figma/brief.md`. Follow it verbatim: copy, icons, emoji, long titles, no rewording.
3. **1:1 from real values, checked by numbers.** Build from Figma's data (`get_design_context`, variables), never
   by eye from a screenshot. Done standard at the designed widths (usually 1440 and 375): every section's box
   within 1 px of Figma on desktop and 2 px on mobile, and inside it type, colours, images and states within the
   pass marks (`references/qa.md`); a pixel diff only when the brief or lead says pixel-perfect. At 768 nothing
   overflows, is cut, squashed or stretched, also with long content. A mismatch is accepted only with numeric proof
   that Figma itself is inconsistent; log it as a decision.
4. **Small Figma calls.** One node per call: the section being built, desktop and mobile. Save what it returns once
   to `_figma/spec/` and re-read the file, never the page again. Large pages: `get_metadata` first, then one section.
5. **Straightforward.** Decide what has a sensible default and log it (`progress.py log`, and "Decisions" in the
   report). Ask the developer only about blockers. Design gaps (open menu, hover and focus states, form states,
   thank-you, 404, empty states) are built from the design system, never a new look, and listed.
6. **Best practice by default.** Semantic HTML, one H1, headings in order, alt text, labels, keyboard and visible
   focus, no console errors or PHP notices, escaped output, sanitised input. SEO standard (titles, descriptions,
   canonicals, Open Graph, sitemap, schema where it fits). Speed built in from the first section: sized responsive
   images, the LCP image preloaded and never lazy, the rest lazy, self-hosted fonts with `swap`, little JavaScript,
   loaded only where used. PageSpeed Insights aims at a pass but is not a must; the design is never changed for a
   score. Every live WordPress site gets the live checklist's cache plugin (LiteSpeed Cache unless the profile
   names another); a heavy design only uses more of its options, never a second speed plugin
   (`references/wordpress.md`).
7. **Assets exactly as in Figma.** Every image and SVG exported from Figma into the project, in its exact slot, at
   2x for raster images (sharp at DPR 2), people never cut by a crop. No temporary Figma asset URLs left in code.
   Edits a Figma export can't give (background removal, extending an image) only with a tool the developer has,
   true to the source, and listed in the report.
8. **Secrets stay out.** No password, licence key or API key in the repo, the theme, `_figma/`, the progress page or
   any report. The local default admin login comes from the developer's local profile at run time and is for local
   sites only; live passwords, licence keys and API keys are typed by the developer.
9. **Live only after the developer's go.** A backup before any live change, one change at a time, a rollback named.
10. **Spend less.** Scripts write big output to disk and print a summary. Read summaries, not whole files. Never read
    node_modules, vendor, minified, lock or build files. Numbers first: open an image only for a failing check,
    cropped to the problem, and QA's scaled shot per page and width. Figma renders go to disk by URL, never into
    the chat.
11. **Never stop silently.** Every turn that ends without the work going on (plan ready, a phase's QA done, a
    checkpoint, a block, waiting for a go) ends with a short stop report: what was done, the state, decisions taken,
    and last `Next: <step> — waiting on <who>`. The progress page says the same (`progress.py now`, publish). Lean
    Command Center (handoff.md `Mode: Command Center`): also under `## Stops` in the task's notes.md and on its
    `board.md` row, no parent message; Classic (`(classic)`) or a parent session: also upward. **Running, not
    stopped:** a turn that ends while its own work keeps running (a background command, a subagent, a check) starts
    its last message, its recap and the progress page's Now line with `RUNNING, not stopped: <what>, started HH:MM; I
    continue by myself when it finishes.` (clock time); a real stop never says RUNNING, it says what it
    waits on. **The title too** (Claude desktop app: `set_session_title` with "self"; other tools: > In other tools):
    `▶ RUNNING | `, `⏸ WAITING on <who> | `, `✋ BLOCKED | `, `✓ DONE | ` (also in review) at the front of the chat's
    own title, one call per state change, the rest unchanged, never for anything else (`references/progress.md` >
    Publishing).
12. **Context watch.** Check your context % (the tool's own meter: > In other tools) before each section, after each
    helper or subagent returns and about every 10 tool calls inside one long step. 60%: one heads-up line, work on.
    80% (70% after a jump of 10% in one turn): at the next safe point, a page or phase end when possible, even
    mid-step (helpers first reach a safe point), write `_figma/checkpoint.md` with the exact next step, report
    CHECKPOINT, give the exact continue line (the same tab, never a new one) and end the turn. Never past 85%
    (`references/progress.md` > Context and checkpoints).
13. **Clean code: reusable, simple, no spaghetti.**
    - **Tokens, not one-offs:** a design value with no token gets one (`@theme` or a CSS variable), never
      `text-[19px]`, `bg-[#...]` or a hex in CSS; a shared map (colours, variants) lives once.
    - **Ship only what is used:** only the kit files the build uses; no unused helpers, empty configs or seed files
      in the theme or app.
    - **Kit files as shipped; checks with their output** (WordPress: the kit's rule 16): a kit file
      is copied with the prefix swap only; any site change to one is listed with its reason (the file, the change,
      why) in the task's notes. A check is reported only with its output (the tool's OK or FAIL line and counts,
      pasted), never "passes", "seeded" or "0 private" from memory.
    - **Comments say why:** no Figma node IDs, no ticket tags; history lives in git.
    - **Size limits:** split a section past about 15 options or 300 lines; one job per file (logic, markup and JS
      apart); JS enqueued or imported, never inline.
    - **Gates:** PHPCS passes with the theme's escaping helpers registered (no blanket ignore comments), Prettier
      and ESLint pass, and the self-check finds nothing (`references/qa.md`), at every phase gate and before DONE.
14. **1:1 build:** never load or follow impeccable, unslop-anything or hallmark; the source design is the spec.
    security-and-hardening is welcome for forms and uploads; vercel-react-best-practices where the type is Next.js.

In a Command Center project this chat is the task tab: zoho-command-center's
Worker rules apply as well (go quoted in notes.md, stops; Lean: it posts Zoho comments, status changes and client
emails, each only on the lead's OK typed in this tab on a draft shown first; Classic: no Zoho posts). Where they
differ, they win.

## Long output (always)

Output over about 50 lines (installs, builds, PHPCS, Lighthouse, test runs) goes to `_figma/logs/<step>.log`; the
chat and every report get the command, its result line, the failures and the log path, as `check.mjs` does with
`_figma/qa/`. Compact flags and both shells' forms: `references/qa.md` section 11.

## Start

1. **Resuming?** If `_figma/` exists: read `_figma/checkpoint.md` (if any) and run `python3 <kit>/scripts/progress.py
   <project>/_figma status`. Re-check only what can have changed since: the site or dev server answers (and the
   database, on WordPress), and the files the checkpoint lists as touched (git status or their times). Don't
   re-read the whole plan or re-run QA; continue from its next step.
2. **The task** (rule 2): note its definition of done.
Steps 3 to 5 in full (what to ask, what the inventory and the plan hold): open `references/start.md` now, once.
3. **Intake, once:** one batch of questions, defaults first, only what the task and the profile don't answer.
4. **Inventory, once:** `_figma/inventory.md` and `_figma/tokens.json`, then every page in `progress.py`.
5. **Plan** in `_figma/plan.md`: all rules at the plan, the Recommended additions (one line from what the
   task already knows, never a five-area review), first in the plan-ready report, and "Connected work" (connected
   work we can do ourselves, `references/qa.md` section 13); then render and publish the progress page.
6. **Gate: the plan.** Show the plan in 3 lines plus the progress link and wait for the developer's OK (in a
   Command Center project: the lead's go typed in this chat, quoted in notes.md). Nothing is built before it.

## Every site, whatever the design shows

The footer and both emails (lead email, auto-reply) carry the agency badge with its link, dynamic, hidden only on
the client's recorded request; every lead email has the intent line and both attribution sections. WordPress:
`references/wordpress.md` (convert-to-wordpress 0.16.0 or later); Next.js: `references/nextjs.md`.

## The phases

One phase at a time, in this order. Each phase ends with QA that only collects findings (below).

| Phase | WordPress | Next.js |
|---|---|---|
| 1 Setup | Local WordPress in one go, the plugins and the theme (`references/wordpress.md`); tokens, fonts and base styles from `tokens.json` | The app, Tailwind tokens from `tokens.json`, fonts with `next/font` (`references/nextjs.md`) |
| 2 Pages | Section by section (below): global parts first (header, footer, menus, mobile menu), then the template most pages share, then the other pages; every page editable in ACF; last, the long content test pages | The same order, as components and routes; content in one typed content file per page unless the task names a CMS; last, the long content route |
| 3 Forms and email | Contact Form 7 forms with the branded emails, spam protection, thank-you page; form attribution (`references/wordpress.md`) | The landing-page starter's lead route, form, mail, thank-you page and lead test; form attribution (`references/nextjs.md`) |
| 4 SEO, security, speed | Yoast, schema, redirects, hardening, speed checks | Metadata API, sitemap, robots, JSON-LD, headers, speed checks |
| Fix | One full QA run over every route (its findings join the list), then every open finding fixed, blockers and majors first | Same |
| QA until 0 | Each fix pass re-checked, scoped to what changed (`references/qa.md` section 10), until a re-check finds 0, 1 to 3 passes | Same |
| Gate: go-live | The developer's go | Same |
| Live | Launch, then convert-to-wordpress's live plugin checklist and plugin check (`references/wordpress.md` > Live); staging gets none of the live list; live QA; report; then Duplicator deleted | Deploy where the task says; live QA; report |

Only a **blocker** is fixed at once during a phase: the site breaks, or the next phase can't start. Everything
else waits for the Fix step, so each phase runs straight through.

### The section loop (phase 2)

For every section, in page order: mark it `building`, one Figma call per node with its values saved to the spec,
build from the spec, run `check.mjs` until it passes (rule 3), mark it `built`, and publish
when a page's last section is built. Open `references/phase-steps.md` > The section loop (phase 2) at phase 2's
start (the five steps with their commands) and keep to it for every section.

Statuses: `todo` > `building` > `built` > `checked` (QA passed on it) > `fixed` (it had findings; all fixed and
re-checked). A section with an open finding shows it on the page.

## QA (after each phase, and the loop at the end)

Details: `references/qa.md` (QA scope: section 13; widths: 12); the reader's part: `references/qa-reader.md`. Every phase ends the same way: `check.mjs` over
its routes and the code gates (rule 13), one read-only check by a reader that never saw the build (a background
subagent), every finding added once (nothing fixed now, except a blocker), the page published, the phase's stop
report (rule 11), and straight on: no go between phases. After phase 4: one full QA run, then fix passes,
each re-checking what it changed, until a re-check finds 0, 1 to 3 passes; then the go-live gate. Open
`references/phase-steps.md` > QA (after each phase, and the loop at the end) at every phase end.

At the plan gate and every phase close, the stop report carries each item of `references/phase-steps.md` > What
each phase must prove as `Pass|Fail | item | evidence`; the evidence is the tool's output, and none is Fail.

## Live and the report

After the go-live gate, read `references/live.md`: the launch per target (WordPress through convert-to-wordpress's
launch steps and its plugin list per environment, proven by its `plugin-check.py`; Next.js where the task says),
live QA, and the report (`_figma/report.md`, DONE first). The developer types every live password, licence key and
API key. Leads portal: only if the settings name a Leads portal: `references/leads-portal.md`.

## Project files (private)

Everything for the build lives in `_figma/` at the project root (WordPress root, or the Next.js repo root):
`brief.md`, `inventory.md`, `tokens.json`, `plan.md`, `spec/`, `qa/`, `progress.json`, `progress.html`,
`checkpoint.md`, `report.md`. It is never served (WordPress: an `.htaccess` with `Require all denied` inside it;
Next.js: outside `public/`) and never committed (add `_figma/` to `.gitignore`). The project's handoff files follow
the developer's handoff rules.

## Done means

Every page and section `checked` or `fixed` on the progress page; QA's last full run found 0; the code gates pass
(rule 13: PHPCS, Prettier, ESLint, the self-check, the code review); every page editable (WordPress) or every
route built from typed content (Next.js); forms, emails and form attribution proven on live; the
Recommended additions raised at the plan and decided; SEO, tracking and the
conversion proven on live; the live plugin checklist done and `plugin-check.py --env live` OK on a live WordPress,
then Duplicator deleted (`--done`); nothing private reachable; the
report written and the progress page republished; the stop report sent.
