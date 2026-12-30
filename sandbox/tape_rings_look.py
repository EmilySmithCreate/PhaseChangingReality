"""Sandbox look, 28 December 2026: the tape picture on the box-diagonal lattice.

Re-runs, in one file, the counts made in chat on 28 December 2026 (handoff:
docs/handoffs/HANDOFF_2026-12-28_tape_picture.md). Nothing here is registered. Each expectation
below is "the chat's number comes back"; the chat's runs had no prediction written first.

The objects (all "ours", built from her words of the day; her words are in sandbox/NOTEBOOK.md):

* A step is one of the 24 long diagonals of a 1 x 1 x 2 box, the vectors (+-2, +-1, +-1) and
  their permutations. Its color is the direction its box points (which entry is the 2).
* A turn: the next step is the last one turned a third of the way round one of the cube's four
  corner lines (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1), either way. Eight next steps. Straight
  on and straight back are not among them.
* Kinds of turn, by the angle between the step and the pole: tight (|v.n| = 4), loose (2),
  flat (0). Hand: the sense of the spiral as the tape climbs (+1 right, -1 left, 0 for flat).
* The tape: a strip carried along the steps, folded plainly at each corner (parallel transport),
  its end turned about its own length only in thirds of a turn. A ring "closes as tape" when the
  sticky side meets itself.
* A fold is a flat turn. A stretch of coil is a run of tight turns of one hand. A wide bend is a
  loose turn.

Run:  python sandbox/tape_rings_look.py            (about three minutes)
      python sandbox/tape_rings_look.py quick      (the fast parts only, under a minute)
Output is printed; the kept copy is sandbox/out/tape_rings_look_run1.txt.
"""
from __future__ import annotations

import collections
import itertools
import math
import sys

# ----------------------------------------------------------------------------- the lattice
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


T, AX, SENSE = [], [], []
for _s in POLES:
    T.append({v: _flip(_cyc(_flip(v, _s)), _s) for v in V})  # +120 degrees about the pole
    AX.append(_s)
    SENSE.append(+1)
    T.append({v: _flip(_cyc2(_flip(v, _s)), _s) for v in V})  # -120 degrees about the pole
    AX.append(_s)
    SENSE.append(-1)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def kind(v, r):
    return {4: "tight", 2: "loose", 0: "flat"}[abs(dot(v, AX[r]))]


def hand(v, r):
    d = dot(v, AX[r])
    return 0 if d == 0 else (1 if d > 0 else -1) * SENSE[r]


def color(v):
    return "xyz"[[abs(c) for c in v].index(2)]


# every allowed turn v -> w: (net tight hand, net loose hand, kind letter)
TURN = {}
for _v in V:
    for _r in range(8):
        _k = kind(_v, _r)
        _h = hand(_v, _r)
        TURN[(_v, T[_r][_v])] = (_h if _k == "tight" else 0, _h if _k == "loose" else 0, _k[0])
NEXT = {v: [w for w in V if (v, w) in TURN] for v in V}

# ----------------------------------------------------------------------------- small linear algebra


def _unit(a):
    n = math.sqrt(dot(a, a))
    return (a[0] / n, a[1] / n, a[2] / n)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _rot(axis, ang, x):
    """Rodrigues: x turned by ang about the unit axis."""
    k = _unit(axis)
    c, s = math.cos(ang), math.sin(ang)
    kx = _cross(k, x)
    kd = dot(k, x)
    return tuple(x[i] * c + kx[i] * s + k[i] * kd * (1 - c) for i in range(3))


def _fold(a, b, x):
    """x carried through a plain fold from step a to step b (the least turn taking a to b)."""
    ua, ub = _unit(a), _unit(b)
    k = _cross(ua, ub)
    s = math.sqrt(dot(k, k))
    return _rot(k, math.atan2(s, dot(ua, ub)), x)


def _angle_about(w, f0, f1):
    uw = _unit(w)
    return math.atan2(dot(_cross(f0, f1), uw), dot(f0, f1))


def _frame(v):
    f = _cross(v, (0.3, 0.5, -0.7))
    return _unit(f)


def end_twist_degrees(v, r):
    """How far a third of a turn about pole r turns the tape's end, against a plain fold."""
    w = T[r][v]
    f = _frame(v)
    folded = _fold(v, w, f)
    turned = _rot(AX[r], SENSE[r] * 2 * math.pi / 3, f)
    return math.degrees(_angle_about(w, folded, turned))


