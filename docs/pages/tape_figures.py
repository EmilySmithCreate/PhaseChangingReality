"""Drawings of the tape for the page of rules (2 January 2027, UTC).

Her words of 2 January 2027: "we need much more the why behind the geometry and diagrams of the tape,
twisting, just focused on the body". This module draws the tape as a ribbon with two sides, straight from
the lattice (`sandbox/tape24.py`): the steps are the lattice's, the tape is carried over each turn by the
module's plain fold, and every angle shown on a dial is read from the module or from the carried tape, not
from memory. It holds no new fact. `build_rules_page.py` imports it.

What is the drawing's own choice, and changes nothing that is counted: which way the tape's face looks on
the first step (flat in the plane of the first turn), the width drawn (the tape has none on the
lattice), and the direction each loop is looked at from.

usage (a preview of every drawing on one sheet): python -B docs/pages/tape_figures.py <out.html>
"""
from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "sandbox"))
import tape24 as T  # noqa: E402

MINUS = "\u2212"
U = (2, 1, 1)
ORIGIN = (0, 0, 0)
FRONT = "var(--accent)"       # the tape's sticky side ("sticky side up", her words of 28 December 2026)
BACK = "var(--tape-back)"     # its other side
THIRD = 2 * math.pi / 3


def _unit(a):
    a = np.array(a, dtype=float)
    return a / np.linalg.norm(a)


def _turn(axis, angle):
    """The rotation by `angle` (radians) about `axis`, as a matrix."""
    k = _unit(axis)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(angle) * K + (1 - math.cos(angle)) * (K @ K)


def _fold(v, w):
    return np.array([[float(x) for x in row] for row in T.plain_fold(tuple(v), tuple(w))])


def fmt_step(s):
    return "(" + ", ".join(str(c).replace("-", MINUS) for c in s) + ")"


# ------------------------------------------------------------------ the tape carried along a run of steps
def carry(steps, closed, twists=None, slices=18):
    """The tape along `steps`: flat pieces (corners in space, which side is the sticky one) and, for a loop,
    how far the tape comes back turned about its own length (degrees; 0 when it matches itself).

    `twists` gives a twist for each step in thirds of a turn, about the step's own direction."""
    n = len(steps)
    twists = list(twists) if twists else [0] * n
    V = [np.array(s, dtype=float) for s in steps]
    P = [np.zeros(3)]
    for v in V:
        P.append(P[-1] + v)
    pairs = [(steps[i], steps[(i + 1) % n]) for i in range(n if closed else n - 1)]
    first = next(((a, b) for a, b in pairs if tuple(a) != tuple(b)), None)
    v0 = _unit(V[0])
    # the tape lies flat in the plane of its first turn: its width runs across the step, in that plane
    w = _unit(np.cross(T.cross(*first), V[0])) if first else _unit(np.cross(V[0], (0, 0, 1)))
    w = _unit(w - np.dot(w, v0) * v0)
    w_first = w.copy()
    pieces = []      # (corners, normal): a flat piece of tape and the way its sticky side looks
    for i in range(n):
        vh = _unit(V[i])
        theta = twists[i] * THIRD
        k = slices if twists[i] else 1
        for j in range(k):
            wa = _turn(vh, theta * j / k) @ w
            wb = _turn(vh, theta * (j + 1) / k) @ w
            wm = _turn(vh, theta * (j + 0.5) / k) @ w
            pa, pb = P[i] + V[i] * j / k, P[i] + V[i] * (j + 1) / k
            pieces.append(([pa + wa, pb + wb, pb - wb, pa - wa], np.cross(vh, wm)))
        w_end = _turn(vh, theta) @ w
        if i + 1 < n or closed:
            nxt = V[(i + 1) % n]
            w_next = _fold(steps[i], steps[(i + 1) % n]) @ w_end
            if i + 1 < n:      # the corner between two steps, filled in; none is drawn at a loop's seam
                side = np.cross(vh, w_end) + np.cross(_unit(nxt), w_next)
                b = P[i + 1]
                pieces.append(([b, b + w_end, b + w_next], side))
                pieces.append(([b, b - w_end, b - w_next], side))
            w = w_next
    off = None
    if closed:
        off = math.degrees(math.atan2(float(np.dot(v0, np.cross(w_first, w))), float(np.dot(w_first, w))))
        if abs(off) < 1e-6:
            off = 0.0
    return P, pieces, off


