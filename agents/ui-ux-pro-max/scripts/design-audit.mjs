#!/usr/bin/env node
/**
 * design-audit.mjs — standalone, MCP-free 6-viewport visual & WCAG heuristic audit.
 *
 * Adapted for d:\Projects\Agents\agents\ui-ux-pro-max\:
 * - Reuses playwright-core from cwd, local node_modules, or scroll-craft on D:
 *   (no duplicate browser download).
 * - Auto-detects Windows Chrome / Edge (or PW_EXECUTABLE_PATH / SCROLLCRAFT_CHROME).
 *
 * Usage:
 *   node d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs --url http://localhost:3000 [--out audit-output]
 *   node d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs --file ./index.html [--out audit-output]
 */
import fs from 'node:fs';
import { mkdir, writeFile } from 'node:fs/promises';
import { createRequire } from 'node:module';
import path, { resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const AGENT_ROOT = path.resolve(SCRIPT_DIR, '..');
const SCROLLCRAFT_SCRIPTS = 'd:\\Projects\\Agents\\agents\\scroll-craft\\scripts';
const D_TMP = path.join(AGENT_ROOT, '.tmp');

if (!fs.existsSync(D_TMP)) fs.mkdirSync(D_TMP, { recursive: true });
if ((process.env.TEMP || '').toUpperCase().startsWith('C:') || !process.env.TEMP) {
  process.env.TEMP = D_TMP;
  process.env.TMP = D_TMP;
}

let chromium;
for (const base of [process.cwd(), SCRIPT_DIR, SCROLLCRAFT_SCRIPTS]) {
  try {
    ({ chromium } = createRequire(path.join(base, 'package.json'))('playwright-core'));
    break;
  } catch {
    try {
      ({ chromium } = createRequire(path.join(base, 'package.json'))('playwright'));
      break;
    } catch { /* try next */ }
  }
}
if (!chromium) {
  console.error(
    'playwright-core/playwright not found in cwd, ui-ux-pro-max/scripts, or scroll-craft/scripts.\n' +
    'Run `npm i playwright-core` in your project or check d:\\Projects\\Agents\\agents\\scroll-craft\\scripts.'
  );
  process.exit(1);
}

const VIEWPORTS = [
  { name: 'mobile-360', width: 360, height: 800 },
  { name: 'mobile-390', width: 390, height: 844 },
  { name: 'tablet-768', width: 768, height: 1024 },
  { name: 'laptop-1024', width: 1024, height: 768 },
  { name: 'desktop-1440', width: 1440, height: 900 },
  { name: 'wide-1920', width: 1920, height: 1080 },
];

function parseArgs(argv) {
  const args = { out: 'audit-output' };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--url') args.url = argv[++i];
    else if (a === '--file') args.file = argv[++i];
    else if (a === '--out') args.out = argv[++i];
    else if (a === '--executable') args.executable = argv[++i];
    else if (a === '--help' || a === '-h') {
      console.log('Usage: node design-audit.mjs (--url <http...> | --file <path>) [--out audit-output] [--executable <chrome.exe>]');
      process.exit(0);
    }
  }
  if (!args.url && !args.file) {
    console.error('Provide --url <http…> or --file <path>');
    process.exit(1);
  }
  return args;
}

function resolveBrowserExecutable(explicit) {
  const candidates = [
    explicit,
    process.env.PW_EXECUTABLE_PATH,
    process.env.SCROLLCRAFT_CHROME,
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
    process.env.LOCALAPPDATA && `${process.env.LOCALAPPDATA}/Google/Chrome/Application/chrome.exe`,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
    '/opt/pw-browsers/chromium',
  ];
  return candidates.find((p) => p && fs.existsSync(p));
}

