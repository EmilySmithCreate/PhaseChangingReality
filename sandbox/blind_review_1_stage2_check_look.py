"""1 January 2027 (UTC): the first blind reviewer's second-stage answer, its new exact claims set against our code.

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

WHAT THIS IS. The fresh reviewer whose first answer is `docs/handoffs/REVIEW_REPORT_2027-01-01_blind_1.md`
was then given the second-stage archive (what the drafting session had concluded, with its code) and
answered again (`docs/handoffs/REVIEW_REPORT_2027-01-01_blind_1_stage_2.md`, as received). Its own count
program and that program's output were handed over the same day and are checked in
`sandbox/stage2_audit_check_look.py` (three of three held: every number of its output is ours to eight
steps). This file takes the exact claims of its written answer that are new, and the three places where it
says our text is wrong or too strong.

CHECKS, written before the run
  Q1  Its table of remainders for step 5 of our closing proof: with s read as a whole number t, t x t + 6
      divisible by the prime, its 36 remainders of -5+4s, -5-4s, 1+2s, 1-2s, 5+2s, 5-2s for (11; 4, 7),
      (5; 2, 3), (7; 1, 6) are right, and in each prime's rows only that prime's own pair of tops reads
      nothing, one of the pair in each row. And its remark on step 6: a tape left turned by half a turn can
      be made up by twists in q-ths exactly when q is even. (Could fail in a digit.)
  Q2  Its reason the rigid carry is one rotation: no rotation of the cube but "none" keeps the step
      (2,1,1), so for every two steps exactly one of the 24 rotations takes the first to the second.
      (Could fail.)
  Q3  Its table for the loop of two steps: up with anti-up, down with anti-down and up with anti-down
      close when both turn-backs are about one line of the lattice and not when each is about a line fixed
      in the tape; up with up, up with down and down with down the other way round. (Ours on paper since
      31 December; worked again with frames in floating point, to 1e-9. Could fail.)
  Q4  Its two shares: 26,548 of 171,632 is 15.47 % and 24,054 of 154,134 is 15.61 %. (Arithmetic.)
  Q5  Its reason no tight turn sits in a box 2 x 2 x 3: the two steps of every tight turn point into the
      same one of the eight cubes, and together they move 3, 3 and 2 along the three axes, so they need 3
      along two axes where the box has it along one. (Could fail.)
  Q6  Its rerun of our count of loops that are their own image through their middle point and visit no
      point twice: 1, 22, 500 and 11,276 at two, four, six and eight steps, all closing. (Ours on paper.)
  Q7  Its arithmetic on whole turns. On a closing loop the tight turns of the two hands are equal in
      number; cut every run of tight turns of one hand into whole turns (threes) and loose ones. Then
      three times (right-handed whole turns less left-handed) equals (left-handed loose less right-handed
      loose), on every closing ring through one whole turn at ten and eleven steps; with no loose tight
      turn the whole turns of the two hands are equal, so they are even in number. So three twisted whole
      turns ask for an odd number of untwisted ones: 134 fails, 133 and 135 pass; and the closing rings
      split as we had them, 24 and 2 at ten steps, 32 and 42 at eleven. (Could fail on the rings. OUR
      text under its rule R1 said "67 of each hand"; this check is against that sentence of ours.)
  Q8  Its family of triangles. The steps (2,1,1), (-1,-2,1), (-1,1,-2) add to nothing and each way on is
      a fold; with each step taken k times running, for k = 1 to 40, the run is a ring (no point twice),
      has three folds and 3k - 3 straight-ons, no two of its steps cross, and it closes as tape. And, OURS,
      the same for any ring: every closing ring of 3 to 6 steps from (2,1,1) with no two steps crossing,
      made two and three times the size by taking each step that many times, is a ring and closes.
      (Could fail.)
  Q9  Its three notes on `tape24`: the list of ways on it calls NEXT24 holds 23 for every step (straight
      back left out); `closes_as_tape` of the one step (2,1,1) alone says True although one step does not
      come back to its start; and the test takes no twists. (Could fail.)
  Q10 Its arithmetic: the coils a proton and a neutron ask for (134.301044..., 134.175146...); neutron
      less proton by the ladder 2.1660 MeV; 13 parts = 5.6316 MeV; its table of five gaps between spin 1
      and spin 0 with our weights (MeV, coils, squares apart); its one-number rule, heavier = root of
      (lighter squared + 0.550 GeV squared), with its five gaps and five errors; and its two counts of
      standard errors, 226.5 over 9.3 = 24.4 and 2.45 over the root of (0.46 squared + 0.10 squared) = 5.2.
      (Could fail in a digit.)
  Q11 Its three cases of a step turned by thirds of a turn round one corner line: three folds come back
      to the start; three wide bends move the path 2 root 3; three tight turns move it 4 root 3. (Ours on
      paper, `curl_round_pole_look`: 48, 96 and 48 cases.)
  Q12 Reproduce first: sorted by the cube's 48 symmetries, by where the ring starts and by which way it is
      run, the closing rings of 3 to N steps are 1, 12, 4, 173, 349 (and 6,648 at eight) shapes, as kept
      on 31 December. Then its point, with no guess of ours: it says a count by the cube's symmetries need
      not be a count by every turn and mirror of space. Sort the same rings by their distances alone (two
      rings are one shape when every pair of steps has the same dot product in both, from some start, run
      either way). Both counts are printed.
  Q13 What it says our seven scripts printed when it ran them is what our kept outputs hold: 196,674,
      26,154 and 11,408 for the box; 7,187 shapes and 9; and the tallies 10 of 10, 7 of 7, 4 of 5, 3 of 3,
      4 of 4, 1 of 1, 1 of 1. (Could fail.)

NOT A CHECK OF IT: A FIRST STEP ON ITS ADVICE (our own search; no weight goes in)
  It advises, as the next exact computation, the smallest ring that can hold three quarks' curls. With a
  quark's curl read as one whole turn of tight coil (her answer of 31 December, the wording ours), the
  part of that which needs no decision of hers is: the smallest ring that closes as tape and holds three
  whole turns of tight coil. By Q7 it needs at least twelve tight turns, and tight turns alone run on
  along a line, so at least two other turns: 14 steps or more.
  E0  Reproduce first. The search below builds rings from stretches of tight turns. At ten steps, with
      six or more tight turns, the closing rings it finds that hold a whole turn are the same shapes as
      those of the 26 found by the plain search through one whole turn. (Could fail: it tests the search.)
  E1  OUR GUESS: no closing ring of 14 or 15 steps holds three whole turns of tight coil; the smallest
      has 16, where two are known (`coil_layout_look`, K2 and K3). (Could fail.) Counted with no guess:
      how many shapes at the smallest size, their hands, loose tight turns and crossings.

ADDED AFTER A SMOKE RUN at small sizes (6, 10, 14; not kept; no check changed): Q12 prints one example of
two rings that the cube's symmetries keep apart and distances do not. The smoke run found two such pairs
among the 173 shapes of six steps, so the reviewer's point is real at that size.

usage: python -B sandbox/blind_review_1_stage2_check_look.py [shapes to N steps, default 7]
                                                           [coil rings to, default 11] [search to, default 16]
"""
from __future__ import annotations

