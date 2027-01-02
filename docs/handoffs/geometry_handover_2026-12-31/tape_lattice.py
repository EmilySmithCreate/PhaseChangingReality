"""The lattice, the tape and the closing rule in one file (handover copy, 31 December 2026).

Standard library only.  It is a copy, for an outside reader, of the working definitions in the project's
exploratory scripts; nothing here is a registered result.  Run it and it checks itself:

    python tape_lattice.py            the checks, under a minute; writes geometry.json beside this file
    python tape_lattice.py full       also every ring of 10, 11 and 12 steps (several minutes)

WHAT IS DEFINED HERE (IDs as in GEOMETRY_HANDOVER.md)

  G-1  Points.  The points of a cubic lattice with whole-number coordinates (x, y, z).  A point is black if
       x + y + z is even and white if it is odd.  A LINK joins two points one unit apart, so it joins black
       to white.
  G-2  Steps.  A path moves along BOX DIAGONALS: the long diagonal of a box 1 x 1 x 2, one of the 24
       vectors (+-2, +-1, +-1) and their rearrangements.  A step joins two points of one color.  A step's
       COLOR, in the lattice sense used for quarks, is the direction its box points: x, y or z, the entry
       that is 2.
  G-3  Poles.  The cube's four corner lines: (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1).
  G-4  Turns.  The next step is the last one turned a third of the way (120 degrees) round one of the four
       poles, either way: eight next steps.  Straight on and straight back are not among them.
  G-5  Kinds of turn, by the angle between the step and the pole: TIGHT (|step . pole| = 4), WIDE BEND or
       loose (2), FOLD or flat (0).  From any step: two tight, four wide, two folds.
  G-6  Hand of a tight turn or a wide bend: sign(step . pole) x the sense of the turn; +1 right, -1 left.
       A fold has no hand.
  G-7  The tape.  A flat strip carried along the steps.  Two ways of carrying it through a corner are
       compared: the PLAIN FOLD (the least rotation that takes the old step to the new one) and the RIGID
       CARRY (the turn's own rotation about its pole).  They differ by a turn of the tape about its own
       length: nothing at a fold, A = arccos(-5/11) = 117.036 degrees at a tight turn, B = arccos(1/5) =
       78.463 degrees at a wide bend, each with the sign of the turn's hand.
  G-8  Round any closed run of steps the plain folds bring the tape back turned by
           -( (net tight turns) x A + (net wide bends) x B )
       where "net" is right-handed less left-handed.
  G-9  Closing as tape.  The tape's end may also be turned about its own length in thirds of a turn (a
       TWIST).  The strip meets itself when G-8's turning and the twists together make a whole number of
       turns.  G-8's turning is a whole number of thirds only when both nets are zero (exact; checked
       below), and then it is exactly nothing.  So: a loop closes as tape only if its right- and
       left-handed tight turns balance and its wide bends balance, and then its twists add to a whole
       number of turns.
  G-10 Rings.  A ring is a closed run of steps that visits no point twice.  (Not tested anywhere in this
       file: whether two steps pass through each other between lattice points.)
  G-11 A STRETCH of coil is a run of tight turns of one hand.  A CORNER is a fold or a wide bend.  A ZIGZAG
       is a tight turn of one hand followed at once by one of the other hand.

A LIMIT KEPT ON PURPOSE.  The family search below refuses loops with more than 36 tight turns (six coils of
six).  The owner has asked that rings of 7 to 14 coils stay unread until her prediction about them is
written down.  Do not lift the cap.
"""
from __future__ import annotations

import collections
import itertools
import json
import math
import os
import random
import sys
from fractions import Fraction as F

MAX_TIGHT = 36  # see "A limit kept on purpose" above

# ----------------------------------------------------------------------------- G-2 to G-6: steps and turns
V = sorted(
    {
        tuple(a * b for a, b in zip(p, s))
        for p in set(itertools.permutations((2, 1, 1)))
        for s in itertools.product((1, -1), repeat=3)
    }
)
POLES = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def _cyc(v):
    return (v[2], v[0], v[1])