def dial(cx, cy, deg, r=12):
    """The tape seen end-on: a bar for the tape, a short mark on its sticky side, turned by `deg`."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--ink-2)" stroke-width="1"/>'
            f'<line x1="{cx}" y1="{cy - r - 4}" x2="{cx}" y2="{cy - r + 1}" stroke="var(--ink-2)" stroke-width="1"/>'
            f'<g transform="rotate({deg:.1f} {cx} {cy})"><line x1="{cx - r + 3}" y1="{cy}" x2="{cx + r - 3}" '
            f'y2="{cy}" stroke="{FRONT}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 4.5}" stroke="{FRONT}" stroke-width="2"/></g>')


def ribbon_svg(steps, closed, label, twists=None, view=None, right=None, note=None, turned=None, axis=None,
               letters=False, W=260, H=214, half=0.46, pad=22):
    """A run of steps drawn as tape. `view` is the direction the eye sits in; by default the run is looked at
    a little off the direction in which it is thinnest. `note` and `turned` put a dial under the drawing."""
    P, pieces, off = carry(steps, closed, twists)
    P = np.array(P)
    C = P[:-1] if closed else P
    ctr = C.mean(axis=0)
    _, _, vt = np.linalg.svd(C - ctr, full_matrices=False)
    first_face = pieces[0][1]      # the way the sticky side looks on the first step
    if isinstance(view, str) and view == "face on":
        d = _unit(first_face)
    elif view is not None:
        d = _unit(view)
    else:
        d = _unit(0.86 * vt[2] + 0.3 * vt[0] + 0.4 * vt[1])
        if float(np.dot(first_face, d)) < 0:      # start with the sticky side toward the eye
            d = -d
    e1 = np.array(right, dtype=float) if right is not None else vt[0]
    e1 = _unit(e1 - np.dot(e1, d) * d)
    e2 = np.cross(d, e1)
    foot = 38 if note else 0
    flat = [(ctr + (q - ctr) * 1.0) for poly, _ in pieces for q in poly]
    scaled = []
    for poly, nrm in pieces:
        # the width is drawn at `half` of a lattice unit; a piece's corners sit one unit either side of the path
        mid = [(poly[0] + poly[-1]) / 2, (poly[1] + poly[2]) / 2] if len(poly) == 4 else None
        if mid:
            a, b = mid
            wa, wb = poly[0] - a, poly[1] - b
            scaled.append(([a + half * wa, b + half * wb, b - half * wb, a - half * wa], nrm))
        else:
            b = poly[0]
            scaled.append(([b, b + half * (poly[1] - b), b + half * (poly[2] - b)], nrm))
    del flat
    xy = np.array([[np.dot(q - ctr, e1), np.dot(q - ctr, e2)] for poly, _ in scaled for q in poly])
    k = min((W - 2 * pad) / max(np.ptp(xy[:, 0]), 1e-9), (H - foot - 2 * pad) / max(np.ptp(xy[:, 1]), 1e-9))
    cx, cy = (xy[:, 0].max() + xy[:, 0].min()) / 2, (xy[:, 1].max() + xy[:, 1].min()) / 2

    def at(q):
        return (W / 2 + (np.dot(q - ctr, e1) - cx) * k, (H - foot) / 2 - (np.dot(q - ctr, e2) - cy) * k)

    scaled.sort(key=lambda t: float(np.mean([np.dot(q - ctr, d) for q in t[0]])))
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}">']
    if axis is not None:      # the line a coil winds round, drawn behind it
        a = _unit(axis)
        reach = [float(np.dot(q - ctr, a)) for q in P]
        (x1, y1), (x2, y2) = at(ctr + (min(reach) - 0.8) * a), at(ctr + (max(reach) + 0.8) * a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="var(--ink-2)" '
                   f'stroke-width="1.2" stroke-dasharray="5 4"/>')
    for poly, nrm in scaled:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(at, poly))
        fill = FRONT if float(np.dot(nrm, d)) > 0 else BACK
        out.append(f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" stroke-width="0.7" '
                   f'stroke-linejoin="round"/>')
    n = len(steps)
    for i in range(n):
        (x1, y1), (x2, y2) = at(P[i]), at(P[i + 1])
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" '
                   f'stroke-width="1" opacity="0.6"><title>step {i + 1}: {fmt_step(steps[i])}</title></line>')
    for i in range(n if closed else n + 1):
        x, y = at(P[i])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="currentColor" stroke="var(--surface)" '
                   f'stroke-width="1"/>')
    if letters:      # the axis each step's box lies along, written beside the step
        for i in range(n):
            (x1, y1), (x2, y2) = at(P[i]), at(P[i + 1])
            ln = math.hypot(x2 - x1, y2 - y1) or 1.0
            ox, oy = (y2 - y1) / ln, -(x2 - x1) / ln
            if oy > 0:
                ox, oy = -ox, -oy
            out.append(f'<text x="{(x1 + x2) / 2 + 15 * ox:.1f}" y="{(y1 + y2) / 2 + 15 * oy + 4:.1f}" '
                       f'text-anchor="middle" font-size="12.5" font-weight="600" '
                       f'fill="currentColor">{T.color(steps[i])}</text>')
    if note:
        deg = off if turned is None else turned
        out.append(f'<text x="{W - 46}" y="{H - 15}" text-anchor="end" font-size="12" '
                   f'fill="currentColor">{note}</text>')
        out.append(dial(W - 24, H - 19, deg))
    out.append("</svg>")
    return "\n".join(out), off


# ------------------------------------------------------------------ the loops and stretches drawn
TRI = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
COIL_A = [(2, 1, 1), (1, 2, 1), (1, 1, 2)] * 2 + [(2, 1, 1)]
COIL_B = [(2, 1, 1), (1, 1, 2), (1, 2, 1)] * 2 + [(2, 1, 1)]
HALF = [(2, 1, 1), (-2, -1, 1), (-2, -1, -1), (-1, -2, -1), (-1, -1, -2)]
TEN = HALF + [T.neg(v) for v in HALF]


def hand_of(stretch):
    hands = {T.WAY[(stretch[i], stretch[i + 1])][2] for i in range(len(stretch) - 1)}
    assert all(T.WAY[(stretch[i], stretch[i + 1])][0] == 5 for i in range(len(stretch) - 1)) and len(hands) == 1
    return "right" if hands.pop() > 0 else "left"


assert {hand_of(COIL_A), hand_of(COIL_B)} == {"right", "left"}
assert T.points_of(TRI)[1] == ORIGIN and T.closes_as_tape(TRI)
assert T.points_of(TEN)[1] == ORIGIN and T.closes_as_tape(TEN)
assert [T.dot(a, b) for a, b in T.turns_of(TRI)] == [-3, -3, -3]


def first_five_that_does_not_close():
    """The first ring of five steps, in the module's own order, that visits no point twice, holds no straight
    step and does not close as tape."""
    for rest in itertools.product(T.V, repeat=4):
        ring = [U, *rest]
        pts, end = T.points_of(ring)
        if end != ORIGIN or len(set(pts)) != 5:
            continue
        if any(abs(T.dot(a, b)) == 6 for a, b in T.turns_of(ring)):
            continue
        if not T.closes_as_tape(ring):
            return ring
    raise AssertionError("no such ring")


FIVE = first_five_that_does_not_close()

# the drawing's carried tape must agree with the module on which loops close
for ring in (TRI, TEN, FIVE):
    _, _, back = carry(ring, True)
    assert (back == 0.0) == T.closes_as_tape(ring), ring
_, _, OFF_FIVE = carry(FIVE, True)
_, _, OFF_EACH = carry(TRI, True, [1, 1, 1])
_, _, OFF_ONE = carry(TRI, True, [1, 0, 0])
assert OFF_EACH == 0.0 and abs(abs(OFF_ONE) - 120) < 1e-6 and abs(OFF_FIVE) > 1


def end_turn(d):
    """How far a way on of kind d leaves the tape's end turned, in degrees, from the module."""
    w = next(w for w in T.V if T.dot(U, w) == d)
    _, size, _ = T.WAY[(U, w)]
    return (abs(T.degrees(T.Z[(U, w)])) if size in ("A", "B", "C") else 0.0), w


