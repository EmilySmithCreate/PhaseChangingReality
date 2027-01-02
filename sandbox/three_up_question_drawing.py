"""A drawing to explain one question asked of her (30 December 2026, UTC; ours; a drawing, not a result).

The question: in the three-up loop, are there two wide bends as in a proton's ring, and if so what makes
them, when no two twists are opposite?

Both shapes are read from the lattice, not sketched: the bare triangle (three flat turns), and the first of
the four five-cornered rings with 10 tight turns that sandbox/shape_numbers_look.py lists (three folds, two
wide bends, stretches of 0, 3, 3, 2 and 2 tight turns). Which ring is a proton is not known; the quarks are
drawn at the folds for the drawing only (where the twists sit is open by her word).

Usage: python sandbox/three_up_question_drawing.py
Writes sandbox/drawings/three_up_question_2026-12-30.png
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shape_numbers_look as S  # noqa: E402

DARK = "#333333"
GREY = "#555555"
BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"


def proton_kind_ring():
    """The first (by its key) of the five-cornered rings with exactly 10 tight turns, and how many there are."""
    seen = {}
    for full, steps in S.five_corner_rings(10):
        ring = S.Ring(full, steps)
        if ring.tight == 10:
            seen.setdefault(ring.key(), ring)
    return seen[sorted(seen)[0]], len(seen)


def project(pts, corners):
    """Flatten onto the ring's own best plane; turn it so the wide bends (if any) are at the top."""
    p = np.array(pts, float)
    p -= p.mean(axis=0)
    _u, _s, vt = np.linalg.svd(p, full_matrices=False)
    xy = p @ vt[:2].T
    depth = p @ vt[2]
    wides = [xy[i] for i, kd in corners if kd == "l"]
    folds = [xy[i] for i, kd in corners if kd == "f"]
    if wides:
        d = np.mean(wides, axis=0) - np.mean(folds, axis=0)
        ang = math.pi / 2 - math.atan2(d[1], d[0])
    else:
        ang = math.pi / 2 - math.atan2(xy[0][1], xy[0][0])
    c, s = math.cos(ang), math.sin(ang)
    xy = xy @ np.array([[c, s], [-s, c]])
    return xy, depth


def draw_ring(ax, xy, depth, corners, stretches, quarks, wide_open):
    n = len(xy)
    coil = {i % n for st in stretches if len(st) >= 2 for i in st}
    order = sorted(range(n), key=lambda i: depth[i] + depth[(i + 1) % n])
    for z, i in enumerate(order):
        a, b = xy[i], xy[(i + 1) % n]
        lw = 6.0 if i in coil else 2.4
        ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=lw + 5, solid_capstyle="round", zorder=10 + z)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=DARK, lw=lw, solid_capstyle="round", zorder=10.5 + z)
    top = 10 + n + 2
    for st in stretches:                      # the tight turns: the joints inside a stretch
        for j in st[:-1]:
            q = xy[(j + 1) % n]
            ax.plot(q[0], q[1], "o", ms=5.5, mfc="white", mec=DARK, mew=1.2, zorder=top)
    center = xy.mean(axis=0)
    fold_places = []
    for idx, kd in corners:
        q = xy[idx % n]
        if kd == "f":
            ax.plot(q[0], q[1], "s", ms=13, mfc="white", mec=DARK, mew=2.2, zorder=top + 1)
            fold_places.append(q)
        elif wide_open:
            ax.plot(q[0], q[1], "D", ms=17, mfc="white", mec=GREEN, mew=2.4, zorder=top + 1)
            ax.text(q[0], q[1] - 0.03, "?", ha="center", va="center", fontsize=15, fontweight="bold",
                    color=GREEN, zorder=top + 2)
        else:
            ax.plot(q[0], q[1], "D", ms=14, mfc=GREEN, mec=DARK, mew=1.4, zorder=top + 1)
    for q, name in zip(fold_places, quarks):
        out = q - center
        out = out / np.linalg.norm(out)
        pos = q + 1.45 * out
        color = BLUE if name == "u" else ORANGE
        ax.plot(pos[0], pos[1], "o", ms=33, mfc=color, mec="white", mew=1.5, zorder=top + 3)
        ax.text(pos[0], pos[1], "up" if name == "u" else "down", ha="center", va="center", fontsize=10,
                color="white", fontweight="bold", zorder=top + 4)
    wides = [xy[idx % n] for idx, kd in corners if kd == "l"]
    if wides:
        mid = np.mean(wides, axis=0)
        ax.text(mid[0], max(w[1] for w in wides) + 1.15, "are these two here?" if wide_open else "two wide bends",
                ha="center", va="bottom", fontsize=12, color=GREEN, fontweight="bold", zorder=top + 5)
    return fold_places


