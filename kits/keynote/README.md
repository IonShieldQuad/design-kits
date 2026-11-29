# Keynote

**A black stage with small white type.**

`order 245` · dark · `Instrument Sans · JetBrains Mono` · source: original

## Stance

Keynote is a launch-event stage. The room is dark, the screen is small type on black, the margins
are enormous, and one warm 1px line is the only thing on the page that is not white, grey or
black. It exists for the moment a product is announced: a keynote landing page, a deck cover, a
premium B2B page that has to look expensive without looking engineered.

The kit has four moves and no fifth:

1. a **near-black ground with a barely-there falloff** at the top — the light above the stage,
   gone by the fold;
2. **small white type** at a generous measure, so the space around the words does the shouting;
3. **one white action button** with a near-black label;
4. **one thin amber rule** — 1px, in the media panel, as a chart series, as a divider accent.

Nothing glows. Nothing is cut. Nothing is textured. There is no shadow on a card beyond a single
pixel of top-edge light, no radial bloom over the masthead, no chamfer, no drawn artwork in any
token.

**There is no signature motif, and that is a decision, not a gap.** `kit.json` declares no
`signature` and `tokens.css` declares no `--keynote-*` token, so the lab renders the **Geometry**
specimen instead. A kit that identifies by *measure* — a 1px rule, 4/8/12px radii, one 1px catch of
light — does not need a decorative tile, and adding one would be the exact defect this register
forbids.

## Key choices

- **The accent is white.** `--accent` and `--text` are the same `#f5f5f7`. On a stage the brightest
  object is the thing you are meant to press, so the primary action is a white plate with a
  near-black (`--text-invert: #0a0a0b`) label that measures **18.18:1**. Hover steps to pure
  `#ffffff`; the button does not move, glow or lift.
- **`--accent-ink` is the light grey, not the white fill.** Links, eyebrows, secondary-button
  labels and the active nav item take `#dcdce3` (10.76:1 worst case, on the accent-soft tint over
  `--surface-2`). Using the white fill as text would make a link indistinguishable from a button.
- **One warm accent, and it is a line.** `--accent-2: #e0a95a` appears as the media panel's hard
  1px hairline, one chart series and a divider accent. It never becomes a field behind type.
- **The ground is a falloff written in percentages.** `--bg` is
  `radial-gradient(120% 90% at 50% 0%, #1a1a1e 0%, #0e0e11 55%, #08080a 100%)`. The percentages
  are load-bearing: the gallery renders this token into a 118px card, and a px stop would clamp at
  the first stop and read as a flat plate. `--bg-2: #101013` stays a literal hex because the
  contrast audit resolves it as a ground.
- **`--text-dim` was lifted.** The authored `#8b8b95` cleared 4.55:1 on `#101013` and `#1b1b1f`
  (5.63 and 5.09) but measured **4.35:1** on the badge tint composited over `--surface-2`. It is
  now `#92929c`, which measures **4.76:1** on that same composited tint — the binding ground, not
  an average one.
- **Depth is light, not shadow.** `--shadow-1: 0 1px 0 rgba(255,255,255,.05)` is a zero-blur, 1px
  highlight along the top edge — a plate catching the stage light. `--shadow-2` (0 30px 80px) is
  for modals only. `--glow: none`, `--blur: none`, `--wash: none` are hard zeros; the masthead gets
  no bloom because the falloff already lives in `--bg` and a second radial would double it.
- **A single type family is deliberate.** Instrument Sans (500/600/700) sets display, headings,
  body and buttons; JetBrains Mono (400/500) sets eyebrows, labels, badges and figures. At 1.95rem
  a second display face would read as decoration, and this kit's confidence comes from one voice
  saying less. Display is **small and tight** — `--mast-h1: 1.95rem`, `--tracking-display: -.025em`,
  `--weight-display: 600` — because a keynote headline is set at the size a person would speak it.
- **1px everywhere.** `--border-w: 1px` for cards, buttons, inputs, dividers and the amber rule.
  Hierarchy comes from space and one radius step, not from heavier lines.
- **Two optional hooks, both subtractive.** `--media-op: 1` (the default `.85` would grey the
  amber hairline) and `--fill-bg: var(--accent)` (the lab's default is an accent→accent-2 gradient;
  flattened to the white action, the progress bar and avatar stay one colour instead of introducing
  a second gradient range). Neither adds a device; both remove one.

## Contrast

Measured with `python tools/contrast-audit.py kits/keynote` — 11 graded pairs against 12 grounds
(`--surface`, `--surface-2`, `--bg-2` and all three `--bg` gradient stops, each also composited
under `--accent-soft`). The tint over `--surface-2` is `#28282c`, and it is where every close pair
lands.

