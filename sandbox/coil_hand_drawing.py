"""What a change of hand looks like (30 December 2026, UTC; ours; a drawing, not a result).

For her question of the day: "I thought, all matter coil is the same handedness, geometrically how coil
switching handedness look?"

Three panels: (a) a coil of one hand, (b) a coil of the other hand, its mirror image, (c) a change of hand
at a fold, and under it what one hand followed at once by the other makes with no fold between. The coils
are SKETCHES of the winding, smoothed and widened so that it shows; the small triangles in a and b, the
angle at the fold in c and the zigzag are read from the lattice of sandbox/tape_rings_look.py.

Usage: python sandbox/coil_hand_drawing.py
Writes sandbox/drawings/coil_hand_2026-12-30.png
"""
from __future__ import annotations

import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape_rings_look as R  # noqa: E402
import three_up_four_folds_drawing as F  # noqa: E402

DARK, GREY, PURPLE = "#333333", "#6B6B6B", "#AA4499"
DARK_BACK, PURPLE_BACK = "#B5B5B5", "#E3BEDB"


def coil(ax, p0, p1, turns, hand, radius, z=10, lean=0.85, taper=None):
    """A smooth coil from p0 to p1, seen from the side and a little from the front, so the turns show as
    loops: near strands heavy, far strands light. taper "start" or "end" lets it shrink to nothing there.

    hand +1 winds the way a common screw does (right-handed) for a tape running from p0 to p1.
    """
    p0, p1 = np.array(p0, float), np.array(p1, float)
    a = (p1 - p0) / np.linalg.norm(p1 - p0)
    n = np.array([-a[1], a[0]])  # a, n and the line toward the viewer make a right-handed set
    th = np.linspace(math.pi / 2, math.pi / 2 + 2 * math.pi * turns, int(160 * turns) + 1)
    s = (th - th[0]) / (th[-1] - th[0])
    amp = np.full_like(s, radius)
    ramp = 0.9 / turns
    if taper == "start":
        amp = radius * np.minimum(1.0, s / ramp)
    elif taper == "end":
        amp = radius * np.minimum(1.0, (1.0 - s) / ramp)
    depth = hand * amp * np.sin(th)
    pts = (p0[None, :] + s[:, None] * (p1 - p0)[None, :] + (amp * np.cos(th))[:, None] * n[None, :]
           + (lean * depth)[:, None] * a[None, :])
    front_c, back_c = (DARK, DARK_BACK) if hand > 0 else (PURPLE, PURPLE_BACK)
    mid = (depth[:-1] + depth[1:]) / 2
    runs, start = [], 0
    for i in range(1, len(mid) + 1):
        if i == len(mid) or (mid[i] >= 0) != (mid[start] >= 0):
            runs.append((start, i, mid[start] >= 0))
            start = i
    for i0, i1, front in runs:
        if not front:
            ax.plot(pts[i0:i1 + 1, 0], pts[i0:i1 + 1, 1], color=back_c, lw=3.2, solid_capstyle="round", zorder=z)
    for i0, i1, front in runs:
        if front:
            ax.plot(pts[i0:i1 + 1, 0], pts[i0:i1 + 1, 1], color="white", lw=11, solid_capstyle="butt", zorder=z + 1)
            ax.plot(pts[i0:i1 + 1, 0], pts[i0:i1 + 1, 1], color=front_c, lw=6.5, solid_capstyle="round", zorder=z + 2)


def arrow(ax, p0, p1, color=GREY, lw=1.6, z=30, scale=16):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=scale, color=color, lw=lw, zorder=z,
                                 shrinkA=0, shrinkB=0))


