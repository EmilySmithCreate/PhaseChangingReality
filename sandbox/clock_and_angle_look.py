"""A look, 24 December 2026, later still: the clock is a link's length change; light's bending is an angle.

Hers (24 December, notebook first): "what slows clocks? vibration/quarks moving back and forward and around
the box diagonals. vibration is slower on tighter links. vibration is the clock. near mass = tighter links";
"passing light is bent by the angles formed from the box diagonals shrinking. what slows clocks is the length
change. it's one directional. light bending is 2 directional, the angle."; "No single link holds it. this is
true. it takes at least 2 box diagonals to form an angle."

What is looked at (ours; sums and one small web in a plane; nothing here is her collapse or a rule on her
web). A still mass, weak gravity, the share u = k / (distance), k = G M / c^2, in the labeling of the brief's
section 7. Light passes at nearest distance b. The measured turn of light past the Sun is 4 k / b (read
24 December: Will, arXiv:1403.7377, its deflection equation with gamma = 1; Cassini agrees to a thousandth of
a percent on the delay).

Two ways a turn can come about, kept apart:
  * THE CLOCK'S WAY. Seen from far away light is slow to cross where ticks are slow; the side of a beam
    nearer the mass falls behind and the beam turns. No angle between links is needed: one link's own
    number does it, and a difference of that number from one link to the next.
  * THE ANGLE'S WAY. A flat web of links whose lengths differ from place to place cannot lie flat. Round a
    point the corners of the triangles that meet there no longer add up to a full turn. The missing or
    extra angle (Regge's "deficit") is made by at least three lengths; no single link has one. A straight
    path through such a web turns by the sum of the deficits on one side of it (Gauss and Bonnet).

By hand, before computing: if a link near the mass is shorter by the share u as seen from far away (so more
of them fit along the same stretch), and a tick there is longer by the same u, and light crosses one link a
local tick, then light's far-away speed is (1 - u) / (1 + u) = 1 - 2u: late by twice the clock's share.

EXPECTATIONS (written before computing):
  A1. A ray traced through a slowness 1 + u (the clock alone, OR the lengths alone) turns toward the mass
      by 2 k / b, to 1 %.
  A2. Through 1 + 2u (the clock and the lengths, the same share) it turns by 4 k / b, the measured value,
      to 1 %.
  A3. Through 1 + u - u = 1 (ticks slower by u, links shorter by u AT THE SAME COUNT as far from the mass,
      so there is less length to cross): no turn, below 1e-3 of 4 k / b. (A measurement stops this
      reading: light is seen to turn.)
  B1. A web of triangles in a plane through the mass, every link longer by u taken at its middle. The
      deficits at all points on the far side of the light's path (the strip from b outward) add up to
      -k times the sum of area / distance^3 over those points, to 2 %; and that sum is 2 / b for a strip
      that goes on for ever (closed form for the piece computed). In words: the angles add up to a turn
      of 2 k / b toward the mass, HALF the measured turn. The other half is the clock's (A1).
  B2. No single link holds it: at first order the deficit at a point is unchanged when any ONE of its
      twelve lengths is all that differs from 1 ... no: stated so it can fail: with every link at a point
      longer by one and the same share (whatever the share), the deficit at that point is zero to 1e-12;
      only a DIFFERENCE between the lengths round a point makes an angle.
  B3. With the links shorter near the mass instead (u to -u, the same count), every deficit changes sign:
      the angles turn light AWAY from the mass by 2 k / b.

OUTCOME (filled in after the run, below the expectations, never above them): see the end of this file.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent / "out"


def trace(a, k, b, far=4000.0):
    """Turn (radians, positive toward the mass at the origin) of a ray through slowness n = 1 + a k / r.

    The ray starts at (-far*b, b) heading along +x and is followed to x = +far*b. RK4, step in
    proportion to the distance from the mass."""
    def rhs(s):
        x, y, th = s
        r = np.hypot(x, y)
        n = 1.0 + a * k / r
        gx, gy = -a * k * x / r ** 3, -a * k * y / r ** 3
        return np.array([np.cos(th), np.sin(th), (-np.sin(th) * gx + np.cos(th) * gy) / n])

    s = np.array([-far * b, b, 0.0])
    while s[0] < far * b:
        h = 0.01 * max(np.hypot(s[0], s[1]), b)
        k1 = rhs(s)
        k2 = rhs(s + 0.5 * h * k1)
        k3 = rhs(s + 0.5 * h * k2)
        k4 = rhs(s + h * k3)
        s = s + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6.0
    return -s[2]


ROOT3 = np.sqrt(3.0)
NB = np.array([[1.0, 0.0], [0.5, ROOT3 / 2], [-0.5, ROOT3 / 2], [-1.0, 0.0], [-0.5, -ROOT3 / 2], [0.5, -ROOT3 / 2]])


def deficits(px, py, share):
    """Deficit angle (2 pi less the six corners) at each point (px, py) of a web of unit triangles in a
    plane, each link's length 1 + share(middle of the link)."""
    total = np.zeros_like(px)
    for m in range(6):
        ax, ay = NB[m]
        bx, by = NB[(m + 1) % 6]
        la = 1.0 + share(px + ax / 2, py + ay / 2)                    # spoke to neighbor m
        lb = 1.0 + share(px + bx / 2, py + by / 2)                    # spoke to neighbor m + 1
        lc = 1.0 + share(px + (ax + bx) / 2, py + (ay + by) / 2)      # the rim between the two neighbors
        total += np.arccos(np.clip((la ** 2 + lb ** 2 - lc ** 2) / (2 * la * lb), -1.0, 1.0))
    return 2 * np.pi - total


