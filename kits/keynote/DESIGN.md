---
version: alpha
name: Keynote
description: A launch-event stage — near-black falloff ground, small white type, generous margins, one thin amber rule, and a white action button with a near-black label. No glow, no blur, no chamfer, no texture.
colors:
  primary: "#f5f5f7"
  primary-hover: "#ffffff"
  primary-ink: "#0a0a0b"
  accent-ink: "#dcdce3"
  accent-ink-hover: "#ffffff"
  secondary: "#e0a95a"
  tertiary: "#93a7d4"
  neutral: "#08080a"
  stage-top: "#1a1a1e"
  stage-mid: "#0e0e11"
  ground-2: "#101013"
  surface: "#131316"
  surface-2: "#1b1b1f"
  text: "#f5f5f7"
  text-muted: "#a9a9b3"
  text-dim: "#92929c"
  ok: "#4ec98f"
  warn: "#e8b552"
  danger: "#ff8a85"
  border: "#2a2a30"
  border-strong: "#3f3f47"
typography:
  display:
    fontFamily: Instrument Sans
    fontSize: 1.95rem
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: "-0.025em"
  heading:
    fontFamily: Instrument Sans
    fontSize: 1.3rem
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body:
    fontFamily: Instrument Sans
    fontSize: 0.95rem
    fontWeight: 400
    lineHeight: 1.6
  small:
    fontFamily: Instrument Sans
    fontSize: 0.875rem
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: JetBrains Mono
    fontSize: 0.75rem
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "0.12em"
  data:
    fontFamily: JetBrains Mono
    fontSize: 0.8125rem
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: '"tnum"'
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  pill: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "32px"
  xl: "48px"
components:
  page:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.text}"
  page-stage-top:
    backgroundColor: "{colors.stage-top}"
    textColor: "{colors.text}"
  page-stage-mid:
    backgroundColor: "{colors.stage-mid}"
    textColor: "{colors.text}"
  page-solid:
    backgroundColor: "{colors.ground-2}"
    textColor: "{colors.text}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: "24px"
  card-elevated:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: "24px"
  card-title:
    textColor: "{colors.text}"
    typography: "{typography.heading}"
  card-body:
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
  card-caption:
    textColor: "{colors.text-dim}"
    typography: "{typography.small}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.small}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.primary-ink}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  button-secondary:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.accent-ink}"
    typography: "{typography.small}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  button-secondary-hover:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.accent-ink-hover}"
    rounded: "{rounded.md}"
    padding: "9px 16px"
  link:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.accent-ink}"
  eyebrow:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.accent-ink}"
    typography: "{typography.label}"
  input:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "8px 12px"
  input-placeholder:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-dim}"
    typography: "{typography.body}"
  input-rim:
    backgroundColor: "{colors.border-strong}"
    height: "1px"
  badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  badge-accent:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.accent-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  badge-ok:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ok}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  badge-warn:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.warn}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  badge-danger:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.danger}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  badge-info:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.tertiary}"
    rounded: "{rounded.pill}"
    padding: "4px 8px"
  nav:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    rounded: "{rounded.md}"
    padding: "4px"
  nav-item-active:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.accent-ink}"
    rounded: "{rounded.sm}"
  divider:
    backgroundColor: "{colors.border}"
    height: "1px"
  rule-accent:
    backgroundColor: "{colors.secondary}"
    height: "1px"
  card-media:
    backgroundColor: "{colors.secondary}"
    rounded: "{rounded.md}"
    height: "96px"
---

## Overview

Keynote is a launch-event stage: the room is dark, the screen is small type on black, and one
warm hairline is the only thing that is not white, grey or black. It is built for the moment a
product is announced — a keynote landing page, an investor deck cover, a premium B2B page that
has to look expensive without looking engineered.

The register is subtraction, and the kit has four moves only:

1. a **near-black ground with a barely-there falloff** at the top — the light above the stage,
   gone by the fold;
2. **small white type** at generous measure, so the space around the words does the shouting;
3. **one white action button** with a near-black label — the primary gesture, and the reason
   `--accent` and `--text` are the same colour;
4. **one thin amber rule** — a 1px line in the media panel, a chart series, a divider accent.
   It never becomes a fill behind type and never becomes a glow.

Nothing glows, nothing is cut, nothing is textured. There is no signature motif, and the lab
renders the Geometry specimen instead: this kit's identity is measure — 1px rules, 4/8/12px
radii, one 1px top catch of light — not material.

One sentence: *a black stage, white type set small, and one amber line.*

## Colors

