---
name: figma-to-wordpress
description: Builds a Figma design 1:1 as a WordPress site (every page editable in ACF PRO, forms in Contact Form 7, Yoast SEO) or as a Next.js site (App Router, TypeScript, Tailwind), in one chat. The task's instructions come first, the design is inventoried once, then the build runs phase by phase (setup, pages section by section, forms and email, SEO, security and speed) with QA that only collects findings, one fix loop until QA finds 0, the developer's go, then live. A progress page shows what is done and what is not. Use whenever a Figma file or link has to become a website, for requests like "build this Figma design", "Figma to WordPress", "Figma to Next.js", "turn this Figma into a website", "code this design from Figma" or "make this Figma page in WordPress". Not for: a one-page landing page with a lead form (landing-page) or a built site moving to WordPress (convert-to-wordpress).
license: MIT
---

# Figma to WordPress (or Next.js), 1:1

A Figma design becomes a real website that matches it at the designed widths, works at every width in between,
and is fast, findable and safe. WordPress by default (ACF PRO, Contact Form 7); Next.js when the task asks.

**The yardstick:** 1:1 with Figma, built the way a senior developer would, straight to the point, low on usage.

## The kit

Paths are relative to this file's folder. Read a reference only when its step comes up.

| Path | What | Read when |
|---|---|---|
| `references/figma.md` | Figma MCP calls, the inventory, tokens, assets, design gaps | Start, once |
| `references/wordpress.md` | The WordPress target: what comes from convert-to-wordpress, what differs | Target WordPress |
| `references/nextjs.md` | The Next.js target: stack, tokens, images, fonts, metadata, deploy | Target Next.js |
| `references/qa.md` | The builder's QA: check script, spec lines, pass marks, gates, fix loop, fast path | First section; each phase end |
| `references/qa-reader.md` | The read-only reader's brief and checklists | The reader only |
| `references/progress.md` | progress.json and the progress page | Start; when publishing |
| `references/start.md` | Intake, inventory and plan in full | Start, once |
| `references/phase-steps.md` | The section loop, the QA steps with their commands, what each phase must prove | Phase 2's start; every phase end |
| `references/other-tools.md` | This skill's own steps in Codex, Antigravity and other tools | Not in Claude Code |
| `references/live.md` | The launch per target, live QA, the report | Go-live gate; the report |
| `scripts/progress.py` | Now/Next, pages, sections, statuses, findings, log; renders the progress page (`live.py` too) | Every step |
| `scripts/oneoff.py` | The self-check searches in Python, for any shell | Every phase gate |
| `scripts/check.mjs` | Numbers at the designed widths plus 768 (pixels only if pixel-perfect); summary only | Every section, every phase |
| `scripts/baseline.mjs` | The original page's numbers as spec lines, before a change (`references/qa.md` section 12) | A change to an existing page |
| `scripts/responsive.mjs` | Overflow, clipping, contrast over images, tap targets (`check.mjs --responsive`) | Phase QA |

WordPress builds also use the **convert-to-wordpress** skill's kit (setup scripts, theme, fields, forms, SEO,
launch): `references/wordpress.md` says which parts and where to find it. Never copy its rules here; read them there.

## In other tools (Codex, Antigravity, T3 Code and others)

Where a step names a Claude tool: convert-to-wordpress's `references/agents.md` > Per tool, its column; this
skill's own steps: `references/other-tools.md` (once, at the start).

<!-- lean-rules:start (same block in every skill; tests keep the copies equal) -->
## Lean rules (every task type; they win over this skill's longer steps)
1. **QA scope = the task's change.** Fix only findings connected to the task. Never report unrelated minor
   findings to the lead (no "Findings (not touched)" list); a serious or major one (hacked site, broken page,
   security hole) still goes to the lead in one line. Paperwork (wording, file layout, log style) is never a finding.
2. **Check while building.** The task's script checks run after each section or page and are fixed on the spot;
   checks.md holds the scripts' pass/fail lines (`checks.py run`), 30 lines or fewer for S and M.
