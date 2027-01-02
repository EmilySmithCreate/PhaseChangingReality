"""A third drawing for the three-up loop (30 December 2026, UTC; ours; a drawing, not a result).

After her words on the second drawing: "Still I don't think the c drawing has the 3 same twists spread apart
are they 3 same direction? Should be twists equidistant".

Three panels at one scale, every shape read from the lattice: (a) the ring of four folds of the second
drawing, now with the hand of each stretch shown, as the thing she objected to; (b) the smallest ring of
nine folds that is one piece laid down three times a third of a turn apart; (c) the smallest such ring with
three folds and six wide bends (sandbox/same_hand_stretches_look.py, part E). Which hand of coil holds an up
is not known; the ups are placed for the drawing only.

Usage: python sandbox/three_up_equal_thirds_drawing.py
Writes sandbox/drawings/three_up_equal_thirds_2026-12-30.png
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
import same_hand_stretches_look as H  # noqa: E402
import tape_rings_look as R  # noqa: E402
import three_up_four_folds_drawing as F  # noqa: E402
import three_up_question_drawing as D  # noqa: E402

DARK, GREY, BLUE, GREEN = D.DARK, D.GREY, D.BLUE, D.GREEN
PURPLE = "#AA4499"
THIN = "#8A8A8A"


def down_the_line(pts, pole, turn=0.0):
    """The ring seen straight down a corner line: flat coordinates and depth."""
    e3 = np.array(pole, dtype=float)
    e3 /= np.linalg.norm(e3)
    e1 = np.cross(e3, [1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(e3, e1)
    p = np.array(pts, dtype=float)
    xy = np.stack([p @ e1, p @ e2], axis=1)
    c, s = np.cos(turn), np.sin(turn)
    xy = xy @ np.array([[c, s], [-s, c]])
    return xy, p @ e3


def draw(ax, xy, depth, corners, stretches, hands, ups, verdict):
    """hands: signed tight turns for each stretch; ups: indices of the three stretches holding an up."""
    n = len(xy)
    hand_of = {}
    for st, a in zip(stretches, hands):
        for i in st:
            hand_of[i % n] = (a > 0) - (a < 0)
    order = sorted(range(n), key=lambda i: depth[i] + depth[(i + 1) % n])
    for z, i in enumerate(order):
        a, b = xy[i], xy[(i + 1) % n]
        h = hand_of[i]
        lw = 6.0 if h else 2.4
        color = {1: DARK, -1: PURPLE, 0: THIN}[h]
        ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=lw + 5, solid_capstyle="round", zorder=10 + z)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, solid_capstyle="round", zorder=10.5 + z)
    top = 10 + n + 2
    for st in stretches:
        for j in st[:-1]:
            q = xy[(j + 1) % n]
            ax.plot(q[0], q[1], "o", ms=5.5, mfc="white", mec=DARK, mew=1.2, zorder=top)
    for idx, kd in corners:
        q = xy[idx % n]
        if kd == "f":
            ax.plot(q[0], q[1], "s", ms=12, mfc="white", mec=DARK, mew=2.0, zorder=top + 1)
        else:
            ax.plot(q[0], q[1], "D", ms=12, mfc=GREEN, mec=DARK, mew=1.4, zorder=top + 1)
    center = xy.mean(axis=0)

    def middle(si):
        st = stretches[si]
        pts = [xy[i % n] for i in st] + [xy[(st[-1] + 1) % n]]
        return np.mean(pts, axis=0)

    mids = [middle(si) for si in ups]
    spots = []
    for m in mids:
        out = (m - center) / np.linalg.norm(m - center)
        pos = m + 2.6 * out
        spots.append(pos)
        ax.plot([m[0], pos[0]], [m[1], pos[1]], color=BLUE, lw=1.6, zorder=top + 2)
        ax.plot(pos[0], pos[1], "o", ms=31, mfc=BLUE, mec="white", mew=1.5, zorder=top + 3)
        ax.text(pos[0], pos[1], "up", ha="center", va="center", fontsize=10, color="white", fontweight="bold",
                zorder=top + 4)
    tri = np.array(mids + [mids[0]])
    ax.plot(tri[:, 0], tri[:, 1], color=BLUE, lw=1.3, ls=(0, (5, 4)), zorder=top + 1.5)
    ax.text(center[0], center[1], verdict, ha="center", va="center", fontsize=11, color=BLUE, zorder=top + 5,
            linespacing=1.25, bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.85))


def pick(found, kinds, sig):
    for k, used, s, kd, full, steps, ring, r in found.values():
        if kd == kinds and s == sig:
            return full, ring, r
    raise SystemExit(f"no ring {kinds} {sig}")


def sides_in_space(ring, trio):
    m = [H.stretch_middle(ring, i) for i in trio]
    return sorted(float(H.d2(m[i], m[j])) ** 0.5 for i in range(3) for j in range(i + 1, 3))


def main() -> None:
    ring4 = F.four_fold_ring(16)
    xy4, depth4 = D.project(ring4.pts, ring4.corners)
    hands4 = [(-1) ** i * 4 for i in range(4)]
    _tried, found = H.threefold_rings()
    full9, ring9, r9 = pick(found, "fff", (0, 1, -1))
    full3, ring3, r3 = pick(found, "fll", (0, 1, -1))
    hands9 = [a for a, _b, _k in full9]
    hands3 = [a for a, _b, _k in full3]
    ups9 = [i for i, a in enumerate(hands9) if a > 0]
    ups3 = [i for i, a in enumerate(hands3) if a > 0]
    xy9, depth9 = down_the_line(ring9.pts, R.AX[r9])
    xy3, depth3 = down_the_line(ring3.pts, R.AX[r3])

    # read the hands of the four-fold ring from its own steps, not from the count
    steps4 = [tuple(int(round(b[i] - a[i])) for i in range(3))
              for a, b in zip(ring4.pts, ring4.pts[1:] + ring4.pts[:1])]
    read4 = []
    for st in ring4.stretches:
        t = [R.TURN[(steps4[i % ring4.n], steps4[(i + 1) % ring4.n])][0] for i in st[:-1]]
        assert len(set(t)) == 1
        read4.append(t[0] * len(t))
    assert sorted(read4) == sorted(hands4), read4
    hands4 = read4

    span = max(np.abs(xy4).max(), np.abs(xy9).max(), np.abs(xy3).max()) + 4.2
    fig, axes = plt.subplots(1, 3, figsize=(18, 10.6), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.835, bottom=0.36, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-span, span)
        ax.set_ylim(-span, span)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.957, "Three up quarks, the same direction and equally far apart", ha="center", fontsize=21,
             fontweight="bold")
    fig.text(0.5, 0.912, "\"are they 3 same direction? Should be twists equidistant\"   (your words, 30 December)",
             ha="center", fontsize=15, color=DARK)

    titles = [("a", "Four folds: what you objected to"),
              ("b", "Nine folds, no wide bend"),
              ("c", "Three folds and six wide bends")]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.08, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.15, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    draw(axes[0], xy4, depth4, ring4.corners, ring4.stretches, hands4, [0, 1, 2], "not equal\nsides")
    draw(axes[1], xy9, depth9, ring9.corners, ring9.stretches, hands9, ups9, "equal\nsides")
    draw(axes[2], xy3, depth3, ring3.corners, ring3.stretches, hands3, ups3, "equal\nsides")

    s4 = sides_in_space(ring4, [0, 1, 2])
    s9 = sides_in_space(ring9, ups9)
    s3 = sides_in_space(ring3, ups3)
    notes = [
        "You were right on both counts. The four stretches of coil\n"
        "alternate hand, so the three ups sat on coils of unlike\n"
        f"hand, and their middles are {s4[0]:.1f}, {s4[1]:.1f} and {s4[2]:.1f} cube\n"
        "edges apart: not equal. No ring of four folds up to six coils\n"
        "has three stretches of one hand. Our reading is set aside.",
        "One piece laid down three times, a third of a turn on\n"
        "each time. Three stretches of one hand, each with an up,\n"
        f"exactly {s9[0]:.1f} cube edges from each other. The three of\n"
        "the other hand hold no twist. Nine folds, three twists:\n"
        "your \"folds without twist are allowed\" is what it needs.",
        "The same build with two wide bends in each third.\n"
        f"Also exact: the three ups are {s3[0]:.1f} cube edges apart.\n"
        "It has wide bends with no opposite twists beside them,\n"
        "which your yes of 28 December does not allow,\n"
        "so b fits your words and this one does not.",
    ]
    for ax, note in zip(axes, notes):
        ax.text(0.5, -0.03, note, transform=ax.transAxes, ha="center", va="top", fontsize=12.2, color=DARK,
                linespacing=1.45)

    handles = [
        Line2D([0], [0], color=DARK, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="stretch of coil of one hand (small rings: its tight turns)"),
        Line2D([0], [0], color=PURPLE, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="stretch of coil of the other hand"),
        Line2D([0], [0], color=THIN, lw=2.4, label="a single step with no tight turn"),
        Line2D([0], [0], color="none", marker="s", ms=12, mfc="white", mec=DARK, mew=2.0, label="fold (a flat turn)"),
        Line2D([0], [0], color="none", marker="D", ms=12, mfc=GREEN, mec=DARK, mew=1.4,
               label="wide bend (a loose turn)"),
        Line2D([0], [0], color=BLUE, lw=1.3, ls=(0, (5, 4)), marker="o", ms=15, mfc=BLUE, mec="white",
               label="up quark, and the triangle the three make"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.075), ncol=3, frameon=False,
               fontsize=11.5, columnspacing=2.5, handletextpad=0.9, labelspacing=0.9)
    fig.text(0.5, 0.028,
             "Every shape is read from the lattice and drawn flat at one scale (the rings really rise and dip). "
             "a: the ring of four folds with 16 tight turns. b and c: 6 tight turns and 15 steps each, the smallest "
             "of their kind,\nseen straight down the corner line they turn about. Which hand of coil holds an up is "
             "not known: the ups are placed for the drawing only. A look, exact counting, not yet audited.",
             ha="center", fontsize=10.2, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "three_up_equal_thirds_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print("four folds: hands", hands4, "sides", [round(x, 3) for x in s4])
    print("nine folds: hands", hands9, "corners", ring9.corners, "sides", [round(x, 3) for x in s9])
    print("three folds, six wide bends: hands", hands3, "corners", ring3.corners, "sides", [round(x, 3) for x in s3])


if __name__ == "__main__":
    main()