import collections
import itertools
import math
import sys
import time
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
N_SHAPES = int(sys.argv[1]) if len(sys.argv) > 1 else 7
COIL_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 11
E_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 16
U = (2, 1, 1)
ORIGIN = (0, 0, 0)
results = []


def held(name, ok):
    results.append(bool(ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def crosses(steps):
    pts, _ = T.points_of(list(steps))
    n = len(steps)
    for i in range(n):
        for j in range(i + 1, n):
            v, w = steps[i], steps[j]
            k = T.cross(v, w)
            kk = T.dot(k, k)
            if kk == 0:
                continue
            d = tuple(pts[j][c] - pts[i][c] for c in range(3))
            if T.dot(d, k) != 0:
                continue
            t = F(T.dot(T.cross(d, w), k), kk)
            u = F(T.dot(T.cross(d, v), k), kk)
            if 0 < t < 1 and 0 < u < 1:
                return True
    return False


def closed_runs(n, prefix=(U,)):
    """Closed runs of n steps with the given first steps that visit no point twice (one at a time)."""
    seq = list(prefix)
    pts, pos = T.points_of(seq)
    seen = set(pts)
    if len(seen) != len(pts):
        return

    def rec(pos, left):
        if left == 0:
            if pos == ORIGIN and seq[-1] != T.neg(seq[0]):
                yield tuple(seq)
            return
        seen.add(pos)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(pos, w)
            if left == 1:
                if q != ORIGIN:
                    continue
            elif q in seen or T.dot(q, q) > 6 * (left - 1) * (left - 1):
                continue
            seq.append(w)
            yield from rec(q, left - 1)
            seq.pop()
        seen.discard(pos)

    yield from rec(pos, n - len(prefix))


def is_ring(steps):
    pts, end = T.points_of(list(steps))
    return end == ORIGIN and len(set(pts)) == len(pts)


def whole_and_loose(steps):
    """Cut every run of tight turns of one hand into whole turns (threes) and loose ones. Hand +1 is right."""
    hs = [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(list(steps))]
    n = len(hs)
    start = next((i for i in range(n) if hs[i - 1] != hs[i]), None)
    if start is None:
        runs = [(hs[0], n)]
    else:
        seq = hs[start:] + hs[:start]
        runs, i = [], 0
        while i < n:
            j = i
            while j < n and seq[j] == seq[i]:
                j += 1
            runs.append((seq[i], j - i))
            i = j
    whole, loose = {1: 0, -1: 0}, {1: 0, -1: 0}
    for h, k in runs:
        if h:
            whole[h] += k // 3
            loose[h] += k % 3
    return whole, loose, runs


# ----------------------------------------------------------------------------- Q1
print("Q1  its table of remainders for step 5 of the closing proof")
ITS_TABLE = {(11, 4): [0, 1, 9, 4, 2, 8], (11, 7): [1, 0, 4, 9, 8, 2], (5, 2): [3, 2, 0, 2, 4, 1],
             (5, 3): [2, 3, 2, 0, 1, 4], (7, 1): [6, 5, 3, 6, 0, 3], (7, 6): [5, 6, 6, 3, 3, 0]}
TOPS = [(-5, 4), (-5, -4), (1, 2), (1, -2), (5, 2), (5, -2)]
OWN = {11: (0, 1), 5: (2, 3), 7: (4, 5)}
ok1 = True
wrong = 0
for (p, t), said in ITS_TABLE.items():
    got = [(a + b * t) % p for a, b in TOPS]
    wrong += sum(g != s for g, s in zip(got, said))
    zeros = [i for i, g in enumerate(got) if g == 0]
    ok1 &= (t * t + 6) % p == 0 and len(zeros) == 1 and zeros[0] in OWN[p]
    print(f"    prime {p:2d}, s read as {t}: ours {got}   its {said}")
ok1 &= wrong == 0
for p, (i, j) in OWN.items():
    rows = [t for (pp, t) in ITS_TABLE if pp == p]
    z = sorted(next(k for k, (a, b) in enumerate(TOPS) if (a + b * t) % p == 0) for t in rows)
    ok1 &= z == [i, j]
even = [q for q in range(2, 13) if any(F(t, q) == F(1, 2) for t in range(q))]
print(f"    entries that differ from ours: {wrong} of 36; half a turn made up by twists in q-ths for q = {even}")
ok1 &= even == [2, 4, 6, 8, 10, 12]
held("Q1", ok1)

# ----------------------------------------------------------------------------- Q2
print("Q2  the rigid carry is one rotation")
keep = [m for m in T.ROTS if T.apply(m, U) == U]
counts = collections.Counter(sum(1 for m in T.ROTS if T.apply(m, v) == w) for v in T.V for w in T.V)
print(f"    rotations of the cube that keep (2,1,1): {len(keep)} (none but 'no rotation': {keep == [T.IDENT]}); "
      f"rotations taking one step to another, over all 576 pairs: {dict(counts)}")
held("Q2", keep == [T.IDENT] and dict(counts) == {1: 576})


# ----------------------------------------------------------------------------- Q3
def rot(axis, ang):
    n = math.sqrt(sum(x * x for x in axis))
    x, y, z = (a / n for a in axis)
    c, s = math.cos(ang), math.sin(ang)
    return (
        (c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s),
        (y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s),
        (z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)),
    )


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def col(f, j):
    return tuple(f[i][j] for i in range(3))


def two_step_closes(t1, t2, how):
    """Out along (2,1,1) with twist t1 thirds, back with twist t2 thirds. The frame's columns: along, across, face."""
    e1 = tuple(x / math.sqrt(6) for x in U)
    e2 = tuple(x / math.sqrt(2) for x in (0, 1, -1))
    e3 = T.cross(e1, e2)
    f0 = tuple(tuple((e1[i], e2[i], e3[i])[j] for j in range(3)) for i in range(3))
    f = f0
    for t in (t1, t2):
        f = mm(rot(col(f, 0), 2 * math.pi * t / 3), f)
        f = mm(rot((0, 1, -1), math.pi), f) if how == "lattice" else mm(rot(col(f, 1), math.pi), f)
    return all(abs(f[i][j] - f0[i][j]) < 1e-9 for i in range(3) for j in range(3))


print("Q3  its table for the loop of two steps")
ITS_TWO = [("up and anti-up", 2, -2, True, False), ("down and anti-down", -1, 1, True, False),
           ("up and anti-down", 2, 1, True, False), ("up and up", 2, 2, False, True),
           ("up and down", 2, -1, False, True), ("down and down", -1, -1, False, True)]
ok3 = True
for name, a, b, fixed, follow in ITS_TWO:
    g1, g2 = two_step_closes(a, b, "lattice"), two_step_closes(a, b, "tape")
    print(f"    {name:20s} thirds {a:+d}, {b:+d}: one line of the lattice {g1}; a line fixed in the tape {g2}")
    ok3 &= g1 == fixed and g2 == follow and g1 == ((a + b) % 3 == 0) and g2 == ((a - b) % 3 == 0)
held("Q3", ok3)

# ----------------------------------------------------------------------------- Q4
print("Q4  its two shares of closing loops that cross themselves")
s1, s2 = D(26548) * 100 / D(171632), D(24054) * 100 / D(154134)
print(f"    26,548 of 171,632: {s1:.2f} %; 24,054 of 154,134: {s2:.2f} %")
held("Q4", f"{s1:.2f}" == "15.47" and f"{s2:.2f}" == "15.61")

# ----------------------------------------------------------------------------- Q5
print("Q5  no tight turn sits in a box 2 x 2 x 3")
tight = [(v, w) for v in T.V for w in T.V if T.dot(v, w) == 5]
same_cube = all(T.cube_of(v) == T.cube_of(w) for v, w in tight)
spans = {tuple(sorted(abs(c) for c in T.add(v, w))) for v, w in tight}
print(f"    tight turns: {len(tight)}; both steps into one cube: {same_cube}; what the two steps span, sorted: {spans}; "
      f"the box, sorted: (2, 2, 3)")
held("Q5", len(tight) == 48 and same_cube and spans == {(2, 3, 3)} and not all(a <= b for a, b in zip((2, 3, 3), (2, 2, 3))))

# ----------------------------------------------------------------------------- Q6
print("Q6  loops that are their own image through their middle point and visit no point twice")
ITS_OWN = {1: 1, 2: 22, 3: 500, 4: 11276}
ok6 = True
for m in (1, 2, 3, 4):
    found = closing = 0
    for rest in itertools.product(T.V, repeat=m - 1):
        half = (U,) + rest
        loop = half + tuple(T.neg(v) for v in half)
        if m > 1 and any(w == T.neg(v) for v, w in T.turns_of(list(loop))):
            continue
        if not is_ring(loop):
            continue
        found += 1
        closing += T.closes_as_tape(list(loop))
    print(f"    {2 * m} steps: {found:,d} such loops, {closing:,d} close (it gives {ITS_OWN[m]:,d} and {ITS_OWN[m]:,d})")
    ok6 &= found == closing == ITS_OWN[m]
held("Q6", ok6)

# ----------------------------------------------------------------------------- Q7
print(f"Q7  whole turns of tight coil of the two hands on closing rings through one whole turn, 10 to {COIL_MAX} steps")
PREFIX = ((2, 1, 1), (1, 2, 1), (1, 1, 2), (2, 1, 1))
ITS_SPLIT = {10: (24, 2), 11: (32, 42)}
ok7 = True
prefix_hand = T.WAY[(PREFIX[0], PREFIX[1])][2]
ten_shapes_runs = []
for n in range(10, COIL_MAX + 1):
    t0 = time.time()
    kinds = collections.Counter()
    in_row = apart = 0
    for r in closed_runs(n, PREFIX):
        if not T.closes_as_tape(list(r)):
            continue
        if n == 10:
            ten_shapes_runs.append(r)
        whole, loose, _ = whole_and_loose(r)
        ok7 &= 3 * (whole[1] - whole[-1]) == loose[-1] - loose[1]
        if loose[1] == 0 and loose[-1] == 0:
            ok7 &= whole[1] == whole[-1]
        kinds[(whole[1], whole[-1], loose[1], loose[-1])] += 1
        if whole[-prefix_hand] >= 1:
            in_row += 1
        else:
            apart += 1
    print(f"    {n} steps: closing rings {sum(kinds.values())}; the other hand's three in a row {in_row}, apart {apart} "
          f"(it gives {ITS_SPLIT.get(n)}); by (whole R, whole L, loose R, loose L): {dict(sorted(kinds.items()))}   ({time.time() - t0:.0f} s)")
    if n in ITS_SPLIT:
        ok7 &= (in_row, apart) == ITS_SPLIT[n]
for bare in (133, 134, 135):
    total = 3 + bare
    if total % 2:
        print(f"    three twisted whole turns and {bare} untwisted: {total} whole turns, an odd number: cannot be equal of each hand")
    else:
        print(f"    three twisted whole turns and {bare} untwisted: {total} whole turns, {total // 2} of each hand; with the three "
              f"twisted as two right and one left, the untwisted are {total // 2 - 2} right and {total // 2 - 1} left")
ok7 &= (3 + 134) % 2 == 1 and (3 + 133) % 2 == 0 and (3 + 135) % 2 == 0
held("Q7", ok7)

# ----------------------------------------------------------------------------- Q8
print("Q8  its family of triangles, and any ring made larger")
TRI = ((2, 1, 1), (-1, -2, 1), (-1, 1, -2))
ok8 = T.add(T.add(TRI[0], TRI[1]), TRI[2]) == ORIGIN and all(T.dot(a, b) == -3 for a, b in T.turns_of(list(TRI)))
for k in range(1, 41):
    run = [v for v in TRI for _ in range(k)]
    kinds = collections.Counter(T.dot(a, b) for a, b in T.turns_of(run))
    ok8 &= is_ring(run) and T.closes_as_tape(run) and kinds == collections.Counter({-3: 3, 6: 3 * k - 3}) | collections.Counter({-3: 3})
    ok8 &= not crosses(run) if k <= 12 else True
print(f"    triangles with each step taken k times, k = 1 to 40: each a ring of 3k steps with three folds and 3k - 3 "
      f"straight-ons that closes as tape: {ok8} (no two steps cross, checked to k = 12)")
grown = bad = 0
for n in range(3, 7):
    for r in closed_runs(n):
        if not T.closes_as_tape(list(r)) or crosses(r):
            continue
        for k in (2, 3):
            big = [v for v in r for _ in range(k)]
            grown += 1
            bad += not (is_ring(big) and T.closes_as_tape(big) and T.nets(big)[:4] == T.nets(list(r))[:4])
print(f"    OURS: closing rings of 3 to 6 steps with no crossing, made two and three times the size: {grown:,d} made, "
      f"{bad} of them not a ring or not closing or with other nets")
ok8 &= bad == 0 and grown > 0
held("Q8", ok8)

# ----------------------------------------------------------------------------- Q9
print("Q9  its notes on tape24")
lens = {len(T.NEXT24[v]) for v in T.V}
one = T.closes_as_tape([U])
print(f"    ways on listed in NEXT24 for each step: {lens}; closes_as_tape of the one step (2,1,1): {one}; "
      f"that one step ends at {T.points_of([U])[1]}, not at its start")
held("Q9", lens == {23} and one is True and T.points_of([U])[1] != ORIGIN)

# ----------------------------------------------------------------------------- Q10
print("Q10  its arithmetic")
PART, COIL = D("0.4332"), D("6.9315")
ok10 = True


def same(got, said, places):
    return got.quantize(D(places)) == D(said).quantize(D(places))


n_p = (D("938.27208943") - 17 * PART) / COIL
n_n = (D("939.5654219") - 22 * PART) / COIL
print(f"    coils asked for: proton {n_p:.6f} (it gives 134.301044), neutron {n_n:.6f} (134.175146); "
      f"neutron less proton by the ladder {5 * PART} MeV; 13 parts {13 * PART} MeV")
ok10 &= same(n_p, "134.301044", "0.000001") and same(n_n, "134.175146", "0.000001")
ok10 &= 5 * PART == D("2.1660") and 13 * PART == D("5.6316") and 17 * PART == D("7.3644") and 22 * PART == D("9.5304")
ROWS = [("rho and pion", "775.26", "139.57", "635.69", "91.71", "0.582", "615.07", "-20.62"),
        ("K* and K", "891.88", "493.68", "398.20", "57.45", "0.552", "397.23", "-0.97"),
        ("D* and D", "2006.86", "1864.84", "142.02", "20.49", "0.550", "142.06", "0.04"),
        ("B* and B", "5324.75", "5279.41", "45.34", "6.54", "0.481", "51.83", "6.49"),
        ("delta and proton", "1232.0", "938.27", "293.73", "42.38", "0.637", "257.70", "-36.03")]
K = D("0.550") * D(1000000)
print("    pair               gap MeV    coils   squares apart   by its one number   off")
for name, hi, lo, gap, coils, sq, calc, err in ROWS:
    g = D(hi) - D(lo)
    c = g / COIL
    s = (D(hi) ** 2 - D(lo) ** 2) / D(1000000)
    m = (D(lo) ** 2 + K).sqrt() - D(lo)
    print(f"    {name:18s} {g:7.2f}   {c:6.2f}   {s:6.3f}          {m:7.2f}             {m - g:+.2f}")
    ok10 &= same(g, gap, "0.01") and same(c, coils, "0.01") and same(s, sq, "0.001")
    ok10 &= same(m, calc, "0.01") and same(m - g, err, "0.01")
z1 = D("226.5") / D("9.3")
z2 = D("2.45") / (D("0.46") ** 2 + D("0.10") ** 2).sqrt()
print(f"    226.5 over 9.3 = {z1:.2f} (it gives 24.4); 2.45 over the root of (0.46 squared + 0.10 squared) = {z2:.2f} (5.2)")
ok10 &= same(z1, "24.4", "0.1") and same(z2, "5.2", "0.1")
held("Q10", ok10)

# ----------------------------------------------------------------------------- Q11
print("Q11  a step turned by thirds of a turn round one corner line")
thirds = [m for m in T.ROTS if T.rot_order(m) == 3]
cases = collections.Counter()
for m in thirds:
    for v in T.V:
        w = T.apply(m, v)
        x = T.apply(m, w)
        moved = T.add(T.add(v, w), x)
        cases[(T.dot(v, w), T.dot(moved, moved))] += 1
print(f"    (dot product of one step with the next, square of how far three steps move the path): cases {dict(sorted(cases.items()))}")
held("Q11", dict(cases) == {(-3, 0): 48, (-1, 12): 96, (5, 48): 48})

# ----------------------------------------------------------------------------- Q12
print(f"Q12  shapes of closing rings, 3 to {N_SHAPES} steps: by the cube's symmetries, and by distances alone")
IDX = {v: i for i, v in enumerate(T.V)}
NEGI = [IDX[T.neg(v)] for v in T.V]
DOT = [[T.dot(v, w) for w in T.V] for v in T.V]
SYMS = []
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1, -1), repeat=3):
        mat = [[0] * 3 for _ in range(3)]
        for i in range(3):
            mat[i][perm[i]] = signs[i]
        mat = tuple(tuple(r) for r in mat)
        SYMS.append([IDX[T.apply(mat, v)] for v in T.V])


