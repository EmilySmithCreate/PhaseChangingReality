"""Build the page "Rules, math and particle chart" (2 January 2027, UTC).

The owner asked for one up-to-date page with the rules, the math and the particle chart, with diagrams.
This script writes `docs/pages/rules_math_particle_chart.html`. It holds no new fact: every statement is
from the record (`HYPOTHESIS.md`, `STATE.md`, `GLOSSARY.md`, the rulebook update of 31 December with the
corrections of 1 and 2 January). The diagrams of rings are drawn from the lattice's own points, through
`sandbox/tape24.py`, and every turn named on them is read from that module, not from memory. The
arithmetic shown is recomputed here and must agree with the record's figures, or the script stops.

On her word of 2 January 2027 ("just focused on the body, dark should mostly be a dif artifact") the two
sections on dark matter are built as a page of their own, `docs/pages/dark_matter_on_the_faces.html`, from
`dark_page_template.html` with this page's style sheet. The drawings of the tape as a ribbon are in
`tape_figures.py`, beside this script.

usage: python -B docs/pages/build_rules_page.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "sandbox"))
sys.path.insert(0, str(HERE))
import tape24 as T  # noqa: E402
import tape_figures as TF  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
U = (2, 1, 1)
ORIGIN = (0, 0, 0)
MINUS = "\u2212"


def num(x, places=2):
    s = f"{x:,.{places}f}"
    return s.replace("-", MINUS)


# ------------------------------------------------------------------ arithmetic, checked against the record
COIL = 6.9315
PART = COIL / 16
assert abs(PART - 0.4332) < 5e-5
PROTON, NEUTRON, PION, RHO = 938.27208816, 939.5654205, 139.57039, 775.26


def coils_for(weight, parts):
    return (weight - parts * PART) / COIL


assert f"{coils_for(PROTON, 17):.2f}" == "134.30"
assert f"{coils_for(NEUTRON, 22):.3f}" == "134.175"
assert f"{coils_for(PION, 13):.2f}" == "19.32"
assert round(coils_for(RHO, 13)) == 111
assert [f"{17 * PART + n * COIL:.2f}" for n in (133, 135)] == ["929.25", "943.12"]
assert [f"{13 * PART + n * COIL:.2f}" for n in (18, 20)] == ["130.40", "144.26"]
assert f"{17 * PART:.2f}" == "7.36" and f"{22 * PART:.2f}" == "9.53" and f"{13 * PART:.2f}" == "5.63"
assert f"{5 * PART:.2f}" == "2.17"

# ------------------------------------------------------------------ the twelve kinds of way on, from the module
SHORT = {6: "straight on", 5: "tight turn", 4: "quarter turn, color kept", 3: "half turn",
         2: "half turn, color kept", 1: "quarter turn, color changed", -1: "wide bend",
         -2: "half turn, color kept", -3: "fold", -4: "half turn, color kept", -5: "half turn",
         -6: "straight back"}
kinds = []
for d in sorted(SHORT, reverse=True):
    ws = [w for w in T.V if T.dot(U, w) == d]
    bend = math.degrees(math.acos(d / 6))
    if d == -6:
        end = "by convention (see the closing rule)"
    else:
        _, size, hand = T.WAY[(U, ws[0])]
        if size in ("A", "B", "C"):
            end = f"{abs(T.degrees(T.Z[(U, ws[0])])):.3f}\u00b0, either hand (size {size})"
        elif size == "half":
            end = "half a turn"
        else:
            end = "nothing"
    orders = {T.rot_order(T.CARRY[(U, w)]) for w in ws}
    assert len(orders) == 1
    kinds.append((d, SHORT[d], bend, end, len(ws), orders.pop()))
assert sum(k[4] for k in kinds) == 24
# the cube's 24 turns: 1 that moves nothing, 8 thirds, 6 quarters, 9 halves; the thirds are the three kinds
# drawn heavy (tight turn, wide bend, fold)
CUBE_TURN = {1: "nothing", 3: "a third", 4: "a quarter", 2: "a half"}
assert {o: sum(k[4] for k in kinds if k[5] == o) for o in CUBE_TURN} == {1: 1, 3: 8, 4: 6, 2: 9}
assert sorted(k[0] for k in kinds if k[5] == 3) == [-3, -1, 5]
assert {o: sum(1 for k in kinds if k[5] == o) for o in CUBE_TURN} == {1: 1, 3: 3, 4: 2, 2: 6}
assert [k[4] for k in kinds] == [1, 2, 2, 2, 1, 4, 4, 1, 2, 2, 2, 1]

# ------------------------------------------------------------------ rings for the drawings, read from the module
LETTER = {6: "S", 4: "q", 3: "h", 2: "h", 1: "q", -1: "W", -2: "h", -3: "F", -4: "h", -5: "h"}


def turn_label(v, w):
    d, _, hand = T.WAY[(v, w)]
    if d == 5:
        return "R" if hand > 0 else "L"
    return LETTER[d]


def describe(steps, closed):
    pairs = T.turns_of(steps) if closed else [(steps[i], steps[i + 1]) for i in range(len(steps) - 1)]
    names = {"R": "right-handed tight turn", "L": "left-handed tight turn", "F": "fold", "W": "wide bend",
             "S": "straight step", "h": "half turn", "q": "quarter turn"}
    count = {}
    for v, w in pairs:
        key = turn_label(v, w)
        count[key] = count.get(key, 0) + 1
    out = []
    for key in ("R", "L", "F", "W", "h", "q", "S"):
        if key in count:
            n = count[key]
            out.append(f"{n} {names[key]}{'s' if n != 1 else ''}")
    return ", ".join(out)


tri = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
tri2 = [s for s in tri for _ in range(2)]
four = None
for a in T.V:
    for b in T.V:
        for c in T.V:
            r = [U, a, b, c]
            pts, end = T.points_of(r)
            if end == ORIGIN and len(set(pts)) == 4 and all(T.dot(x, y) == -1 for x, y in T.turns_of(r)):
                four = four or r
coil = [(2, 1, 1), (1, 2, 1), (1, 1, 2)] * 2 + [(2, 1, 1)]
half = [(2, 1, 1), (-2, -1, 1), (-2, -1, -1), (-1, -2, -1), (-1, -1, -2)]
ten = half + [T.neg(v) for v in half]

for ring in (tri, tri2, four, ten):
    pts, end = T.points_of(ring)
    assert end == ORIGIN and len(set(pts)) == len(pts) and T.closes_as_tape(ring)
assert [T.dot(a, b) for a, b in T.turns_of(tri)] == [-3, -3, -3]
assert sorted(T.dot(a, b) for a, b in T.turns_of(tri2)) == [-3, -3, -3, 6, 6, 6]
assert all(T.WAY[(coil[i], coil[i + 1])][0] == 5 for i in range(6))
assert len({T.WAY[(coil[i], coil[i + 1])][2] for i in range(6)}) == 1


def ring_svg(steps, closed, label):
    """One ring or stretch, drawn from its points: looked at along the direction in which it is thinnest."""
    pts = [ORIGIN]
    for s in steps:
        pts.append(T.add(pts[-1], s))
    P = np.array(pts[:-1] if closed else pts, dtype=float)
    n = len(P)
    C = P - P.mean(axis=0)
    _, _, vt = np.linalg.svd(C, full_matrices=False)
    xy = C @ vt[:2].T
    depth = C @ vt[2] if vt.shape[0] > 2 else np.zeros(n)
    W, H, pad = 240, 200, 34
    span = max(np.ptp(xy[:, 0]), np.ptp(xy[:, 1]), 1e-9)
    k = min((W - 2 * pad) / max(np.ptp(xy[:, 0]), 1e-9), (H - 2 * pad) / max(np.ptp(xy[:, 1]), 1e-9))
    k = min(k, (W - 2 * pad) / span * 1.6)
    cx, cy = (xy[:, 0].max() + xy[:, 0].min()) / 2, (xy[:, 1].max() + xy[:, 1].min()) / 2
    X = W / 2 + (xy[:, 0] - cx) * k
    Y = H / 2 - (xy[:, 1] - cy) * k
    segs = []
    m = n if closed else n - 1
    dmin, dmax = depth.min(), depth.max()
    for i in range(m):
        j = (i + 1) % n
        dz = (depth[i] + depth[j]) / 2
        near = 0.5 if dmax - dmin < 1e-9 else (dz - dmin) / (dmax - dmin)
        slot = "xyz".index(T.color(steps[i])) + 1
        segs.append((near, i, j, slot))
    segs.sort()
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}">']
    for near, i, j, slot in segs:
        out.append(f'<line x1="{X[i]:.1f}" y1="{Y[i]:.1f}" x2="{X[j]:.1f}" y2="{Y[j]:.1f}" '
                   f'stroke="var(--series-{slot})" stroke-width="3.5" stroke-linecap="round" '
                   f'opacity="{0.55 + 0.45 * near:.2f}"><title>step {i + 1}: {fmt_step(steps[i])}, '
                   f'color {T.color(steps[i])}</title></line>')
    mx, my = X.mean(), Y.mean()
    for i in range(n):
        out.append(f'<circle cx="{X[i]:.1f}" cy="{Y[i]:.1f}" r="4" fill="currentColor" '
                   f'stroke="var(--surface)" stroke-width="2"/>')
    for i in range(n):
        if closed:
            lab = turn_label(steps[i - 1], steps[i])
        elif 0 < i < n - 1:
            lab = turn_label(steps[i - 1], steps[i])
        else:
            continue
        ox, oy = X[i] - mx, Y[i] - my
        if closed or 0 < i < n - 1:
            a, b = (i - 1) % n, (i + 1) % n
            ux, uy = X[a] - X[i], Y[a] - Y[i]
            vx, vy = X[b] - X[i], Y[b] - Y[i]
            lu, lv = math.hypot(ux, uy) or 1.0, math.hypot(vx, vy) or 1.0
            bx, by = -(ux / lu + vx / lv), -(uy / lu + vy / lv)
            if math.hypot(bx, by) > 0.25:
                ox, oy = bx, by
        r = math.hypot(ox, oy) or 1.0
        out.append(f'<text x="{X[i] + 14 * ox / r:.1f}" y="{Y[i] + 14 * oy / r + 4:.1f}" text-anchor="middle" '
                   f'font-size="12" fill="currentColor">{lab}</text>')
    out.append("</svg>")
    return "\n".join(out)


def fmt_step(s):
    return "(" + ", ".join(str(c).replace("-", MINUS) for c in s) + ")"


def steps_text(steps):
    return " ".join(fmt_step(s) for s in steps)


PANELS = [
    (tri, True, "Three folds",
     "The record's ring for an electron. Three steps, flat, and no coil in it."),
    (tri2, True, "The same ring, each step taken twice",
     "Twice the size, the same three folds, three straight steps between them. The ledger gives both the "
     "same weight: nothing in the rules picks the size."),
    (four, True, "Four wide bends",
     "The record's ring for a neutrino: four steps, the bends alternating in hand."),
    (coil, False, "Two whole turns of tight coil, one hand",
     "Not a loop. Tight turns wind along one corner line of the cube, three steps a turn, and never turn "
     "back. One whole turn is a coil; holding a quark's twist it is that quark's curl."),
    (ten, True, "One whole turn of each hand",
     "Ten steps. The smallest loop that is its own image through its middle point with a whole turn of "
     "tight coil on each half: a place for a quark and an antiquark."),
]
panels_html = []
for steps, closed, title, text in PANELS:
    panels_html.append(
        '<figure class="ring">' + ring_svg(steps, closed, title + ": " + describe(steps, closed)) +
        f'<figcaption><strong>{title}.</strong> {text} <span class="turns">Turns: {describe(steps, closed)}.</span>'
        f'<span class="steps">{steps_text(steps)}</span></figcaption></figure>')
FIG_RINGS = "\n".join(panels_html)

# ------------------------------------------------------------------ figure: one step in its box
def box_svg():
    def p(x, y, z):
        return (44 + 82 * x + 36 * y, 150 - 70 * z - 24 * y)

    def line(a, b, cls=""):
        (x1, y1), (x2, y2) = p(*a), p(*b)
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {cls}/>'

    thin = 'stroke="currentColor" stroke-width="1" opacity="0.55"'
    faint = 'stroke="currentColor" stroke-width="1" opacity="0.28"'
    out = ['<svg viewBox="0 0 320 190" role="img" aria-label="One step is the long diagonal of a box two cubes '
           'long, from one corner to the corner farthest from it">']
    out.append('<defs><marker id="arr-step" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="12" '
               'markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
               'fill="var(--accent)"/></marker></defs>')
    for y in (0, 1):
        for z in (0, 1):
            out.append(line((0, y, z), (2, y, z), thin))
    for x in (0, 1, 2):
        style = faint if x == 1 else thin
        for z in (0, 1):
            out.append(line((x, 0, z), (x, 1, z), style))
        for y in (0, 1):
            out.append(line((x, y, 0), (x, y, 1), style))
    (x1, y1), (x2, y2) = p(0, 0, 0), p(2, 1, 1)
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2 - 5:.1f}" y2="{y2 + 3:.1f}" stroke="var(--accent)" '
               f'stroke-width="3" stroke-linecap="round" marker-end="url(#arr-step)"/>')
    out.append(f'<circle cx="{x1}" cy="{y1}" r="4" fill="currentColor"/>')
    out.append(f'<circle cx="{x2}" cy="{y2}" r="4" fill="currentColor"/>')
    tx, ty = p(1, 0, 0)
    out.append(f'<text x="{tx}" y="{ty + 17}" text-anchor="middle" font-size="12" fill="currentColor">2</text>')
    tx, ty = p(2, 0.5, 0)
    out.append(f'<text x="{tx + 10}" y="{ty + 6}" text-anchor="start" font-size="12" fill="currentColor">1</text>')
    tx, ty = p(2, 1, 0.5)
    out.append(f'<text x="{tx + 9}" y="{ty + 4}" text-anchor="start" font-size="12" fill="currentColor">1</text>')
    out.append(f'<text x="{(x1 + x2) / 2 - 14:.1f}" y="{(y1 + y2) / 2 - 10:.1f}" text-anchor="end" font-size="12" '
               f'fill="currentColor">the step (2, 1, 1)</text>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ figures: ways to count dark against ordinary
# Her words of 2 January 2027: "draw me a few options, dont tell the counts, I will tell you witch to count
# and why." Each drawing shows ONE example of each kind and the frame it is counted in. No drawing shows
# every diagonal, and nothing here computes or prints a count.
def count_svg(kind):
    def p(x, y, z):
        return (44 + 82 * x + 36 * y, 150 - 70 * z - 24 * y)

    def line(a, b, style):
        (x1, y1), (x2, y2) = p(*a), p(*b)
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>'

    thin = 'stroke="currentColor" stroke-width="1" opacity="0.55"'
    faint = 'stroke="currentColor" stroke-width="1" opacity="0.28"'
    dashed = 'stroke="currentColor" stroke-width="1" opacity="0.5" stroke-dasharray="4 4"'
    dark = 'stroke="var(--series-2)" stroke-width="3.5" stroke-linecap="round"'
    ordinary = 'stroke="var(--series-1)" stroke-width="3.5" stroke-linecap="round"'
    xs = (0, 1) if kind == "C" else (0, 1, 2)
    xmax = xs[-1]
    width = 240 if kind == "C" else 320
    labels = {
        "A": "A box of two cubes. Counted: the diagonals on every square face of the two cubes, the wall "
             "between them included, against the long diagonals of the box",
        "B": "A box of two cubes. Counted: the diagonals on the outside square faces only, the wall between "
             "the cubes left out, against the long diagonals of the box",
        "C": "One cube. Counted: the diagonals on its faces against its own diagonals through the middle",
        "D": "One point. Counted: the face diagonals that leave it against the box diagonals that leave it",
    }
    out = [f'<svg viewBox="0 0 {width} 190" role="img" aria-label="{labels[kind]}">']
    frame = faint if kind == "D" else thin
    for y in (0, 1):
        for z in (0, 1):
            out.append(line((0, y, z), (xmax, y, z), frame))
    for x in xs:
        style = frame if x in (0, xmax) else None
        for z in (0, 1):
            if style:
                out.append(line((x, 0, z), (x, 1, z), style))
        for y in (0, 1):
            if style:
                out.append(line((x, y, 0), (x, y, 1), style))
    if kind in ("A", "B", "D"):
        wall = [p(1, 0, 0), p(1, 1, 0), p(1, 1, 1), p(1, 0, 1)]
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in wall)
        if kind == "A":
            out.append(f'<polygon points="{pts}" fill="var(--series-2)" fill-opacity="0.16" stroke="currentColor" '
                       f'stroke-width="1" opacity="0.8"/>')
        else:
            out.append(f'<polygon points="{pts}" fill="none" {dashed if kind == "B" else faint}/>')
    # one example of each kind
    if kind == "C":
        out.append(line((0, 0, 0), (1, 0, 1), dark))
        out.append(line((0, 0, 1), (1, 1, 0), ordinary))
    elif kind == "D":
        out.append(line((0, 0, 0), (1, 0, 1), dark))
        out.append(line((0, 0, 0), (2, 1, 1), ordinary))
        cx, cy = p(0, 0, 0)
        for dx, dy in ((-20, 6), (-14, -16), (-4, 22), (-22, -6)):
            out.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + dx}" y2="{cy + dy}" {dashed}/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="currentColor"/>')
    else:
        out.append(line((0, 0, 0), (1, 0, 1), dark))
        out.append(line((0, 0, 1), (2, 1, 0), ordinary))
    out.append("</svg>")
    return "\n".join(out)


COUNT_PANELS = [
    ("A", "One box, every face of its two cubes",
     "Dark: the diagonals on every square face of the two cubes, the wall between them included (shaded). "
     "Ordinary: the long diagonals of the box."),
    ("B", "One box, outside faces only",
     "Dark: the diagonals on the square faces on the outside of the box; the wall between the cubes is left "
     "out (dashed). Ordinary: the long diagonals of the box."),
    ("C", "One cube",
     "Dark: the diagonals on the cube's faces. Ordinary: the cube's own diagonals, corner to opposite corner "
     "through its middle."),
    ("D", "From one point",
     "Dark: the face diagonals that leave one point. Ordinary: the box diagonals, the steps, that leave it. "
     "Every diagonal has two ends, so this is the same ratio as sharing out all of space."),
]
# Her picks of 2 January 2027: B and D, "each counts as one". The counts are from
# sandbox/dark_ordinary_count_look.py (their home; two runs kept), not recomputed here.
PICKED = {
    "B": "20 face diagonals against 4 long diagonals: five to one.",
    "D": "12 against 24: one to two.",
}
FIG_COUNT = "\n".join(
    '<figure class="ring">' + count_svg(k) + f'<figcaption><strong>{k}. {title}.</strong> {text} '
    f'<strong>{PICKED[k]}</strong></figcaption></figure>'
    for k, title, text in COUNT_PANELS if k in PICKED)


# ------------------------------------------------------------------ figure: the twelve kinds as a fan of bends
def fan_svg():
    cx, cy, R = 270, 262, 150
    out = ['<svg viewBox="0 0 540 300" role="img" aria-label="The twelve kinds of way on, drawn as the bend '
           'between the old step and the new, from 0 degrees for straight on to 180 degrees for straight back. '
           'The three kinds drawn heavy and blue are the ones where the cube turns by a third of a turn">']
    out.append('<defs><marker id="arr-fan" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="12" '
               'markerHeight="12" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
               'fill="currentColor"/></marker></defs>')
    out.append(f'<line x1="{cx - 210}" y1="{cy}" x2="{cx - 6}" y2="{cy}" stroke="currentColor" stroke-width="3" '
               f'stroke-linecap="round" marker-end="url(#arr-fan)"/>')
    out.append(f'<text x="{cx - 206}" y="{cy + 20}" font-size="12" fill="currentColor">the old step</text>')
    named = {5: ("tight turn", "start", 16, 4), -1: ("wide bend", "middle", 0, -8), -3: ("fold", "end", -10, -2)}
    for d, name, bend, _, ways, _order in kinds:
        a = math.radians(bend)
        ex, ey = cx + R * math.cos(a), cy - R * math.sin(a)
        if d == -6:
            out.append(f'<path d="M{cx} {cy - 9} L{cx - 150} {cy - 9}" stroke="currentColor" stroke-width="1.5" '
                       f'stroke-dasharray="6 4" fill="none" opacity="0.7"/>')
            out.append(f'<text x="{cx - 150}" y="{cy - 16}" font-size="12" fill="currentColor" '
                       f'text-anchor="start">{MINUS}6 straight back</text>')
            continue
        hot = d in named
        stroke = "var(--accent)" if hot else "currentColor"
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{stroke}" '
                   f'stroke-width="{3 if hot else 1.5}" stroke-linecap="round" opacity="{1 if hot else 0.6}">'
                   f'<title>{name}: the path bends {bend:.1f} degrees; {ways} of the 24</title></line>')
        lx, ly = cx + (R + 17) * math.cos(a), cy - (R + 17) * math.sin(a) + 4
        if d == 6:
            out.append(f'<text x="{ex + 8:.1f}" y="{cy + 4}" font-size="12" fill="currentColor">6 straight on</text>')
            continue
        out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-size="12" text-anchor="middle" '
                   f'fill="currentColor">{str(d).replace("-", MINUS)}</text>')
        if hot:
            text, anchor, dx, dy = named[d]
            nx, ny = cx + (R + 40) * math.cos(a) + dx, cy - (R + 40) * math.sin(a) + dy
            out.append(f'<text x="{nx:.1f}" y="{ny:.1f}" font-size="12.5" font-weight="600" text-anchor="{anchor}" '
                       f'fill="currentColor">{text}, {bend:.1f}\u00b0</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="currentColor"/>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ figure: the ladder
def ladder_svg():
    rows = [(0, 16, "bare coil"), (1, 9, "down quark"), (2, 4, "up quark"), (3, 1, "electron"), (4, 0, "neutrino")]
    base, scale, w = 168, 7.6, 24
    out = ['<svg viewBox="0 0 470 232" role="img" aria-label="The ladder: a curl holding 0, 1, 2, 3 or 4 thirds '
           'of twist weighs 16, 9, 4, 1 or 0 parts">']
    out.append(f'<line x1="30" y1="{base}" x2="450" y2="{base}" stroke="var(--axis)" stroke-width="1"/>')
    for i, (t, parts, name) in enumerate(rows):
        x = 70 + i * 86
        h = parts * scale
        if parts:
            r = min(4, h / 2)
            out.append(f'<path d="M{x - w / 2} {base} V{base - h + r} Q{x - w / 2} {base - h} {x - w / 2 + r} '
                       f'{base - h} H{x + w / 2 - r} Q{x + w / 2} {base - h} {x + w / 2} {base - h + r} V{base} z" '
                       f'fill="var(--series-1)"><title>{t} thirds of twist ({name}): {parts} parts, '
                       f'{parts * PART:.2f} MeV</title></path>')
        out.append(f'<text x="{x}" y="{base - h - 8}" text-anchor="middle" font-size="13" font-weight="600" '
                   f'fill="currentColor">{parts}</text>')
        out.append(f'<text x="{x}" y="{base + 19}" text-anchor="middle" font-size="12" '
                   f'fill="currentColor">{t} third{"s" if t != 1 else ""}</text>')
        out.append(f'<text x="{x}" y="{base + 36}" text-anchor="middle" font-size="12" '
                   f'fill="var(--ink-2)">{name}</text>')
    out.append('<text x="30" y="22" font-size="12" fill="var(--ink-2)">parts of weight</text>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ figures: a hydrogen atom on her bookkeeping
# Her words of 2 January 2027: "box has four long diagonals and a hydrogen atom has four curls: draw the
# hydrogen using my book keeping?" The numbers are checked in sandbox/hydrogen_ledger_look.py (their home).
HYDROGEN = [("up", "u", 2), ("up", "u", 2), ("down", "d", -1), ("electron", "e", -3)]  # thirds of twist, signed
assert sum(t for _, _, t in HYDROGEN) == 0
assert [(4 - abs(t)) ** 2 for _, _, t in HYDROGEN] == [4, 4, 9, 1]
assert f"{18 * PART:.2f}" == "7.80"


def hydrogen_ledger_svg():
    x0, seg, gap, top, pitch, h = 96, 30, 3, 34, 42, 22
    out = ['<svg viewBox="0 0 340 228" role="img" aria-label="A hydrogen atom on the bookkeeping: four curls of '
           'four thirds each. The two ups hold two thirds of twist and weigh 4 parts each, the down holds one '
           'third and weighs 9, the electron holds three and weighs 1: 18 parts in all">']
    ink2 = 'font-size="11" fill="var(--ink-2)"'
    out.append(f'<text x="12" y="20" {ink2}>curl</text>')
    out.append(f'<text x="{x0}" y="20" {ink2}>its four thirds</text>')
    out.append(f'<text x="240" y="20" {ink2}>left</text>')
    out.append(f'<text x="326" y="20" text-anchor="end" {ink2}>parts</text>')
    for i, (name, letter, t) in enumerate(HYDROGEN):
        y = top + i * pitch
        left = 4 - abs(t)
        sign = "+" if t > 0 else MINUS
        out.append(f'<g><title>{name}: {sign}{abs(t)}/3 of twist cancels {abs(t)} of its four thirds; {left} left, '
                   f'{left * left} parts, {left * left * PART:.2f} MeV</title>')
        out.append(f'<text x="12" y="{y + 10}" font-size="13" font-weight="600" fill="currentColor">{name} '
                   f'({letter})</text>')
        out.append(f'<text x="12" y="{y + 25}" {ink2}>twist {sign}{abs(t)}/3</text>')
        for k in range(4):
            x = x0 + k * (seg + gap)
            if k < left:
                out.append(f'<rect x="{x}" y="{y}" width="{seg}" height="{h}" rx="3" fill="var(--series-1)"/>')
            else:
                out.append(f'<rect x="{x + 0.75}" y="{y + 0.75}" width="{seg - 1.5}" height="{h - 1.5}" rx="3" '
                           f'fill="none" stroke="currentColor" stroke-width="1.5" opacity="0.6"/>')
                out.append(f'<text x="{x + seg / 2}" y="{y + 16}" text-anchor="middle" font-size="14" '
                           f'font-weight="600" fill="currentColor">{sign}</text>')
        out.append(f'<text x="240" y="{y + 16}" font-size="12" fill="var(--ink-2)">{left} left</text>')
        out.append(f'<text x="326" y="{y + 16}" text-anchor="end" font-size="14" font-weight="600" '
                   f'fill="currentColor">{left * left}</text>')
        out.append('</g>')
    y = top + 4 * pitch
    out.append(f'<line x1="12" y1="{y - 4}" x2="328" y2="{y - 4}" stroke="var(--axis)" stroke-width="1"/>')
    out.append(f'<text x="12" y="{y + 14}" font-size="12" fill="var(--ink-2)">the atom</text>')
    out.append(f'<text x="{x0}" y="{y + 14}" font-size="12" fill="var(--ink-2)">8 of 16 cancelled</text>')
    out.append(f'<text x="240" y="{y + 14}" font-size="12" fill="var(--ink-2)">8 left</text>')
    out.append(f'<text x="326" y="{y + 14}" text-anchor="end" font-size="14" font-weight="600" '
               f'fill="currentColor">18</text>')
    out.append("</svg>")
    return "\n".join(out)


def hydrogen_box_svg():
    def p(x, y, z):
        return (40 + 82 * x + 36 * y, 156 - 70 * z - 24 * y)

    def line(a, b, style):
        (x1, y1), (x2, y2) = p(*a), p(*b)
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>'

    thin = 'stroke="currentColor" stroke-width="1" opacity="0.5"'
    faint = 'stroke="currentColor" stroke-width="1" opacity="0.25"'
    out = ['<svg viewBox="0 0 320 200" role="img" aria-label="A box two cubes long with its four long diagonals. '
           'Two join black points and carry the two ups; two join white points and carry the down and the '
           'electron">']
    for y in (0, 1):
        for z in (0, 1):
            out.append(line((0, y, z), (2, y, z), thin))
    for x in (0, 1, 2):
        style = faint if x == 1 else thin
        for z in (0, 1):
            out.append(line((x, 0, z), (x, 1, z), style))
        for y in (0, 1):
            out.append(line((x, y, 0), (x, y, 1), style))
    # the four long diagonals, read by the color of their ends (a point is black when x + y + z is even)
    diagonals = [((0, 0, 0), (2, 1, 1), "u", (8, -2, "start")), ((0, 1, 1), (2, 0, 0), "u", (-8, -5, "end")),
                 ((0, 0, 1), (2, 1, 0), "d", (8, 6, "start")), ((0, 1, 0), (2, 0, 1), "e", (9, 16, "start"))]
    seen = []
    for a, b, letter, (dx, dy, anchor) in diagonals:
        black = sum(a) % 2 == 0
        assert (sum(b) % 2 == 0) == black and tuple(2 * c - v for c, v in zip((1, 0.5, 0.5), a)) == b
        seen.append((letter, black))
        dash = "" if black else ' stroke-dasharray="7 5"'
        out.append(line(a, b, f'stroke="var(--series-1)" stroke-width="3" stroke-linecap="round"{dash}'))
    assert seen == [("u", True), ("u", True), ("d", False), ("e", False)]
    for a, b, letter, (dx, dy, anchor) in diagonals:
        black = sum(a) % 2 == 0
        for q in (a, b):
            cx, cy = p(*q)
            if black:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#0b0d10" stroke="var(--ink)" stroke-width="1.5"/>')
            else:
                out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#ffffff" stroke="var(--ink)" stroke-width="1.5"/>')
        where = a if letter == "u" and anchor == "end" else b
        tx, ty = p(*where)
        out.append(f'<text x="{tx + dx}" y="{ty + dy}" text-anchor="{anchor}" font-size="14" font-weight="600" '
                   f'fill="currentColor">{letter}</text>')
    out.append("</svg>")
    return "\n".join(out)


FIG_HYDROGEN = (
    '<figure class="ring">' + hydrogen_ledger_svg() +
    '<figcaption><strong>The bookkeeping.</strong> Each curl is four thirds. A third cancelled by twist is marked '
    'with the twist\u2019s sign; a solid third is curl left over, and the weight is the square of what is left. '
    '18 parts, 7.80 MeV. The twists add to nothing, so the atom has no charge.</figcaption></figure>\n'
    '<figure class="ring">' + hydrogen_box_svg() +
    '<figcaption><strong>On one box.</strong> A box two cubes long has four long diagonals: two join black points '
    '(solid lines) and two join white points (dashed lines). The two ups (u) are '
    'drawn on one color and the down (d) and the '
    'electron (e) on the other, since a curl has the sign opposite to its twist and that gives two curls of each '
    'sign. Which color is which is not said.</figcaption></figure>')


# ------------------------------------------------------------------ the table of kinds
rows_html = []
for d, name, bend, end, ways, order in kinds:
    mark = ' class="eight"' if order == 3 else ""
    rows_html.append(f'<tr{mark}><td class="n">{str(d).replace("-", MINUS)}</td><td>{name}</td>'
                     f'<td>{CUBE_TURN[order]}</td>'
                     f'<td class="n">{bend:.1f}\u00b0</td><td>{end}</td><td class="n">{ways}</td></tr>')
KINDS_ROWS = "\n".join(rows_html)

def stretched_svg():
    """A proton's tape pulled out as far as a closed loop goes, and as a round ring, beside the distance at which
    its charge is measured to sit. To scale, 180 pixels to a femtometer; the ledger's 134.30 coils of 6.9315 MeV
    at the page's pull of 0.18 GeV squared."""
    scale = 180.0
    pull = 180000.0 / 197.3269804
    tape = 134.30 * 6.9315 / pull
    r_meas = 0.8409
    assert 1.01 < tape < 1.03
    cx, cy = 170.0, 170.0
    half = tape / 2 * scale
    ring_r = tape / (2 * math.pi) * scale
    blue = 'stroke="var(--series-1)" stroke-width="3" fill="none"'
    text = 'font-size="13" fill="currentColor"'
    out = ['<svg viewBox="0 0 560 340" role="img" aria-label="To scale: a proton\u2019s tape pulled out as far as a '
           'closed loop goes, and as a round ring, beside the distance from the middle at which its charge is '
           'measured to sit">']
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r_meas * scale:.1f}" fill="none" stroke="currentColor" '
               'stroke-width="1.5" stroke-dasharray="6 5" opacity="0.7"/>')
    ax, ay = cx + r_meas * scale * math.cos(-0.95), cy + r_meas * scale * math.sin(-0.95)
    out.append(f'<line x1="{cx}" y1="{cy - 12}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="currentColor" stroke-width="1" '
               'opacity="0.6"/>')
    out.append(f'<text x="{(cx + ax) / 2 - 10:.1f}" y="{(cy + ay) / 2 - 6:.1f}" text-anchor="end" {text}>0.84 fm, measured</text>')
    out.append(f'<rect x="{cx - half / 2:.1f}" y="{cy - 5}" width="{half:.1f}" height="10" rx="5" {blue}/>')
    for dx, letter in ((-half / 2, "u"), (0.0, "d"), (half / 2, "u")):
        out.append(f'<text x="{cx + dx:.1f}" y="{cy + 24}" text-anchor="middle" font-size="13" font-weight="600" '
                   f'fill="currentColor">{letter}</text>')
    out.append(f'<text x="{cx}" y="{cy + 44}" text-anchor="middle" {text}>pulled out: {tape / 2:.2f} fm end to end</text>')
    rx, ry = 450.0, 90.0
    out.append(f'<circle cx="{rx}" cy="{ry}" r="{ring_r:.1f}" {blue}/>')
    out.append(f'<text x="{rx}" y="{ry + ring_r + 22:.1f}" text-anchor="middle" {text}>as a round ring: '
               f'{tape / math.pi:.2f} fm across</text>')
    bx, by = 360.0, 280.0
    out.append(f'<path d="M{bx} {by - 5}V{by + 5}M{bx} {by}H{bx + scale}M{bx + scale} {by - 5}V{by + 5}" '
               'stroke="currentColor" stroke-width="1.5" fill="none"/>')
    out.append(f'<text x="{bx + scale / 2}" y="{by + 22}" text-anchor="middle" {text}>1 femtometer</text>')
    out.append("</svg>")
    return "\n".join(out)


