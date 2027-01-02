"""31 December 2026 (UTC): do the three angles round each of the eight directions give twist in thirds?

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed; the first six words are ours, quoted by her from the draft
reply to the paper's author): "It doesn't explain why thirds -> dont we use thirds as the 3 angles in each
of 8 directions?"

HOW IT IS READ (ours, hers to correct). At a point there are eight cubes to go into and three boxes in
each (her words of this day: "Each cube 3 way angle is part of 3 boxes"); the three boxes of one cube are
a third of a turn apart round that cube's corner-to-corner line. She asks whether those thirds are the
thirds of twist. We had written that the lattice's third is a way for the path to turn and that nothing
ties it to the twist of the tape about its own length.

THE ARGUMENT LOOKED AT (worked by hand before this file was written). Round a loop that closes as tape the
path's own turning is exactly nothing, so its twists must add to a whole number of turns (the closing
proof). A turn of the whole lattice (not a mirror) keeps the sense of every twist. So if a turn of the
lattice carries a loop onto itself and moves m of its steps round among themselves, and those m steps
carry equal twists t and no other step carries any, then m x t is a whole number: t comes in m-ths of a
turn. The triangle of three folds (the record's ring for an electron) is carried onto itself by a third
of a turn round a corner line, which moves its three steps round: three equal twists there must each be a
whole number of thirds. That would be thirds of twist out of her three angles. The same argument gives
quarters on any loop with four matching steps, so the look also counts which loops the lattice has.

CHECKS, written before the run
  S1  The triangle. A third of a turn round a corner line carries the triangle of three folds onto
      itself and moves its three steps round, one of each color. With a twist of k twelfths of a turn on
      each of its three steps, k from -12 to 12, the tape closes exactly when k is a multiple of 4: thirds
      and nothing finer. The closing is worked with frames (plain folds and the twists as turns about the
      steps), not from `tape24`'s nets. (Could fail.)
  S2  OUR GUESS, worked by hand for this one ring: the ring of four wide bends (2,1,1), (1,-1,-2),
      (-2,1,-1), (-1,-1,2), the record's ring for a neutrino, is carried onto itself by a quarter turn
      round a line of the lattice, which moves its four steps round (running it the other way). With k
      twelfths on each of its four steps the tape closes exactly when k is a multiple of 3: quarters.
      (Could fail.)
  S3  For every closing ring found and every set of matching steps on it (m steps moved round among
      themselves by the turns of the lattice that carry the ring onto itself), equal twists of k twelfths
      on those m steps close exactly when m x k is a multiple of 12. Worked with frames on every such set
      for rings of up to six steps. (Could fail; it follows from the closing proof.)
  Counts with no guess: closing rings of 3 to N steps from one step, by the largest number of matching
  steps, on all 24 ways on and on the handover's eight alone; and, for the rings with three matching
  steps, whether the three are always one of each color.
  ADDED AFTER RUN 1 (run 1 kept as it came; S2 FAILED there, our guess: no quarter turn carries the ring
  of four wide bends onto itself, only a quarter turn together with a mirror, and a mirror reverses
  twists; its matching steps are two and two). Nothing in the checks is changed. Added to the printout:
  one ring of each kind with three or more matching steps, with its turns and the orders of the turns of
  the lattice that carry it onto itself.

Argument: N (default 7; 8 takes a few minutes).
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

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7
U = (2, 1, 1)
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def norm(a):
    return math.sqrt(T.dot(a, a))


# ----------------------------------------------------------------------------- closing with twists, by frames
def rot(u, k, ang):
    kn = norm(k)
    k = (k[0] / kn, k[1] / kn, k[2] / kn)
    c, s = math.cos(ang), math.sin(ang)
    kxu = T.cross(k, u)
    kd = T.dot(k, u)
    return tuple(u[i] * c + kxu[i] * s + k[i] * kd * (1 - c) for i in range(3))


def closes_with(steps, twelfths):
    """Does the tape close, with twelfths[i] twelfths of a turn of twist on step i? Frames, decimals."""
    v1 = steps[0]
    helper = (0, 0, 1) if abs(v1[2]) != 2 else (1, 0, 0)
    u0 = T.cross(v1, helper)
    un = norm(u0)
    u0 = tuple(x / un for x in u0)
    u = u0
    n = len(steps)
    for i in range(n):
        v, w = steps[i], steps[(i + 1) % n]
        if twelfths[i]:
            u = rot(u, v, 2 * math.pi * twelfths[i] / 12)
        if v != w:
            u = rot(u, T.cross(v, w), math.acos(T.dot(v, w) / 6))
    return abs(T.dot(u, u0) - 1) < 1e-9


# ----------------------------------------------------------------------------- matching steps
ROTS = [m for m in T.ROTS if m != T.IDENT]


def matching_sets(steps):
    """The sets of steps moved round among themselves by the lattice's turns that carry the ring onto itself.

    A turn may keep the ring's direction of travel or reverse it. Returns (sets, the turns' orders)."""
    n = len(steps)
    where = collections.defaultdict(list)
    for i, v in enumerate(steps):
        where[v].append(i)
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    orders = set()
    for m in ROTS:
        r = [T.apply(m, v) for v in steps]
        found = None
        for j in where.get(r[0], ()):  # travel kept: r[i] == steps[(i + j) % n]
            if all(r[i] == steps[(i + j) % n] for i in range(n)):
                found = [(i, (i + j) % n) for i in range(n)]
                break
        if found is None:
            for j in where.get(T.neg(r[0]), ()):  # travel reversed: r[i] == -steps[(j - i) % n]
                if all(r[i] == T.neg(steps[(j - i) % n]) for i in range(n)):
                    found = [(i, (j - i) % n) for i in range(n)]
                    break
        if found:
            orders.add(T.rot_order(m))
            for a, b in found:
                parent[find(a)] = find(b)
    sets = collections.defaultdict(list)
    for i in range(n):
        sets[find(i)].append(i)
    return list(sets.values()), orders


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


def by_eight(steps):
    n = len(steps)
    return all(T.WAY[(steps[i], steps[(i + 1) % n])][0] in T.CODE_KINDS for i in range(n))


# ----------------------------------------------------------------------------- S1
print("S1  the triangle of three folds, with equal twists on its three steps")
TRI = ((2, 1, 1), (-1, -2, 1), (-1, 1, -2))
sets, orders = matching_sets(TRI)
kinds = [T.WAY[(TRI[i], TRI[(i + 1) % 3])][0] for i in range(3)]
close_k = [k for k in range(-12, 13) if closes_with(TRI, [k, k, k])]
print(f"    its turns: {[T.KIND_NAME[d] for d in kinds]}; colors of its steps: {[T.color(v) for v in TRI]}")
print(f"    matching steps: {sorted(len(s) for s in sets)} (turns of the lattice that carry it onto itself: orders {sorted(orders)})")
print(f"    equal twists of k twelfths close for k = {close_k}")
held("S1", kinds == [-3, -3, -3] and sorted(len(s) for s in sets) == [3] and 3 in orders
     and sorted(T.color(v) for v in TRI) == ["x", "y", "z"] and close_k == [k for k in range(-12, 13) if k % 4 == 0])
print()

# ----------------------------------------------------------------------------- S2
print("S2  the ring of four wide bends, with equal twists on its four steps")
SQ = ((2, 1, 1), (1, -1, -2), (-2, 1, -1), (-1, -1, 2))
sets, orders = matching_sets(SQ)
kinds = [T.WAY[(SQ[i], SQ[(i + 1) % 4])][0] for i in range(4)]
close_k = [k for k in range(-12, 13) if closes_with(SQ, [k, k, k, k])]
print(f"    its turns: {[T.KIND_NAME[d] for d in kinds]}; closes as tape: {T.closes_as_tape(SQ)}")
print(f"    matching steps: {sorted(len(s) for s in sets)} (orders {sorted(orders)})")
print(f"    equal twists of k twelfths close for k = {close_k}")
held("S2", kinds == [-1, -1, -1, -1] and sorted(len(s) for s in sets) == [4] and 4 in orders
     and close_k == [k for k in range(-12, 13) if k % 3 == 0])
print()

# ----------------------------------------------------------------------------- S3 and the counts
print("S3 and the counts: closing rings from one step, by the largest number of matching steps")
s3 = True
s3_tried = 0
colors_ok = True
table = {}
examples = {}
for n in range(3, NMAX + 1):
    t0 = time.time()
    c24 = collections.Counter()
    c8 = collections.Counter()
    for steps in closed_runs(n):
        if not T.closes_as_tape(steps):
            continue
        sets, orders = matching_sets(steps)
        big = max(len(s) for s in sets)
        c24[big] += 1
        if by_eight(steps):
            c8[big] += 1
        if big >= 3:
            key = (n, big, tuple(sorted(orders)), tuple(sorted(T.WAY[(steps[i], steps[(i + 1) % n])][0] for i in range(n))))
            examples.setdefault(key, steps)
        for s in sets:
            if len(s) == 3 and sorted(T.color(steps[i]) for i in s) != ["x", "y", "z"]:
                colors_ok = False
            if n <= 6 and len(s) > 1:
                m = len(s)
                for k in range(0, 13):
                    tw = [k if i in s else 0 for i in range(n)]
                    s3_tried += 1
                    if closes_with(steps, tw) != ((m * k) % 12 == 0):
                        s3 = False
    table[n] = (c24, c8)
    print(f"  {n} steps ({time.time() - t0:.0f} s)", flush=True)
    print("      all 24 ways on:      " + ", ".join(f"{m} matching: {c:,d}" for m, c in sorted(c24.items())))
    print("      the eight alone:     " + (", ".join(f"{m} matching: {c:,d}" for m, c in sorted(c8.items())) or "none"))
print(f"    S3 tried on {s3_tried:,d} sets of twists (rings of up to six steps)")
held("S3", s3 and s3_tried > 0)
print(f"    on every ring with three matching steps, the three are one of each color: {colors_ok}")
print()
print("Rings with three or more matching steps, one of each kind found")
print("  steps   matching   orders of the turns   its ways on (dot products)          one such ring")
for (n, big, orders, kinds), steps in sorted(examples.items()):
    print(f"  {n:5d}   {big:8d}   {str(list(orders)):19s}   {str(list(kinds)):33s}   {steps}")
print()
print(f"{sum(ok for _, ok in results)} of {len(results)} checks held. A look: it can kill, not crown.")