def one_turn_end_on(hand):
    """The lattice's three steps of one turn, seen straight down their corner line, the tape coming nearer."""
    v = (2, 1, 1)
    pole = np.array([1.0, 1.0, 1.0]) / math.sqrt(3)
    r = R._TIGHT[(v, hand)]
    steps = [v, R.T[r][v], R.T[r][R.T[r][v]]]
    assert R.T[r][steps[2]] == v and tuple(sum(s[i] for s in steps) for i in range(3)) == (4, 4, 4)
    e1 = np.cross(pole, [1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(pole, e1)  # e1 x e2 = pole: the viewer stands ahead of the tape and looks back along the line
    pts = [np.zeros(3)]
    for s in steps:
        pts.append(pts[-1] + np.array(s, float))
    xy = np.array([[p @ e1, p @ e2] for p in pts])
    area = 0.5 * sum(xy[i][0] * xy[i + 1][1] - xy[i + 1][0] * xy[i][1] for i in range(3))
    return xy, area


def draw_end_on(ax, center, hand, color, scale=6.4):
    xy, area = one_turn_end_on(hand)
    assert (area > 0) == (hand > 0), "the common-screw hand goes round anticlockwise as it comes toward you"
    xy = (xy - xy[:3].mean(axis=0)) * scale + np.array(center)
    for i in range(3):
        a, b = xy[i], xy[i + 1]
        d = (b - a) / np.linalg.norm(b - a)
        arrow(ax, a + 0.42 * d, b - 0.42 * d, color=color, lw=4.5, scale=26)
        m = (a + b) / 2
        out = m - np.array(center)
        out /= np.linalg.norm(out)
        ax.text(*(m + 1.25 * out), f"step {i + 1}", ha="center", va="center", fontsize=11, color=GREY)
    ax.plot(center[0], center[1], "o", ms=8, color=GREY, zorder=31)
    side = 1 if hand > 0 else -1  # the label goes on the side where no step's name sits
    ax.plot([center[0] + side * 0.3, center[0] + side * 4.6], [center[1], center[1]], color=GREY, lw=1.0, zorder=30)
    ax.text(center[0] + side * 4.8, center[1], "the corner line,\ncoming toward you", ha="left" if side > 0 else "right",
            va="center", fontsize=10, color=GREY, linespacing=1.2)
    return "anticlockwise" if area > 0 else "clockwise"


def fold_angle():
    """The bend between the lines of two neighboring stretches in the ring of four folds, in degrees."""
    ring = F.four_fold_ring(16)
    n = ring.n
    steps = [tuple(int(round(b[i] - a[i])) for i in range(3)) for a, b in zip(ring.pts, ring.pts[1:] + ring.pts[:1])]
    dirs = []
    for st in ring.stretches:
        v = steps[st[0] % n]
        line = [p for p in R.POLES if abs(R.dot(v, p)) == 4]
        assert len(line) == 1 and all(abs(R.dot(steps[i % n], line[0])) == 4 for i in st)
        sign = 1 if R.dot(v, line[0]) > 0 else -1
        dirs.append(sign * np.array(line[0], float) / math.sqrt(3))
    bends = [math.degrees(math.acos(max(-1.0, min(1.0, float(dirs[i] @ dirs[(i + 1) % 4]))))) for i in range(4)]
    assert max(bends) - min(bends) < 1e-6
    return bends[0]


def main() -> None:
    bend = fold_angle()
    v = (2, 1, 1)
    w = R.T[R._TIGHT[(v, 1)]][v]
    assert R.T[R._TIGHT[(w, -1)]][w] == v
    zig = math.degrees(math.acos(R.dot(v, w) / 6.0))

    fig, axes = plt.subplots(1, 3, figsize=(18, 10.6), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.835, bottom=0.30, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-10, 10)
        ax.set_ylim(-10.6, 9.4)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.957, "What a change of hand looks like", ha="center", fontsize=21, fontweight="bold")
    fig.text(0.5, 0.912, "\"geometrically how coil switching handedness look?\"   (your words, 30 December)",
             ha="center", fontsize=15, color=DARK)
    titles = [("a", "Coil of one hand (right-handed)"),
              ("b", "Coil of the other hand (left-handed)"),
              ("c", "A change of hand, at a fold")]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.08, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.15, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    sense = {}
    for ax, hand, color in ((axes[0], 1, DARK), (axes[1], -1, PURPLE)):
        coil(ax, (-7.2, 4.9), (7.2, 4.9), 4, hand, 1.7)
        arrow(ax, (-7.6, 8.2), (-3.2, 8.2))
        ax.text(-2.8, 8.2, "the tape runs this way", ha="left", va="center", fontsize=11, color=GREY)
        sense[hand] = draw_end_on(ax, (-1.6 * hand, -4.9), hand, color)
        ax.text(0.0, 0.6, "one turn on the lattice, seen end on:", ha="center", va="center", fontsize=11.5,
                color=DARK)
        ax.text(0.0, -9.5, f"three straight steps, going round {sense[hand]}", ha="center", va="center",
                fontsize=11.5, color=DARK)

    ax = axes[2]
    half = math.radians(bend) / 2
    length = 10.2
    fold = np.array([0.0, 7.6])
    start = fold - length * np.array([math.cos(half), math.sin(half)])
    end = fold + length * np.array([math.cos(half), -math.sin(half)])
    coil(ax, start, fold, 3.5, 1, 1.15, taper="end")
    coil(ax, fold, end, 3.5, -1, 1.15, taper="start")
    ax.plot(fold[0], fold[1], "s", ms=15, mfc="white", mec=DARK, mew=2.2, zorder=40)
    ax.text(fold[0] + 1.0, fold[1] + 0.2, "fold", ha="left", va="center", fontsize=12, color=DARK)
    ax.text(start[0] - 0.6, start[1] + 5.4, "winding\none way", ha="center", va="center", fontsize=11, color=DARK,
            linespacing=1.2)
    ax.text(end[0] + 0.6, end[1] + 5.4, "winding\nthe other", ha="center", va="center", fontsize=11, color=PURPLE,
            linespacing=1.2)
    arrow(ax, start + np.array([-2.3, 0.4]), start + np.array([-2.3, 0.4]) + 2.6 * np.array([math.cos(half), math.sin(half)]))
    # one hand followed at once by the other, with no fold between: the lattice's own flat zigzag
    ax.text(0.0, -4.3, "with no fold between, one hand then the other at once:", ha="center", va="center",
            fontsize=11.5, color=DARK)
    step = 2.3
    up = np.array([math.cos(math.radians(zig / 2)), math.sin(math.radians(zig / 2))]) * step
    dn = np.array([up[0], -up[1]])
    p = np.array([-7 * up[0] / 2 * 1.0, -6.9])
    zz = [p]
    for i in range(7):
        zz.append(zz[-1] + (up if i % 2 == 0 else dn))
    zz = np.array(zz)
    zz[:, 0] -= zz[:, 0].mean()
    ax.plot(zz[:, 0], zz[:, 1], color=GREY, lw=4.0, solid_capstyle="round", solid_joinstyle="round", zorder=10)
    for i in range(1, 7):
        ax.plot(zz[i, 0], zz[i, 1], "o", ms=9, mfc=DARK if i % 2 else PURPLE, mec="white", mew=1.2, zorder=12)
    ax.text(0.0, -9.5, "a flat zigzag: no coil", ha="center", va="center", fontsize=11.5, color=DARK)

    notes = [
        "It winds the way a common screw does. On the lattice\n"
        "a coil keeps to one of the cube's four corner lines,\n"
        "three straight steps to a turn. Seen end on, with the\n"
        f"tape coming toward you, they go round {sense[1]}.",
        "The mirror image of a. The three steps go round\n"
        f"{sense[-1]}. A mirror turns every coil of a loop over and\n"
        "leaves the loop on the same color of point, so the hand\n"
        "of a coil and the color of its points are two separate things.",
        "The tape runs along one corner line winding one way,\n"
        "folds onto another corner line, and runs on winding the\n"
        "other way: the kink where a coiled phone cord reverses.\n"
        "A fold may also leave the hand as it was.",
    ]
    for ax, note in zip(axes, notes):
        ax.text(0.5, -0.03, note, transform=ax.transAxes, ha="center", va="top", fontsize=12.2, color=DARK,
                linespacing=1.45)

    handles = [
        Line2D([0], [0], color=DARK, lw=6.5, solid_capstyle="round", label="right-handed coil, the strand nearer you"),
        Line2D([0], [0], color=DARK_BACK, lw=3.2, solid_capstyle="round", label="the same coil, the strand behind"),
        Line2D([0], [0], color=PURPLE, lw=6.5, solid_capstyle="round", label="left-handed coil, the strand nearer you"),
        Line2D([0], [0], color=PURPLE_BACK, lw=3.2, solid_capstyle="round", label="the same coil, the strand behind"),
        Line2D([0], [0], color="none", marker="s", ms=12, mfc="white", mec=DARK, mew=2.2, label="fold (a flat turn)"),
        Line2D([0], [0], color=GREY, lw=4.0, marker="o", ms=9, mfc=DARK, mec="white",
               label="tight turns of one hand and the other, in turn"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.078), ncol=3, frameon=False,
               fontsize=11.5, columnspacing=2.5, handletextpad=0.9, labelspacing=0.9)
    fig.text(0.5, 0.012,
             "The coils are sketches of the winding, smoothed and widened so that it shows: on the lattice one turn "
             "is three straight steps and is about seven times as long as it is wide.\n"
             f"Read from the lattice: the triangles in a and b; the bend of {bend:.1f} degrees between the two corner "
             f"lines at the fold in c (as in the ring of four folds); the zigzag ({zig:.1f} degrees at each turn).\n"
             "The counting behind the notes is a look (sandbox/coil_hand_look.py), not yet audited.",
             ha="center", fontsize=10.0, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "coil_hand_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print(f"bend between neighboring stretches' lines in the ring of four folds: {bend:.3f} degrees")
    print(f"zigzag turn: {zig:.3f} degrees; end on: hand +1 goes round {sense[1]}, hand -1 {sense[-1]}")


if __name__ == "__main__":
    main()