def fold_holonomy_turns(steps):
    """Turns by which the sticky side comes back rotated after plain folds all round a ring."""
    f0 = _frame(steps[0])
    f = f0
    n = len(steps)
    for i in range(n):
        f = _fold(steps[i], steps[(i + 1) % n], f)
    return _angle_about(steps[0], f0, f) / (2 * math.pi)


# ----------------------------------------------------------------------------- look 1: the eight turns
def look_turns():
    print("LOOK 1. The eight ways on from a corner, for the arriving step (2, 1, 1), color x")
    print("  next step      kind   hand  color  path bends  tape end turns")
    v = (2, 1, 1)
    out = {}
    for r in range(8):
        w = T[r][v]
        bend = math.degrees(math.acos(dot(v, w) / 6))
        tw = end_twist_degrees(v, r)
        out[kind(v, r)] = abs(tw)
        print(f"  {str(w):14s} {kind(v, r):6s} {hand(v, r):+d}    {color(w)}      {bend:6.2f}      {tw:+8.3f}")
    exact_t = 120 - math.degrees((3 * math.acos(5 / 11) - math.pi) / 3)
    exact_l = 120 - math.degrees((3 * math.acos(-1 / 5) - math.pi) / 3)
    print(f"  closed forms: tight {exact_t:.3f}, loose {exact_l:.3f} degrees")
    ok = abs(out["tight"] - 117.036) < 1e-3 and abs(out["loose"] - 78.463) < 1e-3 and out["flat"] < 1e-9
    print("  E1 (tight 117.036, loose 78.463, flat 0):", "HELD" if ok else "FAILED")
    print(f"  widths: loose over tight = {math.sqrt((6 - 4 / 3) / (6 - 16 / 3)):.4f} (root 7)")
    return ok, out


# ----------------------------------------------------------------------------- look 2: every small ring
def _walks(v0, m, allow):
    out = []

    def rec(seq, d, s_t, s_l):
        if len(seq) == m:
            out.append((seq[-1], d, s_t, s_l, tuple(seq)))
            return
        v = seq[-1]
        for w in NEXT[v]:
            a, b, k = TURN[(v, w)]
            if k not in allow:
                continue
            seq.append(w)
            rec(seq, add(d, w), s_t + a, s_l + b)
            seq.pop()

    rec([v0], v0, 0, 0)
    return out


def _simple(steps):
    p = (0, 0, 0)
    seen = set()
    for v in steps:
        if p in seen:
            return False
        seen.add(p)
        p = add(p, v)
    return p == (0, 0, 0)


def rings_by_steps(n, allow="tlf", balanced_only=True):
    """Self-avoiding closed rings of n steps through the first step (2, 1, 1), up to where they start.

    Returns {(folds, wide bends, tight steps): count}. With balanced_only, only rings whose right-
    and left-handed tight steps balance, and loose steps likewise (the rings that close as tape).
    """
    u = (2, 1, 1)
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in V:
        for last, d, s_t, s_l, seq in _walks(w, m, allow):
            second[(w, last, d)].append((s_t, s_l, seq))
    tally = collections.Counter()
    seen = set()
    for last, d, s_t, s_l, seq in _walks(u, h, allow):
        for w in NEXT[last]:
            j1 = TURN[(last, w)]
            if j1[2] not in allow:
                continue
            for x in V:
                if (x, u) not in TURN:
                    continue
                j2 = TURN[(x, u)]
                if j2[2] not in allow:
                    continue
                for s_t2, s_l2, seq2 in second.get((w, x, (-d[0], -d[1], -d[2])), ()):
                    tt = s_t + s_t2 + j1[0] + j2[0]
                    ll = s_l + s_l2 + j1[1] + j2[1]
                    if balanced_only and (tt or ll):
                        continue
                    full = seq + seq2
                    c = min(full[i:] + full[:i] for i in range(n))
                    if c in seen or not _simple(full):
                        continue
                    seen.add(c)
                    ks = collections.Counter(TURN[(full[i], full[(i + 1) % n])][2] for i in range(n))
                    tally[(ks["f"], ks["l"], ks["t"])] += 1
    return dict(tally)


