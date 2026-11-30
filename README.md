# design-kits

Reusable visual themes for projects, for people **and** for AI agents. Each kit is a
self-contained palette + typography + shape spec, plus a live component lab so you can see
it before you commit to it.

Live gallery: https://ionshieldquad.github.io/design-kits/

## What a kit is

```
kits/<slug>/
├── DESIGN.md      # the spec — machine-readable tokens (YAML) + human rationale
├── tokens.css     # drop-in CSS custom properties — the thing you actually import
├── README.md      # stance, key choices, trade-offs, when to use it
├── index.html     # component lab (GENERATED — do not hand-edit)
├── tokens.json    # W3C DTCG export (GENERATED)
└── tailwind.theme.json   # Tailwind v3 theme export (GENERATED)
```

**One shared lab, many skins.** Every kit declares the *same* CSS variable names, so
`templates/lab.html` + `templates/lab.css` render any kit unchanged. The visual difference
is entirely `tokens.css`. That is what makes adding a theme cheap.

## Use a kit in a project

```html
<link rel="stylesheet" href="kits/quiet/tokens.css">
<link rel="stylesheet" href="kits/quiet/kit.css">   <!-- only if the kit ships one; most don't -->
```

`kit.css` is the escape hatch for a design whose identity lives in a *construction* rather than a
colour (layered panels, bespoke patterning). The build links it automatically when present — see
`docs/KIT-SPEC.md`. Everything else should be achievable from tokens alone; needing a `kit.css` is
the signal to check whether a contract token is missing.

Then write normal CSS against the variables — never against literal colours:

```css
.hero  { background: var(--bg);        color: var(--text); }
.cta   { background: var(--accent);    color: var(--text-invert); }
.panel { background: var(--surface);   border: 1px solid var(--border);
         border-radius: var(--radius-lg); }
```

## Tell an AI agent to use a kit

Point it at one file:

> Read `kits/quiet/DESIGN.md` and build the page using only those tokens.

`DESIGN.md` is Google's [DESIGN.md](https://github.com/google-labs-code/design.md) format
(Apache-2.0) — YAML front matter with normative values, markdown body with the reasoning.
Agents get exact values *and* the intent behind them. `AGENTS.md` in this repo says the same
thing in one screen.

## Add a new kit

```bash
mkdir kits/my-theme
$EDITOR kits/my-theme/DESIGN.md     # copy an existing one as a starting point
$EDITOR kits/my-theme/tokens.css    # define the token contract (see docs/KIT-SPEC.md)
python tools/build.py               # generates lab, gallery, exports; lints every kit
```

That's the whole loop. `tools/build.py` discovers kits by directory, so no registry to
update by hand. `docs/KIT-SPEC.md` is the authoring contract — required token names, section
order, palette limits.

## The kits