3. **A fresh reader only for risk**: a layout, CSS or design change, more than one template, forms, tracking or
   payments, a go-live, a conversion (once, at the end). None for text, image, embed or verbatim copy on an existing
   template, a follow-on page from a proven kit, or an S task. One pass; its fixes are re-checked by scripts; a
   second reader only for a blocker or major. A batch of pages gets one reader.
4. **Show the look before QA**: when the look changes, the lead gets the 1440/390 screenshot pair (and the brief's
   reference page) before QA, not with the Zoho draft.
5. **Ask once, at the start**: access (cPanel, WP admin), the end target (staging or live), the design reference.
6. **One go** covers building and publishing an S or M change once its checks pass; the Zoho draft OK stays.
7. **Backups scoped to the change**: a post export and revision ID, a file copy; a database dump only for global
   or bulk work.
8. **Context**: the window is 400k, the max and the default; heads-up at 60% (240k), then the clear is
   offered with the lead's next answer; past 80% (320k), checkpoint and clear at the next safe point (60% and 80% of a
   smaller window). Long output goes to a log; no subagent works past 250k.
9. **Never end a turn on your own shell job.** Long commands run in the foreground with a time limit and stdin
   closed (`< /dev/null`); a backgrounded command is read in the same turn and stopped when it shows no new output
   for 2 minutes. "Waiting on" always names a person; RUNNING is only for your own subagents.
<!-- lean-rules:end -->

## Rules (always)

1. **One chat leads the whole site.** It plans, builds (or merges what its builders made) and reports; no tester or
   QA chats. Who builds and who reads, by the site's size: > Size switch.
2. **The task first.** A Zoho (or other tracker) task's instructions win over this skill's defaults. Read all of
   it (description, linked docs, comments, attachments) before the inventory and save it verbatim to
   `_figma/brief.md`. Follow it verbatim: copy, icons, emoji, long titles, no rewording.
3. **1:1 from real values, checked by numbers.** Build from Figma's data (`get_design_context`, variables), never
   by eye. At the designed widths (usually 1440 and 375) every section's box within 1 px of Figma on desktop and 2
   px on mobile, type, colours, images and states within the pass marks (`references/qa.md`); a pixel diff only
   when the brief or lead says pixel-perfect. At 768 nothing overflows, is cut, squashed or stretched, also with
   long content. A mismatch is accepted only with numeric proof that Figma itself is inconsistent (a decision).
4. **Small Figma calls.** One node per call: the section being built, desktop and mobile. Save what it returns once
   to `_figma/spec/` and re-read the file, never the page again. Large pages: `get_metadata` first, then one section.
5. **Straightforward.** Decide what has a sensible default and log it (`progress.py log`, and "Decisions" in the
   report). Ask the developer only about blockers. Design gaps (open menu, hover and focus states, form states,
   thank-you, 404, empty states) are built from the design system, never a new look, and listed.
6. **Best practice by default.** Semantic HTML, one H1, headings in order, alt text, labels, keyboard and visible
   focus, no console errors or PHP notices, escaped output, sanitised input. SEO standard (titles, descriptions,
   canonicals, Open Graph, sitemap, schema where it fits). Speed from the first section: sized responsive images,
   the LCP image preloaded and never lazy, the rest lazy, self-hosted fonts with `swap`, little JavaScript.
   PageSpeed Insights aims at a pass; the design never changes for a score (cache: `references/wordpress.md` >
   Phase 4).
7. **Assets exactly as in Figma.** Every image and SVG exported from Figma into the project, in its exact slot, at
   2x for raster images, people never cut by a crop. No temporary Figma asset URLs left in code. Edits a Figma
   export can't give (background removal, extending an image) only with a tool the developer has, true to the
   source, and listed in the report.
8. **Secrets stay out.** No password, licence key or API key in the repo, the theme, `_figma/`, the progress page or
   any report. The local admin login comes from the developer's profile at run time, for local sites only; the
   developer types every live one.
9. **Live only after the developer's go.** Its own go (not lean rule 6); a backup first, one change at a time, a
   rollback named.
