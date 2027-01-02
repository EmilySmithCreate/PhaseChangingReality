"""The arrangement goes by the makeup: three alike equidistant; opposite twists together, one on the other side.

A sandbox look, 30 December 2026 (UTC). Ours, unverified, not registered; it can kill and cannot crown.

Her words of the day (notebook; spelling fixed): "just the arrangements that differ based on quark types: 3
equidistant, opposite hands twist together with one hand on other side, etc". Read (ours, hers to correct):
three alike twists sit at equal distances; in a makeup with twists of both hands (a proton's up, up, down;
a neutron's up, down, down) two twists of opposite hand sit together and the third is on the other side.

What is checked. The two measured radii (the proton's charge radius and the neutron's charge spread, as
kept in curl_each_look.py) against that arrangement, as arithmetic; and where the three folds of a proton's
kind of ring sit on the lattice (the rings of the third look of 29 December, shape_numbers_look.py, to 34
tight turns: under six coils; nothing at 7 coils or more is touched).

Assumptions, all ours: a neutron is a proton with up and down exchanged; each twist is a point carrying its
charge (up +2/3, down -1/3); the middle is the middle of the weight. Two readings of the weight are used
and kept apart: the weight sits with the three twists in equal parts (her "A coil holds each quark", said of
three ups and carried here to a proton by us), or it is spread evenly along the tape (the third look's
reading).

Checks written before the run, with the value expected. E0 to E4 are arithmetic done by hand first and are
not predictions. L2 and L3 are guesses that can fail. L1, L5 follow from E0 and are restated on the lattice.
L4 restates a result already known (check S3 of the third look failed: 12 of 39).

  E0  With equal weights at the three twists, for any triangle: the proton's mean-square charge radius is a
      third of the squared distance between its two alike twists, and the neutron's is (b^2 + c^2 - 2 a^2)/9,
      a being the distance between the two alike twists and b, c the two distances between unlike ones.
  E1  Three at equal distances: the neutron's spread is exactly 0.
  E2  Two of opposite hand on one spot, the third opposite: neutron over proton is exactly -1/3.
  E3  The other reading (the two alike together, the odd one opposite): the proton's mean-square radius is
      exactly 0 and the neutron's spread is positive. Both against the measurements.
  E4  On a circle, the measured ratio asks for the opposite pair between 80 and 88 degrees apart (120 would
      be equal thirds); by hand, ratio = (1 - 2 cos(half the angle)) / 3.
  L1  Weight at the folds, odd twist on the fold of the close pair that faces the far fold (so the alike
      pair is the farthest-apart pair): the neutron's spread is negative on every ring.
  L2  (a guess) On more than half the rings the two closest folds are under 0.7 of the two farthest apart.
  L3  (a guess) Weight at the folds, odd twist on the other fold of the close pair: negative on more than
      half the rings.
  L4  (known) Weight spread along the tape, alike pair on the two folds farthest apart: negative on 12 of 39.
  L5  Weight at the folds, odd twist on the far fold (the other reading): positive on every ring.

Part D was added after the first run (kept: out/arrangement_by_makeup_look_run1.txt), having seen that L2 and
L3 failed: the three folds are mostly near equal distances apart, so the ring's folds alone do not show "two
together, one on the other side". Part D reads where the two wide bends sit among the five corners, because
she said "Yes, proceed" (28 December) to "is a wide bend made only where opposite twists pull together?".
Its checks, written before the second run and after seeing part C (so they are guesses made knowing part C):

  D1  (a guess) On every ring the closest two of the five corners are a fold and a wide bend.
  D2  (a guess) On more than half the rings the two wide bends follow one another along the tape, so two
      folds have the wide bends between them and the third fold is on the other side of the loop.
  D3  (a guess) On those rings, the two folds with the wide bends between them are the closest two folds in
      space on more than half.
  D4  (no guess; reported) On those rings, weight at the folds, the odd twist on one of the two folds beside
      the wide bends: how often the neutron's spread is negative, for each of the two.

After the second run (kept: out/arrangement_by_makeup_look_run2.txt), in which D1 and D3 failed (the two folds
beside the wide bends are the farthest two folds on 27 of 30 rings and the closest on none), three things were added to part D with
no guess, all reported: the third place for the odd twist (the fold across the loop from the wide bends), the
same counts with the weight spread along the tape, and a table of distances for the smallest ring.

After the third run (kept: out/arrangement_by_makeup_look_run3.txt) a fresh reader read this script
(docs/handoffs/AUDIT_2026-12-30.md, the third reader). Two of its findings are taken here. First, what the
thirteen checks are worth: E0 to E4 are arithmetic done by hand first; L1 and L5 are true by construction
(they follow from E0); L4 is a known number coming back. Only five were guesses that could fail: L2, L3, D1,
D2 and D3. Four of the five failed; D2, the one that held, was written after part C had been seen. Second,
part C names the folds by which two are closest, and on many rings two pairs of folds are exactly tied for
closest, so those names are settled there by the order of a sort: the counts in part C with the weight along
the tape "at the end" and "on the far fold" depend on that and are not to be quoted. Part E, added for this
and reported with no guess, counts the ties exactly (squared distances between lattice points are whole
numbers), and for each reading of the weight counts how many of a ring's three folds give the measured sign,
with no fold named by closeness.
"""
import collections
import math
import os
import random
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curl_each_look as K  # noqa: E402  (the measured radii, one home)
import shape_numbers_look as S  # noqa: E402  (the five-cornered rings, their folds)

