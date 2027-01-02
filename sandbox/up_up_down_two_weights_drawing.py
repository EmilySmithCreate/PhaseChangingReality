"""A drawing for her question "show me the quark details?" (30 December 2026, UTC; ours; a drawing, not a result).

Two measured particles hold the same three quarks, up, up and down: the proton (938 MeV) and the heavier one
(the delta-plus, about 1,232 MeV). The drawing sets side by side what is in print about each. It shows the
published quark model and the Particle Data Group's numbers, NOT her picture: where the three sit is not
drawn to scale and is not claimed.

Sources: weights, width and decays from the Particle Data Group's public service (2026 edition), read 30
December 2026. Spin 3/2 and the family of four (search excerpts). How the three spins sit in each (the
two ups together and the down against them two times in three, in a proton; all three together, in the
heavier one) is the textbook quark model: general knowledge, to verify.

Usage: python sandbox/up_up_down_two_weights_drawing.py
Writes sandbox/drawings/up_up_down_two_weights_2026-12-30.png
"""
from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "drawings", "up_up_down_two_weights_2026-12-30.png")

UP_COLOR = "#2a6fb0"
DOWN_COLOR = "#c8642a"
INK = "#1d1d1d"
SOFT = "#555555"

PLACES = {"top": (0.0, 0.80), "left": (-0.95, -0.60), "right": (0.95, -0.60)}


def quark(ax, xy, kind, arrow, note=None):
    color = UP_COLOR if kind == "up" else DOWN_COLOR
    ax.add_patch(Circle(xy, 0.33, facecolor=color, edgecolor=INK, linewidth=1.2, zorder=3))
    ax.text(xy[0], xy[1] + 0.07, kind, ha="center", va="center", color="white", fontsize=13, fontweight="bold", zorder=4)
    ax.text(xy[0], xy[1] - 0.13, "+2/3" if kind == "up" else "\u22121/3", ha="center", va="center", color="white",
            fontsize=11, zorder=4)
    x = xy[0] + 0.52
    y0, y1 = (xy[1] - 0.30, xy[1] + 0.30) if arrow > 0 else (xy[1] + 0.30, xy[1] - 0.30)
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>", mutation_scale=22, linewidth=2.6, color=INK, zorder=3))
    if note:
        ax.text(x + 0.12, xy[1], note, ha="left", va="center", fontsize=9.5, color=SOFT)


def panel(ax, title, sub):
    ax.set_xlim(-1.75, 2.35)
    ax.set_ylim(-1.25, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.text(0.3, 1.62, title, ha="center", va="center", fontsize=15, fontweight="bold", color=INK)
    ax.text(0.3, 1.36, sub, ha="center", va="center", fontsize=11.5, color=INK)
    for a, b in (("top", "left"), ("top", "right"), ("left", "right")):
        ax.plot([PLACES[a][0], PLACES[b][0]], [PLACES[a][1], PLACES[b][1]], color="#bbbbbb", linewidth=1.2, zorder=1)


def main():
    fig = plt.figure(figsize=(13.0, 8.2), dpi=150)
    fig.patch.set_facecolor("white")
    fig.text(0.5, 0.965, "The same three quarks, two measured particles", ha="center", va="center", fontsize=18,
             fontweight="bold", color=INK)
    fig.text(0.5, 0.928, "what is in print about each (the quark model and the tables); not your picture, and not to scale",
             ha="center", va="center", fontsize=11.5, color=SOFT)

    ax1 = fig.add_axes([0.02, 0.36, 0.47, 0.53])
    panel(ax1, "The proton", "938 MeV   \u00b7   whole spin \u00bd   \u00b7   no decay ever seen")
    quark(ax1, PLACES["left"], "up", +1)
    quark(ax1, PLACES["right"], "up", +1)
    quark(ax1, PLACES["top"], "down", -1, "against the two ups\n2 times in 3")
    ax1.text(0.0, -1.12, "the two ups' spins always add and never cancel", ha="center", va="center", fontsize=10.5, color=SOFT)

    ax2 = fig.add_axes([0.51, 0.36, 0.47, 0.53])
    panel(ax2, "The heavier one (delta-plus)", "about 1,232 MeV   \u00b7   whole spin 3/2   \u00b7   gone in 5.6 \u00d7 10\u207b\u00b2\u2074 s")
    quark(ax2, PLACES["left"], "up", +1)
    quark(ax2, PLACES["right"], "up", +1)
    quark(ax2, PLACES["top"], "down", +1, "with the two ups")
    ax2.text(0.0, -1.12, "all three spins point together; the down is in each\nof the three places equally often",
             ha="center", va="center", fontsize=10.5, color=SOFT)

    rows = [
        ("", "The proton", "The heavier one"),
        ("Quarks and charge", "up, up, down: +2/3 +2/3 \u22121/3 = +1", "up, up, down: +2/3 +2/3 \u22121/3 = +1"),
        ("Weight", "938.27 MeV", "1,230 to 1,234 MeV: 294 heavier"),
        ("Whole spin", "\u00bd", "3/2"),
        ("Its family (isospin)", "two alike: proton (uud), neutron (udd)",
         "four alike, all near 1,232: uuu, uud, udd, ddd"),
        ("How long it lasts", "no decay ever seen", "under two of its own ticks; then a proton\nor neutron and a pion (99.4 in 100)"),
        ("In your picture, so far", "the same three twists; 17 parts on the ladder", "the same three twists; 17 parts on the ladder"),
    ]
    y = 0.335
    xs = (0.035, 0.285, 0.635)
    for i, row in enumerate(rows):
        weight = "bold" if i == 0 else "normal"
        tall = any("\n" in c for c in row)
        for x, cell, col in zip(xs, row, (INK, UP_COLOR if i == 0 else INK, DOWN_COLOR if i == 0 else INK)):
            fig.text(x, y, cell, ha="left", va="top", fontsize=11.2, color=col,
                     fontweight="bold" if (i == 0 or x == xs[0]) else weight)
        y -= 0.062 if tall else 0.042
        fig.add_artist(plt.Line2D([0.03, 0.97], [y + 0.012, y + 0.012], color="#dddddd", linewidth=0.8))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    fig.savefig(OUT, facecolor="white")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
