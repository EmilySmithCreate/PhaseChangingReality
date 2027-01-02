"""Sandbox look, 30 December 2026 (UTC): our recheck of the outside review of that day.

The review as received: docs/handoffs/REVIEW_REPORT_2026-12-30.md. Our check of it, finding by finding:
docs/handoffs/REVIEW_RESPONSE_2026-12-30.md. Nothing here is registered; a look can kill and cannot crown.

No guess of ours is tested here. Each part makes one of the reviewer's calculations again with this
repository's own lattice code (tape_rings_look, energy_ledger_look, shape_numbers_look), so that a number
the record now quotes can be made again by anyone:

  1  the reviewer's four rings that hold a zigzag (a tight turn of one hand followed at once by one of the
     other, with no corner between): do they close, visit no point twice, and close as tape?
  2  steps that pass through each other between lattice points: on the 39 rings of a proton's kind, and on
     the 115 rings made of one piece laid down three times.
  3  the proton's charge radius and the charge part of the neutron's lead, taken together, with point
     twists and the weight at the three twists; and the most any mix of the three versions can give.
  4  the unit cubes one turn of a spiral passes through.
  5  charges spread along stretches: 1/distance taken between the middles of steps (as shape_numbers_look
     does) against 1/distance over the whole steps (numerically, 24 and then 72 points a step; two steps
     that share an end by a one-variable formula).

Run from the repository's top folder:  python -B sandbox/review_recheck_look.py [parts]
It prints and writes no file. Nothing here reads a ring of 42 tight turns or more.
"""
import collections
import itertools
import math
import sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import numpy as np  # noqa: E402

import tape_rings_look as R  # noqa: E402
import energy_ledger_look as L  # noqa: E402
import curl_each_look as K  # noqa: E402
import shape_numbers_look as S  # noqa: E402
import arrangement_by_makeup_look as M  # noqa: E402

PARTS = set(sys.argv[1:]) or {"1", "2", "3", "4", "5"}
U0 = (2, 1, 1)


def ring_steps(rg):
    n = rg.n
    out = []
    for i in range(n):
        p, q = rg.pts[i], rg.pts[(i + 1) % n]
        out.append(tuple(int(round(q[k] - p[k])) for k in range(3)))
    assert all(s in R.V for s in out), "a step is not a lattice step"
    return out


def describe(steps):
    n = len(steps)
    turns = [R.TURN[(steps[i], steps[(i + 1) % n])] for i in range(n)]
    kinds = collections.Counter(t[2] for t in turns)
    net_t = sum(t[0] for t in turns)
    net_l = sum(t[1] for t in turns)
    zig = sum(1 for i in range(n) if turns[i][0] and turns[(i + 1) % n][0] and turns[i][0] != turns[(i + 1) % n][0])
    return kinds, net_t, net_l, zig


# ----------------------------------------------------------------------------- 1
def part1():
    print("1. The review's four rings holding a zigzag (rotations numbered as tape_rings_look.T)")
    rows = [("4 folds, 12 tight", "0014233754407673"), ("3 folds, 2 wide, 8 tight", "0060675230552"),
            ("3 folds, 2 wide, 10 tight", "000363375536673"), ("6 folds, 8 tight", "00156237533042")]
    for label, seq in rows:
        v = U0
        steps = [v]
        for d in seq[:-1]:
            v = R.T[int(d)][v]
            steps.append(v)
        back_dir = R.T[int(seq[-1])][steps[-1]] == U0
        total = tuple(sum(s[k] for s in steps) for k in range(3))
        kinds, net_t, net_l, zig = describe(steps)
        simple = R._simple(steps)
        cross = L.crossings(L._points(R, steps), steps)
        hol = R.fold_holonomy_turns(steps)
        thirds = abs(hol * 3 - round(hol * 3)) < 1e-9
        print(f"   {label}: {len(steps)} steps; back to the first step's direction {back_dir}; back to the first point {total == (0, 0, 0)};")
        print(f"      folds {kinds.get('f', 0)}, wide bends {kinds.get('l', 0)}, tight turns {kinds.get('t', 0)}; net tight {net_t}, net wide {net_l};")
        print(f"      no point twice {simple}; steps crossing between points {cross}; tape comes back turned {hol:+.6f} of a turn (whole thirds: {thirds});")
        print(f"      places where a tight turn of one hand is followed at once by one of the other: {zig}")
    print()


