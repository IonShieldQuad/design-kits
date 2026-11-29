---
version: alpha
name: Ledger
description: A printed stock document — ink on paper, hairline rules, small tight type, zero radius, and no colour on the page.
colors:
  primary: "#12120f"
  primary-hover: "#2e2e28"
  primary-ink: "#12120f"
  on-primary: "#ffffff"
  secondary: "#6b6b64"
  tertiary: "#2f4f7a"
  neutral: "#f6f6f4"
  surface: "#ffffff"
  surface-2: "#f2f2ef"
  text: "#12120f"
  text-muted: "#4a4a45"
  success: "#1f6b47"
  warning: "#7a5300"
  error: "#a52a1f"
typography:
  display:
    fontFamily: Archivo
    fontSize: 1.9rem
    fontWeight: 700
    lineHeight: 1.14
    letterSpacing: "-0.02em"
  heading:
    fontFamily: Archivo
    fontSize: 1.22rem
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
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.08em"
  data:
    fontFamily: JetBrains Mono
    fontSize: 0.8rem
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: '"tnum"'
rounded:
  sm: 0px
  md: 0px
  lg: 0px
  pill: 0px
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
  xxl: 40px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
    height: 42px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.sm}"
    height: 42px
  button-secondary:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
    height: 42px
  button-secondary-hover:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.primary-ink}"
    rounded: "{rounded.sm}"
  button-danger:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 16px
    height: 42px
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
    backgroundColor: "{colors.secondary}"
    rounded: "{rounded.sm}"
    height: 96px
  input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: 12px
    height: 38px
  badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 8px
  badge-accent:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  badge-success:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.success}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  badge-warning:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.warning}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  badge-danger:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.error}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  alert-info:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.sm}"
    padding: 16px
  alert-ok:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.success}"
    rounded: "{rounded.sm}"
    padding: 16px
  alert-error:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.error}"
    rounded: "{rounded.sm}"
    padding: 16px
  table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
  table-cell:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
    padding: 12px
  link:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.body}"
---

## Overview

Ledger is a printed stock document. Off-white paper, ink, hairline rules, small tight type, and
nothing else: no radius, no shadow, no gradient, no colour on any letter. It is the register a
board reads a report in, not the one a launch is announced in.

The method is subtraction taken one step further than a quiet product site. A stock document has
no second accent to spend, so hierarchy has to come from three cheap things: **rule weight**
(hairline for structure, full ink for a strong division), **type size and weight** (small display,
heavy but small), and **space**. Everything that reads as design in this kit is one of those three.

One sentence: *ink on paper — hairlines, small type, no colour.*

## Colors

