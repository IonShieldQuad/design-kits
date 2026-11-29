---
version: alpha
name: Standard
description: The default product look, done carefully — gray-50 ground, white cards, one hairline, 6-12px radii, one blue, and two almost-invisible shadows.
colors:
  primary: "#2563eb"
  primary-hover: "#1d4ed8"
  primary-ink: "#1d4ed8"
  primary-ink-hover: "#1e40af"
  secondary: "#4338ca"
  tertiary: "#5f6773"
  neutral: "#f7f8fa"
  surface: "#ffffff"
  surface-2: "#f2f4f7"
  text: "#111827"
  text-muted: "#4b5563"
  text-invert: "#ffffff"
  success: "#047451"
  warning: "#92400e"
  error: "#b91c1c"
typography:
  display:
    fontFamily: Inter
    fontSize: 2.05rem
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.015em"
  heading:
    fontFamily: Inter
    fontSize: 1.05rem
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "-0.005em"
  body:
    fontFamily: Inter
    fontSize: 0.9375rem
    fontWeight: 400
    lineHeight: 1.55
  ui:
    fontFamily: Inter
    fontSize: 0.875rem
    fontWeight: 500
    lineHeight: 1.2
  label:
    fontFamily: Inter
    fontSize: 0.8125rem
    fontWeight: 500
    lineHeight: 1.35
  data:
    fontFamily: 'JetBrains Mono'
    fontSize: 0.75rem
    fontWeight: 400
    lineHeight: 1.5
    fontFeature: '"tnum"'
rounded:
  sm: 6px
  md: 8px
  lg: 12px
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
    textColor: "{colors.text-invert}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 10px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.text-invert}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 10px
  button-secondary-hover:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.primary-ink-hover}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
  button-ghost:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.text-muted}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 10px
  button-danger:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 10px
  link:
    textColor: "{colors.primary-ink}"
    typography: "{typography.body}"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.lg}"
    padding: 20px
  card-title:
    textColor: "{colors.text}"
    typography: "{typography.heading}"
  card-body:
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
  card-media:
    backgroundColor: "{colors.primary}"
    rounded: "{rounded.md}"
  card-media-2:
    backgroundColor: "{colors.secondary}"
    rounded: "{rounded.md}"
  input:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 8px
  input-focus:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    rounded: "{rounded.md}"
  caption:
    textColor: "{colors.tertiary}"
    typography: "{typography.label}"
  table-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.tertiary}"
    typography: "{typography.data}"
  table-cell:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
  badge:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.data}"
    rounded: "{rounded.pill}"
    padding: 4px
  badge-accent:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.data}"
    rounded: "{rounded.pill}"
  badge-success:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.success}"
    typography: "{typography.data}"
    rounded: "{rounded.pill}"
  badge-warning:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.warning}"
    typography: "{typography.data}"
    rounded: "{rounded.pill}"
  badge-danger:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.error}"
    typography: "{typography.data}"
    rounded: "{rounded.pill}"
  alert:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text-muted}"
    typography: "{typography.ui}"
    rounded: "{rounded.md}"
    padding: 12px
  nav:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text-muted}"
    rounded: "{rounded.md}"
  nav-item-current:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary-ink}"
    typography: "{typography.ui}"
    rounded: "{rounded.sm}"
  code:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.text}"
    typography: "{typography.data}"
    rounded: "{rounded.md}"
    padding: 12px
  progress:
    backgroundColor: "{colors.surface-2}"
    rounded: "{rounded.pill}"
    height: 8px
  avatar:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.text-invert}"
    typography: "{typography.ui}"
    rounded: "{rounded.pill}"
    size: 35px
  toggle:
    backgroundColor: "{colors.surface-2}"
    rounded: "{rounded.pill}"
---

## Overview

Standard is the product surface that is not supposed to be noticed. It is the kit for the work
where the design must not become the subject: SaaS pricing and marketing pages, admin consoles,
client projects in which the client's own brand is the only colour worth arguing about.

Every value is the default value, decided once and measured: a gray-50 ground, white cards, a 1px
hairline at `#e3e6eb`, corners between 6px and 12px, one blue at `#2563eb`, and two shadows that
are barely shadows. There is no gradient on the page ground, nothing is translucent, nothing glows,
no corner is cut. If someone calls it "a nice theme", the kit has overshot; the correct reaction is
none at all.

Hierarchy is bought with three things only — rule weight, a small type step, and space. The
display face is set at 2.05rem and 600 because a landing headline that shouts is already a design
opinion. Structure comes from the hairline: the section rule, the card edge, the table row, the
input rim are all one weight of the same idea.

## Colors

