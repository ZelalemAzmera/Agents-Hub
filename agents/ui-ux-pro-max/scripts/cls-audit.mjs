#!/usr/bin/env node
/**
 * cls-audit.mjs — Slow-4G throttled Layout Shift (CLS) & Video Capture Harness
 * (Implements emil-skills/fix-layout-shift Phases 2 & 6 on D:)
 *
 * - Reuses scroll-craft's playwright-core on D: + ui-ux-pro-max/.pw-browsers (ffmpeg on D:)
 * - Automatically detects Windows Chrome / Edge (zero C: browser download)
 * - Throttles cache disabled + Slow 4G CDP (562.5ms RTT, 1.6 Mbps down, 750 Kbps up)
 *   plus 4x CPU throttle on mobile width (390x844)
 * - Records video (.webm) with red 3px outline flashes over shifted elements
 * - Computes Chrome-style session-window CLS + writes out/layout-shift/<label>/report.md
 * - With --compare, stitches before/<route>-<width>.webm vs after/<route>-<width>.webm
 *   side-by-side via system ffmpeg into out/layout-shift/compare/<route>-<width>.mp4
 *
 * Usage:
 *   node d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs --url http://localhost:3000 --label before
 *   node d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs --file ./index.html --label before
 *   node d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs --url http://localhost:3000 --routes "/,/pricing" --label after --compare
 */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import { mkdir, rename, writeFile } from 'node:fs/promises';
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

if (!process.env.PLAYWRIGHT_BROWSERS_PATH) {
  process.env.PLAYWRIGHT_BROWSERS_PATH = path.join(AGENT_ROOT, '.pw-browsers');
}

let chromium;
for (const base of [process.cwd(), SCRIPT_DIR, AGENT_ROOT, SCROLLCRAFT_SCRIPTS]) {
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
  console.error('playwright-core not found in cwd or d:\\Projects\\Agents\\agents\\scroll-craft\\scripts.');
  process.exit(1);
}

const WIDTHS = {
  390: { width: 390, height: 844, isMobile: true, hasTouch: true, cpuRate: 4, label: 'mobile' },
  1440: { width: 1440, height: 900, isMobile: false, hasTouch: false, cpuRate: 1, label: 'desktop' },
};

function parseArgs(argv) {
  const args = { label: 'before', out: 'out/layout-shift', routes: ['/'], widths: [390, 1440], compare: false };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--url') args.url = argv[++i];
    else if (a === '--file') args.file = argv[++i];
    else if (a === '--label') args.label = argv[++i];
    else if (a === '--out') args.out = argv[++i];
    else if (a === '--routes') args.routes = argv[++i].split(',').map((s) => s.trim()).filter(Boolean);
    else if (a === '--widths') args.widths = argv[++i].split(',').map((n) => parseInt(n.trim(), 10)).filter((n) => WIDTHS[n]);
    else if (a === '--executable') args.executable = argv[++i];
    else if (a === '--compare') args.compare = true;
    else if (a === '--help' || a === '-h') {
      console.log('Usage: node cls-audit.mjs (--url <http...> | --file <path>) [--routes "/,/pricing"] [--label before|after] [--widths 390,1440] [--out out/layout-shift] [--compare]');
      process.exit(0);
    }
  }
  if (!args.url && !args.file) {
    console.error('Provide --url <http...> or --file <path>');
    process.exit(1);
  }
  if (!args.widths.length) args.widths = [390, 1440];
  return args;
}

function resolveBrowserExecutable(explicit) {
  return [
    explicit,
    process.env.PW_EXECUTABLE_PATH,
    process.env.SCROLLCRAFT_CHROME,
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    process.env.LOCALAPPDATA && `${process.env.LOCALAPPDATA}/Google/Chrome/Application/chrome.exe`,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
  ].find((p) => p && fs.existsSync(p));
}

function routeSlug(route) {
  if (!route || route === '/') return 'home';
  return route.replace(/^\/+|\/+$/g, '').replace(/[^a-zA-Z0-9._-]+/g, '-') || 'page';
}

