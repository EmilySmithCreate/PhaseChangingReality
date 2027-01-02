"""31 December 2026 (UTC): her eight ways on are the eight cubes round a point (hers)

A LOOK, not a result (rule 16). It can kill, not crown.

HER WORDS (31 December 2026, UTC, typing fixed; as typed in the notebook), to our question "is 'reversing
and back where it came' one of your eight ways on?": "Yes: imagine a point in the middle of four cubes
with another four cubes on top that point can go on a box diagonal to any of those eight cubes. Each cube
3 way angle is part of 3 boxes, up, right, and left."
And of 28 December: "imagine a piece of tape arriving in a corner, sticky side up. there are 8 different
options of directions it can go on and still be on a box diagonal path, including reversing and back
where it came."

HOW IT IS READ (ours, hers to correct). Her eight are the eight cubes that meet at a point. The corner of
each cube at that point belongs to three two-cube boxes, one pointing each way (up, right, left: the
three step colors), so a path at a point has eight cubes to go into and three boxes in each: 24 ways on,
which is every step of the lattice, the way back along the same diagonal among them.
The code's eight (the handover's G-4: the last step turned a third of the way round one of the four
poles) are a different eight. Every count in the record so far uses the code's eight.

WHAT IT USES
  The handover's lattice and code, unchanged (`docs/handoffs/geometry_handover_2026-12-31/
  tape_lattice.py`): the 24 steps, the code's eight turns, the plain fold, the rigid carry, the angles A
  and B. The record's G-7 and G-8: at a turn the tape's end is turned by the difference between the
  rigid carry and the plain fold; round a closed run the rigid carries bring the tape back unturned.

CHECKS, written before the run
  E1  Eight cubes times three boxes is the 24 steps: each cube holds one step of each color, and each
      color has one step into each cube. (Arithmetic.)
  E2  From an arriving step, the code's eight go into four of the eight cubes, two into each, always
      with a change of color, never into the cube the tape came from and never straight on. The eight
      steps of the arriving color go one into each cube, straight on and straight back among them. The
      eight left over change color and go into the other four cubes, the cube it came from among them.
      (Could fail: worked by hand for the step (2, 1, 1) before the run.)
  E3  For any two steps exactly one of the cube's 24 rotations takes the first to the second, so the
      rigid carry has one meaning for every way on. For the code's eight it is the third of a turn about
      a pole, and the tape's end turns by nothing, A or B (the handover's G-7). (Could fail.)
  E4  The handover's G-8 goes over to every way on but straight back: round every closed run in a
      2 x 2 x 2 box the plain folds bring the tape back turned by minus the sum of the end turns, to
      1e-9 of a turn. (Could fail. Straight back is left out: its plain fold is not one rotation, any
      axis across the step will do.)
  E5  Counts with no guess: the table of the 24 ways on (cube, color, bend of the path, turn of the
      tape's end); and of the closed runs in one 2 x 2 x 3 box that visit no point twice, by any way on,
      how many bring the tape back turned by a whole number of thirds, so that twists in thirds can
      close it, and how many by nothing at all. Numerical, to 1e-9 of a turn, with the nearest miss
      printed.

ADDED AFTER RUN 1 (run 1 kept as it came)
  E6  The closing rule on all 24 ways on (straight back apart). The three sizes of turning that are not
      nothing or half a turn are the angles of the unit numbers (-5 + 4s)/11, (1 + 2s)/5 and (5 + 2s)/7,
      with s x s = -6. A product of whole powers of the three is 1 or -1 only when all three powers are
      zero: checked by exact arithmetic for every set of powers from -12 to 12. (Could fail. The reason
      for every size, in outline: remainders on division by 11, then 5, then 7, as in the record's
      proof for the first two.) A third of a turn is not a number of this kind at all, so a closed run
      whose tape comes back by a whole number of thirds comes back by nothing.
  E7  So in the 2 x 2 x 3 box a closed run closes as tape exactly when its three nets (right-handed less
      left-handed turns of each size) are all zero and its half turns are even in number. (Could fail:
      checked on all 196,674.)
"""
import collections
import itertools
import math
import os
import sys

import networkx as nx

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def cube_of(v):
    return tuple(1 if c > 0 else -1 for c in v)


def rotations():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = [[0] * 3 for _ in range(3)]
            for i in range(3):
                m[i][perm[i]] = signs[i]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            if det == 1:
                out.append(tuple(tuple(r) for r in m))
    return out


ROTS = rotations()


def apply(m, x):
    return tuple(sum(m[i][j] * x[j] for j in range(3)) for i in range(3))


def rot_name(m):
    tr = m[0][0] + m[1][1] + m[2][2]
    return {3: "none", 0: "a third of a turn about a pole", 1: "a quarter turn about an axis",
            -1: "a half turn"}[tr]


