"""Three stretches of one hand, equally spaced: a sandbox look (30 December 2026, UTC; ours; nothing
registered).

WHY. Her words of 30 December (notebook), on the second drawing: "I think it stretches across multiple
cubes, with each cube holding a curl or less of proton. Still I don't think the c drawing has the 3 same
twists spread apart are they 3 same direction? Should be twists equidistant".

WHAT THIS DOES. Exact counting on the lattice of sandbox/tape_rings_look.py. No weight, no ruler, nothing
measured, no close approaches and no sizes. The largest ring built has 36 tight turns (six coils); nothing
at 7 coils or more is touched.

  A  How much spiral one cube holds: steps and cubes for one turn of a stretch of coil, and how far the
     spiral strays from its line.
  B  The hands of the stretches in the rings drawn so far (four folds; five corners).
  C  Six folds with six equal stretches of alternating hand: which close as tape, and whether the three
     stretches of one hand sit a third of the way round from each other.
  D  Every ring of six folds with up to 36 tight turns (six coils): its stretches, and whether three
     stretches of one hand sit equally spaced, in space or along the tape.
  E  Every ring with an exact one-third-turn symmetry about a corner line (the ring is one piece laid down
     three times, each a third of a turn on from the last), the piece having one to four corners of any kind.

CHECKS WRITTEN BEFORE THE FIRST RUN:
  H1  One turn of a stretch of coil is three steps and crosses four cubes corner to corner, so a cube holds
      a quarter of a turn; the spiral stays within half a cube's edge of its line.
  H2  The ring of four folds and the five-cornered rings have at most two stretches of coil of one hand.
      (Run 1 read the five-cornered rings with 10 tight turns only; run 2 reads 4, 10 and 16.)
  H3  At least one ring of six folds with six equal stretches of alternating hand closes as tape with one to
      four tight turns on a stretch, and in it the middles of the three stretches of one hand are the
      corners of an equal-sided triangle.

RUN 1 (kept, sandbox/out/same_hand_stretches_look_run1.txt): H1 and H2 held; H3 FAILED as written (no such
ring for one to four tight turns on a stretch). RUN 2 (kept): H2 FAILED as written once the five-cornered
rings with 16 tight turns were read (two of their three patterns have three stretches of one hand); H3
failed again; H4 held. Run 3 adds one line to part B (whether those three are equally spaced) and changes
nothing else. Run 4 reads every ring of four folds up to 36 tight turns in part B (runs 1 to 3 read 4, 8
and 16 only) and changes nothing else. Part D in run 1 stopped at 12 tight turns and listed
nothing: a mistake of ours in the cap, since the record already says the smallest ring of six folds has 18
(tape_rings_look, check E3e). Run 2 lifts part D to 36 and adds part E. Part D's result was seen on a probe
before run 2, so nothing in D is a check written first.

CHECK WRITTEN BEFORE PART E FIRST RAN:
  H4  At least one ring with an exact one-third-turn symmetry about a corner line closes as tape and holds
      coil, its piece having two, three or four corners.

Usage: python sandbox/same_hand_stretches_look.py
"""
from __future__ import annotations

import collections
import itertools
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shape_numbers_look as S  # noqa: E402
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


def fold_chains(v0, k, cap, pattern=None):
    """k segments from step v0, each a stretch of tight turns of one hand and then a fold (folds only).

    With pattern (signed tight turns for each segment) only that pattern is walked.
    Yields (end point, next step, net tight, segments, tight turns used).
    """
    half = cap // 2

    def go(d, v, s_t, par, pos, neg, left):
        if left == 0:
            yield d, v, s_t, par, pos + neg
            return
        if pattern is None:
            choices = [(a, h) for a in range(cap - pos - neg + 1) for h in ((1,) if a == 0 else (1, -1))]
        else:
            want = pattern[len(par)]
            choices = [(abs(want), 1 if want >= 0 else -1)]
        for a, h in choices:
            if (h > 0 and pos + a > half) or (h < 0 and neg + a > half):
                continue
            if a:
                r = R._TIGHT[(v, h)]
                d1 = R.add(d, R._disp(r, v, a))
                v1 = R._P[r][a % 3][v]
            else:
                d1, v1 = d, v
            e = R.add(d1, v1)
            for b, kd, _hb in R._BEND[v1]:
                if kd != "f":
                    continue
                yield from go(e, R.T[b][v1], s_t + h * a, par + ((a * h, b, kd),),
                              pos + (a if h > 0 else 0), neg + (a if h < 0 else 0), left - 1)

    yield from go((0, 0, 0), v0, 0, (), 0, 0, k)


