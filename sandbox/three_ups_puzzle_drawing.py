"""The three-ups puzzle, drawn at her request (30 December 2026, UTC; ours; a drawing, not a result).

Her words: "draw ill try to resolve", to our line "On a three-way symmetric loop, the three matching coils
are of one hand (exact), so three alike twists all add or all cancel, never one alone. Three ups are
measured only heavy, at the weight of the heavy up, up, down. Nothing in the record explains that yet."

Three panels, every ring read from the lattice: (a) a ring of a proton's kind (three folds, two wide bends,
10 tight turns) with up, up, down placed so that all three cancel; (b) the same ring with one up's twist
moved onto the ring's spare coil, which is of the other hand, so that one adds; (c) the smallest ring of nine folds that is
one piece laid down three times, with an up on each of its three matching coils of one hand.

"Adds" and "cancels" are her combination of the day: the hand of a quark's coil with the direction of its
twist. Which of the two products is called "cancels" is a convention; here it is the one that panel (a)
has on all three. Which coils hold the quarks is not known: the quarks are placed for the drawing only.
The counts in the notes are those of sandbox/mirror_twist_look.py (parts 4 to 6).

Usage: python sandbox/three_ups_puzzle_drawing.py
Writes sandbox/drawings/three_ups_puzzle_2026-12-30.png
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
import shape_numbers_look as S  # noqa: E402
import tape_rings_look as R  # noqa: E402
import three_up_equal_thirds_drawing as E  # noqa: E402
import three_up_question_drawing as D  # noqa: E402

DARK, GREY, BLUE, GREEN, ORANGE = D.DARK, D.GREY, D.BLUE, D.GREEN, D.ORANGE
PURPLE, THIN = E.PURPLE, E.THIN
RED = "#B2182B"
TWIST = {"up": 1, "down": -1}


def proton_ring():
    """The first (by its key) ring of a proton's kind with exactly 10 tight turns, with its segments."""
    seen = {}
    for full, steps in S.five_corner_rings(10):
        ring = S.Ring(full, steps)
        if ring.tight == 10 and len(ring.folds) == 3 and len(ring.wides) == 2:
            seen.setdefault(ring.key(), (full, ring))
    return seen[sorted(seen)[0]]


def combo(hand, kind):
    """Her combination for one quark, with panel (a)'s product called 'cancels'."""
    return "cancels" if (hand > 0) != (TWIST[kind] > 0) else "adds"


def draw(ax, xy, depth, corners, stretches, hands, quarks, label_empty=False):
    """hands: signed tight turns of each stretch; quarks: (index of stretch, 'up' or 'down')."""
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
    tally = []
    for si, kind in quarks:
        st = stretches[si]
        pts = [xy[i % n] for i in st] + [xy[(st[-1] + 1) % n]]
        m = np.mean(pts, axis=0)
        out = (m - center) / np.linalg.norm(m - center)
        pos = m + 3.0 * out
        what = combo(hands[si], kind)
        tally.append(what)
        fill = BLUE if kind == "up" else ORANGE
        ax.plot([m[0], pos[0]], [m[1], pos[1]], color=fill, lw=1.6, zorder=top + 2)
        ax.plot(pos[0], pos[1], "o", ms=34, mfc=fill, mec="white", mew=1.5, zorder=top + 3)
        ax.text(pos[0], pos[1], kind, ha="center", va="center", fontsize=10, color="white", fontweight="bold",
                zorder=top + 4)
        tag = pos + 2.5 * out
        ax.text(tag[0], tag[1], what, ha="center", va="center", fontsize=11.5, zorder=top + 5,
                color="white" if what == "adds" else DARK, fontweight="bold" if what == "adds" else "normal",
                bbox=dict(boxstyle="round,pad=0.3", fc=RED if what == "adds" else "#E6E6E6", ec="none"))
    if label_empty:
        held = {si for si, _kind in quarks}
        for si, a in enumerate(hands):
            if a == 0 or si in held:
                continue
            st = stretches[si]
            pts = [xy[i % n] for i in st] + [xy[(st[-1] + 1) % n]]
            m = np.mean(pts, axis=0)
            out = (m - center) / np.linalg.norm(m - center)
            pos = m + 2.6 * out
            ax.text(pos[0], pos[1], "coil with\nno twist", ha="center", va="center", fontsize=10.5, color=GREY,
                    style="italic", linespacing=1.15, zorder=top + 5)
    return tally


