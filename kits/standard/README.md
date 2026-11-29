# Standard

**The default product look, done carefully.**

`240` · light · `Inter · JetBrains Mono` · source: original

## Stance

Standard is the kit for work where the design must not become the subject: SaaS marketing and
pricing pages, admin consoles, client projects whose own brand is the only colour worth arguing
about. It is a gray-50 page, white cards, a 1px hairline at `#e3e6eb`, corners between 6px and
12px, one blue at `#2563eb`, and two shadows that are barely shadows.

The whole method is *restraint*, and it is deliberately harder than decoration. Every value is a
default value chosen once and then measured: nothing is translucent, nothing glows, nothing is
chamfered, there is no gradient on the page ground, and no headline is coloured. Hierarchy is
bought with rule weight, a small type step and space — in that order.

It should look *undesigned on purpose*. If a reviewer says "nice theme", it has overshot; the
correct reaction is none at all.

## Key choices

- **One blue, used as a fill.** `--accent #2563eb` paints the primary button, the focus ring, the
  active tab rule, the progress bar and the avatar. Any *text* in that family goes through
  `--accent-ink #1d4ed8`, which measures 6.08:1 on `surface-2` and 5.46:1 on its own 8% tint —
  the fill colour measures 4.21:1 on that same tint, under the floor for a 13px label.
- **Two shadows are the entire depth model.** `--shadow-1: 0 1px 2px rgba(16,24,40,.06)` is the
  card edge — one pixel of offset at 6%, so a white card separates from the gray ground without a
  heavier border. `--shadow-2: 0 12px 32px rgba(16,24,40,.12)` is for surfaces that genuinely
  float: menus and modals. Nothing inline, nothing hovered and nothing in the page fragment ever
  gets the second one. `--glow` and `--blur` are literal `none`.
- **The hairline does the work a shadow would do elsewhere.** `--border-w: 1px` on every edge, so a
  button, a card and an input seated together cannot disagree about rule weight. `--border
  #e3e6eb` draws every structural edge; `--border-strong #cdd3dc` carries the two rules that have
  to hold a row — the table-head underline and an unvarianted button's rim.
- **No signature tokens — on purpose.** This kit identifies by measure (radii, border weight,
  elevation), so the lab renders its **Geometry** specimen instead of a Signature strip. That is
  the documented, correct outcome: a decorative motif here would be the defect, not the missing
  piece. Do not "fix" it by inventing a `--standard-*` token.
- **Inter, and that is shared with `letterhead` on purpose.** The two kits are meant to be
  distinguishable by ground, rule and warmth rather than by body face — a serif on Standard would
  turn it into `letterhead` with a blue accent. JetBrains Mono carries figures, table heads,
  badges and token names, with tabular figures on.
- **Display is small and tight.** `--mast-h1: 2.05rem`, `--weight-display: 600`,
  `--tracking-display: -.015em`. A 4rem headline is already a design opinion; this register does
  not have one.
- **Nothing is translucent.** The only composite in the kit is `--accent-soft` (8% of the accent)
  behind a badge plate and behind the input's focus halo. Everything else — page, cards, fields,
  the media plate (`--media-op: 1`) — is opaque.
- **One ramp, one place.** `--accent-2 #4338ca` exists as the far stop of the media plate only.
  Progress and avatar use `--fill-bg: var(--accent)`, a single colour, because a two-stop ramp on
  an 8px bar is decoration at a size that cannot carry it.

**Not `glass`:** `glass` is translucent over a pastel gradient — the ground is the design and you
see through the panels. Standard is opaque and neutral: a flat `#f7f8fa` page, white cards and a
single blue. Nothing in this kit is seen through anything.

**Not `quiet`:** `quiet` is the same subtraction at night and in app chrome — near-black indigo, a
soft periwinkle, muted panels. Standard is the daylight marketing/product register: gray page,
white cards, a brighter blue, and a light-page contrast model where the binding ground is the
palest stop rather than the brightest.

## Ground truth

| Token | Value | Note |
|---|---|---|
| `--bg` | `#f7f8fa` | one flat stop, no gradient to resolve |
| `--bg-2` | `#ffffff` | literal hex, so the audit can resolve it |
| `--surface` / `--surface-2` | `#ffffff` / `#f2f4f7` | card, then exactly one step down |
| `--border` / `--border-strong` | `#e3e6eb` / `#cdd3dc` | every structural edge / the two row-holding rules |
| `--text` | `#111827` | 17.74:1 on white, 16.69:1 on the ground |
| `--text-muted` | `#4b5563` | 6.86:1 on `surface-2` |
| `--text-dim` | `#5f6773` | 5.19:1 on `surface-2` (adjusted — see below) |
| `--accent` / `--accent-hover` | `#2563eb` / `#1d4ed8` | fill, then one step down |
| `--accent-ink` / `-hover` | `#1d4ed8` / `#1e40af` | text in the accent family |
| `--accent-2` | `#4338ca` | the media plate's far stop only |
| `--ok` / `--warn` / `--danger` / `--info` | `#047451` / `#92400e` / `#b91c1c` / `#0d6f8a` | ok and info darkened |
| `--shadow-1` / `--shadow-2` | `0 1px 2px rgba(16,24,40,.06)` / `0 12px 32px rgba(16,24,40,.12)` | the whole depth model |
| radii | `6 / 8 / 12 / 999px` | buttons 8, cards 12, badges pill |
| `--dur` / `--ease` | `.15s` / `ease` | the browser's own curve |

