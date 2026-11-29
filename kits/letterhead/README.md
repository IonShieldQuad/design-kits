# Letterhead

**Bone paper, serif display, one oxblood accent.**

`order 250` · light · `Source Serif 4` · `Inter` · `IBM Plex Mono` · source: original

## Stance

Letterhead is the page a firm puts its name on. Bone paper, a serif at semibold, hairline
rules and one deep oxblood — the register of a proposal, an annual report, a letter of
engagement, a heritage brand page. Nothing in it is designed to be noticed; the page is
designed to be *signed*.

The kit's method is subtraction with a hard floor. There is no gradient, no glow, no blur,
no texture, no chamfer, no hue on type, and no corner above 4px (badges are the one pill).
Hierarchy comes from space, from rule weight, and from one weight step in the display face —
in that order. The one accent appears as a **fill** (the primary button, the focus ring, one
active underline, the first chart series) and as `--accent-ink` for links and eyebrows; it is
never a headline colour.

It is the warm half of a deliberate pair. `ledger` takes the cold half — sans, ink on paper,
zero radius — and `letterhead` takes warm, serif and 2px radii. Same grammar of ink and rule,
opposite temperature, and the difference is carried by face and ground rather than by
decoration, so the two are distinguishable at thumbnail size without either one adding a
device the register does not allow.

## Key choices

- **Sharing `Inter` as the BODY face with `standard` is intentional.** The two kits are
  distinguishable by ground (bone vs neutral grey) and by the display face (a serif vs none),
  and body copy is the one place where a shared face costs nothing: at 15px, Inter is the
  correct neutral voice for both. A serif *body* at UI size is the mistake this avoids — it
  reads as an editorial site rather than as a corporate document, and it is exactly what
  separates this kit from an essay.
- **Display type is small.** `--mast-h1: 2.2rem` at weight 600. Size is not how a document
  asserts rank; a rule, a margin and a weight step do that. A 3rem serif masthead on bone
  paper is a startup site with a serif font, which is the failure sentence this kit is judged
  against.
- **One oxblood, two roles, two tokens.** `--accent` fills; `--accent-ink` writes. They happen
  to be the same hex, and they are declared separately because they are graded against
  different grounds — the fill against `--text-invert`, the ink against paper and against its
  own 7% tint.
- **Paper steps instead of fills.** Cards are `--surface` (a brighter sheet on a bone page),
  insets are `--surface-2` (the paper one shade down). No card in this kit is distinguished by
  a colour, only by a hairline and a half-visible tone shift — which is how a printed form
  separates a box from the sheet.
- **Radii are plate-sized:** 2 / 3 / 4px, with pills only for badges. A status chip is a
  label, and a label is allowed to be a lozenge; a card is not.
- **The monospace carries the chrome.** Eyebrows, table heads, badge labels and figures are
  IBM Plex Mono in caps at `.1em`. That is the kit's "printed form" voice, and it is why the
  buttons and labels read as part of the document rather than as UI borrowed from a product.

## Ground truth

| Token | Value | Job |
|---|---|---|
| `--bg` | `#f7f3ec` | bone paper — the page |
| `--bg-2` / `--surface` | `#fdfaf5` | the palest ground: a sheet on the desk, cards |
| `--surface-2` | `#f1ebe1` | inputs, nested panels, badge fills |
| `--text` | `#211d17` | warm near-black ink |
| `--text-muted` | `#4f483d` | body copy |
| `--text-dim` | `#675d4e` | captions, hints, placeholders |
| `--text-invert` | `#fbf7f0` | cream label on the oxblood fill |
| `--accent` / `--accent-ink` | `#7a2a2a` | oxblood — fill, and the ink for links |
| `--accent-hover` / `--accent-ink-hover` | `#8f3333` / `#6a2222` | fill hover, text hover |
| `--accent-2` | `#34534a` | deep green, second chart series only |
| `--border` / `--border-strong` | `#ddd4c4` / `#b9ac97` | hairline, and the firmer input rim |
| radii | `2 / 3 / 4 / 999px` | plate corners; pills for badges |
| `--shadow-1` / `--shadow-2` | `0 1px 2px /.05` · `0 14px 36px /.12` | a sheet; and a modal |
| `--dur` / `--ease` | `.16s` / `ease` | colour moves, the button does not |

