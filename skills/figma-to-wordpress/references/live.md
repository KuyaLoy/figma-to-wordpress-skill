# Live: the launch, the leads portal, live QA and the report

Read this after the developer's go-live gate (SKILL.md > Live and the report). Before the gate, the pre-launch part
of the report uses > The report.

## The launch per target

- **WordPress:** follow convert-to-wordpress's launch steps (backup, package, move, checks, rollback) and its plugin
  list per environment, the one list (`references/wordpress.md` > Live): live gets exactly that list, staging the
  three core plugins and none of the live list; its `plugin-check.py` proves it. After live QA is at 0 and the
  report is done, Duplicator is deleted (`--done --files`). The developer types every live password and licence
  key.
- **Nova (WordPress):** at go-live, convert-to-wordpress's `scripts/report/nova-ready.py` on the live address; the
  go-live report says "Nova: <lead> connects and confirms." Never install Nova or say it is connected.
- **Next.js:** deploy where the task says (Vercel unless it names a host); environment variables typed by the
  developer in the host's settings; the domain and redirects as the task says.
- **Leads:** by email (with their attribution) and, on WordPress, CFDB7. A site without a lead form says so in the
  plan. Leads portal: only if the settings name a Leads portal: `references/leads-portal.md`.
- **Live QA:** `check.mjs` on the live address over every route; forms with one real test lead each, named
  `TEST <developer> - please ignore`, after the developer agrees, each reaching the email; one of them sent from a
  page opened with `?utm_source=google&utm_medium=cpc&utm_campaign=Test&gclid=TEST` shows "Paid Search (Google
  Ads)", the intent line and both sections (WordPress: in CFDB7 and the app the profile's connector plugin feeds), a
  plain visit "Direct"; both emails and the footer show the agency badge, linked (WordPress: the
  kit's `live-qa.py` check 11); the auto-reply's value blocks only when set; tracking and the conversion
  (`generate_lead`) fire; nothing from
  local left (search engines allowed, debug off, no `_figma/` or private files reachable, the long content test
  pages removed: `references/qa.md`).

## The report

`_figma/report.md`, standing alone: **DONE** first; what was built (pages, sections, forms); how it was verified
(QA rounds, final 0, routes and widths checked, the pass marks used, live checks); what is not verified, with any
assumption the result rests on (no list of the files read); decisions and defaults taken (the reader's "Decisions
for the lead" and "Seen after pass 1" lines among them);
design gaps built from the design system; image edits made; what the client must supply or do (copy marked TBC,
DNS, logins); rollback location; "Connected fixes" (connected work done after the go, `references/qa.md` section
13); "Findings (not touched)". A Zoho task gets a short completion comment, shown as a
draft first: in a Command Center task tab the tab posts it (with the status change and any client email), each only
on the lead's OK typed in that tab on that draft (zoho-command-center's Worker rules); elsewhere the developer posts
it.