10. **Spend less.** Read summaries, not whole files (> Long output); never node_modules, vendor, minified, lock or
    build files. Open an image only for a failing check, cropped to the problem, and QA's scaled shot per page and
    width; Figma renders go to disk by URL, never into the chat.
11. **Never stop silently.** Every turn that ends without the work going on ends with a short stop report: what was
    done, the state, decisions taken, and last `Next: <step> — waiting on <who>`; the progress page says the same
    (`progress.py now`, publish). A turn that ends while its subagent works starts with `RUNNING, not stopped:
    <what>, started HH:MM` (never a shell job). Where a stop also goes and the chat title's state:
    `references/progress.md` > Publishing.
12. **Context watch.** Lean rule 8. Read the tool's context meter before each section, after each helper
    or subagent returns and about every 10 tool calls inside one long step. The checkpoint and the continue line:
    `references/progress.md` > Context and checkpoints.
13. **Clean code: reusable, simple, no spaghetti.** The kit's five code rules (its `references/build.md` > Code
    quality) and zoho-command-center's `references/code-quality.md` > DRY, KISS and SOLID (S), when installed. DRY:
    tokens, not one-offs (a design value with no token gets one, never `text-[19px]`, `bg-[#...]` or a hex in CSS), no
    copied block over about 10 lines. KISS: only what the build uses, nothing nobody asked for. SOLID's S: one job per
    function, component or file. Comments say why (no Figma node IDs, no ticket tags). Kit files as shipped (the prefix
    swap only; a site change to one listed with its reason). Sizes and gates at every phase gate and before DONE:
    `references/qa.md` section 7. A check is reported only with its output (the tool's OK or FAIL line and counts,
    pasted), never "passes" or "seeded" from memory.
14. **1:1 build:** never load or follow impeccable, unslop-anything or hallmark; the source design is the spec.
    security-and-hardening is welcome for forms and uploads; vercel-react-best-practices where the type is Next.js.

In a Command Center project this chat is the task tab: zoho-command-center's Worker rules apply as well (Zoho posts
only on the lead's OK on a draft); where they differ, they win.

## Long output (always)

Output over about 50 lines goes to `_figma/logs/<step>.log`; the chat and every report get the command, its result
line, the failures and the log path. Flags and shells: `references/qa.md` section 11.

## Start

1. **Resuming?** `_figma/` exists: read `_figma/checkpoint.md` (if any), run `python3 <kit>/scripts/progress.py
   <project>/_figma status`, re-check only what can have changed since (the site answers, the files it lists) and
   continue from its next step.
2. **The task** (rule 2): note its definition of done. Steps 3 to 5 in full: `references/start.md`, read now, once.
3. **Intake, once:** one batch of questions, defaults first.
4. **Inventory, once:** `_figma/inventory.md`, `_figma/tokens.json`, every page in `progress.py`.
5. **Plan** in `_figma/plan.md`: all rules, the path (> Size switch), the Recommended additions (one line, first in
   the plan-ready report) and "Connected work"; publish the progress page.
6. **Gate: the plan.** Show the plan in 3 lines plus the progress link and wait for the developer's OK (in a
   Command Center project: the lead's go typed in this chat, quoted in notes.md). Nothing is built before it.

## Every site, whatever the design shows

The footer and both emails (lead email, auto-reply) carry the agency badge with its link, hidden only on the
client's recorded request; every lead email has the intent line and both attribution sections. WordPress:
`references/wordpress.md`; Next.js: `references/nextjs.md`.

## The phases

One phase at a time, in this order. Each phase ends with QA that only collects findings (below).

