"""31 December 2026 (UTC): is the path's own turning the published writhe?

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed): "Does the point that I bring in match public physics? It seems
pretty straightforward so I'm sure somebody else had thought of it. What about those braided ribbon guys?"
The point is the one in the draft reply to the paper's author: a closed loop with twists in thirds closes
only when they add up to whole turns.

WHAT IS LOOKED AT. The record says, from memory and marked to verify (`HYPOTHESIS.md`, "A quark with an
antiquark on one loop", "In print"): the published rule for a closed ribbon is that its twist and its
writhe add to a whole number (Calugareanu, White, Fuller), and "the turn by which the plain folds bring
the tape back is the writhe's part of a turn". The writhe is a number a closed curve has from its shape
alone: the average, over every direction one can look from, of its crossings counted with sign. If the
record's sentence is right, her closing rule is that published rule on this lattice, and what the closing
proof adds is a fact about these paths: their writhe is never a third or two thirds away from a whole
number.

HOW. Rings from the step (2, 1, 1) on all 24 ways on (the search of `ring_counts_two_ways_look.py`),
leaving out rings in which two steps touch or cross, where the writhe is not defined. The path's own
turning is worked with decimals straight from the definition (plain folds, the least rotation at each way
on), not from `tape24`'s nets. The writhe is worked two ways: as the sum over pairs of steps of the solid
angle one step is seen under from the other (each a four-cornered patch on the sphere, split into two
triangles; van Oosterom and Strackee's formula for a triangle), and, for a few rings, by adding up the
defining double sum directly on a fine grid (Gauss's formula).

CHECKS, written before the run
  V1  Reproduce first. The two ways of working the writhe agree to 1e-3 on 40 rings of six steps taken
      evenly through the list, at least five of them with a writhe that is not zero, with one choice of
      sign for the solid angle kept throughout; and every ring of three or four
      steps has writhe 0, as the record's sheet of 30 October has it
      (`docs/design/twist_curl_relations_2026-10-30.md`, E3). (Could fail.)
  V2  OUR CLAIM, FROM MEMORY UNTIL NOW: for every ring of 3 to N steps the path's own turning, in turns,
      and the writhe differ by a whole number, with one sign for all rings (the turning is the writhe, or
      it is minus the writhe), to 1e-7. (Could fail.)
  V3  So a ring closes as tape (`tape24.closes_as_tape`) exactly when its writhe is a whole number, and no
      ring's writhe is a third or two thirds away from a whole number, to 1e-7. (Could fail; given V2 it
      follows from the closing proof.)
  Counts with no guess: which whole numbers the writhe of a closing ring takes, by number of steps; the
  largest writhe by number of steps (the sheet of 30 October has 1.000 at five and 1.564 at six, on a
  set of loops that may not be this one).

Argument: N, the largest number of steps (default 6; 7 takes a few minutes).
"""
import collections
import math
import os
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
U = (2, 1, 1)
TOL = 1e-7
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def norm(a):
    return math.sqrt(T.dot(a, a))


# ----------------------------------------------------------------------------- rings (as in ring_counts_two_ways_look)
def half_walks(first, m):
    out = []
    pts = [(0, 0, 0)]
    seen = {(0, 0, 0)}
    seq = [first]

    def rec(p):
        if len(seq) == m:
            out.append((tuple(seq), p, tuple(pts)))
            return
        seen.add(p)
        pts.append(p)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(p, w)
            if q not in seen:
                seq.append(w)
                rec(q)
                seq.pop()
        seen.discard(p)
        pts.pop()

    rec(first)
    return out


def closed_runs(n):
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in T.V:
        for seq, d, pts in half_walks(w, m):
            second[d].append((seq, pts))
    for seq1, d, pts1 in half_walks(U, h):
        s1 = set(pts1)
        for seq2, pts2 in second.get(T.neg(d), ()):
            if seq2[0] == T.neg(seq1[-1]) or U == T.neg(seq2[-1]):
                continue
            for p in pts2:
                if (d[0] + p[0], d[1] + p[1], d[2] + p[2]) in s1:
                    break
            else:
                yield seq1 + seq2


