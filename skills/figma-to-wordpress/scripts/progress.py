#!/usr/bin/env python3
"""Progress of a Figma build: what is happening now, pages x sections x status, phases, QA findings and a log.

The state lives in <dir>/progress.json (usually <project>/_figma). Every change re-renders <dir>/progress.html, a
self-contained page (no requests; one tiny inline script turns the update time into "n min ago") for any tool, and
the live page with its database writes (progress-live.html, progress-rows.json: live.py), which in Claude is
published once and then updates itself. Prints one short line per call.

  progress.py <dir> init --site "Example" --target wordpress [--figma URL] [--force]
  progress.py <dir> now "<step>" [--next "<step>"] [--waiting "<what>"] [--blocked "<what>"]
  progress.py <dir> page <slug> --name "Home" --route / --sections hero,services,faq [--desktop 1:2] [--mobile 3:4]
  progress.py <dir> set <page|*> <section|*> <todo|building|built|checked|fixed>
  progress.py <dir> phase <plan|setup|pages|forms|seo|fix|qa|golive|live> <todo|doing|done>
  progress.py <dir> finding add --severity major --page home --section hero --what "..." [--expected ..] [--measured ..]
  progress.py <dir> finding fix <F-001> --how "re-checked at 1440 and 375"
  progress.py <dir> finding decide <F-001> --why "Figma itself is inconsistent: ..."
  progress.py <dir> log "text"
  progress.py <dir> url <artifact url> [--live]   (--live: the live page's link)
  progress.py <dir> status            (summary: phases, counts, open findings, next section)
  progress.py <dir> render            (re-render the page; updated = now)
  progress.py <dir> render --pushed   (after the writes in progress-rows.json went through)
  progress.py <dir> render --refresh 30 --open   (tools without Artifacts: the local page, open in the browser)

--refresh N (5 or more; 0 turns it off) is kept in progress.json, so every later render adds a reload every N
seconds and an open tab shows each write without a click; --open opens progress.html once in the default browser.
The same flags as convert-to-wordpress's render.py.
"""
import argparse
import html
import json
import os
import sys
from datetime import datetime

if hasattr(sys.stdout, 'reconfigure'):  # a Windows pipe is cp1252: print any site name or step text
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live  # noqa: E402  (next to this file)

STATUSES = ['todo', 'building', 'built', 'checked', 'fixed']
PHASES = [
    ('plan', 'Plan'), ('setup', '1 Setup'), ('pages', '2 Pages'), ('forms', '3 Forms and email'),
    ('seo', '4 SEO, security, speed'), ('fix', 'Fix list'), ('qa', 'QA until 0'), ('golive', 'Go-live gate'),
    ('live', 'Live and report'),
]
PHASE_STATUSES = ['todo', 'doing', 'done']
SEVERITIES = ['blocker', 'major', 'minor']


def now():
    return datetime.now().astimezone().isoformat(timespec='minutes')


def fail(msg):
    print('ERROR: ' + msg)
    sys.exit(1)


def path(d, name):
    return os.path.join(d, name)


def load(d):
    p = path(d, 'progress.json')
    if not os.path.exists(p):
        fail(f'no progress.json in {d}: run "init" first')
    with open(p, encoding='utf-8') as f:
        data = json.load(f)
    data.setdefault('now', {'step': '', 'started': ''})  # 0.2.6 keys; a file made before still loads
    for k in ('next', 'waiting', 'blocked', 'live_url'):  # live_url: 0.2.7
        data.setdefault(k, '')
    return data


def save(d, data, line):
    data['updated'] = now()
    tmp = path(d, 'progress.json.tmp')
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
        f.write('\n')
    os.replace(tmp, path(d, 'progress.json'))
    n = render(d, data)
    print(line + (f' ({n} database writes to push)' if data.get('live_url') and n else ''))


def find_page(data, slug):
    for p in data['pages']:
        if p['slug'] == slug:
            return p
    fail(f'no page "{slug}" (pages: {", ".join(p["slug"] for p in data["pages"]) or "none"})')


def open_findings(data, page=None, section=None):
    return [f for f in data['findings'] if f['status'] == 'open'
            and (page is None or f.get('page') == page) and (section is None or f.get('section') == section)]


def counts(data):
    c = {s: 0 for s in STATUSES}
    for p in data['pages']:
        for s in p['sections']:
            c[s['status']] += 1
    return c


