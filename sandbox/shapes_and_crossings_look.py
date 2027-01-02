"""31 December 2026 (UTC): the eight against the 24, as shapes; and whether steps can cross

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed): "What is the biggest gap to a prediction? Are there more gaps
w 8 or 24 steps to consider?"

WHY. Earlier this day `rings_on_24_look.py` counted the loops that close as tape through one given step:
2, 4, 0, 0, 0 and 102 at three to eight steps by the code's eight ways on, and 2, 52, 58, 1,976, 8,750 and
154,134 by her 24. Many of those are one shape turned, mirrored, moved or run backward. How many different
shapes close is the fairer count of what the 24 add. And one thing was left untested by the handover
(G-10) and by this day's looks: whether two steps of a loop can pass through each other between lattice
points. With 24 ways on there are more pairs of directions that might.

HOW A SHAPE IS COUNTED. Two loops are one shape if a rotation of the cube, a mirror, a move or running the
loop backward takes one to the other. A shape and its mirror image are counted as one (by her word of this
day an antiparticle is the mirror image of its particle); how many shapes are their own mirror image is
counted beside.

CHECKS, written before the run
  S0  Reproduce first: the loops that close through one step number what `rings_on_24_look.py` run 2
      found, for the eight and for the 24, at three to eight steps. (Could fail.)
  S1  The shapes account for the loops: adding, over the shapes, (the number of ways the shape can lie) x
      (the number of different step directions it uses) / 24 gives back the number of loops through one
      step. (Could fail: it tests the sorting into shapes.)
  X1  OUR GUESS: two steps between points of one color never meet away from a lattice point, for any two
      of the 24 directions, unless they lie along one line. (Could fail. Worked by hand for one pair
      only: the steps (2, 1, 1) and (2, 1, -1) cross at their middles only if they start on points of
      different color.)
  Counts with no guess: shapes by number of steps, for the eight and the 24; how many are their own
  mirror image; how many hold a tight turn; and, if X1 fails, how many closing loops have two steps that
  cross.

ADDED AFTER RUN 1 (run 1, to six steps, kept as it came: X1 FAILED, steps can cross)
  X2  Which steps cross (counts), and one check: when two crossing steps have one step color, they are the
      two diagonals of one two-cube box that join points of one point color, and they cross at the box's
      middle. (Could fail.)
  X3  A second way of finding crossings: by the least distance between two steps as line segments, in
      decimals, on every closing loop of up to 6 steps. It must flag the same loops. (Could fail.)
  Counts: closing loops with two steps that cross, for the eight and the 24; shapes with none; and which
  of the handover's eight example rings (R-1 to R-8, none beyond six coils) cross themselves.

LIMITS KEPT. Loops of up to 8 steps. Nothing here touches the rings of 7 to 14 coils.
"""
import collections
import itertools
import json
import math
import os
import sys
import time
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

MAXN = int(sys.argv[1]) if len(sys.argv) > 1 else 8
U = (2, 1, 1)
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


# ----------------------------------------------------------------------------- X1: can two steps cross?
print("X1  can two steps meet away from a lattice point?")
CROSS = set()  # (v, w, d): a step v from p and a step w from p + d meet strictly inside both
by_color = collections.Counter()
examples = {}
R = range(-4, 5)
for v in T.V:
    for w in T.V:
        if w == v or w == T.neg(v):
            continue
        n = T.cross(v, w)
        nn = T.dot(n, n)
        for d in itertools.product(R, R, R):
            if T.dot(d, n) != 0:
                continue
            s = F(T.dot(T.cross(d, w), n), nn)
            t = F(T.dot(T.cross(d, v), n), nn)
            if 0 < s < 1 and 0 < t < 1:
                same = (d[0] + d[1] + d[2]) % 2 == 0
                by_color[same] += 1
                if same:
                    CROSS.add((v, w, d))
                examples.setdefault(same, (v, w, d, s, t))
print(f"  pairs of directions not along one line: {24 * 22}; starting points tried: every one within 4 each way")
print(f"  crossings between steps from points of one color: {by_color[True]}; from points of different color: {by_color[False]}")
for same in (True, False):
    if same in examples:
        v, w, d, s, t = examples[same]
        print(f"    for example ({'one color' if same else 'different colors'}): the step {v} from (0, 0, 0) and the step {w} "
              f"from {d} meet {s} and {t} of the way along")
# along one line: two steps overlap only if they are the same diagonal (d = 0 or end to end), since a step
# has no lattice point inside it (the whole numbers 2, 1, 1 share no factor)
held("X1", by_color[True] == 0)