function computeSessionCls(shifts) {
  // Chrome's largest session window of non-input shifts (<1s gap, <=5s window)
  const valid = shifts.filter((s) => !s.afterInput && s.value > 0);
  if (!valid.length) return 0;
  let best = 0;
  let winScore = 0;
  let winStart = valid[0].t;
  let prev = valid[0].t;
  for (const s of valid) {
    if (s.t - prev >= 1000 || s.t - winStart >= 5000) {
      best = Math.max(best, winScore);
      winScore = 0;
      winStart = s.t;
    }
    winScore += s.value;
    prev = s.t;
  }
  return Number(Math.max(best, winScore).toFixed(4));
}

const OBSERVER_INIT = () => {
  const selectorPath = (el) => {
    const parts = [];
    let cur = el && el.nodeType === 1 ? el : null;
    for (let depth = 0; cur && depth < 3; depth++, cur = cur.parentElement) {
      let part = cur.tagName.toLowerCase();
      if (cur.id) part += `#${cur.id}`;
      const cls = typeof cur.className === 'string' ? cur.className.trim().split(/\s+/).filter(Boolean).slice(0, 3) : [];
      if (cls.length) part += '.' + cls.join('.');
      const tid = cur.getAttribute && cur.getAttribute('data-testid');
      if (tid) part += `[data-testid="${tid}"]`;
      parts.unshift(part);
    }
    return parts.join(' > ') || 'unknown';
  };
  const flash = (rect) => {
    if (!rect || (!rect.width && !rect.height) || !document.body) return;
    const box = document.createElement('div');
    Object.assign(box.style, {
      position: 'fixed',
      left: `${rect.left}px`,
      top: `${rect.top}px`,
      width: `${Math.max(2, rect.width)}px`,
      height: `${Math.max(2, rect.height)}px`,
      outline: '3px solid #ef4444',
      pointerEvents: 'none',
      zIndex: '2147483647',
      transition: 'opacity 900ms ease-out',
    });
    document.body.appendChild(box);
    requestAnimationFrame(() => { box.style.opacity = '0'; });
    setTimeout(() => box.remove(), 1000);
  };
  window.__shifts = [];
  new PerformanceObserver((list) => {
    for (const e of list.getEntries()) {
      const entry = {
        t: Math.round(e.startTime),
        value: Number(e.value.toFixed(5)),
        afterInput: Boolean(e.hadRecentInput),
        sources: (e.sources || []).map((s) => ({
          node: selectorPath(s.node),
          interactive: Boolean(s.node?.parentElement?.closest('a,button,input,select,textarea,[role=button],[role=tab]')),
          from: s.previousRect,
          to: s.currentRect,
        })),
      };
      window.__shifts.push(entry);
      (e.sources || []).forEach((s) => flash(s.currentRect));
    }
  }).observe({ type: 'layout-shift', buffered: true });
};