# ----------------------------------------------------------------------------- do two steps touch or cross? (whole numbers)
def touch(p1, d1, p3, d2):
    """Do the segments p1 + s d1 and p3 + t d2 (s, t from 0 to 1) share a point? Whole-number arithmetic."""
    r = sub(p3, p1)
    n = T.cross(d1, d2)
    nn = T.dot(n, n)
    if nn == 0:  # parallel
        if T.cross(r, d1) != (0, 0, 0):
            return False
        a = T.dot(r, d1)
        b = a + T.dot(d2, d1)
        lo, hi = min(a, b), max(a, b)
        return hi >= 0 and lo <= T.dot(d1, d1)
    if T.dot(r, n) != 0:
        return False
    s = T.dot(T.cross(r, d2), n)
    t = T.dot(T.cross(r, d1), n)
    return 0 <= s <= nn and 0 <= t <= nn


def self_touching(steps, pts):
    n = len(steps)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            if touch(pts[i], steps[i], pts[j], steps[j]):
                return True
    return False


# ----------------------------------------------------------------------------- the path's own turning, from the definition
def rot(u, k, ang):
    kn = norm(k)
    k = (k[0] / kn, k[1] / kn, k[2] / kn)
    c, s = math.cos(ang), math.sin(ang)
    kxu = T.cross(k, u)
    kd = T.dot(k, u)
    return tuple(u[i] * c + kxu[i] * s + k[i] * kd * (1 - c) for i in range(3))


def turning(steps):
    """The turn, in turns, by which the plain folds bring the tape back round the closed run."""
    v1 = steps[0]
    u0 = T.cross(v1, (0, 0, 1))
    un = norm(u0)
    u0 = tuple(x / un for x in u0)
    u = u0
    n = len(steps)
    for i in range(n):
        v, w = steps[i], steps[(i + 1) % n]
        if v != w:
            u = rot(u, T.cross(v, w), math.acos(T.dot(v, w) / 6))
    return math.atan2(T.dot(T.cross(u0, u), v1) / math.sqrt(6), T.dot(u, u0)) / (2 * math.pi)


# ----------------------------------------------------------------------------- the writhe
def tri(a, b, c):
    """The solid angle of the triangle of directions a, b, c, with sign (van Oosterom and Strackee)."""
    la, lb, lc = norm(a), norm(b), norm(c)
    num = T.dot(a, T.cross(b, c))
    den = la * lb * lc + T.dot(a, b) * lc + T.dot(b, c) * la + T.dot(c, a) * lb
    return 2 * math.atan2(num, den)


def pair_angle(p1, p2, p3, p4):
    """The solid angle, with sign, swept by the lines from a point of step p1p2 to a point of step p3p4."""
    a, b, c, d = sub(p3, p1), sub(p4, p1), sub(p4, p2), sub(p3, p2)
    return tri(a, b, c) + tri(a, c, d)


def writhe(steps, pts):
    n = len(steps)
    tot = 0.0
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            tot += pair_angle(pts[i], pts[(i + 1) % n], pts[j], pts[(j + 1) % n])
    return SIGN * tot / (2 * math.pi)


def writhe_direct(steps, pts, m=120):
    """Gauss's double sum added up on a grid: (1 / 4 pi) sum of (dr1 x dr2) . (r1 - r2) / |r1 - r2|^3."""
    n = len(steps)
    tot = 0.0
    for i in range(n):
        for j in range(n):
            if i == j or (i - j) % n in (1, n - 1):
                continue
            cr = T.cross(steps[i], steps[j])
            for a in range(m):
                s = (a + 0.5) / m
                r1 = (pts[i][0] + s * steps[i][0], pts[i][1] + s * steps[i][1], pts[i][2] + s * steps[i][2])
                for b in range(m):
                    t = (b + 0.5) / m
                    dx = r1[0] - pts[j][0] - t * steps[j][0]
                    dy = r1[1] - pts[j][1] - t * steps[j][1]
                    dz = r1[2] - pts[j][2] - t * steps[j][2]
                    tot += (cr[0] * dx + cr[1] * dy + cr[2] * dz) / (dx * dx + dy * dy + dz * dz) ** 1.5
    return tot / (m * m) / (4 * math.pi)