print("X2  which steps cross (added after run 1)")
kinds = collections.Counter()
ok_x2 = True
for v, w, d in CROSS:
    n = T.cross(v, w)
    nn = T.dot(n, n)
    s = F(T.dot(T.cross(d, w), n), nn)
    t = F(T.dot(T.cross(d, v), n), nn)
    same_color = T.color(v) == T.color(w)
    kinds[(same_color, T.dot(v, w), tuple(sorted((s, t))))] += 1
    if same_color:
        corners = [(0, 0, 0), v, d, T.add(d, w)]
        spans = sorted(max(c[k] for c in corners) - min(c[k] for c in corners) for k in range(3))
        ok_x2 &= spans == [1, 1, 2] and s == t == F(1, 2)
print("    step colors   dot of the two steps   they meet at (parts of the way along)   cases")
for (same_color, dd, st), cnt in sorted(kinds.items(), reverse=True):
    print(f"    {'the same' if same_color else 'different':11s}   {dd:20d}   {str(st[0]) + ' and ' + str(st[1]):37s}   {cnt}")
print("  with one step color: the two diagonals of one two-cube box that join points of one point color,")
print("  crossing at the box's middle")
held("X2", ok_x2 and len(CROSS) > 0)

# ----------------------------------------------------------------------------- the search (as rings_on_24_look.py)
def half_walks(first, m, nxt):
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
        for w in nxt[seq[-1]]:
            q = T.add(p, w)
            if q not in seen:
                seq.append(w)
                rec(q)
                seq.pop()
        seen.discard(p)
        pts.pop()

    rec(first)
    return out


def closed_runs(n, nxt, pair_ok):
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in T.V:
        for seq, d, pts in half_walks(w, m, nxt):
            second[d].append((seq, pts))
    for seq1, d, pts1 in half_walks(U, h, nxt):
        s1 = set(pts1)
        for seq2, pts2 in second.get(T.neg(d), ()):
            if not pair_ok(seq1[-1], seq2[0]) or not pair_ok(seq2[-1], U):
                continue
            for p in pts2:
                if (d[0] + p[0], d[1] + p[1], d[2] + p[2]) in s1:
                    break
            else:
                yield seq1 + seq2


ANY = lambda a, b: b != T.neg(a)  # noqa: E731
CODE = lambda a, b: (a, b) in TL.TURN  # noqa: E731

IDX = {v: i for i, v in enumerate(T.V)}
NEGI = [IDX[T.neg(v)] for v in T.V]
NET = {}
for (v, w), (d, size, hand) in T.WAY.items():
    NET[(v, w)] = (hand if size == "A" else 0, hand if size == "B" else 0, hand if size == "C" else 0,
                   1 if size == "half" else 0)
TIGHT = {(IDX[v], IDX[w]) for (v, w), k in T.WAY.items() if k[0] == 5}

SYMS = []  # the cube's 48 symmetries as rearrangements of the 24 steps, with whether each is a rotation
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1, -1), repeat=3):
        m = [[0] * 3 for _ in range(3)]
        for i in range(3):
            m[i][perm[i]] = signs[i]
        m = tuple(tuple(r) for r in m)
        SYMS.append(([IDX[T.apply(m, v)] for v in T.V], m in T.ROTS))


def closes(steps):
    a = b = c = half = 0
    for i in range(len(steps)):
        da, db, dc, dh = NET[(steps[i - 1], steps[i])]
        a += da
        b += db
        c += dc
        half += dh
    return a == 0 and b == 0 and c == 0 and half % 2 == 0


def min_rot(seq):
    n = len(seq)
    dd = seq + seq
    return min(dd[i:i + n] for i in range(n))


def back(seq):
    return tuple(NEGI[s] for s in reversed(seq))


def orbit(seq, rotations_only):
    out = set()
    for perm, is_rot in SYMS:
        if rotations_only and not is_rot:
            continue
        a = tuple(perm[s] for s in seq)
        out.add(min_rot(a))
        out.add(min_rot(back(a)))
    return out


def crossing_steps(seq):
    """Does the loop have two steps that meet away from a lattice point? (Only looked at if X1 fails.)"""
    p = (0, 0, 0)
    starts = []
    for s in seq:
        starts.append(p)
        p = T.add(p, T.V[s])
    n = len(seq)
    for i in range(n):
        for j in range(n):
            if i != j:
                d = tuple(starts[j][k] - starts[i][k] for k in range(3))
                if (T.V[seq[i]], T.V[seq[j]], d) in CROSS:
                    return True
    return False


def seg_dist(p1, q1, p2, q2):
    """The least distance between the segments p1-q1 and p2-q2 (decimals; the standard clamped form)."""
    d1 = [q1[k] - p1[k] for k in range(3)]
    d2 = [q2[k] - p2[k] for k in range(3)]
    r = [p1[k] - p2[k] for k in range(3)]
    a, e, f = sum(x * x for x in d1), sum(x * x for x in d2), sum(d2[k] * r[k] for k in range(3))
    c = sum(d1[k] * r[k] for k in range(3))
    b = sum(d1[k] * d2[k] for k in range(3))
    den = a * e - b * b
    s = min(1.0, max(0.0, (b * f - c * e) / den)) if den > 1e-12 else 0.0
    t = (b * s + f) / e
    if t < 0.0:
        t, s = 0.0, min(1.0, max(0.0, -c / a))
    elif t > 1.0:
        t, s = 1.0, min(1.0, max(0.0, (b - c) / a))
    return math.dist([p1[k] + s * d1[k] for k in range(3)], [p2[k] + t * d2[k] for k in range(3)])