def canon(pattern):
    n = len(pattern)
    rot = [pattern[i:] + pattern[:i] for i in range(n)]
    rot += [tuple(-a for a in r) for r in rot] + [r[::-1] for r in rot] + [tuple(-a for a in r[::-1]) for r in rot]
    return min(rot)


def six_fold_equal(a):
    """Rings of six folds with stretches (a, -a, a, -a, a, -a) that close as tape; as Ring objects."""
    u = (2, 1, 1)
    out = []
    pat = (a, -a, a, -a, a, -a)
    for d, v, s_t, par, used in fold_chains(u, 6, 6 * a, pattern=pat):
        if d == (0, 0, 0) and v == u and s_t == 0:
            steps = R._expand(u, [(x, b) for x, b, _ in par])
            if R._simple(steps):
                out.append(S.Ring(par, steps))
    return out


def stretch_middle(ring, si):
    st = ring.stretches[si]
    n = ring.n
    pts = [ring.pts[i % n] for i in st] + [ring.pts[(st[-1] + 1) % n]]
    return tuple(sum(Fraction(p[k]).limit_denominator(10 ** 6) for p in pts) / len(pts) for k in range(3))


def d2(p, q):
    return sum((p[k] - q[k]) ** 2 for k in range(3))


def same_hand_trios(ring, sig):
    """Each three stretches of coil of one hand: (trio, squared sides in space, gaps along the tape)."""
    n = ring.n
    coil = [i for i, x in enumerate(sig) if x != 0]
    out = []
    for trio in itertools.combinations(coil, 3):
        if len({sig[i] > 0 for i in trio}) != 1:
            continue
        m = [stretch_middle(ring, i) for i in trio]
        sides = sorted(d2(m[i], m[j]) for i, j in itertools.combinations(range(3), 2))
        mid = [Fraction(ring.stretches[i][0] + ring.stretches[i][-1] + 1, 2) for i in trio]
        gaps = sorted([(mid[1] - mid[0]) % n, (mid[2] - mid[1]) % n, (mid[0] - mid[2]) % n])
        out.append((trio, sides, gaps))
    return out


def part_a():
    print("A. How much spiral one cube holds")
    v = (2, 1, 1)
    r = R._TIGHT[(v, 1)]
    seq = [v, R._P[r][1][v], R._P[r][2][v]]
    moved = tuple(sum(s[i] for s in seq) for i in range(3))
    # distance of the path's corners from the line through the spiral's middle
    pts = [(0, 0, 0)]
    for s in seq * 2:
        pts.append(R.add(pts[-1], s))
    line = (1 / math.sqrt(3),) * 3
    perp = []
    for p in pts:
        along = sum(p[i] * line[i] for i in range(3))
        perp.append(tuple(p[i] - along * line[i] for i in range(3)))
    cx = tuple(sum(q[i] for q in perp[:3]) / 3 for i in range(3))
    radius = max(math.sqrt(sum((q[i] - cx[i]) ** 2 for i in range(3))) for q in perp)
    cubes = moved[0]
    print(f"   three steps of one hand move the tape {moved}: {cubes} cubes corner to corner for one turn,")
    print(f"   so the tape advances one cube along its line for each {Fraction(1, cubes)} of a turn (its advance, not what a cube holds),")
    print(f"   and six tight steps (a coil as counted) advance {2 * cubes} cubes;")
    print(f"   the spiral's corners stay {radius:.4f} of a cube's edge from its line")
    check("H1", moved == (4, 4, 4) and radius < 0.5, f"one turn in 3 steps and {cubes} cubes; radius {radius:.3f}")
    print()