def look_small_rings(nmax=12):
    print(f"\nLOOK 2. Every ring of up to {nmax} steps that closes as tape, as (folds, wide bends, tight steps): count")
    table = {}
    for n in range(3, nmax + 1):
        table[n] = rings_by_steps(n)
        print(f"  {n:2d} steps: {dict(sorted(table[n].items()))}")
    e = []
    e.append(("E2a three steps: only the triangle (2 through the first step)", table[3] == {(3, 0, 0): 2}))
    e.append(("E2b four steps: only four wide bends (4)", table[4] == {(0, 4, 0): 4}))
    e.append(("E2c nothing at five, six or seven steps", not table[5] and not table[6] and not table[7]))
    e.append(
        (
            "E2d nine steps: (3,2,4) 36, (3,4,2) 60, (3,6,0) 68",
            table[9] == {(3, 2, 4): 36, (3, 4, 2): 60, (3, 6, 0): 68},
        )
    )
    if nmax >= 11:
        e.append(("E2e eleven steps, three folds and no coil: 838", table[11].get((3, 8, 0)) == 838))
    if nmax >= 12:
        e.append(
            (
                "E2f twelve steps, six folds: (6,2,4) 256, (6,4,2) 1768, (6,6,0) 1074",
                (table[12].get((6, 2, 4)), table[12].get((6, 4, 2)), table[12].get((6, 6, 0))) == (256, 1768, 1074),
            )
        )
    for name, ok in e:
        print("  " + name + ":", "HELD" if ok else "FAILED")
    nf = {n: rings_by_steps(n, allow="tl") for n in range(3, 11)}
    first = min(n for n, t in nf.items() if t)
    print(f"  with no fold allowed: smallest ring has {first} steps, make-up {nf[first]}")
    ok_nf = first == 4 and nf[4] == {(0, 4, 0): 4}
    print("  E2g no fold: no three-step ring, the four-step loop is the smallest:", "HELD" if ok_nf else "FAILED")
    return all(ok for _, ok in e) and ok_nf, table


# ----------------------------------------------------------------------------- look 3: corners and stretches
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


def _chains(v0, k, nmax, loose_ok):
    """k segments from step v0; a segment is a stretch of tight turns of one hand, then one bend."""
    out = [((0, 0, 0), v0, 0, 0, 0, ())]
    for _ in range(k):
        nxt = []
        for d, v, s_t, s_l, nf, par in out:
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
                        if kd == "l" and not loose_ok:
                            continue
                        nxt.append((e, T[b][v1], s_t + h * a, s_l + hb, nf + (kd == "f"), par + ((a * h, b),)))
        out = nxt
    return out


def _expand(u, par):
    steps = []
    v = u
    for ah, b in par:
        a = abs(ah)
        if a:
            r = _TIGHT[(v, 1 if ah > 0 else -1)]
            for _ in range(a):
                steps.append(v)
                v = T[r][v]
        steps.append(v)
        v = T[b][v]
    return steps


def corner_rings(corners, nmax, loose_ok):
    """Rings of `corners` bends joined by stretches of tight spiral up to nmax steps, closing as tape.

    Returns {(folds, wide bends): sorted list of total tight steps}.
    """
    u = (2, 1, 1)
    k1 = (corners + 1) // 2
    k2 = corners - k1
    second = collections.defaultdict(list)
    for w in V:
        for d, v, s_t, s_l, nf, par in _chains(w, k2, nmax, loose_ok):
            if v == u:
                second[(w, d, s_t, s_l)].append((nf, par))
    found = collections.defaultdict(set)
    for d, v, s_t, s_l, nf, par in _chains(u, k1, nmax, loose_ok):
        for nf2, par2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t, -s_l), ()):
            full = par + par2
            if not _simple(_expand(u, full)):
                continue
            folds = nf + nf2
            found[(folds, corners - folds)].add(sum(abs(a) for a, _ in full))
    return {k: sorted(v) for k, v in found.items()}


def look_corners(quick=False):
    print("\nLOOK 3. Rings as corners joined by stretches of tight spiral, closing as tape")
    e = []
    r3 = corner_rings(3, 30, True)
    print("  3 corners (any kind), stretches to 30:", r3)
    e.append(("E3a three corners: only the bare triangle", r3 == {(3, 0): [0]}))
    r4 = corner_rings(4, 30, False)
    print("  4 folds, stretches to 30:", r4)
    want4 = [t for t in range(4, 117, 4) if t % 12]
    e.append(("E3b four folds: multiples of four that are not multiples of twelve, 4 to 116", r4 == {(4, 0): want4}))
    r5f = corner_rings(5, 14, False)
    print("  5 folds, stretches to 14:", r5f)
    e.append(("E3c five folds: none", r5f == {}))
    r5 = corner_rings(5, 13, True)
    print("  5 corners (any kind), stretches to 13:", r5)
    e.append(
        (
            "E3d five corners: always three folds and two wide bends; 4, 10, ... 52 tight steps",
            r5 == {(3, 2): list(range(4, 53, 6))},
        )
    )
    n6 = 14 if quick else 22
    r6 = corner_rings(6, n6, False)
    print(f"  6 folds, stretches to {n6}:", r6)
    top = 54 if quick else 84
    e.append(
        (
            f"E3e six folds: every multiple of six from 18 to {top} and nothing else"
            + ("" if quick else " (78 = thirteen mirror pairs among them)"),
            r6 == {(6, 0): list(range(18, top + 1, 6))},
        )
    )
    for name, ok in e:
        print("  " + name + ":", "HELD" if ok else "FAILED")
    return all(ok for _, ok in e)


