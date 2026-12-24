"""A look (sandbox, rule 16), 22 December 2026: what can be checked exactly, here, of the handoff of 22 December.

The handoff `docs/handoffs/HANDOFF_2026-12-22_gravity_on_the_diagonals.md` carries one chat session into the working
copy. Its ten looks were made in chat; their scripts (`gravity_looks_2026-12-22.zip`) were not with the handoff, so
none of them is re-run here. This look checks, independently and from nothing but the lattice and textbook
constants, the statements of the handoff that need no script of its own. It does NOT check `lean.py`, `sq.py`,
`relax.py`, `hop.py`, `face4c.py` or `corks.py`.

Her words behind it (the handoff, section 1; verbatim there in quotation marks): "so that black meets black and
white meets white"; "Only the diagonals count for anything"; "The links don't bend, they join at a different angle
from how they join in flat lattice space."

EXPECTATIONS, written before computing:
  E1. Sizes (handoff, section 2, last paragraph). GM/c^2 r is 7.0e-10 at Earth's surface and 2.1e-6 at the Sun's;
      GM/3c^2 for Earth is about 1.5 mm; 8 pi G / c^2 is 1.87e-26 m a kilogram, 0.11 m for Earth, 37 km for the Sun.
  E2. Shortest wavelengths (her decision 11): 4 sqrt 2 = 5.66 and 3 sqrt 3 = 5.20 edge lengths.
  E3. Closing the hole left by one cube with colors matched forces a quarter turn (a plain slide and a half turn
      both put black on white). With all three face pairs glued by the same screw the 8 corners become 2 nodes
      (one black, one white) and the 12 edges become 4 links of 3 edges each. Outside a removed cube 3 cubes
      (270 degrees) meet at each of the hole's edges, so 810 degrees round each link and 4 x (810 - 360) = 1800.
  E4. Round a face diagonal of one color's web the two endpoints share 4 neighbors, in a ring with gaps
      70.53, 109.47, 70.53, 109.47 degrees (two tetrahedra, two octahedra), total 360.
  E5. No closed triangle of diagonals (12 face, 8 body) contains a body diagonal.
  E6. Einstein's space outside a mass (the textbook Schwarzschild slice): a ring's radius grows, for each step
      outward, short by the share M/r. Integrated, the ring is short by the share M ln r / r, coefficient 1.
      The handoff's `rule.py` row prints "tangential -2M ln r / r": expected NOT to be reproduced (coefficient 1,
      not 2).
  E7. Lossless hopping from one spot on one color's face-diagonal web (`spread.py`): the steady level is
      a/d + b + c d^2 in a closed box (the last two terms are the box's), the same in every direction at equal
      distance to about 1 %.
"""
import itertools
import math
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "out" / "handoff_checks_look_2026-12-22.txt"
lines = []


def say(text=""):
    print(text)
    lines.append(text)


# ---------------------------------------------------------------- E1 sizes
G = 6.67430e-11            # CODATA 2018, m^3 kg^-1 s^-2
C = 299792458.0            # exact
GM_EARTH = 3.986004418e14  # IAU / IERS nominal, m^3 s^-2
GM_SUN = 1.32712440018e20
R_EARTH = 6.371e6          # mean radius, m
R_SUN = 6.957e8            # IAU nominal, m
M_EARTH = GM_EARTH / G
M_SUN = GM_SUN / G
say("E1. Sizes (constants: CODATA G, exact c, IAU nominal GM and radii; general knowledge, to verify)")
say(f"    GM/c^2 r  Earth surface {GM_EARTH / C**2 / R_EARTH:.3e}   (handoff 7.0e-10)")
say(f"    GM/c^2 r  Sun surface   {GM_SUN / C**2 / R_SUN:.3e}   (handoff 2.1e-6)")
say(f"    GM/3c^2   Earth         {GM_EARTH / 3 / C**2 * 1e3:.3f} mm   (handoff about 1.5 mm)")
k = 8 * math.pi * G / C**2
say(f"    8 pi G/c^2              {k:.3e} m/kg   (handoff 1.87e-26)")
say(f"    times Earth's mass      {k * M_EARTH:.3f} m   (handoff 0.11 m)")
say(f"    times the Sun's mass    {k * M_SUN / 1e3:.1f} km   (handoff 37 km)")

