"""A look, 23 December 2026: when like-colored corners draw together, which links could get longer?

Hers, the same day (notebook): "which could get longer? the ones further away from the center of mass?"

What is looked at, by coordinates and sums only (no rule is run). "Flat fit" below means: the points sit in
ordinary space and every length is the plain distance between them. Her web is not bound to that; the look asks
what a flat fit allows, so that it is known what has to come from somewhere else.

EXPECTATIONS (written before computing):
  W1. Inside one cube, flat fit. Draw the four black corners toward the center by a share and the four white
      ones by the same share: all 28 corner-to-corner lengths (12 edges, 12 face diagonals, 4 body diagonals)
      shorten by that share; nothing in the cube gets longer. By hand, for shares s (black) and t (white) of a
      cube of edge 2: edge^2 = 3 s^2 + 3 t^2 - 2 s t, body diagonal = sqrt(3) (s + t), face diagonal = 2 sqrt(2)
      times its own color's share. So an edge can only lengthen if one color moves OUT while the other moves in.
  W2. A twist instead (top face turned over the bottom by an angle, heights kept, cube of edge 1): the four
      upright edges lengthen to sqrt(1 + 2 sin^2(angle / 2)); the top's and bottom's diagonals do not change; on
      the side faces, of each color's four diagonals two shorten and two lengthen. At a quarter turn the two
      shortened ones of each color are 1 long (one corner straight above the other) and the two lengthened
      ones sqrt(3).
  W3. Outside, flat fit, three directions: a small ball at the middle shrinks and the web far away stays put,
      so the web in between moves in to fill the gap (each point moves toward the middle by A / r^2). Then the
      links pointing along the way out get LONGER by 2 A / r^3 of themselves, the links running round get
      SHORTER by A / r^3, and the three shares at a place sum to zero. The stretch falls eightfold for each
      doubling of the distance (as 1 / r^3).
  W4. Light passing by that web (time by length; a straight row of links at distance b from the middle): the
      longer and shorter links cancel; the net lateness over a long row is under 1 % of the sum of the
      separate changes, and falls toward zero as the row grows.
  W5. For comparison, every link longer by c / r of itself (the shape a measured mass needs: the clock's share
      falls as 1 over the distance): light passing at distance b is late by a sum that keeps growing with the
      row (as the logarithm), and a ray at b = 10 is later than one at b = 20 by 2 c ln 2 (within 1 %). The
      fall this gives a mover goes as c / r^2.

OUTCOME (one run, under a second; out/which_links_longer_look_2026-12-23.txt):
  W1 HELD: both colors in by 1 %: all 28 lengths shorter by 1 %, none longer. Black in by 1 %, white still:
  22 shorter, none longer. Black in by 1 %, white OUT by 1 %: edges longer by 0.010 %, body diagonals
  unchanged, white face diagonals longer by 1 %.
  W2 HELD: upright edges 1.00757, 1.13705, 1.41421 at 10, 45, 90 degrees; side diagonals two shorter and two
  longer for each color; 1 and sqrt(3) at the quarter turn.
  W3 HELD: out-links longer by 2.010e-3, 2.503e-4, 3.126e-5 at distance 10, 20, 40; round-links shorter by
  half that; the three sum to zero to first order.
  W4 FAILED as written in one case of four: at b = 20 with the short row (L = 200) the net is 1.3 % of the
  sum of the separate changes; I had written under 1 %. The row was too short for that distance: the net
  is what the two ends of the row have moved, about 2 A / L^2 (5e-5 at L = 200, as found). With the row
  of 2000 it is 0.03 % and 0.009 %. The part 'falls toward zero as the row grows' held.
  W5 HELD: late by 0.011983, 0.016588, 0.021193 as the row grows tenfold twice (b = 10); the difference
  between b = 10 and b = 20 is 0.001386 = 2 c ln 2 at every length.
"""
import itertools
import time
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent / "out" / "which_links_longer_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def main():
    start = time.time()
    say("A look, 23 December 2026: when like-colored corners draw together, which links could get longer?")
    say()

    # ---- W1
    corners = np.array(list(itertools.product((-1, 1), repeat=3)), float)
    black = np.array([np.prod(c) > 0 for c in corners])       # (1,1,1) and the three with two minus signs

    def kinds(P):
        out = {"edge": [], "face": [], "body": []}
        for i, j in itertools.combinations(range(8), 2):
            d0 = np.linalg.norm(corners[i] - corners[j])
            kind = {4.0: "edge", 8.0: "face", 12.0: "body"}[round(d0 ** 2, 6)]
            out[kind].append(np.linalg.norm(P[i] - P[j]) / d0)
        return out

    say("W1. One cube, flat fit: black corners at share s of their distance from the center, white at share t")
    ok1 = True
    for s, t in ((0.99, 0.99), (0.99, 1.0), (0.99, 1.01)):
        P = corners * np.where(black, s, t)[:, None]
        k = kinds(P)
        e_hand = np.sqrt(3 * s * s + 3 * t * t - 2 * s * t) / 2
        b_hand = (s + t) / 2
        say("    s %.2f, t %.2f: edges x %.5f (by hand %.5f); body diagonals x %.5f (by hand %.5f); face diagonals x %.2f and %.2f;"
            " of 28 lengths %d shorter, %d longer"
            % (s, t, k["edge"][0], e_hand, k["body"][0], b_hand, min(k["face"]), max(k["face"]),
               sum(v < 1 - 1e-12 for vs in k.values() for v in vs), sum(v > 1 + 1e-12 for vs in k.values() for v in vs)))
        ok1 &= abs(k["edge"][0] - e_hand) < 1e-12 and abs(k["body"][0] - b_hand) < 1e-12
        ok1 &= np.ptp(k["edge"]) < 1e-12 and np.ptp(k["body"]) < 1e-12
        if (s, t) == (0.99, 0.99):
            ok1 &= all(abs(v - 0.99) < 1e-12 for vs in k.values() for v in vs)
    say("W1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- W2
    say("W2. A twist: the top face turned over the bottom, heights kept, cube of edge 1")
    c01 = np.array(list(itertools.product((0, 1), repeat=3)), float)
    blk = (c01.sum(axis=1) % 2 == 0)
    ok2 = True
    for deg in (10, 45, 90):
        a = np.radians(deg)
        P = c01.copy()
        top = P[:, 2] == 1
        xy = P[top, :2] - 0.5
        P[top, :2] = 0.5 + np.stack([xy[:, 0] * np.cos(a) - xy[:, 1] * np.sin(a),
                                     xy[:, 0] * np.sin(a) + xy[:, 1] * np.cos(a)], axis=1)
        up, side, flat = [], {True: [], False: []}, []
        for i, j in itertools.combinations(range(8), 2):
            d0 = np.linalg.norm(c01[i] - c01[j])
            d = np.linalg.norm(P[i] - P[j])
            if abs(d0 - 1) < 1e-9 and c01[i, 2] != c01[j, 2]:
                up.append(d)
            if abs(d0 ** 2 - 2) < 1e-9:
                if c01[i, 2] == c01[j, 2]:
                    flat.append(d)
                else:
                    side[bool(blk[i])].append(d)
        hand = np.sqrt(1 + 2 * np.sin(a / 2) ** 2)
        say("    %2d degrees: upright edges %.5f (by hand %.5f); top and bottom diagonals %.5f; side diagonals, black %s, white %s"
            % (deg, up[0], hand, flat[0], " ".join("%.4f" % v for v in sorted(side[True])),
               " ".join("%.4f" % v for v in sorted(side[False]))))
        ok2 &= np.allclose(up, hand) and np.allclose(flat, np.sqrt(2))
        for col in (True, False):
            v = np.array(sorted(side[col]))
            ok2 &= len(v) == 4 and (v[:2] < np.sqrt(2)).all() and (v[2:] > np.sqrt(2)).all()
            if deg == 90:
                ok2 &= np.allclose(v, [1, 1, np.sqrt(3), np.sqrt(3)])
    say("W2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- W3
    A = 1.0

    def moved(p):
        p = np.asarray(p, float)
        r = np.linalg.norm(p, axis=-1, keepdims=True)
        return p - A * p / r ** 3

    say("W3. Fill the gap, flat fit: every point moves toward the middle by A / r^2 (A = 1, links of 1)")
    ok3 = True
    prev = None
    for r in (10, 20, 40):
        out_share = np.linalg.norm(moved([r + 0.5, 0, 0]) - moved([r - 0.5, 0, 0])) - 1
        round_share = np.linalg.norm(moved([r, 0.5, 0]) - moved([r, -0.5, 0])) - 1
        say("    distance %2d: link along the way out longer by %+.3e (2A/r^3 = %.3e); link running round %+.3e (-A/r^3 = %.3e);"
            " out + round + round = %+.1e" % (r, out_share, 2 * A / r ** 3, round_share, -A / r ** 3,
                                              out_share + 2 * round_share))
        ok3 &= abs(out_share / (2 * A / r ** 3) - 1) < 0.02 and abs(round_share / (-A / r ** 3) - 1) < 0.02
        ok3 &= abs(out_share + 2 * round_share) < 0.02 * abs(out_share)
        if prev is not None:
            ok3 &= abs(prev / out_share - 8) < 0.2
        prev = out_share
    say("W3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- W4
    say("W4. Light passing that web: a straight row of links at distance b, from -L to L; lateness = sum of the changes")
    ok4 = True
    for b in (10, 20):
        for L in (200, 2000):
            xs = np.arange(-L, L + 1, dtype=float)
            P = moved(np.stack([xs, np.full_like(xs, b), np.zeros_like(xs)], axis=1))
            ch = np.linalg.norm(np.diff(P, axis=0), axis=1) - 1
            say("    b %2d, L %4d: net lateness %+.3e; sum of the separate changes %.3e; net over that %.1e"
                % (b, L, ch.sum(), np.abs(ch).sum(), abs(ch.sum()) / np.abs(ch).sum()))
            ok4 &= abs(ch.sum()) < 0.01 * np.abs(ch).sum()
    say("W4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- W5
    c = 1e-3
    say("W5. For comparison: every link longer by c / r of itself (c = %.0e)" % c)
    late = {}
    for L in (2000, 20000, 200000):
        for b in (10, 20):
            xs = np.arange(-L, L, dtype=float) + 0.5
            late[b, L] = (c / np.sqrt(xs ** 2 + b ** 2)).sum()
        say("    L %6d: late by %.6f at b = 10, %.6f at b = 20; difference %.6f (2 c ln 2 = %.6f)"
            % (L, late[10, L], late[20, L], late[10, L] - late[20, L], 2 * c * np.log(2)))
    ok5 = late[10, 200000] > late[10, 20000] > late[10, 2000]
    ok5 &= abs((late[10, 200000] - late[20, 200000]) / (2 * c * np.log(2)) - 1) < 0.01
    say("    the lateness keeps growing with the row: %s" % ("yes" if late[10, 200000] > late[10, 2000] else "no"))
    say("W5 %s" % ("HELD" if ok5 else "FAILED"))
    say()
    say("seconds: %.1f" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    k = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % k)
        k += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
