# Kit authoring contract (v1)

A kit is a **skin**, not a layout. You author the design language; the shared lab
(`templates/lab.html` + `templates/lab.css`) supplies the markup. If your kit needs custom
HTML to look good, the token set is underspecified — fix the tokens.

## Files a kit must contain

| File | Owner | Notes |
|---|---|---|
| `DESIGN.md` | you | Google DESIGN.md format. YAML front matter = normative values, body = rationale |
| `tokens.css` | you | `:root { ... }` defining the token contract below |
| `kit.json` | you | presentation metadata for the gallery (see below) |
| `README.md` | you | stance, key choices, trade-offs, when to use |
| `kit.css` | you, **optional** | the escape hatch — see below. Absent for most kits |
| `index.html` | generated | component lab — `python tools/build.py` |
| `tokens.json`, `tailwind.theme.json`, `theme.css` | generated | exports — `python tools/build.py` |

## Token contract — REQUIRED names

Define these exact names in `tokens.css`. The lab consumes them; a kit missing one still
renders (fallbacks) but is considered incomplete and `build.py` will warn.

```css
:root{
  /* surfaces */
  --bg:            /* page background — hex, gradient, OR image (a url() with its own size/position)
                      e.g. url("data:image/svg+xml;base64,...") center / cover no-repeat */
  --bg-2:          /* secondary background / gradient stop */
  --surface:       /* cards, panels */
  --surface-2:     /* nested panels, inputs, subtle fills */
  --overlay:       /* modal scrim (rgba) */

  /* text */
  --text:          /* primary text */
  --text-muted:    /* secondary text */
  --text-dim:      /* tertiary text, placeholders, captions */
  --text-invert:   /* text on --accent */

  /* brand */
  --accent:        /* the single primary action colour */
  --accent-hover:  /* its hover state */
  --accent-2:      /* second accent — gradients, charts, media */
  --accent-soft:   /* low-alpha tint of --accent for backgrounds/rings (rgba) */

  /* status */
  --ok: --warn: --danger: --info:

  /* lines */
  --border:        /* default hairline colour (hex or rgba) */
  --border-strong: /* emphasised divider / input border colour */
  --border-w:      /* border width — 1px default; 2-3px for bold-line/retro/brutalist kits */
  --focus-ring:    /* keyboard focus outline colour */

  /* shape */
  --radius-sm: --radius-md: --radius-lg: --radius-pill:
  --cut:           /* corner-cut size if the kit uses clip-path corners, else 0px */

  /* type — full font stacks, always include a system fallback */
  --font-display: --font-body: --font-mono:
  --tracking-caps: --tracking-display:

  /* depth */
  --shadow-1: --shadow-2: --glow: --blur:

  /* motion */
  --dur: --ease:
}
```

Extras are allowed and ignored by the lab (e.g. `--neon-cyan`, `--hologlow`). Prefix them
with the kit slug if they could collide.

## Rhythm is shell-owned — do not declare `--sp-*`

The lab's spacing comes from an 11-step scale declared once in `templates/lab.css`
(`--sp-1` .25rem … `--sp-11` 3rem, 4px steps at a 16px root). Every padding, margin and gap in the
shared lab is one of those steps, so a kit that changes type size, radius or density still sits on
the same rhythm as its neighbours in the gallery.

**A kit must not redeclare `--sp-*`.** Spacing is not part of a kit's identity — it is the page's.
Overriding it moves every neighbour, breaks the gallery's aligned rows, and turns
`docs/geometry-baseline.json` red for a reason that has nothing to do with the kit's own design.
What a kit owns is colour, radius, type, weight, depth and motion.

Two values in the lab are deliberately off-scale because they are *fitted*, not spaced:
`.btn`'s vertical padding (`.58rem`, which lands every button on its 42px band) and `.btn-sm`'s
(`.35rem`, which holds the 33px chip beside the 40px swatch). Both are documented where they are
declared.

## The hero sizes itself — `--mast-h1`

The masthead headline is sized by a band chosen from the tagline's length, emitted by the build as
`--mast-h1-band` (2.35rem up to 74 characters, then 2.05, 1.8, 1.6). One size for every kit gave
short taglines two lines and `win98`'s wide bitmap face five, so the first screen swung 220px across
the library.