# ----------------------------------------------------------------------------- 2
def part2():
    print("2. Steps that pass through each other between lattice points (energy_ledger_look.crossings, exact)")
    rings = M.proton_kind_rings(34)
    bad = 0
    for rg in rings.values():
        steps = ring_steps(rg)
        if L.crossings(L._points(R, steps), steps):
            bad += 1
    print(f"   the 39 rings of a proton's kind to 34 tight turns: {len(rings)} read, {bad} with steps that cross")
    # the review's own example, by hand
    p, a, q, b = (3, 1, 2), (-2, 1, -1), (2, 1, 1), (1, 1, 2)
    x = tuple(p[k] + a[k] / 3 for k in range(3))
    y = tuple(q[k] + b[k] / 3 for k in range(3))
    print(f"   the review's example: (3,1,2) + (-2,1,-1)/3 = {tuple(round(c, 6) for c in x)}; (2,1,1) + (1,1,2)/3 = {tuple(round(c, 6) for c in y)}")
    import same_hand_stretches_look as H
    tried, found = H.threefold_rings()
    crossed = with_coil = crossed_coil = 0
    for key, val in found.items():
        steps = val[5]
        tight = describe(steps)[0].get("t", 0)
        c = L.crossings(L._points(R, steps), steps)
        with_coil += tight > 0
        if c:
            crossed += 1
            crossed_coil += tight > 0
            print(f"      crossing ring: {len(steps)} steps, {tight} tight turns, {c} crossing(s), corners in a piece {val[0]}, stretches {val[2]}")
    print(f"   rings of one piece laid down three times: {len(found)} ({with_coil} with coil); with steps that cross: {crossed} ({crossed_coil} with coil)")
    print()


# ----------------------------------------------------------------------------- 3
def ledger_need():
    up = 4 * K.U * (1 + (4 / 9) * K.S_E + K.S_E)
    down = 9 * K.U * (1 + (1 / 9) * K.S_E + K.S_E)
    return down - up, (down - up) - (K.MN - K.MP)


def part3():
    print("3. The proton's radius and the charge part of the neutron's lead, together (weight at the three twists, point twists)")
    gap_quarks, need = ledger_need()
    a = math.sqrt(3) * K.R_P
    e = K.AHC / (3 * a)
    unit = K.AHC / K.R_P
    print(f"   the like pair's distance from the radius: {a:.5f} fm; charge part alpha h-bar c / (3 a) = {e:.5f} MeV; as (b) = 1/(3 sqrt 3) = {1 / (3 * math.sqrt(3)):.5f}")
    print(f"   the rule's down minus up: {gap_quarks:.5f} MeV; the charge part it needs: {need:.5f} MeV, (b) = {need / unit:.6f}")
    print(f"   neutron minus proton it would then give: {gap_quarks - e:.5f} MeV against {K.MN - K.MP:.5f} measured; short by {need - e:.5f} MeV")
    err = 0.0006 / K.R_P
    print(f"   the radius' error carries to the charge part as {e * err:.5f} MeV")
    # mixing the three versions on one ring
    rings = M.proton_kind_rings(34)
    best = (0.0, None)
    worst_ratio = 0.0
    grid = [i / 200 for i in range(201)]
    for rg in rings.values():
        f = rg.folds
        d = sorted(S._dist(f[i], f[j]) for i, j in ((0, 1), (0, 2), (1, 2)))
        worst_ratio = max(worst_ratio, d[2] / d[0])
        for p1 in grid:
            for p2 in grid:
                if p1 + p2 > 1 + 1e-12:
                    continue
                w = (p1, p2, max(0.0, 1 - p1 - p2))
                m2 = sum(wi * di * di for wi, di in zip(w, d))
                inv = sum(wi / di for wi, di in zip(w, d))
                bb = math.sqrt(m2) * inv / (3 * math.sqrt(3))
                if bb > best[0]:
                    best = (bb, (rg.tight, w, d))
    print(f"   largest ratio of fold distances on one ring: {worst_ratio:.5f}")
    r = worst_ratio
    two = max(math.sqrt(p + (1 - p) * r * r) * (p + (1 - p) / r) for p in [i / 100000 for i in range(100001)]) / (3 * math.sqrt(3))
    print(f"   the bound from mixing the shortest and the longest at that ratio: (b) at most {two:.6f} = {two * unit:.4f} MeV")
    print(f"   largest found over every mix of the three versions on each of the {len(rings)} rings (steps of 1/200): (b) {best[0]:.6f} = {best[0] * unit:.4f} MeV, on a ring of {best[1][0]} tight turns")
    print(f"   needed: (b) {need / unit:.6f} = {need:.4f} MeV")
    print()


