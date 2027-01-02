"""Build the storyboard page "From one point to a particle, drawn" (2 January 2027, UTC).

Her request of that day: "a visual diagram of the two points opening from one, the box expanding through those
and the other corner points, but only show the black to black and white to white diagonal, then show the
diagonals curling, twisting, and closing, in the cube, the extra twist particles if that makes sense, the
twist-twist canceling to 2 photons on some of the particles, coil forming in another, show a visual
representation of spin too".

Ours: the drawings. The geometry in them is read from `sandbox/tape24.py` and drawn with the tape of
`tape_figures.py`; the order of events is her story and is not tested. The page takes its style sheet from
`rules_page_template.html` and its text from `story_page_template.html`.

usage: python -B docs/pages/build_story_page.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "sandbox"))
sys.path.insert(0, str(HERE))
import tape24 as T  # noqa: E402
import tape_figures as TF  # noqa: E402
import numpy as np  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
RULES_URL = "https://claude.ai/artifact/SXiJYkBViMxED1AkZysKpF"
W, H = 260, 214
INK = 'fill="currentColor"'
TEXT = 'font-size="12.5" fill="currentColor"'

# ------------------------------------------------------------------ a box two cubes long, drawn
SIZE, OX, OY = 58.0, 88.0, 176.0
PTS = [(x, y, z) for z in (0, 1, 2) for y in (0, 1) for x in (0, 1)]
LINKS = [(a, b) for a in PTS for b in PTS if a < b and sum(abs(a[k] - b[k]) for k in range(3)) == 1]
PAIRS = [((0, y, z), (1, y, z)) for z in (0, 1, 2) for y in (0, 1)]
LONG = [((0, 0, 0), (1, 1, 2)), ((1, 1, 0), (0, 0, 2)), ((1, 0, 0), (0, 1, 2)), ((0, 1, 0), (1, 0, 2))]


def black(q):
    """The page's rule: a point is black when x + y + z is even."""
    return sum(q) % 2 == 0


assert len(PTS) == 12 and sum(black(q) for q in PTS) == 6
assert len(PAIRS) == 6 and all(black(a) != black(b) for a, b in PAIRS)
assert sorted(q for pair in PAIRS for q in pair) == sorted(PTS)
assert all(black(a) != black(b) for a, b in LINKS)
for _a, _b in LONG:      # each is a step of the lattice and joins two points of one color
    assert tuple(_b[k] - _a[k] for k in range(3)) in T.V and black(_a) == black(_b)
assert sum(black(a) for a, _ in LONG) == 2
assert len({q for pair in LONG for q in pair}) == 8      # each corner lies on exactly one of the four
assert all(tuple((a[k] + b[k]) / 2 for k in range(3)) == (0.5, 0.5, 1.0) for a, b in LONG)


def at(q):
    return OX + SIZE * (q[0] + 0.45 * q[1]), OY - SIZE * (q[2] + 0.30 * q[1])


def point(q, r=5.0):
    x, y = at(q)
    fill = "#0b0d10" if black(q) else "#ffffff"
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="var(--ink)" stroke-width="1.5"/>'


def line(a, b, style):
    (x1, y1), (x2, y2) = at(a), at(b)
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {style}/>'