def cube_svg():
    """An electron's triangle of three folds: each step is the long diagonal of a box two cubes long, one box
    lying along each of x, y and z, and all three sit inside one cube two units on a side."""
    tri = [(1, 1, 2), (1, -2, -1), (-2, 1, -1)]
    assert all(s in T.V for s in tri) and tuple(sum(s[k] for s in tri) for k in range(3)) == (0, 0, 0)
    pts = [(0, 1, 0)]
    for s in tri[:-1]:
        pts.append(T.add(pts[-1], s))
    assert all(0 <= c <= 2 for q in pts for c in q) and all(sum(q) % 2 == 1 for q in pts)  # white points, by the page's rule that a point is black when x + y + z is even
    boxes = []
    for a, s in zip(pts, tri):
        b = T.add(a, s)
        boxes.append(tuple((min(a[k], b[k]), max(a[k], b[k])) for k in range(3)))
    axes = ["xyz"[[abs(c) for c in s].index(2)] for s in tri]
    assert sorted(axes) == ["x", "y", "z"]
    size = 44.0

    def p(q, ox):
        return ox + size * (q[0] + 0.45 * q[1]), 132 - size * (q[2] + 0.3 * q[1])

    def box_edges(box, ox, style):
        lines = []
        for k in range(3):
            i, j = [m for m in range(3) if m != k]
            for u in box[i]:
                for w in box[j]:
                    a, b = [0, 0, 0], [0, 0, 0]
                    a[k], b[k] = box[k]
                    a[i] = b[i] = u
                    a[j] = b[j] = w
                    (x1, y1), (x2, y2) = p(a, ox), p(b, ox)
                    lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>')
        return lines

    def step(a, s, ox):
        (x1, y1), (x2, y2) = p(a, ox), p(T.add(a, s), ox)
        return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" '
                'stroke-width="3" stroke-linecap="round"/>')

    def dot(q, ox):
        x, y = p(q, ox)
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#ffffff" stroke="var(--ink)" stroke-width="1.5"/>'

    cube = ((0, 2), (0, 2), (0, 2))
    thin = 'stroke="currentColor" stroke-width="1" opacity="0.35"'
    out = ['<svg viewBox="0 0 650 170" role="img" aria-label="Four views of one cube two units on a side. Three '
           'show a box two cubes long lying along z, y and x with one step of the triangle as its long diagonal; '
           'the fourth shows the three steps together, closing as a triangle inside the cube">']
    starts = (8, 168, 328, 488)
    for i in range(3):
        ox = starts[i]
        out += box_edges(cube, ox, thin)
        out += box_edges(boxes[i], ox, f'stroke="var(--series-{i + 1})" stroke-width="1.8"')
        out.append(step(pts[i], tri[i], ox))
        out += [dot(pts[i], ox), dot(T.add(pts[i], tri[i]), ox)]
        out.append(f'<text x="{ox + 64}" y="158" text-anchor="middle" font-size="13" fill="currentColor">a box '
                   f'along {axes[i]}</text>')
    ox = starts[3]
    out += box_edges(cube, ox, thin)
    (x1, y1), (x2, y2) = p((0, 0, 2), ox), p((2, 2, 0), ox)
    out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" '
               'stroke-width="1" stroke-dasharray="4 4" opacity="0.7"/>')
    for i in range(3):
        out.append(step(pts[i], tri[i], ox))
    out += [dot(q, ox) for q in pts]
    out.append(f'<text x="{ox + 64}" y="158" text-anchor="middle" font-size="13" fill="currentColor">the three '
               'together</text>')
    out.append("</svg>")
    return "\n".join(out)