## Derived, and why

- **`--text-dim: #675d4e`** — the brief's starting value `#6b6152` measures **4.56:1** on
  `--surface-2` with the 7% accent tint composited over it, which is 0.01 over the 4.55 floor.
  A tenth of a ratio point is not a margin when the browser is also antialiasing the glyphs, so
  it was darkened one step to **4.84:1**. It is still visibly dimmer than `--text-muted`, which
  is the point of the token.
- **`#f4ebe7` (DESIGN.md `tint`)** — `--accent-soft` (7% oxblood) composited over `--surface`.
  The token stays `rgba()` so it also works over the darker paper; the solid is quoted in the
  DESIGN.md map because the lint grades `textColor` against a *solid* `backgroundColor`.
- **`--text-invert: #fbf7f0`** — cream, not white. On `#7a2a2a` it measures 8.97:1; white would
  measure higher and read as a screen label.
- **`--ok / --warn / --danger / --info`** — the standard status hues, each pressed darker until
  it clears 4.5:1 on paper (4.82 / 5.14 / 6.07 / 6.25). A saturated UI green on bone is the
  fastest way to look like a web app wearing a serif.
- **`--accent-2: #34534a`** — one accent is not enough for a two-series chart, and a second
  "brand" colour would be a rainbow. Deep green is the one hue that sits beside oxblood without
  competing, and it is scoped to charts.
- **`--media-bg` / `--wash` / `--fill-bg` / `--input-inset` / `--check-*`** — the optional hooks
  this kit uses. The card media panel is a sample of `--letterhead-sheet` at full opacity; the
  masthead carries `--letterhead-deboss` (paper + one pressed rule) instead of the lab's radial
  bloom; progress and avatar take a flat accent instead of the accent→accent-2 ramp; fields are
  set into the sheet with a 2px inset; checkboxes and radios are squared to 2px.

## Signature material

Two structural gestures, no artwork. Both are facts about paper, so both are expressible as
background layers.

| Token | What it is | Where the lab renders it | Chip σ (luma) |
|---|---|---|---|
| `--letterhead-sheet` | the writing sheet: a margin rule at 18% from the left edge, plus rulings on a 26px pitch in a warm ink at 14% alpha over the paper base | the 1038×166 band (and `.card-media`) | **5.66** DPR 1 / 5.63 DPR 2 — R 4.15 / G 5.99 / B 6.95 |
| `--letterhead-deboss` | letterpress: a 1px paper highlight on a 1px pressed line (50% warm ink), doubled 7px apart with a 2px penumbra, set 18px down from the top of the surface | the 193×70 chip, and the masthead's `--wash` | **15.71** DPR 1 / 15.73 DPR 2 — R 11.91 / G 16.57 / B 18.40 |

Measured by screenshotting the lab's own tile elements in headless Chromium and taking the
luma standard deviation with PIL. For scale: the tile base alone measures **0.4**, so the two
motifs are 14× and 39× a flat plate.

**The sheet does not shimmer.** Its rulings were sampled at page scale (a 1038px band and a
1200×220 probe): every rule is **exactly 1px wide, 26px apart, and identical in value** —
luma 226.97 on every rule row and 250.28 between, at both DPR 1 and DPR 2, with the margin
rule landing at **17.9%** of the width. A repeating gradient with an integer pitch and a hard
double stop cannot beat against the device pixel grid, which is why the pitch is 26px and not
`1.75rem` (28px, or 27.2 at this root).

**On the deboss's placement.** The first draft put the pair flush at y=0 of the masthead. At
1:1 it is unambiguous — 1px highlight, 1px pressed line, 2px penumbra — but at page scale a
2px band on the very top edge of a document reads as a browser or crop artifact, not as
letterpress, and it was judged as one. It is now a **double rule set 18px into the sheet's top
margin**, where it reads as a printed head rule (and clears the 40px masthead padding by 11px,
so it never touches the eyebrow). The same highlight-over-shadow gesture is carried by every
form field through `--input-inset`, so a box is pressed into the sheet rather than laid on it.

