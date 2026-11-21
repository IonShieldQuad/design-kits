#!/usr/bin/env node
/**
 * design-kits · geometry probe
 *
 * Records the rendered numbers a spacing change can move, so a change that is supposed to be
 * internal rhythm can be proved to be internal rhythm. A full-page screenshot cannot settle this:
 * 4px of extra card padding and 0px of extra width look the same at page scale, and a caption that
 * grew 2px taller changes nothing until it wraps. Numbers first, eyes second.
 *
 *   node tools/geometry.cjs --dump docs/geometry-baseline.json        # all kits
 *   node tools/geometry.cjs --dump /tmp/after.json carbon glass       # named kits
 *   node tools/geometry.cjs --diff docs/geometry-baseline.json /tmp/after.json
 *
 * Diff contract (see the spacing task in the plan):
 *   EXACT     widths and construction: wrapW cardW swatchW tileW tileChipH cardBorder btnFont
 *   TOLERANT  heights within 2px:      btnH tableRowH swatchCellH cardPad btnPadY sectionPad
 *   RAIL      tabRailDelta must end at 0, whatever the baseline was
 *   GROWTH    docH may move up to 5%; overflow may never increase
 *
 * This is a probe, not a gate: tools/verify-lab.cjs is the pass/fail gate. For element-level visual
 * checks use the skill's inspect-kit.cjs (it is not vendored into this repo).
 */
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const KITS_DIR = path.join(ROOT, "kits");

function loadPlaywright() {
  const candidates = [
    process.env.PLAYWRIGHT_CORE,
    "C:/Users/Lily/AppData/Local/hermes/hermes-agent/node_modules/playwright-core",
    "playwright-core",
    "playwright",
  ].filter(Boolean);
  for (const c of candidates) {
    try { return require(c); } catch (_) { /* next */ }
  }
  throw new Error("playwright-core not found — set PLAYWRIGHT_CORE to its directory");
}

function findChromium() {
  if (process.env.CHROMIUM_PATH && fs.existsSync(process.env.CHROMIUM_PATH)) return process.env.CHROMIUM_PATH;
  const { homedir } = require("os");
  const bases = [
    process.env.PLAYWRIGHT_BROWSERS_PATH,
    path.join(process.env.LOCALAPPDATA || "", "ms-playwright"),
    path.join(homedir(), ".cache", "ms-playwright"),
  ].filter((b) => b && fs.existsSync(b));
  for (const base of bases) {
    const dirs = fs.readdirSync(base).filter((d) => d.startsWith("chromium-")).sort().reverse();
    for (const d of dirs) {
      for (const rel of ["chrome-win64/chrome.exe", "chrome-win/chrome.exe", "chrome-linux/chrome", "chrome-linux64/chrome"]) {
        const p = path.join(base, d, rel);
        if (fs.existsSync(p)) return p;
      }
    }
  }
  return null;
}

// Runs in the page. Every value is rounded to 0.1px: sub-pixel noise from font metrics must not
// read as a layout change.
const MEASURE = () => {
  const q = (s) => document.querySelector(s);
  const r1 = (v) => (Number.isFinite(v) ? Math.round(v * 10) / 10 : null);
  const n = (s) => r1(parseFloat(s));
  const box = (e) => (e ? e.getBoundingClientRect() : null);
  const cs = getComputedStyle(document.documentElement);
  const wrap = q(".wrap"), card = q(".card"), btn = q(".btn"), chip = q(".tile .chip"),
        sw = q(".swatch"), sec = q("section.block"), td = q(".table td"),
        tabs = q(".tabs"), cur = q('.tabs a[aria-current="page"]') || q(".tabs a"),
        tile = q(".tile");
  const cells = [...document.querySelectorAll(".swatch")].map((e) => e.getBoundingClientRect().height);
  return {
    viewport: window.innerWidth,
    docH: document.documentElement.scrollHeight,
    overflow: document.documentElement.scrollWidth - window.innerWidth,
    borderW: n(cs.getPropertyValue("--border-w")),
    wrapW: wrap ? r1(box(wrap).width) : null,
    cardW: card ? r1(box(card).width) : null,
    cardPad: card ? n(getComputedStyle(card).paddingTop) : null,
    cardBorder: card ? n(getComputedStyle(card).borderTopWidth) : null,
    btnH: btn ? r1(box(btn).height) : null,
    btnPadY: btn ? n(getComputedStyle(btn).paddingTop) : null,
    btnFont: btn ? n(getComputedStyle(btn).fontSize) : null,
    sectionPad: sec ? n(getComputedStyle(sec).paddingTop) : null,
    tableRowH: td ? r1(box(td).height) : null,
    tabRailDelta: tabs && cur ? r1(box(cur).bottom - box(tabs).bottom) : null,
    swatchW: sw ? r1(box(sw).width) : null,
    swatchCellH: cells.length ? r1(Math.max(...cells)) : null,
    tileW: tile ? r1(box(tile).width) : null,
    tileChipH: chip ? r1(box(chip).height) : null,
  };
};

const VIEWPORTS = [{ name: "desktop", width: 1280, height: 900 }, { name: "mobile", width: 390, height: 844 }];

