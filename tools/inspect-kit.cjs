#!/usr/bin/env node
/* inspect-kit.cjs - freeze what a review actually has to judge.
 *
 * A full-page screenshot cannot settle a motif or a 1-2px edge. At page scale a correctly drawn
 * rose reads as a rosette and a correctly INSET nav channel reads as a RAISED bar - both observed,
 * in opposite directions, on kits that were right. This probe captures (a) each element alone at
 * 3-4x and (b) the computed values that decide depth and legibility, so a claim can be checked
 * against a measurement instead of an impression.
 *
 *   node scripts/inspect-kit.cjs <slug> [--scale 4] [--out DIR] [--max 4]
 *                                      [--selectors ".btn,.input"] [--tokens "--glow,--clip"]
 *
 * Per selector it prints the resolved font-size / color / background / box-shadow / border /
 * radius of the first match, plus the rendered box of every capture. The shadow line is the one
 * that settles depth: `inset` = recessed (a well, a channel); a LIT edge along the top and a DARK
 * edge along the bottom, painted OUTSIDE the box, = raised (a plate, a bevel). Also check that a
 * kit claiming square corners has `border-radius: 0px` and no round native control in the crops.
 *
 * Default --tokens prints which opt-in capabilities the kit declares - the quickest read on what a
 * kit is actually using. This is a PROBE, not a gate: the pass/fail gate is tools/verify-lab.cjs.
 *
 * It navigates on DOM ready and BLOCKS off-machine requests, so a blocked or throttled webfont CDN
 * cannot hang it (`waitUntil: "load"` waits on every subresource, so a dead CDN made this look
 * broken). Layout under fallback fonts is not what it judges.
 *
 * What the crops CANNOT tell you: any number. They answer presence (is the motif there, is the edge
 * drawn, is the shadow inset); thickness, offsets and ratios must come from the computed values
 * printed here, or from an assertion in the generator. Two crops of one unchanged chamfer have
 * given opposite verdicts about its thickness.
 *
 * Browser: KIT_PW (playwright module path) then playwright-core; KIT_CHROME (browser exe) then the
 * newest `ms-playwright/chromium-*` build found under LOCALAPPDATA. See the
 * browser-harness-and-measurement skill if neither resolves.
 */
const fs = require("fs");
const os = require("os");
const path = require("path");

const argv = process.argv.slice(2);
const flag = (name, dflt) => { const i = argv.indexOf(name); return i >= 0 ? argv[i + 1] : dflt; };
const slug = argv.filter((a, i) => !a.startsWith("--") && !(i > 0 && argv[i - 1].startsWith("--")))[0];
if (!slug) { console.error("usage: node scripts/inspect-kit.cjs <slug> [--scale 4] [--out DIR]"); process.exit(2); }

const SCALE = Number(flag("--scale", 4));
const MAX = Number(flag("--max", 4));
const OUT = flag("--out", path.join(os.tmpdir(), `${slug}-inspect`));
const SELECTORS = (flag("--selectors", [
  ".chip", ".btn-primary", ".btn-secondary", ".btn-danger", ".btn-link", ".input", ".select",
  ".textarea", ".toggle input", ".nav", ".tabs", ".badge", ".swatch span",
].join(","))).split(",").map((s) => s.trim()).filter(Boolean);
const TOKENS = (flag("--tokens", [
  "--style-display", "--clip", "--cut", "--input-inset", "--btn-shadow", "--bar-shadow",
  "--bar-item-shadow", "--toggle-shadow", "--toggle-knob-shadow", "--check-appearance",
  "--media-bg", "--media-op", "--wash", "--fill-bg", "--pixel-render", "--glow",
  "--focus-inset", "--radius-pill", "--frame-ring", "--border-w", "--accent-ink",
].join(","))).split(",").map((s) => s.trim()).filter(Boolean);

function loadChromium() {
  const tries = [
    process.env.KIT_PW, "playwright-core", "playwright",
    path.join(process.env.LOCALAPPDATA || "", "hermes/hermes-agent/node_modules/playwright-core"),
  ].filter(Boolean);
  for (const t of tries) { try { return require(t).chromium; } catch (e) { /* try next */ } }
  throw new Error("playwright-core not found - set KIT_PW to its path");
}

function findChrome() {
  if (process.env.KIT_CHROME) return process.env.KIT_CHROME;
  const root = path.join(process.env.LOCALAPPDATA || "", "ms-playwright");
  try {
    // newest build wins, so this does not go stale when the registry updates
    const dir = fs.readdirSync(root).filter((d) => d.startsWith("chromium-")).sort().pop();
    for (const rel of ["chrome-win64/chrome.exe", "chrome-win/chrome.exe", "chrome-linux/chrome",
                       "chrome-mac/Chromium.app/Contents/MacOS/Chromium"]) {
      const p = path.join(root, dir || "", rel);
      if (dir && fs.existsSync(p)) return p;
    }
  } catch (e) { /* fall through to playwright's own resolution */ }
  return undefined;
}

