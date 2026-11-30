---
version: alpha
name: Plutonium
description: A new place in the Li//OS family — molten orange seams and Cherenkov-blue haze on black steel, 18px chamfers, one hot edge per plate, no glass.
colors:
  primary: "#FF7A18"
  primary-hover: "#FF9440"
  primary-ink: "#16070C"
  primary-text: "#FFA24F"
  secondary: "#3E8BFF"
  tertiary: "#2B1108"
  neutral: "#070608"
  surface: "#0B090C"
  surface-2: "#100D11"
  text: "#F4EDE6"
  text-muted: "#C3B9B2"
  text-dim: "#A99E9A"
  success: "#55D6A0"
  warning: "#FFD24A"
  error: "#FF5C7A"
  info: "#6FB0FF"
typography:
  display:
    fontFamily: Chakra Petch
    fontSize: 2.9rem
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "0.004em"
  heading:
    fontFamily: Chakra Petch
    fontSize: 1.3rem
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "0.004em"
  body:
    fontFamily: Chakra Petch
    fontSize: 0.95rem
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: JetBrains Mono
    fontSize: 0.75rem
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0.14em"
  mono:
    fontFamily: JetBrains Mono
    fontSize: 0.8rem
    fontWeight: 400
    lineHeight: 1.6
rounded:
  none: 0px
  sm: 0px
  md: 0px
  lg: 0px
  pill: 2px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 40px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.primary-ink}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.primary-text}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px
  button-secondary-hover:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary-text}"
    rounded: "{rounded.md}"
  button-danger:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.error}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: 16px
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: 18px
  card-elevated:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
  card-title:
    textColor: "{colors.text}"
    typography: "{typography.heading}"
  card-body:
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
  card-media:
    backgroundColor: "{colors.secondary}"
    rounded: "{rounded.md}"
  input:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: 10px
  badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: 4px
  badge-accent:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-text}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
  badge-success:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.success}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
  badge-warning:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.warning}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
  badge-danger:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.error}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
  alert-info:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.info}"
    rounded: "{rounded.md}"
    padding: 12px
  alert-error:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.error}"
    rounded: "{rounded.md}"
    padding: 12px
  nav:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    rounded: "{rounded.md}"
    padding: 8px
  nav-item-active:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-text}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
  table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-dim}"
    typography: "{typography.label}"
  link:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.primary-text}"
---

## Overview

Plutonium is a new place in the Li//OS family — not a port of an existing one. It is one object
seen twice: a hot body in containment, and the blue light it throws into the water around it.
The frame is black steel; the seams glow orange; the room behind the plate is Cherenkov blue.

The whole kit is one rule about where each hue is allowed to live, and the rule is what keeps it
from being generic sci-fi:

- **Heat is inside the frame.** Orange is edges, the one filled control, the identity line under
  every card. It is never a field, never a large fill, never a background.
- **Radiation is outside it.** Blue is the ground's far field, the ring in the water, the media
  cone, gradient stops and the info state. It is never an action and never a label on a plate.
- **Black is the containment.** 60–75% of every frame, and the card face is deliberately almost
  neutral (`#0B090C`): a tinted face would leave the orange nothing to be.

The construction is the family's own, unchanged: 1px frame, opaque face, a 9% sheen band with a
1px specular lip, a 9% bottom occlusion, a 157° face fall, one accent edge per plate, no glass.
Depth is occlusion, not elevation; the chamfer is the only corner treatment; the type is the OS.

## Colors