The CSS reads `var(--mast-h1, var(--mast-h1-band))`. Declare `--mast-h1` in your `tokens.css` when
your display face is unusually wide or narrow; `win98` does (Silkscreen at 1.8rem, five lines down
to three). The two names exist because the build's `<style>` block comes *after* `tokens.css`: a bare
`--mast-h1` from the build would silently beat yours.

The measure is the grid column, not a `ch` cap — `ch` is the width of the element's own "0", so a
condensed face turned `24ch` into 270px and a wide one into 789px.

## The Signature band — and the Geometry fallback

Any token whose name begins with `--<slug>-` is treated as the kit's own material and rendered: the
first one as a full-width 168px band, the rest as chips below it. `kit.json`'s `signature` list can
name tokens descriptively instead (`--nebula-1`).

A kit with none of those gets a **Geometry** row instead — radius sm/md/lg, pill, border weight and
elevation at real size, each captioned with its literal value. That is not a failure state: three
kits identify by measure rather than material, and the build says so
(`no signature tokens — rendering the Geometry specimen instead`). The fallback is shape rather than
type because the lab already has a Typography section.

## Facets — how a kit is filed

Four axes, four closed vocabularies, one row each in the gallery. The list they replaced held 118
distinct words over 41 kits, three quarters of them used once: that is a thesaurus. A filter can only
be as useful as it is small, so a word gets added to this file before it gets used in a `kit.json`.

| Facet | Source | Values |
|---|---|---|
| **Tone** | `mode` | `dark`, `light` |
| **Era** | `tags.era` (optional) | `1970s`, `1980s`, `1990s`, `2000s`, `future` |
| **Mood** | `tags.mood` (2–3) | `bold`, `calm`, `clinical`, `cool`, `dreamy`, `loud`, `nostalgic`, `organic`, `ornate`, `playful`, `precise`, `soft`, `technical`, `warm` |
| **Use** | `tags.use` (1–3) | `app`, `dashboard`, `docs`, `editorial`, `game`, `marketing`, `portfolio`, `presentation`, `tool` |

Era is optional on purpose: a kit that is not quoting a period should not claim one, and an empty
`era` is better than a wrong `1980s`. Everything else is required, because a kit with no stated use
is a kit nobody can find.

**The rows combine, they do not replace.** Picking `1980s` and `marketing` asks for both; picking a
tone afterwards narrows rather than resets. That is the difference the flat row could not express:
it was one OR over every word, so choosing a tone threw away the era you had just chosen.

**Mood is filed but not shown on the card.** A card carries `era` then `use`, at most three chips.
The tone is the preview's ground, and the mood is what the tagline already says in better words than
`smooth · airy` ever will.

**Rare values are still shown as filters.** No minimum count: the vocabulary is closed, so a value
used once cannot rot into a dead chip, and hiding it would leave that kit unfindable by the only word
that describes it (`clinical`, one kit).

## The gallery tile — what a card must prove

`index.html` shows one card per kit, and the 118px strip at its top is the only place most people will
ever judge the kit against its 40 neighbours. It is a **specimen, not a wallpaper**.

The strip carries four things, in this order, over the kit's own ground: the word *Handgloves* in the
kit's display face at 18px, the phrase *Sphinx of black quartz* in its body face at 12px, a 24px sample
control in the kit's own button chrome, and three colour chips — the two accents and the surface they
sit on. Nothing else varies: the same words in every tile, because the differences between kits are
the subject and any second variable hides the first.

Two details are load-bearing:

- **The sample control wears the kit's shape, clamped.** A kit's `--clip` is authored for a card
  (carbon 14px, azure 18px); at 24px tall an 18px corner eats three quarters of every edge and the
  control collapses into a sliver, which reads as a rendering bug rather than as a chamfer. Every
  `Npx` in the polygon is clamped to 7px, so the shape keeps its structure — which corners are cut, in
  which direction — and loses only its size.
- **The ground is the kit's own `--bg`, normalised.** A page ground is authored for a page height; in a
  118px strip its first stop would be all you see, so `normalize_gradient` resamples percentage and px
  stops down to the strip (preview only — the tooltip and `tokens.css` keep the authored value). Nothing
  here is a colour chip of the theme: for the gradient and drawn-texture kits the ground *is* the
  identity, and a row of swatches cannot carry it.