A_MEAS = K.R2_N / K.R_P ** 2
A_ERR = abs(A_MEAS) * math.sqrt((0.0017 / abs(K.R2_N)) ** 2 + (2 * 0.0006 / K.R_P) ** 2)
RESULTS = []


def held(name, ok, text):
    RESULTS.append((name, ok))
    print("  [%s] %s: %s" % (name, "HELD" if ok else "FAILED as written", text))


def d2(p, q):
    return sum((x - y) * (x - y) for x, y in zip(p, q))


def radii_by_weights_at_twists(odd, like1, like2):
    """Mean-square charge radii (proton, neutron) with three equal weights at the three points, exactly."""
    pts = (odd, like1, like2)
    c = tuple(sum(p[i] for p in pts) / 3 for i in range(len(odd)))
    r_odd, r_1, r_2 = (d2(p, c) for p in pts)
    proton = F(2, 3) * (r_1 + r_2) - F(1, 3) * r_odd
    neutron = F(2, 3) * r_odd - F(1, 3) * (r_1 + r_2)
    return proton, neutron


def part_a():
    print("A. Three point twists with equal weights (exact, in fractions)")
    rng = random.Random(20261230)
    ok = True
    for _ in range(200):
        pts = [tuple(F(rng.randint(-9, 9)) for _ in range(3)) for _ in range(3)]
        odd, l1, l2 = pts
        a2, b2, c2 = d2(l1, l2), d2(odd, l1), d2(odd, l2)
        proton, neutron = radii_by_weights_at_twists(odd, l1, l2)
        ok = ok and proton == a2 / 3 and neutron == (b2 + c2 - 2 * a2) / 9
    held("E0", ok, "proton = a^2 / 3 and neutron = (b^2 + c^2 - 2 a^2) / 9 on 200 random triangles")
    # E1: equal distances (a triangle with all sides equal, in three dimensions so that it is exact)
    tri = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))
    proton, neutron = radii_by_weights_at_twists(*tri)
    print("   three at equal distances: proton %s, neutron %s (in squared sides: side^2 = 2)" % (proton, neutron))
    held("E1", neutron == 0, "three at equal distances give no spread")
    # E2: opposite pair on one spot (odd and one alike), the other alike opposite
    odd, l1, l2 = (F(-1),), (F(-1),), (F(2),)
    proton, neutron = radii_by_weights_at_twists(odd, l1, l2)
    print("   opposite pair on one spot, third opposite: proton %s, neutron %s, ratio %s" % (proton, neutron, neutron / proton))
    held("E2", neutron / proton == F(-1, 3), "ratio exactly -1/3; measured %.4f +- %.4f" % (A_MEAS, A_ERR))
    # E3: the alike pair on one spot, the odd one opposite
    odd, l1, l2 = (F(2),), (F(-1),), (F(-1),)
    proton, neutron = radii_by_weights_at_twists(odd, l1, l2)
    print("   alike pair on one spot, odd one opposite: proton %s, neutron %s" % (proton, neutron))
    held("E3", proton == 0 and neutron > 0, "the other reading: proton radius 0 and the neutron's spread positive")