def min_rot(seq):
    n = len(seq)
    dd = seq + seq
    return min(dd[i:i + n] for i in range(n))


def canon_cube(steps):
    seq = tuple(IDX[v] for v in steps)
    best = None
    for perm in SYMS:
        a = tuple(perm[s] for s in seq)
        b = tuple(NEGI[s] for s in reversed(a))
        c = min(min_rot(a), min_rot(b))
        if best is None or c < best:
            best = c
    return best


def canon_dist(steps):
    seq = [IDX[v] for v in steps]
    n = len(seq)
    best = None
    for k in range(n):
        for d in (1, -1):
            order = [seq[(k + d * i) % n] for i in range(n)]
            g = tuple(DOT[a][b] for a in order for b in order)
            if best is None or g < best:
                best = g
    return best


OUR_SHAPES = {3: 1, 4: 12, 5: 4, 6: 173, 7: 349, 8: 6648}
ok12 = True
shown_example = False
tot_c = tot_d = 0
print("    steps   closing runs   shapes by the cube's symmetries (kept 31 December)   shapes by distances alone")
for n in range(3, N_SHAPES + 1):
    t0 = time.time()
    by_cube, by_dist, runs = set(), {}, 0
    for r in closed_runs(n):
        if T.closes_as_tape(list(r)):
            runs += 1
            c = canon_cube(r)
            by_cube.add(c)
            by_dist.setdefault(canon_dist(r), set()).add(c)
    tot_c += len(by_cube)
    tot_d += len(by_dist)
    merged = sorted((len(s) for s in by_dist.values() if len(s) > 1), reverse=True)
    print(f"    {n:5d}   {runs:12,d}   {len(by_cube):8,d} ({OUR_SHAPES[n]:,d})                                   {len(by_dist):8,d}"
          f"   groups of more than one: {len(merged)}   ({time.time() - t0:.0f} s)")
    ok12 &= len(by_cube) == OUR_SHAPES[n]
    if merged and not shown_example:
        shown_example = True
        pair = sorted(next(s for s in by_dist.values() if len(s) > 1))[:2]
        print("      for example, two rings the cube's symmetries keep apart, with every pair of steps at the same angle in both:")
        for c in pair:
            st = [T.V[i] for i in c]
            print(f"        {st}")
            print(f"          ways on: {[T.dot(a, b) for a, b in T.turns_of(st)]}; closes as tape: {T.closes_as_tape(st)}; "
                  f"two steps cross: {crosses(st)}; step colors {''.join(T.color(v) for v in st)}")