function inPageChecks() {
  const findings = [];
  const push = (severity, check, message, detail) =>
    findings.push({ severity, check, message, detail });

  const vw = window.innerWidth;

  // 1. Horizontal overflow
  const docW = document.documentElement.scrollWidth;
  if (docW > vw + 1) {
    const wide = [...document.querySelectorAll('*')]
      .filter((el) => el.getBoundingClientRect().right > vw + 1)
      .slice(0, 5)
      .map((el) => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/)[0] : ''));
    push('high', 'horizontal-overflow', `Page is ${docW}px wide at ${vw}px viewport (horizontal scroll).`, wide.join(', '));
  }

  // 2. Unsized media (CLS risk) + missing alt
  const imgs = [...document.querySelectorAll('img')];
  const unsized = imgs.filter((im) => !im.getAttribute('width') || !im.getAttribute('height'));
  if (unsized.length) push('medium', 'unsized-media', `${unsized.length}/${imgs.length} <img> lack width/height (layout-shift risk).`);
  const noAlt = imgs.filter((im) => im.getAttribute('alt') === null);
  if (noAlt.length) push('high', 'img-alt', `${noAlt.length} <img> missing alt attribute.`);

  // 3. Tap targets (mobile only)
  if (vw <= 480) {
    const small = [...document.querySelectorAll('a,button,[role=button],input,select')]
      .filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44); });
    if (small.length) push('medium', 'tap-target', `${small.length} interactive targets < 44×44px on mobile.`);
  }

  // 4. Focus visibility (sample of focusables)
  const focusables = [...document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])')];
  let checked = 0;
  let noFocus = 0;
  for (const el of focusables) {
    if (checked >= 25) break;
    el.focus();
    if (document.activeElement !== el) continue;
    checked++;
    const s = getComputedStyle(el);
    const hasOutline = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
    const hasShadow = s.boxShadow && s.boxShadow !== 'none';
    if (!hasOutline && !hasShadow) noFocus++;
    el.blur();
  }
  if (noFocus > 0) push('high', 'focus-visible', `${noFocus}/${checked} sampled interactive elements show no visible focus indicator.`);

  // 5. Accessible names on controls
  const namelessBtns = [...document.querySelectorAll('button,a[href]')].filter((el) => {
    const text = (el.textContent || '').trim();
    const label = el.getAttribute('aria-label') || el.getAttribute('title');
    const hasImg = el.querySelector('img[alt]:not([alt=""]), svg[aria-label], [aria-hidden="false"]');
    return !text && !label && !hasImg;
  });
  if (namelessBtns.length) push('high', 'accessible-name', `${namelessBtns.length} buttons/links have no accessible name.`);

  // 6. Heading structure
  const h1 = document.querySelectorAll('h1');
  if (h1.length === 0) push('medium', 'headings', 'No <h1> on the page.');
  else if (h1.length > 1) push('low', 'headings', `${h1.length} <h1> elements (expected 1).`);

  // 7. Document meta
  if (!document.querySelector('meta[name=viewport]')) push('high', 'viewport-meta', 'Missing <meta name="viewport"> — mobile rendering will break.');
  if (!document.documentElement.getAttribute('lang')) push('medium', 'html-lang', 'Missing lang attribute on <html>.');

  // 8. Approximate text contrast (sampled)
  const toRgb = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map((x) => parseFloat(x)); return { r: p[0], g: p[1], b: p[2], a: p[3] ?? 1 }; };
  const lum = ({ r, g, b }) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const ratio = (a, b) => { const L1 = lum(a), L2 = lum(b); return (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05); };
  const bgOf = (el) => { let n = el; while (n) { const c = toRgb(getComputedStyle(n).backgroundColor); if (c && c.a !== 0) return c; n = n.parentElement; } return { r: 255, g: 255, b: 255, a: 1 }; };
  const textEls = [...document.querySelectorAll('p,span,a,li,h1,h2,h3,h4,button,label,td')]
    .filter((el) => (el.textContent || '').trim().length > 1 && el.offsetParent !== null).slice(0, 120);
  let lowContrast = 0;
  for (const el of textEls) {
    const s = getComputedStyle(el);
    const fg = toRgb(s.color); if (!fg) continue;
    const bg = bgOf(el);
    const size = parseFloat(s.fontSize);
    const bold = parseInt(s.fontWeight, 10) >= 700;
    const large = size >= 24 || (size >= 18.66 && bold);
    const need = large ? 3 : 4.5;
    if (ratio(fg, bg) < need - 0.05) lowContrast++;
  }
  if (lowContrast > 0) push('medium', 'contrast', `~${lowContrast}/${textEls.length} sampled text nodes below WCAG AA contrast (approximate).`);

  return findings;
}