async function dump(outPath, only) {
  const { chromium } = loadPlaywright();
  const exe = findChromium();
  const browser = await chromium.launch(exe ? { executablePath: exe, headless: true } : { headless: true });
  const slugs = fs.readdirSync(KITS_DIR)
    .filter((d) => fs.existsSync(path.join(KITS_DIR, d, "index.html")))
    .sort();
  const targets = only.length ? slugs.filter((s) => only.includes(s)) : slugs;
  const out = { generated: new Date().toISOString(), kits: {} };

  // Off-machine requests are blocked: a webfont CDN must not be able to stall or reflow this probe.

  for (const slug of targets) {
    out.kits[slug] = {};
    for (const vp of VIEWPORTS) {
      const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      await page.route("**/*", (route) => {
        const u = route.request().url();
        return u.startsWith("file:") || u.startsWith("data:") || u.startsWith("about:") || u.startsWith("blob:")
          ? route.continue() : route.abort();
      });
      await page.goto("file:///" + path.join(KITS_DIR, slug, "index.html").replace(/\\/g, "/"),
        { waitUntil: "domcontentloaded", timeout: 30000 });
      await page.waitForTimeout(250);
      out.kits[slug][vp.name] = await page.evaluate(MEASURE);
      await ctx.close();
    }
  }
  await browser.close();
  fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify(out, null, 2) + "\n");
  console.log(`wrote ${Object.keys(out.kits).length} kits → ${outPath}`);
  return out;
}

const EXACT = ["borderW", "wrapW", "cardW", "cardBorder", "btnFont", "swatchW", "tileW", "tileChipH"];
const TOLERANT = ["btnH", "tableRowH", "swatchCellH", "cardPad", "btnPadY", "sectionPad"];

function diff(beforePath, afterPath) {
  const before = JSON.parse(fs.readFileSync(beforePath, "utf8"));
  const after = JSON.parse(fs.readFileSync(afterPath, "utf8"));
  const problems = [], notes = [];
  const slugs = [...new Set([...Object.keys(before.kits), ...Object.keys(after.kits)])];

  for (const slug of slugs) {
    const b = before.kits[slug], a = after.kits[slug];
    if (!b || !a) { problems.push(`${slug}: ${!b ? "missing in baseline" : "missing in after-run"}`); continue; }
    for (const vp of Object.keys(b)) {
      const bb = b[vp], aa = a[vp];
      if (!aa) { problems.push(`${slug}/${vp}: no after-run`); continue; }
      for (const k of EXACT) {
        if (bb[k] === null || bb[k] === undefined || aa[k] === null) continue;
        if (Math.abs(aa[k] - bb[k]) > 0.15)
          problems.push(`${slug}/${vp}: ${k} ${bb[k]} → ${aa[k]} (must not move)`);
      }
      for (const k of TOLERANT) {
        if (bb[k] === null || bb[k] === undefined || aa[k] === null) continue;
        const d = aa[k] - bb[k];
        if (Math.abs(d) > 2.05) problems.push(`${slug}/${vp}: ${k} ${bb[k]} → ${aa[k]} (${d > 0 ? "+" : ""}${Math.round(d * 10) / 10}px, tolerance 2px)`);
        else if (Math.abs(d) >= 0.5 && Math.abs(aa[k] % 4) > 0.15 && Math.abs(aa[k] % 4) < 3.85)
          notes.push(`${slug}/${vp}: ${k} ${bb[k]} → ${aa[k]} is off the 4px grid`);
      }
      if (aa.tabRailDelta !== null && Math.abs(aa.tabRailDelta) > 0.5)
        problems.push(`${slug}/${vp}: tabRailDelta ${aa.tabRailDelta}px (must be 0)`);
      if (bb.docH) {
        const pct = ((aa.docH - bb.docH) / bb.docH) * 100;
        if (Math.abs(pct) > 5) notes.push(`${slug}/${vp}: docH ${bb.docH} → ${aa.docH} (${pct.toFixed(1)}%)`);
      }
      if (aa.overflow > bb.overflow + 0.5)
        problems.push(`${slug}/${vp}: overflow ${bb.overflow} → ${aa.overflow}px (grew)`);
    }
  }

  for (const n of notes) console.log(`  note  ${n}`);
  for (const p of problems) console.log(`  FAIL  ${p}`);
  if (!problems.length) console.log(`\ngeometry OK — ${slugs.length} kits within contract${notes.length ? `, ${notes.length} note(s)` : ""}`);
  return problems.length ? 1 : 0;
}

async function main() {
  const argv = process.argv.slice(2);
  const flag = (name) => { const i = argv.indexOf(name); return i >= 0 ? argv[i + 1] : null; };
  const slugs = argv.filter((a) => !a.startsWith("-") && a !== flag("--dump") && a !== flag("--diff"));
  if (argv.includes("--diff")) {
    const a = flag("--diff"), b = slugs[0];
    if (!a || !b) { console.error("usage: --diff <before.json> <after.json>"); process.exit(2); }
    process.exit(diff(a, b));
  }
  const out = flag("--dump") || path.join(ROOT, "shots", "geometry.json");
  await dump(out, slugs);
}

main().catch((e) => { console.error("GEOMETRY FAIL:", e.message); process.exit(2); });
