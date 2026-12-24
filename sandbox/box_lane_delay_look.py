"""A look, 24 December 2026: light's delay on the box-diagonal lane against the body-diagonal lane.

Hers (24 December, notebook first): "can you redo the work using box diagonals?" The redo is
`src/graphity/box_diagonals.py` with its tests. This look asks the first question the redo raises: for the same
stretched links, is light on the new lane delayed by the same share as light on the old lane?

Both readers are the shortest path in ticks over a lane's steps, a tick for each unit of a step's length, the
lengths derived from the cube edges (`graphity.diagonals`, `graphity.box_diagonals`). "Share" below is
(ticks with the stretch - ticks without) / (ticks without), along a cube edge.

EXPECTATIONS (written before computing; by hand to first order):
  D1. Every link along x longer by d = 0.001, the others unchanged, light along x. Body lane: a step's length
      sqrt((1+d)^2 + 2) is longer by the share d/3. Box lane: the step (2,+-1,+-1) has length
      sqrt(4 (1+d)^2 + 2), longer by the share 2d/3. So the box lane's delay share is TWICE the body lane's:
      ratio 2.00 within 1 %.
  D2. Every link longer by d = 0.001 (all three families): both lanes exactly the share d; ratio 1 to 1e-9.
  D3. The relaxed halo of the modules' tests (curl 8 on one x-link, alpha = -0.5), torus of side 12, light
      along x past the link at an offset of 0, 1 and 2 links: the box lane's delay share is larger than the
      body lane's at each offset, by a factor between 1 and 3 (a guess: the halo stretches x-links only, as
      D1, but the two lanes' zigzags sample different cubes).

What this cannot show: which lane the measured delay of light past the Sun favors. The stretch here is the
old carrier's (cube edges, one alpha); her carrier since 22 December is the face diagonals' own lengths.

OUTCOME (seconds; out/box_lane_delay_look_2026-12-24.txt):
  D1 HELD: body lane 3.3344e-04 (d/3), box lane 6.6678e-04 (2d/3); ratio 1.9997.
  D2 HELD: both lanes 0.001000000; ratio 1 to nine places.
  D3 FAILED: my guess of a factor between 1 and 3 was wrong. Past the relaxed halo the box lane's delay
  share is 4.2, 3.6 and 6.1 times the body lane's at offsets of 0, 1 and 2 links (body 8.0e-03, 2.8e-03,
  4.2e-04; box 3.4e-02, 1.0e-02, 2.6e-03). Larger on the box lane at every offset, as expected; why by
  more than D1's factor of 2 was not found (a guess, not checked: the body lane's zigzag can go round the
  most stretched cubes more cheaply than the box lane's longer steps can).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from graphity import box_diagonals as bd  # noqa: E402
from graphity import diagonals, lengths  # noqa: E402

BASE = Path(__file__).parent / "out" / "box_lane_delay_look_2026-12-24"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def shares(delta, src, dst):
    flat = np.zeros_like(delta)
    body = diagonals.light_ticks(diagonals.diagonal_lengths(delta), src, dst)
    body0 = diagonals.light_ticks(diagonals.diagonal_lengths(flat), src, dst)
    box = bd.light_ticks(bd.box_lengths(delta), src, dst)
    box0 = bd.light_ticks(bd.box_lengths(flat), src, dst)
    return (body - body0) / body0, (box - box0) / box0


def main():
    say("A look, 24 December 2026: light's delay on the box-diagonal lane against the body-diagonal lane")
    say()
    dims = (12, 12, 12)
    d = 1e-3

    delta = np.zeros((3,) + dims)
    delta[0] = d
    b, x = shares(delta, (2, 0, 0), (6, 0, 0))
    say("D1. x-links longer by %.3f: delay share, body lane %.6e (d/3 = %.6e), box lane %.6e (2d/3 = %.6e); ratio %.4f"
        % (d, b, d / 3, x, 2 * d / 3, x / b))
    ok1 = abs(x / b - 2) < 0.02
    say("D1 %s" % ("HELD" if ok1 else "FAILED"))

    delta[:] = d
    b, x = shares(delta, (2, 0, 0), (6, 0, 0))
    say("D2. every link longer by %.3f: delay share, body lane %.9f, box lane %.9f; ratio %.9f" % (d, b, x, x / b))
    ok2 = abs(x / b - 1) < 1e-9 and abs(b - d) < 1e-9
    say("D2 %s" % ("HELD" if ok2 else "FAILED"))

    f = np.zeros((3,) + dims)
    f[0, 6, 6, 6] = 8.0
    delta, _ = lengths.relax(f, -0.5)
    say("D3. the relaxed halo (curl 8 on the x-link at (6,6,6), alpha -0.5): light from x = 4 to x = 8")
    ok3 = True
    for off in (0, 1, 2):
        src, dst = (4, 6 + off, 6 + off), (8, 6 + off, 6 + off)
        b, x = shares(delta, src, dst)
        say("    offset %d links (in y and in z): body lane %.6e, box lane %.6e; ratio %.3f" % (off, b, x, x / b if b else float("nan")))
        ok3 &= b > 0 and 1 < x / b < 3
    say("D3 %s" % ("HELD" if ok3 else "FAILED"))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