def next_section(data):
    for want in ('building', 'todo'):
        for p in data['pages']:
            for s in p['sections']:
                if s['status'] == want:
                    return f"{p['slug']}/{s['slug']} ({want})"
    return 'none'


# ---------- commands ----------

def cmd_init(a):
    os.makedirs(a.dir, exist_ok=True)
    if os.path.exists(path(a.dir, 'progress.json')) and not a.force:
        fail('progress.json exists; use --force to start over')
    data = {
        'site': a.site, 'target': a.target, 'figma': a.figma or '', 'url': '', 'live_url': '', 'updated': '',
        'now': {'step': 'Plan: inventory and plan', 'started': now()}, 'next': 'the plan OK', 'waiting': '',
        'blocked': '',
        'phases': [{'id': i, 'name': n, 'status': 'todo'} for i, n in PHASES],
        'pages': [], 'findings': [], 'log': [{'at': now(), 'text': 'Started.'}],
    }
    data['phases'][0]['status'] = 'doing'
    save(a.dir, data, f'OK init {a.site} ({a.target})')


def cmd_now(a):
    data = load(a.dir)
    step = a.step.strip()
    if not step:
        fail('the step is required: what the chat is doing now')
    if step != data['now'].get('step'):  # the same step again keeps its start time
        data['now'] = {'step': step, 'started': now()}
    data['next'], data['waiting'], data['blocked'] = a.next or '', a.waiting or '', a.blocked or ''
    save(a.dir, data, f'OK now: {step}' + (f'. Next: {a.next}' if a.next else ''))


def cmd_page(a):
    data = load(a.dir)
    sections = [s.strip() for s in (a.sections or '').split(',') if s.strip()]
    if not sections:
        fail('--sections needs at least one section slug')
    if len(set(sections)) != len(sections):
        fail('a section slug is listed twice')
    entry = {'slug': a.slug, 'name': a.name or a.slug, 'route': a.route or '', 'desktop': a.desktop or '',
             'mobile': a.mobile or '', 'sections': [{'slug': s, 'status': 'todo'} for s in sections]}
    old = next((p for p in data['pages'] if p['slug'] == a.slug), None)
    if old:
        keep = {s['slug']: s['status'] for s in old['sections']}
        for s in entry['sections']:
            s['status'] = keep.get(s['slug'], 'todo')
        data['pages'][data['pages'].index(old)] = entry
        verb = 'updated'
    else:
        data['pages'].append(entry)
        verb = 'added'
    save(a.dir, data, f'OK page {a.slug} {verb} ({len(sections)} sections)')


def cmd_set(a):
    if a.status not in STATUSES:
        fail(f'status must be one of {", ".join(STATUSES)}')
    data = load(a.dir)
    pages = data['pages'] if a.page == '*' else [find_page(data, a.page)]
    changed, skipped = 0, 0
    for p in pages:
        secs = p['sections'] if a.section == '*' else [s for s in p['sections'] if s['slug'] == a.section]
        if not secs and a.section != '*':
            fail(f'no section "{a.section}" on page "{p["slug"]}"')
        for s in secs:
            if a.status == 'checked' and (s['status'] in ('todo', 'building', 'fixed')
                                          or open_findings(data, p['slug'], s['slug'])):
                skipped += 1
                continue
            if s['status'] != a.status:
                s['status'] = a.status
                changed += 1
    extra = f', {skipped} kept (not built, already fixed, or open findings)' if skipped else ''
    save(a.dir, data, f'OK {changed} section(s) -> {a.status}{extra}. Next: {next_section(data)}')


def cmd_phase(a):
    if a.status not in PHASE_STATUSES:
        fail(f'phase status must be one of {", ".join(PHASE_STATUSES)}')
    data = load(a.dir)
    ph = next((p for p in data['phases'] if p['id'] == a.phase), None)
    if not ph:
        fail(f'no phase "{a.phase}" ({", ".join(i for i, _ in PHASES)})')
    ph['status'] = a.status
    data['log'].append({'at': now(), 'text': f'Phase {ph["name"]}: {a.status}.'})
    save(a.dir, data, f'OK phase {a.phase} -> {a.status}')