def head(x, y, dx, dy, size=6.0, color="currentColor"):
    """An arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    n = math.hypot(dx, dy) or 1.0
    ux, uy = dx / n, dy / n
    bx, by = x - size * ux, y - size * uy
    return (f'<polygon points="{x:.1f},{y:.1f} {bx - 0.55 * size * uy:.1f},{by + 0.55 * size * ux:.1f} '
            f'{bx + 0.55 * size * uy:.1f},{by - 0.55 * size * ux:.1f}" fill="{color}"/>')


def svg_open(label):
    return f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'


FAINT = 'stroke="currentColor" stroke-width="1" opacity="0.22"'


def diagonals():
    out = []
    for a, b in LONG:
        dash = "" if black(a) else ' stroke-dasharray="7 5"'
        out.append(line(a, b, f'stroke="currentColor" stroke-width="3" stroke-linecap="round"{dash}'))
    return out


def one_point_svg():
    out = [svg_open("One point, before any space has opened")]
    out.append(f'<circle cx="130" cy="107" r="6.5" fill="var(--ink-2)"/>')
    out.append("</svg>")
    return "\n".join(out)


def two_points_svg():
    out = [svg_open("The one point opens into two, a black point and a white point, joined by a link")]
    out.append('<circle cx="130" cy="107" r="6.5" fill="none" stroke="var(--ink-2)" stroke-width="1.2" '
               'stroke-dasharray="3 3"/>')
    out.append('<line x1="92" y1="107" x2="168" y2="107" stroke="currentColor" stroke-width="2"/>')
    out.append('<circle cx="92" cy="107" r="6" fill="#0b0d10" stroke="var(--ink)" stroke-width="1.5"/>')
    out.append('<circle cx="168" cy="107" r="6" fill="#ffffff" stroke="var(--ink)" stroke-width="1.5"/>')
    for x0, x1 in ((120, 100), (140, 160)):
        out.append(f'<line x1="{x0}" y1="84" x2="{x1}" y2="84" stroke="currentColor" stroke-width="1.5"/>')
        out.append(head(x1 + (4 if x1 > x0 else -4), 84, x1 - x0, 0))
    out.append(f'<text x="92" y="136" text-anchor="middle" {TEXT}>black</text>')
    out.append(f'<text x="168" y="136" text-anchor="middle" {TEXT}>white</text>')
    out.append("</svg>")
    return "\n".join(out)


def box_pairs_svg():
    out = [svg_open("A box two cubes long: twelve points, six black and six white, in six linked pairs of one "
                    "black and one white")]
    out += [line(a, b, FAINT) for a, b in LINKS if (a, b) not in PAIRS]
    for i, (a, b) in enumerate(PAIRS):
        color = "var(--accent)" if i == 0 else "currentColor"
        out.append(line(a, b, f'stroke="{color}" stroke-width="2.4"'))
    out += [point(q) for q in PTS]
    out.append("</svg>")
    return "\n".join(out)


def box_diagonals_svg():
    out = [svg_open("The same box with only its four long diagonals drawn: two join black points, drawn solid, "
                    "and two join white points, drawn dashed; all four cross at the middle of the box")]
    out += [line(a, b, FAINT) for a, b in LINKS]
    out += diagonals()
    out += [point(q) for q in PTS]
    out.append("</svg>")
    return "\n".join(out)


def half_curls_svg():
    out = [svg_open("The box's four long diagonals, each with a small hook round it near one end: half a curl "
                    "on each diagonal")]
    out += [line(a, b, FAINT) for a, b in LINKS]
    out += diagonals()
    for a, b in LONG:
        (x1, y1), (x2, y2) = at(a), at(b)
        n = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        nx, ny = -uy, ux
        t = 0.15 if black(a) else 0.85
        cx, cy = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
        sx, sy = cx + 8 * nx, cy + 8 * ny
        ex, ey = cx - 8 * nx, cy - 8 * ny
        qx, qy = cx + 14 * ux, cy + 14 * uy
        out.append(f'<path d="M{sx:.1f} {sy:.1f}Q{qx:.1f} {qy:.1f} {ex:.1f} {ey:.1f}" fill="none" '
                   f'stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/>')
        out.append(head(ex, ey, ex - qx, ey - qy, 6, "var(--accent)"))
    out += [point(q) for q in PTS]
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ tape, drawn with the rules page's ribbon
CURL = TF.COIL_A[:4]
assert all(T.dot(CURL[i], CURL[i + 1]) == 5 for i in range(3)) and CURL[0] == CURL[3]      # three tight turns
assert len({T.WAY[(CURL[i], CURL[i + 1])][2] for i in range(3)}) == 1                       # of one hand

FOUR = None      # the record's ring for a neutrino: the first closed run of four wide bends
for _a in T.V:
    for _b in T.V:
        for _c in T.V:
            _d = T.neg(T.add(T.add(_a, _b), _c))
            _r = (_a, _b, _c, _d)
            if FOUR is None and _d in T.V and all(T.dot(_r[i], _r[(i + 1) % 4]) == -1 for i in range(4)):
                FOUR = list(_r)
assert FOUR is not None and T.closes_as_tape(FOUR)


def along(deg):
    """The eye set `deg` degrees off the corner line (1, 1, 1), so a coil's winding shows."""
    axis = np.array((1.0, 1.0, 1.0)) / math.sqrt(3)
    side = np.array((1.0, -1.0, 0.0)) / math.sqrt(2)
    return axis * math.cos(math.radians(deg)) + side * math.sin(math.radians(deg))