print("E1  eight cubes, three boxes in each")
by_cube = collections.defaultdict(list)
for v in TL.V:
    by_cube[cube_of(v)].append(v)
ok1 = len(by_cube) == 8 and all(sorted(TL.color(v) for v in vs) == ["x", "y", "z"] for vs in by_cube.values())
by_color = collections.defaultdict(set)
for v in TL.V:
    by_color[TL.color(v)].add(cube_of(v))
ok1 = ok1 and all(len(c) == 8 for c in by_color.values()) and len(TL.V) == 24
print(f"  cubes {len(by_cube)}, steps in each {sorted(len(x) for x in by_cube.values())}, steps in all {len(TL.V)}")
held("E1", ok1)

print("E2  the code's eight, the eight of the arriving color, and the eight left over")
ok2 = True
for v in TL.V:
    came_from = tuple(-c for c in cube_of(v))
    code = set(TL.NEXT[v])
    same = {w for w in TL.V if TL.color(w) == TL.color(v)}
    rest = set(TL.V) - code - same
    code_cubes = collections.Counter(cube_of(w) for w in code)
    rest_cubes = collections.Counter(cube_of(w) for w in rest)
    ok2 &= len(code) == 8 and len(code_cubes) == 4 and set(code_cubes.values()) == {2}
    ok2 &= came_from not in code_cubes and v not in code and all(TL.color(w) != TL.color(v) for w in code)
    ok2 &= len(same) == 8 and len({cube_of(w) for w in same}) == 8 and v in same and tuple(-c for c in v) in same
    ok2 &= len(rest) == 8 and len(rest_cubes) == 4 and came_from in rest_cubes
    ok2 &= not (set(code_cubes) & set(rest_cubes)) and all(TL.color(w) != TL.color(v) for w in rest)
held("E2", ok2)

print("E3  one rotation of the cube for each way on; the tape's end at each")
ok3 = True
END = {}
for v in TL.V:
    f = TL._frame(v)
    for w in TL.V:
        gs = [m for m in ROTS if apply(m, v) == w]
        ok3 &= len(gs) == 1
        if w == tuple(-c for c in v):
            continue
        if w == v:
            END[(v, w)] = 0.0
            continue
        END[(v, w)] = math.degrees(TL._angle_about(w, TL.plain_fold(v, w, f), apply(gs[0], f)))
for v in TL.V:
    for r in range(8):
        ok3 &= abs(END[(v, TL.T[r][v])] - TL.tape_end_turn_degrees(v, r)) < 1e-9
held("E3", ok3)

v0 = (2, 1, 1)
print(f"  the 24 ways on from the step {v0}, which arrived out of the cube (-1, -1, -1):")
print("    next step       cube            color  path bends  tape's end turns   which eight            rigid carry")
rows = []
for w in TL.V:
    cosb = TL.dot(v0, w) / 6
    bend = math.degrees(math.acos(max(-1.0, min(1.0, cosb))))
    which = ("the code's" if w in TL.NEXT[v0] else "same color" if TL.color(w) == "x" else "left over")
    g = [m for m in ROTS if apply(m, v0) == w][0]
    end = END.get((v0, w))
    rows.append((which, bend, w, end, g))
order = {"the code's": 0, "same color": 1, "left over": 2}
for which, bend, w, end, g in sorted(rows, key=lambda r: (order[r[0]], r[1], r[2])):
    note = ""
    if w == v0:
        note = "  (straight on)"
    if w == tuple(-c for c in v0):
        note = "  (straight back, the same diagonal)"
    end_s = "  not one number" if end is None else f"{end:10.3f} deg"
    print(f"    {str(w):14s}  {str(cube_of(w)):14s}  {TL.color(w):5s}  {bend:8.2f}    {end_s:16s}   {which:10s}             "
          f"{rot_name(g)}{note}")
ends = collections.Counter(round(abs(e), 3) for (a, b), e in END.items() if a == v0)
print(f"  sizes of the end's turn over the 23 (straight back apart): {dict(sorted(ends.items()))}")
print(f"  A = {TL.A_DEG:.3f}, B = {TL.B_DEG:.3f}")


def cycles(a, b, c):
    pts = list(itertools.product(range(a + 1), range(b + 1), range(c + 1)))
    inside = set(pts)
    g = nx.Graph()
    g.add_nodes_from(pts)
    for p in pts:
        for v in TL.V:
            q = TL.add(p, v)
            if q in inside:
                g.add_edge(p, q)
    for cy in nx.simple_cycles(g):
        n = len(cy)
        if n >= 3:
            yield [tuple(cy[(i + 1) % n][k] - cy[i][k] for k in range(3)) for i in range(n)]
    return


def end_sum_turns(steps):
    n = len(steps)
    return sum(END[(steps[i], steps[(i + 1) % n])] for i in range(n)) / 360.0


