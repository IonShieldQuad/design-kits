#!/usr/bin/env python3
"""
design-kits build.

Discovers every kit under kits/, then:
  1. generates kits/<slug>/index.html from templates/lab.html  (the component lab)
  2. exports tokens.json / tailwind.theme.json / theme.css via @google/design.md
  3. lints each DESIGN.md and reports contrast findings
  4. regenerates the gallery (root index.html) and manifest.json

Adding a kit = create kits/<slug>/ with DESIGN.md + tokens.css + kit.json + README.md,
then run this. Nothing to register by hand.

Usage:
  python tools/build.py                 # generate everything
  python tools/build.py --no-export     # skip npx exports (fast)
  python tools/build.py --no-lint       # skip the DESIGN.md linter
  python tools/build.py --check         # verify generated files are up to date (CI)

Zero third-party dependencies. Requires npx only for (2) and (3).
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS_DIR = ROOT / "kits"
TPL = ROOT / "templates"

# Token contract v1 — see docs/KIT-SPEC.md. Missing names are a warning, not an error.
REQUIRED_TOKENS = [
    "--bg", "--bg-2", "--surface", "--surface-2", "--overlay",
    "--text", "--text-muted", "--text-dim", "--text-invert",
    "--accent", "--accent-hover", "--accent-2", "--accent-soft",
    "--ok", "--warn", "--danger", "--info",
    "--border", "--border-strong", "--focus-ring", "--border-w",
    "--radius-sm", "--radius-md", "--radius-lg", "--radius-pill", "--cut",
    "--font-display", "--font-body", "--font-mono", "--tracking-caps",
    "--shadow-1", "--shadow-2", "--glow", "--blur",
    "--dur", "--ease",
]

SWATCH_TOKENS = [
    ("--bg", "bg"), ("--surface", "surface"), ("--border", "border"),
    ("--accent", "accent"), ("--accent-2", "accent 2"), ("--ok", "ok"),
    ("--warn", "warn"), ("--danger", "danger"),
]

# Facets: the four axes a kit is filed under, in the order the gallery shows them. `tone` comes from
# kit.json's `mode`; the other three from `tags`. Closed vocabulary, defined in docs/KIT-SPEC.md —
# free-form tags were 118 distinct values over 41 kits, which is a thesaurus, not a filter.
FACETS = ("tone", "era", "mood", "use")
FACET_LABELS = {"tone": "Tone", "era": "Era", "mood": "Mood", "use": "Use"}

# Optional capabilities: a kit may declare these and the lab will honour them. Never a "gap".
#   --clip                  opt-in chamfer (clip-path); also cuts the border along the diagonal
#   --text-on-surface*      text inside .card (when --surface contrasts with --bg)
#   --text-on-surface-2*    text inside inputs/badges/alerts (when --surface-2 contrasts)
OPTIONAL_TOKENS = [
    # text accessibility
    "--accent-ink", "--accent-ink-hover", "--text-on-surface", "--text-on-surface-muted",
    "--text-on-surface-2", "--text-on-surface-2-muted",
    # shape / construction
    "--clip", "--clip-sm", "--cut-sm", "--input-inset", "--btn-shadow", "--btn-shadow-active",
    "--btn-hover-lift", "--btn-press",
    # bars and switches: the lab chromed .nav/.tabs/.toggle directly and offered no shadow hook, so a
    # kit could not make a milled channel or a seated knob without a kit.css. Now it can.
    "--bar-shadow", "--bar-item-shadow", "--bar-item-pad", "--toggle-shadow", "--toggle-knob-shadow",
    "--check-appearance", "--check-bg", "--check-border", "--check-checked", "--check-radius",
    "--style-display", "--weight-display", "--focus-inset",
    # surfaces the lab would otherwise hardcode
    "--media-bg", "--media-op", "--wash", "--fill-bg",
    # rendering
    "--pixel-render",
]

from mdview import md_to_html   # DESIGN.html viewer (see mdview.py)

OK = "\033[92m✓\033[0m"
WARN = "\033[93m!\033[0m"
ERR = "\033[91m✗\033[0m"


# --------------------------------------------------------------------------- io
def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_if_changed(path: Path, content: str, check: bool) -> bool:
    """Write content; in check mode only report. Returns True if the file is/was current."""
    old = read(path) if path.exists() else None
    if check:
        return old == content
    if old != content:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return True


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def css_balance_problem(text: str) -> tuple[int, str] | None:
    """First brace imbalance in a stylesheet, as (line, reason). None when balanced.

    Browsers recover from a stray '}' by discarding it, so the page still renders and a screenshot
    still looks right — but every rule after it can be dropped, and a real CSS parser will refuse
    the file. Comments and quoted strings are skipped so a brace inside either cannot unbalance.
    """
    depth = 0
    line = 1
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "\n":
            line += 1
            i += 1
            continue
        if ch == "/" and i + 1 < n and text[i + 1] == "*":
            end = text.find("*/", i + 2)
            if end == -1:
                return (line, "unterminated comment")
            line += text.count("\n", i, end)
            i = end + 2
            continue
        if ch in "\"'":
            quote, j = ch, i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == quote:
                    break
                if text[j] == "\n":
                    line += 1
                j += 1
            i = j + 1
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return (line, "stray '}'")
        i += 1
    if depth > 0:
        return (line, str(depth) + " unclosed '{'")
    return None


def lint_css(paths: list[Path]) -> int:
    """Report unbalanced stylesheets. Returns the number of bad files."""
    bad = 0
    for p in paths:
        problem = css_balance_problem(read(p))
        if problem:
            line, why = problem
            print(f"  {ERR} {p.relative_to(ROOT).as_posix()}:{line}: {why}")
            bad += 1
    return bad


def short_value(v: str) -> str:
    """Swatch caption. A raw gradient string wraps into a 200px-tall cell and wrecks the row."""
    v = " ".join(v.split())
    if "gradient(" in v:
        return "gradient"
    if v.startswith(("rgba(", "rgb(", "hsla(")):
        try:
            fn = v[: v.index("(") + 1]
            inner = v[v.index("(") + 1: v.rindex(")")]
            return fn + ",".join(x.strip() for x in inner.split(",")) + ")"
        except ValueError:
            return v[:22]
    return v if len(v) <= 22 else v[:21] + "…"


def normalize_gradient(v: str) -> str:
    """Make a gradient readable inside a small chip.

    A gradient whose stops are in px (which kits use so the band lands in the first screen)
    clamps inside a 40px swatch or a 72px tile and reads as a flat colour. Rescale such
    gradients to evenly spaced percentages for preview purposes only. Only applied when the
    value has no nested parentheses, so `rgba()` stops are left untouched.
    """
    if "gradient(" not in v or not re.search(r"\d+px", v) or v.count("(") != 1:
        return v
    i, j = v.index("("), v.rindex(")")
    head, inner, tail = v[: i + 1], v[i + 1: j], v[j:]
    parts = [p.strip() for p in inner.split(",") if p.strip()]
    leading: list[str] = []
    while parts and not re.match(r"^(#|rgb|hsl|oklch|lab|color\()", parts[0]):
        leading.append(parts.pop(0))
    if len(parts) < 2:
        return v
    stops = []
    for n, p in enumerate(parts):
        colour = re.match(r"^(#\S+|rgba?\([^)]*\)|hsla?\([^)]*\)|\S+)", p).group(1)
        stops.append(f"{colour} {100 * n / (len(parts) - 1):.0f}%")
    return head + ", ".join(leading + stops) + tail


def frame_ring(clip_value: str, cut_value: str | None = None, fw_value: str | None = None) -> str | None:
    """Derive a frame ring from a kit's `--clip` polygon.

    A `clip-path` removes the border along a chamfer: the border is painted ON the box edge, which
    the clip cuts away, so a 1px border can never appear along a 14px diagonal — every chamfered kit
    lost its frame on exactly the edges that define it. The fix is to draw the frame as a RING: the
    same polygon with an inset copy of itself punched out, filled with the component's border colour.
    One polygon with `evenodd` expresses that (no winding rules to get wrong).

    Insetting a chamfered rectangle is arithmetic on its vertices: a coordinate on an edge moves in
    by the frame width, and a chamfer coordinate (which always pairs with an edge coordinate on the
    other axis) moves in by the width too, keeping the diagonal parallel. `--fw` is the ring's
    thickness, taken from the component's own border width so the frame matches the flat edges.

    Returns the ring polygon, or None when there is nothing to frame.
    """
    m = re.search(r"polygon\((.*)\)\s*$", clip_value.strip(), re.S)
    if not m:
        return None
    raw = " ".join(m.group(1).split())
    if raw.lower().startswith(("evenodd", "nonzero")):
        raw = raw.split(" ", 1)[1]
    pts = [p.strip() for p in raw.split(",") if p.strip()]
    if len(pts) < 3:
        return None

    def inset_coord(coord: str, edge: str) -> str:
        """Move one axis coordinate inward by --fw. `edge` is 'start' (0) or 'end' (100%)."""
        c = " ".join(coord.split())
        if re.fullmatch(r"0%?", c):
            return "var(--fw)"
        if re.fullmatch(r"100%", c):
            return "calc(100% - var(--fw))"
        # A chamfer coordinate sits on the diagonal, where a uniform inward offset of --fw meets the
        # edge it runs into: the inner line must be at x + y = cut + fw*sqrt(2), so the vertex moves
        # by fw*(sqrt(2)-1) ALONG the edge (not by the full fw, and not by fw in both axes — that
        # overshot the diagonal by 41% and sloped the inner edge, which showed up as a step and a
        # thin grey diagonal where the straight edges stayed solid).
        # 0.41421 = sqrt(2) - 1: the exact vertex shift for a uniform inward offset of --fw.
        k = "calc(var(--fw) * 0.41421)"
        # Any custom property counts, not just --cut: a kit with a second, smaller chamfer for its
        # controls writes --clip-sm in terms of --cut-sm, and a ring that only understood --cut
        # would have collapsed to zero thickness on every small control.
        mm = re.fullmatch(r"calc\(100% - (var\(--[\w-]+\))\)", c)
        if mm:                                     # a chamfer coordinate measured from the far edge
            return f"calc(100% - {mm.group(1)} - {k})"
        mm = re.fullmatch(r"(var\(--[\w-]+\))", c)
        if mm:                                     # a chamfer coordinate measured from the near edge
            return f"calc({mm.group(1)} + {k})"
        return c

    def split_point(p: str) -> list[str]:
        """Split a polygon point into its two coordinates.

        A plain `split()` is wrong: `calc(100% - var(--cut))` is ONE coordinate that contains spaces,
        and it splits into four tokens, so the generator bailed on every real clip value. Split on
        whitespace at paren depth 0 instead.
        """
        out, depth, buf = [], 0, []
        for ch in p:
            if ch == "(":
                depth += 1; buf.append(ch)
            elif ch == ")":
                depth -= 1; buf.append(ch)
            elif ch.isspace() and depth == 0:
                if buf:
                    out.append("".join(buf)); buf = []
            else:
                buf.append(ch)
        if buf:
            out.append("".join(buf))
        return out

    outer, inner = [], []
    for p in pts:
        xy = split_point(p)
        if len(xy) != 2:
            return None
        x, y = xy
        inner.append(f"{inset_coord(x, 'x')} {inset_coord(y, 'y')}")
        outer.append(f"{x} {y}")
    # The list is ONE polygon, and an evenodd ring only works if the two sub-paths are joined by a
    # seam that encloses nothing. `polygon()` has no way to declare two sub-paths, so the inner
    # vertices are simply appended — and the closing edge then runs from the last inner vertex back
    # to the FIRST OUTER vertex, straight across the top-left chamfer. Those two seam edges cross,
    # the region between them is enclosed twice, evenodd cancels it, and the diagonal is left at ~0%
    # coverage along its middle while its ends stay solid: a frame that thins out exactly where the
    # chamfer is. Repeating the first inner vertex helped but left a wedge at the join, because the
    # entry edge (last outer -> first inner) and the exit edge (first inner -> first outer) are two
    # different segments with a triangle between them.
    #
    # Walk it as: out to the inner path and back along the SAME segment, then around the outside.
    # The seam is then one segment traversed both ways — zero area — and both loops are complete.
    seq = [outer[0], inner[0]] + inner[1:] + [inner[0], outer[0]] + outer[1:]
    ring = "polygon(evenodd," + ", ".join(seq) + ")"
    # Self-check the geometry the ring claims. Pairing each OUTER edge with the INNER edge of the same
    # index makes the test orientation-agnostic: the inner polygon has the same vertices in the same
    # order, so a correct miter offset gives a constant thickness on every edge — including both
    # diagonals. Measured on a representative box, since the coordinates are expressions.
    try:
        cut_n = float(re.sub(r"[^0-9.]", "", str(cut_value or "")) or 0)
        fw_n = float(re.sub(r"[^0-9.]", "", str(fw_value or "")) or 0)
        if cut_n and fw_n:
            W, H = 1000.0, 800.0
            def ev(tok: str, ext: float) -> float:
                e = tok.replace("var(--fw)", str(fw_n)).replace("var(--cut)", str(cut_n))
                e = e.replace("100%", str(ext)).replace("calc", "")
                return eval(e, {"__builtins__": {}}, {})
            def pts_of(words: list[str]) -> list[tuple[float, float]]:
                out = []
                for p in words:
                    toks, depth, buf = [], 0, []
                    for ch in p:
                        if ch == "(": depth += 1
                        elif ch == ")": depth -= 1
                        if ch.isspace() and depth == 0:
                            if buf: toks.append("".join(buf)); buf = []
                        else: buf.append(ch)
                    if buf: toks.append("".join(buf))
                    out.append((ev(toks[0], W), ev(toks[1], H)))
                return out
            o, i2 = pts_of(outer), pts_of(inner)
            thick = []
            for k in range(len(o)):
                (x1, y1), (x2, y2) = o[k], o[(k + 1) % len(o)]
                (u1, v1) = i2[k]
                dx, dy = x2 - x1, y2 - y1
                L = (dx * dx + dy * dy) ** 0.5
                if L:
                    thick.append(abs(dx * (v1 - y1) - dy * (u1 - x1)) / L)
            bad = [t for t in thick if abs(t - fw_n) > 0.02]
            if bad:
                raise ValueError(f"frame ring is not uniform: {['%.2f' % t for t in thick]} vs fw={fw_n}")

            # Thickness is not enough. The vertices above are geometrically correct even when the
            # seam cancels the band (that is exactly what shipped and read as a chamfer that thins
            # out in the middle), because the bug lives in the FILL, not in the offsets. So walk the
            # ring as it will be filled and require the middle of every band segment to be painted:
            # an edge whose midpoint is not enclosed means the seam cut that edge open.
            all_pts = pts_of(seq)

            def enclosed(px: float, py: float, poly: list[tuple[float, float]]) -> bool:
                hit, n = False, len(poly)
                for j in range(n):
                    (ax, ay), (bx, by) = poly[j], poly[(j + 1) % n]
                    if (ay > py) != (by > py):
                        if ax + (py - ay) * (bx - ax) / (by - ay) > px:
                            hit = not hit
                return hit

            # Middle of each EDGE, not of each vertex pair: the cancelled region of a bad seam lies
            # between two vertices, so a mid-vertex probe misses it. Step from the outer edge's
            # midpoint toward the matching inner edge — half the ring thickness in.
            mids = []
            for j in range(len(o)):
                k2 = (j + 1) % len(o)
                ox, oy = (o[j][0] + o[k2][0]) / 2, (o[j][1] + o[k2][1]) / 2
                ix, iy = (i2[j][0] + i2[k2][0]) / 2, (i2[j][1] + i2[k2][1]) / 2
                dx, dy = ix - ox, iy - oy
                d = (dx * dx + dy * dy) ** 0.5 or 1.0
                mids.append((ox + dx / d * fw_n / 2, oy + dy / d * fw_n / 2))
            open_edges = [j for j, m in enumerate(mids) if not enclosed(m[0], m[1], all_pts)]
            if open_edges:
                raise ValueError(f"frame ring cancels on edge(s) {open_edges}: the seam eats the band")
    except ValueError:
        raise
    except Exception:
        pass          # a self-check must never break a build
    return ring


VAR_REF_RE = re.compile(r"var\(\s*(--[a-zA-Z0-9-]+)\s*(?:,([^)]*))?\)")

COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
VAR_RE = re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*")


def is_opaque_colour(value: str) -> bool:
    """True only for a value that certainly hides what is painted behind it.

    Deliberately conservative: gradients, named colours and anything unparseable return False, so
    the audit can only under-report. A false positive here would nag a kit for a blur it really has.
    """
    v = (value or "").strip().lower()
    m = re.fullmatch(r"#([0-9a-f]{3,8})", v)
    if m:
        return len(m.group(1)) in (3, 6)
    m = re.fullmatch(r"rgba?\(([^)]*)\)", v)
    if m:
        parts = [p for p in re.split(r"[,\s/]+", m.group(1)) if p]
        return len(parts) < 4 or float(parts[3]) >= 1
    return False


def resolve_vars(value: str, table: dict[str, str], depth: int = 5) -> str:
    """Substitute `var(--token)` from a kit's own tokens.

    The gallery page does not define a kit's tokens, so a `--bg` that references one — kaleidoscope's
    ground, psychedelic's overprint ink — would resolve to nothing there and the preview would lose
    the very background that is the kit's identity. Tokens are resolved against the kit's own table,
    falling back to the value's own declared fallback and then to `transparent`.
    """
    for _ in range(depth):
        new = VAR_REF_RE.sub(
            lambda m: table.get(m.group(1), (m.group(2) or "transparent").strip()), value
        )
        if new == value:
            break
        value = new
    return value


def _read_value(body: str, start: int) -> tuple[str, int]:
    """Read a custom-property value from `start` until its terminating `;`.

    A naive `[^;]+` is wrong: values legitimately contain semicolons inside quotes or parens
    (any `data:` URI does — `data:image/svg+xml;base64,...`). Track paren depth and quotes, and
    stop only at a `;` at depth 0 outside quotes.
    """
    depth, quote, i = 0, "", start
    while i < len(body):
        c = body[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = ""
        elif c in "\"'":
            quote = c
        elif c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        elif c == ";" and depth == 0:
            return body[start:i], i + 1
        i += 1
    return body[start:], len(body)


def parse_css_vars(css: str) -> dict[str, str]:
    """Flat { --name: value } map. Later definitions win (last :root block)."""
    body = COMMENT_RE.sub("", css)
    out: dict[str, str] = {}
    pos = 0
    while True:
        m = VAR_RE.search(body, pos)
        if not m:
            break
        value, end = _read_value(body, m.end())
        out[m.group(1)] = " ".join(value.split())
        pos = end
    return out


# ------------------------------------------------------------- design.md parse
def split_front_matter(md: str) -> tuple[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", md, re.S)
    if not m:
        return "", md
    return m.group(1), m.group(2)


def fm_scalar(fm: str, key: str) -> str | None:
    m = re.search(rf"^{re.escape(key)}\s*:\s*(.+?)\s*$", fm, re.M)
    if not m:
        return None
    return m.group(1).strip().strip('"').strip("'")


def fm_block(fm: str, key: str) -> dict[str, str]:
    """Collect `key:` followed by an indented scalar map (colors:, rounded:, spacing:)."""
    lines = fm.splitlines()
    out: dict[str, str] = {}
    i = 0
    while i < len(lines):
        if re.match(rf"^{re.escape(key)}\s*:\s*$", lines[i]):
            i += 1
            while i < len(lines):
                line = lines[i]
                if not line.strip():
                    i += 1
                    continue
                if not line.startswith((" ", "\t")):
                    break
                m = re.match(r"^\s+([A-Za-z0-9_.-]+)\s*:\s*(.+?)\s*$", line)
                if m:
                    out[m.group(1)] = m.group(2).strip().strip('"').strip("'")
                i += 1
            break
        i += 1
    return out


def fm_typography_families(fm: str) -> list[str]:
    """Pull fontFamily values out of the typography block, de-duplicated, in order."""
    lines = fm.splitlines()
    fams: list[str] = []
    inside = False
    for line in lines:
        if re.match(r"^typography\s*:\s*$", line):
            inside = True
            continue
        if inside:
            if line and not line.startswith((" ", "\t")):
                break
            m = re.match(r"^\s+fontFamily\s*:\s*(.+?)\s*$", line)
            if m:
                fam = m.group(1).strip().strip('"').strip("'")
                if fam and fam not in fams:
                    fams.append(fam)
    return fams


# ------------------------------------------------------------------ kit loading
class Kit:
    def __init__(self, path: Path):
        self.dir = path
        self.slug = path.name
        self.seq: int | None = None  # gallery position, assigned after sorting
        self.optional_used: list[str] = []
        self.design_path = path / "DESIGN.md"
        self.tokens_path = path / "tokens.css"
        self.meta_path = path / "kit.json"
        self.problems: list[str] = []
        self.warnings: list[str] = []

        if not self.design_path.exists():
            self.problems.append("missing DESIGN.md")
            self.design = ""
        else:
            self.design = read(self.design_path)
        self.fm, self.body = split_front_matter(self.design)

        if not self.tokens_path.exists():
            self.problems.append("missing tokens.css")
            self.tokens = ""
        else:
            self.tokens = read(self.tokens_path)

        self.meta: dict = json.loads(read(self.meta_path)) if self.meta_path.exists() else {}
        if not self.meta_path.exists():
            self.warnings.append("missing kit.json (gallery falls back to defaults)")

        self.vars = parse_css_vars(self.tokens)

    # -- derived presentation values -----------------------------------------
    @property
    def name(self) -> str:
        return self.meta.get("name") or fm_scalar(self.fm, "name") or self.slug.title()

    @property
    def tagline(self) -> str:
        return self.meta.get("tagline") or fm_scalar(self.fm, "description") or ""

    @property
    def description(self) -> str:
        return fm_scalar(self.fm, "description") or self.tagline

    @property
    def index_label(self) -> str:
        """Derived from gallery position (order), not hand-maintained — inserting a kit must not
        require renumbering every other kit.json."""
        if self.seq is not None:
            return f"{self.seq:02d}"
        return str(self.meta.get("index") or "—")

    @property
    def order(self) -> int:
        try:
            return int(self.meta.get("order", 999))
        except (TypeError, ValueError):
            return 999

    @property
    def mode(self) -> str:
        return (self.meta.get("mode") or "dark").lower()

    @property
    def facets(self) -> dict[str, list[str]]:
        """The facets a kit can be filtered by: tone, era, mood, use.

        `tone` is not stored in kit.json — it IS the top-level `mode` field, and duplicating it
        invites the two drifting apart. An older flat `tags` list is still accepted (everything
        but the mode lands in `mood`) so the gallery cannot be broken by a half-migrated tree.
        """
        raw = self.meta.get("tags")
        if isinstance(raw, dict):
            era = raw.get("era")
            return {
                "tone": [self.mode],
                "era": [era] if era else [],
                "mood": list(raw.get("mood") or []),
                "use": list(raw.get("use") or []),
            }
        return {
            "tone": [self.mode],
            "era": [],
            "mood": [t for t in (raw or []) if t != self.mode],
            "use": [],
        }

    @property
    def tags(self) -> list[str]:
        """Flat, in facet order — tone, era, mood, use: the order they are read in."""
        return [t for facet in FACETS for t in self.facets[facet]]

    def card_tags(self) -> list[str]:
        """Chips on a card: when it is from and what it is for. Not the tone (the ground shows it)
        and not the mood (the tagline already says that in better words)."""
        facets = self.facets
        return (facets["era"] + facets["use"])[:3]

    @property
    def fonts_url(self) -> str:
        return self.meta.get("fonts_url") or ""

    @property
    def fonts_label(self) -> str:
        if self.meta.get("fonts_label"):
            return self.meta["fonts_label"]
        fams = fm_typography_families(self.fm)
        return " · ".join(fams[:3]) if fams else "system fonts"

    @property
    def radius_label(self) -> str:
        r = fm_block(self.fm, "rounded")
        if r:
            parts = [r[k] for k in ("sm", "md", "lg") if k in r]
            if parts:
                return " / ".join(parts)
        return ", ".join(
            self.vars.get(k, "") for k in ("--radius-sm", "--radius-md") if self.vars.get(k)
        ) or "—"

    @property
    def swatch_pairs(self) -> list[tuple[str, str]]:
        """[(label, css value)] for the masthead + gallery strip."""
        out: list[tuple[str, str]] = []
        for tok, label in SWATCH_TOKENS:
            val = self.vars.get(tok)
            if val and val.lower() not in ("transparent", "none"):
                out.append((label, val))
        return out

    def check_tokens(self) -> None:
        missing = [t for t in REQUIRED_TOKENS if t not in self.vars]
        if missing:
            self.warnings.append("token contract gaps: " + ", ".join(missing))
        self.optional_used = [t for t in OPTIONAL_TOKENS if t in self.vars]
        blur = (self.vars.get("--blur") or "").strip()
        if blur and blur.lower() != "none" and is_opaque_colour(resolve_vars(self.vars.get("--surface", ""), self.vars)):
            self.warnings.append(
                f"--blur {blur} paints nothing: backdrop-filter needs something to show through, "
                f"and --surface is opaque here — the kit advertises glass it does not have"
            )

    # -- generated output ----------------------------------------------------
    def signature_section(self) -> str:
        """Render the kit's own slug-prefixed extra tokens.

        Convention: any token named `--<slug>-*` is the kit's signature material (a bespoke
        gradient, ramp, pattern or halo). Without this section those exist in tokens.css and
        appear nowhere in the lab — which is how a kit can be internally complete and still
        read as generic.
        """
        prefix = f"--{self.slug}-"
        declared = self.meta.get("signature")
        if isinstance(declared, list) and declared:
            # explicit declaration wins: an author may reasonably name material descriptively
            # (--nebula-1) rather than slug-prefixing it (--outer-space-nebula-1)
            extras = [(k, self.vars[k]) for k in declared if k in self.vars]
            missing = [k for k in declared if k not in self.vars]
            if missing:
                self.warnings.append("kit.json signature names unknown tokens: " + ", ".join(missing))
        else:
            extras = sorted((k, v) for k, v in self.vars.items() if k.startswith(prefix))
        extras = extras[:8]
        if not extras:
            # Three kits have no bespoke material at all. The plan called for a type specimen here,
            # but the lab already has a Typography section, so a second type block would be the same
            # content with a different heading. Their shape is what is left to show: radius steps,
            # border weight and elevation, at real size and in the kit's own surfaces.
            self.warnings.append("no signature tokens — rendering the Geometry specimen instead")
            return self.geometry_section()
        tiles = "".join(sig_tile(k, v) for k, v in extras)
        return (
            '  <section class="block">\n'
            '    <div class="block-head"><h2>Signature</h2>'
            '<span class="note">this kit\'s own extra tokens, rendered</span></div>\n'
            f'    <div class="tiles">{tiles}</div>\n'
            '  </section>\n'
        )

    def geometry_section(self) -> str:
        """The stand-in for a kit with no `--<slug>-*` material: its shape, at real size.

        Every caption carries the literal value as well as the name — an outline of rounded
        rectangles says nothing on its own ('radius lg' could be 12px or 28px), and these three
        kits are exactly the ones whose identity is measure rather than material.
        """
        v = self.vars

        def fig(inner: str, label: str, value: str) -> str:
            return (f'<figure class="geo-box">{inner}'
                    f'<figcaption title="{html.escape(value, quote=True)}">'
                    f'{html.escape(label)} <span class="geo-v">{html.escape(value)}</span>'
                    f'</figcaption></figure>')

        radius = "".join(
            fig(f'<i style="border-radius:var(--radius-{r}, 4px)"></i>', f"radius {r}",
                v.get(f"--radius-{r}", "—"))
            for r in ("sm", "md", "lg")
        )
        shadow = v.get("--shadow-1", "none")
        depth, layers = 0, 1
        for ch in shadow:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "," and depth == 0:
                layers += 1
        boxes = radius + (
            fig('<i class="geo-pill"></i>', "pill", v.get("--radius-pill", "—"))
            + fig('<i class="geo-edge"></i>', "border", v.get("--border-w", "1px"))
            # the shadow's own value is 60+ characters and wraps to four lines under a 148px cell;
            # its layer count is the readable fact, the full stack is in the tooltip
            + fig('<i class="geo-lift"></i>', "elevation", f"{layers} layer" + ("s" if layers > 1 else ""))
        )
        return (
            '  <section class="block">\n'
            '    <div class="block-head"><h2>Geometry</h2>'
            '<span class="note">no bespoke material — the kit\'s shape, at real size</span></div>\n'
            f'    <div class="geo">{boxes}</div>\n'
            '  </section>\n'
        )

    def lab_html(self) -> str:
        tpl = read(TPL / "lab.html")
        # One label line per swatch: the token name. The raw value used to be printed above it, which
        # wrapped to three lines on any rgba() or hsl() token and made the rail's rows uneven (glass:
        # 'rgba(255,255,255,.58)' in a 92px mono cell). The value is still in the tooltip and in
        # DESIGN.md; the rail is a legend, so it reads at a glance instead of at a squint.
        swatches = "".join(
            f'<div class="swatch" title="{html.escape(l, quote=True)}: {html.escape(v, quote=True)}">'
            f'<i><b style="background:{html.escape(normalize_gradient(v), quote=True)}"></b></i>'
            f'<span>{html.escape(l)}</span></div>'
            for l, v in self.swatch_pairs
        )
        rep = {
            "{{SLUG}}": self.slug,
            "{{NAME}}": html.escape(self.name),
            "{{TAGLINE}}": html.escape(self.tagline),
            "{{DESCRIPTION}}": html.escape(self.description, quote=True),
            "{{INDEX}}": html.escape(self.index_label),
            "{{FONT_LINK}}": self.fonts_url,
            "{{FONTS_LABEL}}": html.escape(self.fonts_label),
            "{{RADIUS_LABEL}}": html.escape(self.radius_label),
            "{{SWATCHES}}": swatches,
            "{{SIGNATURE}}": self.signature_section(),
            # a kit that needs an actual CONSTRUCTION rather than a colour ships kit.css
            # (layered panels, bespoke patterning). Absent by default — the whole point of the
            # token contract is that most kits never need one.
            # The frame ring is DERIVED from the kit's own --clip, so it cannot live in the authored
            # tokens.css; it is injected into the generated page instead. Empty for the 25 kits with
            # no clip, where the rule in lab.css is inert.
            "{{FRAME_STYLE}}": self.frame_style(),
            "{{KIT_CSS}}": ('<link rel="stylesheet" href="kit.css">'
                            if (self.dir / "kit.css").exists() else ""),
        }
        for k, v in rep.items():
            tpl = tpl.replace(k, v)
        return tpl

    def shadow_stack(self) -> tuple[str, str]:
        """(resting, focused) box-shadow stacks for the primary button.

        Joined here rather than in CSS because `--glow: none` is a legal declaration (quiet ships
        exactly that) and `a, none` is an INVALID box-shadow — the browser drops the whole
        declaration, so the button would lose its shadow AND its focus ring. Filtering the `none`s
        on this side is the only place it can be done without `if()` in CSS.
        """
        layers = []
        for name in ("--btn-shadow", "--glow"):
            v = (self.vars.get(name) or "").strip()
            if v and v.lower() != "none":
                layers.append(v)
        rest = ", ".join(layers) or "none"
        focus = ", ".join(layers + ["inset 0 0 0 var(--focus-inset, 0) var(--focus-ring, transparent)"])
        return rest, focus

    def frame_style(self) -> str:
        """The generated <style>: the frame ring for chamfered kits, plus the button shadow stacks.

        The ring is derived from the kit's own --clip, so it cannot live in the authored tokens.css;
        it is inert for the kits with no clip, where the zero-area fallback in lab.css applies.

        The ring IS the frame for a clipped kit, so the component's own border is made transparent:
        a translucent border stacked under the ring rendered the straight edges darker than the
        diagonal, which read as "the diagonal is thinner". Only the colour changes, never geometry.
        """
        ring = frame_ring(self.vars.get("--clip", ""), self.vars.get("--cut"), self.vars.get("--border-w"))
        ring_sm = frame_ring(self.vars.get("--clip-sm", ""), self.vars.get("--cut-sm"),
                             self.vars.get("--border-w"))
        rest, focus = self.shadow_stack()
        # The hero headline scales with its own length. One size for every kit gave win98 five lines
        # of bitmap type (Silkscreen is wide) and short taglines two, so the masthead's height swung
        # by 220px across the library and the whole grid below it jumped with it. Bands, not a
        # formula: the display faces have different average advance widths, so this is tuned by
        # measurement (docs/notes on the masthead) rather than computed from character count alone.
        # Emitted as a *band*, not as --mast-h1: this <style> comes after tokens.css, so a bare
        # --mast-h1 here would silently beat any value a kit sets. The CSS reads
        # var(--mast-h1, var(--mast-h1-band)), so a kit with a wide display face can narrow it.
        n = len(self.tagline)
        mast = "2.35rem" if n <= 74 else "2.05rem" if n <= 100 else "1.8rem" if n <= 128 else "1.6rem"
        root = ["--fw:var(--border-w, 1px)", "--btn-stack:" + rest, "--btn-focus-stack:" + focus,
                "--mast-h1-band:" + mast]
        css = []
        if ring:
            root.append("--frame-ring:" + ring)
            css.append(".card,.nav,.alert,pre.code,code.code{border-color:transparent}")
        if ring_sm or ring:
            # the chips draw their frame from --frame-ring-sm when a kit declares one and fall back
            # to --frame-ring otherwise, so either way the border underneath must go
            if ring_sm:
                root.append("--frame-ring-sm:" + ring_sm)
            css.append(".btn,.badge,.ctrl,.ctrl>.input,.ctrl>.select,.ctrl>.textarea"
                       "{border-color:transparent}")
        return "<style>:root{" + ";".join(root) + ";}" + "".join(css) + "</style>"

    def design_page_html(self) -> str:
        """Rendered DESIGN.md. GitHub Pages runs Jekyll, which rewrites front-matter .md files
        into .html — so a link to the raw markdown 404s on the live site. This page is the
        click target; the raw file stays one link away."""
        fm_text = ""
        raw = read(self.design_path) if self.design_path.exists() else ""
        tpl = read(TPL / "design.html")
        fonts = f'<link href="{html.escape(self.fonts_url, quote=True)}" rel="stylesheet">' if self.fonts_url else ""
        return (
            tpl.replace("{{KIT_NAME}}", html.escape(self.name))
            .replace("{{TAGLINE}}", html.escape(self.tagline))
            .replace("{{FONT_LINKS}}", fonts)
            .replace("{{BODY}}", md_to_html(raw))
        )

    @property
    def geometry_label(self) -> str:
        """The shape fingerprint a tile can show: chamfer or radius, plus the rule weight.

        A wall of 41 cards can be separated by hue in one glance and by nothing else, and the half of
        a kit's identity that is NOT hue — does it cut its corners or round them, is it drawn with a
        hairline or a 2px rule — was invisible in the gallery until the lab was opened.
        """
        def v(name: str, default: str = "") -> str:
            return resolve_vars(self.vars.get(name) or default, self.vars)

        cut = v("--cut", "0px").strip()
        rad = v("--radius-md") or v("--radius") or "0"
        bw = v("--border-w", "1px")
        shape = f"chamfer {cut}" if cut not in ("0px", "0", "") else f"radius {rad}"
        return f"{shape} · {bw} rule"

    def specimen_chips(self) -> list[str]:
        """Three colours worth showing on a tile: the two accents and the surface they sit on."""
        pairs = {label: val for label, val in self.swatch_pairs}
        out = [pairs[k] for k in ("accent", "accent 2", "surface") if k in pairs]
        if len(out) < 3:                     # a kit with no --accent-2 falls back to its own order
            for _, val in self.swatch_pairs:
                if len(out) >= 3:
                    break
                if val not in out:
                    out.append(val)
        return out[:3]

    def small_clip(self, clamp_px: float = 7.0) -> str:
        """The kit's chamfer, scaled down to fit a 24px control.

        A kit's `--clip` is authored for a card: carbon cuts 14px, azure 18px. Painted onto a 24px
        button an 18px corner eats three quarters of each edge and the shape collapses into a sliver,
        which reads as a rendering bug rather than as a chamfer. So every `Npx` in the polygon is
        clamped: the shape keeps its structure — which corners are cut, in which direction — and loses
        only its size. `calc(100% - 14px)` becomes `calc(100% - 7px)` by the same substitution, which is
        what keeps the cut proportional rather than lopsided.
        """
        src = self.vars.get("--clip-btn") or self.vars.get("--clip-sm") or self.vars.get("--clip", "")
        if not src:
            return ""
        poly = re.sub(r"\s+", " ", resolve_vars(src, self.vars)).strip()
        return re.sub(
            r"([\d.]+)px",
            lambda m: f"{min(float(m.group(1)), clamp_px):g}px",
            poly,
        )

    def gallery_card(self) -> str:
        def v(name: str, default: str = "") -> str:
            return resolve_vars(self.vars.get(name) or default, self.vars)

        bg = v("--bg", "#0b0d12")
        fg = v("--text", "#e9edf5")
        muted = v("--text-muted") or v("--text-dim") or fg
        surf = self.vars.get("--surface", "transparent")
        accent = v("--accent", fg)
        invert = v("--text-invert") or bg
        rad = v("--radius-md") or v("--radius-sm") or "0"
        rad_sm = v("--radius-sm") or rad
        bw = v("--border-w", "1px")
        bd = v("--border", "rgba(255,255,255,.14)")
        disp = v("--font-display", "inherit")
        body = v("--font-body", "inherit")
        track = v("--tracking-display", "-.01em")
        # A chamfered kit must cut the sample control, not round it: the polygon is the kit's own,
        # clamped so an 18px corner cannot swallow a 24px button (see small_clip).
        clip = self.small_clip()
        shape_css = (f"clip-path:{clip};border-radius:0;" if clip else f"border-radius:{rad};")
        chip_rad = "0" if clip else rad_sm

        chips = "".join(
            f'<i style="background:{html.escape(normalize_gradient(c), quote=True)};'
            f'border-radius:{html.escape(chip_rad, quote=True)};border:{html.escape(bw, quote=True)} '
            f'solid {html.escape(bd, quote=True)}"></i>'
            for c in self.specimen_chips()
        )
        tag_chips = "".join(
            f'<span class="g-tag">{html.escape(t)}</span>' for t in self.card_tags()
        )
        # The preview must show the kit's OWN ground: for many kits the background IS the identity
        # (a sunset, a facet field, a grain) and a row of colour chips cannot carry it.
        #
        # Two traps this avoids. (1) Emitting `background:<kit bg>` and then `background-image:<wash>`
        # in the same declaration REPLACES the kit's own image layer — and a gradient value also nulls
        # background-color — so every gradient or drawn-texture kit previewed as the card's own surface
        # plus a wash, i.e. with no theme at all. (2) A page ground is authored for a page height, so a
        # 118px preview clamps it to its first stop; normalise_gradient resamples those px stops
        # (preview only — the tooltip and tokens.css keep the authored value).
        #
        # The synthetic wash exists to give a FLAT ground some life, so it is emitted only when the kit
        # has no gradient or image to show. That is the "when applicable" rule.
        bg_value = normalize_gradient(resolve_vars(bg, self.vars))
        flat_bg = "gradient(" not in bg_value and "url(" not in bg_value
        preview_bg = f"background:{html.escape(bg_value, quote=True)};"
        if flat_bg:
            preview_bg += (
                f"background-image:radial-gradient(120% 130% at 18% 0%,"
                f"{html.escape(self.vars.get('--accent-soft', 'transparent'), quote=True)} 0%,transparent 60%),"
                f"linear-gradient(180deg,{html.escape(surf, quote=True)} 0%,transparent 100%);"
            )
        # One specimen per tile, same words for every kit: a display line at 18px, a body line at 12px,
        # the sample control in the kit's own shape language, and three colours. The tile has to answer
        # "what would this look like as a screen" in a 118px strip, not "which hue is this".
        return f"""    <article class="g-card" data-tags="{html.escape(' '.join(self.tags))}"
      data-tone="{html.escape(' '.join(self.facets['tone']), quote=True)}"
      data-era="{html.escape(' '.join(self.facets['era']), quote=True)}"
      data-mood="{html.escape(' '.join(self.facets['mood']), quote=True)}"
      data-use="{html.escape(' '.join(self.facets['use']), quote=True)}">
      <div class="g-preview" style="{preview_bg}color:{html.escape(fg, quote=True)}">
        <div class="g-spec">
          <div class="g-spec-type">
            <div class="g-spec-h" style="font-family:{html.escape(disp, quote=True)};letter-spacing:{html.escape(track, quote=True)}">Handgloves</div>
            <div class="g-spec-b" style="font-family:{html.escape(body, quote=True)};color:{html.escape(muted, quote=True)}">Sphinx of black quartz</div>
          </div>
          <div class="g-spec-ctl">
            <span class="g-spec-btn" style="background:{html.escape(accent, quote=True)};color:{html.escape(invert, quote=True)};{shape_css}font-family:{html.escape(body, quote=True)}">Open</span>
            <span class="g-spec-chips">{chips}</span>
          </div>
        </div>
      </div>
      <div class="g-body">
        <div class="g-title"><span class="num">{html.escape(self.index_label)}</span><h3>{html.escape(self.name)}</h3></div>
        <p class="g-tagline">{html.escape(self.tagline)}</p>
        <div class="g-facts">
          <p class="g-geom">{html.escape(self.geometry_label)}</p>
          <p class="g-type">{html.escape(self.fonts_label)}</p>
        </div>
        <div class="g-meta">{tag_chips}</div>
        <div class="g-links">
          <a class="primary" href="kits/{self.slug}/index.html">Open lab →</a>
          <span class="spacer"></span>
          <a class="quiet" href="kits/{self.slug}/DESIGN.html">spec</a>
          <a class="quiet" href="kits/{self.slug}/tokens.css">tokens.css</a>
        </div>
      </div>
    </article>"""

    def manifest_entry(self) -> dict:
        return {
            "slug": self.slug,
            "name": self.name,
            "tagline": self.tagline,
            "description": self.description,
            "index": self.index_label,
            "order": self.order,
            "mode": self.mode,
            "tags": self.tags,
            "facets": self.facets,
            "fonts": self.fonts_label,
            "source": self.meta.get("source", ""),
            "colors": {k: v for k, v in (fm_block(self.fm, "colors")).items()},
            "files": {
                "design": f"kits/{self.slug}/DESIGN.md",
                "design_html": f"kits/{self.slug}/DESIGN.html",
                "tokens": f"kits/{self.slug}/tokens.css",
                "lab": f"kits/{self.slug}/index.html",
                "readme": f"kits/{self.slug}/README.md",
            },
            "warnings": self.warnings,
        }


# --------------------------------------------------------------- generated docs
def sig_tile(name: str, value: str) -> str:
    """One Signature tile.

    An extra token is not always a background: `--summer-sunset-halo` is a box-shadow and
    `--chrome-sheen` is a gradient overlay. Painting a shadow value as `background` renders
    nothing at all, which is how a kit's proudest token ends up looking like an empty chip.
    So: backgrounds get painted, everything else gets APPLIED to a small bevel on the kit's
    own surface.
    """
    v = value.strip()
    looks_like_bg = bool(
        "gradient(" in v or v.startswith("url(")
        or re.match(r"^(#|rgb|hsl|oklch|lab|color\()", v)
    )
    inner = (
        f'<b style="background:{html.escape(normalize_gradient(v), quote=True)}"></b>' if looks_like_bg
        else f'<b class="fx" style="box-shadow:{html.escape(v, quote=True)}"></b>'
    )
    return (
        f'<figure class="tile" title="{html.escape(name)}: {html.escape(v, quote=True)}">'
        f'<span class="chip">{inner}</span>'
        f'<figcaption>{html.escape(name[2:])}</figcaption></figure>'
    )


def picker_table(kits: list) -> str:
    """The agent-facing picker table. Generated so it cannot drift from the kits."""
    rows = [
        "| Kit | Tone | Use when |",
        "|---|---|---|",
    ]
    for k in kits:
        # Tone column: what it looks like (tone, era, mood). What it is FOR is the next column.
        tone = " · ".join(k.facets["tone"] + k.facets["era"] + k.facets["mood"])
        use = " ".join((k.meta.get("use_when") or k.tagline).split())
        rows.append(f"| [`{k.slug}`](kits/{k.slug}/DESIGN.md) | {tone} | {use} |")
    return "\n".join(rows)


def inject_block(path: Path, marker: str, block: str, check: bool) -> bool:
    """Replace the region between <!-- BEGIN marker --> and <!-- END marker -->.
    No markers in the file = nothing to do (silently skipped)."""
    if not path.exists():
        return True
    text = read(path)
    begin, end = f"<!-- BEGIN {marker} -->", f"<!-- END {marker} -->"
    if begin not in text or end not in text:
        return True
    new = re.sub(re.escape(begin) + r".*?" + re.escape(end),
                 begin + "\n" + block + "\n" + end, text, flags=re.S)
    return write_if_changed(path, new, check)


# ------------------------------------------------------------------ npx bridge
def npx_design(*args: str, stdin_text: str | None = None) -> tuple[int, str]:
    """Run @google/design.md through npx. Returns (exit_code, stdout)."""
    exe = shutil.which("npx") or shutil.which("npx.cmd")
    if not exe:
        return 127, "npx not found on PATH"
    cmd = [exe, "-y", "-p", "@google/design.md", "designmd", *args]
    try:
        p = subprocess.run(
            cmd, input=stdin_text, capture_output=True, text=True, timeout=180,
            cwd=str(ROOT), shell=False,
        )
    except subprocess.TimeoutExpired:
        return 124, "timed out after 180s"
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def export_all(kit: Kit) -> list[str]:
    log: list[str] = []
    jobs = [
        (["export", "--format", "dtcg", str(kit.design_path)], "tokens.json"),
        (["export", "--format", "json-tailwind", str(kit.design_path)], "tailwind.theme.json"),
        (["export", "--format", "css-tailwind", str(kit.design_path)], "theme.css"),
    ]
    for args, out_name in jobs:
        code, out = npx_design(*args)
        if code != 0 or not out.strip():
            log.append(f"{WARN} export {out_name} failed (exit {code}): {out.strip()[:160]}")
            continue
        (kit.dir / out_name).write_text(out.strip() + "\n", encoding="utf-8")
    return log


def lint_kit(kit: Kit) -> list[str]:
    code, out = npx_design("lint", "--format", "json", str(kit.design_path))
    findings: list[str] = []
    if code == 127:
        return [f"{WARN} linter unavailable ({out.strip()})"]
    payload = None
    try:
        payload = json.loads(out)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", out, re.S)
        if m:
            try:
                payload = json.loads(m.group(0))
            except json.JSONDecodeError:
                payload = None
    if payload is None:
        if code != 0:
            return [f"{ERR} lint failed (exit {code}): {out.strip()[:200]}"]
        return []
    items = payload.get("findings") or payload.get("results") or []
    for f in items:
        sev = (f.get("severity") or "").lower()
        rid = f.get("rule") or f.get("ruleId") or "?"
        msg = f.get("message") or ""
        mark = ERR if sev in ("error", "fatal") else WARN
        findings.append(f"{mark} {rid}: {msg}")
    if code != 0 and not items:
        findings.append(f"{ERR} lint exit {code}: {out.strip()[:200]}")
    return findings


# ------------------------------------------------------------------------ main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify generated files are current")
    ap.add_argument("--no-export", action="store_true", help="skip npx token exports")
    ap.add_argument("--no-lint", action="store_true", help="skip the DESIGN.md linter")
    ap.add_argument("--only", action="append", metavar="SLUG",
                    help="build just these kits (repeatable). Skips the shared gallery, manifest "
                         "and picker tables, so parallel kit authors cannot race on them.")
    args = ap.parse_args()

    if not KITS_DIR.exists():
        print(f"{ERR} no kits/ directory at {KITS_DIR}")
        return 2

    kits = sorted(
        (Kit(p) for p in KITS_DIR.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))),
        key=lambda k: (k.order, k.slug),
    )
    if not kits:
        print(f"{WARN} no kits found yet — add kits/<slug>/ with DESIGN.md + tokens.css")

    # gallery position is derived, so inserting a kit never means renumbering the rest
    for i, k in enumerate(kits, 1):
        k.seq = i
        declared = str(k.meta.get("index") or "").strip()
        if declared and declared.lstrip("0") != str(i).lstrip("0"):
            k.warnings.append(
                f"kit.json index {declared!r} is stale — the gallery number is derived "
                f"from order (now {i:02d}); the field is ignored"
            )

    if args.only:
        known = {k.slug for k in kits}
        unknown = [s for s in args.only if s not in known]
        if unknown:
            print(f"{ERR} no such kit(s): {', '.join(unknown)}")
            return 2
    todo = [k for k in kits if not args.only or k.slug in args.only]

    # Stylesheets first: a stray brace renders "fine" in a browser (it is discarded) and breaks a
    # real parser, so it cannot be caught by looking at the page.
    sheets = sorted(TPL.glob("*.css")) + sorted(KITS_DIR.glob("*/tokens.css"))
    print(f"\n▸ stylesheets ({len(sheets)})")
    css_errors = lint_css(sheets)
    if not css_errors:
        print(f"  {OK} {len(sheets)} stylesheets balanced")

    stale: list[str] = []
    lint_errors = 0

    for kit in todo:
        kit.check_tokens()
        print(f"\n▸ {kit.slug}  ({kit.name})")
        for p in kit.problems:
            print(f"  {ERR} {p}")
        for w in kit.warnings:
            mark = ERR if w.startswith("token contract") else WARN
            print(f"  {mark} {w}")
        if kit.optional_used:
            print(f"  · optional: {', '.join(kit.optional_used)}")

        if write_if_changed(kit.dir / "index.html", kit.lab_html(), args.check):
            print(f"  {OK} lab html")
        else:
            stale.append(f"kits/{kit.slug}/index.html")
            print(f"  {ERR} lab html stale")

        if write_if_changed(kit.dir / "DESIGN.html", kit.design_page_html(), args.check):
            print(f"  {OK} spec page (DESIGN.html)")
        else:
            stale.append(f"kits/{kit.slug}/DESIGN.html")
            print(f"  {ERR} spec page stale")

        if not args.no_export and not args.check:
            for line in export_all(kit):
                print(f"  {line}")
            exported = [n for n in ("tokens.json", "tailwind.theme.json", "theme.css") if (kit.dir / n).exists()]
            if exported:
                print(f"  {OK} exports: {', '.join(exported)}")

        if not args.no_lint and not args.check:
            findings = lint_kit(kit)
            if not findings:
                print(f"  {OK} DESIGN.md lint clean")
            for line in findings:
                print(f"  {line}")
                if line.startswith(ERR):
                    lint_errors += 1

    if args.only:
        print(f"\n{OK} built {len(todo)} kit(s) only — the shared gallery, manifest and picker "
              f"tables are left to the aggregating run")
        return 1 if (lint_errors or css_errors) else 0

    # ---------------------------------------------------------------- gallery
    font_links = "\n".join(
        f'<link href="{k.fonts_url}" rel="stylesheet">' for k in kits if k.fonts_url
    )
    cards = "\n".join(k.gallery_card() for k in kits) or (
        '    <p class="g-tagline">No kits yet. Add <code>kits/&lt;slug&gt;/</code> '
        "with DESIGN.md + tokens.css and re-run <code>python tools/build.py</code>.</p>"
    )
    # Filter chips are derived from the facets actually in use — a hardcoded list silently rots
    # as kits are added (it did: the first chip set only covered the first seven kits).
    #
    # They used to be one flat row over 118 free-form tags, most of which appeared exactly once: a
    # thesaurus, not a filter. Four closed vocabularies replace it, one row each, and each row filters
    # independently — "1980s + marketing" is a question the flat row could not ask. Every value is
    # shown however rare: the vocabulary is closed, so nothing here can rot, and hiding a value would
    # leave the kits carrying it unfindable by the one word that describes them.
    facet_counts: dict[str, dict[str, int]] = {f: {} for f in FACETS}
    for k in kits:
        for facet, values in k.facets.items():
            for v in values:
                facet_counts[facet][v] = facet_counts[facet].get(v, 0) + 1
    chips: list[str] = []
    for facet in FACETS:
        counts = facet_counts[facet]
        if not counts:
            continue
        values = sorted(counts, key=lambda v: (-counts[v], v))
        if facet == "tone":  # dark first: it is the majority, and the pair should not reorder itself
            values = [v for v in ("dark", "light") if v in counts] + [
                v for v in values if v not in ("dark", "light")
            ]
        buttons = [
            f'<button class="g-chip" data-facet="{facet}" data-value="any" '
            f'aria-pressed="true">any</button>'
        ]
        buttons += [
            f'<button class="g-chip" data-facet="{facet}" data-value="{html.escape(v, quote=True)}"'
            f' aria-pressed="false">{html.escape(v)} <b>{counts[v]}</b></button>'
            for v in values
        ]
        chips.append(
            f'<div class="g-facet" data-row="{facet}">'
            f'<span class="g-facet-label">{FACET_LABELS[facet]}</span>'
            f'<div class="g-facet-chips">'
            + "".join(buttons)
            + "</div></div>"
        )
    filters = "\n".join("    " + c for c in chips)

    gallery = read(TPL / "gallery.html")
    gallery = (
        gallery.replace("{{FONT_LINKS}}", font_links)
        .replace("{{CARDS}}", cards)
        .replace("{{FILTERS}}", filters)
        .replace("{{KIT_COUNT}}", str(len(kits)))
        .replace("{{TOKEN_COUNT}}", str(len(REQUIRED_TOKENS)))
    )
    # Pages must serve the repo verbatim: Jekyll rewrites front-matter .md files into .html,
    # which is why every "DESIGN.md" link used to 404. The marker is generated so it cannot rot.
    if write_if_changed(ROOT / ".nojekyll", "", args.check):
        print(f"{OK} .nojekyll (Pages serves files verbatim)")
    else:
        stale.append(".nojekyll")
        print(f"{ERR} .nojekyll missing — raw .md links will 404 on Pages")

    if write_if_changed(ROOT / "index.html", gallery, args.check):
        print(f"\n{OK} gallery index.html ({len(kits)} kits)")
    else:
        stale.append("index.html")
        print(f"\n{ERR} gallery index.html is stale")

    manifest = {
        "generated_by": "tools/build.py",
        "contract_version": 1,
        "kit_count": len(kits),
        "required_tokens": REQUIRED_TOKENS,
        "kits": [k.manifest_entry() for k in kits],
    }
    manifest_text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    if write_if_changed(ROOT / "manifest.json", manifest_text, args.check):
        print(f"{OK} manifest.json")
    else:
        stale.append("manifest.json")
        print(f"{ERR} manifest.json is stale")

    # the agent-facing picker table is generated too, so "hand it to another AI agent"
    # cannot go stale the moment a kit is added
    table = picker_table(kits)
    for doc in ("AGENTS.md", "README.md"):
        if inject_block(ROOT / doc, "KITS", table, args.check):
            print(f"{OK} {doc} kit table")
        else:
            stale.append(doc)
            print(f"{ERR} {doc} kit table is stale")

    print(f"\nmanifest digest {sha(manifest_text)} · kits {len(kits)}")
    if args.check and stale:
        print(f"{ERR} stale generated files: {', '.join(stale)} — run: python tools/build.py")
        return 1
    if css_errors:
        print(f"{ERR} {css_errors} unbalanced stylesheet(s) — a real parser will refuse them")
        return 1
    if lint_errors:
        print(f"{ERR} {lint_errors} lint error(s) — fix before shipping")
        return 1
    print(f"{OK} done")
    return 0


if __name__ == "__main__":
    sys.exit(main())