def tape_panels():
    out = {}
    hand = TF.hand_of(TF.COIL_A)
    out["curl"], _ = TF.ribbon_svg(CURL, False, f"One whole turn of tight coil, {hand}-handed: three tight turns "
                                   "winding round a corner line of the cube", view=along(20), right=(1, 1, 1),
                                   axis=(1, 1, 1))
    out["twist"], _ = TF.ribbon_svg([TF.U, TF.U], False, "A straight stretch of tape with a third of a turn of "
                                    "twist on it: the end is turned 120 degrees", twists=[1, 0], view="face on",
                                    note="end turned 120\u00b0", turned=120)
    out["close"], off = TF.ribbon_svg(TF.TRI, True, "Three folds with a third of a turn of twist on each step: "
                                      "the tape comes back by one whole turn and matches itself", [1, 1, 1],
                                      view="face on", half=0.36, note="back by one whole turn")
    assert off == 0.0
    out["neutrino"], off = TF.ribbon_svg(FOUR, True, "A ring of four wide bends with two thirds of twist one way "
                                         "on one step and two thirds the other way on another: the tape comes "
                                         "back matching itself", [2, 0, -2, 0], half=0.36,
                                         note="comes back matching")
    assert off == 0.0
    out["coil"], _ = TF.ribbon_svg(TF.COIL_A, False, f"Two whole turns of tight coil, {hand}-handed, with no twist "
                                   "on it", view=along(35), right=(1, 1, 1), axis=(1, 1, 1))
    return out, hand


# ------------------------------------------------------------------ the ladder, twists meeting, spin
LADDER = [("bare coil", 0), ("down quark", 1), ("up quark", 2), ("electron", 3), ("neutrino", 4)]


def ladder_svg():
    out = [svg_open("Five rows, each a curl of four thirds. The thirds cancelled by twist are drawn empty: none "
                    "for a bare coil, one for a down quark, two for an up quark, three for an electron, four for "
                    "a neutrino. Beside each, its weight in parts: 16, 9, 4, 1, 0")]
    out.append(f'<text x="100" y="22" font-size="11.5" fill="currentColor" opacity="0.8">thirds of curl left</text>')
    out.append(f'<text x="246" y="22" text-anchor="end" font-size="11.5" fill="currentColor" '
               f'opacity="0.8">parts</text>')
    for r, (name, t) in enumerate(LADDER):
        y = 38 + 34 * r
        out.append(f'<text x="12" y="{y + 14}" {TEXT}>{name}</text>')
        for k in range(4):
            x = 100 + 24 * k
            if k < 4 - t:
                out.append(f'<rect x="{x}" y="{y}" width="19" height="19" rx="3" fill="var(--accent)"/>')
            else:
                out.append(f'<rect x="{x}" y="{y}" width="19" height="19" rx="3" fill="none" '
                           f'stroke="currentColor" stroke-width="1.2" opacity="0.55"/>')
                out.append(f'<line x1="{x + 4}" y1="{y + 15}" x2="{x + 15}" y2="{y + 4}" stroke="currentColor" '
                           f'stroke-width="1.2" opacity="0.55"/>')
        out.append(f'<text x="246" y="{y + 14}" text-anchor="end" font-size="13" font-weight="600" '
                   f'fill="currentColor">{(4 - t) ** 2}</text>')
    out.append("</svg>")
    return "\n".join(out)


def wavy(x0, x1, yc, amp=5.0, wave=16.0):
    n = int(abs(x1 - x0) / 2)
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f"{x:.1f},{yc + amp * math.sin(2 * math.pi * abs(x - x0) / wave):.1f}")
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linejoin="round"/>')


def cancel_svg():
    out = [svg_open("Two twists of a third of a turn, one each way, meet and cancel; two photons leave in "
                    "opposite directions")]
    out.append(f'<text x="84" y="30" text-anchor="middle" {TEXT}>a third one way</text>')
    out.append(f'<text x="186" y="30" text-anchor="middle" {TEXT}>a third the other</text>')
    out.append(TF.dial(84, 62, 120, r=15))
    out.append(TF.dial(186, 62, -120, r=15))
    for x0, x1 in ((108, 124), (162, 146)):
        out.append(f'<line x1="{x0}" y1="62" x2="{x1}" y2="62" stroke="currentColor" stroke-width="1.5"/>')
        out.append(head(x1 + (4 if x1 > x0 else -4), 62, x1 - x0, 0))
    out.append('<line x1="135" y1="88" x2="135" y2="112" stroke="currentColor" stroke-width="1.5"/>')
    out.append(head(135, 118, 0, 1))
    out.append(wavy(118, 34, 150))
    out.append(head(26, 150, -1, 0, 8))
    out.append(wavy(152, 236, 150))
    out.append(head(244, 150, 1, 0, 8))
    out.append(f'<text x="72" y="184" text-anchor="middle" {TEXT}>photon</text>')
    out.append(f'<text x="198" y="184" text-anchor="middle" {TEXT}>photon</text>')
    out.append("</svg>")
    return "\n".join(out)


