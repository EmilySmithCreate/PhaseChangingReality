"""A second drawing for the three-up loop (30 December 2026, UTC; ours; a drawing, not a result).

After her words of the day: "The same stretch of coil isn't doing both twists, they are on diff coils. Why
can't there be bend in the lengths in the coil? Or a larger loop with stretches of coil between the tight
angles? And folds without twist are allowed , they are all involved in fold though, twists are".

Three panels at one scale, every shape read from the lattice: (a) the five-cornered ring of the first
drawing with each quark on its own stretch of coil; (b) the bare triangle, the only ring with three corners
(sandbox/three_corner_why_look.py, exact for every length); (c) the ring of four folds with 16 tight turns,
three stretches holding an up each and the fourth bare. Which stretches hold the twists is not known; they
are placed for the drawing only. Panel c is OUR reading of her words and is asked of her.

Usage: python sandbox/three_up_four_folds_drawing.py
Writes sandbox/drawings/three_up_four_folds_2026-12-30.png
"""
from __future__ import annotations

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
import tape_rings_look as R  # noqa: E402
import three_up_question_drawing as D  # noqa: E402

DARK, GREY, BLUE, ORANGE, GREEN = D.DARK, D.GREY, D.BLUE, D.ORANGE, D.GREEN


def four_fold_ring(tight):
    u = (2, 1, 1)
    for d, v, s_t, s_l, nf, par, used in S._chains(u, 4, tight):
        if d == (0, 0, 0) and v == u and s_t == 0 and s_l == 0 and nf == 4 and used == tight:
            steps = R._expand(u, [(a, b) for a, b, _ in par])
            if R._simple(steps):
                return S.Ring(par, steps)
    raise SystemExit("no ring of four folds found")


def draw(ax, xy, depth, corners, stretches, quarks, bare_label=None):
    """quarks: {index of stretch: "u" or "d"}; bare_label: index of a stretch to mark as holding no twist."""
    n = len(xy)
    coil = {i % n for st in stretches if len(st) >= 2 for i in st}
    order = sorted(range(n), key=lambda i: depth[i] + depth[(i + 1) % n])
    for z, i in enumerate(order):
        a, b = xy[i], xy[(i + 1) % n]
        lw = 6.0 if i in coil else 2.4
        ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=lw + 5, solid_capstyle="round", zorder=10 + z)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=DARK, lw=lw, solid_capstyle="round", zorder=10.5 + z)
    top = 10 + n + 2
    for st in stretches:
        for j in st[:-1]:
            q = xy[(j + 1) % n]
            ax.plot(q[0], q[1], "o", ms=5.5, mfc="white", mec=DARK, mew=1.2, zorder=top)
    for idx, kd in corners:
        q = xy[idx % n]
        if kd == "f":
            ax.plot(q[0], q[1], "s", ms=13, mfc="white", mec=DARK, mew=2.2, zorder=top + 1)
        else:
            ax.plot(q[0], q[1], "D", ms=14, mfc=GREEN, mec=DARK, mew=1.4, zorder=top + 1)
    center = xy.mean(axis=0)

    def middle(si):
        st = stretches[si]
        pts = [xy[i % n] for i in st] + [xy[(st[-1] + 1) % n]]
        return np.mean(pts, axis=0)

    for si, name in quarks.items():
        m = middle(si)
        out = (m - center) / np.linalg.norm(m - center)
        pos = m + 2.35 * out
        color = BLUE if name == "u" else ORANGE
        ax.plot([m[0], pos[0]], [m[1], pos[1]], color=color, lw=1.6, zorder=top + 2)
        ax.plot(pos[0], pos[1], "o", ms=33, mfc=color, mec="white", mew=1.5, zorder=top + 3)
        ax.text(pos[0], pos[1], "up" if name == "u" else "down", ha="center", va="center", fontsize=10,
                color="white", fontweight="bold", zorder=top + 4)
    if bare_label is not None:
        m = middle(bare_label)
        out = (m - center) / np.linalg.norm(m - center)
        pos = m + 2.9 * out
        ax.plot([m[0] + 0.35 * out[0], pos[0] - 1.0 * out[0]], [m[1] + 0.35 * out[1], pos[1] - 1.0 * out[1]],
                color=GREY, lw=1.2, zorder=top + 2)
        ax.text(pos[0], pos[1], "coil with\nno twist", ha="center", va="center", fontsize=10.5, color=GREY,
                zorder=top + 4, linespacing=1.2)