print(f"    in all, 3 to {N_SHAPES} steps: {tot_c:,d} by the cube's symmetries, {tot_d:,d} by distances alone")
held("Q12", ok12)

# ----------------------------------------------------------------------------- Q13
print("Q13  what it says our scripts printed against our kept outputs")
OUT = HERE / "out"


def text(name):
    return (OUT / name).read_bytes().decode("utf-8")


proof, rings, shapes = text("tape24_closing_proof_look_run2.txt"), text("rings_on_24_look_run2.txt"), text("shapes_and_crossings_look_run2.txt")
ok13 = ("closed runs 196674; by the rule 26154; back by a whole number of thirds 26154; both 26154; back by nothing 26154" in proof
        and "an odd number of half turns (back by half a turn): 11408" in proof
        and "9 by the code's eight (8 with no crossing), 7187 by her 24" in shapes)
TALLIES = {"tape24_closing_proof_look_run2.txt": "10 of 10", "rings_on_24_look_run2.txt": "7 of 7",
           "shapes_and_crossings_look_run2.txt": "4 of 5", "meson_loop_look_run1.txt": "3 of 3",
           "coil_layout_look_run2.txt": "4 of 4", "curl_round_pole_look_run1.txt": "1 of 1",
           "ring_counts_two_ways_look_run1.txt": "1 of 1"}
