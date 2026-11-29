---
version: alpha
name: Letterhead
description: Bone paper, a serif display voice at 600, hairline rules and one oxblood — the kit for proposals, reports and anything a firm signs.
colors:
  primary: "#7a2a2a"
  primary-hover: "#8f3333"
  primary-ink: "#7a2a2a"
  secondary: "#34534a"
  tertiary: "#2f4f7a"
  neutral: "#f7f3ec"
  surface: "#fdfaf5"
  surface-2: "#f1ebe1"
  tint: "#f4ebe7"
  on-primary: "#fbf7f0"
  text: "#211d17"
  text-muted: "#4f483d"
  success: "#2c6a4a"
  warning: "#7a5300"
  error: "#8f2f22"
typography:
  display:
    fontFamily: "Source Serif 4"
    fontSize: 2.2rem
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.01em"
  heading:
    fontFamily: "Source Serif 4"
    fontSize: 1.3rem
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  body:
    fontFamily: Inter
    fontSize: 0.95rem
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: Inter
    fontSize: 0.78rem
    fontWeight: 500
    lineHeight: 1
  caps:
    fontFamily: "IBM Plex Mono"
    fontSize: 0.75rem
    fontWeight: 400
    lineHeight: 1
    letterSpacing: "0.1em"
  data:
    fontFamily: "IBM Plex Mono"
    fontSize: 0.8rem
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: '"tnum"'
rounded:
  sm: 2px
  md: 3px
  lg: 4px
  pill: 999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
  button-secondary:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
  button-secondary-hover:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.primary-ink}"
    rounded: "{rounded.sm}"
  button-danger:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.error}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: 20px
  card-elevated:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
  card-title:
    textColor: "{colors.text}"
    typography: "{typography.heading}"
  card-media:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.sm}"
  input:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: 12px
  badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.caps}"
    rounded: "{rounded.pill}"
    padding: 4px
  badge-accent:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.caps}"
    rounded: "{rounded.pill}"
  badge-success:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.success}"
    typography: "{typography.caps}"
    rounded: "{rounded.pill}"
  badge-warning:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.warning}"
    typography: "{typography.caps}"
    rounded: "{rounded.pill}"
  badge-danger:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.error}"
    typography: "{typography.caps}"
    rounded: "{rounded.pill}"
  alert-info:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.sm}"
    padding: 12px
  alert-ok:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.success}"
    rounded: "{rounded.sm}"
    padding: 12px
  alert-warning:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.warning}"
    rounded: "{rounded.sm}"
    padding: 12px
  alert-danger:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    rounded: "{rounded.sm}"
    padding: 12px
  table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.caps}"
  chart-series-1:
    backgroundColor: "{colors.primary}"
    rounded: "{rounded.sm}"
  chart-series-2:
    backgroundColor: "{colors.secondary}"
    rounded: "{rounded.sm}"
  link:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.body}"
---

## Overview

Letterhead is the page a firm puts its name on. Bone paper, a serif at semibold, hairlines,
and one oxblood that appears as a fill, a rule or a link — never as a headline. It is the
warm sibling of `ledger`: same grammar of ink and rule, opposite temperature, and the
difference is carried by face and ground rather than by decoration.

The register is deliberately narrow, because the subjects it is for — a proposal, an annual
report, a heritage brand page, a law or consulting site — reward restraint and punish
invention. There is no gradient, no glow, no blur, no texture and no chamfer anywhere in the
kit. Hierarchy comes from space, from rule weight, and from one weight step in the display
face.

One sentence: *bone paper, a serif at 600, hairline rules, and one oxblood filling what it
needs to fill.*

## Colors

