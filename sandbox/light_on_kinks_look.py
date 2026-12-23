"""A look (sandbox, rule 16), 23 December 2026: her "light bends as it follows the strait path that has kinks in it
that turn to a curve in average".

Her words (notebook, 23 December): the line above; and "so mass collapses some space cubes, lengthens the remaining
diaginal links and setting them at an angle (kinks) that aggregates to the curve." With her rule of 22 December
that a hop takes time in proportion to the diagonal's length.

What is done. Space is cut into small flat cells. Inside a cell light runs dead straight. At each wall between two
cells it turns by a small kink, by the published rule for the quickest path (Fermat's; Snell's law at a wall;
general knowledge, to verify). Nothing else bends it. A cell's one number is how long its links are in hop time
against how long they are when the cells are laid side by side in flat space: 1 means the cell fits flat (no kink
at its walls), more than 1 means it does not (kinks). The cell grid is turned 0.5 radian from the ray so no wall is
grazed. The ray passes a mass at distance b = 1; sizes are in units of b; the mass is m = 0.001 (the Sun's edge
has 0.0000021; the turn is in proportion to m at this size, so the result is scaled).

Three cases:
  A. Links made longer near the mass, by any share, and still lying flat (hop time = laid-out length): every
     cell's number is 1.
  B. Kinks of the size the handoff's decision 10 names (a ring's growth for each step short by m/d), read on
     hop-time lengths: cell number 1 + m/d.
  C. Kinks of twice that (short by 2m/d): cell number 1 + 2m/d.

EXPECTATIONS, written before computing:
  E1. A: the turn is exactly 0, whatever the lengthening. Lengthening alone never bends light.
  E2. B: the kinks add up to a smooth-looking curve with total turn 2m/b (times the known factor for a path of
      finite length), closer as the cells shrink. Scaled to the Sun's edge: 0.875 arcseconds, half the measured.
  E3. C: total turn 4m/b: 1.75 arcseconds, the measured value.
  E4. In B and C the path is made only of straight pieces: the largest single kink shrinks with the cell while
      the total stays.
So her sentence would hold as a mechanism, with one number it must meet: all of the 1.75 has to come from kinks,
which needs rings short by 2m/d on hop-time lengths, and the lengthening (the clocks) adds nothing to it.
"""
import math
from pathlib import Path

OUT = Path(__file__).parent / "out" / "light_on_kinks_look_2026-12-23.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def trace(k, m, cell, X=50.0, b=1.0, phi=0.5):
    """Ray through square cells; cell number n = 1 + k m / (distance of the cell's center from the mass)."""
    ux, uy = math.cos(phi), math.sin(phi)          # the ray's first direction
    vx, vy = -uy, ux                               # across it
    px, py = -X * ux + b * vx, -X * uy + b * vy
    dx, dy = ux, uy

    def n_of(ix, iy):
        cx, cy = (ix + 0.5) * cell, (iy + 0.5) * cell
        return 1.0 + k * m / math.hypot(cx, cy)

    ix, iy = math.floor(px / cell), math.floor(py / cell)
    n_here = n_of(ix, iy)
    kinks, biggest, bounced = 0, 0.0, 0
    while (px * ux + py * uy) < X:
        tx = ((ix + (1 if dx > 0 else 0)) * cell - px) / dx if dx != 0 else math.inf
        ty = ((iy + (1 if dy > 0 else 0)) * cell - py) / dy if dy != 0 else math.inf
        if tx < ty:
            px, py = px + tx * dx, py + tx * dy
            jx, jy = ix + (1 if dx > 0 else -1), iy
            n_next = n_of(jx, jy)
            t = n_here * dy / n_next               # the part along the wall is kept, times n
            if abs(t) > 1:
                dx = -dx
                bounced += 1
                continue
            ndx, ndy = math.copysign(math.sqrt(1 - t * t), dx), t
        else:
            px, py = px + ty * dx, py + ty * dy
            jx, jy = ix, iy + (1 if dy > 0 else -1)
            n_next = n_of(jx, jy)
            t = n_here * dx / n_next
            if abs(t) > 1:
                dy = -dy
                bounced += 1
                continue
            ndx, ndy = t, math.copysign(math.sqrt(1 - t * t), dy)
        turn = abs(math.atan2(dx * ndy - dy * ndx, dx * ndx + dy * ndy))
        if turn > 0:
            kinks += 1
            biggest = max(biggest, turn)
        dx, dy, ix, iy, n_here = ndx, ndy, jx, jy, n_next
    total = math.atan2(ux * dy - uy * dx, ux * dx + uy * dy)   # + is toward the side the mass is NOT on
    return -total, kinks, biggest, bounced                     # so - is toward the mass


m, X, b = 1e-3, 50.0, 1.0
finite = X / math.hypot(X, b)
sun = 2.123e-6                                    # G M / (c^2 R) at the Sun's edge (handoff checks look)
arcsec = 180 * 3600 / math.pi
say("A look, 23 December 2026: light on straight pieces with kinks")
say("m = %g, b = 1, path from -%g to +%g; turn toward the mass counted +" % (m, X, X))
say()
ok = {}
for name, k in [("A. longer links lying flat (no kinks)", 0), ("B. rings short by m/d", 1), ("C. rings short by 2m/d", 2)]:
    say(name)
    want = 2 * k * m / b * finite
    last = None
    for cell in [0.4, 0.2, 0.1, 0.05, 0.025]:
        turn, kinks, biggest, bounced = trace(k, m, cell)
        last = turn
        say("    cell %5.3f: %6d kinks, largest single kink %.2e, total turn %.6e (%s of 2km/b; at the Sun's edge %.3f arcsec)%s"
            % (cell, kinks, biggest, turn, ("%.4f" % (turn / want)) if want else "-", (turn / m) * sun * arcsec / finite,
               ("; %d bounces" % bounced) if bounced else ""))
    ok[k] = (last == 0.0) if k == 0 else abs(last / want - 1) < 0.02
    say("    expected %.6e  ->  %s" % (want, "HELD" if ok[k] else "FAILED (outside 2 %)"))
    say()
say("E1 %s, E2 %s, E3 %s (E4: read the 'largest single kink' column against the total)" % tuple(
    "HELD" if ok[k] else "FAILED" for k in (0, 1, 2)))

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