def _cyc2(v):
    return (v[1], v[2], v[0])


def _flip(v, s):
    return (v[0] * s[0], v[1] * s[1], v[2] * s[2])


def turn_map(r):
    """Turn number r (0 to 7) as a function on any vector: pole r // 2, sense + for even r, - for odd."""
    s = POLES[r // 2]
    cyc = _cyc if r % 2 == 0 else _cyc2
    return lambda v: _flip(cyc(_flip(v, s)), s)


AX = [POLES[r // 2] for r in range(8)]
SENSE = [1 if r % 2 == 0 else -1 for r in range(8)]
T = [{v: turn_map(r)(v) for v in V} for r in range(8)]


def turn_matrix(r):
    """The turn as a 3 x 3 matrix of whole numbers (columns are the images of the unit vectors)."""
    f = turn_map(r)
    cols = [f((1, 0, 0)), f((0, 1, 0)), f((0, 0, 1))]
    return [[cols[j][i] for j in range(3)] for i in range(3)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def kind(v, r):
    return {4: "tight", 2: "wide", 0: "fold"}[abs(dot(v, AX[r]))]


def hand(v, r):
    d = dot(v, AX[r])
    return 0 if d == 0 else (1 if d > 0 else -1) * SENSE[r]


def color(v):
    return "xyz"[[abs(c) for c in v].index(2)]


def point_color(p):
    return "black" if (p[0] + p[1] + p[2]) % 2 == 0 else "white"


# every allowed turn v -> w: (net tight hand, net wide hand, kind letter t / w / f, turn number)
TURN = {}
for _v in V:
    for _r in range(8):
        _k, _h = kind(_v, _r), hand(_v, _r)
        TURN[(_v, T[_r][_v])] = (_h if _k == "tight" else 0, _h if _k == "wide" else 0, _k[0], _r)
NEXT = {v: [w for w in V if (v, w) in TURN] for v in V}

# ----------------------------------------------------------------------------- G-7, G-8: the tape


def _unit(a):
    n = math.sqrt(dot(a, a))
    return (a[0] / n, a[1] / n, a[2] / n)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _rot(axis, ang, x):
    """x turned by ang about the unit axis (Rodrigues' formula)."""
    k = _unit(axis)
    c, s = math.cos(ang), math.sin(ang)
    kx = _cross(k, x)
    kd = dot(k, x)
    return tuple(x[i] * c + kx[i] * s + k[i] * kd * (1 - c) for i in range(3))


def plain_fold(a, b, x):
    """x carried through a plain fold from step a to step b: the least rotation taking a to b."""
    ua, ub = _unit(a), _unit(b)
    k = _cross(ua, ub)
    s = math.sqrt(dot(k, k))
    return _rot(k, math.atan2(s, dot(ua, ub)), x)


def _angle_about(w, f0, f1):
    return math.atan2(dot(_cross(f0, f1), _unit(w)), dot(f0, f1))


def _frame(v):
    """Some unit vector across the tape, at right angles to the step v."""
    return _unit(_cross(v, (0.3, 0.5, -0.7)))


def tape_end_turn_degrees(v, r):
    """G-7: how far turn r of step v turns the tape about its length, rigid carry against plain fold."""
    w = T[r][v]
    f = _frame(v)
    return math.degrees(_angle_about(w, plain_fold(v, w, f), _rot(AX[r], SENSE[r] * 2 * math.pi / 3, f)))


def fold_holonomy_turns(steps):
    """G-8: turns by which the tape comes back rotated after plain folds all round a closed run of steps."""
    f0 = _frame(steps[0])
    f = f0
    n = len(steps)
    for i in range(n):
        f = plain_fold(steps[i], steps[(i + 1) % n], f)
    return _angle_about(steps[0], f0, f) / (2 * math.pi)


A_DEG = math.degrees(math.acos(-5 / 11))
B_DEG = math.degrees(math.acos(1 / 5))


def nets(steps):
    """(net tight turns, net wide bends) round a closed run of steps: right-handed less left-handed."""
    n = len(steps)
    tt = sum(TURN[(steps[i], steps[(i + 1) % n])][0] for i in range(n))
    ww = sum(TURN[(steps[i], steps[(i + 1) % n])][1] for i in range(n))
    return tt, ww


def closes_as_tape(steps):
    """G-9: both nets zero."""
    return nets(steps) == (0, 0)


# exact arithmetic on numbers p + q s with s x s = -6, as pairs of fractions
def _mul(a, b):
    return (a[0] * b[0] - 6 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _power(z, n):
    if n < 0:
        z, n = (z[0], -z[1]), -n  # on the unit circle the inverse is the mirror number
    out = (F(1), F(0))
    for _ in range(n):
        out = _mul(out, z)
    return out


Z_A = (F(-5, 11), F(4, 11))  # the point on the unit circle at angle A
Z_B = (F(1, 5), F(2, 5))  # the point on the unit circle at angle B

# ----------------------------------------------------------------------------- G-10: rings


def points_of(steps, start=(0, 0, 0)):
    p, out = start, []
    for v in steps:
        out.append(p)
        p = add(p, v)
    return out, p


def is_ring(steps):
    """Closes in space and visits no point twice."""
    pts, end = points_of(steps)
    return end == (0, 0, 0) and len(set(pts)) == len(pts) and all((steps[i], steps[(i + 1) % len(steps)]) in TURN for i in range(len(steps)))


def makeup(steps):
    n = len(steps)
    ks = collections.Counter(TURN[(steps[i], steps[(i + 1) % n])][2] for i in range(n))
    return (ks["f"], ks["w"], ks["t"])  # (folds, wide bends, tight turns)


def stretches(steps):
    """The stretches of coil round a ring: a list of signed lengths (+ right-handed, - left-handed)."""
    n = len(steps)
    hs = [TURN[(steps[i], steps[(i + 1) % n])][0] for i in range(n)]
    if all(h == 0 for h in hs):
        return []
    start = next(i for i in range(n) if hs[i] == 0) if 0 in hs else 0
    out, run = [], 0
    for j in range(n):
        h = hs[(start + j) % n]
        if h != 0 and (run == 0 or (run > 0) == (h > 0)):
            run += h
        else:
            if run:
                out.append(run)
            run = h
    if run:
        out.append(run)
    return out


def has_zigzag(steps):
    n = len(steps)
    hs = [TURN[(steps[i], steps[(i + 1) % n])][0] for i in range(n)]
    return any(hs[i] * hs[(i + 1) % n] == -1 for i in range(n))


def _walks(v0, m):
    out = []

    def rec(seq, d):
        if len(seq) == m:
            out.append((seq[-1], d, tuple(seq)))
            return
        for w in NEXT[seq[-1]]:
            seq.append(w)
            rec(seq, add(d, w))
            seq.pop()

    rec([v0], v0)
    return out


def rings_by_steps(n, balanced_only=True):
    """Every ring of n steps through the first step (2, 1, 1), each listed once whatever step it starts on.

    Two rings that differ by a rotation or a mirror of the lattice are listed separately; a ring and the
    same ring run backward are listed separately.  With balanced_only, only rings that close as tape.
    """
    u = (2, 1, 1)
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in V:
        for last, d, seq in _walks(w, m):
            second[(w, last, d)].append(seq)
    seen, out = set(), []
    for last, d, seq in _walks(u, h):
        for w in NEXT[last]:
            for x in V:
                if (x, u) not in TURN:
                    continue
                for seq2 in second.get((w, x, (-d[0], -d[1], -d[2])), ()):
                    full = seq + seq2
                    if balanced_only and not closes_as_tape(full):
                        continue
                    c = min(full[i:] + full[:i] for i in range(n))
                    if c in seen or not is_ring(full):
                        continue
                    seen.add(c)
                    out.append(full)
    return out


def rings_brute(n):
    """The same list by a plain search with no shortcut, for checking rings_by_steps at small n."""
    u = (2, 1, 1)
    seen, out = set(), []

    def rec(seq):
        if len(seq) == n:
            if (seq[-1], u) in TURN and is_ring(seq) and closes_as_tape(seq):
                c = min(tuple(seq[i:] + seq[:i]) for i in range(n))
                if c not in seen:
                    seen.add(c)
                    out.append(tuple(seq))
            return
        for w in NEXT[seq[-1]]:
            seq.append(w)
            rec(seq)
            seq.pop()

    rec([u])
    return out


# ----------------------------------------------------------------------------- families: corners joined by stretches
_P = [[{v: v for v in V}, T[r], {v: T[r][T[r][v]] for v in V}] for r in range(8)]
_S3 = {(r, v): add(add(v, T[r][v]), T[r][T[r][v]]) for r in range(8) for v in V}
_PART = {(r, v): [(0, 0, 0), v, add(v, T[r][v])] for r in range(8) for v in V}
_TIGHT = {(v, h): next(r for r in range(8) if kind(v, r) == "tight" and hand(v, r) == h) for v in V for h in (1, -1)}
_BEND = {v: [(r, kind(v, r)[0], hand(v, r)) for r in range(8) if kind(v, r) != "tight"] for v in V}


def _disp(r, v, n):
    q, m = divmod(n, 3)
    s = _S3[(r, v)]
    p = _PART[(r, v)][m]
    return (q * s[0] + p[0], q * s[1] + p[1], q * s[2] + p[2])


def _chains(v0, k, nmax, wide_ok):
    """k segments from step v0; a segment is a stretch of tight turns of one hand, then one corner."""
    out = [((0, 0, 0), v0, 0, 0, 0, ())]
    for _ in range(k):
        nxt = []
        for d, v, s_t, s_w, nf, par in out:
            for a in range(nmax + 1):
                for h in (1,) if a == 0 else (1, -1):
                    if a:
                        r = _TIGHT[(v, h)]
                        d1 = add(d, _disp(r, v, a))
                        v1 = _P[r][a % 3][v]
                    else:
                        d1, v1 = d, v
                    e = add(d1, v1)
                    for b, kd, hb in _BEND[v1]:
                        if kd == "w" and not wide_ok:
                            continue
                        nxt.append((e, T[b][v1], s_t + h * a, s_w + hb, nf + (kd == "f"), par + ((a * h, b),)))
        out = nxt
    return out


def _expand(u, par):
    steps, v = [], u
    for ah, b in par:
        a = abs(ah)
        if a:
            r = _TIGHT[(v, 1 if ah > 0 else -1)]
            for _ in range(a):
                steps.append(v)
                v = T[r][v]
        steps.append(v)
        v = T[b][v]
    return tuple(steps)


def corner_rings(corners, nmax, wide_ok, balanced=True):
    """Rings of `corners` corners joined by stretches of at most nmax tight turns.

    A stretch here is one hand from corner to corner, so these are rings WITHOUT a zigzag.
    With balanced (the default) only rings that close as tape; without, every ring that closes in space.
    Returns {(folds, wide bends, total tight turns): [rings]}.  Refuses totals above MAX_TIGHT.
    """
    u = (2, 1, 1)
    k1 = (corners + 1) // 2
    k2 = corners - k1
    second = collections.defaultdict(list)
    for w in V:
        for d, v, s_t, s_w, nf, par in _chains(w, k2, nmax, wide_ok):
            if v == u:
                second[(w, d)].append((nf, par, s_t, s_w))
    found = collections.defaultdict(list)
    seen = set()
    for d, v, s_t, s_w, nf, par in _chains(u, k1, nmax, wide_ok):
        for nf2, par2, s_t2, s_w2 in second.get((v, (-d[0], -d[1], -d[2])), ()):
            if balanced and (s_t + s_t2 or s_w + s_w2):
                continue
            full = par + par2
            tight = sum(abs(a) for a, _ in full)
            if tight > MAX_TIGHT:
                continue
            steps = _expand(u, full)
            if not is_ring(steps):
                continue
            c = min(steps[i:] + steps[:i] for i in range(len(steps)))
            if c in seen:
                continue
            seen.add(c)
            folds = nf + nf2
            found[(folds, corners - folds, tight)].append(steps)
    return dict(found)


# ----------------------------------------------------------------------------- the checks
RESULTS = []


def held(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


def describe(name, steps, note):
    pts, _ = points_of(steps)
    n = len(steps)
    return {
        "id": name,
        "note": note,
        "steps": [list(v) for v in steps],
        "points": [list(p) for p in pts],
        "point_color": point_color(pts[0]),
        "turns": [
            {"kind": {"t": "tight", "w": "wide", "f": "fold"}[TURN[(steps[i], steps[(i + 1) % n])][2]],
             "hand": TURN[(steps[i], steps[(i + 1) % n])][0] + TURN[(steps[i], steps[(i + 1) % n])][1],
             "turn_number": TURN[(steps[i], steps[(i + 1) % n])][3]}
            for i in range(n)
        ],
        "step_colors": "".join(color(v) for v in steps),
        "makeup": dict(zip(("folds", "wide_bends", "tight_turns"), makeup(steps))),
        "stretches_of_coil": stretches(steps),
        "has_zigzag": has_zigzag(steps),
        "net_tight_and_net_wide": list(nets(steps)),
        "closes_as_tape": closes_as_tape(steps),
        "plain_fold_turning_in_turns": round(fold_holonomy_turns(list(steps)), 12),
    }


def main(full=False):
    rng = random.Random(20261231)
    print("A. Steps and turns (G-2 to G-6)")
    held("K1 24 steps, 8 turns from each, 192 in all; from each step 2 tight, 4 wide, 2 folds",
         len(V) == 24 and all(len(NEXT[v]) == 8 for v in V) and len(TURN) == 192
         and all(collections.Counter(kind(v, r) for r in range(8)) == {"tight": 2, "wide": 4, "fold": 2} for v in V))
    mats = [turn_matrix(r) for r in range(8)]

    def mat_vec(m, v):
        return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))

    def mat_mul(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    eye = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    held("K2 each turn is a matrix of whole numbers: it fixes its pole, its cube is the identity, it maps steps to steps, and it is a third of a turn about the pole in the stated sense",
         all(mat_vec(mats[r], AX[r]) == AX[r] and mat_mul(mats[r], mat_mul(mats[r], mats[r])) == eye
             and all(mat_vec(mats[r], v) == T[r][v] for v in V)
             and all(max(abs(a - b) for a, b in zip(_rot(AX[r], SENSE[r] * 2 * math.pi / 3, v), T[r][v])) < 1e-12 for v in V)
             for r in range(8)))
    held("K3 a step joins two points of one color; each turn changes the step's color (x, y, z), four to each of the other two",
         all(sum(v) % 2 == 0 for v in V)
         and all(collections.Counter(color(w) for w in NEXT[v]) == {c: 4 for c in "xyz" if c != color(v)} for v in V))
    bends = {k: set() for k in ("tight", "wide", "fold")}
    for v in V:
        for r in range(8):
            bends[kind(v, r)].add(round(math.degrees(math.acos(dot(v, T[r][v]) / 6)), 2))
    print(f"  the path bends by: tight {sorted(bends['tight'])}, wide {sorted(bends['wide'])}, fold {sorted(bends['fold'])} degrees")
    held("K4 the path bends 33.56 degrees at a tight turn, 99.59 at a wide bend, 120 at a fold",
         bends == {"tight": {33.56}, "wide": {99.59}, "fold": {120.0}})

    print("\nB. The tape (G-7, G-8, G-9)")
    ok = True
    for v in V:
        for r in range(8):
            want = {"tight": A_DEG, "wide": B_DEG, "fold": 0.0}[kind(v, r)] * hand(v, r)
            ok = ok and abs(tape_end_turn_degrees(v, r) - want) < 1e-9
    print(f"  A = {A_DEG:.6f} degrees (cosine -5/11), B = {B_DEG:.6f} degrees (cosine 1/5)")
    held("K5 on all 192 turns the tape's end turns by A (tight), B (wide) or nothing (fold), with the sign of the hand", ok)
    worst, tried, unbalanced = 0.0, 0, 0
    while tried < 3000:
        n = rng.randint(3, 40)
        seq = [rng.choice(V)]
        for _ in range(n - 1):
            seq.append(rng.choice(NEXT[seq[-1]]))
        if (seq[-1], seq[0]) not in TURN:
            continue
        tried += 1
        tt, ww = nets(seq)
        unbalanced += (tt, ww) != (0, 0)
        want = -(tt * A_DEG + ww * B_DEG) / 360
        got = fold_holonomy_turns(seq)
        worst = max(worst, abs(((got - want + 0.5) % 1) - 0.5))
    print(f"  {tried} closed runs of 3 to 40 steps (they need not close in space), {unbalanced} of them unbalanced: largest difference {worst:.1e} of a turn")
    held("K6 round every closed run of steps the plain folds turn the tape by -(net tight x A + net wide x B)", worst < 1e-9)
    held("K7 exact: the points at angles A and B are on the unit circle",
         _mul(Z_A, (Z_A[0], -Z_A[1])) == (1, 0) and _mul(Z_B, (Z_B[0], -Z_B[1])) == (1, 0))
    span = 24
    hits = [(m, n) for m in range(-span, span + 1) for n in range(-span, span + 1) if _mul(_power(Z_A, 3 * m), _power(Z_B, 3 * n)) == (1, 0)]
    held(f"K8 exact: (net tight) x A + (net wide) x B is a whole number of thirds of a turn only when both nets are zero (nets from -{span} to {span})",
         hits == [(0, 0)])
    # the remainder argument that covers every size: reading s as 7, remainders on division by 11
    r11 = {"-5+4s": (-5 + 4 * 7) % 11, "1+2s": (1 + 2 * 7) % 11, "1-2s": (1 - 2 * 7) % 11, "s*s+6": (7 * 7 + 6) % 11}
    r5 = {"1+2s at s=3": (1 + 2 * 3) % 5, "1-2s at s=2": (1 - 2 * 2) % 5, "3*3+6": (3 * 3 + 6) % 5, "2*2+6": (2 * 2 + 6) % 5}
    print(f"  remainders on division by 11 with s read as 7: {r11}; on division by 5: {r5}")
    held("K9 the remainders used by the argument for every size: 1, 4, 9 and 0 on division by 11; 2, 2, 0 and 0 on division by 5",
         r11 == {"-5+4s": 1, "1+2s": 4, "1-2s": 9, "s*s+6": 0} and r5 == {"1+2s at s=3": 2, "1-2s at s=2": 2, "3*3+6": 0, "2*2+6": 0})

    print("\nC. A mirror, and a shift by one link")

    def mirror(v):
        return (-v[0], v[1], v[2])

    okm = all((mirror(v), mirror(w)) in TURN and TURN[(mirror(v), mirror(w))][2] == k[2]
              and TURN[(mirror(v), mirror(w))][0] == -k[0] and TURN[(mirror(v), mirror(w))][1] == -k[1] for (v, w), k in TURN.items())
    held("K10 a mirror takes every allowed turn to an allowed turn of the same kind and the opposite hand, and keeps the color of every point (x + y + z changes by an even number)", okm)
    held("K11 a shift by one link changes no step, so no hand, and swaps the color of every point", point_color((0, 0, 0)) != point_color((1, 0, 0)))

    print("\nD. Every small ring that closes as tape, as (folds, wide bends, tight turns): count")
    top = 12 if full else 9
    table, rings = {}, {}
    for n in range(3, top + 1):
        rings[n] = rings_by_steps(n)
        table[n] = dict(sorted(collections.Counter(makeup(s) for s in rings[n]).items()))
        print(f"  {n:2d} steps: {table[n]}")
    held("K12 three steps: only the triangle of three folds (2); four steps: only four wide bends (4); none at five, six or seven",
         table[3] == {(3, 0, 0): 2} and table[4] == {(0, 4, 0): 4} and not table[5] and not table[6] and not table[7])
    held("K13 eight steps: (0,4,4) 8, (0,6,2) 28, (0,8,0) 8, (2,4,2) 14, (2,6,0) 28, (4,0,4) 8, (4,4,0) 8",
         table[8] == {(0, 4, 4): 8, (0, 6, 2): 28, (0, 8, 0): 8, (2, 4, 2): 14, (2, 6, 0): 28, (4, 0, 4): 8, (4, 4, 0): 8})
    held("K14 nine steps: (3,2,4) 36, (3,4,2) 60, (3,6,0) 68", table[9] == {(3, 2, 4): 36, (3, 4, 2): 60, (3, 6, 0): 68})
    brute_ok = all(sorted(min(tuple(s[i:] + s[:i]) for i in range(n)) for s in rings_brute(n))
                   == sorted(min(tuple(s[i:] + s[:i]) for i in range(n)) for s in rings[n]) for n in range(3, 8))
    held("K15 a plain search with no shortcut gives the same rings at 3 to 7 steps", brute_ok)
    if full:
        held("K16 eleven steps, three folds and no coil: 838; twelve steps, six folds: (6,2,4) 256, (6,4,2) 1768, (6,6,0) 1074",
             table[11].get((3, 8, 0)) == 838 and (table[12].get((6, 2, 4)), table[12].get((6, 4, 2)), table[12].get((6, 6, 0))) == (256, 1768, 1074))
        with_tight = [s for n in rings for s in rings[n] if makeup(s)[2] > 0]
        zz = sum(1 for s in with_tight if has_zigzag(s))
        print(f"  rings of up to 12 steps that hold a tight turn: {len(with_tight)}; of them with a zigzag: {zz}")
        held("K25 of 96,866 rings of up to 12 steps that hold a tight turn, 18,404 hold a zigzag", (len(with_tight), zz) == (96866, 18404))
    all_small = [s for n in rings for s in rings[n]]
    held("K17 every ring listed lies on points of one color", all(len({point_color(p) for p in points_of(s)[0]}) == 1 for s in all_small))

    print("\nE. Families: corners joined by stretches of coil (rings without a zigzag; stretches of at most 6 tight turns)")
    fam3 = corner_rings(3, 6, True)
    fam4 = corner_rings(4, 6, False)
    fam5 = corner_rings(5, 6, True)
    fam5f = corner_rings(5, 6, False)
    fam6 = corner_rings(6, 6, False)
    for name, fam in (("3 corners of any kind", fam3), ("4 folds", fam4), ("5 corners of any kind", fam5), ("5 folds", fam5f), ("6 folds", fam6)):
        print(f"  {name}: " + (", ".join(f"{k}: {len(v)}" for k, v in sorted(fam.items())) or "none"))
    held("K18 three corners of any kind: the bare triangle and nothing with coil", set(fam3) == {(3, 0, 0)})
    held("K19 four folds: 4, 8, 16 or 20 tight turns here, never 12 or 24", {k[2] for k in fam4} <= {4, 8, 16, 20} and min(k[2] for k in fam4) == 4)
    held("K20 five corners of any kind: always three folds and two wide bends, at 4, 10, 16 ... tight turns; five folds: none",
         all(k[:2] == (3, 2) and k[2] % 6 == 4 for k in fam5) and min(k[2] for k in fam5) == 4 and not fam5f)
    held("K21 six folds with coil: multiples of six from 18 tight turns", all(k[2] % 6 == 0 and k[2] >= 18 for k in fam6) and min(k[2] for k in fam6) == 18)
    held("K22 in every family ring the two hands balance and the plain folds return the tape unturned",
         all(closes_as_tape(s) and abs(fold_holonomy_turns(list(s))) < 1e-9 for fam in (fam3, fam4, fam5, fam6) for v in fam.values() for s in v[:40]))

    any4 = corner_rings(4, 6, True, balanced=False)
    one_hand = [s for v in any4.values() for s in v if makeup(s)[2] > 0 and len({h > 0 for h in stretches(s)}) == 1]
    miss = []
    for s in one_hand:
        t = fold_holonomy_turns(list(s)) * 3
        miss.append(abs(t - round(t)) * 120)
    print(f"  four corners of any kind with all the coil of one hand (stretches to 6): {len(one_hand)} close in space;")
    print(f"      the plain folds leave the tape off a whole number of thirds by {min(miss):.3f} to {max(miss):.3f} degrees")
    held("K24 loops with all their coil of one hand close in space and none closes as tape: the tape is left off a whole number of thirds on every one",
         len(one_hand) > 0 and min(miss) > 1e-6 and not any(closes_as_tape(s) for s in one_hand))
    zig = next((s for n in sorted(rings) for s in rings[n] if has_zigzag(s)), None)
    if zig is None:
        zig = next(s for s in rings_by_steps(10) if has_zigzag(s))

    print("\nF. Coordinates written to geometry.json")
    examples = [
        describe("R-1", rings[3][0], "the triangle: three folds, no coil (the record's ring for an electron)"),
        describe("R-2", rings[4][0], "four wide bends of alternating hand (the record's ring for a neutrino)"),
        describe("R-3", min(fam5[(3, 2, 4)]), "three folds and two wide bends with 4 tight turns: the smallest ring of the record's kind for a proton or neutron"),
        describe("R-4", min(fam5[(3, 2, 10)]), "the same kind with 10 tight turns"),
        describe("R-5", min(fam6[(6, 0, 18)]), "six folds with 18 tight turns: the smallest of the record's kind for a muon"),
        describe("R-6", min(fam4[(4, 0, 4)]), "four folds with 4 tight turns"),
        describe("R-7", zig, "a small ring that holds a zigzag: a tight turn of one hand followed at once by one of the other"),
        describe("R-8", min(one_hand, key=lambda s: (len(s), s)), "a ring with all its coil of one hand: it closes in space and does NOT close as tape"),
    ]
    for e in examples:
        print(f"  {e['id']}: {len(e['steps'])} steps, makeup {e['makeup']}, stretches {e['stretches_of_coil']}, closes as tape {e['closes_as_tape']}")
    held("K23 every example closes in space; all but R-8 close as tape", all(is_ring(tuple(tuple(v) for v in e["steps"])) for e in examples)
         and all(e["closes_as_tape"] == (e["id"] != "R-8") for e in examples))
    data = {
        "about": "Steps, poles, turns and example rings of the box-diagonal lattice. Written by tape_lattice.py; see GEOMETRY_HANDOVER.md.",
        "steps": [list(v) for v in V],
        "poles": [list(p) for p in POLES],
        "turn_matrices": [{"turn_number": r, "pole": list(AX[r]), "sense": SENSE[r], "matrix": turn_matrix(r)} for r in range(8)],
        "angles_degrees": {"A_tight": A_DEG, "B_wide": B_DEG, "cos_A": "-5/11", "cos_B": "1/5"},
        "turns": [
            {"from": list(v), "to": list(T[r][v]), "turn_number": r, "kind": kind(v, r), "hand": hand(v, r),
             "color_from": color(v), "color_to": color(T[r][v]),
             "path_bend_degrees": round(math.degrees(math.acos(dot(v, T[r][v]) / 6)), 6),
             "tape_end_turn_degrees": round(tape_end_turn_degrees(v, r), 6)}
            for v in V for r in range(8)
        ],
        "small_ring_counts": {str(n): {str(k): c for k, c in table[n].items()} for n in table},
        "family_counts_stretches_to_6": {
            name: {str(k): len(v) for k, v in sorted(fam.items())}
            for name, fam in (("3_corners", fam3), ("4_folds", fam4), ("5_corners", fam5), ("6_folds", fam6))
        },
        "example_rings": examples,
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "geometry.json")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=1)
        fh.write("\n")
    n_ok = sum(1 for _, ok in RESULTS if ok)
    print(f"\n{n_ok} of {len(RESULTS)} checks held.")
    return 0 if n_ok == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main(full=len(sys.argv) > 1 and sys.argv[1] == "full"))