def frac_dist(x, unit=1.0):
    y = x / unit
    return abs(y - round(y)) * unit


print("E4  round a closed run the tape comes back turned by minus the sum of the end turns (2 x 2 x 2 box)")
worst = 0.0
n222 = 0
for st in cycles(2, 2, 2):
    n222 += 1
    hol = TL.fold_holonomy_turns(st)
    worst = max(worst, frac_dist(hol + end_sum_turns(st)))
print(f"  {n222} closed runs; the largest difference {worst:.2e} of a turn")
held("E4", n222 > 0 and worst < 1e-9)

print("E5  one 2 x 2 x 3 box, any way on: which closed runs can close as tape")
tot = collections.Counter()
thirds = collections.Counter()
nothing = collections.Counter()
code_only = collections.Counter()
straight = collections.Counter()
nearest = 1.0
for st in cycles(2, 2, 3):
    n = len(st)
    tot[n] += 1
    t = end_sum_turns(st)
    d3 = frac_dist(t, 1 / 3)
    if d3 < 1e-9:
        thirds[n] += 1
        if frac_dist(t) < 1e-9:
            nothing[n] += 1
    else:
        nearest = min(nearest, d3)
    if all((st[i], st[(i + 1) % n]) in TL.TURN for i in range(n)):
        code_only[n] += 1
    if any(st[i] == st[(i + 1) % n] for i in range(n)):
        straight[n] += 1
print("  steps   closed runs   back by a whole number of thirds   of those, by nothing   by the code's eight only")
for n in sorted(tot):
    print(f"  {n:5d}   {tot[n]:11d}   {thirds[n]:32d}   {nothing[n]:20d}   {code_only[n]:24d}")
print(f"  in all  {sum(tot.values()):11d}   {sum(thirds.values()):32d}   {sum(nothing.values()):20d}   "
      f"{sum(code_only.values()):24d}")
print(f"  the nearest miss of a whole number of thirds: {nearest * 360:.4f} degrees")
print(f"  closed runs with a straight-on step somewhere: {sum(straight.values())}")
pts223 = 3 * 3 * 4
print(f"  and out and straight back along one diagonal: one for each of the box's diagonals (the tape rule")
print(f"  for that turn is not one number, so these are not in the columns above).")

print("E6  the closing rule on all 24 ways on (added after run 1; exact arithmetic)")
from fractions import Fraction as F  # noqa: E402

Z_C = (F(5, 7), F(2, 7))
ok6 = abs(math.degrees(math.atan2(2 * math.sqrt(6) / 7, 5 / 7)) - 44.415) < 1e-3
ok6 &= abs(math.degrees(math.atan2(4 * math.sqrt(6) / 11, -5 / 11)) - TL.A_DEG) < 1e-9
ok6 &= abs(math.degrees(math.atan2(2 * math.sqrt(6) / 5, 1 / 5)) - TL.B_DEG) < 1e-9
PA = {n: TL._power(TL.Z_A, n) for n in range(-12, 13)}
PB = {n: TL._power(TL.Z_B, n) for n in range(-12, 13)}
PC = {n: TL._power(Z_C, n) for n in range(-12, 13)}
units = []
for a in range(-12, 13):
    for b in range(-12, 13):
        ab = TL._mul(PA[a], PB[b])
        for c in range(-12, 13):
            z = TL._mul(ab, PC[c])
            if z[1] == 0 and abs(z[0]) == 1:
                units.append((a, b, c, int(z[0])))
print(f"  sets of powers from -12 to 12 whose product is 1 or -1: {units}")
ok6 &= units == [(0, 0, 0, 1)]
held("E6", ok6)

print("E7  in the box: closes as tape exactly when the three nets are zero and the half turns are even")
SIZE = {117.036: 0, 78.463: 1, 44.415: 2}
agree = disagree = 0
zero_nets_odd_half = 0
for st in cycles(2, 2, 3):
    n = len(st)
    nets = [0, 0, 0]
    half = 0
    for i in range(n):
        e = END[(st[i], st[(i + 1) % n])]
        m = round(abs(e), 3)
        if m == 180.0:
            half += 1
        elif m != 0.0:
            nets[SIZE[m]] += 1 if e > 0 else -1
    by_nets = nets == [0, 0, 0] and half % 2 == 0
    by_tape = frac_dist(end_sum_turns(st), 1 / 3) < 1e-9
    if nets == [0, 0, 0] and half % 2 == 1:
        zero_nets_odd_half += 1
    if by_nets == by_tape:
        agree += 1
    else:
        disagree += 1
print(f"  agree on {agree} closed runs, disagree on {disagree}; with all three nets zero and an odd number of half turns: "
      f"{zero_nets_odd_half} (those come back turned by half a turn and do not close)")
held("E7", disagree == 0 and agree == 196674)

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held; E5 is counts. A look: it can kill, not crown.")