| Phase | WordPress | Next.js |
|---|---|---|
| 1 Setup | Local WordPress in one go, the plugins and the theme (`references/wordpress.md`); tokens, fonts and base styles from `tokens.json` | The app, Tailwind tokens from `tokens.json`, fonts with `next/font` (`references/nextjs.md`) |
| 2 Pages | Section by section (below): global parts first (header, footer, menus), then the shared template, then the rest; every page editable in ACF; last, the long content test pages | The same order, as components and routes; typed content files unless the task names a CMS; last, the long content route |
| 3 Forms and email | Contact Form 7 forms with the branded emails, spam protection, thank-you page; form attribution (`references/wordpress.md`) | The landing-page starter's lead route, form, mail, thank-you page and lead test; form attribution (`references/nextjs.md`) |
| 4 SEO, security, speed; `seo-ready` at each template and before go-live | Yoast, schema, redirects, hardening | Metadata API, sitemap, robots, JSON-LD, headers |
| Fix | One fresh reader over the QA scope (its findings join the list), then every open finding fixed, blockers and majors first | Same |
| QA until 0 | Fixes re-checked by the scripts, scoped to what changed; a second reader only for a blocker or major (`references/qa.md` section 10) | Same |
| Gate: go-live | The developer's go | Same |
| Live | Launch, the live plugin checklist and the kit's go-live finish (`references/wordpress.md` > Live; staging gets none of it); live QA; Duplicator deleted last, before the report | Deploy where the task says; live QA; report |

### The section loop (phase 2)

Every section, in page order, by `references/phase-steps.md` > The section loop (phase 2): one Figma call per
node into the spec, build, `check.mjs` until it passes (rule 3), `built`; publish at each page's end.

Statuses: `todo` > `building` > `built` > `checked` (QA passed on it) > `fixed` (it had findings; all fixed and
re-checked). A section with an open finding shows it on the page.

## Size switch

`Path: fast|full` in `_figma/plan.md`, from the inventory; the developer's word wins. In full:
`references/phase-steps.md` > The size switch.
- **Small, the fast path:** 15 templates or hand-built pages or fewer (generated pages such as location pages count
  as one template plus data), no shop, no member login, one language. Builders run in parallel (at most 4, one
  owner per file: layout, pages, forms, SEO); each runs the section checks on its own work during the build. One
  integration gate replaces the phase readers (WordPress: the kit's `scripts/report/qa-fast.py`, its lines PASS
  close P1 to P4; Next.js: this skill's checks). Then one fresh reader at the end and one fix pass; a second
  reader only for a blocker or major, on those items only.
- **Bigger, the full path:** this chat builds; a reader after each phase (below).

## QA (after each phase, and the loop at the end)

`references/qa.md` (scope: section 13; widths: 12; fast path: 14); the reader's part: `references/qa-reader.md`.
Every phase ends with `check.mjs` over its routes and the code gates (rule 13), then the full path's reader (a
fresh background subagent) or the fast path's gate; each finding added once (nothing fixed now, except a
blocker), the page published, the stop report (rule 11), and straight on: no go between phases. After
phase 4: the Fix and QA until 0 rows. Steps: `references/phase-steps.md` > QA (after each phase, and the loop at
the end).

At the plan gate and every phase close, the stop report carries each item of `references/phase-steps.md` > What
each phase must prove as `Pass|Fail | item | evidence`; the evidence is the tool's output, and none is Fail.

## Live and the report

After the go-live gate, `references/live.md`: the launch per target, live QA and the report (`_figma/report.md`,
DONE first). Leads portal: only if the settings name a Leads portal: `references/leads-portal.md`.

## Project files (private)

Everything for the build lives in `_figma/` at the project root (brief, inventory, tokens, plan, spec, QA,
progress, checkpoint, report). Never served (WordPress: an `.htaccess` with `Require all denied` in it; Next.js:
outside `public/`), never committed (`_figma/` in `.gitignore`).

## Done means

Every section `checked` or `fixed`; QA's last pass found 0; the code gates pass (rule 13); every page editable
(WordPress) or built from typed content (Next.js); forms, emails, form attribution, SEO, tracking and the
conversion proven on live; the Recommended additions decided; on a live WordPress the live plugin checklist and the
go-live finish done (`plugin-check.py --env live` OK, Duplicator deleted last, before the report: `--done`);
nothing private reachable; the report written, the progress page republished, the stop report sent.