def main() -> None:
    full_p, ring_p = proton_ring()
    hands_p = [a for a, _b, _k in full_p]
    minus = [i for i, a in enumerate(hands_p) if a < 0]
    plus = [i for i, a in enumerate(hands_p) if a > 0]
    assert len(minus) >= 2 and len(plus) >= 1, hands_p
    quarks_a = [(minus[0], "up"), (minus[1], "up"), (plus[0], "down")]
    assert len(plus) >= 2, hands_p
    quarks_b = [(minus[0], "up"), (plus[1], "up"), (plus[0], "down")]
    xy_p, depth_p = D.project(ring_p.pts, ring_p.corners)

    _tried, found = H.threefold_rings()
    full_9, ring_9, r9 = E.pick(found, "fff", (0, 1, -1))
    hands_9 = [a for a, _b, _k in full_9]
    quarks_c = [(i, "up") for i, a in enumerate(hands_9) if a > 0]
    assert len(quarks_c) == 3
    xy_9, depth_9 = E.down_the_line(ring_9.pts, R.AX[r9])

    span = max(np.abs(xy_p).max(), np.abs(xy_9).max()) + 6.4
    fig, axes = plt.subplots(1, 3, figsize=(18, 11.6), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.85, bottom=0.40, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-span, span)
        ax.set_ylim(-span, span)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.962, "The three-ups puzzle", ha="center", fontsize=22, fontweight="bold")
    fig.text(0.5, 0.92, "your combination: the hand of each quark's coil with the direction of its twist, "
             "adding or cancelling", ha="center", fontsize=14.5, color=DARK)

    titles = [("a", "Up, up, down: all three cancel"),
              ("b", "The same ring, one twist moved: one adds"),
              ("c", "Three ups on a three-way loop")]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.06, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.13, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    t_a = draw(axes[0], xy_p, depth_p, ring_p.corners, ring_p.stretches, hands_p, quarks_a, label_empty=True)
    t_b = draw(axes[1], xy_p, depth_p, ring_p.corners, ring_p.stretches, hands_p, quarks_b, label_empty=True)
    t_c = draw(axes[2], xy_9, depth_9, ring_9.corners, ring_9.stretches, hands_9, quarks_c)
    assert t_a.count("adds") == 0 and t_b.count("adds") == 1 and len(set(t_c)) == 1, (t_a, t_b, t_c)

    notes = [
        "A proton's kind of ring: folds and wide bends, no\n"
        "three-way symmetry. The two ups sit on coils of one\n"
        "hand and the down on a coil of the other, so all three\n"
        "cancel. If cancelling is the lighter way, this is the\n"
        "lightest up, up, down: the proton, 938 MeV.",
        "One up's twist has moved onto the coil that had no\n"
        "twist. That coil is of the other hand, so this up adds.\n"
        "If adding costs weight, this is a heavier up, up, down,\n"
        "and it gets back to a by that one twist moving back.\n"
        "The measured heavy one: 1,232 MeV, gone in under two ticks.",
        "One piece laid down three times. The three matching\n"
        f"coils are of one hand, so all three ups {'add' if t_c[0] == 'adds' else 'cancel'} here; on\n"
        f"the three coils of the other hand all three {'cancel' if t_c[0] == 'adds' else 'add'}.\n"
        "Never one alone while the three sit alike (exact).\n"
        "Three ups are measured only heavy: 1,232 MeV.",
    ]
    for ax, note in zip(axes, notes):
        ax.text(0.5, -0.02, note, transform=ax.transAxes, ha="center", va="top", fontsize=12.2, color=DARK,
                linespacing=1.45)

    fig.text(0.5, 0.232, "What is not explained yet", ha="center", fontsize=15, fontweight="bold", color=RED)
    fig.text(0.5, 0.168,
             "1.  If all three cancelling is the light way, why is there no light three-ups? None is measured, "
             "and panel c allows one.\n"
             "2.  Three ups weigh what the heavy up, up, down weighs, to within 3 MeV. But in b one adds, and in c "
             "three add (or none).",
             ha="center", va="center", fontsize=12.6, color=DARK, linespacing=1.6)

    handles = [
        Line2D([0], [0], color=DARK, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="coil of one hand (small rings: its tight turns)"),
        Line2D([0], [0], color=PURPLE, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="coil of the other hand"),
        Line2D([0], [0], color=THIN, lw=2.4, label="a single step with no tight turn"),
        Line2D([0], [0], color="none", marker="s", ms=12, mfc="white", mec=DARK, mew=2.0, label="fold"),
        Line2D([0], [0], color="none", marker="D", ms=12, mfc=GREEN, mec=DARK, mew=1.4, label="wide bend"),
        Line2D([0], [0], color="none", marker="o", ms=15, mfc=BLUE, mec="white", label="up quark (twist one way)"),
        Line2D([0], [0], color="none", marker="o", ms=15, mfc=ORANGE, mec="white",
               label="down quark (twist the other way)"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.058), ncol=4, frameon=False,
               fontsize=11.2, columnspacing=2.2, handletextpad=0.9, labelspacing=0.9)
    fig.text(0.5, 0.02,
             "Each ring is read from the lattice and drawn flat (the rings really rise and dip). a and b: 10 tight "
             "turns, drawn at one scale with c: 6 tight turns and 15 steps, seen down the corner line it turns about.\n"
             "Which coils hold the quarks is not known: they are placed for the drawing only. Which product is "
             "called \"cancels\" is a convention. Weights are measured; nothing here is a weight from your picture.",
             ha="center", fontsize=10.2, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "three_ups_puzzle_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print("proton's kind: hands", hands_p, "corners", ring_p.corners, "a:", t_a, "b:", t_b)
    print("nine folds: hands", hands_9, "c:", t_c)


if __name__ == "__main__":
    main()