def part_b():
    print("B. What the two measured radii ask of the arrangement (weights at the twists; points)")
    print("   measured: proton radius %.4f fm (squared %.4f), neutron spread %.4f fm^2; ratio %.4f +- %.4f"
          % (K.R_P, K.R_P ** 2, K.R2_N, A_MEAS, A_ERR))
    print("   between -1/3 (opposite pair on one spot) and 0 (equal distances): %.2f of the way from 0"
          % (A_MEAS / (-1 / 3)))
    # on a circle: ratio = (1 - 2 cos(half angle)) / 3
    half = math.degrees(math.acos((1 - 3 * A_MEAS) / 2))
    lo = math.degrees(math.acos((1 - 3 * (A_MEAS - A_ERR)) / 2))
    hi = math.degrees(math.acos((1 - 3 * (A_MEAS + A_ERR)) / 2))
    print("   on a circle: the opposite pair %.1f degrees apart (%.1f to %.1f), the third %.1f from each; equal thirds: 120"
          % (2 * half, 2 * min(lo, hi), 2 * max(lo, hi), 180 - half))
    # brute check of the circle formula
    worst = 0.0
    for deg in range(1, 90):
        al = math.radians(deg)
        odd, l1, l2 = (math.cos(al), math.sin(al)), (math.cos(al), -math.sin(al)), (-1.0, 0.0)
        c = tuple((odd[i] + l1[i] + l2[i]) / 3 for i in range(2))
        r = [d2(p, c) for p in (odd, l1, l2)]
        ratio = ((2 / 3) * r[0] - (1 / 3) * (r[1] + r[2])) / ((2 / 3) * (r[1] + r[2]) - (1 / 3) * r[0])
        worst = max(worst, abs(ratio - (1 - 2 * math.cos(al)) / 3))
    print("   the circle's formula against the sum, 1 to 89 degrees: largest difference %.1e" % worst)
    held("E4", 80 <= 2 * half <= 88 and worst < 1e-12, "the opposite pair between 80 and 88 degrees apart")
    # numbers that do not depend on a spread common to all three twists
    gap = -9 * K.R2_N / 2
    print("   whatever each twist's own spread: (alike pair's distance)^2 less the mean of the two unlike (distance)^2")
    print("     = -9/2 x the neutron's spread = %.3f +- %.3f fm^2" % (gap, 4.5 * 0.0017))
    a_plain = math.sqrt(3) * K.R_P
    print("   with no spread of their own: the two alike twists %.3f fm apart, the unlike ones %.3f fm (root mean square)"
          % (a_plain, math.sqrt(a_plain ** 2 - gap)))
    print("   the opposite pair on one spot needs each twist spread by %.3f fm^2 to give both radii (two numbers from two: a fit)"
          % (K.R_P ** 2 + 3 * K.R2_N))
    smear = 0.27
    print("   with the %.2f fm^2 Isgur's paper gives for the quarks' own smear: neutron %.4f fm^2, measured %.4f"
          % (smear, -(K.R_P ** 2 - smear) / 3, K.R2_N))


_RINGS = {}


def proton_kind_rings(cap):
    if cap not in _RINGS:
        rings = {}
        for full, steps in S.five_corner_rings(cap):
            rg = S.Ring(full, steps)
            if len(rg.folds) == 3 and len(rg.wides) == 2:
                rings.setdefault(rg.key(), rg)
        _RINGS[cap] = rings
    return _RINGS[cap]


