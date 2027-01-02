"""The three-ups puzzle drawn again, with each twist on the tape and the down right next to an up
(30 December 2026, UTC; ours; a drawing, not a result).

Her words, of panels a and b of the first drawing (sandbox/drawings/three_ups_puzzle_2026-12-30.png): "I
thought the down would be found right next to the up, I thought that's how the usual arrangement is?" And of
panel c: "is this a proton's? or what arrangement particle looks like this?"

The first drawing hung each quark on a stick pointing away from the ring and did not show where on its coil
a twist sits, so the down looked far from both ups. Along the loop its coil was already next to both ups'
coils (sandbox/down_next_to_up_look.py, check N1). Here each twist is one colored step of its coil, and in
panels a and b the down's twist and an up's twist sit on either side of the fold their coils share.

Where on its coil a twist sits is not in the record: the steps are chosen for the drawing only, and so are
the coils. "Adds" and "cancels" are her combination of the day, with the same convention as the first
drawing (an up on a coil of the purple hand cancels).

Usage: python sandbox/three_ups_puzzle_v2_drawing.py
Writes sandbox/drawings/three_ups_puzzle_v2_2026-12-30.png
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
import three_up_equal_thirds_drawing as E  # noqa: E402
import three_up_question_drawing as D  # noqa: E402
import three_ups_puzzle_drawing as P  # noqa: E402

DARK, GREY, BLUE, GREEN, ORANGE = D.DARK, D.GREY, D.BLUE, D.GREEN, D.ORANGE
PURPLE, THIN, RED = E.PURPLE, E.THIN, P.RED


def unit(v):
    return v / np.linalg.norm(v)


def draw(ax, xy, depth, corners, stretches, hands, quarks, nudge=None, label_empty=False):
    """quarks: (index of stretch, 'up' or 'down', 'first' | 'last' | 'mid'): the step of the coil that is
    colored as the twist. nudge: {index of quark: (dx, dy)} moves that quark's label."""
    n = len(xy)
    nudge = nudge or {}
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
    center = xy.mean(axis=0)
    tally = []
    for qi, (si, kind, where) in enumerate(quarks):
        st = stretches[si]
        step = {"first": st[0], "last": st[-1], "mid": st[(len(st) - 1) // 2]}[where]
        a, b = xy[step % n], xy[(step + 1) % n]
        fill = BLUE if kind == "up" else ORANGE
        ax.plot([a[0], b[0]], [a[1], b[1]], color="white", lw=15, solid_capstyle="round", zorder=top)
        ax.plot([a[0], b[0]], [a[1], b[1]], color=fill, lw=10.5, solid_capstyle="round", zorder=top + 0.5)
        m = (a + b) / 2
        out = unit(m - center)
        pos = m + 3.1 * out + np.array(nudge.get(qi, (0.0, 0.0)))
        what = P.combo(hands[si], kind)
        tally.append(what)
        ax.plot([m[0], pos[0]], [m[1], pos[1]], color=fill, lw=1.6, zorder=top + 2)
        ax.plot(pos[0], pos[1], "o", ms=29, mfc=fill, mec="white", mew=1.5, zorder=top + 3)
        ax.text(pos[0], pos[1], kind, ha="center", va="center", fontsize=9.5 if kind == "up" else 8.6,
                color="white", fontweight="bold",
                zorder=top + 4)
        tag = pos + 2.3 * unit(pos - center)
        ax.text(tag[0], tag[1], what, ha="center", va="center", fontsize=11, zorder=top + 5,
                color="white" if what == "adds" else DARK, fontweight="bold" if what == "adds" else "normal",
                bbox=dict(boxstyle="round,pad=0.3", fc=RED if what == "adds" else "#E6E6E6", ec="none"))
    for st in stretches:
        for j in st[:-1]:
            q = xy[(j + 1) % n]
            ax.plot(q[0], q[1], "o", ms=5.5, mfc="white", mec=DARK, mew=1.2, zorder=top + 1)
    for idx, kd in corners:
        q = xy[idx % n]
        if kd == "f":
            ax.plot(q[0], q[1], "s", ms=12, mfc="white", mec=DARK, mew=2.0, zorder=top + 1.5)
        else:
            ax.plot(q[0], q[1], "D", ms=12, mfc=GREEN, mec=DARK, mew=1.4, zorder=top + 1.5)
    if label_empty:
        held = {si for si, _kind, _where in quarks}
        for si, a in enumerate(hands):
            if a == 0 or si in held:
                continue
            st = stretches[si]
            pts = [xy[i % n] for i in st] + [xy[(st[-1] + 1) % n]]
            m = np.mean(pts, axis=0)
            pos = m + 2.6 * unit(m - center)
            ax.text(pos[0], pos[1], "coil with\nno twist", ha="center", va="center", fontsize=10.5, color=GREY,
                    style="italic", linespacing=1.15, zorder=top + 5)
    return tally


def main() -> None:
    full_p, ring_p = P.proton_ring()
    hands_p = [a for a, _b, _k in full_p]
    assert hands_p == [0, -3, 3, -2, 2], hands_p
    assert [k for _a, _b, k in full_p][1] == "f"       # the corner between stretches 1 and 2 is a fold
    # the down's twist and an up's twist on either side of the fold between stretches 1 and 2
    quarks_a = [(1, "up", "last"), (2, "down", "first"), (3, "up", "last")]
    quarks_b = [(1, "up", "last"), (2, "down", "first"), (4, "up", "mid")]
    xy_p, depth_p = D.project(ring_p.pts, ring_p.corners)

    _tried, found = H.threefold_rings()
    full_9, ring_9, r9 = E.pick(found, "fff", (0, 1, -1))
    hands_9 = [a for a, _b, _k in full_9]
    quarks_c = [(i, "up", "mid") for i, a in enumerate(hands_9) if a > 0]
    assert len(quarks_c) == 3
    xy_9, depth_9 = E.down_the_line(ring_9.pts, R.AX[r9])

    span = max(np.abs(xy_p).max(), np.abs(xy_9).max()) + 6.4
    fig, axes = plt.subplots(1, 3, figsize=(18, 11.9), dpi=150)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.85, bottom=0.42, wspace=0.04)
    for ax in axes:
        ax.set_xlim(-span, span)
        ax.set_ylim(-span, span)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.text(0.5, 0.962, "The three-ups puzzle, with the down right next to an up", ha="center", fontsize=22,
             fontweight="bold")
    fig.text(0.5, 0.922, "each twist is drawn on the tape: one colored step of its coil", ha="center",
             fontsize=14.5, color=DARK)

    titles = [("a", "Up, up, down: the down right next to an up"),
              ("b", "The same pair, the far up on another coil"),
              ("c", "Three ups: not a proton")]
    for ax, (letter, title) in zip(axes, titles):
        ax.text(0.06, 1.0, letter, transform=ax.transAxes, fontsize=17, fontweight="bold", va="bottom")
        ax.text(0.13, 1.0, title, transform=ax.transAxes, fontsize=14.5, va="bottom")

    pair = {0: (-1.6, 0.9), 1: (2.7, 0.7)}
    t_a = draw(axes[0], xy_p, depth_p, ring_p.corners, ring_p.stretches, hands_p, quarks_a, nudge=pair,
               label_empty=True)
    t_b = draw(axes[1], xy_p, depth_p, ring_p.corners, ring_p.stretches, hands_p, quarks_b, nudge=pair,
               label_empty=True)
    t_c = draw(axes[2], xy_9, depth_9, ring_9.corners, ring_9.stretches, hands_9, quarks_c)
    assert t_a.count("adds") == 0 and t_b == ["cancels", "cancels", "adds"] and len(set(t_c)) == 1, (t_a, t_b, t_c)

    notes = [
        "The down's twist and an up's twist sit on either\n"
        "side of one fold; the other up is on the far side.\n"
        "The down's coil touches both ups' coils, a fold\n"
        "between it and each. All three cancel. If cancelling\n"
        "is the lighter way, this is the proton, 938 MeV.",
        "The same pair by the same fold. The far up is on\n"
        "the coil that had no twist in a, which is of the\n"
        "other hand, so that up adds; the pair still cancels.\n"
        "If adding costs weight, this is a heavier up, up, down.\n"
        "The measured heavy one: 1,232 MeV, gone in under two ticks.",
        "This is three ups, the particle measured at 1,232 MeV\n"
        "(or, with the other twist, three downs). There is no\n"
        "down to sit next to. One piece laid down three times:\n"
        f"the three matching coils are of one hand, so all three\n"
        f"{'add' if t_c[0] == 'adds' else 'cancel'} here, or on the other three coils all "
        f"{'cancel' if t_c[0] == 'adds' else 'add'} (exact).",
    ]
    for ax, note in zip(axes, notes):
        ax.text(0.5, -0.02, note, transform=ax.transAxes, ha="center", va="top", fontsize=12.2, color=DARK,
                linespacing=1.45)

    fig.text(0.5, 0.262, "What is not explained yet", ha="center", fontsize=15, fontweight="bold", color=RED)
    fig.text(0.5, 0.205,
             "1.  If all three cancelling is the light way, why is there no light three-ups? None is measured, "
             "and panel c allows one.\n"
             "2.  Three ups weigh what the heavy up, up, down weighs, to within a few MeV. But in b one adds, and in c "
             "three add (or none).",
             ha="center", va="center", fontsize=12.6, color=DARK, linespacing=1.6)
    fig.text(0.5, 0.148,
             "A question back to you (ours): if the light way is the arrangement itself, the down right next to "
             "an up, then three ups have no down to sit next to.\n"
             "Is that why there is no light three-ups, with three ups and the heavy up, up, down both spread at "
             "equal distances?",
             ha="center", va="center", fontsize=12.6, color=DARK, linespacing=1.6, style="italic")

    handles = [
        Line2D([0], [0], color=DARK, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="coil of one hand"),
        Line2D([0], [0], color=PURPLE, lw=6, solid_capstyle="round", marker="o", mfc="white", mec=DARK, ms=5.5,
               label="coil of the other hand"),
        Line2D([0], [0], color=BLUE, lw=10.5, solid_capstyle="round", label="an up's twist, on one step of its coil"),
        Line2D([0], [0], color=ORANGE, lw=10.5, solid_capstyle="round",
               label="a down's twist (the other way)"),
        Line2D([0], [0], color="none", marker="s", ms=12, mfc="white", mec=DARK, mew=2.0, label="fold"),
        Line2D([0], [0], color="none", marker="D", ms=12, mfc=GREEN, mec=DARK, mew=1.4, label="wide bend"),
        Line2D([0], [0], color=THIN, lw=2.4, label="a single step with no tight turn"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.066), ncol=4, frameon=False,
               fontsize=11.2, columnspacing=2.2, handletextpad=0.9, labelspacing=0.9)
    fig.text(0.5, 0.012,
             "Each ring is read from the lattice and drawn flat (the rings really rise and dip). Which coils hold "
             "the quarks, and which step of a coil holds its twist, are not known: both are chosen for the drawing "
             "only.\n"
             "Which ring three ups is, is open; in c each coil is a single tight turn. \"Cancels\" here is the twist "
             "against the hand of its coil, not a twist cancelling thirds of its curl.\n"
             "Which product is called \"cancels\" is a convention. Weights are measured; nothing here is a weight "
             "from your picture.",
             va="bottom", ha="center", fontsize=10.2, color=GREY, linespacing=1.4)

    out = os.path.join(HERE, "drawings", "three_ups_puzzle_v2_2026-12-30.png")
    fig.savefig(out, facecolor="white")
    print("wrote", out)
    print("proton's kind: hands", hands_p, "a:", t_a, "b:", t_b)
    print("nine folds: hands", hands_9, "c:", t_c)


if __name__ == "__main__":
    main()