def fold_rings(k1, k2, cap):
    """Every ring of k1 + k2 folds closing as tape with at most cap tight turns.

    Returns {tight turns: {(stretches up to turning, start and mirror; shape key): (segments, steps)}}.
    """
    u = (2, 1, 1)
    second = collections.defaultdict(list)
    for w in R.V:
        for d, v, s_t, par, used in fold_chains(w, k2, cap):
            if v == u:
                second[(w, d, s_t)].append((par, used))
    rings = collections.defaultdict(dict)
    for d, v, s_t, par, used in fold_chains(u, k1, cap):
        for par2, used2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t), ()):
            if used + used2 > cap:
                continue
            full = par + par2
            steps = R._expand(u, [(x, b) for x, b, _ in full])
            if R._simple(steps):
                ring = S.Ring(full, steps)
                rings[used + used2].setdefault((canon(tuple(x for x, _b, _k in full)), ring.key()), (full, steps))
    return rings


def part_b():
    print("B. The hands of the stretches in the rings drawn so far")
    worst = 0
    four = fold_rings(2, 2, 36)
    for tight in sorted(four):
        for pat in sorted({p for p, _key in four[tight]}):
            plus, minus = sum(1 for x in pat if x > 0), sum(1 for x in pat if x < 0)
            worst = max(worst, plus, minus)
            print(f"   four folds, {tight:2d} tight turns: stretches {pat}: {plus} of one hand, {minus} of the other")
    worst_four = worst
    seen = collections.defaultdict(dict)
    for full, steps in S.five_corner_rings(16):
        ring = S.Ring(full, steps)
        seen[ring.tight].setdefault(ring.key(), tuple(x for x, _b, _k in full))
    for tight in sorted(seen):
        for pat in sorted({canon(p) for p in seen[tight].values()}):
            plus, minus = sum(1 for x in pat if x > 0), sum(1 for x in pat if x < 0)
            worst = max(worst, plus, minus)
            print(f"   five corners, {tight:2d} tight turns: stretches {pat}: {plus} of one hand, {minus} of the other")
    n_three = n_equal = 0
    for full, steps in S.five_corner_rings(16):
        ring = S.Ring(full, steps)
        trios = same_hand_trios(ring, [x for x, _b, _k in full])
        n_three += bool(trios)
        n_equal += any(s[0] == s[2] or g[0] == g[2] for _t, s, g in trios)
    print(f"   five corners, every ring found (all turnings and starts): {n_three} with three stretches of coil of one hand;"
          f" of those, equally spaced in space or along the tape: {n_equal}")
    check("H2", worst <= 2, f"four folds (every ring to 36 tight turns): at most {worst_four} stretches of coil of one "
          f"hand; five corners (to 16): at most {worst}")
    print()


def part_c():
    print("C. Six folds, six equal stretches of alternating hand")
    found = {}
    for a in (1, 2, 3, 4):
        rings = six_fold_equal(a)
        shapes = {}
        for ring in rings:
            shapes.setdefault(ring.key(), ring)
        found[a] = list(shapes.values())
        print(f"   {a} tight turns on a stretch ({6 * a} in all, {a} coil{'s' if a > 1 else ''}): {len(shapes)} shape(s)")
    ok_any, ok_tri = False, True
    for a, rings in found.items():
        for ring in rings:
            ok_any = True
            for hand_set in ((0, 2, 4), (1, 3, 5)):
                m = [stretch_middle(ring, si) for si in hand_set]
                sides = sorted(d2(m[i], m[j]) for i, j in itertools.combinations(range(3), 2))
                equal = sides[0] == sides[2]
                ok_tri &= equal
                print(f"     a={a}: stretches {hand_set}: squared distances between middles "
                      f"{[str(s) for s in sides]} {'equal' if equal else 'NOT equal'}")
    check("H3", ok_any and ok_tri, "such rings exist and their same-hand stretches make equal-sided triangles"
          if ok_any else "no ring of six folds with six equal stretches of alternating hand closes at these sizes")
    print()
    return found