- **Primary (#12120f):** the action plate, and the ink generally. The primary button is black
  with a white label because a coloured action button would put a hue on a page that has none —
  and the eye would then read the button as a *different kind of object* rather than as the next
  instruction.
- **Primary hover (#2e2e28):** the plate under the pointer. Ink lifted toward grey: the state
  change is weight, not colour.
- **Primary ink (#12120f):** links, eyebrows and secondary-button labels. Links keep their ink and
  carry an underline — the underline is the affordance, so the kit never needs a hue to say
  "clickable".
- **On-primary (#ffffff):** the label on the black plate. 18.8:1.
- **Secondary (#6b6b64):** mid grey. The second chart series, progress fills and the lower half of
  the media plate. It is a tone of the ink, not a second brand colour.
- **Tertiary (#2f4f7a):** the stamp-pad blue, used only for informational status.
- **Neutral (#f6f6f4):** the paper stack. Slightly warm off-white, not white: white is the sheet,
  paper is the ground, and that one step is what makes a card look *placed*.
- **Surface (#ffffff) / surface-2 (#f2f2ef):** the sheet, and the sheet one shade down for table
  stripes and wells.
- **Text (#12120f) / text-muted (#4a4a45):** ink, and a step of grey between ink and the caption
  tone. Both are guaranteed ≥ 7:1 on every ground.
- **Success (#1f6b47) / warning (#7a5300) / error (#a52a1f):** stamp green, ochre and oxblood —
  each clears 4.5:1 on the 6% ink wash over surface-2, which is the worst ground this kit can
  produce (5.12, 5.43 and 5.64:1 respectively). Status hues are the only colours on the page
  besides ink and paper.

`--text-dim: #5f5f58` and `--border: #dcdcd6` live in `tokens.css` but not in the `colors` map:
the DESIGN.md component schema has no property that can reference a line colour, and a caption
asserts no contrast floor of its own.

## Typography

Three faces, three jobs, and not one of them is a serif.

- **Archivo (display, 500–700)** — headings and the masthead. A grotesque cut with plate-like
  counters, which is what a printed title looks like when it is set by a machine rather than a
  calligrapher. It is set *small* (1.9rem) and tight (-0.02em).
- **Inter (body, 400–600)** — body copy, labels, table text. Chosen for its numeral set and for
  being invisible at 13–15px, which is where most of this kit's words live.
- **JetBrains Mono (400–500)** — figures, IDs, code, table heads. Monospaced, so columns of
  amounts align without any feature flag.

Display type is small on purpose. A stock document does not shout its title across a page; the
title sits in the corner of the sheet at roughly twice body size and the *rules* do the framing.
That is why this kit declares `--mast-h1: 1.9rem` against a library band that would otherwise give
it 2.35rem.

Eyebrows and table heads track out to `.08em` in caps — the only air in an otherwise tight page,
and the only place the kit spends letter-space instead of rule.

## Layout

One centred measure, a 1040px column, and a grid that collapses without changing type size. The
rhythm is the library's own 4px scale; the kit contributes no spacing of its own, because density
is not what identifies this register — the rule weight is.

What the layout does differently is *bracket* rather than pad. A block opens with a rule and a
small caps head, content sits under it, and the next rule closes the section. Padding is modest
(16–20px); the separation comes from the rule, which is cheaper than 40px of paper and reads as
structure rather than as air.

Tables are the native case: a full-ink header rule, hairline row rules, and monospaced figures.
This kit expects to be read down columns.

## Elevation & Depth

There is no elevation. `--shadow-1: none` is a declaration, not an omission: a sheet of paper laid
on a desk does not cast a shadow you can see, and a card that floats contradicts the premise.

The one exception is `--shadow-2: 0 1px 0 rgba(18,18,15,.08)` — a single pixel of ink *under* a
genuinely floating surface (a menu, a modal). It has no blur, because a blur is a light source and
this page has none. `--glow: none` and `--blur: none` are the same statement twice.

`--wash: none` removes the masthead's radial bloom. The opening of a printed document is the same
paper as the rest of it.

## Shapes

Zero. `--radius-sm`, `--radius-md`, `--radius-lg` and `--radius-pill` are all `0px`, `--cut` is
`0px`, and the native checkbox and radio are squared with `--check-appearance: none` plus an ink
rim and an ink fill when checked — they ignore `border-radius`, so without that the kit's only
absolute rule would be visibly false on the one control everyone looks at.

A corner in this kit is a guillotine cut, not a rounding. Nothing here is a bubble, a chip or a
pill; a badge is a small rectangle with a hairline and a caps label, which is what a stamp looks
like.

## Components

- **button-primary** — a black plate, zero radius, white 13px caps label. No shadow, no gradient,
  no hover lift: only the plate's tone moves.
- **button-primary-hover** — the same plate at #2e2e28. The state change is one step of ink.
- **button-secondary** — transparent on the paper with an ink label and an ink hairline rim, so it
  reads as a boxed instruction rather than a second filled button.
- **card** — white sheet, hairline, 20px padding, no shadow. `card-elevated` steps *down* to
  surface-2 rather than up; nesting is expressed by tone, never by elevation.
- **input** — white fill, hairline, square. Focus is a 2px ink ring, not a coloured halo.
- **badge** — a small square stamp: surface-2 fill, hairline, 12px caps in mono. Status variants
  change only the label's ink.
- **table-header** — caps mono at 12px in `--text-dim`, sitting on a full-ink bottom rule. The
  strong rule is the header, which is the whole trick: weight, not fill.

## Do's and Don'ts

- **Do** express hierarchy with a rule before you reach for size, and with size before you reach
  for weight.
- **Do** keep the display voice small. 1.9rem is the ceiling; the page is a document, not a poster.
- **Do** put figures in JetBrains Mono so columns align by themselves.
- **Do** let the strong rule be full ink. A grey "emphasis" line is a compromise nobody reads.
- **Don't** colour type. Not links, not eyebrows, not prices, not warnings-as-headlines. Ink.
- **Don't** add radius. Zero is the kit's only absolute rule and one rounded corner breaks it.
- **Don't** add a shadow, a glow, a blur or a gradient. `--shadow-2` is a 1px offset because that
  is the physical truth of a sheet on a sheet.
- **Don't** invent a second accent. Grey is the second voice; the status hues are the only colour.