- **Primary `#2563eb`** — the one blue. It appears as a **fill**: the primary button, the focus
  ring, the active tab's underline, the progress fill, the avatar. As a label it is never used
  directly; that is what `primary-ink` is for. White on this fill measures **5.17:1**.
- **Primary-hover `#1d4ed8`** — one step down the same ramp. A hover changes the colour of the
  plate and nothing else; the button does not lift, grow or glow.
- **Primary-ink `#1d4ed8`** — the accent as **text**: links, eyebrows, active nav, secondary
  button labels, accent badge labels. **6.08:1** on `surface-2`, **5.46:1** on the 8% accent tint
  it sits on inside a badge. A fill colour that is legible as a 300px plate is not automatically
  legible as a 13px label, so the two roles are two tokens.
- **Primary-ink-hover `#1e40af`** — the hover step for accent *text*. It goes darker, because on a
  white page a hover that lightens text is a hover that lowers contrast.
- **Secondary `#4338ca`** — one job only: the far stop of the media plate's two-stop ramp. It is
  not a second call to action. A screen with two blues competing for the click has one too many.
- **Tertiary `#5f6773`** — the third ink, `--text-dim` in `tokens.css`: table heads, captions,
  hints, footnotes. **5.19:1** on `surface-2`. It started at `#646c7a`, which measures 4.80:1 on a
  solid ground but **4.31:1** once the 8% accent tint is composited behind it; it was darkened
  until the worst ground cleared 4.55:1.
- **Neutral `#f7f8fa`** — the page. One flat stop: there is no gradient ground to resolve, which is
  what makes the page cheap to match and impossible to get wrong.
- **Surface `#ffffff` / surface-2 `#f2f4f7`** — white cards on the gray page, then exactly one step
  down for anything recessed: fields, badges, alerts, code. Two tiers is the whole stack; a third
  would read as decoration.
- **Text `#111827`** — **17.74:1** on white, 16.69:1 on the ground. Near-black rather than black:
  pure black on white is a contrast statement, and this kit is not making one.
- **Text-muted `#4b5563`** — body copy, table cells, labels. **6.86:1** on `surface-2`, which is
  deliberately generous: most of this kit's copy *is* secondary, and greying it out is what makes a
  dense console tiring to read.
- **Text-invert `#ffffff`** — only ever on the accent fill: the primary button label, the toggle
  knob, the avatar initials. **5.17:1**, measured on the label colour that actually renders.
- **Success `#047451`, warning `#92400e`, error `#b91c1c`** — status, as ink on `surface-2`:
  5.26:1, 6.43:1, 5.87:1. Success and info were darkened from `#047857` and `#0e7490` (4.47:1 and
  4.36:1 on the tinted ground) — the hue is unchanged, only the value moved far enough to pass.

Three colours in `tokens.css` are not in the map above, on purpose: `--border #e3e6eb`,
`--border-strong #cdd3dc` and `--info #0d6f8a`. The component schema has no `borderColor` key, and
info only ever paints the 3px left rule of an alert — listing either would be a token with no
consumer. `--accent-soft` is the same case from the other side: it is an `rgba(.08)` tint, not a
hex, and the components that use it declare the solid ground it is composited over.

## Typography

One family and one monospace.

- **Inter, 400–700** — display, headings, body and UI labels. The differences between them are
  size and weight, not another face: 2.05rem/600 display at 1.12, 1.05rem/600 section heads,
  0.9375rem/400 body at 1.55, 0.875rem/500 UI, 0.8125rem/500 labels.
- **JetBrains Mono, 400–500** — figures, table heads, badges, token names, code. Tabular figures
  are on so a column of numbers does not shimmer as it updates.

Display tracking is `-0.015em`: Inter at 600 needs a hair less than its default, and anything
tighter starts reading as a stylistic decision. `--tracking-caps: .04em` is the whole of the
uppercase treatment — mono labels and table heads get 4% air, not 18% theatre.

The display size is the point of the kit: **2.05rem**, the low end of the masthead band, at weight
600. This register does not buy hierarchy with scale, and a 4rem headline would immediately make
the page a designed object rather than a product's page.

Inter is shared with `letterhead` on purpose — the two kits are meant to be distinguishable by
ground, rule and warmth, not by their body face.

## Layout

A single centred measure of 1040px. Cards sit on a grid that collapses to one column below 230px
per cell, so the same markup works at 1440px and at 390px without a second layout.

Rhythm is owned by the shell's 4px scale and this kit does not touch it: 20px of card padding, 4px
between a field's label and its input, 12px inside a card foot, 36px between sections, and a 1px
rule between all of them. Density is created by the rule and by white cards on gray — never by
tightening the space. A cramped version of this kit reads as a wireframe; a loose one reads as
unfinished. Both are worse than the middle.