def part_d(cap=34):
    print("D. Where the two wide bends sit among the five corners (read from the wiring), to %d tight turns" % cap)
    rings = proton_kind_rings(cap)
    by_size = collections.defaultdict(list)
    for rg in rings.values():
        by_size[rg.tight].append(rg)
    tot = collections.Counter()
    closest_kinds = collections.Counter()
    table = []
    for size in sorted(by_size):
        line = collections.Counter()
        gaps, flank_ratio = [], []
        for rg in by_size[size]:
            cs = sorted(rg.corners)  # (place along the tape, kind), in the tape's order
            m = len(cs)
            pos = [rg.pts[i] for i, _ in cs]
            _, x, y = min((d2(pos[a], pos[b]), a, b) for a in range(m) for b in range(a + 1, m))
            pair = "".join(sorted(cs[x][1] + cs[y][1]))
            closest_kinds[pair] += 1
            line["closest " + pair] += 1
            tot["rings"] += 1
            wi = [q for q in range(m) if cs[q][1] == "l"]
            if (wi[1] - wi[0]) % m not in (1, m - 1):
                line["apart"] += 1
                continue
            tot["together"] += 1
            line["together"] += 1
            w0, w1 = (wi[0], wi[1]) if (wi[1] - wi[0]) % m == 1 else (wi[1], wi[0])
            fa, fb, fk = (w0 - 1) % m, (w1 + 1) % m, (w1 + 2) % m
            assert cs[fa][1] == cs[fb][1] == cs[fk][1] == "f" and len({fa, fb, fk}) == 3
            sa = (cs[w0][0] - cs[fa][0]) % rg.n
            sb = (cs[fb][0] - cs[w1][0]) % rg.n
            gaps.append((min(sa, sb), max(sa, sb), (cs[w1][0] - cs[w0][0]) % rg.n))
            near, other = (fa, fb) if sa <= sb else (fb, fa)
            dd = {frozenset(p): d2(pos[p[0]], pos[p[1]]) for p in ((fa, fb), (fa, fk), (fb, fk))}
            flank = dd[frozenset((fa, fb))]
            flank_ratio.append(math.sqrt(flank / max(dd.values())))
            if flank == min(dd.values()):
                tot["flank_closest"] += 1
                line["flank closest"] += 1
            if flank == max(dd.values()):
                tot["flank_farthest"] += 1
            if size == min(by_size) and not tot["table"]:
                tot["table"] += 1
                names = {fa: "fold A", w0: "wide bend 1", w1: "wide bend 2", fb: "fold B", fk: "fold C"}
                order = [fa, w0, w1, fb, fk]
                table = ["      the smallest ring, %d steps (a step is %.2f long), its corners in the tape's order:" % (rg.n, math.sqrt(S.STEP2))]
                table.append("         " + " - ".join("%s - %d step%s" % (names[q], (cs[order[(t + 1) % m]][0] - cs[q][0]) % rg.n,
                                                                             "" if (cs[order[(t + 1) % m]][0] - cs[q][0]) % rg.n == 1 else "s")
                                                        for t, q in enumerate(order)) + " - back to fold A")
                for a in range(m):
                    for b in range(a + 1, m):
                        table.append("         %s to %s: %.2f" % (names[order[a]], names[order[b]], math.sqrt(d2(pos[order[a]], pos[order[b]]))))

            def ratio(odd, l1, l2):
                a2, b2, c2 = d2(pos[l1], pos[l2]), d2(pos[odd], pos[l1]), d2(pos[odd], pos[l2])
                return (b2 + c2 - 2 * a2) / (3 * a2)

            def by_tape(odd, l1, l2):
                n_odd, n_1, n_2 = (sum(v * v for v in pos[q]) for q in (odd, l1, l2))
                return (2 / 3) * n_odd - (1 / 3) * (n_1 + n_2)

            for tag, odd, l1, l2 in (("near", near, other, fk), ("other", other, near, fk), ("across", fk, fa, fb)):
                if ratio(odd, l1, l2) < 0:
                    tot[tag + "_neg"] += 1
                    line[tag + " negative"] += 1
                if by_tape(odd, l1, l2) < 0:
                    tot[tag + "_tape_neg"] += 1
        print("   %2d tight turns, %2d rings: %s" % (size, len(by_size[size]), ", ".join("%s %d" % kv for kv in sorted(line.items()))))
        if gaps:
            print("      steps of tape from a fold to the wide bend next to it: %d to %d on the short side, %d to %d on the long side; between the two wide bends %d to %d"
                  % (min(g[0] for g in gaps), max(g[0] for g in gaps), min(g[1] for g in gaps), max(g[1] for g in gaps),
                     min(g[2] for g in gaps), max(g[2] for g in gaps)))
            print("      the two folds beside the wide bends, their distance over the farthest two folds: %.2f to %.2f"
                  % (min(flank_ratio), max(flank_ratio)))
    for row in table:
        print(row)
    print("   all %d rings: the closest two corners are %s" % (tot["rings"], ", ".join("%s on %d" % kv for kv in sorted(closest_kinds.items()))))
    print("      (f a fold, l a wide bend); the two wide bends follow one another along the tape on %d" % tot["together"])
    held("D1", closest_kinds["fl"] == tot["rings"], "the closest two corners are a fold and a wide bend on %d of %d" % (closest_kinds["fl"], tot["rings"]))
    held("D2", 2 * tot["together"] > tot["rings"], "the two wide bends follow one another along the tape on %d of %d" % (tot["together"], tot["rings"]))
    held("D3", 2 * tot["flank_closest"] > tot["together"], "the two folds beside the wide bends are the closest two folds on %d of %d" % (tot["flank_closest"], tot["together"]))
    print("  [D4] reported: weight at the folds, the odd twist on the fold nearer (along the tape) to its wide bend: negative on %d of %d; on the other: %d of %d"
          % (tot["near_neg"], tot["together"], tot["other_neg"], tot["together"]))
    n = tot["together"]
    print("   added after the second run, reported, no guess (the %d rings whose wide bends follow one another):" % n)
    print("      the two folds beside the wide bends are the farthest two folds on %d of %d" % (tot["flank_farthest"], n))
    print("      weight at the folds:   negative with the odd twist on the fold across from the wide bends %d of %d (beside them: %d and %d)"
          % (tot["across_neg"], n, tot["near_neg"], tot["other_neg"]))
    print("      weight along the tape: negative with the odd twist on the fold across from the wide bends %d of %d (beside them: %d and %d)"
          % (tot["across_tape_neg"], n, tot["near_tape_neg"], tot["other_tape_neg"]))


