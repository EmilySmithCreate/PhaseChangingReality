"""The three colors as they lie on boxes (31 December 2026, UTC; ours; a drawing, not a result).

For her words of the day: "imagine a point in the middle of four cubes with another four cubes on top
that point can go on a box diagonal to any of those eight cubes. Each cube 3 way angle is part of 3 boxes,
up, right, and left. Can u show me diagram of colors as they might lay out on boxes, given that versions
the colors are not having a meaningful difference so maybe that cannot be seen from the macro
perspective".

Four panels, every position read from the lattice of the geometry handover (`tape_lattice.py`):
(a) the eight cubes round a point, and the three two-cube boxes one cube's corner belongs to;
(b) the 24 ways on, eight of each color, with the eight that every count so far has used ringed;
(c) one 2 x 2 x 3 box with a triangle in it, each step lying in a box of its own color;
(d) the same triangle turned a third of the way round its corner line: the colors change places and
    nothing else does.

Usage: python sandbox/box_colors_drawing.py
Writes sandbox/drawings/box_colors_2026-12-31.png
"""
import itertools
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

DARK, GREY, FAINT = "#333333", "#6B6B6B", "#C9C9C9"
COL = {"x": "#D55E00", "y": "#0072B2", "z": "#009E73"}  # safe for the common kinds of color blindness
NAME = {"x": "right", "y": "left", "z": "up"}


def box_faces(lo, hi):
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    c = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    idx = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (0, 3, 7, 4)]
    return [[c[i] for i in f] for f in idx]


def draw_box(ax, lo, hi, color, alpha=0.13, lw=1.4, edge_alpha=0.9):
    ax.add_collection3d(Poly3DCollection(box_faces(lo, hi), facecolors=color, alpha=alpha, edgecolors="none"))
    for f in box_faces(lo, hi):
        xs, ys, zs = zip(*(f + [f[0]]))
        ax.plot(xs, ys, zs, color=color, lw=lw, alpha=edge_alpha)


def grid(ax, nx_, ny_, nz_, origin=(0, 0, 0), color=FAINT, lw=0.7):
    ox, oy, oz = origin
    for y, z in itertools.product(range(ny_ + 1), range(nz_ + 1)):
        ax.plot([ox, ox + nx_], [oy + y, oy + y], [oz + z, oz + z], color=color, lw=lw)
    for x, z in itertools.product(range(nx_ + 1), range(nz_ + 1)):
        ax.plot([ox + x, ox + x], [oy, oy + ny_], [oz + z, oz + z], color=color, lw=lw)
    for x, y in itertools.product(range(nx_ + 1), range(ny_ + 1)):
        ax.plot([ox + x, ox + x], [oy + y, oy + y], [oz, oz + nz_], color=color, lw=lw)


def step_box(p, v):
    """The two-cube box whose long diagonal is the step v from the point p."""
    q = TL.add(p, v)
    return tuple(min(a, b) for a, b in zip(p, q)), tuple(max(a, b) for a, b in zip(p, q))


def setup(ax, lim, elev=20, azim=-62):
    ax.set_proj_type("ortho")
    ax.view_init(elev=elev, azim=azim)
    (x0, x1), (y0, y1), (z0, z1) = lim
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_zlim(z0, z1)
    ax.set_box_aspect((x1 - x0, y1 - y0, z1 - z0))
    ax.set_axis_off()