def crossing_by_distance(seq):
    p = (0, 0, 0)
    pts = []
    for s in seq:
        pts.append(p)
        p = T.add(p, T.V[s])
    n = len(seq)
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue  # neighbors round the loop share a point
            if seg_dist(pts[i], pts[(i + 1) % n], pts[j], pts[(j + 1) % n]) < 1e-9:
                return True
    return False


ok_x3 = True
n_x3 = 0
EXPECT = {"the code's eight": {3: 2, 4: 4, 5: 0, 6: 0, 7: 0, 8: 102},
          "her 24": {3: 2, 4: 52, 5: 58, 6: 1976, 7: 8750, 8: 154134}}
table = {}
ok0 = ok1 = True
for name, nxt, pair_ok in (("the code's eight", TL.NEXT, CODE), ("her 24", T.NEXT24, ANY)):
    for n in range(3, MAXN + 1):
        t0 = time.time()
        loops = set()
        for steps in closed_runs(n, nxt, pair_ok):
            if closes(steps):
                loops.add(min_rot(tuple(IDX[s] for s in steps)))
        ok0 &= len(loops) == EXPECT[name][n]
        seen = set()
        shapes = []  # (one loop of the shape, ways it can lie, different directions used, own mirror image?)
        for lp in sorted(loops):
            if lp in seen:
                continue
            full = orbit(lp, False)
            rot = orbit(lp, True)
            seen |= full
            shapes.append((lp, len(full), len(set(lp)), len(rot) == len(full)))
        back_again = sum(F(ways * dirs, 24) for _, ways, dirs, _ in shapes)
        ok1 &= back_again == len(loops)
        tight = sum(1 for lp, _, _, _ in shapes if any((lp[i - 1], lp[i]) in TIGHT for i in range(n)))
        crossed = sum(1 for lp in loops if crossing_steps(lp)) if CROSS else 0
        clear = sum(1 for lp, _, _, _ in shapes if not crossing_steps(lp))
        if n <= 6:
            for lp in loops:
                n_x3 += 1
                ok_x3 &= crossing_by_distance(lp) == crossing_steps(lp)
        table[(name, n)] = (len(loops), len(shapes), sum(1 for s in shapes if s[3]), tight, crossed, clear)
        print(f"  {name}, {n} steps: {len(loops)} loops, {len(shapes)} shapes, {time.time() - t0:.0f} s", flush=True)

print("S0  the loops that close through one step are those of rings_on_24_look run 2")
held("S0", ok0)
print("S1  the shapes account for the loops")
held("S1", ok1)

print("X3  crossings found a second way, by the least distance between steps (added after run 1)")
print(f"  closing loops of up to 6 steps looked at: {n_x3}")
held("X3", ok_x3 and n_x3 > 0)

print("loops that close as tape, as shapes (a shape and its mirror image counted as one)")
print("  'own mirror' = a turn of the lattice, or running it backward, takes the shape to its mirror image")
print("           the code's eight                                         her 24")
print("  steps    loops   cross   shapes   not crossing   own mirror        loops    cross   shapes   not crossing   "
      "own mirror   hold a tight turn")
tot = collections.Counter()
for n in range(3, MAXN + 1):
    e = table[("the code's eight", n)]
    f = table[("her 24", n)]
    for key, row in (("e", e), ("f", f)):
        tot[key] += row[1]
        tot[key + "clear"] += row[5]
    print(f"  {n:5d}  {e[0]:7d}  {e[4]:6d}  {e[1]:7d}  {e[5]:13d}  {e[2]:11d}      {f[0]:7d}  {f[4]:7d}  {f[1]:7d}  "
          f"{f[5]:13d}  {f[2]:11d}   {f[3]:17d}")
print(f"  shapes in all, 3 to {MAXN} steps: {tot['e']} by the code's eight ({tot['eclear']} with no crossing), "
      f"{tot['f']} by her 24 ({tot['fclear']} with no crossing)")

print("the handover's example rings: do two of their steps cross?")
with open(os.path.join(HAND, "geometry.json"), encoding="utf-8") as fh:
    rings = json.load(fh)["example_rings"]
for r in rings:
    seq = tuple(IDX[tuple(st)] for st in r["steps"])
    a, b = crossing_steps(seq), crossing_by_distance(seq)
    assert a == b
    print(f"    {r['id']}  {len(seq):3d} steps  {'CROSSES ITSELF' if a else 'no crossing':14s}  {r['note'][:80]}")

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held. A look: it can kill, not crown.")