# ------------------------------------------------------------------ figure: why the step is a box's long diagonal
def shortest_through_the_body():
    """Whole-number lines from a point to another of its own color that lie in no face and along no edge."""
    best = {}
    for v in itertools.product(range(-3, 4), repeat=3):
        if 0 in v or sum(v) % 2:
            continue
        best.setdefault(sum(c * c for c in v), []).append(v)
    shortest = min(best)
    return shortest, sorted(best[shortest])


LEN2, SHORTEST = shortest_through_the_body()
assert LEN2 == 6 and SHORTEST == sorted(T.V)      # the 24 steps, and nothing shorter
assert sum((1, 1, 1)) % 2 == 1 and sum((1, 0, 0)) % 2 == 1 and sum((1, 0, 1)) % 2 == 0


def why_step_svg():
    def p(x, y, z):
        return (44 + 96 * x + 42 * y, 176 - 82 * z - 28 * y)

    def line(a, b, style):
        (x1, y1), (x2, y2) = p(*a), p(*b)
        return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>'

    thin = 'stroke="currentColor" stroke-width="1" opacity="0.4"'
    faint = 'stroke="currentColor" stroke-width="1" opacity="0.2"'
    out = ['<svg viewBox="0 0 340 214" role="img" aria-label="A box two cubes long with its twelve points, black '
           'or white. From one black point: a link and a cube\u2019s own diagonal end on white points; a diagonal on '
           'a face and the long diagonal of the box end on black points, and only the long diagonal goes through '
           'the body">']
    for y in (0, 1):
        for z in (0, 1):
            out.append(line((0, y, z), (2, y, z), thin))
    for x in (0, 1, 2):
        style = faint if x == 1 else thin
        for z in (0, 1):
            out.append(line((x, 0, z), (x, 1, z), style))
        for y in (0, 1):
            out.append(line((x, y, 0), (x, y, 1), style))
    o = (0, 0, 0)
    out.append(line(o, (1, 0, 0), 'stroke="var(--ink-2)" stroke-width="3.5" stroke-linecap="round"'))
    out.append(line(o, (1, 1, 1), 'stroke="var(--ink-2)" stroke-width="2.5" stroke-dasharray="6 5"'))
    out.append(line(o, (1, 0, 1), 'stroke="var(--series-2)" stroke-width="3" stroke-linecap="round"'))
    out.append(line(o, (2, 1, 1), 'stroke="var(--accent)" stroke-width="4" stroke-linecap="round"'))
    for q in itertools.product((0, 1, 2), (0, 1), (0, 1)):
        cx, cy = p(*q)
        if sum(q) % 2 == 0:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#0b0d10" stroke="var(--ink)" stroke-width="1.5"/>')
        else:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#ffffff" stroke="var(--ink)" stroke-width="1.5"/>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ figure: twist on a straight stretch of tape