Nothing is sticky, nothing scrolls horizontally except the data table, and nothing is wider than
the measure.

## Elevation & Depth

Two shadows, and that is the entire depth model:

- `--shadow-1: 0 1px 2px rgba(16, 24, 40, .06)` — the card edge. One pixel of offset and two of
  blur at 6%: on a near-white page it is closer to a hunch than to a shadow, which is exactly the
  intent. It exists so a white card separates from a #f7f8fa ground without needing a heavier
  border.
- `--shadow-2: 0 12px 32px rgba(16, 24, 40, .12)` — genuinely floating surfaces only: menus,
  popovers, modals. Nothing inline and nothing hovered ever gets it.

`--glow: none` and `--blur: none` are hard zeros. There is no second shadow, no inset well, no
frosted panel and no coloured halo anywhere in the kit. When a component needs to be noticed it
gets the accent or a stronger hairline — never elevation.

## Shapes

`--radius-sm: 6px`, `--radius-md: 8px`, `--radius-lg: 12px`, `--radius-pill: 999px`, `--cut: 0px`.

Buttons, fields, alerts and media plates take 8px; cards and the page frame take 12px, the largest
corner in the system; badges, the progress bar, the toggle and the avatar are true pills. There is
no 20px "soft card" and no fully-round button.

One border weight — `--border-w: 1px` — on every edge in the lab, so a button, a card and an input
seated next to each other cannot disagree about how thick a rule is. Two line colours, and only
two: `--border #e3e6eb` draws every structural edge (cards, inputs, alerts, tabs, the page frame),
and `--border-strong #cdd3dc` carries the two rules that have to hold a row — the table-head
underline and the rim of an unvarianted button.

## Components

- **button-primary** — a flat blue plate at 8px with a white 0.875rem/500 label. No shadow, no
  gradient, no border. Hover moves one step down the ramp and nothing else.
- **button-secondary** — the card's white as a plate, an accent-ink label, and a rim at 45% of the
  accent. It is the "there is another option" button, so it carries the accent as text rather than
  as fill.
- **button-ghost / button-link** — the page ground and an accent-ink label. The link variant gets
  an underline that solidifies on hover, because a boxed label is not a link.
- **card** — white on gray-50, a 12px corner, a 1px `#e3e6eb` hairline and `shadow-1`. Body copy
  is `text-muted` at 0.875rem; the title is the display face at 1.05rem/600. Elevated cards step
  the fill down to `surface-2` and take `shadow-2` — they do not gain a coloured border. The media
  plate is the kit's only ramp (`#2563eb` to `#4338ca`, 135°, opaque, inset at 8px) and it stands
  in for a product screenshot: the one place two colours interpolate, and it is content, not chrome.
- **input** — `surface-2` fill, a `--border` hairline rim, 8px. Focus turns the rim to the accent and
  adds a 3px accent-soft halo: the only place in the kit where a translucent layer is used, and it
  is a focus indicator rather than a surface.
- **badge** — a pill in mono at 0.75rem/600 uppercase: neutral by default, `badge-accent` on the
  8% accent tint with `accent-ink` as its label, and status variants that are ink-only on
  `surface-2` so a row of them stays quiet.
- **table** — mono uppercase heads in `tertiary` over a `border-strong` underline, body cells in
  `text-muted`, hover rows on `surface-2`. No zebra striping: the hairline already separates.
- **alert** — `surface-2` with a 3px left rule in the status colour. The text stays `text-muted`
  and the title stays `text`; status is carried by one rule, not by a tinted panel.
- **nav / tabs** — the current item is an accent-soft plate with `accent-ink` (nav) or a 2px
  accent underline sitting exactly on the 1px rail (tabs). No pill, no shadow, no indicator dot.
- **progress / avatar** — one colour, not a ramp: the accent at 8px, and the accent behind white
  initials at 2.2rem.

## Do's and Don'ts

- **Do** put hierarchy in space and rule weight first. A hairline and 8px of air will do what a
  colour change would do elsewhere.
- **Do** keep the display face small (2.05rem) and the tracking at `-0.015em`. The register is
  quiet confidence, not a pitch.
- **Do** use `accent-ink` for any text in the accent family, and `--accent` only as a fill.
- **Do** measure the ink against the composited ground — the 8% accent tint is what makes a
  "passing" caption fail.
- **Don't** add a gradient, a glow, a third surface tone or a second shadow. There is no version of
  this kit where one more layer helps.
- **Don't** colour a headline, a body paragraph or a label. Type here is ink only; the single blue
  belongs to the action, the link and the rule.
- **Don't** open the corners past 12px or round a button fully. 6–12px is the kit's whole shape
  argument.
- **Don't** introduce a second accent family. `#4338ca` exists for one media ramp and never for a
  second button.
