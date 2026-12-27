"""Sandbox look, 27 December 2026 (UTC): the published neighbors' own mathematics, run beside our two looks.

WHY. Hers, 27 December: "Please read the nearest published, incorporating their approach, math, models, and
analogies where possible. if they do not align with what we are seeing, explain where. I would like to lean
on their definitions and work where possible and come back to our own ideas afterward."

WHAT IS LOOKED AT. Nothing here is her web or a rule of hers. Each part takes a formula as it is printed in
a paper read in the body today (docs/reading/notes/2026-12-27_neighbors_emergent_light_and_effective_gravity.md)
and runs it, a published number first (rule 2), then sets it beside `sandbox/clock_and_angle_look.py`
(A1, A2, A3, B1, B3) and the packet speeds of `sandbox/review_checks_dec27_look.py` (X1, X2).

  P. Puthoff, "Polarizable-vacuum (PV) representation of general relativity", arXiv:gr-qc/9909037.
     One number K at each place. His equations: light's speed c / K (7); a clock's tick longer by root K
     (11); a rod shorter by root K (13); the count of rods across a far-away stretch larger by root K
     (the line before 15); K = exp(2 G M / (r c^2)) for a round still mass (20); the turn of light past the
     sun 4 G M / (R c^2) = 1.75 seconds of arc (29); the still field's equation (61).
  R. Barcelo, Liberati and Visser, "Analogue gravity", arXiv:gr-qc/0505065 (the version on arXiv today),
     section 2.8: the same still round mass told as a FLAT space through which a medium flows inward at
     root(2 G M / r), waves in it at a fixed speed (their equation 103, the Painleve-Gullstrand form).
  L. Levin and Wen, "Quantum ether: photons and electrons from a rotor model", arXiv:hep-th/0507118,
     equation 2 with the charges left out (t = 0): J * sum E^2 - 2 g * sum cos(curl of A round a square), on
     a cubic lattice. OURS, not theirs: the cosine opened to second order (small ripples), which is the
     ordinary lattice form of Maxwell's equations; the paper itself gives only the long-wave speed, "of
     order root(g J) a". To verify against Wen, Phys. Rev. B 68, 115413 (not opened).

Units: k = G M / c^2, a length. u = k / r is "the share". The measured turn of light is 4 k / b.

EXPECTATIONS (written before computing).
  P1. Published number first. With G M of the sun 1.32712440018e20 m^3/s^2 and its radius 6.957e8 m (general
      knowledge, to verify), his equation 29 gives between 1.745 and 1.755 seconds of arc, and a ray traced
      through the index n = K = exp(2 k / r), his exact form, turns by 4 k / b to 0.1 %.
  P2. His split. Through root K alone (the clock alone, his 11; or the rods alone, his 13) the ray turns by
      2 k / b to 0.1 %: half each, and the two halves add to P1's whole to 0.1 %. These are A1 and A2 of our
      look, whose run 1 gave 1.0001 and 1.0002. COULD FAIL only by a mistake of ours: to first order it is
      the same arithmetic. What is new is the dictionary, not the number.
  P3. His rods as angles. A web of unit triangles in a plane through the mass, each link holding
      exp(k / r) rods (r at the link's middle): his rod rule exactly, in place of our 1 + u. The corners that
      go missing beyond the light's path add up to the same closed form as B1 of our look, to 2 %: a turn
      of 2 k / b toward the mass on a web without end. So B1 IS his rod share. With exp(-k / r) (links that
      hold FEWER rods near the mass, B3) the sign turns over, ratio -1 to 1 %.
  P4. His ruler laid along a radius. From the sun's edge to the earth's orbit (1.495978707e11 m) the rods
      counted along the radius exceed the far-away length by between 7.92 and 7.94 km, the notebook's 7.9 km
      by hand (24 December). And a circle is shorter than 2 pi times its rod-counted radius, as he says.
  P5. What falls as one over the distance. His still equation 61, for root K = exp(k / r): the two sides
      agree to 1e-6 of their size at r = 3, 10, 30, 100 (k = 0.01). The logarithm of root K is k / r: it obeys
      Laplace's rule, and its slope squared falls as the distance to the power -4 exactly (T113's still
      field on the web read -4.08). A share that is LINEAR in that field falls as one over the distance; a
      share that is the SQUARE of its slope cannot.
  P6. Where his form leaves Einstein's. For the clock part, exp(-2u) and Einstein's ((1 - u/2)/(1 + u/2))^2
      agree through u^2 and part at u^3 by u^3 / 6 (to 1 %, at u = 1e-3). For the rod part, exp(2u) and
      (1 + u/2)^4 part already at u^2, by u^2 / 2 (to 1 %). At the sun's edge (u = 2.1e-6) both gaps are
      below 1e-11.
  R1. The same bending with flat space. A wave of fixed speed 1 in a medium flowing inward at
      root(2 k / r), traced as a ray (Hamilton's equations for H = |p| + v . p), turns by 4 k / b to 1 %,
      at k / b = 1e-4. No clock share and no angle share is put in: all of it is the flow. COULD FAIL: the
      flow is of size root(k), a hundred times the turn; only if the pieces of that size cancel does
      4 k / b come out.
  L1. The lattice photon has two crosswise kinds at one and the same beat at EVERY wave length and in every
      direction: the three beats squared of the lattice's curl-of-curl are 0, s, s with
      s = sum over the three directions of 4 sin^2(k_i / 2), to 1e-12, at 200 random wave numbers.
      (An identity once the matrix is written down; it checks the matrix.)
  L2. Its packet speed, over the long-wave speed: along a cube edge cos(pi / L) for a wave L edges long;
      along a face diagonal cos(pi / (L root 2)); along a cube's long diagonal cos(pi / (L root 3)).
      Numerically (slope of the beat) to 1e-6. At L = 4 root 3: 0.899, 0.949, 0.966. It is forward at every
      wave longer than 2, root 2 and 2 / root 3 = 1.155 edges, where it stops. So this lattice photon does
      NOT stall anywhere near 7 edges; our candidate arrow rule's stall at 7.008 along the long diagonal is
      a property of our rule and web, not of "light on a lattice" as such.

OUTCOME (filled in after the run, below the expectations, never above them): see the end of this file.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent / "out"

GM_SUN = 1.32712440018e20     # m^3 / s^2 (general knowledge, to verify)
R_SUN = 6.957e8               # m, the nominal solar radius (general knowledge, to verify)
AU = 1.495978707e11           # m
C = 299792458.0               # m / s
ARCSEC = np.pi / 180.0 / 3600.0
ROOT3 = np.sqrt(3.0)
NB = np.array([[1.0, 0.0], [0.5, ROOT3 / 2], [-0.5, ROOT3 / 2], [-1.0, 0.0], [-0.5, -ROOT3 / 2], [0.5, -ROOT3 / 2]])


def trace_index(a, k, b, far=4000.0):
    """Turn (radians, positive toward the mass at the origin) of a ray through the index n = exp(a k / r).

    The ray starts at (-far*b, b) heading along +x and is followed to x = +far*b. RK4, step in proportion
    to the distance from the mass. The ray bends by the crosswise slope of ln n."""
    def rhs(s):
        x, y, th = s
        r3 = np.hypot(x, y) ** 3
        gx, gy = -a * k * x / r3, -a * k * y / r3            # gradient of ln n
        return np.array([np.cos(th), np.sin(th), -np.sin(th) * gx + np.cos(th) * gy])

    s = np.array([-far * b, b, 0.0])
    while s[0] < far * b:
        h = 0.01 * max(np.hypot(s[0], s[1]), b)
        k1 = rhs(s)
        k2 = rhs(s + 0.5 * h * k1)
        k3 = rhs(s + 0.5 * h * k2)
        k4 = rhs(s + h * k3)
        s = s + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0
    return -s[2]


def trace_flow(k, b, far=4000.0):
    """Turn (radians, toward the mass) of a ray of H = |p| + v . p, v = -root(2 k / r) r-hat: a wave of
    speed 1 in a medium flowing inward. Flat space; the turn is read from the direction of travel dx/dt."""
    q = np.sqrt(2.0 * k)

    def rhs(s):
        x, y, px, py = s
        r = np.hypot(x, y)
        pn = np.hypot(px, py)
        vx, vy = -q * x * r ** -1.5, -q * y * r ** -1.5
        xp = x * px + y * py
        dpx = q * (px * r ** -1.5 - 1.5 * x * xp * r ** -3.5)
        dpy = q * (py * r ** -1.5 - 1.5 * y * xp * r ** -3.5)
        return np.array([px / pn + vx, py / pn + vy, dpx, dpy])

    s = np.array([-far * b, b, 1.0, 0.0])
    first = rhs(s)
    start = np.arctan2(first[1], first[0])
    while s[0] < far * b:
        h = 0.005 * max(np.hypot(s[0], s[1]), b)
        k1 = rhs(s)
        k2 = rhs(s + 0.5 * h * k1)
        k3 = rhs(s + 0.5 * h * k2)
        k4 = rhs(s + h * k3)
        s = s + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0
    last = rhs(s)
    return -(np.arctan2(last[1], last[0]) - start)


def deficits(px, py, rods):
    """Deficit angle (2 pi less the six corners) at each point of a web of unit triangles in a plane, each
    link's length the count of rods it holds, rods(middle of the link)."""
    total = np.zeros_like(px)
    for m in range(6):
        ax, ay = NB[m]
        bx, by = NB[(m + 1) % 6]
        la = rods(px + ax / 2, py + ay / 2)
        lb = rods(px + bx / 2, py + by / 2)
        lc = rods(px + (ax + bx) / 2, py + (ay + by) / 2)
        total += np.arccos(np.clip((la ** 2 + lb ** 2 - lc ** 2) / (2 * la * lb), -1.0, 1.0))
    return 2 * np.pi - total


