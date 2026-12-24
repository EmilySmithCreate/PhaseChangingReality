"""Pictures of the move: one cube out, the hole closed with a quarter turn (sandbox, 23 December 2026).

Asked for by her the same day: "Can you create images of this? The one quarter turn." Everything drawn is read
from the same construction as sandbox/one_cube_closure_look.py (the same screw on all three pairs of opposite
faces; which corners, links and diagonals become one is taken from that script's bookkeeping, not drawn by
hand). Nothing here is a result; the numbers on the pictures are that look's exact ones.

What cannot be drawn: the closed-up space itself. It is not ordinary space (that look, E7), so the pictures show
the block before, the rule of the join, what becomes one, the angle round a joined link, and how the two
neighbours on either side of the hole meet.

Writes PNG files to sandbox/out/cube_move_pictures_2026-12-23/ (refuses to overwrite: a second run goes to _run2).
"""
import itertools as I
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

sys.path.insert(0, str(Path(__file__).parent))
from one_cube_closure_look import Complex, screw, col  # noqa: E402

OUT = Path(__file__).parent / "out" / "cube_move_pictures_2026-12-23"
n = 2
while OUT.exists():
    OUT = OUT.with_name("cube_move_pictures_2026-12-23_run%d" % n)
    n += 1
OUT.mkdir(parents=True)

CORNERS = list(I.product((0, 1), repeat=3))
EDGES = [(a, b) for a in CORNERS for b in CORNERS if a < b and sum(x != y for x, y in zip(a, b)) == 1]
GROUP_COLORS = ["#d62728", "#1f77b4", "#2ca02c", "#ff7f0e"]
DIAG_COLORS = ["#9467bd", "#8c564b", "#17becf"]


def dots(ax, pts, size=60):
    for p in pts:
        black = col(p) == 0
        ax.scatter(*p, s=size, c="black" if black else "white", edgecolors="black", linewidths=1.2, depthshade=False, zorder=5)


def seg(ax, a, b, **kw):
    ax.plot([a[0], b[0]], [a[1], b[1]], [a[2], b[2]], **kw)


def clean(ax, lim, elev=18, azim=-62):
    ax.set_xlim(*lim); ax.set_ylim(*lim); ax.set_zlim(*lim)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()


def face_poly(ax, pts, color, alpha=0.18):
    ax.add_collection3d(Poly3DCollection([pts], facecolor=color, edgecolor="none", alpha=alpha))


# ---------------------------------------------------------------- 1. the block before
fig = plt.figure(figsize=(7.5, 7))
ax = fig.add_subplot(111, projection="3d")
pts = list(I.product(range(-1, 3), repeat=3))
for a in pts:
    for d in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        b = tuple(x + y for x, y in zip(a, d))
        if max(b) <= 2:
            seg(ax, a, b, color="#bbbbbb", lw=0.7)
for a, b in EDGES:
    seg(ax, a, b, color="#d62728", lw=3)