def cmd_finding(a):
    data = load(a.dir)
    if a.action == 'add':
        if a.severity not in SEVERITIES:
            fail(f'--severity must be one of {", ".join(SEVERITIES)}')
        if not a.what:
            fail('--what is required')
        if a.page:
            page = find_page(data, a.page)
            if a.section and a.section not in [s['slug'] for s in page['sections']]:
                fail(f'no section "{a.section}" on page "{a.page}"')
        for f in open_findings(data, a.page, a.section):
            if f['what'].strip().lower() == a.what.strip().lower():
                print(f'OK duplicate of {f["id"]}, not added')
                return
        fid = f'F-{len(data["findings"]) + 1:03d}'
        data['findings'].append({
            'id': fid, 'severity': a.severity, 'page': a.page or '', 'section': a.section or '', 'what': a.what,
            'expected': a.expected or '', 'measured': a.measured or '', 'phase': a.phase or current_phase(data),
            'status': 'open', 'note': '', 'added': now(), 'closed': '',
        })
        save(a.dir, data, f'OK {fid} added ({a.severity}). Open: {len(open_findings(data))}')
        return
    if not a.id:
        fail('finding id required')
    f = next((x for x in data['findings'] if x['id'] == a.id), None)
    if not f:
        fail(f'no finding {a.id}')
    note = a.how if a.action == 'fix' else a.why
    if not note:
        fail('--how is required to fix' if a.action == 'fix' else '--why is required to decide')
    f['status'] = 'fixed' if a.action == 'fix' else 'decided'
    f['note'], f['closed'] = note, now()
    if f['page'] and f['section'] and not open_findings(data, f['page'], f['section']):
        for p in data['pages']:
            for s in p['sections']:
                if p['slug'] == f['page'] and s['slug'] == f['section'] and s['status'] in ('built', 'checked'):
                    s['status'] = 'fixed'
    save(a.dir, data, f'OK {a.id} {f["status"]}. Open: {len(open_findings(data))}')


def current_phase(data):
    doing = [p['id'] for p in data['phases'] if p['status'] == 'doing']
    return doing[-1] if doing else ''


def cmd_log(a):
    data = load(a.dir)
    data['log'].append({'at': now(), 'text': a.text})
    save(a.dir, data, 'OK logged')


def cmd_url(a):
    data = load(a.dir)
    data['live_url' if a.live else 'url'] = a.url
    save(a.dir, data, f'OK {"live " if a.live else ""}page url saved: {a.url}')


def cmd_status(a):
    data = load(a.dir)
    c = counts(data)
    total = sum(c.values())
    phases = ' | '.join(f"{p['id']}:{p['status']}" for p in data['phases'])
    of = open_findings(data)
    sev = {s: sum(1 for f in of if f['severity'] == s) for s in SEVERITIES}
    print(f"{data['site']} ({data['target']}) updated {data['updated']}")
    if data['now']['step']:
        print(f"Now: {data['now']['step']} (started {data['now']['started'][11:16]})"
              + (f" | Next: {data['next']}" if data['next'] else ''))
    for k in ('waiting', 'blocked'):
        if data[k]:
            print(f'{k.title()}: {data[k]}')
    print(f'Phases: {phases}')
    print(f'Sections: {total} | ' + ' '.join(f'{k} {v}' for k, v in c.items()))
    print(f"Open findings: {len(of)} (blocker {sev['blocker']}, major {sev['major']}, minor {sev['minor']})")
    print(f'Next section: {next_section(data)}')
    print(f"Page: {data['url'] or 'not published yet'}")
    if data['live_url']:
        print(f"Live page: {data['live_url']}")
    if data['log']:
        print(f"Last log: {data['log'][-1]['at']} {data['log'][-1]['text']}")


def cmd_render(a):
    if a.pushed:
        load(a.dir)
        print(f'OK {live.mark_pushed(a.dir)} database writes marked as pushed')
        return
    data = load(a.dir)
    if a.refresh is not None:
        if a.refresh and a.refresh < 5:
            fail('--refresh needs seconds (5 or more), or 0 to turn it off')
        if a.refresh:
            data['refresh'] = a.refresh
        else:
            data.pop('refresh', None)
    save(a.dir, data, f'OK rendered {path(a.dir, "progress.html")}'
         + (f', reloads every {data["refresh"]} s' if data.get('refresh') else ''))
    if a.open:  # tools without a published page: the local file in the default browser
        import pathlib
        import webbrowser
        uri = pathlib.Path(os.path.abspath(path(a.dir, 'progress.html'))).as_uri()
        print(f'opened: {uri}' if webbrowser.open(uri) else f'open this in a browser: {uri}')