const short = (v, n = 96) => (v && v.length > n ? v.slice(0, n) + "..." : v);

(async () => {
  const chromium = loadChromium();
  const browser = await chromium.launch({ executablePath: findChrome(), headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: SCALE });
  const page = await ctx.newPage();
  const url = "file:///" + path.resolve("kits", slug, "index.html").replace(/\\/g, "/");
  // Block off-machine requests before navigating: a blocked or throttled webfont CDN otherwise
  // hangs `waitUntil: "load"`, and the probe looks like a broken kit instead of a blocked host.
  await page.route("**/*", (route) => {
    const u = route.request().url();
    return u.startsWith("file:") || u.startsWith("data:") || u.startsWith("about:") || u.startsWith("blob:")
      ? route.continue() : route.abort();
  });
  await page.goto(url, { waitUntil: "domcontentloaded" });
  await page.waitForTimeout(400);
  fs.mkdirSync(OUT, { recursive: true });

  const declared = await page.evaluate((names) => {
    const cs = getComputedStyle(document.documentElement);
    const out = {};
    for (const n of names) out[n] = (cs.getPropertyValue(n) || "").trim();
    return out;
  }, TOKENS);
  console.log(`\nkits/${slug} @ deviceScaleFactor ${SCALE}\n`);
  console.log("declared capabilities:");
  for (const [n, v] of Object.entries(declared)) {
    if (v) console.log(`  ${n}: ${short(v, 110)}`);
  }
  if (!Object.values(declared).some(Boolean)) console.log("  (none - a tokens-only kit; check it is not just missing hooks)");

  // A chamfered kit must keep its frame: clip-path removes the border along a diagonal, so the
  // frame is drawn as an inset-copy ring derived from --clip. No ring on a clipped kit = a
  // borderless diagonal, which is a defect no metric catches.
  const frame = await page.evaluate(() => {
    const cs = getComputedStyle(document.documentElement);
    const card = document.querySelector(".card");
    const before = card ? getComputedStyle(card, "::before") : null;
    return { clip: cs.getPropertyValue("--clip").trim(), fw: cs.getPropertyValue("--border-w").trim(),
             ring: cs.getPropertyValue("--frame-ring").trim(),
             applied: before ? before.clipPath : "", bg: before ? before.backgroundColor : "" };
  });
  if (frame.clip && frame.clip !== "none") {
    console.log("\nchamfer frame:");
    console.log(`  ring generated     ${frame.ring ? short(frame.ring, 90) : "NONE - the diagonal will be borderless"}`);
    console.log(`  applied to .card::before: ${short(frame.applied)} (bg ${frame.bg})`);
    console.log(`  thickness must equal --border-w (${frame.fw}) on EVERY edge, diagonals included.`);
    console.log("  assert it by pairing each outer edge with the inner edge of the same index;");
    console.log("  a crop cannot judge thickness - only whether the frame is there at all.");
  }

  console.log("\ncomputed styles (first match per selector):");
  for (const sel of SELECTORS) {
    const info = await page.evaluate((s) => {
      const el = document.querySelector(s);
      if (!el) return null;
      const c = getComputedStyle(el), r = el.getBoundingClientRect();
      return { "font-size": c.fontSize, color: c.color, background: c.backgroundColor,
               image: c.backgroundImage === "none" ? "" : c.backgroundImage,
               shadow: c.boxShadow, border: `${c.borderTopWidth} ${c.borderTopStyle} ${c.borderTopColor}`,
               radius: c.borderRadius, transform: c.transform === "none" ? "" : c.transform,
               box: `${Math.round(r.width)}x${Math.round(r.height)}` };
    }, sel);
    if (!info) continue;
    console.log(`\n  ${sel}  [${info.box}]`);
    for (const k of ["font-size", "color", "background", "image", "shadow", "border", "radius", "transform"]) {
      if (info[k]) console.log(`    ${k.padEnd(11)} ${short(String(info[k]))}`);
    }
    if (/^(0x0|0x\d+|\d+x0)$/.test(info.box)) {
      console.log("    !! zero-size box - a broken or hidden component, not a subtle one");
    }
  }

  console.log("\ncrops:");
  for (const sel of SELECTORS) {
    const els = await page.$$(sel);
    for (let i = 0; i < Math.min(els.length, MAX); i++) {
      const b = await els[i].boundingBox();
      if (!b || b.width < 4 || b.height < 4) {
        console.log(`  ${sel}[${i}] - not visible (${b ? `${Math.round(b.width)}x${Math.round(b.height)}` : "no box"})`);
        continue;
      }
      const f = path.join(OUT, `${sel.replace(/[^a-z0-9]/gi, "_")}-${i}.png`);
      await els[i].screenshot({ path: f });
      console.log(`  ${sel}[${i}] ${Math.round(b.width)}x${Math.round(b.height)} -> ${f}`);
    }
  }
  console.log(`\nlook at the crops for motifs and edges; read the shadow line for depth.\n`);
  await browser.close();
})();
