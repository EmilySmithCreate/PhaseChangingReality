"""1 January 2027 (UTC): the first blind reviewer's exact claims, set against our own code.

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

WHAT THIS IS. A fresh reviewer was sent the first message alone
(`docs/handoffs/REVIEW_PACKET_2026-12-31_blind_message_1.md`: definitions, her rules, eighteen questions; no
answers, no counts, no code) and answered it (`docs/handoffs/REVIEW_REPORT_2027-01-01_blind_1.md`, as
received). Its three programs were not handed over with the report, so its method is rebuilt here from its
own description and set against `tape24`. Where its number and ours were both on paper before this file
was written, that is said.

ITS METHOD FOR CLOSING, as it describes it. For a way on from step v to step w (w not the reverse of v) the
plain fold is the rotation written as four whole numbers (6 + v.w, v x w) (a quaternion, not brought to
length one). Multiply them round the run; the tape can close with twists in whole thirds exactly when the
last three of the four numbers of the product are nothing.

CHECKS, written before the run
  R1  Its closing test is our closing test. On every closed run from the step (2,1,1) that visits no point
      twice, 3 to N steps, its whole-number test and `tape24.closes_as_tape` agree; and the counts are its
      table: runs 2, 52, 730, 13,716, 241,850, 4,495,968; closing 2, 52, 60, 2,094, 9,548, 171,632; closing
      by tight turns, wide bends and folds alone 2, 4, 0, 0, 0, 112. (Ours on paper already, in
      `sandbox/out/ring_counts_two_ways_look_run1.txt`: the same eighteen numbers. Could fail on the method.)
  R2  Its crossings. Among the closing runs, two steps meet away from a point in 0, 0, 0, 352, 1,190 and
      26,548 of them. (Ours on paper counts rings once each, another convention: 324, 1,110, 24,054. Not
      computed by us in its convention before this run. Could fail.)
  R3  Its table of turns is ours. For every way on but straight back, the square of its factor, brought to
      length one, is `tape24`'s end turn up to its mirror number: dot products -5, -4, -2, 2, 3 half a
      turn; -3 and 6 nothing; -1 and 4 the size B; 1 the size C; 5 the size A; no dot product 0. And the
      hand of a tight turn by the first message's own rule (a screw about the corner line) goes with one
      sign of our end turn throughout. (Could fail.)
  R4  The arithmetic of its proof that the hands balance: 4 x 4 = -6 modulo 11; with s put to 4 and to -4,
      the tight turn's factor 3 + 2s is nothing modulo 11 under exactly one of the two, 3 - 2s under the
      other, and no other factor is nothing under either; (3 + 2s)(3 - 2s) = 33. (Could fail.)
  R5  Its two rings of ten steps. Each visits no point twice, closes as tape by both tests and holds three
      tight turns of each hand. The first has both threes in a row (two whole turns of coil) and the dot
      products 5, 5, 5, -4, 4, 5, 5, 5, -4, 4. The second has one three in a row and the other hand's three
      not in a row. (Could fail.)
  R6  Its search for rings through one whole turn of tight coil (first four steps (2,1,1), (1,2,1),
      (1,1,2), (2,1,1)): rings and closing rings 0/0 at 5, 6 and 7 steps, 1/0 at 8, 244/0 at 9, 10,163/26
      at 10, 329,727/74 at 11 (and 8,869,690/3,126 at 12 if this is run that far). (Ours on paper to 11,
      `sandbox/out/coil_layout_look_run2.txt`: the same. 12 is new. Could fail.)
  R7  Loops that are their own image through their middle point. Every run v1 .. vm, -v1 .. -vm with no
      straight back in it closes, for m = 2, 3, 4, whether or not it visits a point twice. (It gives a
      proof for every m; ours was a count to 8 steps and a random sample. Could fail.)
  R8  OURS, worked by hand before the run: the loop of two steps, out and straight back, under two ways of
      carrying the tape round a turn-back. (a) A half turn about one line of the lattice across the step,
      the same line at both ends (`tape24`'s choice): the loop closes exactly when the two twists add to a
      whole number of turns. (b) A half turn about a line fixed in the tape (its width, or the line through
      its faces), at both ends: it closes exactly when the two twists are equal up to whole turns. So with
      an up's +2/3, a down's -1/3 and their opposites, (a) closes exactly the pairs of a quark with an
      antiquark, whole charge; (b) closes exactly the pairs of two quarks or two antiquarks, charge 4/3,
      1/3 or 2/3 either sign, never whole. Worked with frames in floating point, to 1e-9. (Could fail.)
  R9  OURS, worked by hand before the run: its proof reaches straight back as soon as the line of the
      turn-back is a line of the lattice. (i) For any two whole-number lines across the step (2,1,1)
      (entries -4 to 4), the turn the two half turns add up to is never a third or two thirds of a turn.
      (ii) On every closed run of 2 to 5 steps from (2,1,1), points visited twice and straight backs
      allowed, with the cube's own half turn at each straight back, the product is (a, b x first step)
      with a, b whole and never a third; and its closing test agrees with `tape24.closes_as_tape`.
      (Could fail.)
  R10 Its arithmetic on weights, with the measured values as it quotes them. Every number in its tables
      for question 13 and question 14, redone in exact decimals. (Could fail in a digit.)

NOTE ADDED WHILE RUN 1 WAS RUNNING (no code changed). R8 is not new: the record has held it since
31 December 2026 (`STATE.md`, "Hers to decide", item 12; `sandbox/rings_on_24_look.py`), with the same two
rules and the same reading, that a measurement picks the lattice's line. It was worked again by hand here
before that entry was reread, so R8 is a second working of a thing already on paper, by frames and not by
nets. R9 was not on paper before.

usage: python -B sandbox/blind_review_1_check_look.py [N, default 8] [coil search to, default 11]
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
N_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
COIL_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 11
U = (2, 1, 1)
results = []


def held(name, ok):
    results.append(bool(ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


# ----------------------------------------------------------------------------- its whole-number test
def qmul(a, b):
    return (
        a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
        a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
        a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
        a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0],
    )


def back_line(v):
    """The line of the cube's own half turn that takes step v to its reverse, as whole numbers."""
    m = T.CARRY[(v, T.neg(v))]
    for j in range(3):
        col = tuple(m[i][j] + (1 if i == j else 0) for i in range(3))
        if col != (0, 0, 0):
            g = math.gcd(*[abs(x) for x in col])
            return tuple(x // g for x in col)
    raise ValueError("no line")


BACK = {v: back_line(v) for v in T.V}


def fold_q(v, w):
    if w == T.neg(v):
        return (0,) + BACK[v]
    k = T.cross(v, w)
    return (6 + T.dot(v, w), k[0], k[1], k[2])


def product_q(steps):
    q = (1, 0, 0, 0)
    for v, w in T.turns_of(list(steps)):
        q = qmul(fold_q(v, w), q)
    return q


def closes_q(steps):
    q = product_q(steps)
    return q[1] == q[2] == q[3] == 0 and q[0] != 0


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
            if pos == (0, 0, 0) and seq[-1] != T.neg(seq[0]):
                yield tuple(seq)
            return
        seen.add(pos)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(pos, w)
            if left == 1:
                if q != (0, 0, 0):
                    continue
            elif q in seen or T.dot(q, q) > 6 * (left - 1) * (left - 1):
                continue
            seq.append(w)
            yield from rec(q, left - 1)
            seq.pop()
        seen.discard(pos)

    yield from rec(pos, n - len(prefix))


# ----------------------------------------------------------------------------- R1 and R2
ITS_RUNS = {3: 2, 4: 52, 5: 730, 6: 13716, 7: 241850, 8: 4495968}
ITS_CLOSING = {3: 2, 4: 52, 5: 60, 6: 2094, 7: 9548, 8: 171632}
ITS_EIGHT = {3: 2, 4: 4, 5: 0, 6: 0, 7: 0, 8: 112}
ITS_CROSS = {3: 0, 4: 0, 5: 0, 6: 352, 7: 1190, 8: 26548}
print(f"R1 and R2  closed runs from (2,1,1) that visit no point twice, 3 to {N_MAX} steps")
print("    steps        runs   closing (its test)   closing (ours)   tests disagree   by the eight   two steps cross")
ok1 = ok2 = True
for n in range(3, N_MAX + 1):
    t0 = time.time()
    runs = cq = ct = dis = eight = cr = 0
    for r in closed_runs(n):
        runs += 1
        a = closes_q(r)
        b = T.closes_as_tape(list(r))
        cq += a
        ct += b
        dis += a != b
        if a:
            if all(T.dot(v, w) in T.CODE_KINDS for v, w in T.turns_of(list(r))):
                eight += 1
            if crosses(r):
                cr += 1
    print(f"    {n:5d}   {runs:9,d}   {cq:18,d}   {ct:14,d}   {dis:14d}   {eight:12d}   {cr:15,d}   ({time.time() - t0:.0f} s)")
    ok1 &= dis == 0 and runs == ITS_RUNS[n] and cq == ITS_CLOSING[n] and eight == ITS_EIGHT[n]
    ok2 &= cr == ITS_CROSS[n]
held("R1", ok1)
held("R2", ok2)

# ----------------------------------------------------------------------------- R3
print("R3  its table of turns against tape24's end turns")
ITS_FACTOR = {-5: (0, 1), -4: (0, 1), -2: (0, 1), 2: (0, 1), 3: (0, 1), -3: (1, 0), 6: (1, 0),
              -1: (3, 1), 4: (3, 1), 1: (6, 1), 5: (3, 2)}
ITS_SIZE = {-5: "half", -4: "half", -2: "half", 2: "half", 3: "half", -3: "0", 6: "0", -1: "B", 4: "B",
            1: "C", 5: "A"}
ok3 = True
seen_dots = set()
hand_signs = set()
ways = 0
for v in T.V:
    for w in T.V:
        if w == T.neg(v):
            continue
        ways += 1
        d = T.dot(v, w)
        seen_dots.add(d)
        p, q = ITS_FACTOR[d]
        nn = p * p + 6 * q * q
        sq = (F(p * p - 6 * q * q, nn), F(2 * p * q, nn))
        z = T.Z[(v, w)]
        ok3 &= z[0] == sq[0] and abs(z[1]) == sq[1] and T.WAY[(v, w)][1] == ITS_SIZE[d]
        if d == 5:
            pole = [p_ for p_ in T.POLES if abs(T.dot(v, p_)) == 4 and T.dot(v, p_) == T.dot(w, p_)]
            ok3 &= len(pole) == 1
            right = (T.dot(T.cross(v, w), pole[0]) > 0) == (T.dot(v, pole[0]) > 0)
            hand_signs.add((right, z[1] > 0, T.WAY[(v, w)][2]))
print(f"    ways on checked: {ways}; dot products met: {sorted(seen_dots)}")
print(f"    tight turns: (right-handed by the screw rule, sign of our end turn, our hand) = {sorted(hand_signs)}")
ok3 &= 0 not in seen_dots and len(hand_signs) == 2 and len({h[0] for h in hand_signs}) == 2
held("R3", ok3)

# ----------------------------------------------------------------------------- R4
print("R4  the arithmetic of its proof that the hands balance")
facs = {"half turn, s": (0, 1), "nothing, 1": (1, 0), "size B, 3 + s": (3, 1), "size B, 3 - s": (3, -1),
        "size C, 6 + s": (6, 1), "size C, 6 - s": (6, -1), "tight, 3 + 2s": (3, 2), "tight, 3 - 2s": (3, -2)}
ok4 = (4 * 4) % 11 == (-6) % 11
for name, (p, q) in facs.items():
    a, b = (p + 4 * q) % 11, (p - 4 * q) % 11
    print(f"    {name:16s}  s = 4: {a:2d}   s = -4: {b:2d}")
    if name.startswith("tight"):
        ok4 &= (a == 0) != (b == 0)
    else:
        ok4 &= a != 0 and b != 0
ok4 &= ((3 + 8) % 11 == 0) and ((3 - 8) % 11 != 0) and (3 * 3 + 6 * 2 * 2 == 33)
held("R4", ok4)

# ----------------------------------------------------------------------------- R5
print("R5  its two rings of ten steps")
RING_A = ((2, 1, 1), (1, 2, 1), (1, 1, 2), (2, 1, 1), (-2, -1, 1), (-2, -1, -1), (-1, -2, -1), (-1, -1, -2),
          (-2, -1, -1), (2, 1, -1))
RING_B = ((2, 1, 1), (1, 2, 1), (1, 1, 2), (2, 1, 1), (-1, -2, -1), (-1, -2, -1), (-1, -1, -2), (-2, -1, -1),
          (-2, -1, -1), (1, 2, 1))


def hands(r):
    return [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(list(r))]


def longest_run(hs, h):
    n = len(hs)
    best = 0
    for i in range(n):
        k = 0
        while k < n and hs[(i + k) % n] == h:
            k += 1
        best = max(best, k)
    return best


ok5 = True
for name, r in (("first", RING_A), ("second", RING_B)):
    pts, end = T.points_of(list(r))
    ring = end == (0, 0, 0) and len(set(pts)) == len(pts)
    hs = hands(r)
    dots = [T.dot(v, w) for v, w in T.turns_of(list(r))]
    runs = (longest_run(hs, 1), longest_run(hs, -1))
    print(f"    {name}: ring {ring}; closes (its test) {closes_q(r)}; closes (ours) {T.closes_as_tape(list(r))}; "
          f"tight turns {hs.count(1)} of one hand, {hs.count(-1)} of the other; longest runs {runs}; "
          f"two steps cross: {crosses(r)}")
    print(f"      dot products {dots}")
    ok5 &= ring and closes_q(r) and T.closes_as_tape(list(r)) and hs.count(1) == 3 and hs.count(-1) == 3
    if name == "first":
        ok5 &= dots == [5, 5, 5, -4, 4, 5, 5, 5, -4, 4] and sorted(runs) == [3, 3]
    else:
        ok5 &= max(runs) == 3 and min(runs) < 3
held("R5", ok5)

# ----------------------------------------------------------------------------- R6
print(f"R6  rings through one whole turn of tight coil, 5 to {COIL_MAX} steps")
ITS_COIL = {5: (0, 0), 6: (0, 0), 7: (0, 0), 8: (1, 0), 9: (244, 0), 10: (10163, 26), 11: (329727, 74),
            12: (8869690, 3126)}
PREFIX = ((2, 1, 1), (1, 2, 1), (1, 1, 2), (2, 1, 1))
ok6 = True
print("    steps       rings   closing (its test)   closing (ours)")
for n in range(5, COIL_MAX + 1):
    t0 = time.time()
    rings = cq = ct = 0
    for r in closed_runs(n, PREFIX):
        rings += 1
        cq += closes_q(r)
        ct += T.closes_as_tape(list(r))
    print(f"    {n:5d}   {rings:9,d}   {cq:18,d}   {ct:14,d}   ({time.time() - t0:.0f} s)")
    ok6 &= (rings, cq) == ITS_COIL[n] and cq == ct
held("R6", ok6)

# ----------------------------------------------------------------------------- R7
print("R7  loops that are their own image through their middle point")
ok7 = True
for m in (2, 3, 4):
    tried = closing = 0
    for rest in itertools.product(T.V, repeat=m - 1):
        half = (U,) + rest
        loop = half + tuple(T.neg(v) for v in half)
        if any(w == T.neg(v) for v, w in T.turns_of(list(loop))):
            continue
        tried += 1
        closing += closes_q(loop) and T.closes_as_tape(list(loop))
    print(f"    m = {m}: {tried:,d} runs with no straight back; close by both tests: {closing:,d}")
    ok7 &= tried == closing and tried > 0
held("R7", ok7)


# ----------------------------------------------------------------------------- R8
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
        f = mm(rot(col(f, 0), 2 * math.pi * t / 3), f)  # the twist, about the way the path is going
        if how == "lattice":
            f = mm(rot((0, 1, -1), math.pi), f)
        elif how == "width":
            f = mm(rot(col(f, 1), math.pi), f)
        else:
            f = mm(rot(col(f, 2), math.pi), f)
    return all(abs(f[i][j] - f0[i][j]) < 1e-9 for i in range(3) for j in range(3))


print("R8  OURS: the loop of two steps under two ways of carrying the tape round a turn-back")
ok8 = True
QUARKS = {2: "up", -1: "down", -2: "anti-up", 1: "anti-down"}
for how, rule, label in (("lattice", lambda a, b: (a + b) % 3 == 0, "a line of the lattice, the same at both ends"),
                         ("width", lambda a, b: (a - b) % 3 == 0, "the tape's own width"),
                         ("face", lambda a, b: (a - b) % 3 == 0, "the line through the tape's faces")):
    good = True
    for t1 in range(-3, 4):
        for t2 in range(-3, 4):
            good &= two_step_closes(t1, t2, how) == rule(t1, t2)
    pairs = [(a, b) for a in QUARKS for b in QUARKS if a <= b and two_step_closes(a, b, how)]
    said = "; ".join(f"{QUARKS[a]} with {QUARKS[b]}, charge {F(a + b, 3)}" for a, b in pairs)
    print(f"    half turn about {label}: the rule holds for all 49 pairs of twists: {good}")
    print(f"      pairs of quark twists that close: {said}")
    whole = all((a + b) % 3 == 0 for a, b in pairs)
    mixed = all((a in (2, -1)) != (b in (2, -1)) for a, b in pairs)
    ok8 &= good and (whole and mixed if how == "lattice" else (not any((a + b) % 3 == 0 for a, b in pairs)
                                                              and not any((a in (2, -1)) != (b in (2, -1))
                                                                          for a, b in pairs)))
held("R8", ok8)

# ----------------------------------------------------------------------------- R9
print("R9  OURS: its proof reaches straight back when the turn-back's line is a line of the lattice")
lines = [a for a in itertools.product(range(-4, 5), repeat=3) if a != (0, 0, 0) and T.dot(a, U) == 0]
third = 0
pairs = 0
for a1 in lines:
    for a2 in lines:
        if T.cross(a1, a2) == (0, 0, 0):
            continue
        pairs += 1
        third += 4 * T.dot(a1, a2) ** 2 == T.dot(a1, a1) * T.dot(a2, a2)
print(f"    (i) whole-number lines across (2,1,1): {len(lines)}; pairs not along one line: {pairs:,d}; "
      f"pairs whose two half turns add up to a third or two thirds of a turn: {third}")
ok9 = third == 0 and pairs > 0
tried = dis = bad = backs = 0
for n in range(2, 6):
    for rest in itertools.product(T.V, repeat=n - 1):
        r = (U,) + rest
        if T.points_of(list(r))[1] != (0, 0, 0):
            continue
        tried += 1
        backs += any(w == T.neg(v) for v, w in T.turns_of(list(r)))
        q = product_q(r)
        k = T.cross(q[1:], U)
        b = F(q[1], U[0])
        if k != (0, 0, 0) or b.denominator != 1 or (q[0] == 0 and b == 0) or (b != 0 and q[0] * q[0] == 2 * b * b):
            bad += 1
        dis += closes_q(r) != T.closes_as_tape(list(r))
print(f"    (ii) closed runs of 2 to 5 steps, anything allowed: {tried:,d} ({backs:,d} with a straight back); "
      f"product not of the form (a, b x first step), or a third: {bad}; its test and ours disagree: {dis}")
ok9 &= bad == 0 and dis == 0 and backs > 0
held("R9", ok9)

# ----------------------------------------------------------------------------- R10
print("R10  its arithmetic on weights (measured values as it quotes them)")
PART, COIL = D("0.4332"), D("6.9315")
ok10 = True


def same(got, said, places="0.0001"):
    return got.quantize(D(places)) == D(said).quantize(D(places))


ok10 &= 16 * PART == D("6.9312") and 134 * COIL == D("928.821") and 67 * COIL == D("464.4105")
print(f"    16 parts = {16 * PART} MeV against the 6.9315 given for a coil: {COIL - 16 * PART} MeV apart; "
      f"134 coils {134 * COIL}; 67 coils {67 * COIL}")
MEAS = {"charged pion": D("139.57039"), "neutral pion": D("134.9768"), "proton": D("938.27208943"),
        "neutron": D("939.5654219")}
ROWS = [  # name, measured key, parts, its reading A (count, weight, error), its reading B
    ("charged pion, up with anti-down", "charged pion", 13, (20, "144.2616", "4.6912"), (19, "137.3301", "-2.2403")),
    ("neutral pion, up with anti-up", "neutral pion", 8, (18, "128.2326", "-6.7442"), (19, "135.1641", "0.1873")),
    ("neutral pion, down with anti-down", "neutral pion", 18, (18, "132.5646", "-2.4122"), (18, "132.5646", "-2.4122")),
    ("proton", "proton", 17, (135, "943.1169", "4.8448"), (134, "936.1854", "-2.0867")),
    ("neutron", "neutron", 22, (135, "945.2829", "5.7175"), (134, "938.3514", "-1.2140")),
]
print("    particle                            curls, MeV   whole turns of one parity: count, weight, off    any count: count, weight, off")
for name, key, parts, ra, rb in ROWS:
    base = parts * PART
    k = 3 if key in ("proton", "neutron") else 2

    def nearest(allowed):
        best = min(allowed, key=lambda n: abs(base + n * COIL - MEAS[key]))
        return best, base + best * COIL, base + best * COIL - MEAS[key]

    na = nearest([n for n in range(0, 400) if (n + k) % 2 == 0])
    nb = nearest(range(0, 400))
    print(f"    {name:34s}  {base:9}   {na[0]:4d}  {na[1]:9}  {na[2]:+.4f}                  {nb[0]:4d}  {nb[1]:9}  {nb[2]:+.4f}")
    ok10 &= na[0] == ra[0] and same(na[1], ra[1]) and same(na[2], ra[2])
    ok10 &= nb[0] == rb[0] and same(nb[1], rb[1]) and same(nb[2], rb[2])
n_n = (MEAS["neutron"] - 22 * PART) / COIL
gap = 5 * PART - D("1.2933325")
print(f"    coils a neutron asks for: {n_n:.4f} (it gives 134.1751); neutron less proton by the ladder "
      f"{5 * PART} MeV against 1.2933325 measured: {gap} apart (it gives 0.8726675)")
ok10 &= same(n_n, "134.1751") and gap == D("0.8726675")
SPLITS = [("rho and pion", "775.11", "139.57039", "635.54", "91.69", "0.581"),
          ("K* and K", "891.88", "493.677", "398.20", "57.45", "0.552"),
          ("D* and D", "2010.26", "1869.55", "140.71", "20.30", "0.546"),
          ("B* and B", "5324.7", "5279.41", "45.29", "6.53", "0.480"),
          ("delta and proton", "1232", "938.27209", "293.73", "42.38", None)]
for name, hi, lo, diff, coils, sq in SPLITS:
    d = D(hi) - D(lo)
    c = d / COIL
    s = (D(hi) ** 2 - D(lo) ** 2) / D(1000000)
    print(f"    {name:18s} {d:9.2f} MeV = {c:6.2f} coils; squares apart {s:.3f} GeV squared")
    ok10 &= same(d, diff, "0.01") and same(c, coils, "0.01") and (sq is None or same(s, sq, "0.001"))
held("R10", ok10)

print(f"\n{sum(results)} of {len(results)} checks held. A look: it can kill, not crown.")