# ---------------------------------------------------------------- E2 wavelengths
say()
say(f"E2. 4 sqrt 2 = {4 * math.sqrt(2):.3f}   3 sqrt 3 = {3 * math.sqrt(3):.3f}   (handoff 5.66, 5.20)")

# ---------------------------------------------------------------- E3 the hole left by one cube
say()
say("E3. The hole left by one cube, opposite faces glued")
corners = list(itertools.product((0, 1), repeat=3))
edges = [(a, b) for a in corners for b in corners if a < b and sum(abs(x - y) for x, y in zip(a, b)) == 1]


def colour(p):
    return sum(p) % 2


def glue_map(axis, quarter_turns):
    """Map a corner on the face coordinate[axis] = 0 to its partner on the face = 1, after turning the face
    by quarter_turns quarter turns about its center (same screw sense for every axis)."""
    u, v = [(1, 2), (2, 0), (0, 1)][axis]

    def f(p):
        a, b = p[u], p[v]
        for _ in range(quarter_turns % 4):
            a, b = 1 - b, a          # a quarter turn of the unit square about its center
        q = list(p)
        q[axis], q[u], q[v] = 1, a, b
        return tuple(q)
    return f


def classes(items, pairs):
    parent = {x: x for x in items}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in pairs:
        parent[find(a)] = find(b)
    groups = {}
    for x in items:
        groups.setdefault(find(x), []).append(x)
    return list(groups.values())


for turns, name in ((0, "plain slide"), (1, "quarter turn"), (2, "half turn"), (3, "quarter turn, other way")):
    f = glue_map(0, turns)
    face = [p for p in corners if p[0] == 0]
    ok = all(colour(p) == colour(f(p)) for p in face)
    say(f"    one face pair, {name:<24} colors matched: {ok}")

for turns in (1, 3):
    vpairs, epairs = [], []
    for axis in range(3):
        f = glue_map(axis, turns)
        for p in corners:
            if p[axis] == 0:
                vpairs.append((p, f(p)))
        for a, b in edges:
            if a[axis] == 0 and b[axis] == 0:
                fa, fb = f(a), f(b)
                epairs.append(((a, b), (min(fa, fb), max(fa, fb))))
    vc = classes(corners, vpairs)
    ec = classes(edges, epairs)
    one_colour = all(len({colour(p) for p in g}) == 1 for g in vc)
    sizes = sorted(len(g) for g in ec)
    say(f"    all three pairs, screw {turns} quarter turn(s): nodes {len(vc)} (each one color: {one_colour}), "
        f"links {len(ec)} of sizes {sizes}")
    excess = sum(270 * n - 360 for n in sizes)
    say(f"        degrees round the links (3 cubes, 270, at each hole edge): {[270 * n for n in sizes]}; "
        f"total excess {excess}")

# top to bottom alone
f = glue_map(2, 1)
vpairs = [(p, f(p)) for p in corners if p[2] == 0]
epairs = []
for a, b in edges:
    if a[2] == 0 and b[2] == 0:
        fa, fb = f(a), f(b)
        epairs.append(((a, b), (min(fa, fb), max(fa, fb))))
say(f"    top to bottom alone, quarter turn: nodes {len(classes(corners, vpairs))}, "
    f"links {len(classes(edges, epairs))}   (handoff 4 nodes, 8 links)")

# ---------------------------------------------------------------- E4 round a face diagonal
say()
say("E4. Round a face diagonal of one color's web")
face_steps = [s for s in itertools.product((-1, 0, 1), repeat=3) if sorted(map(abs, s)) == [0, 1, 1]]
body_steps = [s for s in itertools.product((-1, 1), repeat=3)]
A = np.array((0, 0, 0))
B = np.array((1, 1, 0))
nbrs = lambda p: {tuple(p + np.array(s)) for s in face_steps}       # noqa: E731
common = sorted(nbrs(A) & nbrs(B))
axis = (B - A) / np.linalg.norm(B - A)
mid = (A + B) / 2
proj = []
for c in common:
    w = np.array(c) - mid
    w = w - (w @ axis) * axis
    proj.append(w)