TWIST_ROWS = [("no twist", 0), ("a third of a turn", 1), ("two thirds", 2), ("three thirds: one whole turn", 3),
              ("two thirds the other way", -2)]
assert (1 - (-2)) % 3 == 0      # a third one way and two thirds the other way leave the end the same


def twist_rows_svg():
    x0, x1, h, pitch, n = 52, 308, 11, 56, 48
    out = [f'<svg viewBox="0 0 360 {24 + pitch * len(TWIST_ROWS)}" role="img" aria-label="A straight stretch of '
           f'tape with no twist, a third of a turn, two thirds, a whole turn, and two thirds the other way. A dial '
           f'at each end shows the tape end-on. A third one way leaves the end where two thirds the other way '
           f'leaves it">']
    for r, (name, t) in enumerate(TWIST_ROWS):
        top = 16 + r * pitch
        yc = top + 27
        out.append(f'<text x="{x0}" y="{top + 4}" font-size="12.5" font-weight="600" fill="currentColor">{name}</text>')
        for j in range(n):
            a0, a1 = t * THIRD * j / n, t * THIRD * (j + 1) / n
            c0, c1, cm = math.cos(a0), math.cos(a1), math.cos((a0 + a1) / 2)
            xa, xb = x0 + (x1 - x0) * j / n, x0 + (x1 - x0) * (j + 1) / n
            fill = FRONT if cm > 0 else BACK
            out.append(f'<polygon points="{xa:.1f},{yc - h * c0:.1f} {xb:.1f},{yc - h * c1:.1f} '
                       f'{xb:.1f},{yc + h * c1:.1f} {xa:.1f},{yc + h * c0:.1f}" fill="{fill}" stroke="{fill}" '
                       f'stroke-width="0.6"/>')
        out.append(dial(26, yc, 0, r=13))
        out.append(dial(334, yc, t * 120, r=13))
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ figure: three steps round a corner line
def corner_svg():
    axis = _unit((1, 1, 1))
    three = [(2, 1, 1), (1, 2, 1), (1, 1, 2)]
    flat = [np.array(s, dtype=float) - np.dot(s, axis) * axis for s in three]
    up = _unit(flat[0])
    side = np.cross(axis, up)
    ang = [math.degrees(math.atan2(float(np.dot(f, side)), float(np.dot(f, up)))) for f in flat]
    gaps = [(ang[i] - ang[i - 1]) % 360 for i in range(3)]
    assert all(min(abs(g - 120), abs(g - 240)) < 1e-6 for g in gaps)                    # a third of a turn apart
    assert all(T.dot(three[i], three[(i + 1) % 3]) == 5 for i in range(3))              # each to the next: a tight turn
    cx, cy, R = 150, 128, 82
    out = ['<svg viewBox="0 0 300 236" role="img" aria-label="Looking straight down a corner line of the cube: the '
           'three steps that lean along it, one for each axis, sit a third of a turn apart. Going from one to the '
           'next is a tight turn">']
    out.append('<defs>' + "".join(
        f'<marker id="arr-c{i + 1}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="11" markerHeight="11" '
        f'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
        f'fill="var(--series-{i + 1})"/></marker>' for i in range(3)) +
        '<marker id="arr-arc" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="10" markerHeight="10" '
        'markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
        'fill="currentColor"/></marker></defs>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 0.62:.1f}" fill="none" stroke="var(--axis)" stroke-width="1" '
               f'stroke-dasharray="3 4"/>')
    ends = []
    for i, f in enumerate(flat):
        x, y = cx + R * float(np.dot(_unit(f), side)), cy - R * float(np.dot(_unit(f), up))
        ends.append((x, y))
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="var(--series-{i + 1})" '
                   f'stroke-width="3.5" stroke-linecap="round" marker-end="url(#arr-c{i + 1})">'
                   f'<title>the step {fmt_step(three[i])}: its box lies along {"xyz"[i]}</title></line>')
    # an arc from the first step's direction to the second's: one tight turn
    a0 = math.atan2(ends[0][1] - cy, ends[0][0] - cx)
    a1 = math.atan2(ends[1][1] - cy, ends[1][0] - cx)
    sweep = 1 if ((a1 - a0) % (2 * math.pi)) < math.pi else 0
    r = R * 0.62
    g = 0.16 if sweep else -0.16
    sx, sy = cx + r * math.cos(a0 + g), cy + r * math.sin(a0 + g)
    ex, ey = cx + r * math.cos(a1 - g), cy + r * math.sin(a1 - g)
    out.append(f'<path d="M{sx:.1f} {sy:.1f} A{r:.1f} {r:.1f} 0 0 {sweep} {ex:.1f} {ey:.1f}" fill="none" '
               f'stroke="currentColor" stroke-width="1.5" marker-end="url(#arr-arc)"/>')
    names = ["x: (2, 1, 1)", "y: (1, 2, 1)", "z: (1, 1, 2)"]
    for i, (x, y) in enumerate(ends):
        dx, dy = x - cx, y - cy
        ln = math.hypot(dx, dy)
        tx, ty = x + 14 * dx / ln, y + 14 * dy / ln + 4
        anchor = "middle" if abs(dx) < 20 else ("start" if dx > 0 else "end")
        out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="12.5" font-weight="600" '
                   f'fill="currentColor">{names[i]}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="currentColor"/>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ the panels, as HTML