def part_e(cap=34):
    print("E. Ties among the folds, and how many folds give the measured sign (added after a fresh reader; reported, no guess)")
    rings = proton_kind_rings(cap)
    shape = collections.Counter()
    for label in ("all", "30"):
        pass
    n_fold = {"all": collections.Counter(), "30": collections.Counter()}
    n_tape = {"all": collections.Counter(), "30": collections.Counter()}
    same = collections.Counter()
    total = collections.Counter()
    far_any = far_all = close_any = close_all = 0
    hits = collections.Counter()
    worst = 0.0
    for rg in rings.values():
        f = rg.folds
        sq = {}
        for i in range(3):
            for j in range(i + 1, 3):
                x = d2(f[i], f[j])
                worst = max(worst, abs(x - round(x)))
                sq[frozenset((i, j))] = round(x)
        dd = sorted(sq.values())
        if dd[0] == dd[2]:
            shape["all three equal"] += 1
        elif dd[0] == dd[1]:
            shape["the two shortest equal (one fold equally near the other two)"] += 1
        elif dd[1] == dd[2]:
            shape["the two longest equal"] += 1
        else:
            shape["all three different"] += 1
        alike = {x: sq[frozenset(q for q in range(3) if q != x)] for x in range(3)}  # squared distance between the alike pair
        neg_fold = set()
        for x in range(3):
            b2c2 = sum(sq[frozenset((x, q))] for q in range(3) if q != x)
            if b2c2 - 2 * alike[x] < 0:
                neg_fold.add(x)
            val = (b2c2 - 2 * alike[x]) / (3 * alike[x])
            if abs(val - A_MEAS) <= 3 * A_ERR:
                hits[(tuple(dd), alike[x])] += 1
        r2 = [sum(v * v for v in q) for q in f]  # from the tape's own middle
        neg_tape = {x for x in range(3) if (2 / 3) * r2[x] - (1 / 3) * (sum(r2) - r2[x]) < -1e-9}
        cs = sorted(rg.corners)
        wi = [q for q in range(5) if cs[q][1] == "l"]
        groups = ["all"] + (["30"] if (wi[1] - wi[0]) % 5 in (1, 4) else [])
        for g in groups:
            total[g] += 1
            n_fold[g][len(neg_fold)] += 1
            n_tape[g][len(neg_tape)] += 1
            same[g] += bool(neg_fold & neg_tape)
        farthest = [x for x in range(3) if alike[x] == dd[2]]
        closest = [x for x in range(3) if alike[x] == dd[0]]
        far_any += any(x in neg_tape for x in farthest)
        far_all += all(x in neg_tape for x in farthest)
        close_any += any(x in neg_tape for x in closest)
        close_all += all(x in neg_tape for x in closest)
    print("   squared distances between folds are whole numbers (largest rounding seen %.1e)" % worst)
    for k, v in sorted(shape.items()):
        print("   %-62s %2d of %d rings" % (k, v, total["all"]))
    for g, name in (("all", "all %d rings" % total["all"]), ("30", "the %d rings whose wide bends follow one another" % total["30"])):
        print("   %s: folds that give the measured sign with the odd twist on them" % name)
        print("      weight at the twists:   " + ", ".join("%d fold%s on %d" % (k, "" if k == 1 else "s", v) for k, v in sorted(n_fold[g].items())))
        print("      weight along the tape:  " + ", ".join("%d fold%s on %d" % (k, "" if k == 1 else "s", v) for k, v in sorted(n_tape[g].items())))
        print("      some fold gives the sign under both readings on %d of %d" % (same[g], total[g]))
    print("   weight along the tape, with no fold named by closeness (where two pairs tie, 'some' and 'every' differ):")
    print("      alike pair on a farthest-apart pair of folds: the measured sign for some such pair on %d of %d, for every such pair on %d"
          % (far_any, total["all"], far_all))
    print("      alike pair on a closest pair of folds:        the measured sign for some such pair on %d of %d, for every such pair on %d"
          % (close_any, total["all"], close_all))
    print("   placements within three errors of the measured ratio, by triangle of folds (squared sides; the alike pair's squared distance):")
    for (tri, a2), v in sorted(hits.items()):
        print("      sides %s, alike pair %d: %d placement%s" % (tri, a2, v, "" if v == 1 else "s"))