| Pair | Measured | Target |
|---|---|---|
| `--text` on `--surface-2` + accent-soft (worst) | **13.49:1** | ≥ 7 ✓ |
| `--text` on `--bg` top stop `#1a1a1e` | 15.93:1 | ≥ 7 ✓ |
| `--text` on card `#131316` | 17.03:1 | ≥ 7 ✓ |
| `--text-muted` on `#131316` | 7.96:1 | ≥ 4.5 ✓ |
| `--text-muted` on `--surface-2` + accent-soft (worst) | **6.30:1** | ≥ 4.5 ✓ |
| `--text-dim` on `#101013` / `#1b1b1f` | 6.16:1 / 5.57:1 | ≥ 4.55 ✓ |
| `--text-dim` on `--surface-2` + accent-soft (worst) | **4.76:1** | ≥ 4.55 ✓ |
| `--accent-ink` on `--surface-2` + accent-soft (worst) | **10.76:1** | ≥ 4.5 ✓ |
| `--text-invert` on `--accent` | **18.18:1** | ≥ 4.5 ✓ |
| `--focus-ring` on `--surface-2` + accent-soft (worst) | 10.76:1 | ≥ 3 ✓ |
| `--accent-2` (graphical) worst | 6.99:1 | ≥ 3 ✓ |
| `--ok` / `--warn` / `--danger` / `--info` worst | 7.05 / 7.81 / 6.45 / 6.10:1 | ≥ 4.5 ✓ |

**Worst pair overall: `--text-dim` at 4.76:1 on `#28282c`** (the 6% accent-soft tint composited
over `--surface-2`). It is the reason the dim grey is `#92929c` and not the `#8b8b95` it was
authored at; the failing value measured 4.35:1 on that ground.

`verify-lab.cjs` also samples the rendered pixel behind every text candidate (kicker, eyebrow,
badge, link, secondary/ghost button, card title, card body, input, alert) against the gradient
ground, which is the check a solid-only audit cannot do.

## Lint

`npx -y -p @google/design.md designmd lint kits/keynote/DESIGN.md` — **0 errors, 0 warnings**, one
info (`token-summary`: 21 colours, 6 type scales, 4 rounding levels, 5 spacing tokens, 29
components). Every colour in the `colors` map is referenced by at least one component, so there is
no `orphaned-tokens` warning to explain away, and no `broken-ref` warning: `borderColor` and
`boxShadow` are not used as component sub-keys — line weights, shadows and the gradient ground are
described in prose instead, because the schema drops those keys from the exports.

The build is clean too: `python tools/build.py --only keynote --no-export --no-lint` printed no
warnings and no token-contract gaps. The generated lab carries a **Geometry** section and no
Signature strip (`.geo` present, zero `.tiles`), which is this kit's intended outcome rather than a
missing motif.

## Trade-offs

- **A white action has no colour identity.** It reads as premium because it is the brightest thing
  on the page, not because it is branded. On a light background the same button is invisible —
  this kit only works dark, and it is filed as such.
- **Small display type** means a hero carries less weight than a marketing page normally buys with
  a 3–4rem headline. That is the register; if the page needs to shout, it is the wrong kit.
- **One family** means all differentiation is size, weight, tracking and the mono. There is no
  display face to fall back on when a headline is not landing — the copy has to be good.
- **The gradient ground** cannot be declared in `DESIGN.md`'s `colors:` map (front matter is hex
  only), so the falloff is described in prose and the map carries its three stops plus one flat
  equivalent.
- **`--text-dim` sits close to `--text-muted`** (4.76 vs 6.30 on the binding ground). The step is
  visible but modest; that is the price of lifting a caption grey until it clears a 6% tint.

## When to use it

Product launches, keynote-style landing pages, investor and premium B2B decks — anything where the
subject is announced rather than browsed, and where the empty margin is doing real work. It is a
marketing and presentation kit, not an app chrome: it has no dense table, no dashboard density and
no place to put a sidebar.

**Not this kit:**

- **`carbon`** is the other dark technical kit, and the two are opposites by construction. Carbon is
  engineered neon: a cyan fill, 14px chamfers drawn as clip-paths, mono labels over everything, and
  glow used as a material. Keynote never glows and never cuts a corner — its identity is the white
  action button, the small type and the empty black margin. If the page should look like a machine,
  it is carbon; if it should look like a room, it is keynote.
- **`quiet`** is the same dark canvas in app chrome: more accent colour, larger display type, denser
  layout, built for hours of use. Keynote is built for ninety seconds of attention.