# ----------------------------------------------------------------------------- look 4: the closing rule itself
def look_closing_rule():
    print("\nLOOK 4. The closing rule: plain folds bring the sticky side back turned by")
    print("        -(net tight) x 0.3251 - (net loose) x 0.2180 turns, so thirds can make it up only when both nets are zero")
    a_t = (120 - math.degrees((3 * math.acos(5 / 11) - math.pi) / 3)) / 360
    a_l = (120 - math.degrees((3 * math.acos(-1 / 5) - math.pi) / 3)) / 360
    worst = 0.0
    count = 0
    u = (2, 1, 1)
    for n in (8, 9, 10):
        h = n // 2
        m = n - h
        second = collections.defaultdict(list)
        for w in V:
            for last, d, s_t, s_l, seq in _walks(w, m, "tlf"):
                second[(w, last, d)].append((s_t, s_l, seq))
        for last, d, s_t, s_l, seq in _walks(u, h, "tlf"):
            if count >= 600:
                break
            for w in NEXT[last]:
                for x in V:
                    if (x, u) not in TURN:
                        continue
                    for _s_t2, _s_l2, seq2 in second.get((w, x, (-d[0], -d[1], -d[2])), ())[:1]:
                        full = seq + seq2
                        if not _simple(full):
                            continue
                        tt = sum(TURN[(full[i], full[(i + 1) % n])][0] for i in range(n))
                        ll = sum(TURN[(full[i], full[(i + 1) % n])][1] for i in range(n))
                        got = fold_holonomy_turns(list(full))
                        want = -(tt * a_t + ll * a_l)
                        diff = abs(((got - want + 0.5) % 1) - 0.5)
                        worst = max(worst, diff)
                        count += 1
    ok = count > 100 and worst < 1e-9
    print(f"  checked on {count} rings, balanced and not; largest difference {worst:.2e} turns")
    print("  E4 (the formula holds on every ring checked):", "HELD" if ok else "FAILED")
    return ok


# ----------------------------------------------------------------------------- look 5: the muon's weight
def look_muon():
    print("\nLOOK 5. The muon's weight on the six-cornered ring, by the story's mass rule and Weisskopf's cost")
    alpha = 1 / 137.035999
    m_planck = 1.220890e22  # MeV
    me, mmu = 0.51099895, 105.6583755

    def share(m):
        return (3 * alpha / (2 * math.pi)) * math.log(m_planck / m)

    u = me / (1 + share(me))

    def weight(parts):
        m = parts * u
        for _ in range(50):
            m = parts * u * (1 + share(m))
        return m

    print(f"  one part of leftover curl: {u:.4f} MeV; an electron's charge share: {share(me):.3f}")
    res = {}
    for base in (1, 9):
        res[base] = weight(16 * 13 + base)
        print(
            f"  leftover {base} part(s): 12, 13, 14 coils -> "
            f"{weight(16 * 12 + base):.1f}, {res[base]:.1f}, {weight(16 * 14 + base):.1f} MeV (measured {mmu:.1f})"
        )
    sets = {}
    for c in itertools.combinations_with_replacement((-2, -1, 1, 2), 6):
        if sum(c) == -3:
            sets[c] = sum(abs(x) for x in c)
    print("  six thirds adding to one whole charge: set, total thirds, leftover parts with one curl / two curls")
    for c, t in sorted(sets.items(), key=lambda kv: (kv[1], kv[0])):
        print(f"    {c}  {t}  {(4 - t) ** 2}  {(8 - t) ** 2}")
    ok = abs(res[1] - 105.1) < 0.05 and abs(res[9] - 109.1) < 0.05 and len(sets) == 5
    print("  E5 (105.1 and 109.1 MeV; five sets):", "HELD" if ok else "FAILED")
    return ok


def main(argv):
    quick = "quick" in argv
    held = []
    held.append(look_turns()[0])
    held.append(look_small_rings(10 if quick else 12)[0])
    held.append(look_corners(quick))
    held.append(look_closing_rule())
    held.append(look_muon())
    print("\nSUMMARY:", sum(held), "of", len(held), "looks held", "(quick)" if quick else "")
    return 0 if all(held) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