def ring_arrow(cx, cy, rx, ry, a0, a1, color="var(--accent)"):
    """Most of an ellipse, drawn from angle a0 to angle a1 (degrees, clockwise on the page), with a head."""
    x0, y0 = cx + rx * math.cos(math.radians(a0)), cy + ry * math.sin(math.radians(a0))
    x1, y1 = cx + rx * math.cos(math.radians(a1)), cy + ry * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    tx, ty = -rx * math.sin(math.radians(a1)), ry * math.cos(math.radians(a1))
    return (f'<path d="M{x0:.1f} {y0:.1f}A{rx} {ry} 0 {large} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="2.2" stroke-linecap="round"/>' + head(x1 + 0.2 * tx, y1 + 0.2 * ty, tx, ty, 7, color))


def spin_svg():
    out = [svg_open("Spin, drawn three ways. A photon: a straight arrow with one whole turn marked round it. A "
                    "curl that holds twist: a closed loop with half a turn marked round it. And four dials whose "
                    "arrow has turned by nothing, a quarter, a half and three quarters: one beat for each turn")]
    # a photon: goes straight, spin of one
    out.append('<line x1="20" y1="86" x2="104" y2="44" stroke="currentColor" stroke-width="2.4" '
               'stroke-linecap="round"/>')
    out.append(head(110, 41, 2, -1, 8))
    out.append(ring_arrow(60, 66, 9, 17, -60, 250))
    out.append(f'<text x="64" y="112" text-anchor="middle" {TEXT}>photon: spin 1</text>')
    # a curl that holds twist: a half spin
    out.append('<polygon points="168,48 222,60 186,92" fill="none" stroke="currentColor" stroke-width="2.4" '
               'stroke-linejoin="round"/>')
    out.append('<line x1="192" y1="28" x2="192" y2="102" stroke="currentColor" stroke-width="1" '
               'stroke-dasharray="4 4" opacity="0.7"/>')
    out.append(ring_arrow(192, 38, 15, 6, 150, 330))
    out.append(f'<text x="194" y="112" text-anchor="middle" {TEXT}>curl with twist: spin \u00bd</text>')
    # one beat for each turn of the arrow
    for i, deg in enumerate((0, 90, 180, 270)):
        out.append(TF.dial(52 + 52 * i, 158, deg, r=14))
        if i < 3:
            out.append(f'<line x1="{72 + 52 * i}" y1="158" x2="{82 + 52 * i}" y2="158" stroke="currentColor" '
                       f'stroke-width="1.2"/>')
            out.append(head(86 + 52 * i, 158, 1, 0, 5))
    out.append(f'<text x="130" y="200" text-anchor="middle" {TEXT}>one beat for each turn of the arrow</text>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ fill the template
TAPE, HAND = tape_panels()
FIGS = {
    "@@SVG_ONE@@": one_point_svg(),
    "@@SVG_TWO@@": two_points_svg(),
    "@@SVG_BOX@@": box_pairs_svg(),
    "@@SVG_DIAGONALS@@": box_diagonals_svg(),
    "@@SVG_HALF_CURLS@@": half_curls_svg(),
    "@@SVG_CURL@@": TAPE["curl"],
    "@@SVG_TWIST@@": TAPE["twist"],
    "@@SVG_CLOSE@@": TAPE["close"],
    "@@SVG_LADDER@@": ladder_svg(),
    "@@SVG_NEUTRINO@@": TAPE["neutrino"],
    "@@SVG_CANCEL@@": cancel_svg(),
    "@@SVG_COIL@@": TAPE["coil"],
    "@@SVG_SPIN@@": spin_svg(),
    "@@HAND@@": HAND,
    "@@RULES_URL@@": RULES_URL,
}
RULES = (HERE / "rules_page_template.html").read_bytes().decode("utf-8")
STYLE = RULES[RULES.index("<style>"):RULES.index("</style>") + len("</style>")]
PAGE = (HERE / "story_page_template.html").read_bytes().decode("utf-8")
assert PAGE.count("@@STYLE@@") == 1
PAGE = PAGE.replace("@@STYLE@@", STYLE)
for key, value in FIGS.items():
    assert PAGE.count(key) >= 1, key
    PAGE = PAGE.replace(key, value)
assert "@@" not in PAGE
out = HERE / "from_one_point_to_a_particle.html"
out.write_bytes(PAGE.encode("utf-8"))
print(f"wrote {out.name}: {len(PAGE):,} characters; the coil drawn is {HAND}-handed; neutrino ring {FOUR}")
