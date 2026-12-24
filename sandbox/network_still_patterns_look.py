"""A look, 23 December 2026: what the patterns that do not travel are (network_of_links_look.py, N2).

The structure has, at every point, two traveling branches and d - 2 patterns that stay where they are. Read
from the rule (ours, by hand): in a still pattern the numbers arriving at every point sum to zero, so J does
nothing and each number is only sent straight back with its sign turned, b = -exp(i theta) F a. A number then
bounces up and down its own link for ever. Two kinds:
  - the two numbers on a link OPPOSITE (+u one way, -u the other): a steady flow along the link. Zero sum at
    every point means what flows in flows out: flows round closed rings of links. With theta = 0 nothing
    changes at all.
  - the two numbers on a link EQUAL: zero sum at every point needs the links' signs to alternate round a ring
    of an even number of links; the whole pattern flips sign every tick.
Positions are read from the wiring below, not named from a count.

EXPECTATIONS (written before computing; face web, 12^3 block wrapped round, 864 points):
  L1. A flow round the smallest ring, a triangle of three face steps (1,1,0), (-1,0,1), (0,-1,-1): +1 on the
      three numbers going round one way, -1 on the three going the other way, nothing elsewhere; theta = 0.
      After each of 50 ticks every number on the web is what it was at the start (to 1e-15), and the arrivals
      at every point sum to zero (to 1e-15).
  L2. The same with a back-turn of 0.3 at every point: the pattern keeps its place and only turns, every
      number being the starting one times exp(i 0.3 t) after t ticks (to 1e-13 over 50 ticks).
  L3. The other kind on a square of four face steps (1,1,0), (1,-1,0), (-1,-1,0), (-1,1,0): both numbers of a
      link +1, -1, +1, -1 round the square; theta = 0: after t ticks every number is (-1)^t times its start
      (to 1e-15).
  L4. A flow round the triangle on a web whose links take 1 to 5 sub-ticks at random, every place of each of
      its three links filled alike: unchanged after 300 sub-ticks (to 1e-15), and nothing arrives anywhere
      else (the pattern sends nothing out).
  L5. The triangle's three points are of one color and each pair is joined by a face step (read from the
      positions): the ring lies in one plane across a cube's long diagonal (1, -1, 1 direction for this one).

OUTCOME (one run, under a second; out/network_still_patterns_look_2026-12-23.txt). All five held: L1 no number
changes at all and nothing arrives at any point in sum; L2 to 2.2e-15; L3 exact; L4 exact on links of 1, 1 and 2
sub-ticks, nothing off the ring; L5 points (6,6,6), (7,7,6), (6,7,7), one color, across (1,-1,1).

A SECOND RUN (mode 'box'), EXPECTATIONS written before it: the same on the box web (24 steps (1,1,2)), where
her matter twist lives "in thirds".
  L6. A flow round the triangle of three box steps (1,1,2), (1,-2,-1), (-2,1,-1) (they sum to nothing), on a
      12^3 block, theta = 0: unchanged over 50 ticks (1e-15); nothing arrives in sum at any point.
  L7. Read from the positions: the three points are of one color; the three steps are turned into one
      another by a third of a turn about the cube's long diagonal (1,1,-1) (the turn that sends (x,y,z) to
      (y,-z,-x)); the ring lies in the plane across that diagonal; no ring on the box web is shorter (no two
      box steps sum to nothing unless opposite).
  L8. For comparison, the face web's triangle (1,1,0), (-1,0,1), (0,-1,-1): also a third of a turn apart,
      about (1,-1,1) (the turn that sends (x,y,z) to (-z,x,-y)).

OUTCOME, run 'box' (out/network_still_patterns_look_2026-12-23_box.txt): L6 HELD (no number changes). L7 HELD:
points (6,6,6), (7,7,8), (8,5,7), one color; each step is the one before turned a third of a turn about
(1,1,-1); the ring lies across that diagonal; no shorter ring. L8 FAILED as written, through my slip: the
turn I wrote, (x,y,z) to (-z,x,-y), does not leave (1,-1,1) in place. The axis was right, the turn wrong.
RUN 'box' AGAIN, L8b written before it: the turn that sends (x,y,z) to (-y,-z,x) is a third of a turn about
(1,-1,1) and takes each of the face triangle's steps to the next.
OUTCOME, second run (..._box_run2.txt): L6, L7 as before; L8b HELD.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_still_patterns_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def main():
    start = time.time()
    say("A look, 23 December 2026: what the patterns that do not travel are (face web)")
    say()
    H, opp = steps("face")
    web = Web(12, H, opp)
    d, P = web.d, web.P
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    hid = {tuple(h): i for i, h in enumerate(H)}

    def ring(start_pt, ring_steps):
        """The directed links round a ring: (point, step index) going round, and the same links backward."""
        fwd, back, pts = [], [], [np.array(start_pt)]
        for st in ring_steps:
            p = pts[-1]
            fwd.append((index[tuple(p % 12)], hid[tuple(st)]))
            q = p + np.array(st)
            back.append((index[tuple(q % 12)], hid[tuple(-np.array(st))]))
            pts.append(q)
        assert (pts[-1] == pts[0]).all()
        return fwd, back, pts[:-1]

    def put(web, fwd, back, sf, sb):
        web.cells[:] = 0
        for (p, h), a in zip(fwd, sf):
            i0 = web.start[p * d + h]
            web.cells[i0: i0 + web.flat[p * d + h]] = a
        for (p, h), a in zip(back, sb):
            i0 = web.start[p * d + h]
            web.cells[i0: i0 + web.flat[p * d + h]] = a

    tri = [(1, 1, 0), (-1, 0, 1), (0, -1, -1)]
    sq = [(1, 1, 0), (1, -1, 0), (-1, -1, 0), (-1, 1, 0)]
    fwd, back, pts = ring((6, 6, 6), tri)

    def run(web, th, T, expect):
        al, be = np.full(P, np.cos(th) * 2 / d), np.full(P, np.exp(1j * th))
        c0 = web.cells.copy()
        worst, worst_s = 0.0, 0.0
        for t in range(T):
            idx = web.start + (t % web.flat)
            arriving = web.cells[idx][web.src]
            worst_s = max(worst_s, np.abs(arriving.sum(axis=1)).max())
            web.step(t, al, be)
            if expect is not None:
                worst = max(worst, np.abs(web.cells - c0 * expect(t + 1)).max())
        return worst, worst_s, c0

    # ---- L1
    web.set_delays(np.ones((P, d), int))
    put(web, fwd, back, [1, 1, 1], [-1, -1, -1])
    w1, s1, _ = run(web, 0.0, 50, lambda t: 1.0)
    say("L1. A flow round a triangle, theta 0, 50 ticks: largest change of any number %.1e; largest sum arriving at a point %.1e"
        % (w1, s1))
    ok1 = w1 < 1e-15 and s1 < 1e-15
    say("L1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- L2
    put(web, fwd, back, [1, 1, 1], [-1, -1, -1])
    w2, s2, _ = run(web, 0.3, 50, lambda t: np.exp(1j * 0.3 * t))
    say("L2. The same with a back-turn of 0.3: against the start times exp(i 0.3 t): %.1e; sum arriving %.1e" % (w2, s2))
    ok2 = w2 < 1e-13 and s2 < 1e-13
    say("L2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- L3
    f4, b4, _ = ring((6, 6, 6), sq)
    put(web, f4, b4, [1, -1, 1, -1], [1, -1, 1, -1])
    w3, s3, _ = run(web, 0.0, 50, lambda t: (-1.0) ** t)
    say("L3. Both numbers of a link alike, signs alternating round a square: against (-1)^t times the start: %.1e; sum arriving %.1e"
        % (w3, s3))
    ok3 = w3 < 1e-15 and s3 < 1e-15
    say("L3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- L4
    rng = np.random.default_rng(11)
    delay = np.zeros((P, d), int)
    for p in range(P):
        for h in range(d):
            if delay[p, h] == 0:
                delay[p, h] = delay[web.dest[p, h], opp[h]] = rng.integers(1, 6)
    web.set_delays(delay)
    put(web, fwd, back, [1, 1, 1], [-1, -1, -1])
    on_ring = np.zeros(web.cells.size, bool)
    for (p, h) in fwd + back:
        i0 = web.start[p * d + h]
        on_ring[i0: i0 + web.flat[p * d + h]] = True
    w4, s4, c0 = run(web, 0.0, 300, None)
    change = np.abs(web.cells - c0).max()
    outside = np.abs(web.cells[~on_ring]).max()
    say("L4. The triangle on links of %s sub-ticks: after 300 sub-ticks largest change %.1e; largest number off the ring %.1e"
        % ([int(delay[p, h]) for (p, h) in fwd], change, outside))
    ok4 = change < 1e-15 and outside < 1e-15
    say("L4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- L5
    say("L5. The triangle's points, read from the wiring: %s" % [tuple(int(v) for v in p) for p in pts])
    colors = [int(sum(p)) % 2 for p in pts]
    seps = [tuple(int(v) for v in (pts[(i + 1) % 3] - pts[i])) for i in range(3)]
    normal = np.cross(np.array(seps[0]), np.array(seps[1]))
    say("    coordinate sums even (one color): %s; the three separations %s; across the direction %s"
        % ([c == 0 for c in colors], seps, tuple(int(v) for v in normal)))
    ok5 = colors == [0, 0, 0] and all(sorted(abs(v) for v in s) == [0, 1, 1] for s in seps) \
        and sorted(abs(int(v)) for v in normal) == [1, 1, 1]
    say("L5 %s" % ("HELD" if ok5 else "FAILED"))
    say()
    say("seconds: %.1f" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def box():
    say("A look, 23 December 2026, run 'box': the smallest still pattern on the box web")
    say()
    H, opp = steps("box")
    web = Web(12, H, opp)
    d, P = web.d, web.P
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    hid = {tuple(h): i for i, h in enumerate(H)}
    tri = [np.array(v) for v in ((1, 1, 2), (1, -2, -1), (-2, 1, -1))]
    assert (sum(tri) == 0).all()
    web.set_delays(np.ones((P, d), int))
    pts = [np.array((6, 6, 6))]
    for st in tri:
        p = pts[-1]
        q = p + st
        web.cells[web.start[index[tuple(p % 12)] * d + hid[tuple(st)]]] = 1
        web.cells[web.start[index[tuple(q % 12)] * d + hid[tuple(-st)]]] = -1
        pts.append(q)
    pts = pts[:-1]
    c0 = web.cells.copy()
    al, be = np.full(P, 2.0 / d), np.ones(P, complex)
    worst, worst_s = 0.0, 0.0
    for t in range(50):
        arriving = web.cells[web.start][web.src]
        worst_s = max(worst_s, np.abs(arriving.sum(axis=1)).max())
        web.step(t, al, be)
        worst = max(worst, np.abs(web.cells - c0).max())
    say("L6. A flow round three box steps, 50 ticks: largest change %.1e; largest sum arriving at a point %.1e" % (worst, worst_s))
    ok6 = worst < 1e-15 and worst_s < 1e-15
    say("L6 %s" % ("HELD" if ok6 else "FAILED"))
    say()
    R = np.array([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])           # (x, y, z) -> (y, -z, -x)
    axis = np.array([1, 1, -1])
    turned = [(R @ tri[i] == tri[(i + 1) % 3]).all() for i in range(3)]
    third = (np.linalg.matrix_power(R, 3) == np.eye(3)).all() and (R @ axis == axis).all() and round(np.linalg.det(R)) == 1
    in_plane = [int(st @ axis) for st in tri]
    short = any((H[i] + H[j] == 0).all() for i in range(d) for j in range(d) if j != opp[i])
    say("L7. Points %s; sums even %s" % ([tuple(int(v) for v in p) for p in pts], [int(sum(p)) % 2 == 0 for p in pts]))
    say("    each step turned into the next by (x,y,z) -> (y,-z,-x): %s; that turn is a third of a turn about (1,1,-1): %s" % (turned, bool(third)))
    say("    the steps' parts along (1,1,-1): %s; two box steps summing to nothing without being opposite: %s" % (in_plane, short))
    ok7 = all(turned) and third and in_plane == [0, 0, 0] and not short and all(int(sum(p)) % 2 == 0 for p in pts)
    say("L7 %s" % ("HELD" if ok7 else "FAILED"))
    say()
    R2 = np.array([[0, -1, 0], [0, 0, -1], [1, 0, 0]])          # (x, y, z) -> (-y, -z, x)
    ftri = [np.array(v) for v in ((1, 1, 0), (-1, 0, 1), (0, -1, -1))]
    ax2 = np.array([1, -1, 1])
    turned2 = [(R2 @ ftri[i] == ftri[(i + 1) % 3]).all() for i in range(3)]
    third2 = (np.linalg.matrix_power(R2, 3) == np.eye(3)).all() and (R2 @ ax2 == ax2).all() and round(np.linalg.det(R2)) == 1
    say("L8b. The face triangle: each step turned into the next by (x,y,z) -> (-y,-z,x): %s; a third of a turn about (1,-1,1): %s" % (turned2, bool(third2)))
    ok8 = all(turned2) and bool(third2)
    say("L8b %s" % ("HELD" if ok8 else "FAILED"))
    out = Path(str(BASE) + "_box.txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_box_run%d.txt" % kk)
        kk += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "box":
        box()
    else:
        main()
