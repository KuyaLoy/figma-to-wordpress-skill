# QA, the reader's part: the read-only check and its checklists

The read-only reader opens only this file. The builder's part (the check script, spec lines, pass marks, code gates,
findings, the fix loop, widths and the QA scope) is `references/qa.md`; section numbers stay the same in both files.

Scope of findings: the task's change only; report only what breaks a check, the plan, the source or a hard rule.
Unrelated minor findings are not reported; paperwork (task-file wording, code comments, style, Info-level items) is
never a finding. A pass 2 (a blocker or major only) re-checks only those items plus `scripts/checks.py`
(zoho-command-center) where the task has a task folder; a one-off script that already ran gets no QA pass.

QA readers keep their scope lock (they report; they never fix). The task tab may take a connected item a reader
named into its fix pass when it is small and reversible; its script re-checks it like any fix.

## 6. The read-only check (full path: every phase; fast path: once)

A read-only check that changes nothing, by a reader that never saw the build: a subagent run in the background (a
cheaper model such as Sonnet is allowed for this read-only reader, never for an L task; Codex `spawn_agent`;
Antigravity `invoke_subagent`, not a new conversation); without subagents, a new chat with the same brief. The chat
that built it never stands in. Its brief (fill the brackets):

> Read-only QA of [site] after [phase n (full path) | the build (fast path)]. Change nothing. Read
> `references/qa-reader.md` (only this part of the QA rules), `_figma/progress.json`, the phase checklist there
> (fast path: all of them) and the check's latest JSON in `_figma/qa/` (fast path: also the qa-fast lines in
> checks.md). Start from the numbers: every failing line there is a finding. Open images only for those failures
> (`_figma/qa/diff/`, the Figma render in `_figma/qa/figma/`), to say what differs. Then the checklist items the
> script can't measure. Then review the code the phase changed (`git diff` since the last phase gate; fast path: all
> the site's code) against the code checklist and the self-check output. Return findings first, one line each:
> severity (blocker, major, minor), page/section or file:line, what is wrong, what Figma or the rule says, what
> the site or code does. No style opinions beyond the rules. Check only the QA scope ([the plan's `QA scope:`
> line]); nothing outside it, never searched for; a serious or major one you happened to see in one line. At
> most 40 lines.
> Pass [1: the full run | 2: re-check of pass 1's blockers and majors only: IDs].
> QA size: [the full run (L): 1440, 768 and the phone, about 80 tool calls |
> a page or content on an existing template (S): 1440 and the phone, about 15 tool calls | a layout, template, CSS,
> header or footer change (M): 1440, 768 and the phone, about 40 tool calls]. Prove each check JSON, gate output and
> `Pass|Fail` line first; re-run only the risky, weak, visual and speed items and a sample (Proves, not repeats). After the findings, one line each:
> Decisions for the lead; Not checked (with any assumption the result rests on). No list of the files read.

It returns findings; the building chat adds them (`progress.py finding add`), merging duplicates. Full path: the
code review runs at every phase gate; fast path: once, over all the code.

- **Proves, not repeats**. First it proves the evidence it is given is real: the check's JSON in `_figma/qa/`, the code
  gates and self-check output, the phase's `Pass|Fail` lines: the output exists and says what is claimed. Weak
  evidence: no output, a check that cannot fail (a hard-coded pass, a compare that strips what it compares),
  output that does not match the line. Then it re-runs only the risky items (forms, payments, tracking, SEO tags,
  the live status), every weak line, the visual check and speed, and one or two strong lines of its own choosing
  as a sample. A sample that does not reproduce is a finding, and then it re-runs everything. Never a claim taken
  on trust.
- **Pass 2 only for a blocker or major**: it checks only pass 1's blockers and majors and what their fixes
  touched; never a new sweep. Something serious it notices (a broken page, a security hole) is one line first.
- **Decisions for the lead, not findings**. A `decided` finding or a decision in
  `_figma/plan.md` or the progress log logged before the QA pass started, and a wording, tone or other judgment
  item that breaks no rule, check or source line, go under "Decisions for the lead", one line each (what, where it
  is logged, what Figma or the task says): never a finding, no fix loop. Still a finding: a decision that breaks a
  hard rule, security, a form or the page; one logged after the pass started; Figma or task text not copied 1:1
  with no logged decision. The stop report carries them under its decisions.
- **Not checked**: the reply's "Not checked" line names what was not run and any assumption the result
  rests on (e.g. "live files judged from the page output"); no list of the files read.
- **What it re-runs with:** `node <kit>/scripts/check.mjs --base <url> --progress _figma/progress.json --responsive`
  (or `--route`, `--page` and `--section` for one item); exit 2 = could not run: its FIX line, never a look instead.
  The visual check is one scaled screenshot per page and width in the QA size, read once: is anything visibly
  broken; design parity is the check's rows, not the picture.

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
  no copied block over about 10 lines (zoho-command-center's `scripts/dup_check.py <changed files>` when installed,
  else read); one job per function or component; no option, wrapper or abstraction nobody asked for; comments say
  why, with no Figma node IDs or ticket tags.
- **Forms and email:** every form submits locally, validation and error states, thank-you redirect, the email arrives
  (local mail capture) with the right recipients and reply-to; a form Figma lacks in the kit's default layout
  (WordPress: the kit's `form-layout.mjs`); spam protection on; a tampered or oversized attribution value is cut or
  dropped; the auto-reply's value blocks only when set; the thank-you page (Next.js: the starter's `/thankyou/`)
  pushes one `generate_lead`. The lead email (a post from a page opened with
  `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST`, and a plain one): every lead form's lines of
  convert-to-wordpress's `references/forms-email.md` > The lead-email standard: pass/fail lines are in checks.md
  and pass, with their proof: WordPress the kit's `forms-check.py` and `lead_email_check.py` (the record in CFDB7);
  Next.js the starter's `lead-test.mjs` (`npm run test:lead`) and the landing-page skill's `form-check.mjs` result
  lines, then `lead_email_check.py` on a saved live test lead.
- **SEO, security, speed:** one H1 and heading order, titles and descriptions, canonicals, Open Graph, sitemap,
  robots, schema valid, thank-you noindex, 404 real; no secrets in code; headers and hardening; LCP image preloaded,
  images sized, fonts swap, little JS; local Lighthouse as a regression guard only.
- **Full QA (the loop):** all of the above over every route.
