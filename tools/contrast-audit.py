#!/usr/bin/env python3
"""Contrast audit for a design kit's tokens.css.

    python scripts/contrast-audit.py kits/<slug>

Grades every text pair against every ground it can actually sit on, including the grounds a
naive checker misses:

* a translucent tint (--accent-soft) COMPOSITED over its backdrop, not the tint's declared RGB
  and not the solid underneath it;
* every stop of a gradient ground (--bg, since it has no background-color at all);
* the label ON the accent fill (--text-invert on --accent);
* the token that is MISSING: a kit with no --accent-ink is using its fill colour as a label, which
  is reported rather than skipped.

Exit 0 when clean, 1 when a pair fails. This is the token-level half of verification; the
browser harness is the other half, and it samples the RENDERED pixel, which is the only thing
that is right for both a mid-page gradient band and a nested translucent stack.
"""
import re
import sys
from pathlib import Path

HEX = re.compile(r"#[0-9a-fA-F]{6,8}")

# graded against every ground the token can land on
TARGETS = {"text": 7.0, "text-muted": 4.5, "text-dim": 4.55, "accent-ink": 4.5,
           "ok": 4.5, "warn": 4.5, "danger": 4.5, "info": 4.5}
# graded against ONE specific partner instead of the grounds: the label on the fill
PAIRS = {"text-invert": ("--accent", 4.5)}
# graphical objects (WCAG 1.4.11) — these are never text, so 3:1 is the right bar, not 4.5:1
GRAPHICAL = {"focus-ring": 3.0, "accent-2": 3.0}


def parse_vars(css: str) -> dict:
    """Quote/paren-aware scan. A value may legitimately contain ';' (any data: URI does:
    data:image/svg+xml;base64,...) so a naive `[^;]+` truncates it and mis-reports."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out, pos, rx = {}, 0, re.compile(r"(--[a-zA-Z0-9_-]+)\s*:\s*")
    while True:
        m = rx.search(css, pos)
        if not m:
            return out
        depth, quote, i, start = 0, "", m.end(), m.end()
        while i < len(css):
            c = css[i]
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
                break
            i += 1
        out[m.group(1)] = " ".join(css[start:i].split())
        pos = i + 1


def lum(hexstr: str) -> float:
    h = hexstr.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) < 6:
        return 0.0
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a: str, b: str) -> float:
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def alpha_of(value: str):
    """(r, g, b, a) for rgba() or #RRGGBBAA, else None."""
    m = re.match(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:[,/\s]+([\d.]+))?\s*\)", value)
    if m:
        return tuple(float(m.group(i)) for i in (1, 2, 3)) + (float(m.group(4)) if m.group(4) else 1.0,)
    m = re.fullmatch(r"#([0-9a-fA-F]{8})", value.strip())
    if m:
        h = m.group(1)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (int(h[6:8], 16) / 255,)
    return None


def composite(fg, bg: str) -> str:
    r, g, b, a = fg
    k = [int(bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(round(c * a + k2 * (1 - a)) for c, k2 in zip((r, g, b), k))


def grounds(v: dict) -> list:
    """Every colour a text token can end up on: solids, gradient stops, and each of those with
    --accent-soft composited over it."""
    solids = []
    for name in ("--surface", "--surface-2", "--bg-2"):
        val = v.get(name, "").strip()
        if re.fullmatch(r"#[0-9a-fA-F]{6}", val):
            solids.append((name, val))
    bg = v.get("--bg", "")
    stops = re.findall(r"#[0-9a-fA-F]{6}", bg)
    for i, stop in enumerate(stops):
        solids.append(("--bg" if len(stops) == 1 else f"--bg[{i}]", stop))
    soft = alpha_of(v.get("--accent-soft", ""))
    out = []
    for name, s in solids:
        out.append((name, s))
        if soft:
            # the tint is NOT the ground: it has to be composited over what sits behind it
            out.append((name + "+soft", composite(soft, s)))
    return out


def grade(value: str, target: float, gs: list):
    a = alpha_of(value)
    worst, where = 999.0, ""
    for gname, g in gs:
        fg = composite(a, g) if (a and a[3] < 1) else value.strip()
        r = ratio(fg, g)
        if r < worst:
            worst, where = r, gname
    return worst, where


def build_checks(v: dict):
    checks = []
    for tok, target in TARGETS.items():
        value, note = v.get("--" + tok), ""
        if not value and tok == "accent-ink":
            # check the fallback BEFORE skipping: a missing --accent-ink means the FILL colour is
            # being used as a label. Skipping it silently hides the defect that matters most.
            value = v.get("--accent", "")
            note = "  <- FALLBACK: no --accent-ink, the fill is used as a label"
        if not value or not HEX.fullmatch(value.strip()):
            continue
        checks.append(("--" + tok, value, target, note, None))
    for tok, (partner, target) in PAIRS.items():
        value, pv = v.get("--" + tok), v.get(partner)
        if value and pv and HEX.fullmatch(value.strip()) and HEX.fullmatch(pv.strip()):
            checks.append(("--" + tok, value, target, f"  on {partner}", [(partner, pv.strip())]))
    for tok, target in GRAPHICAL.items():
        value = v.get("--" + tok)
        if value and HEX.fullmatch(value.strip()):
            checks.append(("--" + tok, value, target, "  (graphical: 3:1, never text)", None))
    return checks


def main(path: str) -> int:
    tokens = Path(path)
    if tokens.is_dir():
        tokens = tokens / "tokens.css"
    v = parse_vars(tokens.read_text(encoding="utf-8"))
    gs = grounds(v)
    rows, fails = [], 0
    for name, value, target, note, override in build_checks(v):
        worst, where = grade(value, target, override if override else gs)
        ok = worst >= target
        fails += 0 if ok else 1
        rows.append(f"  {name:14} {value.strip():9} worst {worst:5.2f}:1 (need {target})  "
                    f"{'ok  ' if ok else 'FAIL'} on {where}{note}")
    print("\n".join(rows) or "  no gradeable tokens found")
    print(f"\n  {len(rows)} pairs checked against {len(gs)} grounds, {fails} failing")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