Below the strip the card states the same two facts a designer would ask for first, in monospace, on
their own lines: the **shape** (`chamfer 14px · 1px rule`) and the **type pair**. They replace the
second paragraph of prose the card used to carry. A description told you what a kit felt like; these
two lines tell you what it *is*, in the space one sentence took, and they line up between cards so the
grid can be read down a column as well as across.

## Composition — the page fragment

The lab ends with one page fragment: a hero, three feature cards and a footer, built only from the
classes the sections above already exercise. It exists so a kit can be judged as a screen rather than
a component sheet — every part demoed above, assembled once. It adds no kit-specific markup and no
new tokens, so a kit that styles `.card`, `.btn` and `.badge` correctly gets it for free; if a kit's
fragment looks wrong, the fault is in its component tokens, not in this section.

It is a fragment, not a second masthead: the headline is an `h3` at page scale, and nothing in it is
sticky, animated or wider than the 1040px measure.

## Optional capabilities (declare to enable)

These are not required, but the shared lab honours them when present:

| Token | Effect |
|---|---|
| `--clip` | opt-in chamfer. Set `--cut: 12px` plus `--clip: polygon(var(--cut) 0, 100% 0, 100% calc(100% - var(--cut)), calc(100% - var(--cut)) 100%, 0 100%, 0 var(--cut))` and the lab applies `clip-path` to cards, buttons, inputs, badges, alerts, nav and code blocks. **Two caveats:** (1) `clip-path` also cuts the border along the diagonal, so a chamfered edge is borderless; (2) it clips `box-shadow` and `outline` too, so a glow, an emboss or a focus ring is eaten. A focus ring can be turned into a border-colour change or an inset (`--focus-inset`); **a shadow cannot be recovered on the same element** — Chromium applies `clip-path` to the element's own filter output as well (measured in isolation: an 18px `drop-shadow` beside a clipped box renders 0/255), so `filter: drop-shadow(...)` on the clipped element paints nothing either. Elevation under a chamfer needs a wrapper element that casts the shadow (`filter` on the parent, clip on the child) or the clip moved onto an inner layer. Both caveats are documented limitations, not bugs. |
| `--clip-sm` (+ `--cut-sm`) | a **second, smaller chamfer for the small-control tier** — `.btn`, `.badge`, `.input`/`.select`/`.textarea` (and their `.ctrl` wrapper). One cut cannot serve a 280px card and a 27px badge: at 16px on a 27px chip the diagonal removes 59% of the corner's height and the label ends up riding the edge, which is the failure the user reports as "the chamfer eats into the content". Declare `--cut-sm` and a `--clip-sm` written in its terms (e.g. `polygon(var(--cut-sm) 0, …)`) and `build.py` derives a matching `--frame-ring-sm`; the chip's own border is only blanked when a ring replaces it. Falls back to `--clip`, so a kit that declares nothing behaves exactly as before. Panels (`.card`, `.nav`, `.alert`, `code` blocks) keep the full `--clip`. |
| `--accent-ink` | the accent colour for **text** (eyebrow, links, active nav/tab, secondary-button labels, inline code, badges) as opposed to fill. A colour that works as a button fill is frequently too light to read as a small label — dark-glass's accent is 3.8:1 as text, summer-sunset's orange needed darkening, and cyber-angel's cyan fill is 1.58:1 on light. Declare a text-safe member of the same family; falls back to `--accent`. |
| `--accent-ink-hover` | the hover step for accent text. Needed because `--accent-hover` is a *fill* hover and often too light to read; falls back to `--accent-ink`. |
| `--text-on-surface`, `--text-on-surface-muted` | text inside `.card`. Needed when `--surface` contrasts with `--bg` (light card on a dark canvas, or the reverse) — otherwise card text takes `--text` and goes unreadable. |
| `--text-on-surface-2`, `--text-on-surface-2-muted` | text inside inputs, badges, alerts and code blocks (everything on `--surface-2`). Needed when `--surface-2` is a dark inset sitting inside a light card, which is a three-tier surface stack. |

Three-tier stacks (dark canvas → light card → dark inset) are what these exist for; without
them the lab can only express one text colour per page.