def lattice_beat(kv):
    """Beat (angular frequency over the long-wave speed) of the crosswise pair of the lattice photon."""
    return np.sqrt(np.sum(4.0 * np.sin(np.asarray(kv) / 2.0) ** 2))


def main():
    OUT.mkdir(exist_ok=True)
    n = 1
    while (OUT / f"neighbors_effective_gravity_look_run{n}.txt").exists():
        n += 1
    out = OUT / f"neighbors_effective_gravity_look_run{n}.txt"
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    held = []

    def mark(name, ok):
        held.append((name, bool(ok)))
        return "HELD" if ok else "FAILED"

    say("neighbors_effective_gravity_look, 27 December 2026 (UTC)")
    say()

    # ---- P1 -----------------------------------------------------------------------------------------------
    k_sun = GM_SUN / C ** 2
    alpha = 4.0 * k_sun / R_SUN
    say("P1. Puthoff's equation 29, the sun.")
    say(f"   k = G M / c^2 = {k_sun:.3f} m;  k / R = {k_sun / R_SUN:.4e};  4 k / R = {alpha:.4e} rad"
        f" = {alpha / ARCSEC:.4f} seconds of arc (his text: 1.75; Will's review: 1.7505)")
    b, k = 1.0, 1e-4
    whole = trace_index(2.0, k, b)
    say(f"   ray through n = K = exp(2 k / r), k / b = {k / b:g}: turn = {whole:.6e} = {whole / (4 * k / b):.5f} of 4 k / b")
    kk = k_sun / R_SUN
    whole_sun = trace_index(2.0, kk, 1.0)
    say(f"   the same at the sun's own k / b = {kk:.4e}: {whole_sun / ARCSEC:.4f} seconds of arc"
        f" = {whole_sun / (4 * kk):.5f} of 4 k / b")
    p1 = 1.745 < alpha / ARCSEC < 1.755 and abs(whole / (4 * k / b) - 1) < 1e-3
    say(f"   P1 {mark('P1', p1)}")
    say()

    # ---- P2 -----------------------------------------------------------------------------------------------
    say("P2. His split: the clock alone (tick longer by root K), the rods alone (root K more rods to cross).")
    half = trace_index(1.0, k, b)
    say(f"   ray through root K = exp(k / r): turn = {half:.6e} = {half / (2 * k / b):.5f} of 2 k / b")
    say(f"   clock half + rod half = {2 * half:.6e};  over the whole (P1) = {2 * half / whole:.5f}")
    say("   beside our look (run 1): A1 1.0001 of 2 k / b, A2 1.0002 of 4 k / b. Same split.")
    p2 = abs(half / (2 * k / b) - 1) < 1e-3 and abs(2 * half / whole - 1) < 1e-3
    say(f"   P2 {mark('P2', p2)}")
    say()

    # ---- P3 -----------------------------------------------------------------------------------------------
    say("P3. His rods as angles: a web of unit triangles, each link holding exp(k / r) rods.")
    kw = 1e-3
    j0, half_x, rows = 48, 1600, 1840
    yb = (j0 - 0.5) * ROOT3 / 2
    jj, ii = np.meshgrid(np.arange(j0, j0 + rows), np.arange(-2 * half_x, 2 * half_x + 1), indexing="ij")
    px = (ii + jj / 2.0).astype(float)
    py = jj * ROOT3 / 2
    keep = np.abs(px) <= half_x
    px, py = px[keep], py[keep]
    X, Y = half_x + 0.5, (j0 + rows - 0.5) * ROOT3 / 2
    closed = -kw * (2.0 / X) * (np.hypot(X, yb) / yb - np.hypot(X, Y) / Y)
    d_more = deficits(px, py, lambda x, y: np.exp(kw / np.hypot(x, y)))
    d_fewer = deficits(px, py, lambda x, y: np.exp(-kw / np.hypot(x, y)))
    say(f"   path at b = {yb:.3f} links; strip to {Y:.1f}, half-width {X:.1f}; {px.size:,} points; k = {kw:g}")
    say(f"   more rods near the mass (his rule):  sum of deficits = {d_more.sum(): .6e}")
    say(f"   closed form for this piece (B1's)   :                  {closed: .6e}   ratio {d_more.sum() / closed:.4f}")
    say(f"   -2 k / b (a web without end)        :                  {-2 * kw / yb: .6e}   ratio {d_more.sum() / (-2 * kw / yb):.4f}")
    say(f"   fewer rods near the mass (B3's case): sum of deficits = {d_fewer.sum(): .6e}"
        f"   ratio to the first {d_fewer.sum() / d_more.sum():.4f}")
    say("   (a negative sum is corners in excess, a saddle; a straight path beside it turns TOWARD the mass)")
    p3 = abs(d_more.sum() / closed - 1) < 0.02 and abs(d_fewer.sum() / d_more.sum() + 1) < 0.01
    say(f"   P3 {mark('P3', p3)}")
    say()

    # ---- P4 -----------------------------------------------------------------------------------------------
    say("P4. His ruler along a radius, sun's edge to the earth's orbit.")
    rr = np.geomspace(R_SUN, AU, 400001)
    f = np.expm1(k_sun / rr)
    extra = float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(rr)))
    say(f"   rods counted along the radius, less the far-away length: {extra / 1000:.4f} km"
        f"   (k ln(AU / R) = {k_sun * np.log(AU / R_SUN) / 1000:.4f} km)")
    circ = 2 * np.pi * AU * np.exp(k_sun / AU)
    rad = AU + (extra + R_SUN * np.expm1(k_sun / R_SUN))   # a lower bound on the counted radius: the stretch inside the sun left at its edge value
    say(f"   circle at the earth's orbit over 2 pi times its counted radius: 1 - {1 - circ / (2 * np.pi * rad):.3e}  (below 1, as he says)")
    p4 = 7.92 < extra / 1000 < 7.94 and circ < 2 * np.pi * rad
    say(f"   P4 {mark('P4', p4)}")
    say()

    # ---- P5 -----------------------------------------------------------------------------------------------
    say("P5. His still equation 61: d2f/dr2 + (2/r) df/dr = (df/dr)^2 / f, f = root K = exp(k / r), k = 0.01.")
    k5 = 0.01
    worst = 0.0
    for r in (3.0, 10.0, 30.0, 100.0):
        h = 1e-3 * r
        fm, f0, fp = np.exp(k5 / (r - h)), np.exp(k5 / r), np.exp(k5 / (r + h))
        d1 = (fp - fm) / (2 * h)
        d2 = (fp - 2 * f0 + fm) / h ** 2
        left, right = d2 + 2 * d1 / r, d1 ** 2 / f0
        scale = abs(d2)
        worst = max(worst, abs(left - right) / scale)
        say(f"   r = {r:6.1f}: left {left: .6e}  right {right: .6e}  gap over |f''| {abs(left - right) / scale:.1e}")
    r1, r2 = 10.0, 1000.0
    slope_sq = lambda r: (k5 / r ** 2) ** 2
    power = np.log(slope_sq(r2) / slope_sq(r1)) / np.log(r2 / r1)
    say(f"   ln(root K) = k / r: falls as the distance to the power -1; its slope squared to the power {power:.4f}")
    say("   beside T113 (rerun 27 December, radius 32): the still field's slope squared read -4.08; ripples, -1.97 to -2.14.")
    p5 = worst < 1e-6 and abs(power + 4) < 1e-9
    say(f"   P5 {mark('P5', p5)}")
    say()

    # ---- P6 -----------------------------------------------------------------------------------------------
    say("P6. His exponential form against Einstein's for a round still mass (isotropic labeling).")
    u = 1e-3
    g_clock = np.exp(-2 * u) - ((1 - u / 2) / (1 + u / 2)) ** 2
    g_rod = np.exp(2 * u) - (1 + u / 2) ** 4
    say(f"   u = {u:g}: clock parts differ by {g_clock:.6e} = {g_clock / (u ** 3 / 6):.4f} of u^3 / 6")
    say(f"            rod parts differ by   {g_rod:.6e} = {g_rod / (u ** 2 / 2):.4f} of u^2 / 2")
    us = k_sun / R_SUN
    gs_clock = abs(np.exp(-2 * us) - ((1 - us / 2) / (1 + us / 2)) ** 2)
    gs_rod = abs(np.exp(2 * us) - (1 + us / 2) ** 4)
    say(f"   at the sun's edge (u = {us:.3e}): clock parts differ by {gs_clock:.1e}, rod parts by {gs_rod:.1e}")
    p6 = abs(g_clock / (u ** 3 / 6) - 1) < 0.01 and abs(g_rod / (u ** 2 / 2) - 1) < 0.01 and gs_clock < 1e-11 and gs_rod < 1e-11
    say(f"   P6 {mark('P6', p6)}")
    say()

    # ---- R1 -----------------------------------------------------------------------------------------------
    say("R1. Flat space, a medium flowing inward at root(2 k / r), waves in it at speed 1 (analogue gravity, 2.8).")
    tf = trace_flow(1e-4, 1.0)
    say(f"   k / b = 1e-4: flow speed at nearest approach {np.sqrt(2e-4):.4f}; turn = {tf:.6e} = {tf / 4e-4:.4f} of 4 k / b")
    tf2 = trace_flow(1e-5, 1.0)
    say(f"   k / b = 1e-5: turn = {tf2:.6e} = {tf2 / 4e-5:.4f} of 4 k / b")
    r1 = abs(tf / 4e-4 - 1) < 0.01
    say(f"   R1 {mark('R1', r1)}")
    say()

    # ---- L1 -----------------------------------------------------------------------------------------------
    say("L1. The lattice photon (Levin and Wen's equation 2, small ripples; the opening of the cosine is ours).")
    rng = np.random.default_rng(20261227)
    worst = 0.0
    for _ in range(200):
        kv = rng.uniform(-np.pi, np.pi, 3)
        d = np.exp(1j * kv) - 1.0
        m = np.sum(np.abs(d) ** 2) * np.eye(3) - np.outer(d, d.conj())
        ev = np.sort(np.linalg.eigvalsh(m))
        s = np.sum(4 * np.sin(kv / 2) ** 2)
        worst = max(worst, abs(ev[0]), abs(ev[1] - s), abs(ev[2] - s))
    say(f"   200 random wave numbers: the three beats squared against (0, s, s): largest gap {worst:.1e}")
    l1 = worst < 1e-12
    say(f"   L1 {mark('L1', l1)}")
    say()

    # ---- L2 -----------------------------------------------------------------------------------------------
    say("L2. Its packet speed over the long-wave speed (wave length L in cube edges).")
    dirs = (("cube edge     ", np.array([1.0, 0.0, 0.0]), 1.0),
            ("face diagonal ", np.array([1.0, 1.0, 0.0]) / np.sqrt(2), np.sqrt(2.0)),
            ("long diagonal ", np.array([1.0, 1.0, 1.0]) / ROOT3, ROOT3))
    worst = 0.0
    at_short = []
    say("   L:              32       24       16        8        7   4 root 3   stops at")
    for name, nv, root in dirs:
        row = []
        for L in (32.0, 24.0, 16.0, 8.0, 7.0, 4 * ROOT3):
            kmag = 2 * np.pi / L
            dk = 1e-5
            num = (lattice_beat((kmag + dk) * nv) - lattice_beat((kmag - dk) * nv)) / (2 * dk)
            formula = np.cos(np.pi / (L * root))
            worst = max(worst, abs(num - formula))
            row.append(num)
        at_short.append(row[-1])
        say(f"   {name} " + " ".join(f"{v:8.4f}" for v in row) + f"   L = {2 / root:.4f}")
    say(f"   largest gap between the slope of the beat and the cosine formula: {worst:.1e}")
    say("   beside our candidate arrow rule on the box web (X1, X2 of the 27 December look), each over its own")
    say("   value at L = 32 (edge, face diagonal) or 8 (long diagonal, the longest run there):")
    say(f"     cube edge      at 4 root 3: {0.6180 / 1.2156:.3f}   (lattice photon {at_short[0]:.3f})")
    say(f"     face diagonal  at 4 root 3: {0.5565 / 1.2180:.3f}   (lattice photon {at_short[1]:.3f})")
    say(f"     long diagonal  at 4 root 3: {-0.8675 / 1.0531:.3f}  (lattice photon {at_short[2]:.3f}); ours stops at L = 7.008")
    l2 = (worst < 1e-6 and abs(at_short[0] - 0.899) < 5e-4 and abs(at_short[1] - 0.949) < 5e-4
          and abs(at_short[2] - 0.966) < 5e-4)
    say(f"   L2 {mark('L2', l2)}")
    say()

    say(f"{sum(h for _, h in held)} of {len(held)} expectations held: "
        + ", ".join(f"{nm} {'held' if h else 'FAILED'}" for nm, h in held))
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"written: {out}")