FIG_STRETCHED = (
    '<figure class="ring">' + stretched_svg() +
    '<figcaption><strong>A proton\u2019s tape pulled straight, to scale.</strong> Two slinkies of 67 coils, one of '
    'each hand, joined at both ends. Pulled out as far as a closed loop goes, the tape runs out along one and back '
    'along the other (blue, left): half a femtometer from end to end, with the two ups at the ends and the down in '
    'the middle. The dashed circle is the distance from the middle at which the charge is measured to sit, on '
    'average. The same tape as a round ring is on the right.</figcaption></figure>')
FIG_CUBE = (
    '<figure class="ring">' + cube_svg() +
    '<figcaption><strong>An electron\u2019s three steps in a single cube.</strong> Each step of the triangle of three '
    'folds is the long diagonal of a box two cubes long. The three boxes lie along z, y and x, one of each step '
    'color, and all three sit inside one cube two units on a side. Together they fill six of its eight small '
    'cubes, round the corner-to-corner line (dashed) that is the triangle\u2019s own axis. Its three points are of one color, '
    'as a step always joins points of one color: white here, with the cube\u2019s corner taken as a black point.'
    '</figcaption></figure>')

# the two pages point to each other (her pages on claude.ai; private to her unless she shares them)
RULES_URL = "https://claude.ai/artifact/SXiJYkBViMxED1AkZysKpF"
DARK_URL = "https://claude.ai/artifact/SFG5fcp7icNiXbzsx2AThZ"