| Token | Effect |
|---|---|
| `--media-bg` | replaces the `.card-media` panel's hardcoded two-stop accent gradient. Media panels are where a kit shows a surface rather than a colour, so this is the hook for a dithered, hard-banded, photographed or pixel-art panel. Falls back to the accent→accent-2 ramp. |
| `--media-op` | the `.card-media` opacity (default `.85`). A dithered or dark panel often wants `1`. |
| `--wash` | replaces the masthead's radial `--accent-soft` bloom. A flat or pixel kit wants no smooth radial gradient over its ground. |
| `--btn-shadow` | applied to **every** button variant. Previously `box-shadow` reached `.btn-primary` only (through `--glow`), so a kit whose controls are physical — a 90s bevel, a pixel offset — could only chrome one of its five variants. A kit that declares it gets its chrome on all of them. |
| `--btn-shadow-active` | the shadow on a **pressed** button (`.btn:active`), defaulting to `--btn-shadow` so nothing moves if unset. Give it a collapsed or sunken hard offset — the control travels into the panel — and pair it with a short `--dur` (60-90ms) and `linear`/stepped `--ease` for an analogue press that snaps rather than fades. |
| `--btn-hover-lift` / `--btn-press` | the hover and pressed **transforms** (default `-1px` for both, i.e. today's behaviour). An analogue kit sets them opposite — hover `-1px`, press `+1px` — so the key physically travels down into the panel as its edge collapses. Reported by `space-program`, which could not seat its press because the hover lift was hard-coded. |
| `--check-radius` | the corner radius of the **native** checkbox/radio (default `var(--radius-pill)`, i.e. today's rendering). It has its own hook because a kit whose badges are pills otherwise cannot square its controls without unsquaring every badge — one token, two jobs. |
| `--frame-ring` | **generated, not authored** — derived by `tools/build.py` from your `--clip` whenever you declare one, and injected into the generated lab page. It is the reason a chamfered kit keeps its frame: `clip-path` removes the border along the diagonal (the border is painted *on* the box edge, which the clip cuts away), so the frame is drawn instead as a ring — your clip shape with an inset copy of itself punched out. The ring's thickness is your own `--border-w` and its colour is the component's own border colour, so every variant keeps its frame. See `frame_ring()` in `tools/build.py`. **The plate that paints it is offset by `--fw` on all four sides.** An absolutely positioned pseudo-element measures `inset: 0` from the *padding* box, so with a 1px border the ring was drawn 1px small and its percentages resolved against that smaller box: the chamfer's vertices landed inside the clip's own, the straight edges began inside where the diagonal began, and the frame read as three separate strokes with a notch at each join. **`polygon()` cannot hold two sub-paths**, so the ring is one vertex list and its fill rule is what makes the hole: the list must leave the outer loop and re-enter the inner loop along the *same* segment, or the entry and exit seams cross, `evenodd` cancels the band between them, and the diagonal renders at a fraction of the weight of the straight edges — a chamfer that visibly thins out in its middle. `frame_ring()` asserts that every band edge's midpoint is enclosed, which fails on exactly that mistake. |
| `--bar-shadow` | the shadow on the **bar** surfaces the lab used to chrome with none: `.nav` and `.tabs`. A kit whose navigation is a milled channel, a pixel trench or a raised rail declares it here. |
| `--bar-item-shadow` | the shadow on the **current or hovered item** in those bars (`.nav a:hover`, `.nav a[aria-current]`, `.tabs a[aria-current]`) — the plate riding in the channel. |
| `--bar-item-pad` | inline padding for `.tabs a` (default `0`). A bevel or plate hugs the glyphs without it, so a kit that sets `--bar-item-shadow` on tabs usually sets this too. |
| `--toggle-shadow` | the shadow on the switch **track** (`.toggle input`). Its own hook rather than derived from `--input-inset`, so declaring a recessed field never silently reshapes a switch. |
| `--toggle-knob-shadow` | the shadow on the switch **knob** (`.toggle input::after`) — for a seated, raised or pixel knob. |
| `--style-display` | `font-style` for the display voice (headings, card titles, type-scale samples, avatar). The contract names a font *family* but never its *style*, so a kit whose register leans forward — broadcast, racing, editorial — otherwise needs a `kit.css` to say `italic`. Falls back to `normal`. |
| `--weight-display` | the display voice's `font-weight` (default `700`). Reported by `frutiger-aero`: a register whose headings are *light* could not be expressed, because the weight was hard-coded on the display selectors. Same shape as `--style-display` — the contract named the display family but neither its style nor its weight. |
| `--focus-inset` | the width of an **inset** focus ring on buttons, painted inside the silhouette. `clip-path` clips `outline` along the diagonal, so a chamfered kit loses its keyboard focus indicator entirely; `--focus-inset: 2px` restores it where the chamfer cannot reach. Default `0` = off. |
| `--check-appearance` + `--check-bg` / `--check-border` / `--check-checked` | squares the checkbox and radio. Native controls ignore `border-radius`, so a kit with `--radius-pill: 0px` still renders round radios — a real break of a pixel/90s kit's only rule. Declare `--check-appearance: none` with a box; the checked state is a filled box. Defaults are `revert` (the browser's own rendering). |
| `--fill-bg` | the fill behind `.bar > i` (progress) and `.avatar`. Both were a hardcoded smooth two-stop accent ramp, so a kit could not make them hard-stopped, dithered or blocky. Falls back to the accent→accent-2 ramp. |
| `--pixel-render` | sets `image-rendering` on every element carrying a background image (page ground, media panels, signature tiles, `img`). `pixelated` is what makes a **low-resolution** asset scale up into chunky pixels instead of a soft blur. |

## Non-smooth kits (pixel art, 8-bit, 90s chrome)

A pixel kit fails in a specific way: the palette and the pixel *font* are right, but every
surface is still smoothly rendered, so it reads as "retro colours" rather than as a low-resolution
screen. Smoothness enters through five doors, and all five have to be shut:

1. **Curves.** Set `--radius-*` to `0px`. A rounded pixel UI does not exist. Note that native
   checkbox/radio ignore `border-radius` — square those too with `--check-appearance: none` plus
   the `--check-*` box tokens, or the kit's one absolute rule is visibly false.
2. **Soft shadows.** Use **zero-blur offset** shadows (`4px 4px 0 0 var(--border)`) — a dark
   square offset is the pixel idiom; a blurred drop shadow is a modern one.
3. **Gradients.** Use hard stops (two stops sharing a position) or a dither
   (`repeating-conic-gradient(<a> 0 25%, <b> 0 50%)` with `background-size: 2px 2px`) instead of a
   smooth ramp. A `--bg` that fades is the single biggest giveaway.
4. **Scaled artwork.** `--pixel-render: pixelated`. Then **draw the asset small** — a 160x100 SVG
   scaled to fill the page gives genuinely chunky pixels; drawing it at full size and scaling it
   renders smooth and defeats the purpose.
5. **The blur/glow door.** Set `--blur: none` and avoid `backdrop-filter`. If the kit wants depth,
   use a hard offset or a stepped border, not a bloom.

Also worth doing: give the media panels a dither via `--media-bg`, and set `--wash` to the ground
colour so no radial gradient sits over the page. If the kit wants corners that are "cut" rather
than rounded, supply a **stepped** `--clip` polygon (a staircase of 1px/2px steps) — that reads as
pixel-art geometry where a straight diagonal reads as a modern chamfer.

## `kit.css` — the escape hatch (optional)

The token contract carries a design's *colours, type, shape and depth*. It cannot carry a
**construction**: a panel built from a white underlayer plus a clipped layer on top, a component
that needs its own pseudo-elements, bespoke patterning. When a kit genuinely needs that, it ships
`kit.css` beside `tokens.css` and the build links it into that kit's lab automatically.

Rules for `kit.css`:

1. It may only touch the shared lab's **component selectors** (`.card`, `.btn`, `.input`, …)
   using the kit's own tokens — no inventions the lab has no markup for.
2. It must never hardcode a colour. Go through `var(--token)` like everything else.
3. It must be small enough to explain in a paragraph, and the kit README must say what it does
   and why the tokens alone were insufficient.
4. It is per-kit. If two kits need the same construction, the *lab* or the contract is missing
   something — fix that instead of copying the stylesheet.

A worked example: a two-layer panel needs `position: relative` plus a `::before` offset underlay,
which no colour token can express:

```css
.card { position: relative; isolation: isolate; }
.card::before {
  content: ""; position: absolute; inset: 0; transform: translate(4px, 4px);
  background: var(--<kit>-canvas); clip-path: var(--clip); z-index: -1;
}
```

**The boundary:** bespoke vector artwork is not a theme. If a design's identity lives in custom
SVG geometry, that is a front-end, not a reusable kit — ship the SVG under `assets/` and let
`kit.css` place it, but do not claim the theme carries it. A kit is judged on whether it
*identifies* a design at 200×120, not on reproducing one screen pixel-for-pixel.

## A token can hold drawn artwork (when gradients genuinely cannot)

A *motif* is a different thing from bespoke artwork: it is part of the skin, and a token may
carry it as an inline SVG data URI. Reach for this when a form is organic and gradients keep
failing — a barbed vine built from `repeating-linear-gradient` reads as plaid, tartan or fencing
because a sprig needs a curve and a spur at an angle to the stem; a rose built from nested
radial rings reads as a bullseye, and no amount of uneven petal placement fixes it, because
rings have no petal *divisions*.

```css
--gothic-rose:
  /* drawn bloom: an asymmetric spiralling line reads as a rose where rings cannot */
  url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0…") center / 92px 92px no-repeat,
  radial-gradient(circle at 50% 46%, #6d0d15 0%, #2a060a 72%);
```

Rules that save real time:

1. **Use base64, not hand-percent-encoding.** A manually encoded URI is easy to double-encode
   (`#` → `%23` in the source, then `%` → `%25`), and it then fails *silently* — the tile renders
   blank with no console error in the tile, just a `net::ERR_INVALID_URL` request failure.
2. **A data URI contains a semicolon** (`…;base64,`), so any tooling that parses `tokens.css`
   with a naive `[^;]+` regex will truncate the value at `;base64` and produce a broken
   declaration. Parsers must track quote state and paren depth. (The reference `build.py`
   does; check yours.)
3. **Give it a base layer.** A drawn motif is usually line art, so pair it with a colour or
   gradient layer beneath, or the tile shows only the kit's flat surface.
4. **Don't wrap a data URI in `url()` for an HTML `src`** — `url(...)` is CSS syntax. That
   mistake looks exactly like a rendering bug and wastes a debugging cycle.
5. Scale it explicitly: `center / 92px 92px no-repeat` for a single mark, `0 0 / 74px 74px repeat`
   for a tiled field.

## kit.json

```json
{
  "name": "Quiet",
  "tagline": "Calm surfaces for tools you live in",
  "index": "03",
  "order": 30,
  "fonts_url": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
  "fonts_label": "Inter",
  "mode": "dark",
  "source": "derived from simple-website-test",
  "tags": {
    "mood": ["calm", "precise", "soft"],
    "use": ["app", "docs"]
  }
}
```

- `order` — gallery sort key. Leave gaps (10, 20, 30…) so kits can be inserted later.
  The gallery number (`01`, `02`, …) is **derived** from this; a hand-written `index` field is
  ignored and reported as stale, so don't bother numbering by hand.
- `tags` — the facets the gallery filters by (below). Optional `era`, then `mood` and `use`.
  A flat list is still accepted for old files and lands entirely in `mood`.
- `use_when` — optional one-liner for the generated picker table in `AGENTS.md`
  ("portfolio, product marketing for dev tools"). Falls back to `tagline`.
- `signature` — optional list of token names to render in the lab's **Signature** section.
  Default behaviour without it: every `--<slug>-*` token is treated as signature material.
  Declare it explicitly when your kit's bespoke tokens are named descriptively instead
  (e.g. `["--nebula-1", "--starfield", "--halo-star"]`). Unknown names are reported as warnings.
- `mode` — `dark` | `light`. Is the **Tone** facet (there is no `tone` key: two sources for one
  value drift apart) and is not repeated as a chip on the card — the card's ground already is it.
- `fonts_url` — a single Google Fonts URL with every family/weight the kit uses. Empty
  string = system fonts only.
- `source` — where the palette came from. Be honest; "original" is fine.

## DESIGN.md rules

1. `version: alpha`, then `name:` and `description:`. Required.
2. `colors:` must define at least `primary`, `secondary`, `tertiary`, `neutral` — these are
   the spec's own names, not the CSS token names. Keep them mapped to the accent/surface
   family: `primary` = the action colour, `neutral` = the page ground.
3. **Hex colours are quoted strings.** `primary: "#00e5ff"`. Unquoted `#…` breaks YAML.
4. **Negative dimensions are quoted.** `letterSpacing: "-0.02em"`.
5. Sections, in this order, skipping any you don't need:
   Overview · Colors · Typography · Layout · Elevation & Depth · Shapes · Components ·
   Do's and Don'ts. Out-of-order sections produce linter warnings.
6. `components:` is where the kit earns its keep. Define at least `button-primary`,
   `button-primary-hover`, `button-secondary`, `card`, `input`, `badge`. Reference colours
   with `{colors.primary}` — never re-type a hex.
7. **Variants are siblings, not nested**: `button-primary-hover`, not `button-primary.hover`.
8. Typography sub-properties: only `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`,
   `letterSpacing`, `fontFeature`, `fontVariation`. A typo is silently dropped.

## Quality bar

- **Contrast:** `--text` on `--bg` ≥ 7:1, `--text-muted` on `--surface` ≥ 4.5:1,
  `--text-invert` on `--accent` ≥ 4.5:1, and `--text-dim` ≥ 4.55:1 against `--bg` and
  `--surface`. **Carve-out:** when `--surface-2` deliberately *inverts* the kit (a dark well
  inside a light shell, or the reverse — cyber-angel's `#242424` panel), no single `--text-dim`
  can clear both families; the provable ceiling on the inverted ground is 3.31:1. In that case
  the paired `--text-on-surface-2*` tokens carry that tier, and the kit must state the ceiling
  in its README rather than lightening the ground. Run the linter; fix warnings.
- **Grade the ink against the pixels it actually sits on — composite translucent grounds.** An
  ink sitting on a tint must be measured against the **composited** colour, not against the
  tint's declared value and not against the solid underneath it. Concretely: a badge with
  `--accent-soft` (a ~16% tint of the accent) behind `--accent-ink` is graded as
  `ratio(accent-ink, composite(accent-soft over the surface))`. This is the check that gets
  missed — grading against solids alone passed nine kits whose accent badges, alerts and
  secondary-button labels rendered at 3.3–4.4:1. `tools/verify-lab.cjs` now composites the real
  DOM stack and fails the kit, so treat a `composited text contrast` error as a real defect.
- **`--accent-ink` is required in practice, not optional in spirit.** If a kit uses the accent
  as text anywhere (eyebrow, link, active nav, badge label, secondary button), declare
  `--accent-ink`; falling back to `--accent` means the *fill* colour is being used as a label.
- **One accent, one second accent.** A third "look at me" colour is how kits start looking
  like a rainbow. Status colours don't count toward this.
- **Typography comes from a real pairing**, not five fonts. Two families (display + body) and
  a mono is the usual maximum; a single family is also a valid answer.
- **The kit must be recognisable in a 200×120 thumbnail.** If you can't describe it in one
  sentence, it isn't a kit — it's a screenshot.
- **Never invent a value you can derive.** If a colour is a 12% tint of the accent, express
  it as `rgba(...)`/`color-mix()` — say so in the README.
- **Every signature token must be legible at 168×72 on the tile base (`--surface-2`).** This is
  the most-repeated failure in this library: an overlay tuned for subtlety over a mid-tone ground
  (a mist, a light ray, a sheen, a white wash) renders as an empty chip over a near-white or dark
  tile, so the kit's whole premise looks like nothing. Check the tiles, not just the page — and if
  the token is an overlay, give it enough presence (or a second layer) to survive on its own. Two
  motifs is plenty; a third weak one dilutes the two strong ones.

## Self-check before you call it done

```bash
cd H:/Work/design-kits
python tools/build.py                          # generates lab + gallery, lints every kit
npx -y -p @google/design.md designmd lint kits/<slug>/DESIGN.md
```

Both must be free of *errors*. Warnings you consciously keep should be noted in the kit's
README ("`contrast-ratio` warning on `badge` is intentional: it is decorative only").