## Contrast

Graded against every ground the kit can put a token on — `--surface`, `--surface-2`, `--bg-2`,
`--bg`, and each of those with the 7% `--accent-soft` tint composited over it (8 grounds), plus
`--text-invert` on `--accent`:

| Pair | Measured | Ground it is worst on | Target |
|---|---|---|---|
| `--text` | **12.58:1** | `--surface-2` + tint | ≥ 7 |
| `--text-muted` | **6.77:1** | `--surface-2` + tint | ≥ 4.5 |
| `--text-dim` | **4.84:1** | `--surface-2` + tint | ≥ 4.55 |
| `--accent-ink` | **7.19:1** | `--surface-2` + tint | ≥ 4.5 |
| `--accent-ink-hover` | **8.45:1** | `--surface-2` + tint | — (hover step) |
| `--ok` / `--warn` / `--danger` / `--info` | 4.82 / 5.14 / 6.07 / 6.25 | `--surface-2` + tint | ≥ 4.5 |
| `--text-invert` on `--accent` | **8.97:1** | the fill | ≥ 4.5 |
| `--focus-ring` / `--accent-2` (graphical, never text) | 7.19 / 6.35 | `--surface-2` + tint | ≥ 3 |

`tools/contrast-audit.py kits/letterhead` reports **11 pairs checked against 8 grounds, 0
failing**.

**Worst pair: `--text-dim` at 4.84:1 on `--surface-2` with the accent tint composited over it**
(`#e9ddd4`). That is the token that fails most often in this library and the one that was
darkened from the brief's starting value to clear it.

## Deliberate deviations

- **`--text-dim` is one step darker than the palette brief** — 4.56:1 → 4.84:1, see above. It is
  the only palette value that was moved.
- **`--text-dim`, `--border`, `--border-strong` and `--overlay` are in `tokens.css` but not in the
  DESIGN.md `colors` map.** The DESIGN.md component schema has no property that can reference a
  line colour, and a caption asserts no contrast floor; listing them would only add orphan
  warnings. Their values are stated in DESIGN.md prose.
- **`--glow` and `--blur` are literally `none`, `--cut` is `0px`, and no `--clip` is declared.**
  In this register the zero value *is* the design.
- **No `kit.css`.** Every gesture here — the sheet, the press, the inset field — is a background
  layer or a shadow, both of which the token contract already carries.

## Notes on the linter

`designmd lint` on this kit reports **0 errors and 0 warnings**. The only datum it prints is
the token summary — 15 colours, 6 typography scales, 4 rounding levels, 5 spacing tokens, 23
components. Nothing was kept deliberately and nothing is left documenting an orphan: every
colour in the DESIGN.md map is referenced by at least one component, and the four tokens that
are not in the map (`--text-dim`, `--border`, `--border-strong`, `--overlay`) are named in
DESIGN.md prose instead.

## Trade-offs

- **Small display type is a deliberate ceiling.** It reads as considered at 2.2rem and as
  apologetic if the copy gets long: this kit wants *two lines* of headline, not four.
- **No elevation** means a genuinely floating surface (a menu, a toast) has to lean on
  `--shadow-2` and its hairline. That is fine for documents and visibly under-designed for a
  dashboard that depends on layering.
- **The serif only appears above the body face.** Cards and tables are Inter, so the kit's
  identity at a glance is carried by the masthead, the rules and the oxblood — if a page shows
  none of those three, it looks like `standard` with a warmer ground.
- **A 1px rule is the entire structural vocabulary.** On a low-DPI screen a `#ddd4c4` hairline at
  1.41:1 is nearly invisible; the kit gets away with it because the ground is light and the
  shadow is 5%, but this is not a kit to view on a projector.

## When to use

Proposals, annual reports, letters of engagement, law and consulting sites, heritage brand
pages, conference programmes, and any deck that is going to be printed and handed to someone
who signs it. Use `ledger` when the same document needs to feel colder and more clerical, and
`standard` when the page has to survive a committee.