# ---------- the page ----------

CSS = """
:root{--bg:#f7f7f5;--card:#fff;--ink:#1c1c1a;--mute:#6b6b66;--line:#e4e3de;--todo:#d9d8d2;--building:#f2b84b;
--built:#5b8def;--checked:#3fa66b;--fixed:#2d8a8a;--open:#d9534f;--chipink:#fff}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#151514;--card:#1f1f1d;--ink:#ecebe6;
--mute:#a3a29b;--line:#34332f;--todo:#4a4944;--building:#c9962f;--built:#4a76c9;--checked:#2f8a56;--fixed:#2a7a7a;
--open:#c9473f}}
:root[data-theme="dark"]{--bg:#151514;--card:#1f1f1d;--ink:#ecebe6;--mute:#a3a29b;--line:#34332f;--todo:#4a4944;
--building:#c9962f;--built:#4a76c9;--checked:#2f8a56;--fixed:#2a7a7a;--open:#c9473f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 48px}h1{font-size:26px;margin:0 0 4px}
h2{font-size:18px;margin:28px 0 10px}.mute{color:var(--mute)}.card{background:var(--card);border:1px solid var(--line);
border-radius:10px;padding:14px 16px}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));
gap:10px;margin-top:16px}.stat b{display:block;font-size:24px}.phases{display:flex;flex-wrap:wrap;gap:6px}
.ph{padding:5px 10px;border-radius:999px;border:1px solid var(--line);font-size:13px}.ph-doing{border-color:
var(--building);font-weight:600}.ph-done{background:var(--checked);border-color:var(--checked);color:var(--chipink)}
.bar{display:flex;height:10px;border-radius:999px;overflow:hidden;background:var(--todo);margin-top:12px}
table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:8px 6px;border-top:1px solid var(--line);
vertical-align:top}th{font-size:13px;color:var(--mute);font-weight:500}.chips{display:flex;flex-wrap:wrap;gap:4px}
.chip{font-size:12px;padding:2px 8px;border-radius:999px;color:var(--chipink);white-space:nowrap}
.todo{background:var(--todo);color:var(--ink)}.building{background:var(--building);color:#1c1c1a}
.built{background:var(--built)}.checked{background:var(--checked)}.fixed{background:var(--fixed)}
.chip.has-open{outline:2px solid var(--open);outline-offset:1px}.sev{font-weight:600}.sev.blocker,.sev.major{
color:var(--open)}.legend{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}.scroll{overflow-x:auto}
ul.log{list-style:none;padding:0;margin:0}ul.log li{padding:4px 0;border-top:1px solid var(--line)}
.now{margin-top:14px;border-left:6px solid var(--building)}.now .big{font-size:22px;line-height:1.35}
.now .lbl{display:inline-block;min-width:64px;font-size:13px;color:var(--mute);text-transform:uppercase;
letter-spacing:.04em}.now .upd{font-size:20px;font-weight:600;margin-top:8px}.st{font-size:12px;padding:2px 8px;
border-radius:999px;color:var(--chipink);white-space:nowrap}.st.open{background:var(--open)}.st.fixed{
background:var(--fixed)}.st.decided{background:var(--todo);color:var(--ink)}.counts{display:flex;flex-wrap:wrap;
gap:8px;margin:0 0 10px}details summary{cursor:pointer;padding:8px 0}
@media (max-width:640px){td,th{padding:6px 4px}.hide-sm{display:none}.now .big{font-size:18px}}
"""
FSTATES = ('open', 'fixed', 'decided')
MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')
FHEAD = ('<tr><th>ID</th><th>Status</th><th>Severity</th><th class="hide-sm">QA run</th><th>Where</th>'
         '<th>What</th></tr>')
AGO = ("<script>(function(){var t=document.getElementById('ago'),d=new Date(t.getAttribute('data-at'));"
       "function f(){var m=Math.floor((Date.now()-d)/60000);if(isNaN(m)||m<0)return;t.textContent='('+(m<1?"
       "'just now':m<60?m+' min ago':Math.floor(m/60)+' h '+m%60+' min ago')+')'}f();setInterval(f,60000)})();"
       "</script>")