for name, tally in TALLIES.items():
    last = text(name).strip().splitlines()[-1]
    print(f"    {name:42s} {last}")
    ok13 &= last.startswith(tally + " checks held")
held("Q13", ok13)

# ----------------------------------------------------------------------------- E0 and E1: our own search
print("E0, E1  OURS, not a check of it: the smallest closing ring that holds three whole turns of tight coil")
TIGHT_NEXT = {}
for v in T.V:
    for w in T.V:
        if T.dot(v, w) == 5:
            TIGHT_NEXT[(v, T.WAY[(v, w)][2])] = w
assert len(TIGHT_NEXT) == 48
RV = {v: T.CARRY[(U, v)] for v in T.V}
RVT = {v: T.transpose(RV[v]) for v in T.V}
BY_SIGN = collections.defaultdict(list)
for v in T.V:
    BY_SIGN[T.cube_of(v)].append(v)


def stretch(v, mask, length):
    """A run of steps joined by tight turns: bit i of mask set means the i-th turn is right-handed."""
    out = [v]
    for i in range(length - 1):
        v = TIGHT_NEXT[(v, 1 if (mask >> i) & 1 else -1)]
        out.append(v)
    return out


DU = collections.defaultdict(list)  # (length, where it moves) -> masks, for stretches that start with U
EU = {}  # (length, mask) -> (where it moves, last step)
for length in range(1, E_MAX):
    for mask in range(1 << (length - 1)):
        st = stretch(U, mask, length)
        d = (sum(s[0] for s in st), sum(s[1] for s in st), sum(s[2] for s in st))
        DU[(length, d)].append(mask)
        EU[(length, mask)] = (d, st[-1])