dots(ax, pts, 34)
for f in ([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
          [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
          [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]):
    face_poly(ax, f, "#d62728", 0.10)
clean(ax, (-1, 2))
ax.set_title("1. Before: a block of 3 x 3 x 3 cubes, points alternating black and white.\nThe middle cube (red) is the one taken out.", fontsize=11)
fig.savefig(OUT / "1_block_before.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 2. straight down against the quarter turn
fig = plt.figure(figsize=(13, 6.5))
turn = screw(2, 1)
shift = {v: (v[0], v[1], 1) for v in turn}
for k, (m, title) in enumerate(((shift, "Straight shift: the bottom of the hole moved straight up to the top.\nBlack lands on white, white on black. It cannot close."),
                                (turn, "Quarter turn, then shift: the bottom turned a quarter turn about the\nupright axis and moved up. Black meets black, white meets white."))):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    for a, b in EDGES:
        seg(ax, a, b, color="#888888", lw=1.5)
    face_poly(ax, [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], "#1f77b4", 0.15)
    face_poly(ax, [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)], "#1f77b4", 0.15)
    for i, (a, b) in enumerate(m.items()):
        c = GROUP_COLORS[i]
        ok = col(a) == col(b)
        t = np.linspace(0, 1, 30)
        mid = np.array([0.5, 0.5])
        pa, pb = np.array(a[:2], float), np.array(b[:2], float)
        ang_a = np.arctan2(*(pa - mid)[::-1]); ang_b = np.arctan2(*(pb - mid)[::-1])
        d = (ang_b - ang_a + np.pi) % (2 * np.pi) - np.pi
        ang = ang_a + d * t
        rad = np.sqrt(0.5) * (1 + 0.25 * np.sin(np.pi * t))
        ax.plot(0.5 + rad * np.cos(ang), 0.5 + rad * np.sin(ang), t, color=c, lw=2.2, ls="-" if ok else ":")
        ax.text(b[0], b[1], 1.13, "abcd"[i], color=c, fontsize=14, ha="center", weight="bold")
        ax.text(a[0], a[1], -0.2, "abcd"[i], color=c, fontsize=14, ha="center", weight="bold")
        if not ok:
            ax.text(*(np.array(b) + (0.0, 0.0, 0.28)), "x", color="red", fontsize=15, ha="center", weight="bold")
    dots(ax, CORNERS, 170)
    clean(ax, (-0.25, 1.25), elev=20, azim=-58)
    ax.set_title(title, fontsize=10.5)
fig.suptitle("2. The join. Each letter on the bottom face goes to the same letter on the top face.", fontsize=12)
fig.savefig(OUT / "2_quarter_turn.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 3. what becomes one
K = Complex(1, [screw(i, 1) for i in range(3)])
fig = plt.figure(figsize=(13, 6.5))
ax = fig.add_subplot(1, 2, 1, projection="3d")
groups = {}
for a, b in EDGES:
    r = K.E.f(frozenset((a, b)))
    groups.setdefault(r, []).append((a, b))
assert sorted(len(g) for g in groups.values()) == [3, 3, 3, 3]
for i, g in enumerate(groups.values()):
    for a, b in g:
        seg(ax, a, b, color=GROUP_COLORS[i], lw=4)
dgroups = {}
for a in CORNERS:
    for b in CORNERS:
        if a < b and col(a) == 0 and col(b) == 0:
            dgroups.setdefault(K.E.f(frozenset((a, b))), []).append((a, b))
assert sorted(len(g) for g in dgroups.values()) == [2, 2, 2]
for i, g in enumerate(dgroups.values()):
    for a, b in g:
        seg(ax, a, b, color=DIAG_COLORS[i], lw=2, ls="--")
dots(ax, CORNERS, 190)
clean(ax, (-0.2, 1.2), elev=20, azim=-58)
ax.set_title("The hole's 12 edges become 4 links (one color each, 3 edges a link).\nIts 6 black-to-black face diagonals (dashed) become 3.\nIts 4 black corners become one black point, its 4 white corners one white point.", fontsize=10)
ax = fig.add_subplot(1, 2, 2)
ax.set_aspect("equal")
ax.axis("off")
B, W = np.array([0.0, 0.0]), np.array([3.0, 0.0])
for i in range(4):
    bend = (i - 1.5) * 0.9
    t = np.linspace(0, 1, 40)
    x = B[0] + (W[0] - B[0]) * t
    y = bend * np.sin(np.pi * t)
    ax.plot(x, y, color=GROUP_COLORS[i], lw=4)
for i in range(3):
    th = np.linspace(0, 2 * np.pi, 80)
    rr = 0.55 + 0.28 * i
    ax.plot(B[0] - rr + rr * np.cos(th), rr * 0.9 * np.sin(th), color=DIAG_COLORS[i], lw=2, ls="--")
ax.scatter(*B, s=600, c="black", zorder=5)
ax.scatter(*W, s=600, c="white", edgecolors="black", linewidths=2, zorder=5)
ax.set_xlim(-2.9, 3.6); ax.set_ylim(-1.9, 1.9)
ax.set_title("What is left of the hole after the join (a diagram, not a shape in space):\n2 points, 4 black-to-white links between them,\n3 face diagonals that each leave the black point and come back to it.", fontsize=10)
fig.suptitle("3. What becomes one (read from the construction, exact)", fontsize=12)
fig.savefig(OUT / "3_what_becomes_one.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 4. the angle round a joined link
fig, axs = plt.subplots(1, 3, figsize=(14, 5.2))
cases = [(3, "The cube that was taken out, closed on itself the same way:\n3 cube corners round each link = 270 deg.\n90 deg MISSING (a cone's kind; a mass's kind)."),
         (4, "Ordinary flat space:\n4 cube corners round each link = 360 deg.\nNothing missing, nothing extra."),
         (9, "The space left behind, closed with the quarter turn:\n9 cube corners round each joined link = 810 deg.\n450 deg EXTRA (a saddle's kind; the opposite of a mass's).")]
cm = plt.get_cmap("viridis")
for ax, (k, title) in zip(axs, cases):
    ax.set_aspect("equal"); ax.axis("off")
    for j in range(k):
        r = 1.0 + (0.11 * j if k > 4 else 0.0)
        ax.add_patch(Wedge((0, 0), r, 90 * j, 90 * (j + 1), facecolor=cm(j / 9), edgecolor="black", lw=1.2, alpha=0.75, zorder=10 - j))
        a = np.radians(90 * j + 45)
        ax.text(0.62 * r * np.cos(a) * (1 if k <= 4 else 1.0 + 0.05 * j), 0.62 * r * np.sin(a) * (1 if k <= 4 else 1.0 + 0.05 * j), str(j + 1),
                ha="center", va="center", fontsize=11, color="white", weight="bold", zorder=20)
    ax.scatter(0, 0, s=90, c="red", zorder=30)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)
    ax.set_title(title, fontsize=10)
fig.suptitle("4. Looking along one link (the red dot): the cube corners that meet round it.\nIn the right-hand picture the corners go round two and a quarter times, like a spiral ramp; later ones are drawn larger so they show.", fontsize=11.5)
fig.savefig(OUT / "4_angle_round_a_link.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ---------------------------------------------------------------- 5. how the neighbours meet
fig = plt.figure(figsize=(13.5, 6.8))
ax = fig.add_subplot(1, 2, 1, projection="3d")
for c in [(0, 0, 1), (0, 0, -1)]:
    for a, b in EDGES:
        seg(ax, np.add(a, c), np.add(b, c), color="#1f77b4", lw=2)
for c in [(1, 0, 0), (-1, 0, 0)]:
    for a, b in EDGES:
        seg(ax, np.add(a, c), np.add(b, c), color="#2ca02c", lw=1.2, alpha=0.6)
for c in [(0, 1, 0), (0, -1, 0)]:
    for a, b in EDGES:
        seg(ax, np.add(a, c), np.add(b, c), color="#ff7f0e", lw=1.2, alpha=0.6)
for a, b in EDGES:
    seg(ax, a, b, color="#d62728", lw=1.2, ls=":")
allp = {tuple(int(v) for v in np.add(p, c)) for c in [(0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)] for p in CORNERS}
dots(ax, sorted(allp), 40)
clean(ax, (-1, 2), elev=16, azim=-60)
ax.set_title("Before: the six cubes that touch the hole (dotted red).\nUp and down (blue), left and right (green), front and back (orange)\nare one cube apart.", fontsize=10)

ax = fig.add_subplot(1, 2, 2, projection="3d")
# the cube above stays; the cube below is brought up to it, turned a quarter turn (bottom face (x,y) meets top face (1-y, x))
for a, b in EDGES:
    seg(ax, np.add(a, (0, 0, 1)), np.add(b, (0, 0, 1)), color="#1f77b4", lw=2)


def below(p):
    x, y, z = p
    return (1 - y, x, z)        # the cube below, turned so that its top face lies as the join puts it


for a, b in EDGES:
    seg(ax, below(a), below(b), color="#1f77b4", lw=2)
join = [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
face_poly(ax, join, "#d62728", 0.25)
labs = {(0, 0): "a", (1, 0): "b", (1, 1): "c", (0, 1): "d"}
for (x, y), s in labs.items():
    X, Y, _ = turn[(x, y, 0)]
    ax.text(X + 0.07, Y + 0.07, 1.07, s, color="#d62728", fontsize=13, weight="bold")
    px, py, _ = below((x, y, 0))
    ax.text(px, py, -0.2, s, color="#555555", fontsize=12, ha="center")
    ax.text(x, y, 2.12, s, color="#555555", fontsize=12, ha="center")
pts5 = {tuple(np.add(p, (0, 0, 1))) for p in CORNERS} | {below(p) for p in CORNERS if p[2] == 0}
for p in pts5:
    black = (col(p) == 0) if p[2] >= 1 else (col((p[1], 1 - p[0], p[2])) == 1)
    ax.scatter(*p, s=110, c="black" if black else "white", edgecolors="black", linewidths=1.2, depthshade=False, zorder=5)
# a straight path coming down through the upper cube and going on through the lower one
ent = np.array([0.25, 0.2])
ax.plot([ent[0]] * 2, [ent[1]] * 2, [2.25, 1.0], color="black", lw=2.5)
ax.plot([ent[0]] * 2, [ent[1]] * 2, [1.0, -0.25], color="black", lw=2.5)
ax.scatter(ent[0], ent[1], 1.0, s=40, c="red", zorder=9)
clean(ax, (-0.6, 1.6), elev=14, azim=-60)
ax.set_title("After: the cube below now sits directly under the cube above, turned a\nquarter turn (letters: the corner of the lower cube that stood under 'a' is now\nunder the upper cube's 'b' corner, and so on). A straight path (black) goes\nthrough one cube sooner, and what it meets below is turned a quarter turn.", fontsize=9.5)
fig.suptitle("5. How the neighbours meet. The same happens left to right and front to back, all with the same handedness.", fontsize=11.5)
fig.savefig(OUT / "5_neighbours_meet.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("written to", OUT)