TEMPLATE = (HERE / "rules_page_template.html").read_bytes().decode("utf-8")
PAGE = TEMPLATE
for key, value in {
    "@@FIG_STEP@@": box_svg(),
    "@@FIG_FAN@@": fan_svg(),
    "@@FIG_LADDER@@": ladder_svg(),
    "@@FIG_RINGS@@": FIG_RINGS,
    "@@FIG_HYDROGEN@@": FIG_HYDROGEN,
    "@@FIG_STRETCHED@@": FIG_STRETCHED,
    "@@FIG_CUBE@@": FIG_CUBE,
    "@@KINDS_ROWS@@": KINDS_ROWS,
    "@@DARK_URL@@": DARK_URL,
    **TF.FIGURES,
}.items():
    assert PAGE.count(key) == 1, key
    PAGE = PAGE.replace(key, value)
assert "@@" not in PAGE
out = HERE / "rules_math_particle_chart.html"
out.write_bytes(PAGE.encode("utf-8"))
print(f"wrote {out.name}: {len(PAGE):,} characters")

# the page of dark matter: its own template, this page's style sheet
STYLE = TEMPLATE[TEMPLATE.index("<style>"):TEMPLATE.index("</style>") + len("</style>")]
DARK = (HERE / "dark_page_template.html").read_bytes().decode("utf-8")
for key, value in {"@@STYLE@@": STYLE, "@@FIG_COUNT@@": FIG_COUNT, "@@RULES_URL@@": RULES_URL}.items():
    assert DARK.count(key) == 1, key
    DARK = DARK.replace(key, value)
assert "@@" not in DARK
out = HERE / "dark_matter_on_the_faces.html"
out.write_bytes(DARK.encode("utf-8"))
print(f"wrote {out.name}: {len(DARK):,} characters")
for steps, closed, title, _ in PANELS:
    print(f"  {title}: {describe(steps, closed)}")