def main():
    OUT.mkdir(exist_ok=True)
    n = 1
    while (OUT / f"clock_and_angle_look_run{n}.txt").exists():
        n += 1
    out = OUT / f"clock_and_angle_look_run{n}.txt"
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    held = []
    say("clock_and_angle_look, 24 December 2026")
    say()
    # ---- A: rays -------------------------------------------------------------------------------------
    b, k = 1.0, 1e-4
    say(f"A. Rays past a mass: nearest distance b = {b}, k = {k} (k / b = {k / b:g}); measured turn = 4 k / b.")
    t1 = trace(1.0, k, b)
    t2 = trace(2.0, k, b)
    t0 = trace(0.0, k, b)
    say(f"   A1 slowness 1 + u   : turn = {t1:.6e}  = {t1 / (2 * k / b):.4f} of 2 k / b")
    say(f"   A2 slowness 1 + 2u  : turn = {t2:.6e}  = {t2 / (4 * k / b):.4f} of 4 k / b")
    say(f"   A3 slowness 1       : turn = {t0:.3e}  = {abs(t0) / (4 * k / b):.2e} of 4 k / b")
    a1 = abs(t1 / (2 * k / b) - 1) < 0.01
    a2 = abs(t2 / (4 * k / b) - 1) < 0.01
    a3 = abs(t0) / (4 * k / b) < 1e-3
    held += [("A1", a1), ("A2", a2), ("A3", a3)]
    say(f"   A1 {'HELD' if a1 else 'FAILED'}   A2 {'HELD' if a2 else 'FAILED'}   A3 {'HELD' if a3 else 'FAILED'}")
    say()
    # ---- B: angles in a web of triangles ----------------------------------------------------------------
    say("B. A web of unit triangles in a plane through the mass (mass at the origin, off the strip).")
    k = 1e-3
    for j0, half_x, rows in ((12, 400, 460), (24, 800, 920), (48, 1600, 1840)):
        yb = (j0 - 0.5) * ROOT3 / 2                       # the path: half way between two rows of points
        jj, ii = np.meshgrid(np.arange(j0, j0 + rows), np.arange(-2 * half_x, 2 * half_x + 1), indexing="ij")
        px = (ii + jj / 2.0).astype(float)
        py = jj * ROOT3 / 2
        keep = np.abs(px) <= half_x
        px, py = px[keep], py[keep]
        X, Y = half_x + 0.5, (j0 + rows - 0.5) * ROOT3 / 2

        def u(x, y, sign=1.0):
            return sign * k / np.hypot(x, y)

        d = deficits(px, py, u)
        cell = ROOT3 / 2                                  # area of web to each point
        by_points = -k * np.sum(cell / np.hypot(px, py) ** 3)
        closed = -k * (2.0 / X) * (np.hypot(X, yb) / yb - np.hypot(X, Y) / Y)
        say(f"   path at b = {yb:8.3f} links; strip to {Y:7.1f}, half-width {X:7.1f}; {px.size:,} points")
        say(f"     sum of deficits                 = {d.sum(): .6e}")
        say(f"     -k * sum(area / distance^3)     = {by_points: .6e}   ratio {d.sum() / by_points:.4f}")
        say(f"     closed form for this piece      = {closed: .6e}   ratio {d.sum() / closed:.4f}")
        say(f"     -2 k / b (a strip for ever)     = {-2 * k / yb: .6e}   ratio {d.sum() / (-2 * k / yb):.4f}")
        last = (d.sum() / by_points, d.sum() / closed, px, py, yb)
    b1 = abs(last[0] - 1) < 0.02 and abs(last[1] - 1) < 0.02
    held.append(("B1", b1))
    say(f"   B1 (largest web: deficits against the two sums, to 2 %) {'HELD' if b1 else 'FAILED'}")
    px, py, yb = last[2], last[3], last[4]
    worst = 0.0
    for c in (-0.3, -1e-3, 1e-6, 0.02, 0.5):
        worst = max(worst, float(np.max(np.abs(deficits(px[:5000], py[:5000], lambda x, y: c + 0 * x)))))
    b2 = worst < 1e-12
    held.append(("B2", b2))
    say(f"   B2 every link longer by one share (five shares from -0.3 to 0.5): largest deficit {worst:.2e}"
        f"  {'HELD' if b2 else 'FAILED'}")
    dm = deficits(px, py, lambda x, y: -k / np.hypot(x, y))
    dp = deficits(px, py, lambda x, y: k / np.hypot(x, y))
    b3 = abs(dm.sum() / dp.sum() + 1) < 0.01 and dm.sum() > 0
    held.append(("B3", b3))
    say(f"   B3 links shorter near the mass: sum of deficits = {dm.sum(): .6e}"
        f" (ratio to B1's {dm.sum() / dp.sum():.4f})  {'HELD' if b3 else 'FAILED'}")
    say()
    say("By hand: far-away speed of light crossing one link a local tick, link shorter by u and tick longer")
    uu = 1e-6
    say(f"   by u: (1 - u) / (1 + u) = 1 - {(1 - (1 - uu) / (1 + uu)) / uu:.6f} u  (u = {uu:g})")
    say()
    say(f"{sum(h for _, h in held)} of {len(held)} expectations held: " + ", ".join(f"{n} {'held' if h else 'FAILED'}" for n, h in held))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"written: {out}")


if __name__ == "__main__":
    main()

# OUTCOME (run 1, 24 December 2026; output sandbox/out/clock_and_angle_look_run1.txt). Six of six held.
#   A1 HELD: 1.0001 of 2 k / b.   A2 HELD: 1.0002 of 4 k / b.   A3 HELD, and could not have failed (a
#   slowness of 1 is flat space).   B1 HELD: at a path 41 links from the mass, over 5.9 million points, the
#   missing angles sum to -4.688839e-05 against -4.688423e-05 (points) and -4.688616e-05 (closed form):
#   ratios 1.0001 and 1.0000. Against 2 k / b for a web without end the sum is 0.964, the rest being the
#   edges of the piece, which the closed form has.   B2 HELD, and could not have failed (triangles all
#   scaled alike keep their corners): 1.8e-15.   B3 HELD: the sign changes, ratio -1.0000.
#   So four checks that could fail, and two identities. The expectation B2 was reworded in mid-sentence
#   before the run and is left as it was written.
#   What it shows: told from clocks that stand still, half of light's measured turn needs no angle and half
#   is the angles where links of different length meet; no single link holds an angle. What it does not:
#   any rule on her web, her collapse, or box diagonals in three directions.