e1 = proj[0] / np.linalg.norm(proj[0])
e2 = np.cross(axis, e1)
ang = sorted(math.degrees(math.atan2(w @ e2, w @ e1)) % 360 for w in proj)
gaps = [(ang[(i + 1) % len(ang)] - ang[i]) % 360 for i in range(len(ang))]
say(f"    shared neighbors {len(common)}; gaps in degrees {[round(g, 2) for g in gaps]}; total {sum(gaps):.2f}")
say(f"    tetrahedron's angle {math.degrees(math.acos(1 / 3)):.2f}, octahedron's {math.degrees(math.acos(-1 / 3)):.2f}")

# ---------------------------------------------------------------- E5 triangles of diagonals
say()
steps = [("face", s) for s in face_steps] + [("body", s) for s in body_steps]
tri_all = tri_body = 0
for (ka, a), (kb, b), (kc, c) in itertools.combinations(steps, 3):
    if all(x + y + z == 0 for x, y, z in zip(a, b, c)):
        tri_all += 1
        if "body" in (ka, kb, kc):
            tri_body += 1
say(f"E5. Closed triangles among the 12 face and 8 body diagonal steps: {tri_all}; containing a body diagonal: "
    f"{tri_body}")

# ---------------------------------------------------------------- E6 the ring's growth outside a mass
say()
say("E6. Einstein's space outside a mass (Schwarzschild slice), M = 1e-4 in units of the innermost radius")
M = 1e-4
R = np.linspace(1.0, 1000.0, 2_000_001)
drho = 1.0 / np.sqrt(1.0 - 2.0 * M / R)
rho = 1.0 + np.concatenate(([0.0], np.cumsum((drho[1:] + drho[:-1]) / 2 * np.diff(R))))
growth_short = (1.0 - np.gradient(R, rho)) * rho / M                 # expected 1: short by the share M / rho
say(f"    (1 - dR/d rho) x rho / M at rho = 10, 100, 900: "
    f"{[round(float(np.interp(x, rho, growth_short)), 4) for x in (10, 100, 900)]}   (1 means short by M/r)")
coef = (rho - R) / (M * np.log(rho))
say(f"    (rho - R) / (M ln rho) at rho = 10, 100, 900: "
    f"{[round(float(np.interp(x, rho, coef)), 4) for x in (10, 100, 900)]}   (1 means -M ln r / r; the handoff "
    f"prints -2M ln r / r)")

# ---------------------------------------------------------------- E7 lossless hopping on the face web
say()
say("E7. Lossless hopping from one spot on one color's face-diagonal web (closed box, 128 a side)")
n = 128
kx = 2 * np.pi * np.fft.fftfreq(n)
cx, cy, cz = np.cos(kx)[:, None, None], np.cos(kx)[None, :, None], np.cos(kx)[None, None, :]
lam = (cx * cy + cy * cz + cz * cx) / 3.0                             # mean over the 12 face-diagonal steps
denom = 1.0 - lam
zero = denom < 1e-12                                                 # the two modes that never decay
denom[zero] = 1.0
gk = 1.0 / denom
gk[zero] = 0.0
g = np.real(np.fft.ifftn(gk))
pts = [p for p in itertools.product(range(0, 25), repeat=3)
       if p[0] >= p[1] >= p[2] and sum(p) % 2 == 0 and 36 <= sum(x * x for x in p) <= 576]
d = np.array([math.sqrt(sum(x * x for x in p)) for p in pts])
val = np.array([g[p] for p in pts])
design = np.column_stack([1 / d, np.ones_like(d), d * d])
(a, b, c), *_ = np.linalg.lstsq(design, val, rcond=None)
resid = (val - design @ np.array([a, b, c])) / (a / d)
say(f"    fit level = a/d + b + c d^2 over {len(pts)} points, 6 <= d <= 24: a = {a:.5f}, "
    f"largest miss as a share of a/d: {np.abs(resid).max():.4f}")
for dd, group in (("72", [(6, 6, 0), (8, 2, 2)]), ("108", [(6, 6, 6), (10, 2, 2)]),
                  ("144", [(12, 0, 0), (8, 8, 4)]), ("288", [(12, 12, 0), (16, 4, 4)])):
    vals = [g[p] - b for p in group]
    say(f"    d^2 = {dd}: level above the box's constant at {group}: {[round(float(v), 6) for v in vals]}; "
        f"spread {abs(vals[0] - vals[1]) / abs(np.mean(vals)):.4f}")

OUT.parent.mkdir(exist_ok=True)
OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
print(f"\nwritten: {OUT}", file=sys.stderr)
