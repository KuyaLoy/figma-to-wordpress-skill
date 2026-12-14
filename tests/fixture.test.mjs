// check.mjs, responsive.mjs and baseline.mjs against a local fixture page with planted faults (needs Playwright: the project's,
// or the global one from `npm root -g`; skipped with a reason when neither is there). node --test tests/
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { start } from './fixture/server.mjs';
import { loadModule } from '../skills/figma-to-wordpress/scripts/responsive.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const SCRIPTS = path.join(here, '..', 'skills', 'figma-to-wordpress', 'scripts');
const pw = await loadModule('playwright');
const skip = pw ? false : 'Playwright not found in the project or npm root -g';

const run = (script, args) => new Promise((resolve) => {
  const p = spawn(process.execPath, [path.join(SCRIPTS, script), ...args], { cwd: os.tmpdir() });
  let out = '';
  p.stdout.on('data', (d) => { out += d; });
  p.stderr.on('data', (d) => { out += d; });
  p.on('close', (code) => resolve({ code, out }));
});
const tmp = (name) => fs.mkdtempSync(path.join(os.tmpdir(), `fig-${name}-`));
function specDir() {
  const d = tmp('spec');
  fs.writeFileSync(path.join(d, 'home--hero.md'), 'box@1440: w=1440 h=300\nel@1440: "Fixture" size=32 line=40\n');
  return d;
}

let site;
test.before(async () => { if (!skip) site = await start(); });
test.after(async () => { if (site) await site.close(); });

test('srcset image is not soft at DPR 2; a 1x image still is', { skip }, async () => {
  const r = await run('check.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--widths', '1440',
    '--sweep', '', '--spec-dir', specDir(), '--out', tmp('a'), '--no-shots']);
  assert.equal(r.code, 1, r.out);
  const json = JSON.parse(fs.readFileSync(r.out.match(/Full: (\S+\.json)/)[1], 'utf8'));
  const issues = json.routes[0].widths['1440'].issues.join('\n');
  assert.doesNotMatch(issues, /soft at DPR 2: img-(800|1600)/);
  assert.match(issues, /soft at DPR 2: img-400\.png/);
});

test('a section without a spec or render fails with a named reason', { skip }, async () => {
  const out = tmp('b');
  const r = await run('check.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--widths', '1440',
    '--sweep', '', '--spec-dir', specDir(), '--out', out, '--no-shots']);
  const issues = JSON.parse(fs.readFileSync(path.join(out, fs.readdirSync(out).find((f) => f.startsWith('check-'))), 'utf8'))
    .routes[0].widths['1440'].issues.join('\n');
  assert.match(issues, /section wide: no spec and no render/);
  assert.equal(r.code, 1);
});

test('a missing render and a missing data-section fail with a named reason', { skip }, async () => {
  const out = tmp('c');
  fs.mkdirSync(path.join(out, 'figma'), { recursive: true });
  fs.writeFileSync(path.join(out, 'figma', 'home--hero@1440.png'), '');
  const progress = path.join(out, 'progress.json');
  fs.writeFileSync(progress, JSON.stringify({ pages: [{ slug: 'home', route: '/', sections: [
    { slug: 'hero', status: 'built' }, { slug: 'ghost', status: 'built' }, { slug: 'later', status: 'todo' }] }] }));
  const spec = specDir();
  fs.writeFileSync(path.join(spec, 'home--soft.md'), 'box@1440: w=1440 h=50\nel@1440: img w=400\n');
  const r = await run('check.mjs', ['--base', site.base, '--progress', progress, '--widths', '1440', '--sweep', '',
    '--spec-dir', spec, '--out', out, '--no-shots']);
  const issues = JSON.parse(fs.readFileSync(path.join(out, fs.readdirSync(out).find((f) => f.startsWith('check-'))), 'utf8'))
    .routes[0].widths['1440'].issues.join('\n');
  assert.match(issues, /section soft: no render at 1440/);
  assert.match(issues, /section ghost: in progress\.json, no data-section on the page/);
  assert.doesNotMatch(issues, /section later:/);
  assert.equal(r.code, 1);
});

test('--section scopes overflow and console errors to the section', { skip }, async () => {
  const r = await run('check.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--section', 'hero',
    '--widths', '1440', '--sweep', '', '--spec-dir', specDir(), '--out', tmp('d'), '--no-shots']);
  assert.equal(r.code, 0, r.out);
  assert.match(r.out, /outside section hero: \d+ not counted/);
});

test('responsive.mjs finds overflow, clipped text, a tiny tap target and low contrast over an image', { skip }, async () => {
  const out = tmp('e');
  const r = await run('responsive.mjs', ['--base', site.base, '--route', '/', '--widths', '1440', '--out', out]);
  assert.equal(r.code, 1, r.out);
  assert.match(r.out, /FAIL \/ @1440 overflow: .*div\.too-wide/);
  assert.match(r.out, /FAIL \/ @1440 clipped: \[clip\] p\.cut/);
  assert.match(r.out, /FAIL \/ @1440 tap: \[tap\] a\.tiny 10x10/);
  assert.doesNotMatch(r.out, /tap: \[tap\] a /);
  assert.match(r.out, /FAIL \/ @1440 contrast: \[photo\] p\.low \d/);
  const json = JSON.parse(fs.readFileSync(path.join(out, 'responsive.json'), 'utf8'));
  assert.equal(json.tool, 'responsive');
  assert.ok(json.rows.every((x) => 'route' in x && 'width' in x && 'check' in x && 'pass' in x));
});