def ev(v, mask, length):
    d, e = EU[(length, mask)]
    if v == U:
        return d, e
    return T.apply(RV[v], d), T.apply(RV[v], e)


def find(length, d):
    """Every stretch of that length, from any step, that moves by d."""
    if length < 1 or 0 in d or abs(d[0]) + abs(d[1]) + abs(d[2]) != 4 * length:
        return
    for v in BY_SIGN[tuple(1 if c > 0 else -1 for c in d)]:
        for mask in DU.get((length, T.apply(RVT[v], d)), ()):
            yield v, mask


def joins(a, b):
    """A way on that is neither a tight turn nor straight back."""
    d = T.dot(a, b)
    return d != 5 and d != -6


def rings_k2(n):
    for l1 in range(1, n):
        for m1 in range(1 << (l1 - 1)):
            d1, e1 = EU[(l1, m1)]
            for v2, m2 in find(n - l1, T.neg(d1)):
                if joins(e1, v2) and joins(ev(v2, m2, n - l1)[1], U):
                    yield [(U, m1, l1), (v2, m2, n - l1)]


def rings_k3(n):
    for l1 in range(1, n - 1):
        for m1 in range(1 << (l1 - 1)):
            d1, e1 = EU[(l1, m1)]
            for l2 in range(1, n - l1):
                l3 = n - l1 - l2
                for v2 in T.V:
                    if not joins(e1, v2):
                        continue
                    rm = RV[v2]
                    for m2 in range(1 << (l2 - 1)):
                        du, eu = EU[(l2, m2)]
                        d2 = T.apply(rm, du)
                        need = (-d1[0] - d2[0], -d1[1] - d2[1], -d1[2] - d2[2])
                        if 0 in need or abs(need[0]) + abs(need[1]) + abs(need[2]) != 4 * l3:
                            continue
                        e2 = T.apply(rm, eu)
                        for v3, m3 in find(l3, need):
                            if joins(e2, v3) and joins(ev(v3, m3, l3)[1], U):
                                yield [(U, m1, l1), (v2, m2, l2), (v3, m3, l3)]


