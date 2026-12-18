# The progress page

One page shows the developer (and a lead or Command Center) what is happening and what is done: at the top, in large
type, Now (the step and the time it started), Next, anything waiting or blocked, and the time the page was rendered
("n min ago" while it is open); then phases, every page with its sections and their status, every QA finding with
its status, and a short log. It is rendered from `_figma/progress.json`, the single source of truth, which is also
what a resumed chat reads.

## Commands (`scripts/progress.py`, dir = `<project>/_figma`)

```
progress.py <dir> init --site "Example" --target wordpress --figma <figma url>
progress.py <dir> now "Home: hero" --next "Home: services"   # the Now/Next line; --waiting "..." --blocked "..."
progress.py <dir> page home --name "Home" --route / --sections header,hero,faq,footer --desktop 1:2 --mobile 3:4
progress.py <dir> set home hero building          # todo | building | built | checked | fixed
progress.py <dir> set '*' '*' checked             # after a clean full QA; keeps unbuilt and open-finding sections
progress.py <dir> phase pages doing               # plan | setup | pages | forms | seo | fix | qa | golive | live
progress.py <dir> finding add --severity major --page home --section hero --what "..." --expected 32 --measured 24
progress.py <dir> finding add ... --phase "qa run 2"   # in the QA-until-0 loop: name the run (default: the phase)
progress.py <dir> finding fix F-001 --how "gap 32, re-checked 1440 and 375"
progress.py <dir> finding decide F-002 --why "Figma frames disagree: 760 vs 776"
progress.py <dir> log "Header and footer built."
progress.py <dir> url https://claude.ai/artifact/... [--live]   # --live: the live page's link
progress.py <dir> status                          # summary for a resume
progress.py <dir> render                          # re-render only (the update time becomes now)
progress.py <dir> render --pushed                 # after the rows in progress-rows.json went to the database
progress.py <dir> render --refresh 30 --open      # tools without Artifacts: the local page, opened once
```

Every change re-renders `_figma/progress.html` and prints one line. One write per section (`set ... built`), one
per finding, one per phase change, one `now` per step: never more.

`now` replaces the whole line: Next, Waiting and Blocked are cleared unless given again. The same step again keeps
its start time. Write it when a step starts (a section, a QA run, a fix batch, waiting on the developer).

## Statuses

| Status | Means |
|---|---|
| `todo` | Not started |
| `building` | Being built now |
| `built` | Built and within the done standard by its own check |
| `checked` | QA passed on it (set after a clean full QA) |
| `fixed` | It had findings; all are fixed and re-checked (set by `finding fix` on its last open finding) |

A section with an open finding gets a red outline and "(n open)" on the page.

Findings are `open`, `fixed` (with how it was verified) or `decided` (kept on purpose, with why). The page lists
every finding: counts per status and per QA run (the finding's `phase`), open first by severity, fixed and decided
folded below.

## Publishing

- **When:** `progress.json` and `progress.html` update on every write (per section). The page is **published** at
  every unit end: the plan, each page built (its last section), each QA run collected, each fix batch, QA at 0,
  live; and at every stop (a checkpoint, waiting on the developer, paused, blocked). A page of 8 sections publishes
  once, not 8 times.
- **Before a long step** (a QA run, a full pixel run, a fix batch): write `now` first, publish, then start, so the
  page says what the chat is doing. A phase that runs for hours is many units, not one: a page that still shows
  this morning's open findings is wrong.
- **Where a stop goes:** lean Command Center (handoff.md `Mode: Command Center`): also under `## Stops` in the
  task's notes.md and on its `board.md` row, no parent message; Classic (`(classic)`) or a parent session: also
  upward.
- **Running, not stopped:** while the chat's own subagent works past the end of a turn (never a shell job: lean
  rule 9), the Now line reads `RUNNING, not stopped: <what>, started HH:MM; I continue by myself when it
  finishes.` (`progress.py <dir> now "RUNNING, not stopped: ..."`), the same words as the first line of the last
  message and the recap; the next status replaces it. A real stop (waiting on the developer, blocked, a checkpoint,
  a usage pause) never says RUNNING.