test('responsive.mjs --section keeps only that section', { skip }, async () => {
  const r = await run('responsive.mjs', ['--base', site.base, '--route', '/', '--widths', '1440', '--section', 'hero',
    '--out', tmp('f')]);
  assert.equal(r.code, 0, r.out);
});

test('check.mjs --responsive runs responsive.mjs', { skip }, async () => {
  const r = await run('check.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--widths', '1440',
    '--sweep', '', '--spec-dir', specDir(), '--out', tmp('g'), '--no-shots', '--responsive']);
  assert.match(r.out, /responsive: 1 route\(s\) x 1440/);
  assert.equal(r.code, 1);
});

test('baseline.mjs writes the original\'s numbers as spec lines check.mjs reads', { skip }, async () => {
  const spec = tmp('base');
  const out = tmp('baseout');
  const r = await run('baseline.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--widths', '1440',
    '--spec-dir', spec, '--out', out, '--renders']);
  assert.equal(r.code, 0, r.out);
  assert.match(r.out, /^OK baseline: \d+ section spec\(s\)/m);
  const hero = fs.readFileSync(path.join(spec, 'home--hero.md'), 'utf8');
  assert.match(hero, /^box@1440: w=1440 h=300$/m);
  assert.match(hero, /^el@1440: "Fixture" font=Arial size=32 weight=700 line=40 tracking=0 color=#000000$/m);
  assert.match(hero, /^el@1440: img\[alt="srcset"\] w=400 h=50 fit=fill pos="50% 50%"$/m);
  assert.ok(fs.statSync(path.join(out, 'figma', 'home--hero@1440.png')).size > 0, 'the render for the pixel diff');
  // The same page passes against its own numbers; the changed page fails on the heading, with both values.
  const same = await run('check.mjs', ['--base', site.base, '--route', '/', '--page', 'home', '--section', 'hero',
    '--widths', '1440', '--sweep', '', '--spec-dir', spec, '--out', tmp('same'), '--no-shots', '--no-pixel']);
  assert.equal(same.code, 0, same.out);
  const after = tmp('after');
  const changed = await run('check.mjs', ['--base', site.base, '--route', '/changed', '--page', 'home', '--section',
    'hero', '--widths', '1440', '--sweep', '', '--spec-dir', spec, '--out', after, '--no-shots', '--no-pixel']);
  assert.equal(changed.code, 1, changed.out);
  const issues = JSON.parse(fs.readFileSync(path.join(after, fs.readdirSync(after).find((f) => f.startsWith('check-'))),
    'utf8')).routes[0].widths['1440'].issues.join('\n');
  assert.match(issues, /size 40px \(Figma 32px\)/);
  assert.match(issues, /line 48px \(Figma 40px\)/);
});

test('baseline.mjs exits 1 on a page without data-section, 2 with a FIX line when it cannot run', { skip }, async () => {
  const none = await run('baseline.mjs', ['--base', site.base, '--route', '/plain', '--page', 'home', '--widths',
    '1440', '--spec-dir', tmp('none'), '--out', tmp('noneout')]);
  assert.equal(none.code, 1, none.out);
  assert.match(none.out, /^FAIL no \[data-section\]/m);
  const down = await run('baseline.mjs', ['--base', 'http://127.0.0.1:9', '--route', '/', '--page', 'home', '--widths',
    '1440', '--spec-dir', tmp('down'), '--out', tmp('downout')]);
  assert.equal(down.code, 2, down.out);
  assert.match(down.out, /^FIX: /m);
});

test('exit 2 with a FIX line when no page loads', { skip: !pw && 'Playwright not installed' }, async () => {
  const r = await new Promise((resolve) => {
    const p = spawn(process.execPath, [path.join(SCRIPTS, 'responsive.mjs'), '--base', 'http://127.0.0.1:9', '--route', '/',
      '--widths', '390', '--out', tmp('noload')]);
    let out = '';
    p.stdout.on('data', (d) => { out += d; });
    p.on('close', (code) => resolve({ code, out }));
  });
  assert.equal(r.code, 2);
  assert.match(r.out, /^FIX: no page loaded/m);
});

test('exit 2 with a FIX line when Playwright cannot be found', async () => {
  const r = await new Promise((resolve) => {
    const p = spawn(process.execPath, [path.join(SCRIPTS, 'responsive.mjs'), '--base', 'http://127.0.0.1:9', '--route', '/'],
      { cwd: os.tmpdir(), env: { ...process.env, PATH: '', Path: '', npm_config_prefix: tmp('none') } });
    let out = '';
    p.stdout.on('data', (d) => { out += d; });
    p.on('close', (code) => resolve({ code, out }));
  });
  if (pw && !/Playwright not found/.test(r.out)) return; // found by this script's own folder: nothing to prove here
  assert.equal(r.code, 2);
  assert.match(r.out, /^FIX: /m);
});