# ----------------------------------------------------------------------------- 4
def part4():
    print("4. The cubes a spiral of one hand passes through in one turn (three steps)")
    v = U0
    r = R._TIGHT[(v, 1)]
    seq = [v, R.T[r][v], R.T[r][R.T[r][v]]]
    p = (0, 0, 0)
    seen = []
    for s in seq:
        cubes = set()
        for k in range(1, 4000):
            t = k / 4000
            x = tuple(p[i] + s[i] * t for i in range(3))
            if any(abs(c - round(c)) < 1e-9 for c in x):
                continue
            cubes.add(tuple(math.floor(c) for c in x))
        seen.append(cubes)
        p = R.add(p, s)
    allc = set().union(*seen)
    print(f"   steps {seq}; moved {p}")
    print(f"   unit cubes each step passes through: {[len(c) for c in seen]}; different cubes in the three steps: {len(allc)}")
    line_cubes = {(i, i, i) for i in range(4)}
    print(f"   of those, cubes on the line of travel (i, i, i): {len(allc & line_cubes)}")
    print()


# ----------------------------------------------------------------------------- 5
def adjacent_mean_inverse(cos_t, length):
    """Mean of 1/distance for two straight pieces of one length that share an end, angle between them cos_t.

    (2/L) x integral from 0 to pi/4 of 1 / (cos(phi) sqrt(1 - sin(2 phi) cos_t)), by Simpson's rule.
    """
    n = 4000
    h = (math.pi / 4) / n
    tot = 0.0
    for i in range(n + 1):
        phi = i * h
        f = 1 / (math.cos(phi) * math.sqrt(1 - math.sin(2 * phi) * cos_t))
        tot += f * (1 if i in (0, n) else 4 if i % 2 else 2)
    return (2 / length) * tot * h / 3


def pair_mean_inverse(p, a, q, b, m):
    t = (np.arange(m) + 0.5) / m
    x = np.array(p, float)[None, :] + t[:, None] * np.array(a, float)[None, :]
    y = np.array(q, float)[None, :] + t[:, None] * np.array(b, float)[None, :]
    d = np.sqrt(((x[:, None, :] - y[None, :, :]) ** 2).sum(-1))
    return float((1 / d).mean())


def matrices(steps, m):
    n = len(steps)
    pts = L._points(R, steps)
    length = math.sqrt(6)
    mids = [tuple(pts[i][k] + steps[i][k] / 2 for k in range(3)) for i in range(n)]
    wm = [[0.0] * n for _ in range(n)]
    wc = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            wm[i][j] = wm[j][i] = 1 / S._dist(mids[i], mids[j])
            if j == i + 1 or (i == 0 and j == n - 1):
                first, second = (i, j) if j == i + 1 else (j, i)
                cos_t = -R.dot(steps[first], steps[second]) / 6
                val = adjacent_mean_inverse(cos_t, length)
            else:
                val = pair_mean_inverse(pts[i], steps[i], pts[j], steps[j], m)
            wc[i][j] = wc[j][i] = val
    return wm, wc