async function main() {
  const args = parseArgs(process.argv);
  const exe = resolveBrowserExecutable(args.executable);
  if (!exe) {
    console.error('No Chrome/Edge executable found. Set PW_EXECUTABLE_PATH or pass --executable.');
    process.exit(1);
  }

  const outRoot = resolve(args.out);
  const labelDir = path.join(outRoot, args.label);
  const tmpVidDir = path.join(labelDir, '.tmp-videos');
  await mkdir(tmpVidDir, { recursive: true });

  const browser = await chromium.launch({ executablePath: exe, headless: true });
  const records = [];

  try {
    const targets = args.file
      ? [{ route: path.basename(args.file), url: pathToFileURL(resolve(args.file)).href }]
      : args.routes.map((r) => ({ route: r, url: new URL(r, args.url).href }));

    for (const t of targets) {
      const slug = args.file ? routeSlug(path.basename(args.file, path.extname(args.file))) : routeSlug(t.route);
      for (const w of args.widths) {
        const spec = WIDTHS[w];
        const ctx = await browser.newContext({
          viewport: { width: spec.width, height: spec.height },
          isMobile: spec.isMobile,
          hasTouch: spec.hasTouch,
          recordVideo: { dir: tmpVidDir, size: { width: spec.width, height: spec.height } },
        });
        const page = await ctx.newPage();
        const cdp = await ctx.newCDPSession(page);
        await cdp.send('Network.enable');
        await cdp.send('Network.setCacheDisabled', { cacheDisabled: true });
        await cdp.send('Network.emulateNetworkConditions', {
          offline: false,
          latency: 562.5,
          downloadThroughput: Math.floor((1.6 * 1000 * 1000 * 0.9) / 8),
          uploadThroughput: Math.floor((750 * 1000 * 0.9) / 8),
        });
        if (spec.cpuRate > 1) {
          await cdp.send('Emulation.setCPUThrottlingRate', { rate: spec.cpuRate });
        }

        await page.addInitScript(OBSERVER_INIT);
        await page.goto(t.url, { waitUntil: 'load', timeout: 45000 });
        await page.waitForLoadState('networkidle', { timeout: 15000 }).catch(() => {});
        await page.waitForTimeout(3000);

        const shifts = await page.evaluate(() => window.__shifts || []);
        const rawVid = await page.video().path();
        await ctx.close();

        const destVidName = `${slug}-${spec.label}.webm`;
        const destVid = path.join(labelDir, destVidName);
        if (fs.existsSync(destVid)) fs.rmSync(destVid, { force: true });
        await rename(rawVid, destVid);

        const cls = computeSessionCls(shifts);
        const interactiveMoves = shifts.filter((s) => s.sources.some((src) => src.interactive)).length;
        const afterInputCount = shifts.filter((s) => s.afterInput).length;
        records.push({ route: t.route, slug, width: spec.width, widthLabel: spec.label, cls, shifts, interactiveMoves, afterInputCount, video: destVidName });
      }
    }
  } finally {
    await browser.close();
    fs.rmSync(tmpVidDir, { recursive: true, force: true });
  }

  const lines = [`# Layout Shift Report (${args.label})`, '', '| Page | Width | CLS | Shifts | Interactive | After Input | Video |', '| --- | --- | --- | --- | --- | --- | --- |'];
  for (const r of records) {
    lines.push(`| ${r.route} | ${r.width}px | ${r.cls} | ${r.shifts.length} | ${r.interactiveMoves} | ${r.afterInputCount} | \`${r.video}\` |`);
  }
  lines.push('');
  for (const r of records) {
    if (!r.shifts.length) continue;
    lines.push(`## ${r.route} (${r.width}px)`);
    for (const s of r.shifts) {
      for (const src of s.sources) {
        const f = src.from || {};
        const to = src.to || {};
        lines.push(`- **${s.t}ms** (score ${s.value}, afterInput=${s.afterInput}, interactive=${src.interactive}): \`${src.node}\` · (${Math.round(f.left || 0)},${Math.round(f.top || 0)} ${Math.round(f.width || 0)}x${Math.round(f.height || 0)}) -> (${Math.round(to.left || 0)},${Math.round(to.top || 0)} ${Math.round(to.width || 0)}x${Math.round(to.height || 0)})`);
      }
    }
    lines.push('');
  }
  await writeFile(path.join(labelDir, 'report.md'), lines.join('\n'), 'utf8');
  await writeFile(path.join(labelDir, 'report.json'), JSON.stringify({ label: args.label, records }, null, 2), 'utf8');

  if (args.compare) {
    const cmpDir = path.join(outRoot, 'compare');
    await mkdir(cmpDir, { recursive: true });
    for (const r of records) {
      const beforeVid = path.join(outRoot, 'before', r.video);
      const afterVid = path.join(outRoot, 'after', r.video);
      if (fs.existsSync(beforeVid) && fs.existsSync(afterVid)) {
        const outMp4 = path.join(cmpDir, r.video.replace(/\.webm$/, '.mp4'));
        const res = spawnSync('ffmpeg', [
          '-y', '-i', beforeVid, '-i', afterVid,
          '-filter_complex', '[0:v]pad=iw+24:ih:0:0:white[l];[l][1:v]hstack=inputs=2,pad=ceil(iw/2)*2:ceil(ih/2)*2',
          '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', outMp4,
        ], { encoding: 'utf8' });
        if (res.status === 0) console.log(`Compare video -> ${outMp4}`);
        else console.warn(`ffmpeg stitch failed for ${r.video}: ${res.stderr?.slice(0, 200)}`);
      }
    }
  }

  console.log(`CLS audit (${args.label}) complete -> ${path.join(labelDir, 'report.md')}`);
  records.forEach((r) => console.log(`  ${r.route} @ ${r.width}px: CLS=${r.cls}, shifts=${r.shifts.length}`));
}

main().catch((e) => { console.error(e); process.exit(1); });