<!-- BEGIN KITS -->
| Kit | Tone | Use when |
|---|---|---|
| [`carbon`](kits/carbon/DESIGN.md) | dark · technical · bold · precise | portfolios, dev-tool marketing, anything that must look engineered |
| [`signal`](kits/signal/DESIGN.md) | dark · future · technical · precise · cool | dashboards, data-dense tools, resumes and CVs |
| [`quiet`](kits/quiet/DESIGN.md) | dark · calm · precise · soft | apps, settings panels, long-form reading |
| [`cyberpunk`](kits/cyberpunk/DESIGN.md) | dark · 1980s · bold · loud · technical | games, music, nightlife, bold statements |
| [`summer-sunset`](kits/summer-sunset/DESIGN.md) | light · 1980s · nostalgic · warm · bold | 80s synthwave poster — sunset sky, bold lines, orange · cyan · magenta. |
| [`chrome`](kits/chrome/DESIGN.md) | dark · 1980s · bold · loud | Liquid chrome on black — a metallic ramp, magenta action, cyan tertiary. |
| [`cyber-angel`](kits/cyber-angel/DESIGN.md) | light · 2000s · bold · dreamy · loud | hopeful product launches, AI/vision pages, bold light branding |
| [`geometric-dimensions`](kits/geometric-dimensions/DESIGN.md) | light · precise · bold · calm | Bauhaus geometry lifted off the page on hard ink shadows |
| [`glass`](kits/glass/DESIGN.md) | light · calm · soft · precise | modern SaaS, overlays, hero cards |
| [`dark-glass`](kits/dark-glass/DESIGN.md) | dark · calm · soft · precise | Frosted panels over a violet-lit dark mesh |
| [`inside-the-machine`](kits/inside-the-machine/DESIGN.md) | dark · technical · precise · loud | consoles, telemetry, firmware/device tooling, teardown docs, hardware dashboards |
| [`zen-garden`](kits/zen-garden/DESIGN.md) | light · organic · calm · soft | journaling, wellness, calm reading interfaces |
| [`outer-space`](kits/outer-space/DESIGN.md) | dark · calm · dreamy · cool | awe-led landing pages, science and space products, hero sections |
| [`kaleidoscope`](kits/kaleidoscope/DESIGN.md) | dark · 1970s · playful · loud · dreamy | launch pages, games and music, gallery showcases |
| [`psychedelic`](kits/psychedelic/DESIGN.md) | light · 1970s · loud · playful · organic | gig and festival posters, album art and music brands, counterculture marketing, anything that should look screen-printed |
| [`glorious-morning`](kits/glorious-morning/DESIGN.md) | light · warm · calm · soft | morning-fresh product launches, wellness and productivity apps, children's and education products, anything that should feel like a clear start |
| [`cassette`](kits/cassette/DESIGN.md) | light · 1980s · nostalgic · warm · bold | hardware, audio and device pages; anything that should feel like a physical panel rather than a screen |
| [`sakura`](kits/sakura/DESIGN.md) | light · soft · calm · warm | spring campaigns, florals and lifestyle brands that want real colour |
| [`gothic`](kits/gothic/DESIGN.md) | dark · ornate · dreamy · warm | dark romance, beauty/fashion editorial, nightlife, witchy or vampire branding, music |
| [`synthwave`](kits/synthwave/DESIGN.md) | dark · 1980s · nostalgic · loud · dreamy | night-time nostalgia: music, media and game pages, event and stream branding, anything that should feel like 1987 |
| [`city-pop`](kits/city-pop/DESIGN.md) | light · 1980s · nostalgic · playful · warm | daytime nostalgia for music, media and lifestyle pages: album and stream branding, editorial features, anything that should feel like a Tokyo bay in the afternoon |
| [`win98`](kits/win98/DESIGN.md) | light · 1990s · nostalgic · precise · playful | a page that should FEEL like a 1998 desktop OS — nostalgic product pages, retro dev tools, easter-egg modes, anything that wants grey chrome and one navy title bar |
| [`pixel-dmg`](kits/pixel-dmg/DESIGN.md) | light · 1980s · nostalgic · playful · precise | retro-computing and emulator pages, chiptune and game tools, playful portfolios and 8-bit microsites that want one screen and four greens |
| [`tropical-breeze`](kits/tropical-breeze/DESIGN.md) | light · playful · warm · soft | holiday and travel pages, lifestyle, food and family products, kids' and summer software — anything that should feel like a warm afternoon on the coast |
| [`mecha-pilot`](kits/mecha-pilot/DESIGN.md) | dark · future · technical · bold · precise | military / flight HUD interfaces: sim and game UI, telemetry and mission consoles, weapon and sensor dashboards, anything that should read as a green instrument panel with a nominal/caution/critical ladder rather than a page |
| [`race-motion`](kits/race-motion/DESIGN.md) | dark · bold · loud · precise | speed, sport and competition: race and esports coverage, motorsport team pages, timing and telemetry dashboards, launch pages that need to feel loud and precise |
| [`kawaii`](kits/kawaii/DESIGN.md) | light · playful · soft · warm | playful consumer and creator products — kids' and hobby apps, chat and community surfaces, sticker/emoji tooling, and landing pages that should feel fun rather than premium |
| [`radioactive`](kits/radioactive/DESIGN.md) | light · clinical · loud · bold | institutional danger: industrial, safety, monitoring and telemetry dashboards, ops and incident UIs, science/medical tooling, anything that should feel like a controlled — not a cosy — environment |
| [`retro-anime`](kits/retro-anime/DESIGN.md) | light · 1990s · dreamy · soft · nostalgic | retro-romantic and magical: fan and fandom pages, game and visual-novel UI, zine and event branding, anything that should feel like a 90s shoujo title card |
| [`space-noir`](kits/space-noir/DESIGN.md) | dark · 1970s · bold · nostalgic · calm | cinematic, adult, poster-grade branding — music and film pages, album and event covers, editorial features, anything that should feel like a printed 90s poster |
| [`holographic`](kits/holographic/DESIGN.md) | dark · future · loud · dreamy · cool | iridescent, futuristic, premium-tech branding — product launches, sci-fi and music media, AI/dev-tool marketing, anything that should look like foil catching light |
| [`space-program`](kits/space-program/DESIGN.md) | light · 1970s · precise · technical · calm | program documentation and control-room surfaces: mission and ops consoles, telemetry and monitoring dashboards, checklists and procedure UIs, engineering and safety tooling, anything that should read as a white drawing sheet with a status lamp ladder rather than a night sky (the dark, hardware-side counterpart is outer-space; this is the room, not the sky) |
| [`moon-rover`](kits/moon-rover/DESIGN.md) | light · 1970s · precise · technical · calm | lunar and field-hardware pages, mission-ground products, anything that should feel like dust under one unfiltered sun rather than a view of space |
| [`photonic`](kits/photonic/DESIGN.md) | dark · future · technical · precise · cool | projected and in-world interfaces — sci-fi, space and hardware product pages, HUD and telemetry overlays, ambient status displays, AI and vision marketing, anything that should look lit from its own edges rather than printed |
| [`frutiger-aero`](kits/frutiger-aero/DESIGN.md) | light · 2000s · playful · soft · nostalgic | consumer software, device and OS-adjacent marketing, playful dashboards and onboarding, media and lifestyle products — anything that should feel bright, glossy and friendly rather than severe |
| [`azure-technologies`](kits/azure-technologies/DESIGN.md) | dark · future · technical · precise · cool | sci-fi product and spacecraft pages, engineering and telemetry dashboards, anything that should read as an instrument panel rather than a website |
| [`mainframe-access`](kits/mainframe-access/DESIGN.md) | dark · 1970s · technical · precise · nostalgic | developer tools, security and ops consoles, terminal-adjacent products, anything that should feel like a machine login rather than a page |
| [`pastel-district`](kits/pastel-district/DESIGN.md) | dark · dreamy · soft · calm | soft and playful products, anime and music editorial, generative-tool panels, anything that should feel dreamy at night without going pastel-light |
| [`crimson-labyrinth`](kits/crimson-labyrinth/DESIGN.md) | dark · ornate · dreamy · bold | dark romance and gothic editorial, nightlife and music, witchy or vampire branding, game UI that should feel ritual rather than tactical |
| [`sunset-boulevard`](kits/sunset-boulevard/DESIGN.md) | dark · 1980s · nostalgic · loud · dreamy | night-time nostalgia: music, media and game pages, event and stream branding, anything that should feel like a city at 1987 midnight |
| [`viridian-fields`](kits/viridian-fields/DESIGN.md) | dark · organic · calm · soft | calm and natural products, long-reading interfaces, landscape and field-work tools, anything that should feel grown rather than lit |
| [`plutonium`](kits/plutonium/DESIGN.md) | dark · future · technical · bold · precise | reactor and hazard consoles, industrial telemetry, sci-fi core and fuel interfaces, anything that should feel like heat and radiation held inside one black plate |
| [`ledger`](kits/ledger/DESIGN.md) | light · precise · calm | financial, legal, consulting and B2B pages; reports, specs and documentation reviewed by a board |
| [`standard`](kits/standard/DESIGN.md) | light · cool · calm · precise | SaaS marketing and pricing pages, admin consoles, client work that must not look opinionated |
| [`keynote`](kits/keynote/DESIGN.md) | dark · bold · precise · calm | product launches, keynote-style landing pages, investor and premium B2B decks |
| [`letterhead`](kits/letterhead/DESIGN.md) | light · warm · precise · calm | proposals, annual reports, law, consulting and heritage brand pages |
<!-- END KITS -->