def part5(m):
    print(f"5. Charges spread along stretches: 1/distance by midpoints (as the look) against whole steps ({m} points a step; shared ends by formula)")
    _gap, need = ledger_need()
    b_need = need * K.R_P / K.AHC
    tol_a, tol_b = abs(S.A_PLAIN) / 10, b_need / 10
    rings = M.proton_kind_rings(34)
    rows = {"mid": [], "whole": []}
    placements = 0
    for rg in rings.values():
        steps = ring_steps(rg)
        wm, wc = matrices(steps, m)
        # folds: points, the same either way
        r2, inv = S.place_folds(rg)
        got = S.read_versions(S.versions(r2, inv), rg.length)
        for g in got:
            placements += 1
            if g:
                rows["mid"].append((g[0], g[1], rg.tight, "F"))
                rows["whole"].append((g[0], g[1], rg.tight, "F"))
        for trio in itertools.combinations(range(5), 3):
            sets = [rg.stretches[s] for s in trio]
            r2 = [sum(S._n2(rg.mids[i]) + S.STEP2 / 12 for i in st) / len(st) for st in sets]
            for name, w in (("mid", wm), ("whole", wc)):
                inv = [[0.0] * 3 for _ in range(3)]
                for i in range(3):
                    for j in range(3):
                        if i != j:
                            inv[i][j] = sum(w[p][q] for p in sets[i] for q in sets[j]) / (len(sets[i]) * len(sets[j]))
                for g in S.read_versions(S.versions(r2, inv), rg.length):
                    if name == "mid":
                        placements += 1
                    if g:
                        rows[name].append((g[0], g[1], rg.tight, "S", trio))
    print(f"   rings {len(rings)}; placements and versions {placements}; with a positive radius squared {len(rows['mid'])}")
    print(f"   targets: (a) {S.A_PLAIN:+.5f} (within {tol_a:.4f}; measured error {S.A_ERR:.4f}); (b) {b_need:.6f} (within {tol_b:.4f})")
    print("                                                    midpoints   whole steps")
    def count(f):
        return [sum(1 for x in rows[k] if f(x)) for k in ("mid", "whole")]
    lines = [
        ("near (a), within a tenth", lambda x: abs(x[0] - S.A_PLAIN) <= tol_a),
        ("near (b), within a tenth", lambda x: abs(x[1] - b_need) <= tol_b),
        ("near both", lambda x: abs(x[0] - S.A_PLAIN) <= tol_a and abs(x[1] - b_need) <= tol_b),
        ("(b) at the needed value or more", lambda x: x[1] >= b_need),
        ("  of those, under 22 tight turns", lambda x: x[1] >= b_need and x[2] < 22),
        ("(a) inside the measured error and near (b)", lambda x: abs(x[0] - S.A_PLAIN) <= S.A_ERR and abs(x[1] - b_need) <= tol_b),
    ]
    for label, f in lines:
        c = count(f)
        print(f"   {label:46s} {c[0]:9d} {c[1]:13d}")
    print("   at 16 tight turns, placements with (b) at the needed value or more by whole steps:")
    for xm, xw in zip(rows["mid"], rows["whole"]):
        if xw[2] == 16 and xw[1] >= b_need:
            print(f"      (a) {xw[0]:+.6f}; (b) by midpoints {xm[1]:.6f}, by whole steps {xw[1]:.6f}; stretches {xw[4] if len(xw) > 4 else 'folds'}")
    big = max(abs(xw[1] - xm[1]) / xm[1] for xm, xw in zip(rows["mid"], rows["whole"]))
    print(f"   largest change in (b) from midpoints to whole steps: {100 * big:.1f} percent")
    print()


if "1" in PARTS:
    part1()
if "3" in PARTS:
    part3()
if "4" in PARTS:
    part4()
if "5" in PARTS:
    part5(24)
    part5(72)
if "2" in PARTS:
    part2()