def figure(svg, title, text):
    return f'<figure class="ring">{svg}<figcaption><strong>{title}.</strong> {text}</figcaption></figure>'


def turn_panels():
    """A tight turn, a fold and a wide bend: two steps of tape each, with the end's turn on a dial."""
    out = []
    for d, name, text in (
            (5, "A tight turn", "The path bends 33.6\u00b0 and the tape\u2019s end is turned {deg:.0f}\u00b0. "
                               "Three in a row of one hand make a whole turn of coil."),
            (-3, "A fold", "The path bends 120\u00b0 and the tape\u2019s end is not turned at all. A fold is a third "
                           "of a turn of the cube and nothing else."),
            (-1, "A wide bend", "The path bends 99.6\u00b0 and the tape\u2019s end is turned {deg:.0f}\u00b0.")):
        deg, w = end_turn(d)
        steps = [U, w]
        bend = math.degrees(math.acos(d / 6))
        assert f"{bend:.1f}" == {5: "33.6", -3: "120.0", -1: "99.6"}[d]
        assert f"{deg:.0f}" == {5: "117", -3: "0", -1: "78"}[d]
        axis = _unit(T.cross(U, w))
        view = axis + 0.28 * _unit(np.array(U, dtype=float) - np.array(w, dtype=float))
        note = f"end turned {deg:.0f}\u00b0" if deg else "end not turned"
        svg, _ = ribbon_svg(steps, False, f"{name}: two steps of tape. {text.format(deg=deg)}", view=view,
                            right=U, note=note, turned=deg)
        out.append(figure(svg, name, text.format(deg=deg)))
    return "\n".join(out)