if __name__ == "__main__":
    main()


# OUTCOME (run 1, 27 December 2026 UTC; output sandbox/out/neighbors_effective_gravity_look_run1.txt; ten
# seconds). Eight of nine held; P5 FAILED AS WRITTEN on one line, by my arithmetic and not by his equation.
#   P1 HELD: 4 k / R = 1.7512 seconds of arc for the sun (his 1.75; Will's 1.7505 with a slightly larger
#     radius); the ray through his exact K turns by 1.00031 of 4 k / b at k / b = 1e-4, 1.00001 at the sun's.
#   P2 HELD: root K alone gives 1.00016 of 2 k / b; the two halves are 0.99984 of the whole. His clock half
#     and rod half are A1 and A2 of clock_and_angle_look.
#   P3 HELD: with each link holding exp(k / r) rods the missing corners sum to -4.688932e-05 against the
#     closed form -4.688616e-05 (ratio 1.0001; B1 with 1 + u gave -4.688839e-05). Fewer rods near the mass:
#     +4.688634e-05, ratio -0.9999. So B1 is his rod share and B3 is the opposite of his rule.
#   P4 HELD: 7.9306 km more rods along the radius than the far-away length, sun's edge to earth's orbit; the
#     circle there is shorter than 2 pi times the counted radius by at least 5.3 parts in 100 million.
#   P5 FAILED AS WRITTEN: at r = 3, 10, 30 the two sides of his equation 61 agree to 3.5e-9, 1.1e-8, 9.6e-8 of
#     |f''|; at r = 100 the gap is 1.0e-6 against the written "to 1e-6". That is round-off in my finite
#     difference (both sides are 1e-12 there, taken from differences of numbers near 1), not his equation:
#     by hand, f = exp(k / r) gives f' = -k f / r^2 and f'' = (2 k / r^3 + k^2 / r^4) f, so both sides are
#     k^2 f / r^4 exactly. Not rerun to change the expectation. The second half held: the slope squared of
#     k / r falls as the power -4.0000.
#   P6 HELD: clock parts differ by 0.998 of u^3 / 6, rod parts by 1.0017 of u^2 / 2, at u = 1e-3; at the sun's
#     edge the rod parts differ by 2.3e-12 and the clock parts by less than the arithmetic can show.
#   R1 HELD, and could have failed: flat space with an inward flow of root(2 k / r) turns the ray by 1.0005
#     of 4 k / b (1.0001 at k / b = 1e-5), though the flow itself is 0.014, thirty-five times the turn.
#   L1 HELD (an identity; it checks the matrix): 7.1e-15.
#   L2 HELD: the lattice photon's packet at 4 root 3 edges runs at 0.899, 0.949, 0.966 of its long-wave speed
#     along an edge, a face diagonal and a long diagonal, and stops only at 2, 1.414 and 1.155 edges. Our
#     candidate arrow rule at the same wave: 0.508 and 0.457 of its own long-wave value along an edge and a
#     face diagonal, and backward along the long diagonal (stop at 7.008).
# Reading (ours, unverified by any physicist). (1) Puthoff's one number K is a published set of definitions
# for exactly what clock_and_angle_look calls the clock's way and the angle's way: tick longer by root K,
# root K more rods across the same far-away stretch, light's far-away slowness K, the logarithm of root K
# equal to G M / (r c^2) and obeying Laplace's rule. "Rods shorter" in his sense is "more rods fit", our B1;
# links shorter at the same count (A3, B3) is not a case he has. (2) The split into a clock half and a rod
# half is one telling; the analogue-gravity telling has flat space and a flow and gives the same turn (R1).
# Only the whole turn is measured. (3) A plain lattice photon does not stall near 7 edges; the stall of our
# arrow rule is ours. What this look does not show: anything about her web, a swinging link, or why the
# field has the size G M / (r c^2). A first look, not a finding.