- **Primary (#FF7A18)** — the molten seam. The only filled control in the kit, the identity edge
  under every card (as a gradient, hot in the middle and cooling at both ends), and
  `--border-strong` at 60%. It is a mid-luminance fill (L≈0.33), so its label is dark ink,
  `#16070C`, at 7.5:1.
- **Primary-hover (#FF9440)** — one step lighter; the label stays dark.
- **Primary-text (#FFA24F)** — `--accent-ink`: heat as text. The eyebrow, links, active nav,
  secondary-button labels and badge labels. The fill itself clears 7.5:1 on a flat face, but it
  is a *fill*; a colour that works as a button fill does not automatically work on 12px type, and
  this is the solved value (9.8:1 on the measured card face, 8.4:1 on its own `--accent-soft`
  tint composited over the face).
- **Secondary (#3E8BFF)** — Cherenkov. The ground's far field, the media cone, chart series and
  the info state. Never a second call to action.
- **Tertiary (#2B1108)** — the warm ember field in the ground. A light source value, not a UI
  fill.
- **Neutral (#070608)** — the page floor, ramping to a colder `#050409` at the bottom edge.
- **Surface (#0B090C) / surface-2 (#100D11)** — the card face and the nested tier. The card is
  the face plus the material's seven translucent layers; the nested tier is the panel plus a 6%
  sheen and a 3.5% tint.
- **Text (#F4EDE6) / text-muted (#C3B9B2) / text-dim (#A99E9A)** — a warm ink ramp, because the
  page is lit by a fire and read in a cold room. Graded against the composited pane, not against
  a solid; the table is in `README.md`.
- **Success / warning / error / info** — mint `#55D6A0`, yellow `#FFD24A`, rose `#FF5C7A`,
  Cherenkov `#6FB0FF`. The pair that needs the argument is warning against the orange accent:
  both are warm, so warning is kept *yellow* and clearly lighter (L .68 against .33, a 34° hue
  gap) and error is the only rose in the kit, 350°.

Three values are in `tokens.css` and absent from the map above because the component schema has
no property for them: `--border: rgba(255,255,255,.13)` (the frame hairline — white, never
orange, or a page of frames reads as a wireframe), `--accent-soft: rgba(255,122,24,.14)` (nav
selection, badges, secondary hover) and `--overlay: rgba(4,3,6,.74)`.

## Typography

The family ships exactly two faces and shares them across all seven places, deliberately: these
are places inside one operating system, and the type *is* the OS. A separate face here would buy
a difference the palette already pays for and would break the one thing that makes the set a set.

- **Chakra Petch** — display and body. Squared, technical, slightly condensed. It holds a 2.9rem
  heading and a 0.95rem paragraph without either reading as borrowed. Tracking is `.004em`: the
  face is drawn tight, and positive tracking opens it, where a neutral grotesque would need
  negative.
- **JetBrains Mono** — every label, badge, table header, code block and eyebrow, uppercase at
  `.14em`. If a string is a fact rather than a sentence, it is mono.

Display weight is 700, headings 600, body 400. The 12px label floor is asserted by the harness.

## Layout

A single column at `min(1040px, 100% - 2.5rem)`; cards in an auto-fit grid at a 230px minimum,
collapsing to one column below ~640px. Section padding is 2.25rem with 0.65–1rem internal gaps:
the page reads as plated modules bolted to a board, not as a document.

The ground is *large-celled* on purpose — a 120px ruling and a 4px machined grain, with the two
light fields at 55–84% of the frame. The components carry the motif; the ground carries the
room. Equal weight between the two makes the whole page one busy field, and every card then
reads as texture inside texture.

Every scene size is a percentage, never a pixel: the gallery renders `--bg` into a ~118px tile
and a px-anchored field shows it the top edge of the page instead of the scene.

## Elevation & Depth

There is no elevation model, only a light model, and it is the layer order inside
`--plutonium-pane`:

```
sheen > occlusion > heat wash > cold bloom > molten edge > tint > face fall > face
```

Why that order:

- **Sheen above everything.** It is light arriving on the plate; nothing on the plate tints it.
- **Occlusion above the wash.** The bottom 9% goes out of the light, so the heat rising from the
  molten edge must dim there — a full-strength wash under the occlusion reads as a rendering
  fault.
- **The molten edge above the face, below the occlusion.** 1px of orange at the bottom, hot in
  the middle and cooling at both ends. It is the one place a plate is allowed to be brighter
  than its frame.
- **The tint above the fall.** The fall is the face's own shading; the 3% orange tint is the
  place's colour sitting *on* that face, so it takes the shading rather than replacing it.

`--shadow-1` and `--shadow-2` are the family's drop-shadows as `box-shadow`, but a clipped plate
drops its shadow along the silhouette, so on cards they are effectively absent — the documented
cost of the chamfer. The frame ring is what replaces them. `--glow` exists exactly once:
`0 0 14px rgba(255,122,24,.38)` on the primary action, which is heat escaping a filled control.
`--blur: none` and every surface is opaque; glass is forbidden in this family.

## Shapes

**Nothing is round.** Radii are 0 across the scale, `--radius-pill` is 2px (not 0, so a badge's
fill does not clip its own glyphs), `--check-radius` is 2px, and `--check-appearance: none`
squares the native checkbox, which otherwise ignores `border-radius` and renders as the only
circle on the page.

One chamfer everywhere, one step heavier than the family's 16px because this place is a heavier
object:

```css
--cut: 18px;
--clip: polygon(var(--cut) 0, 100% 0, 100% calc(100% - var(--cut)),
                calc(100% - var(--cut)) 100%, 0 100%, 0 var(--cut));
```

The small-control tier takes `--cut-sm: 7px`, so a 27px badge keeps the family geometry without
its label riding the diagonal.

Two consequences, documented rather than worked around: the border is cut along the diagonal
(the generated `--frame-ring` paints the frame instead), and `outline` is cut too, so
`--focus-inset: 2px` paints the keyboard ring inside the silhouette.

## Components

- **button-primary** — the only filled control. `#FF7A18` plate, `#16070C` label, 600 mono at
  `.14em`, the 18px chamfer, and the kit's one 14px glow. One per screen.
- **button-primary-hover** — `#FF9440`; the label stays dark ink (7.5:1 → 9.1:1).
- **button-secondary** — no fill of its own, `--accent-ink` label, rim at 45% of the accent; hover
  takes `--accent-soft`.
- **card** — the plate: opaque `#0B090C`, 6% sheen, 9% occlusion, the heat wash rising from the
  bottom edge, the cold bloom in the top-right corner, and the molten identity edge. The 1px
  frame is the ring, not a border.
- **card-elevated** — `--surface-2`: no molten edge, no wash, 6% sheen and a 3.5% tint. On a
  2.5rem control the card's material is a stripe, not material.
- **card-media** — the Cherenkov cone (`--plutonium-cherenkov`), the theme's second hue in the
  one place a plate is allowed to be a picture.
- **input** — `--surface-2` fill, 1px `--border`, chamfered, `--input-inset` recess; focus is the
  accent border plus the inset ring.
- **badge** — mono, uppercase, 2px radius, `--clip-sm`. `badge-accent` is `--accent-ink` on
  `--accent-soft`.
- **nav** — the pane material, so the bar is the same plate as the cards; the current item is
  `--accent-soft` with `--accent-ink`.

## Do's and Don'ts

- **Do** keep heat inside the frame and radiation outside it. That split is the kit; swapping it
  turns a place into a palette.
- **Do** keep the frame at 1px and white at 13%. A page of orange frames is a wireframe; one hot
  edge per plate is a hot object.
- **Do** keep the card face near-neutral. A 5%+ orange tint over the whole face is a card that
  has abandoned the theme's premise — the accent has nothing left to be.
- **Do** use `--accent-ink`, never `--accent`, for text. The fill is a fill.
- **Don't** add a second filled button or make the Cherenkov blue actionable. Blue is the room.
- **Don't** raise the machined grain above 2%. On a near-black ground a 3–5% white stripe is
  banding, not texture; the pitch is fine (4px) for that reason.
- **Don't** widen the glow. It is heat escaping one control; a halo on every plate makes it a
  neon kit, and the family already has one of those.
