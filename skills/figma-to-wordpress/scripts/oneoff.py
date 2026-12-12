#!/usr/bin/env python3
"""The self-check of references/qa.md section 7 (it points here), in Python, so it runs in any shell (PowerShell,
cmd, Git Bash, a Mac or Linux terminal). Four searches: one-off values (`text-[19px]`, `bg-[#...]`) in .php, .js,
.jsx and .tsx; raw hex in .css outside the tokens file; Figma node IDs and ticket tags in code; PHPCS ignore
comments in .php. Skips node_modules, vendor, dist, build, .next and .git.

    python3 oneoff.py [dir]     the theme (WordPress) or the app (Next.js); default: the current folder

Prints every hit as file:line:[label] text, then one OK or FAIL line with the count. Each hit is fixed or kept with
a one-line reason in the report. A node ID is a Figma id named as one ("node 12:345", "node-id=12-345", an instance
id "I12:345;67:89") or a bare id in a comment; times, ratios ("aspect-[16:9]", "16:9"), IPs and ports are not
hits. A WordPress theme can use convert-to-wordpress's `scripts/report/text-check.py oneoff <theme>` instead (the
same searches for .php, .js and .css); this one also reads .jsx and .tsx and skips `.next`.

Exit 0 no hits, 1 hits (the gate fails until each is fixed or given its reason), 2 usage.
"""
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):  # a Windows pipe is cp1252: print any text the code holds
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SKIP_DIRS = {'node_modules', 'vendor', 'dist', 'build', '.next', '.git'}
CODE = ('.php', '.js', '.jsx', '.tsx')
SEARCHES = [  # (label, extensions, pattern, drop lines containing)
    ('one-off value', CODE, re.compile(r'[a-z]-\[(#|[0-9])'), None),
    ('raw hex', ('.css',), re.compile(r'#[0-9a-fA-F]{3,8}\b'), 'tokens'),
    ('node ID or ticket tag', CODE, None, None),  # node_ids() below
    ('phpcs ignore', ('.php',), re.compile(r'phpcs:ignore|phpcs:disable'), None),
]


NAMED_ID = re.compile(r'(?i)\b(?:node|figma|frame|layer)[\s_-]*(?:id)?[\s:=#-]*I?\d+[:-]\d+\b|\bI\d+:\d+(?:;\d+:\d+)+')
TICKET = re.compile(r'\b[A-Z][A-Z0-9]+-T[0-9]+\b')
BARE_ID = re.compile(r'(?<![\w.:\[/-])(\d{1,6}):(\d{1,6})(?![\w.:\]])')
COMMENT = re.compile(r'//|/\*|\{/\*|<!--|^\s*\*|^\s*#')
TIME = re.compile(r'^([01]?\d|2[0-3]):[0-5]\d$')


def node_ids(line):
    """True when the line holds a Figma node ID or a ticket tag (not a time, ratio, IP or port)."""
    if NAMED_ID.search(line) or TICKET.search(line):
        return True
    m = COMMENT.search(line)
    if not m:
        return False
    for b in BARE_ID.finditer(line[m.start():]):
        a, c = b.group(1), b.group(2)
        if TIME.match(b.group(0)) or (len(a) <= 2 and len(c) == 1):  # 10:30, 9:05, 16:9
            continue
        return True
    return False


def walk(root, exts):
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in sorted(files):
            if f.endswith(exts):
                yield os.path.join(d, f)


def scan(root):
    """Every hit as (relative path with /, line number, label, stripped text)."""
    hits = []
    for label, exts, pat, drop in SEARCHES:
        for f in walk(root, exts):
            with open(f, encoding='utf-8', errors='replace') as fh:
                for n, line in enumerate(fh, 1):
                    hit = pat.search(line) if pat else node_ids(line)
                    if hit and not (drop and drop in line):
                        hits.append((os.path.relpath(f, root).replace(os.sep, '/'), n, label, line.strip()))
    return hits


def main(argv):
    if len(argv) > 1 or (argv and argv[0] in ('-h', '--help')):
        print(__doc__)
        return 2
    root = argv[0] if argv else '.'
    if not os.path.isdir(root):
        print(f'FAIL oneoff: no folder {root}')
        return 2
    hits = scan(root)
    for rel, n, label, text in hits:
        print(f'{rel}:{n}:[{label}] {text}')
    if hits:
        print(f'FAIL oneoff: {len(hits)} hits; each one fixed or given a one-line reason in the report')
        return 1
    print('OK oneoff: 0 hits')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