## Adjusted, with the measurement that forced it

Three values in the brief's starting palette did not clear their floor, so they moved — and only
they moved. Measured against the worst ground each token can land on, which for a light kit is
`#f2f4f7` with the 8% accent tint composited over it (that tint is what makes a caption fail
while the solid ground passes):

- **`--text-dim` `#646c7a` → `#5f6773`.** `#646c7a` is fine on a solid ground (4.80:1 on
  `surface-2`, 5.29:1 on white) but measures **4.31:1** on the tinted ground, below the 4.55:1
  floor. `#5f6773` measures **4.66:1** there and 5.19:1 on the field tone. This is the token that
  backs every caption, hint and table head, so it was not left short.
- **`--ok` `#047857` → `#047451`.** 4.47:1 on the tinted ground; the darkened emerald is 4.72:1
  (5.26:1 on `surface-2`). Same hue, slightly lower value.
- **`--info` `#0e7490` → `#0d6f8a`.** 4.36:1; now 4.68:1 (5.21:1 on `surface-2`).

Everything else in the brief's palette measured as declared, `--text-invert #ffffff` on `--accent`
included — 5.17:1, which is why the primary button keeps a white label rather than inverting it.

## Contrast (measured, `tools/contrast-audit.py`)

| Pair | Worst ground | Ratio | Floor |
|---|---|---|---|
| `--text` | `--surface-2` + 8% accent | 14.45:1 | ≥ 7 ✓ |
| `--text-muted` | `--surface-2` + 8% accent | 6.16:1 | ≥ 4.5 ✓ |
| `--text-dim` | `--surface-2` + 8% accent | 4.66:1 | ≥ 4.55 ✓ |
| `--accent-ink` | `--surface-2` + 8% accent | 5.46:1 | ≥ 4.5 ✓ |
| `--ok` | `--surface-2` + 8% accent | 4.72:1 | ≥ 4.5 ✓ |
| `--warn` | `--surface-2` + 8% accent | 5.78:1 | ≥ 4.5 ✓ |
| `--danger` | `--surface-2` + 8% accent | 5.27:1 | ≥ 4.5 ✓ |
| `--info` | `--surface-2` + 8% accent | 4.68:1 | ≥ 4.5 ✓ |
| `--text-invert` on `--accent` | `#2563eb` | 5.17:1 | ≥ 4.5 ✓ |
| `--focus-ring` | `--surface-2` + 8% accent | 4.21:1 | ≥ 3 (graphical) ✓ |
| `--accent-2` | `--surface-2` + 8% accent | 6.44:1 | ≥ 3 (graphical) ✓ |

`11 pairs checked against 8 grounds, 0 failing` — the binding pair is `--text-dim` on the accent
tint, at 4.66:1. `designmd lint` reports 0 errors and 0 warnings, and `tools/verify-lab.cjs`
ends `PASS  standard`.

## Trade-offs

- **Muted and primary are the same grey-blue family; the step from 14.45:1 to 6.16:1 is the
  hierarchy.** The alternative — a lighter "secondary" grey — is exactly what puts captions under
  4.5:1 on the ground the page actually uses.
- **One family means every distinction is size + weight + space.** There is no display face to
  lean on, which is the point: nothing about the page announces a designer, and nothing about it
  can drift out of alignment either.
- **Two shadows and a hairline is a thin depth budget.** Inline controls cannot be lifted out of
  the page — they change colour or border weight instead. That is under-designed for a launch
  page, which is why `keynote` exists and why this kit is scoped to product and marketing pages
  that expect to be scanned rather than admired.
- **`--surface-2` as the input fill** (the lab's field contract) means fields are the cool grey
  step rather than white-on-white with a rim. On a white card it reads as the standard "filled"
  form; a bordered white field would need a `kit.css`, and this kit does not ship one.

## When to use

Pricing and marketing pages for a product that does not want a personality, admin consoles and
settings screens that will be screenshotted into a deck, dashboards that are mostly reading, and
client work where the client's brand — not yours — supplies the colour.

Not for: launch pages that need a stage (`keynote`), editorial or report work (`ledger`,
`letterhead`), anything translucent (`glass`), or a dark app shell (`quiet`).