def coil_panels():
    out = []
    for stretch in (COIL_A, COIL_B):
        hand = hand_of(stretch)
        svg, _ = ribbon_svg(stretch, False, f"Two whole turns of tight coil, {hand}-handed: six tight turns "
                            f"winding round a corner line of the cube", right=(1, 1, 1), axis=(1, 1, 1), letters=True,
                            H=120)
        out.append(figure(svg, f"Two whole turns, {hand}-handed",
                          f'Six tight turns of one hand, winding round the corner line (1, 1, 1), drawn dashed. The letter by each step is the axis its box lies along. '
                          f'<span class="steps">{" ".join(fmt_step(s) for s in stretch)}</span>'))
    return "\n".join(out)


def closing_panels():
    out = []
    svg, off = ribbon_svg(TRI, True, "Three folds with no twist: the tape comes back matching itself",
                          view="face on", half=0.36, note="comes back matching")
    assert off == 0.0
    out.append(figure(svg, "Three folds, no twist", "The tape comes back matching itself. The loop closes, and "
                      "carries no charge."))
    svg, off = ribbon_svg(TRI, True, "Three folds with a third of a turn of twist on each step: the tape comes "
                          "back by one whole turn and matches", [1, 1, 1], view="face on", half=0.36,
                          note="back by one whole turn")
    assert off == 0.0
    out.append(figure(svg, "A third of twist on each step", "Three thirds add to one whole turn, and the tape "
                      "matches again. The loop closes, and carries one whole charge."))
    svg, off = ribbon_svg(TRI, True, "Three folds with a third of a turn of twist on one step only: the tape "
                          "comes back a third of a turn out", [1, 0, 0], view="face on", half=0.36,
                          note="a third of a turn out")
    assert abs(abs(off) - 120) < 1e-6
    out.append(figure(svg, "A third of twist on one step only", "The tape comes back a third of a turn out. It "
                      "does not close: no loop carries a third of a charge alone."))
    svg, off = ribbon_svg(FIVE, True, f"A ring of five steps with no twist: the tape comes back turned "
                          f"{abs(off_five()):.0f} degrees and does not match", note=f"{abs(off_five()):.0f}\u00b0 out")
    out.append(figure(svg, "A ring of five steps, no twist", f"Its turns do not add to nothing: the tape comes "
                      f"back {abs(off):.0f}\u00b0 out, and no number of thirds makes that up. Most rings are like "
                      f'this. <span class="steps">{" ".join(fmt_step(s) for s in FIVE)}</span>'))
    return "\n".join(out)