def main():
    fig = plt.figure(figsize=(17, 15.5), dpi=150)
    fig.suptitle("The three colors as they lie on boxes", fontsize=22, color=DARK, y=0.975)
    fig.text(0.5, 0.945, "A step runs corner to corner of a box two cubes long. Its color is the way that box points: "
             "right, left or up.", ha="center", fontsize=13.5, color=GREY)

    # ------------------------------------------------------------------ (a) eight cubes, three boxes
    ax = fig.add_subplot(2, 2, 1, projection="3d")
    setup(ax, ((-1.1, 2.1), (-1.1, 2.1), (-1.1, 2.1)), elev=24, azim=-128)
    grid(ax, 2, 2, 2, origin=(-1, -1, -1))
    draw_box(ax, (0, 0, 0), (1, 1, 1), GREY, alpha=0.10, lw=1.6)
    for v in ((2, 1, 1), (1, 2, 1), (1, 1, 2)):
        c = TL.color(v)
        lo, hi = step_box((0, 0, 0), v)
        draw_box(ax, lo, hi, COL[c], alpha=0.10, lw=1.8)
        ax.plot([0, v[0]], [0, v[1]], [0, v[2]], color=COL[c], lw=4.2, solid_capstyle="round")
        ax.scatter([v[0]], [v[1]], [v[2]], color=COL[c], s=46, depthshade=False)
        ax.text(1.16 * v[0], 1.16 * v[1], 1.16 * v[2] + 0.10, NAME[c], color=COL[c], fontsize=15,
                fontweight="bold", ha="center", va="center", zorder=60,
                bbox=dict(facecolor="white", edgecolor="none", alpha=0.75, pad=1.5))
    ax.scatter([0], [0], [0], color=DARK, s=90, depthshade=False, zorder=50)
    ax.set_title("a. Eight cubes meet at the point.\nThe corner of one cube (grey) belongs to three boxes:\n"
                 "one pointing right, one left, one up.", fontsize=13.5, color=DARK, pad=2)

    # ------------------------------------------------------------------ (b) the 24 ways on
    ax = fig.add_subplot(2, 2, 2, projection="3d")
    setup(ax, ((-2.3, 2.3), (-2.3, 2.3), (-2.3, 2.3)))
    grid(ax, 2, 2, 2, origin=(-1, -1, -1), lw=0.55)
    v0 = (2, 1, 1)
    ax.plot([-v0[0], 0], [-v0[1], 0], [-v0[2], 0], color=GREY, lw=7.5, alpha=0.45, solid_capstyle="round")
    ax.text(-1.12 * v0[0], -1.12 * v0[1], -1.12 * v0[2] - 0.30, "the tape arrives along this line;\ngoing back along it is one of the 24",
            color=GREY, fontsize=11, ha="center", va="top", linespacing=1.15, zorder=60,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=1.5))
    for w in TL.V:
        c = TL.color(w)
        ax.plot([0, w[0]], [0, w[1]], [0, w[2]], color=COL[c], lw=2.4, solid_capstyle="round")
        used = w in TL.NEXT[v0]
        ax.scatter([w[0]], [w[1]], [w[2]], s=150 if used else 34, facecolors="white" if used else COL[c],
                   edgecolors=DARK if used else COL[c], linewidths=2.2 if used else 0.8, depthshade=False, zorder=40)
        if used:
            ax.scatter([w[0]], [w[1]], [w[2]], s=34, color=COL[c], depthshade=False, zorder=41)
    ax.scatter([0], [0], [0], color=DARK, s=90, depthshade=False, zorder=50)
    ax.text(1.10 * v0[0], 1.10 * v0[1], 1.10 * v0[2] + 0.16, "straight on", color=COL["x"], fontsize=11.5,
            ha="left", va="bottom", zorder=60, bbox=dict(facecolor="white", edgecolor="none", alpha=0.8, pad=1.5))
    ax.set_title("b. The ways on from the point: 8 cubes × 3 boxes = 24,\n8 of each color, back where it came among them.\n"
                 "Ringed in black: the 8 that every count so far has used.", fontsize=13.5, color=DARK, pad=2)

    # ------------------------------------------------------------------ (c) one 2 x 2 x 3 box
    ax = fig.add_subplot(2, 2, 3, projection="3d")
    setup(ax, ((-0.1, 2.1), (-0.1, 2.1), (-0.1, 3.1)))
    grid(ax, 2, 2, 3, lw=0.6)
    draw_box(ax, (0, 0, 0), (2, 2, 3), GREY, alpha=0.0, lw=1.5)
    p = (0, 1, 0)
    steps = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
    assert TL.is_ring(steps)
    for v in steps:
        c = TL.color(v)
        lo, hi = step_box(p, v)
        draw_box(ax, lo, hi, COL[c], alpha=0.16, lw=1.6)
        q = TL.add(p, v)
        ax.plot([p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color=COL[c], lw=5.0, solid_capstyle="round", zorder=30)
        p = q
    p = (0, 1, 0)
    for v in steps:
        ax.scatter([p[0]], [p[1]], [p[2]], color=DARK, s=70, depthshade=False, zorder=50)
        p = TL.add(p, v)
    ax.set_title("c. One 2 × 2 × 3 box with a loop of three steps in it.\nEach step lies in a box of its own color, "
                 "one of each.\nThree steps close in no other way.", fontsize=13.5, color=DARK, pad=2)

    # ------------------------------------------------------------------ (d) the colors change places
    ax = fig.add_subplot(2, 2, 4)
    ax.set_aspect("equal")
    ax.set_axis_off()
    ax.set_xlim(-5.6, 5.6)
    ax.set_ylim(-4.4, 4.1)
    r = 1.75

    def tri(cx, cy, order):
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (90, 210, 330)]
        for i, c in enumerate(order):
            a, b = pts[i], pts[(i + 1) % 3]
            ax.plot([a[0], b[0]], [a[1], b[1]], color=COL[c], lw=7, solid_capstyle="round")
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            ox, oy = mx - cx, my - cy
            n = math.hypot(ox, oy)
            ax.text(mx + 0.72 * ox / n, my + 0.72 * oy / n, NAME[c], color=COL[c], fontsize=14, fontweight="bold",
                    ha="center", va="center")
        for a in pts:
            ax.plot(a[0], a[1], "o", ms=9, color=DARK, zorder=10)

    tri(-2.9, 0.9, ["x", "y", "z"])
    tri(2.9, 0.9, ["z", "x", "y"])
    ax.annotate("", xy=(1.0, 0.9), xytext=(-1.0, 0.9), arrowprops=dict(arrowstyle="-|>", color=GREY, lw=2.0,
                                                                         mutation_scale=22))
    ax.text(0, 1.45, "a third of a turn\nround its corner line", ha="center", va="bottom", fontsize=12, color=GREY)
    ax.text(0, -2.0, "The same loop, seen straight down the cube's corner line it lies across.\n"
            "Turn it a third of the way round and each side lies where the next color's side lay.\n"
            "The loop looks exactly as it did: every length and every angle is the same.\n"
            "So which color is which cannot be seen from outside: only that there are three,\n"
            "and that the loop holds one of each.",
            ha="center", va="top", fontsize=12.5, color=DARK, linespacing=1.45)
    ax.set_title("d. Why the colors do not show from far off", fontsize=13.5, color=DARK, pad=2)

    fig.text(0.5, 0.018, "A drawing, not a result. Positions are read from the lattice of the geometry handover "
             "(31 December 2026). Counts: sandbox/eight_cubes_look.py and sandbox/one_box_look.py.",
             ha="center", fontsize=11, color=GREY)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.04, wspace=0.02, hspace=0.10)
    out = os.path.join(HERE, "drawings", "box_colors_2026-12-31.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)


if __name__ == "__main__":
    main()