def part_c(cap=34):
    print("C. The three folds of a proton's kind of ring (three folds, two wide bends), to %d tight turns" % cap)
    rings = proton_kind_rings(cap)
    by_size = collections.defaultdict(list)
    for rg in rings.values():
        by_size[rg.tight].append(rg)
    tot = collections.Counter()
    near = []
    ratios_all = []
    for size in sorted(by_size):
        rows = []
        for rg in by_size[size]:
            f = rg.folds
            pairs = sorted((math.sqrt(d2(f[i], f[j])), i, j) for i in range(3) for j in range(i + 1, 3))
            (dmin, i, j), dmax = pairs[0], pairs[2][0]
            k = 3 - i - j
            between = i if d2(f[i], f[k]) < d2(f[j], f[k]) else j
            end = j if between == i else i

            def by_folds(x):
                y, z = [q for q in range(3) if q != x]
                a2, b2, c2 = d2(f[y], f[z]), d2(f[x], f[y]), d2(f[x], f[z])
                return (b2 + c2 - 2 * a2) / (3 * a2)

            r2, inv = S.place_folds(rg)
            tape = {}
            for x, rp2, rn2, _ep, _en in S.versions(r2, inv):
                tape[x] = rn2 / rp2 if rp2 > 0 else None
            rows.append((dmin / dmax, by_folds(between), by_folds(end), by_folds(k), tape[between], tape[end], tape[k]))
            for name, val in (("between", by_folds(between)), ("end", by_folds(end))):
                if abs(val - A_MEAS) <= 3 * A_ERR:
                    near.append((size, name, val, dmin / dmax))
        n = len(rows)
        tot["rings"] += n
        ratios_all += [r[0] for r in rows]
        tot["close"] += sum(1 for r in rows if r[0] < 0.7)
        for idx, tag in ((1, "fb"), (2, "fe"), (3, "ff"), (4, "tb"), (5, "te"), (6, "tf")):
            vals = [r[idx] for r in rows if r[idx] is not None]
            tot[tag + "_neg"] += sum(1 for v in vals if v < 0)
            tot[tag + "_n"] += len(vals)
        print("   %2d tight turns, %2d rings: closest pair of folds over farthest %.2f to %.2f" % (size, n, min(r[0] for r in rows), max(r[0] for r in rows)))
        print("      weight at the folds, neutron over proton: odd twist between %+.3f to %+.3f; at the end %+.3f to %+.3f; on the far fold %+.3f to %+.3f"
              % (min(r[1] for r in rows), max(r[1] for r in rows), min(r[2] for r in rows), max(r[2] for r in rows),
                 min(r[3] for r in rows), max(r[3] for r in rows)))
    print("   all %d rings: closest over farthest from %.2f to %.2f, median %.2f"
          % (tot["rings"], min(ratios_all), max(ratios_all), sorted(ratios_all)[len(ratios_all) // 2]))
    print("   weight at the folds:      negative with the odd twist between %d of %d; at the end %d of %d; on the far fold %d of %d"
          % (tot["fb_neg"], tot["fb_n"], tot["fe_neg"], tot["fe_n"], tot["ff_neg"], tot["ff_n"]))
    print("   weight along the tape:    negative with the odd twist between %d of %d; at the end %d of %d; on the far fold %d of %d"
          % (tot["tb_neg"], tot["tb_n"], tot["te_neg"], tot["te_n"], tot["tf_neg"], tot["tf_n"]))
    held("L1", tot["fb_neg"] == tot["fb_n"] == tot["rings"], "weight at the folds, odd twist between: negative on every ring")
    held("L2", 2 * tot["close"] > tot["rings"], "closest pair under 0.7 of the farthest on %d of %d rings" % (tot["close"], tot["rings"]))
    held("L3", 2 * tot["fe_neg"] > tot["fe_n"], "weight at the folds, odd twist at the end: negative on %d of %d" % (tot["fe_neg"], tot["fe_n"]))
    held("L4", tot["tb_neg"] == 12 and tot["tb_n"] == 39, "weight along the tape, alike pair farthest apart: negative on %d of %d (the third look: 12 of 39)" % (tot["tb_neg"], tot["tb_n"]))
    held("L5", tot["ff_neg"] == 0, "weight at the folds, odd twist on the far fold: negative on %d of %d" % (tot["ff_neg"], tot["ff_n"]))
    print("   placements of her arrangement within three errors of the measured %.4f (a close number is not a result; %d placements tried):"
          % (A_MEAS, 2 * tot["rings"]))
    for size, name, val, rat in sorted(near):
        print("      %2d tight turns, odd twist %s: %+.4f (closest over farthest %.2f)" % (size, name, val, rat))
    if not near:
        print("      none")
    band = 6 * A_ERR
    print("   by chance: values spread over about -1/3 to +1/3 would land in a band %.4f wide about %.1f times in %d"
          % (band, 2 * tot["rings"] * band / (2 / 3), 2 * tot["rings"]))


def main():
    print("The arrangement goes by the makeup. A look (30 December 2026, UTC; ours)")
    print()
    part_a()
    print()
    part_b()
    print()
    part_c()
    print()
    part_d()
    print()
    part_e()
    print()
    print("of the %d checks, five were guesses that could fail (L2, L3, D1, D2, D3): %d of the five held"
          % (len(RESULTS), sum(1 for n, ok in RESULTS if ok and n in ("L2", "L3", "D1", "D2", "D3"))))
    print("checks: %d of %d held; failed as written: %s"
          % (sum(1 for _, ok in RESULTS if ok), len(RESULTS), ", ".join(n for n, ok in RESULTS if not ok) or "none"))


if __name__ == "__main__":
    main()