def e(s):
    return html.escape(str(s or ''))


def hm_time(stamp):
    """'2026-11-20T14:05+08:00' -> '20 Nov 2026 14:05'."""
    try:
        t = datetime.fromisoformat(stamp)
    except (TypeError, ValueError):
        return (stamp or '').replace('T', ' ')
    return f'{t.day} {MONTHS[t.month - 1]} {t.year} {t:%H:%M}'


def frow(f):
    st = f['status'] if f['status'] in FSTATES else 'open'
    notes = (('expected', 'Figma'), ('measured', 'Measured'), ('note', 'Fixed' if st == 'fixed' else 'Decided'))
    extra = ''.join(f'<br><span class="mute">{label}: {e(f.get(k))}</span>' for k, label in notes if f.get(k))
    return (f'<tr><td>{e(f["id"])}</td><td><span class="st {st}">{e(f["status"])}</span></td>'
            f'<td class="sev {e(f["severity"])}">{e(f["severity"])}</td><td class="hide-sm">{e(f["phase"])}</td>'
            f'<td>{e(f["page"])}{"/" + e(f["section"]) if f["section"] else ""}</td><td>{e(f["what"])}{extra}</td>'
            '</tr>')


def now_card(data):
    n = data['now']
    out = (f'<div class="big"><span class="lbl">Now</span> <b>{e(n["step"]) or "nothing written"}</b>'
           + (f' <span class="mute">started {e(n["started"][11:16])}</span>' if n['started'] else '') + '</div>'
           + (f'<div class="big"><span class="lbl">Next</span> {e(data["next"])}</div>' if data['next'] else ''))
    out += ''.join(f'<div><span class="lbl">{label}</span> {e(data[k])}</div>'
                   for k, label in (('waiting', 'Waiting'), ('blocked', 'Blocked'))
                   if data[k] and data[k].lower() not in ('nothing', 'none', 'no'))
    return out + (f'<div class="upd">Updated {e(hm_time(data["updated"]))} '
                  f'<span class="mute" id="ago" data-at="{e(data["updated"])}"></span></div>')