def near_whole(x):
    return abs(x - round(x)) < TOL


# ----------------------------------------------------------------------------- V1
print("V1  the writhe worked two ways, and the rings of three and four steps")
SIGN = 1
clean = []
for steps in closed_runs(6):
    pts, _ = T.points_of(steps)
    if not self_touching(steps, pts):
        clean.append((steps, pts))
sample = clean[:: len(clean) // 40][:40]
direct = [writhe_direct(s, p) for s, p in sample]
plus = [writhe(s, p) for s, p in sample]
worst_plus = max(abs(a - b) for a, b in zip(direct, plus))
worst_minus = max(abs(a + b) for a, b in zip(direct, plus))
SIGN = 1 if worst_plus <= worst_minus else -1
worst = min(worst_plus, worst_minus)
print(f"    40 rings of six steps: largest difference between the two ways {worst:.2e} (sign of the solid angle: {SIGN:+d});")
print(f"    their writhes run from {min(direct):+.4f} to {max(direct):+.4f}, {sum(1 for x in direct if abs(x) > 1e-6)} of them not zero")
small = []
for n in (3, 4):
    for steps in closed_runs(n):
        pts, _ = T.points_of(steps)
        if not self_touching(steps, pts):
            small.append(abs(writhe(steps, pts)))
print(f"    rings of three and four steps: {len(small)}, largest writhe {max(small):.1e}")
held("V1", worst < 1e-3 and max(small) < TOL and sum(1 for x in direct if abs(x) > 1e-6) >= 5)
print()

# ----------------------------------------------------------------------------- V2, V3
print("V2, V3  the path's own turning against the writhe, ring by ring")
print("  steps     rings   touch or cross   compared   turning - writhe whole   turning + writhe whole   closing   writhe whole   a third off   largest |writhe|")
all_minus = all_plus = True
v3 = True
whole_values = {}
for n in range(3, NMAX + 1):
    t0 = time.time()
    rings = touching = compared = minus_ok = plus_ok = closing = whole = third = 0
    big = 0.0
    vals = collections.Counter()
    for steps in closed_runs(n):
        rings += 1
        pts, _ = T.points_of(steps)
        if self_touching(steps, pts):
            touching += 1
            continue
        compared += 1
        th = turning(steps)
        wr = writhe(steps, pts)
        big = max(big, abs(wr))
        minus_ok += near_whole(th - wr)
        plus_ok += near_whole(th + wr)
        cl = T.closes_as_tape(steps)
        wh = near_whole(wr)
        closing += cl
        whole += wh
        if cl != wh:
            v3 = False
        if near_whole(3 * wr) and not wh:
            third += 1
            v3 = False
        if cl:
            vals[round(wr)] += 1
    all_minus &= minus_ok == compared
    all_plus &= plus_ok == compared
    whole_values[n] = vals
    print(f"  {n:5d}   {rings:7,d}   {touching:14,d}   {compared:8,d}   {minus_ok:22,d}   {plus_ok:22,d}   {closing:7,d}   {whole:12,d}   {third:11,d}   {big:16.4f}"
          f"   ({time.time() - t0:.0f} s)", flush=True)
held("V2", all_minus or all_plus)
if all_minus or all_plus:
    which = "the writhe" if all_minus and not all_plus else ("minus the writhe" if all_plus and not all_minus else "either (every writhe was a whole or half number)")
    print(f"      up to whole turns, the path's own turning is {which}")
held("V3", v3)
print()
print("The writhe of the rings that close as tape (a whole number each): how many rings take each value")
for n in range(3, NMAX + 1):
    print(f"  {n} steps: " + ", ".join(f"{k:+d}: {v:,d}" for k, v in sorted(whole_values[n].items())))
print()
print(f"{sum(ok for _, ok in results)} of {len(results)} checks held. A look: it can kill, not crown.")