async function autoScroll(page) {
  await page.evaluate(async () => {
    await new Promise((res) => {
      let y = 0;
      const step = Math.max(200, Math.floor(window.innerHeight * 0.8));
      const timer = setInterval(() => {
        window.scrollBy(0, step);
        y += step;
        if (y >= document.body.scrollHeight) { clearInterval(timer); res(); }
      }, 80);
    });
    window.scrollTo(0, 0);
  });
  await page.waitForTimeout(300);
}

async function main() {
  const args = parseArgs(process.argv);
  const target = args.url || pathToFileURL(resolve(args.file)).href;
  const outDir = resolve(args.out);
  const shotsDir = path.join(outDir, 'screenshots');
  await mkdir(shotsDir, { recursive: true });

  const exe = resolveBrowserExecutable(args.executable);
  if (!exe) {
    console.error('No Chrome/Chromium binary found. Pass --executable or set PW_EXECUTABLE_PATH / SCROLLCRAFT_CHROME.');
    process.exit(1);
  }
  const browser = await chromium.launch({ executablePath: exe, headless: true });
  const consoleErrors = [];
  const results = [];

  for (const vp of VIEWPORTS) {
    const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('console', (m) => { if (m.type() === 'error') consoleErrors.push(`[${vp.name}] ${m.text()}`); });
    page.on('pageerror', (e) => consoleErrors.push(`[${vp.name}] pageerror: ${e.message}`));
    await page.goto(target, { waitUntil: 'networkidle', timeout: 30000 }).catch(() => page.goto(target, { waitUntil: 'load', timeout: 30000 }));
    await page.waitForTimeout(400);
    await autoScroll(page);
    const shotRel = `screenshots/${vp.name}.png`;
    await page.screenshot({ path: path.join(outDir, shotRel), fullPage: true });
    const findings = await page.evaluate(inPageChecks);
    results.push({ vp, shot: shotRel, findings });
    await ctx.close();
  }
  await browser.close();

  const agg = new Map();
  for (const { vp, findings } of results) {
    for (const f of findings) {
      const key = f.check + '|' + f.message;
      if (!agg.has(key)) agg.set(key, { ...f, viewports: [] });
      agg.get(key).viewports.push(vp.name);
    }
  }
  const order = { high: 0, medium: 1, low: 2 };
  const all = [...agg.values()].sort((a, b) => order[a.severity] - order[b.severity]);

  const lines = [];
  lines.push(`# Design Audit — ${target}`, '');
  lines.push(`Viewports: ${VIEWPORTS.map((v) => v.width).join(' / ')} px  ·  Heuristic pass (pair with \`references/design-review.md\` for full taste & flow review).`, '');
  const counts = { high: 0, medium: 0, low: 0 };
  all.forEach((f) => counts[f.severity]++);
  lines.push(`**Findings:** ${counts.high} high · ${counts.medium} medium · ${counts.low} low`, '');
  if (consoleErrors.length) { lines.push(`**Console errors (${consoleErrors.length}):**`); consoleErrors.slice(0, 10).forEach((e) => lines.push(`- \`${e}\``)); lines.push(''); }
  for (const sev of ['high', 'medium', 'low']) {
    const group = all.filter((f) => f.severity === sev);
    if (!group.length) continue;
    lines.push(`## ${sev.toUpperCase()}`);
    for (const f of group) {
      lines.push(`- **${f.check}** — ${f.message}${f.detail ? ` _(${f.detail})_` : ''}  \n  ↳ seen at: ${f.viewports.join(', ')}`);
    }
    lines.push('');
  }
  lines.push('## Screenshots', '');
  results.forEach(({ vp, shot }) => lines.push(`- ${vp.name} (${vp.width}×${vp.height}): \`${shot}\``));
  lines.push('');

  await writeFile(path.join(outDir, 'report.md'), lines.join('\n'), 'utf8');
  await writeFile(path.join(outDir, 'report.json'), JSON.stringify({ target, consoleErrors, findings: all }, null, 2), 'utf8');

  console.log(`\nAudit complete -> ${path.join(outDir, 'report.md')}`);
  console.log(`  ${counts.high} high · ${counts.medium} medium · ${counts.low} low  ·  ${consoleErrors.length} console errors`);
  process.exit(counts.high > 0 ? 2 : 0);
}

main().catch((e) => { console.error(e); process.exit(1); });