def part_d(cap=36):
    print(f"D. Every ring of six folds with up to {cap} tight turns")
    rings = fold_rings(3, 3, cap)
    best = None
    for tight in sorted(rings):
        n_three = n_space = n_tape = 0
        for (pat, _key), (full, steps) in sorted(rings[tight].items(), key=lambda kv: kv[0][0]):
            ring = S.Ring(full, steps)
            sig = [x for x, _b, _k in full]
            trios = same_hand_trios(ring, sig)
            n_three += bool(trios)
            n_space += any(s[0] == s[2] for _t, s, _g in trios)
            for trio, sides, gaps in trios:
                if gaps[0] == gaps[2]:
                    n_tape += 1
                    best = (full, steps, trio)
                    print(f"      {tight} tight turns, stretches {sig}: the three at {trio} (sizes {[sig[i] for i in trio]}) "
                          f"are equally spaced along the tape ({gaps[0]} steps apart of {ring.n}); "
                          f"in space their middles are {', '.join(f'{math.sqrt(s):.2f}' for s in sides)} apart")
        print(f"   {tight:2d} tight turns: {len(rings[tight])} rings; with three stretches of coil of one hand: {n_three}; "
              f"of those, at the corners of an equal-sided triangle: {n_space}; equally spaced along the tape: {n_tape}")
    print()
    return best


def _rot(r, x):
    """The one-third turn T[r] applied to any whole-number vector."""
    s = R.AX[r]
    y = R._flip(x, s)
    y = R._cyc(y) if R.SENSE[r] > 0 else R._cyc2(y)
    return R._flip(y, s)


def threefold_rings():
    """Every ring that is one piece laid down three times, a third of a turn on each time, closing as tape.

    Returns (number of pieces that close in space, {shape key: (corners in the piece, tight turns in the
    piece, stretches, kinds of corner, segments of the whole ring, steps, Ring, index of the turn)}).
    """
    u = (2, 1, 1)
    assert all(_rot(r, v) == R.T[r][v] for r in range(8) for v in R.V)
    found = {}
    tried = 0
    for k, cap in ((1, 12), (2, 12), (3, 12), (4, 8)):
        for d, v, s_t, s_l, nf, par, used in S._chains(u, k, cap):
            if s_t or s_l:
                continue
            for r in range(8):
                if v != R.T[r][u]:
                    continue
                d1 = _rot(r, d)
                d2_ = _rot(r, d1)
                if R.add(R.add(d, d1), d2_) != (0, 0, 0):
                    continue
                tried += 1
                piece = R._expand(u, [(x, b) for x, b, _ in par])
                steps = piece + [R.T[r][s] for s in piece] + [R.T[r][R.T[r][s]] for s in piece]
                if not R._simple(steps):
                    continue
                full = par * 3
                ring = S.Ring(full, steps)
                sig = tuple(x for x, _b, _k in par)
                kinds = "".join(kd for _x, _b, kd in par)
                found.setdefault(ring.key(), (k, used, sig, kinds, full, steps, ring, r))
    return tried, found


def part_e():
    print("E. Rings with an exact one-third-turn symmetry about a corner line (one piece laid down three times)")
    tried, found = threefold_rings()
    print(f"   pieces that close in space after three layings: {tried}; distinct rings that visit no point twice: {len(found)}")
    with_coil = []
    for key, (k, used, sig, kinds, full, steps, ring, _r) in sorted(found.items(), key=lambda kv: (kv[1][0], kv[1][1], kv[1][2])):
        names = ", ".join({"f": "fold", "l": "wide bend"}[c] for c in kinds)
        line = (f"   piece of {k} corner(s) [{names}], stretches {sig}: ring of {3 * k} corners, "
                f"{3 * used} tight turns, {ring.n} steps")
        if used:
            trios = [t for t in same_hand_trios(ring, [x for x, _b, _k in full])
                     if t[1][0] == t[1][2] and t[2][0] == t[2][2]]
            sides = sorted({f"{math.sqrt(t[1][0]):.2f}" for t in trios})
            line += f"; three alike stretches at equal spacing, their middles {' or '.join(sides)} apart"
            with_coil.append((k, used, sig, kinds, full, steps))
        print(line)
    check("H4", any(k in (2, 3, 4) for k, *_ in with_coil),
          f"{len(with_coil)} ring(s) with the symmetry and coil" if with_coil else "no ring with the symmetry holds coil at these sizes")
    print()
    return with_coil


def main() -> None:
    print("Three stretches of one hand, equally spaced: a look (30 December 2026, UTC; ours; exact counting)")
    print()
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held.")


if __name__ == "__main__":
    main()