def rings_k4(n):
    half = n // 2
    second = collections.defaultdict(list)  # (length of the last two stretches, where they move) -> the two
    for mp in range(2, half + 1):
        for l3 in range(1, mp):
            l4 = mp - l3
            for v3 in T.V:
                for m3 in range(1 << (l3 - 1)):
                    d3, e3 = ev(v3, m3, l3)
                    for v4 in T.V:
                        if not joins(e3, v4):
                            continue
                        for m4 in range(1 << (l4 - 1)):
                            d4, e4 = ev(v4, m4, l4)
                            second[(mp, T.add(d3, d4))].append((v3, m3, l3, v4, m4, l4, e4))
    for m in range(n - half, n - 1):
        for l1 in range(1, m):
            l2 = m - l1
            for m1 in range(1 << (l1 - 1)):
                d1, e1 = EU[(l1, m1)]
                for v2 in T.V:
                    if not joins(e1, v2):
                        continue
                    rm = RV[v2]
                    for m2 in range(1 << (l2 - 1)):
                        du, eu = EU[(l2, m2)]
                        d2 = T.apply(rm, du)
                        got = second.get((n - m, (-d1[0] - d2[0], -d1[1] - d2[1], -d1[2] - d2[2])))
                        if not got:
                            continue
                        e2 = T.apply(rm, eu)
                        for v3, m3, l3, v4, m4, l4, e4 in got:
                            if joins(e2, v3) and joins(e4, U):
                                yield [(U, m1, l1), (v2, m2, l2), (v3, m3, l3), (v4, m4, l4)]


