# Ledger

**Ink on paper — hairlines, small type, no colour.**

`light` · `Archivo · Inter · JetBrains Mono` · source: original

## Stance

Ledger is a printed stock document. Off-white paper, ink, hairline rules, small tight type, and
nothing else: no radius, no shadow, no gradient anywhere, no colour on a single letter. It is the
kit for the page that gets read in a room by people who will ask what line 14 is, and it is the
opposite of a launch page in every decision it makes.

The method is subtraction past the point where most kits stop. A stock document has no second
accent to spend, so hierarchy has exactly three tools: **rule weight**, **type size and weight**,
and **space**. If a part of this kit looks designed, it is because one of those three was used —
never because a colour or a shadow was added.

## This is the cold half of the `ledger` / `letterhead` pair

Both kits are documents, and they share one grammar: paper ground, hairline rules, a small display
voice, one heavy rule where the money lands. What separates them is temperature and face, and the
split is deliberate — the pair exists so a library can offer "printed matter" without offering
only one kind of it.

- **Ledger keeps the cold half:** off-white paper (#f6f6f4, a hair cooler and flatter than bone),
  a **sans** display voice (Archivo, a grotesque cut), and **zero radius**. Ink, paper, and four
  status hues. Nothing in it is warm except the paper's own 2% of yellow.
- **Letterhead takes the warm half:** bone paper, a **serif** display voice, and one oxblood.

Serif plus warmth is the tell. If you are unsure which of the two you want: pick letterhead when
the document is a cover, a mandate or a proposal you want someone to *like*; pick ledger when it is
a report, a spec or a schedule you want someone to *check*.

## Key choices

**The action button is black, and that is the deliberate decision in this kit.** Every other kit in
the library reaches for an accent hue on the primary button; this one uses the ink. A coloured
action button would put a hue on a page that has none, and the eye would then read the button as a
different *kind of object* rather than as the next instruction on the same document. Ink-on-paper
gives the button 18.76:1 with a white label and, more importantly, keeps the page's colour count at
zero for everything that is not a status. Hover is `#2e2e28` — the plate lifts one step of ink, it
does not change colour.

**Links are ink with an underline.** `--accent-ink` is `#12120f`, the same ink as body copy, so a
link is identified by its underline and nothing else. That is how a printed document marks a
reference, and it means the kit never needs a hue to say "clickable". The underline darkens to
`#2e2e28` on hover; it does not turn blue.

**A strong rule is full ink, not a thick grey.** `--border-strong: #12120f`, drawn at the same 1px
as every other line: the table-head rule is the one place the lab's `--border-strong` reaches this
page, and it is why a column head reads as a division rather than as a slightly darker hairline.
Weight here is expressed by *ink coverage*, never by pixel width — the only line that runs heavy is
the total rule, and it does that by being 1px + 4px air + 3px, not by getting thicker.

**Display type is small on purpose: `--mast-h1: 1.9rem`.** A stock document does not shout its
title across a page; the title sits at roughly twice body size and the rules do the framing. This
kit declares its own value against a library band that would otherwise hand it 2.35rem. The
headline carries hierarchy by *weight* (700 Archivo, −0.02em) rather than by scale.

**The page ground is a flat hex, not a layer.** `--bg: #f6f6f4` is one value with no gradient
stops, and `--wash: none` removes the masthead's radial bloom. A gradient on this page would be a
sheen, and a sheen is a light source — the one thing paper is not.

**Zero radius, and the native controls are squared to match.** `--radius-sm` through
`--radius-pill` are all `0px`. Native checkbox and radio ignore `border-radius`, so the kit
declares `--check-appearance: none` with an ink rim and an ink fill when checked; without that the
kit's only absolute rule would be visibly false on the two controls everybody looks at. `--cut` is
`0px`: a corner here is a guillotine cut, not a rounding and not a chamfer.

**Three opt-in tokens exist only to keep a promise.** `--fill-bg`, `--media-bg` and `--media-op`
are declared because the lab's fallbacks are smooth two-stop gradients — the progress bar, the
avatar and the card media panel would each have put a gradient on a page whose one-line premise is
that there is none. `--media-bg` is a grey plate with a hard stop at 55%; `--fill-bg` is solid ink.

## Signature — two rules, measured

Both motifs are the same device the kit is built from, and neither is decoration: one is the ruling
a ledger leaf is printed with, the other is the mark under a total.

| Token | Value | What it is |
|---|---|---|
| `--ledger-rules` | `repeating-linear-gradient(180deg, transparent 0 12px, rgba(18,18,15,.13) 12px 13px, transparent 13px 24px)` over a `#f6f6f4` base | tabular rulings: 1px hairlines at a **24px pitch**, 13% ink, on paper |
| `--ledger-total-rule` | `linear-gradient` with stops at `calc(50% ± …)`: 1px ink, 4px air, 3px ink | the accounting double underline — the one place ink runs heavy |

Both were rendered as `background` on a 168×72 box and measured with PIL (grayscale, per-tile
standard deviation):

| Motif | Size | std-dev | Note |
|---|---|---|---|
| `--ledger-rules` | 168×72 | **5.99** | 3 full-width hairlines land in the tile (rows at 12/36/60px); row luminance swings 216 → 246 |
| `--ledger-total-rule` | 168×72 | **52.23** | 4 ink rows: the 1px rule, then the 3px total; luminance 18 vs 246 |

Measured again on the built lab, where the first token gets the full-width band and the second a
grid chip: `--ledger-rules` at 1040×168 is **6.69**, `--ledger-total-rule` at 195×72 is **51.52**.
The chip is 195px wide rather than 168px because the tile grid stretches its column; the pitch is
unaffected (it is a vertical gradient), which is why the 168×72 figure above is the one quoted.

Neither is a flat plate. The rulings are faint *by design* — a hairline at 13% ink is what a ruled
leaf looks like — but the pattern is 24px on a 72px tile, so three lines are always in frame; the
first hairline sits at 12px rather than 0 so the tile's own top edge never clips one.

**Texture check.** The same token was painted at 1280×400 to stand in for page use: std-dev 6.08,
17 evenly spaced ink rows over 400px. A 24px pitch is 48 device pixels apart at 2×, two orders of
magnitude above an antialiasing fringe, so there is no beat frequency to moiré — it reads as
rulings at any zoom. The lab does not paint this token behind type, so it never sits under a letter
in the shared page.

## Ground truth

| Token | Value | Why |
|---|---|---|
| `--bg` | `#f6f6f4` | the paper stack — 2% warm, one step under the sheet |
| `--bg-2` | `#ffffff` | the sheet white; a literal hex because the audit resolves it as a ground |
| `--surface` | `#ffffff` | cards and panels: the sheet |
| `--surface-2` | `#f2f2ef` | table stripes and wells: paper one shade down |
| `--text` | `#12120f` | ink |
| `--text-muted` | `#4a4a45` | body copy that is not a headline: a step of ink between text and dim |
| `--text-dim` | `#5f5f58` | captions, hints, placeholders: the lightest step that still clears 4.55:1 on the worst ground |
| `--accent` | `#12120f` | the ink *is* the action plate |
| `--accent-hover` | `#2e2e28` | one step of ink, not a hue |
| `--accent-2` | `#6b6b64` | mid grey: second chart series, media plate |
| `--border` | `#dcdcd6` | the hairline — a guide, not a boundary (1.27:1) |
| `--border-strong` | `#12120f` | a strong rule is full ink |
| `--dur` / `--ease` | `.1s` / `cubic-bezier(.2,.6,.2,1)` | a mark being made, not a transition to watch |

## Contrast — measured

Every number below was measured with the WCAG relative-luminance formula; the "worst ground" for
this kit is `--surface-2` with `--accent-soft` (6% ink) composited over it, which resolves to
`#e5e5e2`. `tools/contrast-audit.py` grades 11 pairs against 8 grounds (4 solids, each also plus
the ink wash).

**The palette shipped exactly as specified — no ink needed darkening.** `--text-dim` cleared its
4.55 floor at 5.10:1 on the worst ground on the first measurement, so the usual late fix (dropping
the caption grey two steps) was not needed and nothing in this kit is a compromise between the
brief's colour and the audit's floor.

| Pair | Ratio | Target |
|---|---|---|
| `--text` on `--bg` | **17.34:1** | ≥ 7 ✓ |
| `--text` on worst ground (`#e5e5e2`) | **14.87:1** | ≥ 7 ✓ |
| `--text-muted` on worst ground | **7.06:1** | ≥ 4.5 ✓ |
| `--text-dim` on `--surface-2` | **5.74:1** | ≥ 4.55 ✓ |
| `--text-dim` on worst ground (`#e5e5e2`) | **5.10:1** | ≥ 4.55 ✓ |
| `--accent-ink` on `accent-soft` over white | **16.61:1** | ≥ 4.5 ✓ |
| `--text-invert` on `--accent` | **18.76:1** | ≥ 4.5 ✓ |
| `--text-invert` on `--accent-hover` | **13.66:1** | ≥ 4.5 ✓ |
| `--ok` on worst ground | **5.12:1** | ≥ 4.5 ✓ |
| `--warn` on worst ground | **5.43:1** | ≥ 4.5 ✓ |
| `--danger` on worst ground | **5.64:1** | ≥ 4.5 ✓ |
| `--info` on worst ground | **6.60:1** | ≥ 4.5 ✓ |
| `--accent-2` on worst ground | **4.25:1** | ≥ 3 (graphical) ✓ |
| `--focus-ring` on worst ground | **14.87:1** | ≥ 3 (graphical) ✓ |

The binding ground is the 6% ink wash over `--surface-2`, not the paper: an ink that clears AA on
`#f6f6f4` can still land at 4.4:1 on a tinted badge. The four status hues are specified at values
that already clear that ground, measured at 5.12–6.60:1, which is why they read as stamps rather
than as signal colours.

**No lint warnings are kept.** `designmd lint` reports 0 errors and 0 warnings on `DESIGN.md`;
`contrast-audit.py` reports 0 failing pairs (11 pairs checked against 8 grounds), and
`verify-lab.cjs` ends `PASS  ledger`.

## Deliberate deviations

- **No `era` facet.** The kit quotes no period — a printed document is not a decade — so `kit.json`
  carries no `tags.era` rather than claiming one.
- **`--text-dim` and `--border` are in `tokens.css` but not in the DESIGN.md `colors` map.** The
  component schema has no property that can reference a line colour, and a caption asserts no
  contrast floor of its own; listing them would only create orphan entries whose values nobody can
  reference.
- **`--accent` and `--accent-ink` are the same hex.** That is the point: the fill and the label are
  both ink, and the kit declares both names so a future change to one cannot silently drag the
  other. `--text-invert` is the label *on* the plate, which is why the button is black with white
  type rather than ink with ink type.
- **`--media-bg` is a gradient.** The one exception, and it is a *hard* stop — two flat greys that
  share a position. A plate printed in two passes, not a fade. `--bg` itself stays a flat hex.

## Trade-offs

- **Hierarchy without colour is harder to read at a glance.** A page of ink on paper has no signal
  colour to guide the eye, so the rules have to be placed well; a busy page in this kit will look
  like a form rather than a story. That is the correct failure for this register and a real one for
  a consumer product.
- **Zero radius and zero shadow mean nested surfaces are separated by tone alone** (#ffffff →
  #f2f2ef). On a low-quality panel that step is about one visible grade; the hairline does most of
  the work.
- **The hairline is 1.27:1 against the paper**, so a card edge is a suggestion rather than a
  boundary, and an `input` in this kit is located by its label, its well and its hint more than by
  its rim. Deliberate — a printed rule is a guide, and the brief reserves full ink for the strong
  rule (table heads, totals) so that a heavier field box would have to borrow the total's weight
  and flatten the one contrast the kit depends on. It also means the kit cannot mark a disabled or
  inert region by lightening its edge; it has to use the well tone.
- **Small display type** makes the masthead calm and makes a marketing hero look underpowered. This
  kit is at its best at report scale, where there is enough rule to hold the eye.

## When to use

Financial, legal, consulting and B2B pages; reports, specs and documentation that a board will
review. Reach for it when the content is the argument and the page must not editorialise — a
quarterly statement, a schedule, a specification, a methodology note, a firm's service page. Do not
reach for it to launch something: this register has no enthusiasm in it, and that is the point.