## Token contract (v1)

| Group | Variables |
|---|---|
| Surfaces | `--bg` `--bg-2` `--surface` `--surface-2` `--overlay` |
| Text | `--text` `--text-muted` `--text-dim` `--text-invert` |
| Brand | `--accent` `--accent-hover` `--accent-2` `--accent-soft` |
| Status | `--ok` `--warn` `--danger` `--info` |
| Lines | `--border` `--border-strong` `--border-w` `--focus-ring` |
| Shape | `--radius-sm` `--radius-md` `--radius-lg` `--radius-pill` `--cut` |
| Type | `--font-display` `--font-body` `--font-mono` `--tracking-caps` |
| Depth | `--shadow-1` `--shadow-2` `--glow` `--blur` |
| Motion | `--dur` `--ease` |

Optional (the lab honours them when declared): `--clip` for a chamfered corner,
`--accent-ink` for a text-safe accent, `--text-on-surface` / `--text-on-surface-2`
(and `-muted`) for three-tier surface stacks where a card or an inset contrasts with the page.

A kit's own extra tokens are rendered in the lab: name them `--<slug>-*` (e.g.
`--chrome-gradient`, `--summer-sunset-sun`) and a **Signature** section shows them near the
top, so bespoke gradients and patterns are visible rather than merely declared.

Extras beyond the contract are allowed and ignored by the lab.

## Build / verify

```bash
python tools/build.py                 # generate labs, gallery, manifest + lint all kits
python tools/build.py --check         # fail if generated files are stale (CI)
npx -y -p @google/design.md designmd lint kits/quiet/DESIGN.md
node tools/verify-lab.cjs             # render every lab in headless chromium, write shots/
node tools/verify-lab.cjs carbon      # just one kit
```

`build.py` runs the official DESIGN.md linter on every kit and reports WCAG contrast
findings — that's the load-bearing reason to keep DESIGN.md authoritative.

`verify-lab.cjs` is the other half: it loads each lab in a real browser and fails if a token
is missing, a `{{placeholder}}` survived substitution, a `.card`/`.btn` didn't render, the
layout overflows horizontally, or a declared web font never loaded. It prints one JSON
verdict to `shots/verdict.json` and drops desktop + mobile + hero screenshots beside it.

CI (`.github/workflows/verify.yml`) runs both gates on every push.

## Deploy

Static output, no build step at serve time. Push to `main` → GitHub Pages serves the repo
root. `index.html` is the gallery.

## Credits

Token spec format: Google's DESIGN.md (Apache-2.0). Palettes for `carbon`, `signal` and
`quiet` are derived from existing projects of Lily Grinina's, used as reference ground truth.