- **Primary (#f5f5f7) / primary-hover (#ffffff):** the action. A white plate, not a coloured
  one — on a dark stage the brightest thing in the room is the thing you are meant to press.
  Hover is one step brighter, and that is the entire hover language.
- **Primary-ink (#0a0a0b):** the label on that plate. Near-black rather than pure `#000`, so
  the button keeps a visible edge against the ground and does not read as a hole. It measures
  18.18:1 on the white fill.
- **Accent-ink (#dcdce3) / accent-ink-hover (#ffffff):** the accent as *text* — links,
  eyebrows, secondary-button labels, the active nav item. It is a light grey rather than the
  white fill: white text everywhere would make the action indistinguishable from a label.
- **Secondary (#e0a95a):** the one warm accent. One 1px rule, the media panel's hairline, one
  chart series. It is deliberately dark enough to sit on black as a line and never as a field.
- **Tertiary (#93a7d4):** the single cool status, used for informational badges. Cool is rare
  here on purpose — a second cool accent would turn a stage into a dashboard.
- **Neutral (#08080a) / stage-top (#1a1a1e) / stage-mid (#0e0e11) / ground-2 (#101013):** the
  page. These are not four surfaces, they are one ground described as a gradient: a radial
  falloff from `#1a1a1e` at the top centre to `#08080a` at the foot. The gradient itself cannot
  be declared in this file (front-matter colours are hex only), so it lives in `tokens.css` as
  `radial-gradient(120% 90% at 50% 0%, #1a1a1e 0%, #0e0e11 55%, #08080a 100%)` and these four
  keys are its stops plus one flat equivalent (`ground-2`) for anything that needs a solid.
- **Surface (#131316) / surface-2 (#1b1b1f):** cards sit one notch above the mid ground; inputs
  and badges sit one notch above that. `surface-2` is the brightest ground in the kit, and it is
  the one that binds `--text-dim` — a caption has to clear 4.55:1 on `#1b1b1f` *and* on the
  badge tint that sits over it, which is why the dim grey is `#92929c` rather than the `#8b8b95`
  it started at.
- **Text (#f5f5f7) / text-muted (#a9a9b3) / text-dim (#92929c):** three greys. `text` is
  headline and card-title ink; `text-muted` is body copy; `text-dim` is captions, hints and
  placeholders only. The dim grey is lifted until it clears the tinted ground, not until it
  *looks* right — see the README's measured table.
- **Ok / warn / danger (#4ec98f / #e8b552 / #ff8a85):** status inks, all muted to the same
  saturation as the stage. `warn` sits deliberately close to `secondary` so a warning reads as a
  second warm line rather than a new colour family; `danger` is a soft red because a hard one
  would be the loudest element in a quiet room.
- **Border (#2a2a30) / border-strong (#3f3f47):** one hairline at two strengths. `border` on
  `--surface` separates two adjacent panels without drawing a line you can see across a room;
  `border-strong` is the input rim, where the field has to be findable.
- **Focus (#dcdce3)** is the same value as `accent-ink` and is declared as `--focus-ring`: a
  keyboard ring should be visible, not pretty, and the light grey clears 3:1 on every ground.

No texture enters the palette. There is no drawn artwork in any token and no image layer on
`--bg` — the falloff is three stops and nothing else.

## Typography

**One family, plus a mono, and that is the whole system.** Instrument Sans (500/600/700) sets
everything — display, headings, body, buttons. JetBrains Mono (400/500) sets eyebrows, labels,
badges and figures. The single family is deliberate: at the sizes this kit uses, a second display
face would read as decoration, and a keynote's confidence comes from one voice saying less.

- **Display — 1.95rem / 600 / -0.025em.** Small display is the register. The lab would size this
  tagline's masthead at 2.35rem from its length band; `--mast-h1: 1.95rem` overrides it, because a
  stage headline is set at the size a person would speak it, not at the size a poster needs.
  Semibold rather than bold: at 1.95rem, 700 closes the tight tracking into a block.
- **Heading — 1.3rem / 600**, body **0.95rem / 400 at 1.6**, small **0.875rem / 400**.
- **Label — JetBrains Mono 0.75rem / 500 / 0.12em, uppercase.** Eyebrows, badges, nav labels,
  meta lines. At 12px, wide mono capitals read as *labels* — the crew's handwriting on the
  stage — where a 12px sans label reads as a caption. The 12px floor is a hard floor: nothing in
  the chrome goes below it.
- **Data — JetBrains Mono 0.8125rem with tabular figures**, so a column of figures in a spec
  table does not shimmer.

`--tracking-display: -.025em` is about as tight as Instrument Sans tolerates at 1.95rem; the mono
labels go the other way at `+.12em`.

## Layout

A single centred column, 1040px at its widest, with margins that are the point. Sections are
separated by a 1px `--border` rule and 36px padding — the rule carries the structure, the space
carries the hierarchy, and neither is loud.

The masthead is copy plus a specimen rail: copy on the left at a readable measure, the kit's own
colours on the right as a legend. Below 880px the rail stacks under the copy. Cards are a
responsive grid that collapses to one column on a phone.

Two consequences of the register worth stating:

- **The falloff is authored for a page, not a card.** Its stops are percentages, so it survives
  being resampled into the gallery's 118px preview tile; that is why the ground is written in
  `%` while the rest of the library's gradients tend to use px.
- **Space is the only density control.** `--sp-*` is shell-owned and this kit does not touch it;
  the airiness comes from type size (small) and from the kit's own generous padding inside
  cards and sections.

## Elevation & Depth

There is almost none, and what exists is *light*, not shadow.

- **`--shadow-1: 0 1px 0 rgba(255,255,255,.05)`** — a 1px catch along the top edge of a card. On
  a stage, a plate catches the light along its upper edge; that single pixel is the whole
  elevation system for the kit. It is a zero-blur highlight, not a drop shadow.
- **`--shadow-2: 0 30px 80px rgba(0,0,0,.65)`** — modals only. A surface that leaves the stage is
  the one surface allowed a heavy shadow, because it is genuinely floating above it.
- **`--glow: none`, `--blur: none`, `--wash: none`.** Hard zeros. Nothing emits light, nothing is
  frosted, and the masthead gets no radial bloom: the falloff already lives in `--bg`, and a
  second radial over it would be the doubling this kit is most likely to suffer from.

If something needs attention it gets the white action or the amber rule — never a glow.

## Shapes

Small, and one weight. `--radius-sm: 4px` for chips and small controls, `--radius-md: 8px` for
buttons and fields, `--radius-lg: 12px` for cards. `--radius-pill` is declared because native
badges and the toggle are pills, and the badges *are* pills — a launch label reads as a tag.
`--cut: 0px`: no corner is cut anywhere, and no `--clip` is declared. The chamfer is Carbon's
signature; a keynote does not cut a corner, it leaves a margin.

`--border-w: 1px` everywhere — cards, buttons, inputs, dividers, the amber rule. Hierarchy comes
from space and from one 12px radius step, not from a heavier line.

## Components

- **button-primary** — a white plate, a near-black label, a 1px transparent edge, 8px corners.
  No shadow, no glow, no gradient. This is the kit's one loud element and it is loud by being the
  brightest thing on a black page. Hover steps to pure white; the button does not move.
- **button-primary-hover** — the same plate at `#ffffff`. A 1/255 step is enough on this ground.
- **button-secondary** — the ground with a light-grey label and a rim mixed from the accent at
  45%. On a dark stage the quiet button is the one that disappears into it, which is correct.
- **card** — `--surface`, 12px radius, 1px `--border`, and the 1px top catch. `card-elevated`
  steps the fill up to `--surface-2` and takes `--shadow-2`, for the one panel meant to float.
- **input** — `--surface-2` fill, `--border` hairline, 8px corners, `--text` ink. Focus takes the
  accent border and a 6% accent-soft ring: a ring, not a halo.
- **badge** — a pill in JetBrains Mono caps. Soft default (`--surface-2`, muted ink);
  `badge-accent` is the accent-soft tint with `accent-ink` on it — 10.76:1 measured on the
  composited tint over `surface-2`, which is the pair that most often fails in this library.
- **rule-accent / divider** — a 1px amber line and a 1px grey line. They are the same component
  with different ink, and between them they carry every "section break" in the kit.
- **card-media** — a dark neutral ramp (`#131316 → #1b1b1f → #101013`) with **one hard amber
  hairline** at 58% of its height, painted at full opacity. It is a line on a plate, not a
  gradient panel: the ramp exists only so the line has somewhere to sit.

## Do's and Don'ts

- **Do** set display type small and tight. If the headline is the biggest thing on the page by a
  wide margin, the kit has left its register.
- **Do** let the empty black margin carry the hierarchy. Adding a section is usually the wrong
  answer; adding space is usually the right one.
- **Do** make the primary action white. It is the only fill on the page and that is the point.
- **Do** keep the amber to a 1px rule or a single series. Two amber fields make a different kit.
- **Do** put eyebrows, badges and figures in JetBrains Mono capitals; it is how the chrome is
  distinguished from the copy without changing size.
- **Don't** add a glow, a bloom, a second radial over the masthead, or a blurred shadow. The kit
  fails the moment anything on it emits light.
- **Don't** cut a corner, add a texture, or borrow a chamfer from Carbon.
- **Don't** use `--accent` (the white fill) as a text colour — links and eyebrows take
  `--accent-ink`, which is a grey, so a link is never mistaken for a button.
- **Don't** introduce a second display family. One voice, one mono, nothing else.