def render(d, data):
    c = counts(data)
    total = sum(c.values()) or 1
    of = open_findings(data)
    done = c['checked'] + c['fixed']
    bar = ''.join(f'<span class="{s}" style="width:{c[s] * 100 / total:.2f}%"></span>'
                  for s in ('fixed', 'checked', 'built', 'building'))
    phases = ''.join(f'<span class="ph ph-{p["status"]}">{e(p["name"])}</span>' for p in data['phases'])
    legend = ''.join(f'<span class="chip {s}">{s}</span>' for s in STATUSES)
    rows = []
    for p in data['pages']:
        chips = []
        for s in p['sections']:
            n = len(open_findings(data, p['slug'], s['slug']))
            mark = f' ({n} open)' if n else ''
            chips.append(f'<span class="chip {s["status"]}{" has-open" if n else ""}" '
                         f'title="{e(s["slug"])}: {s["status"]}{mark}">{e(s["slug"])}{mark}</span>')
        pdone = sum(1 for s in p['sections'] if s['status'] in ('checked', 'fixed'))
        rows.append(f'<tr><td><b>{e(p["name"])}</b><br><span class="mute">{e(p["route"])}</span></td>'
                    f'<td><div class="chips">{"".join(chips)}</div></td>'
                    f'<td class="hide-sm">{pdone}/{len(p["sections"])}</td></tr>')
    frows = ''.join(frow(f) for f in sorted(of, key=lambda f: SEVERITIES.index(f['severity'])
                                            if f['severity'] in SEVERITIES else 3))
    closed = [f for f in data['findings'] if f['status'] != 'open']
    crows = ''.join(frow(f) for f in closed)
    fcount = {s: sum(1 for f in data['findings'] if f['status'] == s) for s in FSTATES}
    fcounts = ' &middot; '.join(f'<span class="st {s}">{fcount[s]} {s}</span>' for s in FSTATES)
    runs = {}  # the phase or QA run that found each finding ("pages", "qa run 2"); first seen first
    for f in data['findings']:
        st = f['status'] if f['status'] in FSTATES else 'open'
        runs.setdefault(f['phase'] or '?', {s: 0 for s in FSTATES})[st] += 1
    run_rows = ''.join(f'<tr><td>{e(k)}</td><td>{sum(v.values())}</td><td>{v["open"]}</td><td>{v["fixed"]}</td>'
                       f'<td>{v["decided"]}</td></tr>' for k, v in runs.items())
    run_table = ('<table><tr><th>QA run</th><th>Found</th><th>Open</th><th>Fixed</th><th>Decided</th></tr>'
                 f'{run_rows}</table>' if run_rows else '')
    folded = (f'<details><summary>Fixed and decided ({len(closed)})</summary><table>{FHEAD}{crows}</table>'
              '</details>' if closed else '')
    log = ''.join(f'<li><span class="mute">{e(x["at"][:16].replace("T", " "))}</span> {e(x["text"])}</li>'
                  for x in reversed(data['log'][-25:]))
    title = f'{data["site"]} build progress'
    reload = f'<meta http-equiv="refresh" content="{int(data["refresh"])}">' if data.get('refresh') else ''
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{reload}<title>{e(title)}</title><style>{CSS}</style></head><body><main>
<h1>{e(title)}</h1>
<div class="mute">Target: {e(data["target"])}</div>
<div class="card now">{now_card(data)}</div>
<div class="stats">
<div class="card stat"><b>{done}/{sum(c.values())}</b>sections done</div>
<div class="card stat"><b>{c["building"] + c["built"]}</b>building or built</div>
<div class="card stat"><b>{c["todo"]}</b>to do</div>
<div class="card stat"><b>{len(of)}</b>open findings</div>
</div>
<div class="bar">{bar}</div>
<h2>Phases</h2><div class="phases">{phases}</div>
<h2>Pages and sections</h2><div class="legend">{legend}</div>
<div class="card scroll"><table><tr><th>Page</th><th>Sections</th><th class="hide-sm">Done</th></tr>
{''.join(rows) or '<tr><td colspan="3" class="mute">No pages yet.</td></tr>'}</table></div>
<h2>QA findings ({len(data["findings"])}): {len(of)} open</h2>
<div class="card scroll"><div class="counts">{fcounts}</div>
{run_table}
<h3>Open ({len(of)})</h3><table>{FHEAD}
{frows or '<tr><td colspan="6" class="mute">None open.</td></tr>'}</table>
{folded}</div>
<h2>Log</h2><div class="card"><ul class="log">{log}</ul></div>
</main>{AGO}</body></html>
"""
    with open(path(d, 'progress.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(page)
    return live.write(data, CSS, d)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('dir')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('init')
    p.add_argument('--site', required=True)
    p.add_argument('--target', choices=['wordpress', 'nextjs'], default='wordpress')
    p.add_argument('--figma')
    p.add_argument('--force', action='store_true')
    p = sub.add_parser('now')
    p.add_argument('step')
    for opt in ('--next', '--waiting', '--blocked'):
        p.add_argument(opt)
    p = sub.add_parser('page')
    p.add_argument('slug')
    for opt in ('--name', '--route', '--sections', '--desktop', '--mobile'):
        p.add_argument(opt)
    p = sub.add_parser('set')
    p.add_argument('page')
    p.add_argument('section')
    p.add_argument('status')
    p = sub.add_parser('phase')
    p.add_argument('phase')
    p.add_argument('status')
    p = sub.add_parser('finding')
    p.add_argument('action', choices=['add', 'fix', 'decide'])
    p.add_argument('id', nargs='?')
    for opt in ('--severity', '--page', '--section', '--what', '--expected', '--measured', '--phase', '--how',
                '--why'):
        p.add_argument(opt)
    p = sub.add_parser('log')
    p.add_argument('text')
    p = sub.add_parser('url')
    p.add_argument('url')
    p.add_argument('--live', action='store_true')
    sub.add_parser('status')
    p = sub.add_parser('render')
    p.add_argument('--pushed', action='store_true')
    p.add_argument('--refresh', type=int, metavar='SECONDS')
    p.add_argument('--open', action='store_true')
    a = ap.parse_args(argv)
    {'init': cmd_init, 'now': cmd_now, 'page': cmd_page, 'set': cmd_set, 'phase': cmd_phase, 'finding': cmd_finding,
     'log': cmd_log, 'url': cmd_url, 'status': cmd_status, 'render': cmd_render}[a.cmd](a)


if __name__ == '__main__':
    main()