def rings_by_stretches(n, least_tight, least_whole):
    """Shapes (a shape and its mirror image as one) of closing rings of n steps, built from stretches."""
    shapes = {}
    tried = 0
    for k, maker in ((2, rings_k2), (3, rings_k3), (4, rings_k4)):
        if n - k < least_tight:
            continue
        for parts in maker(n):
            tried += 1
            steps = [s for v, mask, length in parts for s in stretch(v, mask, length)]
            if not is_ring(steps) or not T.closes_as_tape(steps):
                continue
            whole, loose, runs = whole_and_loose(steps)
            if whole[1] + whole[-1] < least_whole:
                continue
            shapes.setdefault(canon_cube(steps), (tuple(steps), k))
    return shapes, tried


t0 = time.time()
plain = {canon_cube(r) for r in ten_shapes_runs}
by_st, tried = rings_by_stretches(10, 6, 1)
print(f"  E0  ten steps: closing rings through one whole turn by the plain search: {len(ten_shapes_runs)}, as shapes {len(plain)}; "
      f"by stretches: {len(by_st)} shapes ({tried:,d} closed runs of stretches tried; {time.time() - t0:.0f} s)")
held("E0", plain == set(by_st) and len(plain) > 0)


def describe(steps):
    whole, loose, runs = whole_and_loose(steps)
    hs = [T.WAY[t] for t in T.turns_of(list(steps))]
    word = "".join("R" if w[0] == 5 and w[2] == 1 else "L" if w[0] == 5 else "." for w in hs)
    others = collections.Counter(T.KIND_NAME[w[0]] for w in hs if w[0] != 5)
    return (f"whole turns {whole[1]} right, {whole[-1]} left; loose tight turns {loose[1]} right, {loose[-1]} left; "
            f"turns round the ring {word}; the other turns: {dict(others)}; two steps cross: {crosses(steps)}")


smallest = None
ok_e1 = True
for n in range(12, E_MAX + 1):
    t0 = time.time()
    if n - 2 < 12:
        print(f"  {n} steps: fewer than twelve tight turns with two other turns: none can")
        continue
    shapes, tried = rings_by_stretches(n, 12, 3)
    four = {c: s for c, s in shapes.items() if sum(whole_and_loose(s[0])[0].values()) >= 4}
    strict = {c: s for c, s in four.items() if sum(whole_and_loose(s[0])[1].values()) == 0}
    nocross = sum(1 for s in shapes.values() if not crosses(s[0]))
    print(f"  {n} steps: closed runs of stretches tried {tried:,d}; closing rings with three or more whole turns, as shapes: "
          f"{len(shapes)} ({nocross} with no crossing); with four or more: {len(four)}; with four or more and no loose tight "
          f"turn: {len(strict)}   ({time.time() - t0:.0f} s)")
    if shapes and smallest is None:
        smallest = n
        kinds = collections.Counter()
        for steps, k in shapes.values():
            whole, loose, _ = whole_and_loose(steps)
            kinds[(tuple(sorted(whole.values(), reverse=True)), loose[1] + loose[-1], k, crosses(steps))] += 1
        print("    by (whole turns of the two hands, loose tight turns, stretches, crosses): "
              + "; ".join(f"{key}: {val}" for key, val in sorted(kinds.items())))
        for i, (steps, k) in enumerate(sorted(shapes.values())):
            if i == 8:
                print(f"    ... and {len(shapes) - 8} more")
                break
            print(f"    shape {i + 1}: {describe(steps)}")
            print(f"      steps {steps}")
    if n < 16:
        ok_e1 &= not shapes
print(f"  the smallest closing ring that holds three whole turns of tight coil: {smallest} steps")
held("E1 (our guess)", ok_e1 and smallest == 16)

print(f"\n{sum(results)} of {len(results)} checks held. A look: it can kill, not crown.")
