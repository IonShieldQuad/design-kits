# Plutonium

**Decay heat and Cherenkov light.** A black steel plate with a molten seam along its bottom edge and
a cold blue haze behind it. A new place in the Li//OS family — the seventh ported here, and the only
one that was written for this library rather than lifted from a rendered desk.

## Stance

One object, seen twice. The plate is containment: opaque, near-neutral black, a 1px white frame, an
18px chamfer. The seam under it is the fuel: a 1px line, hot in its middle and cooling at both ends,
with a tight pool of warm light rising off it. The room behind the plate is water: a deep Cherenkov
field, one thin ring, and a cone of rays where the reach of something is made visible.

The whole kit is one rule about where each hue may live, and the rule is the design:

| | Orange `#FF7A18` | Blue `#3E8BFF` |
|---|---|---|
| Role | heat — the action | radiation — the room |
| Where | edges, the one filled control, the identity line, focus | ground fields, the ring, the media cone, gradient stops, info |
| Never | a field, a background, a large fill | an action, a label on a plate |

Swap the two columns and the kit becomes generic sci-fi. That is the one edit this file is built to
prevent.

## Provenance and where it sits

Original palette and construction, written in the family's grammar: 1px frame, opaque face, a 9%
sheen band with a 1px specular lip, a 9% bottom occlusion, a 157° face fall, one accent edge per
plate, no glass, linear motion. `azure-technologies` is the construction baseline it was built
against; `viridian-fields` is the restraint pole it deliberately does not follow (this place glows,
that one absorbs).

It is **not** a port of a v9 place, so unlike its six siblings there is no `runtime-NN.json` behind
it and no measured desk value to quote. Every number below was measured on *this* build.

It shares the family's type pairing (Chakra Petch + JetBrains Mono) on purpose. These are places
inside one operating system and the type is the OS; a separate face would buy a difference the
palette already pays for and would break the one thing that makes the set a set.

**Not to be confused with:**

- `radioactive` — light, clinical, institutional: cold concrete and hazard tape with one toxic-green
  readout. Plutonium is the *inside* of the same industry at night: dark, hot, and blue.
- `azure-technologies` — the same grammar, cyan on a starfield, cooling the whole frame. Plutonium
  heats one edge instead.
- `mainframe-access` — emissive phosphor on black too, but its glow is *information* (a terminal).
  Here the glow is *temperature*, and the blue is the only thing that is information-adjacent.
- `photonic` — light at the rim, nothing inside. Plutonium has a body: the plate occludes.

## Construction

A card is the face plus seven translucent layers, and the layer order is the light model:

```
sheen  >  molten seam  >  occlusion  >  heat pool  >  cold bloom  >  tint  >  157° fall  >  face
```

Two of those orderings cost a render each and are documented so they are not undone:

- **The molten seam sits above the occlusion.** The first pass put the identity line *under* the
  9% bottom band, per the family recipe; the occlusion dimmed it by half and the edge stopped
  reading at all. The seam is the hottest thing on the plate — light, not shade.
- **The heat is a pool, not a wash.** A 120%-wide radial covered the whole face and the card came
  back reading brown. It is now a tight 92% × 52% pool at the bottom edge, 14%, so the face stays
  neutral black and the warmth lives where the metal is hot.

## Contrast

Token-level audit (`tools/contrast-audit.py`), every pair against every solid ground it can land
on — worst pair per token:

| Token | Worst | Ground |
|---|---|---|
| `--text` | 14.23:1 | `--bg-2` + soft |
| `--text-muted` | 8.57:1 | `--bg-2` + soft |
| `--text-dim` | 6.32:1 | `--bg-2` + soft |
| `--accent-ink` | 8.28:1 | `--bg-2` + soft |
| `--ok` / `--warn` / `--danger` / `--info` | 9.05 / 11.45 / 5.55 / 7.33:1 | `--bg-2` + soft |
| `--text-invert` | 7.52:1 | on `--accent` |
| `--focus-ring` | 8.28:1 | graphical, 3:1 required |
| `--accent-2` | 4.99:1 | graphical, 3:1 required |

The DOM-composited gate (`tools/verify-lab.cjs`) passes with no composited-contrast errors, which
is the authority for text sitting on translucent tints.