def main() -> None:
    ring5, shapes = D.proton_kind_ring()
    assert shapes == 4
    ring4 = four_fold_ring(16)
    xy5, depth5 = D.project(ring5.pts, ring5.corners)
    xy4, depth4 = D.project(ring4.pts, ring4.corners)
    tri_pts = [(0, 0, 0), (2, -1, -1), (1, 1, -2)]
    tri_corners = [(0, "f"), (1, "f"), (2, "f")]
    tri_stretches = [[0], [1], [2]]
    xy3, depth3 = D.project(tri_pts, tri_corners)

    span = max(np.abs(xy5).max(), np.abs(xy4).max()) + 3.6
    fig, axes = plt.subplots(1, 3, figsize=(18, 10.6), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.835, bottom=0.36, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-span, span)
        ax.set_ylim(-span, span)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.957, "Three up quarks on the lattice, with your words of 30 December", ha="center",
             fontsize=21, fontweight="bold")
    fig.text(0.5, 0.912, "\"The same stretch of coil isn't doing both twists, they are on diff coils\"   and   "
             "\"folds without twist are allowed\"", ha="center", fontsize=15, color=DARK)

    titles = [("a", "A proton's ring: three folds, two wide bends"),
              ("b", "Three corners: no coil, at any length"),
              ("c", "Four folds: a loop for three ups?")]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.08, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.15, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    lens5 = [len(s) - 1 for s in ring5.stretches]
    with_coil5 = [i for i, a in enumerate(lens5) if a > 0]
    draw(axes[0], xy5, depth5, ring5.corners, ring5.stretches,
         {with_coil5[0]: "u", with_coil5[1]: "d", with_coil5[2]: "u"})
    draw(axes[1], xy3, depth3, tri_corners, tri_stretches, {})
    draw(axes[2], xy4, depth4, ring4.corners, ring4.stretches, {0: "u", 1: "u", 2: "u"}, bare_label=3)

    notes = [
        "Up, up, down, each on its own stretch of coil.\n"
        "Opposite twists are here, so by your yes of 28 December\n"
        "the two wide bends are allowed.\n"
        "A wide bend is a bend in the length of the coil:\n"
        "the lattice allows it.",
        "A stretch of coil runs dead straight, along one of the cube's\n"
        "four corner-to-corner lines. Every fold or wide bend moves\n"
        "it onto a different one of the four. No three of those lines\n"
        "lie in one plane, so three straight runs never come back to\n"
        "the start. Only this bare triangle closes (exact, any length).",
        "The four lines together do add up to nothing, so four equal\n"
        "stretches close: 1, 2 or 4 tight turns on each (here 4).\n"
        "Three stretches hold an up each; the fourth holds no twist.\n"
        "No wide bend is needed, so the rule of 28 December stands.\n"
        "This reading is ours. Is it what you mean?",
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
             "Every shape is read from the lattice and drawn flat at one scale, seen from straight above (the rings "
             "really rise and dip). a: one of the four rings with five corners and 10 tight turns.\nc: the ring of "
             "four folds with 16 tight turns. Which ring is which particle is not known, and which stretches hold the "
             "twists is not known: they are placed for the drawing only.",
             ha="center", fontsize=10.2, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "three_up_four_folds_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print("five corners: stretches", lens5, "corners", ring5.corners)
    print("four folds:   stretches", [len(s) - 1 for s in ring4.stretches], "corners", ring4.corners,
          "steps", ring4.n)


if __name__ == "__main__":
    main()