- **The title:** in the Claude desktop app the chat also keeps its state at the front of its own title
  (`set_session_title` with "self", one call per state change, the rest of the title unchanged; other tools:
  convert-to-wordpress's `references/agents.md` > Per tool): `▶ RUNNING | <title>` while its own subagent works,
  `⏸ WAITING on <who> | <title>` when it waits on the developer, Command Center or
  the client, `✋ BLOCKED | <title>`, `✓ DONE | <title>` at done (and in review). Never for anything else, never polling.
- **Claude (Artifact tool): the live page,** below. It updates itself; "publish" means push the rows.
- **Other tools (no Artifact):** the local page. Run `progress.py <dir> render --refresh 30 --open` once at the
  plan (the same flags as convert-to-wordpress's `render.py`): it opens `_figma/progress.html` in the default
  browser (self-contained: no requests; one tiny inline script shows "n min ago"), every later write re-renders it
  and the open tab reloads itself every 30 seconds, so publishing needs nothing more. A lead or Command Center reads
  `_figma/progress.json`. `--refresh 0` turns the reload off. Where Claude has no artifact database,
  publish `_figma/progress.html` once as a private artifact, save its link with `progress.py <dir> url <link>`,
  and republish the same file to that link at the moments above.
- The page is private: it lists pages, findings and the log, never passwords or keys.

## Context and checkpoints (SKILL.md rule 12)

Lean rule 8, in tokens, any window size. Check the context (the tool's own meter) before each section. Read the
context also after each helper or subagent returns and about every 10 tool calls inside one long step, not only
between plan steps; past 200k stop at the next safe point, even mid-step (helpers first reach a safe point).

- **Under 150k:** keep working. Never checkpoint earlier "to have room for the next step".
- **150k:** one heads-up line to the developer, then keep working: "Context <n>k: I stop and save past 200k."
- **Past 200k:** stop at the next safe point, a page or phase end when possible, else the next one inside the step
  (no half-done edit, upload, import or deploy; files saved; the site working; no subagent still working). No
  subagent works past 250k.
- **No meter** (for example Antigravity; `references/other-tools.md`): checkpoint at every page and phase end.

The checkpoint: write `_figma/checkpoint.md` (task, the go quoted, done so far, state, the exact next step: the
command, the page and section, the route, not "continue QA"); in a Command Center project also
`tasks/<ID>/checkpoint.md` and notes.md, and the task's board row. Publish the progress page, report CHECKPOINT, give
the developer the continue line and end the turn (no new work after it). The build continues in the SAME tab, never a
new tab or a chat under a chat:
- Command Center project: zoho-command-center's `references/context-watch.md` (the continue line `Continue task
  <ID>: read tasks/<ID>/checkpoint.md, then carry on.`, then the clear in this same tab).
- Otherwise: `⚠ Context 200k: checkpoint saved. Clear this chat (/clear), then paste: Continue the Figma build: read
  _figma/checkpoint.md, then carry on.`

`progress.json` and the checkpoint are enough to resume cold (SKILL.md > Start, Resuming).

## The live page (Claude, where the artifact database is there)

Every render also writes `_figma/progress-live.html` and `_figma/progress-rows.json` (`scripts/live.py`). Publish
the live page once, privately, with
`capabilities: {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}]}}`, and save its link with
`progress.py <dir> url <link> --live` (`"live_url"` in progress.json). From then on the open page updates itself.
The rows go to the database only when the page is published (> Publishing: unit ends and stops), not per step:

1. The `progress.py` write for the step (`now`, `set`, `finding`, `phase`, `log`): it renders and says how many
   database writes are waiting.
2. Send each batch in progress-rows.json with ArtifactData `batch` (url = live_url; at most 50 writes each; some
   hosts name the artifact database tools `db_write` and `db_list`). A write to a document listed in `"existing"`
   needs its version: one ArtifactData `list` of that collection gives every version; add it as `if_version`. A refused batch (someone else wrote, or the versions moved) writes nothing:
   list again, retry once.
3. Then `progress.py <dir> render --pushed`, so the next render sends only what changed.

A publish sends what changed since the last one (meta/now, the sections, the log lines). Republish the live page only when the skill's
page changes. Without the database (a local preview, another tool) the page shows the data of its last render.

| Collection / doc | Fields (the same as convert-to-wordpress 0.9.6) |
|---|---|
| `meta/now` | site, target, now, nowStarted, next, waiting, blocked, updated, static (the static page link) |
| `phases/<id>` | id, name, status (todo, doing, done), order |
| `items/<page>--<section>` | group (page name), page (slug), route, name (section slug), status, order |
| `findings/<id>` | ref, text, where (page/section), run (the finding's phase or QA run), severity, status |
| `log/L<hash>` | at, text (only added; the page shows the newest 30) |

progress.json stays the source of truth; the rows are made from it.

## progress.json shape

```json
{
 "site": "Example", "target": "wordpress", "figma": "https://www.figma.com/design/...", "url": "", "live_url": "",
 "updated": "...",
 "now": {"step": "Home: hero", "started": "2026-11-20T14:05+08:00"}, "next": "Home: services", "waiting": "",
 "blocked": "",
 "phases": [{"id": "plan", "name": "Plan", "status": "doing"}],
 "pages": [{"slug": "home", "name": "Home", "route": "/", "desktop": "1:2", "mobile": "3:4",
            "sections": [{"slug": "hero", "status": "todo"}]}],
 "findings": [{"id": "F-001", "severity": "major", "page": "home", "section": "hero", "what": "...",
               "expected": "...", "measured": "...", "phase": "pages", "status": "open", "note": "",
               "added": "...", "closed": ""}],
 "log": [{"at": "...", "text": "Started."}]
}
```

`updated` is the time of the last write or render, ISO with minutes. `now`, `next`, `waiting` and `blocked` (the same
keys as convert-to-wordpress's board), `live_url` and `refresh` (seconds, only when set) are optional; a file
without them still loads and renders. The live page's state lives next to it:
`progress-rows.json` (to push) and `progress-pushed.json` (what the database holds).

Other skills may render the same shape (for example a conversion skill's board): keep these keys stable, only add.