def main() -> None:
    ring, shapes = proton_kind_ring()
    assert shapes == 4, shapes
    xy5, depth5 = project(ring.pts, ring.corners)

    tri_pts = [(0, 0, 0), (2, -1, -1), (1, 1, -2)]          # steps (2,-1,-1), (-1,2,-1), (-1,-1,2): three flat turns
    tri_corners = [(0, "f"), (1, "f"), (2, "f")]
    tri_stretches = [[0], [1], [2]]
    xy3, depth3 = project(tri_pts, tri_corners)

    span = max(np.abs(xy5).max(axis=0)) + 2.5
    fig, axes = plt.subplots(1, 3, figsize=(18, 10.2), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.835, bottom=0.335, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-span, span)
        ax.set_ylim(-span, span)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.957, "The question about the loop of three up quarks", ha="center", fontsize=21,
             fontweight="bold", color="black")
    fig.text(0.5, 0.912, "Are there two wide bends in it, as in a proton's ring?  If so, what makes them, "
             "when no two twists are opposite?", ha="center", fontsize=16, color=DARK)

    titles = [
        ("a", "A proton's ring: five corners, so coil fits"),
        ("b", "Three ups by the rule of 28 December"),
        ("c", "Three ups by your words of 30 December"),
    ]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.08, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.15, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    # a: the proton's kind of ring, up up down
    draw_ring(axes[0], xy5, depth5, ring.corners, ring.stretches, ["u", "d", "u"], wide_open=False)
    # b: the bare triangle, three ups
    draw_ring(axes[1], xy3, depth3, tri_corners, tri_stretches, ["u", "u", "u"], wide_open=False)
    # c: the same five-cornered ring, three ups, the wide bends in question
    draw_ring(axes[2], xy5, depth5, ring.corners, ring.stretches, ["u", "u", "u"], wide_open=True)

    notes = [
        "Up, up, down. The down's twist is the other hand to the ups'.\n"
        "Your yes of 28 December: a wide bend is made only where\n"
        "opposite twists pull together. Here there are opposite twists,\n"
        "so the two wide bends are allowed, and with five corners\n"
        "the ring closes with coil on it.",
        "Three twists of one hand: nothing opposite, so no wide bend.\n"
        "That leaves three corners, and on the lattice three corners\n"
        "close only as this bare triangle, with no coil at all\n"
        "(the count of 28 December). Drawn at the same scale as a and c.\n"
        "Yet this particle is measured at 1,232 MeV.",
        "\"The coil is in the loop. A coil holds each quark. Then they\n"
        "spread to balanced distances.\" For coil to fit, the loop needs\n"
        "more than three corners, as in a.\n"
        "Are these two wide bends there?  If yes, what makes them,\n"
        "with no two twists opposite?",
    ]
    for ax, note in zip(axes, notes):
        ax.text(0.5, -0.03, note, transform=ax.transAxes, ha="center", va="top", fontsize=12.2, color=DARK,
                linespacing=1.45)

    handles = [
        Line2D([0], [0], color=DARK, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="stretch of coil: tight turns (the small rings), all of one hand"),
        Line2D([0], [0], color=DARK, lw=2.4, label="a single step with no tight turn"),
        Line2D([0], [0], color="none", marker="s", ms=12, mfc="white", mec=DARK, mew=2.2, label="fold (a flat turn)"),
        Line2D([0], [0], color="none", marker="D", ms=12, mfc=GREEN, mec=DARK, mew=1.4,
               label="wide bend (a loose turn)"),
        Line2D([0], [0], color="none", marker="o", ms=15, mfc=BLUE, mec="white",
               label="up quark: two thirds of twist, one hand"),
        Line2D([0], [0], color="none", marker="o", ms=15, mfc=ORANGE, mec="white",
               label="down quark: one third of twist, the other hand"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.075), ncol=3, frameon=False,
               fontsize=11.5, columnspacing=2.5, handletextpad=0.9, labelspacing=0.9)
    fig.text(0.5, 0.028,
             "Both shapes are read from the lattice: the bare triangle, and one of the four rings with five corners "
             "and 10 tight turns (under two coils). Each is drawn flat, seen from straight above;\nthe five-cornered ring "
             "really rises and dips by about one step. Which ring is a proton is not known. The quarks are drawn at "
             "the folds for the drawing only: where the twists sit is open.",
             ha="center", fontsize=10.2, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "three_up_question_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print("ring: tight turns", ring.tight, "steps", ring.n, "corners", ring.corners,
          "stretches", [len(s) - 1 for s in ring.stretches])
    print("depth range of the five-cornered ring (lattice units):", round(float(depth5.min()), 2),
          round(float(depth5.max()), 2))


if __name__ == "__main__":
    main()
