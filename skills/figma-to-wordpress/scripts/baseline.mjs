#!/usr/bin/env node
// baseline.mjs: measures the original page (the page before a change, or any page the build must keep looking like),
// section by section, and writes its numbers as spec lines check.mjs reads, so the look check after the change
// compares numbers, not a screenshot by eye. landing-page's baseline.mjs with spec lines added: the same capture
// (DPR 2, check.mjs's viewport, motion off, lazy images loaded, fonts ready) and the same Playwright lookup.
// Needs Playwright: the project's, else the global one (`npm root -g`); exit 2 prints a FIX line.
//
//   node baseline.mjs --base http://localhost:8080 --route / --page home [--spec-dir _figma/baseline]
//                     [--out _figma/qa] [--widths 1440,375] [--renders]
//
// Writes <spec-dir>/<page>--<section>.md per [data-section="<slug>"]: box@W, and el@W lines for every heading, each
// button, one line per other text style and every image (font, size, weight, line, tracking, colour; background,
// radius and box for buttons; box, fit and crop for images). Then: check.mjs --spec-dir <spec-dir>.
// --renders also writes <out>/figma/<page>--<section>@<W>.png (check.mjs's pixel diff, at most 2% by default).
// Exit code: 0 specs written, 1 no data-section found, 2 the run could not start.
import fs from 'node:fs';
import { execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const MAX_LINES = 16; // el lines per section and width: headings, buttons, text styles, images, in that order

export function parseArgs(argv) {
  const a = { base: '', route: '/', page: '', out: '_figma/qa', specDir: '_figma/baseline', widths: '1440,375',
    renders: false };
  for (let i = 0; i < argv.length; i += 1) {
    const k = argv[i];
    const v = () => argv[++i] ?? '';
    if (k === '--base') a.base = v();
    else if (k === '--route') a.route = v();
    else if (k === '--page') a.page = v();
    else if (k === '--out') a.out = v();
    else if (k === '--spec-dir') a.specDir = v();
    else if (k === '--widths') a.widths = v();
    else if (k === '--renders') a.renders = true;
    else if (k === '--help' || k === '-h') a.help = true;
  }
  // Git Bash turns a route like "/about/" into "C:/Program Files/Git/about/": take it back.
  const m = a.route.match(/^[A-Za-z]:[\\/].*?[\\/]Git([\\/].*)$/);
  if (m) a.route = m[1].replace(/\\/g, '/');
  return a;
}

// Playwright: the project's, then the global one (`npm root -g`), then this script's own folder.
const FIX = 'FIX: npm i -g playwright && npx playwright install chromium (or npm i -D playwright in the project)';
async function loadPlaywright() {
  const tries = [() => createRequire(path.join(process.cwd(), 'package.json')).resolve('playwright'), () => {
    const root = execSync('npm root -g', { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
    return createRequire(path.join(root, 'noop.js')).resolve('playwright');
  }];
  for (const t of tries) {
    try { const m = await import(pathToFileURL(t()).href); return m.default ?? m; } catch { /* next */ }
  }
  try { const m = await import('playwright'); return m.default ?? m; } catch { return null; }
}

const STABLE_CSS = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}';

async function stabilise(page) {
  await page.addStyleTag({ content: STABLE_CSS });
  await page.evaluate(async () => {
    for (const img of document.images) if (img.loading === 'lazy') img.loading = 'eager';
    await Promise.all([...document.images].map((i) => (i.complete ? null : i.decode().catch(() => null))));
    if (document.fonts) await document.fonts.ready;
  });
}

// [r, g, b, a] to #rrggbb, or #rrggbbaa when not opaque (check.mjs's hexToRgba reads both).
export function hex(rgba) {
  const h = (n) => Math.max(0, Math.min(255, Math.round(n))).toString(16).padStart(2, '0');
  const [r, g, b, a = 1] = rgba;
  return `#${h(r)}${h(g)}${h(b)}${a < 1 ? h(a * 255) : ''}`;
}

const num = (v) => String(Math.round(v * 100) / 100);
const quote = (s) => (/\s/.test(s) ? `"${s}"` : s);

// One measured item to its spec line: el@<W>: <"text" or selector> key=value ...
export function specLine(width, item) {
  const g = item.got;
  const target = item.target.text !== undefined ? `"${item.target.text}"` : item.target.css;
  const p = [];
  if (item.kind !== 'image') {
    p.push(`font=${quote(g.font)}`, `size=${num(g.size)}`, `weight=${g.weight}`);
    if (g.line !== null && g.line !== undefined) p.push(`line=${num(g.line)}`);
    p.push(`tracking=${num(g.tracking || 0)}`);
    if (g.color) p.push(`color=${hex(g.color)}`);
  }
  if (item.kind === 'button') {
    if (g.bg && g.bg[3] > 0) p.push(`bg=${hex(g.bg)}`);
    if (g.radius > 0) p.push(`radius=${num(g.radius)}`);
  }
  if (item.kind === 'button' || item.kind === 'image') p.push(`w=${num(g.w)}`, `h=${num(g.h)}`);
  if (item.kind === 'image') {
    p.push(`fit=${g.fit}`, `pos="${g.pos}"`);
    if (g.radius > 0) p.push(`radius=${num(g.radius)}`);
  }
  return `el@${width}: ${target} ${p.join(' ')}`;
}

// The spec file for one section: a header, then box@W and el@W lines per width.
export function specFile(page, slug, url, byWidth) {
  const lines = [`# ${page} / ${slug}: the original's numbers from ${url} (scripts/baseline.mjs), not Figma values`];
  for (const [w, s] of Object.entries(byWidth)) {
    lines.push(`box@${w}: w=${num(s.box.w)} h=${num(s.box.h)}`);
    for (const item of s.items) lines.push(specLine(w, item));
  }
  return `${lines.join('\n')}\n`;
}

// Runs inside the page: one section's box and the items worth a spec line, measured like check.mjs's measure().
function collect({ section, max }) {
  const root = document.querySelector(`[data-section="${CSS.escape(section)}"]`);
  if (!root) return null;
  const norm = (s) => s.replace(/\s+/g, ' ').trim();
  const shown = (el) => {
    const b = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return b.width > 0 && b.height > 0 && cs.visibility !== 'hidden' && Number(cs.opacity) > 0;
  };
  // check.mjs finds "quoted text" as the innermost element whose text starts with it: keep it only when that is el.
  const byText = (want) => {
    const hits = [...root.querySelectorAll('*')].filter((e) => norm(e.textContent).startsWith(want));
    return hits.find((e) => ![...e.children].some((c) => norm(c.textContent).startsWith(want))) || null;
  };
  const pathSel = (el) => {
    const parts = [];
    for (let e = el; e && e !== root; e = e.parentElement) {
      parts.unshift(`${e.tagName.toLowerCase()}:nth-child(${[...e.parentElement.children].indexOf(e) + 1})`);
    }
    return `:scope > ${parts.join(' > ')}`;
  };
  const textTarget = (el) => {
    let t = norm(el.textContent).split('"')[0];
    if (t.length > 40) t = t.slice(0, 40).replace(/\s+\S*$/, '') || t.slice(0, 40); // whole words
    t = t.trim();
    return t && byText(t) === el ? { text: t } : { css: pathSel(el) };
  };
  const imgTarget = (el) => {
    const alt = el.getAttribute('alt') || '';
    const sel = `${el.tagName.toLowerCase()}[alt="${alt}"]`;
    return alt && !/["\]\\]/.test(alt) && root.querySelectorAll(sel).length === 1 ? { css: sel } : { css: pathSel(el) };
  };
  const rgba = (v) => {
    const m = /rgba?\(([^)]+)\)/.exec(v || '');
    if (!m) return null;
    const p = m[1].split(/[\s,/]+/).filter(Boolean).map(Number);
    return [p[0], p[1], p[2], p[3] ?? 1];
  };
  const got = (el) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const px = (v) => (v === 'normal' ? null : parseFloat(v));
    return {
      font: cs.fontFamily.split(',')[0].trim().replace(/["']/g, ''), size: parseFloat(cs.fontSize),
      weight: Number(cs.fontWeight), line: cs.lineHeight === 'normal' ? null : px(cs.lineHeight),
      tracking: cs.letterSpacing === 'normal' ? 0 : px(cs.letterSpacing), color: rgba(cs.color),
      bg: rgba(cs.backgroundColor), w: Math.round(r.width * 10) / 10, h: Math.round(r.height * 10) / 10,
      fit: cs.objectFit, pos: cs.objectPosition, radius: parseFloat(cs.borderTopLeftRadius),
    };
  };
  const items = [];
  const used = new Set();
  const styles = new Set();
  const add = (el, kind) => {
    if (items.length >= max || used.has(el) || !shown(el)) return;
    if ((kind === 'text' || kind === 'heading' || kind === 'button') && !norm(el.textContent)) return;
    const g = got(el);
    const key = [g.font, g.size, g.weight, g.line, g.color && g.color.join()].join('|');
    if (kind === 'text' && styles.has(key)) return; // one line per other text style
    used.add(el);
    styles.add(key);
    items.push({ kind, target: kind === 'image' ? imgTarget(el) : textTarget(el), got: g });
  };
  root.querySelectorAll('h1,h2,h3,h4,h5,h6').forEach((el) => add(el, 'heading'));
  root.querySelectorAll('button,[role="button"],a[class*="btn"],a[class*="button"]').forEach((el) => add(el, 'button'));
  root.querySelectorAll('p,li,blockquote,label,a').forEach((el) => add(el, 'text'));
  root.querySelectorAll('img,video').forEach((el) => add(el, 'image'));
  const b = root.getBoundingClientRect();
  return { box: { w: Math.round(b.width * 10) / 10, h: Math.round(b.height * 10) / 10 }, items };
}

async function main() {
  const a = parseArgs(process.argv.slice(2));
  if (a.help || !a.base || !a.page) {
    console.log('Usage: node baseline.mjs --base <url> --route <path> --page <slug> [--spec-dir _figma/baseline] '
      + '[--out _figma/qa] [--widths 1440,375] [--renders]');
    process.exit(a.help ? 0 : 2);
  }
  const pw = await loadPlaywright();
  if (!pw) {
    console.log('ERROR: Playwright not found (the project, then npm root -g).');
    console.log(FIX);
    process.exit(2);
  }
  let browser;
  try {
    browser = await pw.chromium.launch();
  } catch {
    try {
      browser = await pw.chromium.launch({ channel: 'chrome' });
    } catch {
      console.log('ERROR: no browser for Playwright.');
      console.log('FIX: npx playwright install chromium');
      process.exit(2);
    }
  }

  const url = new URL(a.route, a.base).href;
  const specs = {};
  const renders = [];
  const shotDir = path.join(a.out, 'figma');
  try {
    for (const w of a.widths.split(',').map(Number).filter(Boolean)) {
      const ctx = await browser.newContext({ viewport: { width: w, height: w < 768 ? 812 : 900 }, deviceScaleFactor: 2 });
      const page = await ctx.newPage();
      let res = null;
      try {
        res = await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 });
      } catch { /* reported below */ }
      if (!res || res.status() >= 400) {
        console.log(`ERROR: ${url} answered ${res ? res.status() : 'nothing'}`);
        console.log(`FIX: start the original site and check --base ${a.base} and --route ${a.route}`);
        await browser.close();
        process.exit(2);
      }
      await stabilise(page);
      const slugs = await page.$$eval('[data-section]', (els) => [...new Set(els.map((e) => e.getAttribute('data-section')))]);
      for (const slug of slugs) {
        const s = await page.evaluate(collect, { section: slug, max: MAX_LINES });
        if (s) (specs[slug] ||= {})[w] = s;
        if (a.renders) {
          fs.mkdirSync(shotDir, { recursive: true });
          const file = path.join(shotDir, `${a.page}--${slug}@${w}.png`);
          const shot = await page.locator(`[data-section="${slug}"]`).first().screenshot({ scale: 'css', type: 'png' });
          fs.writeFileSync(file, shot);
          renders.push(file);
        }
      }
      await ctx.close();
    }
  } finally {
    await browser.close();
  }
  const slugs = Object.keys(specs);
  if (!slugs.length) {
    console.log(`FAIL no [data-section] on ${url}: mark each section root first (references/qa.md section 2).`);
    process.exit(1);
  }
  fs.mkdirSync(a.specDir, { recursive: true });
  for (const slug of slugs) {
    fs.writeFileSync(path.join(a.specDir, `${a.page}--${slug}.md`), specFile(a.page, slug, url, specs[slug]));
  }
  console.log(`OK baseline: ${slugs.length} section spec(s) in ${a.specDir} (${a.page}, ${a.widths})`
    + `${renders.length ? `, ${renders.length} render(s) in ${shotDir}` : ''}. Next: check.mjs --spec-dir ${a.specDir}`);
}

// Run only as a script (a junction or symlink path ends the same way), never on import by the tests.
if (process.argv[1]?.replace(/\\/g, '/').endsWith('/baseline.mjs')) main();