def off_five():
    return OFF_FIVE


def hands_panel():
    svg, off = ribbon_svg(TEN, True, "A loop of ten steps with one whole turn of tight coil of each hand: the "
                          "tape comes back matching itself", note="comes back matching")
    assert off == 0.0
    return figure(svg, "One whole turn of each hand", "Ten steps. Each half holds three tight turns, right-handed "
                  "on one half and left-handed on the other, and the tape comes back matching.")


FIG_WHY_STEP = why_step_svg()
FIG_WHY_TWIST = twist_rows_svg()
FIG_WHY_THIRDS = corner_svg()
FIG_WHY_TURNS = turn_panels()
FIG_WHY_COIL = coil_panels()
FIG_WHY_CLOSE = closing_panels()
FIG_WHY_HANDS = hands_panel()
FIGURES = {
    "@@FIG_WHY_STEP@@": FIG_WHY_STEP,
    "@@FIG_WHY_TWIST@@": FIG_WHY_TWIST,
    "@@FIG_WHY_THIRDS@@": FIG_WHY_THIRDS,
    "@@FIG_WHY_TURNS@@": FIG_WHY_TURNS,
    "@@FIG_WHY_COIL@@": FIG_WHY_COIL,
    "@@FIG_WHY_CLOSE@@": FIG_WHY_CLOSE,
    "@@FIG_WHY_HANDS@@": FIG_WHY_HANDS,
}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"five-step ring that does not close: {FIVE}; back {OFF_FIVE:.3f} degrees out")
    print(f"hands: {hand_of(COIL_A)} for {COIL_A}; {hand_of(COIL_B)} for {COIL_B}")
    if len(sys.argv) > 1:
        dark = len(sys.argv) > 2 and sys.argv[2] == "dark"
        css = (":root{--accent:#62b6dd;--tape-back:#3d4955;--surface:#191919;--ink:#e8ecf0;--ink-2:#9ca7b3;"
               "--axis:#474747;--series-1:#338ced;--series-2:#e76624;--series-3:#00a888;--rule:#2d343c}"
               if dark else
               ":root{--accent:#0d5f86;--tape-back:#c3d0dc;--surface:#fff;--ink:#17202a;--ink-2:#566270;"
               "--axis:#c2c2c2;--series-1:#257de0;--series-2:#f47230;--series-3:#00b894;--rule:#d2d9e2}")
        page = ["<!DOCTYPE html><html><head><meta charset='utf-8'><style>", css,
                "body{font-family:sans-serif;background:var(--surface);color:var(--ink);margin:14px}",
                ".g{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}",
                "figure{margin:0 0 10px;border:1px solid var(--rule);padding:6px}svg{width:100%;height:auto;"
                "display:block;color:var(--ink)}figcaption{font-size:12px;color:var(--ink-2)}"
                ".steps{display:block;font-family:monospace;font-size:10px}.one{max-width:380px}</style></head><body>",
                f"<div class='g'><figure>{FIG_WHY_STEP}</figure><figure>{FIG_WHY_TWIST}</figure>"
                f"<figure>{FIG_WHY_THIRDS}</figure>{FIG_WHY_HANDS}</div>",
                f"<div class='g'>{FIG_WHY_TURNS}{FIG_WHY_COIL}</div><div class='g'>{FIG_WHY_CLOSE}</div>",
                "</body></html>"]
        Path(sys.argv[1]).write_text("\n".join(page), encoding="utf-8", newline="\n")
        print("wrote", sys.argv[1])