The card's own ground was measured on the rendered 336×280 card rather than assumed: median face
luminance 13/255 (a `#0D0D0D` proxy). Against that pixel — not against the declared `#0B090C` —
`--text` is 16.8:1, `--text-muted` 10.1:1, `--text-dim` 7.5:1, `--accent-ink` 9.8:1 and
`--accent-2` 5.9:1. The 9% sheen band is a light source, not an ink ground, and nothing but
`--text` is ever placed inside it.

`--accent-ink` on its own `--accent-soft` badge composite (`#2D190E` over the face) is 8.4:1.

## Signature material

Three tokens, three *different* devices — a value ramp, a drawn cone, a repeating structure. Two
motifs that used the same trick would be one motif.

| Token | What it is | Measured non-flatness |
|---|---|---|
| `--plutonium-molten` | a bar of steel at temperature: white-hot core, cooling ends, machined striations, bloom above the bar. The only smooth gradient in the kit, because hot metal has no hard edges | **std 59.2** (1040×168 band, levels of 255) |
| `--plutonium-cherenkov` | the cone: rays from a `repeating-conic-gradient` whose apex sits below the tile, a deep field behind them, a bright source at the apex. Structure first, haze second — a soft radial alone is a blue blob | **std 26.8** (195×72) |
| `--plutonium-pellet` | the fuel: a rod cutaway — dark cladding with a 1px hot inner rim, cylindrical shading, pellets at an 18px pitch with a dark interface and a lit shoulder | **std 17.9** (195×72) |

The pellet tile is the most stylised of the three and is the one to watch: at 168×72 it reads as a
stacked rod, but it is a texture, not an illustration — there is no cutaway edge, no end plug and no
variation between pellets. A first pass at a 9px pitch with no gap read as a ribbed pipe; the gap
and the 18px pitch are what made it a stack.

## The media pane

The card's media panel is `--plutonium-cherenkov` at `--media-op: 1`, not the default accent→accent-2
ramp. It is the one place a plate is allowed to be a picture, and it is where the theme's second hue
does its work: the cards stay black steel, the picture behind them is the water.

There is no holo-pane construction in this kit (`--plutonium-holo` does not exist). The family's
projected pane is a *display* device; this place's surfaces are physical plates, and adding a
projection would have made it a second idea.

## Trade-offs

- **Clipped shadows.** The 18px chamfer clips `box-shadow` along the silhouette, so cards lose their
  drop shadow and separation comes from the 1px frame ring, exactly as in the rest of the family.
  `--focus-inset: 2px` exists because `outline` is clipped the same way.
- **No motion.** The kit's language wants the seam to breathe (a slow 12s heat cycle) and the cone
  to drift. The shared lab has no element to hang either on, so the tokens carry the static
  construction and not the animation. A consuming project can add it with `@keyframes` on the
  identity edge without touching a token.
- **No drawn SVG.** All three motifs are gradients, deliberately: a mask or a mask-shaped cone would
  have been more accurate and would also have been un-editable by the next author. The cost is that
  the pellet is a texture rather than a cutaway — stated above rather than hidden.
- **The ground carries the room, not the motif.** Two light fields, a ring, a 120px ruling and a 4px
  machined grain. Raising the grain is the fastest way to make this kit read as a striped wallpaper:
  on a near-black ground a 3–5% white stripe is banding, not texture.

## When to use it

Reactor and hazard consoles, industrial telemetry, sci-fi core and fuel interfaces, a game HUD for
something that runs hot — anything that should feel like heat and radiation held inside one black
plate. Use `radioactive` when the surface should be a controlled *institution* (daylight, concrete,
hazard tape); use this one when the surface should be the *object itself* at night.

## Files

| | |
|---|---|
| `tokens.css` | authored — the contract, the three motifs, the light model |
| `DESIGN.md` | authored — the spec an agent builds from |
| `kit.json` | authored — facets, signature list, order `232` |
| `README.md` | this file |
| `index.html`, `DESIGN.html`, `tokens.json`, `theme.css`, `tailwind.theme.json` | generated by `python tools/build.py` — do not edit |

`order: 232` is deliberately off the library's 5-grid: it puts the kit between `viridian-fields`
(230) and `ledger` (235) so the seven Li//OS places stay contiguous in the gallery.