- **Primary (#7a2a2a):** oxblood. It is the only action colour and it is used as a **fill**:
  the primary button, the focus ring, one active tab underline, one chart series. Hover is
  `#8f3333`, the same hue one step up — never a second colour.
- **Primary-ink (#7a2a2a):** the same oxblood, declared separately because a fill and a label
  are graded against different grounds. As text it measures **7.19:1** on the worst ground
  the kit can put it on. Links, eyebrows, secondary-button labels and accent badges use this,
  never `primary` — the doctrine that the fill colour is not a text colour is what
  `--accent-ink` exists for.
- **Secondary (#34534a):** deep green. It appears in exactly one role — the second chart
  series — so that a two-series chart is legible without introducing a second brand colour.
  It is never a call to action.
- **Tertiary (#2f4f7a):** the informational blue, the quietest member of the status family.
- **Neutral (#f7f3ec):** the page. Bone, not ivory and not cream: it carries a little grey so
  a serif at 600 reads as printed rather than as vintage.
- **Surface (#fdfaf5) / surface-2 (#f1ebe1):** two paper steps. A card is a fresh sheet laid
  on the page; an input or a nested panel is the same paper one shade down, which is how a
  printed form separates a box from the sheet without a fill colour.
- **Tint (#f4ebe7):** `--accent-soft` (7% oxblood) composited over `--surface`, quoted as a
  solid because it is what the eye sees. It backs accent badges and the secondary button's
  hover. The declared token stays `rgba()` so it also works over the darker paper.
- **On-primary (#fbf7f0):** the label on an oxblood fill. Cream, not white — see Elevation &
  Depth for why the difference is a measurement, not a mood.
- **Text (#211d17) / text-muted (#4f483d):** two ink steps, both contrast-guaranteed
  (**12.6:1** and **6.8:1** on the worst ground). Muted is a body colour here; dimming body
  copy is what makes a document look cheap.
- **Success (#2c6a4a) / warning (#7a5300) / error (#8f2f22):** pressed-in versions of the
  standard status hues, each darkened until it clears 4.5:1 on paper (**4.82**, **5.14** and
  **6.07**). A saturated UI green on bone is the fastest way to look like a web app.

`--text-dim: #675d4e`, `--border: #ddd4c4`, `--border-strong: #b9ac97` and
`--overlay: rgba(33,29,23,.5)` are in `tokens.css` but not in the map above: the DESIGN.md
component schema has no property that can carry a line colour, and the map's names are the
spec's (`primary`, `neutral`, …), not the CSS token names.

## Typography

Two families and one monospace, and the pairing is the kit's identity at thumbnail size.

- **Source Serif 4, 600** — the display voice: the masthead, card titles, the type scale. The
  optical-size axis (`opsz 8..60`) is requested so the face is cut for 2.2rem rather than for
  a paragraph. It is set at semibold because a firm signs in weight 600; 700 tips the page
  from "printed" into "poster". Fallbacks run to Georgia and Times so a failed webfont still
  lands on a serif.
- **Inter, 400/500/600** — the body voice, and the deliberate half of the `standard`/`ledger`
  family: a serif at UI size reads as an editorial site, not as a corporate document. Every
  label, caption, table cell and button in this kit is Inter.
- **IBM Plex Mono, 400/500** — eyebrows, table heads, badge labels, code, figures. Tabular
  figures are on for numbers. A firm's documents are full of numbers, and a column of them
  should not breathe.

Display tracking is `-0.01em` and caps tracking `.1em`: enough to space a small-caps eyebrow,
not enough to turn it into a logo.

## Layout

One centred column at a 1040px measure, the page's own rhythm, no exceptions. What this kit
changes is the *interval* between blocks: a section is separated by a full-weight hairline
(`--border`) and 2.25rem of air, never by a fill or a card. The header carries the sheet's
head — a horizontal pressed rule across the top of the masthead, then the eyebrow, then the
headline, then one line of lede — and the rest of the page is set beneath it like body copy
on a letter.

Cards are a responsive grid that collapses to one column on a phone. Nothing inside a card
is centred; a document is read from a left margin, and a centred paragraph is a pamphlet.

Display type stays small: `--mast-h1: 2.2rem`. A 3rem masthead on a bone ground is a startup
page with a serif face on it, which is exactly the failure this kit is designed to avoid.

## Elevation & Depth

Almost none, and the little that exists is physical rather than optical:

- `--shadow-1` (`0 1px 2px rgba(33,29,23,.05)`) is the shadow a sheet of paper casts — 5%
  ink, 2px of falloff. A card is a sheet, not a floating object.
- `--shadow-2` (`0 14px 36px rgba(33,29,23,.12)`) exists only for modals, where something
  genuinely does sit above the page.
- `--glow: none` and `--blur: none` are hard zeros. Nothing in this kit emits light or
  frosts; a glow on paper is a photograph of a screen.
- Depth that *is* used is letterpress: `--input-inset` sets a field into the sheet (a 1px
  highlight over a faint shadow), and the `--letterhead-deboss` head rule — a pressed pair,
  doubled 7px apart, 18px into the masthead's top margin — marks the sheet's head. Both are
  single hairlines, which is the point: the kit's whole depth budget is two pixels. The pair is
  anchored inside the margin rather than on the edge because a 2px band flush to the top of a
  page reads as a crop artifact, not as an impression.

`--text-invert` is cream (`#fbf7f0`) rather than white on purpose: on `#7a2a2a` it measures
**8.97:1**, and pure white would measure higher but read as a screen label rather than as
ink on a coloured ground.

## Shapes

A printed box has corners, but they are the radius of a printing plate: `--radius-sm: 2px`,
`--radius-md: 3px`, `--radius-lg: 4px`. The largest corner in the kit is 4px, and there is no
larger value to reach for. Badges are the single exception (`--radius-pill: 999px`) — a
status chip is a label, and a label is allowed to be a lozenge.

`--cut: 0px` and nothing declares `--clip`: a chamfer is another kit's signature, and a
diagonal on a letterhead reads as a folded corner.

Native checkboxes and radios are squared with `--check-appearance: none` and a 2px
`--check-radius`; a round radio in a 2px kit is the one shape that gives the whole thing
away.

## Components

- **button-primary** — an oxblood plate, cream label, 2px corner, no shadow. The only filled
  element above a fold.
- **button-primary-hover** — the same plate one step lighter (`#8f3333`). The button does not
  move or lift; only its fill changes.
- **button-secondary** — the page ground as a plate with a 1px oxblood-tinted rim and an
  `accent-ink` label. On hover the fill becomes the 7% tint, which is a paper wash, not a
  highlight.
- **button-danger** — the same construction with `error` as label and rim. Destructive is
  never a filled red here; it is an outlined word.
- **card** — a sheet (`--surface`) with a `--border` hairline and a 4px corner. `card-elevated`
  steps down to `--surface-2` and adds `--shadow-2`; there is no third level.
- **card-media** — the ruled sheet (`--letterhead-sheet`) at full opacity: a sample of the
  paper, not a coloured panel. This is where the kit's material shows at card scale.
- **input** — `--surface-2` fill, `--border` rim, set into the sheet with `--input-inset`;
  focus is a 3px `--accent-soft` halo plus an oxblood rim, which is a printed box being
  ruled in, not a glow.
- **badge** — a pill in the mono, uppercase at `.1em`. `badge-accent` is the tint with
  `accent-ink`; the status badges are the ground with the status colour as the word, because
  a coloured pill reads as an alert and this register has no alerts to spare.
- **table-header** — mono caps in `--text-muted` over a `--border-strong` rule. Tables are
  the native form of this kit; nothing here should look like a data app.
- **chart-series-1 / chart-series-2** — oxblood and deep green, the only two-series palette.
- **link** — `accent-ink`, underlined on hover at 45% opacity, so a link is still a word in a
  sentence rather than a button.

## Do's and Don'ts

- **Do** let the headline be small. 2.2rem at 600 with a hairline under it outranks a 3.5rem
  headline on this ground.
- **Do** use the oxblood as a fill. One filled button per page is the budget; the link colour
  is the same ink for a reason.
- **Do** separate with rules and space. A hairline plus 2.25rem is this kit's section break.
- **Do** keep body copy at `--text-muted`, not `--text-dim`. Dim is for captions and hints.
- **Do** set the display face at 600. 700 makes the page shout and 500 makes it soft.
- **Don't** put a hue on type. Headlines, body and labels are ink; the accent fills things.
- **Don't** add a gradient, a glow, a blur, a texture or a shadow with more than 2px of
  falloff. None of them belong on paper.
- **Don't** go above a 4px radius or below 2px. The window is narrow on purpose.
- **Don't** use the serif for body copy at UI sizes — that is `ledger`'s problem and it reads
  as an editorial site.
