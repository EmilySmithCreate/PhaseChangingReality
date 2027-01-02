"""31 December 2026 (UTC): the outside reviewer's third reply (its Document E and a script), made again.

A LOOK, not a result (rule 16). No guess of hers is tested here. Every number and every exact claim of
Document E that bears on the record is made again from our own code and inputs, not from its script
(its script was run separately, isolated, and its output kept in the session's scratch folder).

WHAT IT USES
  `docs/handoffs/geometry_handover_2026-12-31/tape_lattice.py` and `geometry.json` (ours, as handed over).
  `sandbox/coil_twist_combo_look.py` for the record's count of 39 rings.
  The reviewer's rules as it names them (its Document B): C1, charge is the signed twist, a third of the
  proton's charge for each third; R7, a full curl of hand h (+1 or -1) holding a net twist of T thirds
  weighs (4h + T) squared parts; W1 read without the sign, (4 - thirds present) squared; S3, a half spin
  for each curl that holds twist. None of these labels is hers.
  Measured numbers quoted by the reviewer and used as given: 0.45 eV (its neutrino limit), 0.8407 fm,
  2.7928473446 nuclear magnetons, 197.3269804 MeV fm, 938.27208943 MeV, 105.658 MeV.

CHECKS, written before the run
  U1  Of the 24 rotations of the cube only the identity fixes a step, for every one of the 24 steps;
      a swap of the two equal entries has determinant -1. (Its proof, step 1.)
  U2  With s = 7 modulo 11 (s squared is -6): -5 + 4s is 1, and 1 + 2s and 1 - 2s are 4 and 9. With
      s = 3 modulo 5: 1 + 2s is 2. No power of 4, 9 or 2 is 0 modulo 11 or 5. (Steps 3 and 4.)
  U3  The four directions (2,1,1), (-1,-2,1), (1,1,2), (1,-2,-1) turn into one another by allowed
      turns, have both nets zero, and end (3,-2,3) from the start: `closes_as_tape` says yes and
      `is_ring` says no. (Its caution on our code.)
  U4  A mirror through a plane of points keeps the color of every point; a mirror through a plane
      halfway between swaps it; both reverse the hand of every one of the 192 turns. (Its mirror test 2.)
  U5  Worksheet: the thirds of the neutrino (-4), the muon (-7) and the pion (-1) are not multiples of
      three; no choice of signs for whole sites gives the neutrino or the muon its charge; the pion's
      sites 2 and 1 give +3 with one site reversed. (Follow-up 1.)
  U6  n quarks and m antiquarks: every possible sum of thirds is a multiple of three exactly when n - m
      is; four quarks and an antiquark reach 9. (Follow-up 1.)
  U7  Under signed R7 and C1: any number of full curls with no weight and no charge is an even number;
      with exactly two thirds each way, the least weight is 8 parts on two curls, 16 on one, 22 on
      three. (Follow-up 2; could fail: a plain search over hands and twists decides.)
  U8  16, 8 and 4 parts are 15.40, 7.70 and 3.85 million times 0.45 eV. (Arithmetic.)
  U9  X = B + L and Y = 3B + L balance the four measured decays, stop the seven unseen ones tried except
      a muon to an electron and light, and are the same as keeping B and L apart. With a muon on three
      curls that hold twist, the count of such curls does not balance in a muon's decay. (Follow-up 3.)
  U10 In the spin-up state of two alike and one odd: the two alike are found pointing the same way two
      times in three and opposite ways one time in three, and their pair spin is 1 both times; each
      unlike pair is found cancelled three times in four, and the two chances add to 3/2. (Reply 1.)
  U11 Radius: the bound is the tape's length over root 12, 0.2682 to 0.3352 fm; short by 3.13 to 2.51;
      the least length 2.912 fm; the magnetic term 0.118946 fm2 and the rest 0.587830; with the most
      generous middle, length over root 3, and the magnetic term added, 0.754 fm at most. (Reply 3.)
  U12 Three folds to a curl, applied to every ring: R-1 one, R-2 none, R-3 and R-4 one each, R-5 two.
  U13 The record's 39 rings come back from our own routine, counted one to a shape; the handover's
      family counts for five corners add to 336. (Its "39 is not identifiable".)
  U14 Three half spins make two ways to 1/2 and one to 3/2, eight states in all. (The electron.)
  U15 A muon's seven thirds, five one way and two the other: of the eleven layouts nine can carry the
      charge at their listed parts, five of those have an odd number of sites, three keep both
      two-third packets whole; counted without the sign, six have an odd number. The fitted counts run
      from 10.5991 to 15.1807; three are within a tenth of a whole number, none with the 1.1795.
  U16 The sixteen differences: one within a tenth; the best unit by the mean cosine is 4.529 MeV at
      0.5927. (Reply 6.)
"""
import itertools
import json
import os
import sys
from fractions import Fraction as F
from math import cos, pi, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
HAND = os.path.join(HERE, "..", "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
sys.path.insert(0, HERE)
import tape_lattice as TL  # noqa: E402

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def det(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def part_1():
    print("1. THE PROOF FOR EVERY LENGTH (its steps 1, 3 and 4)")
    signed = []
    for perm in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            signed.append([[s[i] if perm[i] == j else 0 for j in range(3)] for i in range(3)])
    rots = [m for m in signed if det(m) == 1]
    ident = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    worst = max(sum(1 for m in rots if apply(m, v) == v) for v in TL.V)
    others = [m for m in signed if m != ident and apply(m, (2, 1, 1)) == (2, 1, 1)]
    check("U1", len(signed) == 48 and len(rots) == 24 and worst == 1 and len(others) == 1 and det(others[0]) == -1,
          f"24 rotations of 48; each step is fixed by {worst} rotation; the one other map fixing (2,1,1) has determinant {det(others[0])}")
    a = (-5 + 4 * 7) % 11, (1 + 2 * 7) % 11, (1 - 2 * 7) % 11, (7 * 7 + 6) % 11
    b = (1 + 2 * 3) % 5, (3 * 3 + 6) % 5
    pw11 = {pow(x, k, 11) for x in (4, 9) for k in range(1, 12)}
    pw5 = {pow(2, k, 5) for k in range(1, 6)}
    check("U2", a == (1, 4, 9, 0) and b == (2, 0) and 0 not in pw11 and 0 not in pw5,
          f"modulo 11: {a[:3]}; modulo 5: {b[0]}; no power is 0")
    print("   So the path's own turning is a whole number of thirds only when both nets are zero, at any")
    print("   length: the same argument as the record's (`sandbox/tape_closing_proof_look.py`), reached")
    print("   by the reviewer in its own words. Its step 1 is shorter than ours.")


def part_2():
    print()
    print("2. TWO CAUTIONS ON THE HANDOVER'S CODE AND ONE ON THE MIRROR")
    path = [(2, 1, 1), (-1, -2, 1), (1, 1, 2), (1, -2, -1)]
    allowed = all((path[i], path[(i + 1) % 4]) in TL.TURN for i in range(4))
    end = tuple(sum(v[i] for v in path) for i in range(3))
    check("U3", allowed and TL.nets(path) == (0, 0) and end == (3, -2, 3) and TL.closes_as_tape(path)
          and not TL.is_ring(path),
          f"allowed turns, nets {TL.nets(path)}, ends at {end}; closes_as_tape True, is_ring False")
    print("   `closes_as_tape` tests the turning only. Whether the path comes back to its start is")
    print("   `is_ring`. Every use in the handover's script is on a ring; the name says more than it does.")

    def mirror(v):
        return (-v[0], v[1], v[2])

    turns_ok = True
    for (v, w), (ht, hw, _k, _r) in TL.TURN.items():
        got = TL.TURN.get((mirror(v), mirror(w)))
        if got is None or (got[0], got[1]) != (-ht, -hw):
            turns_ok = False
    pts = list(itertools.product(range(-2, 3), repeat=3))
    keep = all(TL.point_color(p) == TL.point_color((-p[0], p[1], p[2])) for p in pts)
    swap = all(TL.point_color(p) != TL.point_color((1 - p[0], p[1], p[2])) for p in pts)
    check("U4", turns_ok and keep and swap and len(TL.TURN) == 192,
          "192 turns all change hand; a mirror through points keeps every color, one halfway between swaps every color")
    print("   So 'a mirror keeps the color of the points' is true of a mirror through a plane of points")
    print("   and not of one halfway between two planes. The hand reverses under both, so the hand is")
    print("   still not the color; and a sign that went by color alone would depend on where the mirror")
    print("   stands.")


def signed_choices(sizes, target):
    return sorted({tuple(a * s for a, s in zip(sizes, signs)) for signs in itertools.product((-1, 1), repeat=len(sizes))
                   if sum(a * s for a, s in zip(sizes, signs)) == target})


def part_3():
    print()
    print("3. DOCUMENT B'S WORKSHEET AGAINST THE CLOSING RULE (follow-up 1)")
    rows = [("electron", (-3,), -1), ("neutrino", (-4,), 0), ("muon", (-3, -4), -1), ("proton", (-2, -2, 1), 1),
            ("neutron", (-2, 1, 1), 0), ("three ups", (-2, -2, -2), 2), ("three downs", (-1, -1, -1), -1),
            ("pion +", (-2, 1), 1)]
    res = {}
    for name, sites, q in rows:
        t = sum(sites)
        closes = t % 3 == 0
        ways = signed_choices(tuple(abs(x) for x in sites), 3 * q)
        res[name] = (closes, ways)
        print(f"   {name:<12} thirds {t:>3}  closes: {'yes' if closes else 'no ':<3}  parts {sum((4 - abs(x)) ** 2 for x in sites):>2}"
              f"  whole sites signed to give its charge: {ways or 'none'}")
    ok = (not res["neutrino"][0] and not res["muon"][0] and not res["pion +"][0]
          and all(res[n][0] for n in ("electron", "proton", "neutron", "three ups", "three downs"))
          and res["neutrino"][1] == [] and res["muon"][1] == [] and res["pion +"][1] == [(2, 1)])
    check("U5", ok, "the same three rows fail as in our first response; neutrino and muon cannot be re-signed, the pion can")
    good = True
    reach9 = False
    for n, m in [(1, 0), (2, 0), (3, 0), (1, 1), (4, 0), (2, 2), (4, 1), (3, 3), (5, 2), (6, 0)]:
        tots = {sum(q) - sum(a) for q in itertools.product((2, -1), repeat=n) for a in itertools.product((2, -1), repeat=m)}
        all_whole = all(t % 3 == 0 for t in tots)
        none_whole = all(t % 3 != 0 for t in tots)
        if ((n - m) % 3 == 0) != all_whole or ((n - m) % 3 != 0) != none_whole:
            good = False
        if (n, m) == (4, 1) and 9 in tots:
            reach9 = True
    check("U6", good and reach9, "whole charge exactly when quarks less antiquarks is a multiple of three; 9 is reached")


def part_4():
    print()
    print("4. THE NEUTRINO: NO WEIGHT, NO CHARGE AND A HALF SPIN ON FULL CURLS (follow-up 2)")
    even_only = True
    least = {}
    for n in range(1, 6):
        best = None
        for hands in itertools.product((1, -1), repeat=n):
            if hands[0] != 1:
                continue  # turning every hand and every twist over changes nothing
            for tw in itertools.product(range(-4, 5), repeat=n):
                if sum(tw) != 0:
                    continue
                parts = sum((4 * h + t) ** 2 for h, t in zip(hands, tw))
                if parts == 0 and n % 2 == 1:
                    even_only = False
                if best is None or parts < best:
                    best = parts
        least[n] = best
    print(f"   least weight of a neutral set of n full curls, any twists of up to four thirds a curl: {least}")
    # exactly two thirds each way, spread over 1, 2 or 3 curls
    supply = {}
    for n in (1, 2, 3):
        best = None
        for plus in itertools.product(range(0, 3), repeat=n):
            for minus in itertools.product(range(0, 3), repeat=n):
                if sum(plus) != 2 or sum(minus) != 2 or any(p + m == 0 or p + m > 4 for p, m in zip(plus, minus)):
                    continue
                for hands in itertools.product((1, -1), repeat=n):
                    parts = sum((4 * h + p - m) ** 2 for h, p, m in zip(hands, plus, minus))
                    best = parts if best is None else min(best, parts)
        supply[n] = best
    print(f"   with exactly two thirds each way, on n curls that each hold twist: {supply}")
    check("U7", even_only and all(least[n] == 0 for n in (2, 4)) and all(least[n] > 0 for n in (1, 3, 5))
          and supply == {1: 16, 2: 8, 3: 22},
          "no weight and no charge only on an even number of curls; 16, 8 and 22 parts with two thirds each way")
    u = 0.4332e6
    f = [round(k * u / 0.45 / 1e6, 2) for k in (16, 8, 4)]
    check("U8", f == [15.40, 7.70, 3.85], f"16, 8, 4 parts are {f} million times 0.45 eV")
    print("   Why: no weight needs every curl emptied by four thirds turned against it; no charge needs")
    print("   those to add to nothing, so as many curls of one hand as of the other; an even number of")
    print("   curls makes a whole spin. Counted without the sign, (4 - 2 - 2) squared is 0 on one curl.")
    print("   Outside the proof: a curl in two halves of opposite hand (not a full curl of one hand).")


def part_5():
    print()
    print("5. THE TWO SIGNED COUNTS (follow-up 3)")
    baryon, lep, anti, zero = (1, 0), (0, 1), (0, -1), (0, 0)
    cases = [("neutron to proton, electron, antineutrino", baryon, [baryon, lep, anti], True),
             ("muon to electron, antineutrino, neutrino", lep, [lep, anti, lep], True),
             ("pion + to antimuon, neutrino", zero, [anti, lep], True),
             ("delta to proton, pion", baryon, [baryon, zero], True),
             ("proton to positron, pion", baryon, [anti, zero], False),
             ("neutron to three neutrinos", baryon, [lep] * 3, False),
             ("neutron to two neutrinos, antineutrino", baryon, [lep, lep, anti], False),
             ("neutron to neutrino, pion", baryon, [lep, zero], False),
             ("three downs to electron, light", baryon, [lep, zero], False),
             ("neutrino to neutron", lep, [baryon], False),
             ("muon to electron, light", lep, [lep, zero], False)]

    def xy(b, l):
        return (b + l, 3 * b + l)

    passed_unseen = []
    measured_ok = True
    for name, ini, out, seen in cases:
        a = xy(*ini)
        b = xy(sum(o[0] for o in out), sum(o[1] for o in out))
        if seen and a != b:
            measured_ok = False
        if not seen and a == b:
            passed_unseen.append(name)
        print(f"   {name:<44} {a} -> {b}  {'balances' if a == b else 'stopped'}{'' if seen else '  (never seen)'}")
    same = all(((y - x) // 2, (3 * x - y) // 2) == (b, l) for b in range(-3, 4) for l in range(-3, 4)
               for x, y in [xy(b, l)])
    muon_curls = 3 - (1 - 1 + 1)
    check("U9", measured_ok and passed_unseen == ["muon to electron, light"] and same and muon_curls != 0,
          "four measured balance; of seven unseen only 'muon to electron, light' gets through; the pair is B and L")
    print("   The second count was offered as 'curls that hold twist'. A muon's seven thirds need at least")
    print("   two curls, and a half spin an odd number, so at least three; an electron, an antineutrino and")
    print("   a neutrino hold 1 - 1 + 1. So the second count is 3B + L and not a count of curls.")


def part_6():
    print()
    print("6. 'LINED UP' AND 'THREE TIMES IN FOUR' (reply 1)")
    # spin-up state of two alike (places 1, 2) and one odd (place 3), half spin
    amp = {("u", "u", "d"): sqrt(2 / 3), ("u", "d", "u"): -sqrt(1 / 6), ("d", "u", "u"): -sqrt(1 / 6)}
    same_way = sum(v * v for k, v in amp.items() if k[0] == k[1])
    opposite = sum(v * v for k, v in amp.items() if k[0] != k[1])
    # pair spin of places 1, 2: the part with the two opposite is the even mix, which belongs to spin 1
    odd_mix = (amp[("u", "d", "u")] - amp[("d", "u", "u")]) / sqrt(2)
    p12_cancel = odd_mix * odd_mix
    p13_cancel = ((amp[("u", "u", "d")] - amp[("d", "u", "u")]) / sqrt(2)) ** 2
    p23_cancel = ((amp[("u", "u", "d")] - amp[("u", "d", "u")]) / sqrt(2)) ** 2
    ok = (abs(same_way - 2 / 3) < 1e-12 and abs(opposite - 1 / 3) < 1e-12 and abs(p12_cancel) < 1e-12
          and abs(p13_cancel - 0.75) < 1e-12 and abs(p23_cancel - 0.75) < 1e-12)
    print(f"   the two alike point the same way {same_way:.4f} of the time and opposite ways {opposite:.4f};")
    print(f"   found cancelled: the two alike {p12_cancel:.4f}; each alike with the odd one {p13_cancel:.4f}, {p23_cancel:.4f}"
          f" (sum {p13_cancel + p23_cancel:.2f})")
    for j, first in ((F(1, 2), F(1, 4)), (F(1, 2), F(-3, 4)), (F(3, 2), F(1, 4))):
        total = (j * (j + 1) - F(9, 4)) / 2
        other = (total - first) / 2
        print(f"   total spin {j}, first pair's product {first}: cancelled chance {F(1, 4) - first} and {F(1, 4) - other} for each other pair")
    check("U10", ok, "pair spin 1 always; same way 2/3, opposite 1/3; each unlike pair 3/4, adding to 3/2")
    print("   So 'the two alike are lined up' is loose: they never cancel, yet one time in three they are")
    print("   found pointing opposite ways. And the two three-in-four chances are not two ways of choosing")
    print("   a partner: they share a quark and add to more than one.")


def part_7():
    print()
    print("7. THE PROTON'S RADIUS (reply 3)")
    r_meas = 0.8407
    hc, m, mu = 197.3269804, 938.27208943, 2.7928473446
    foldy = 1.5 * (mu - 1) * (hc / m) ** 2
    darwin = 0.75 * (hc / m) ** 2
    rest = r_meas ** 2 - foldy
    lengths = [134 * 6.9315 / 1000.0, 134 * 6.9315 / 800.0]
    bounds = [x / sqrt(12) for x in lengths]
    short = [r_meas / b for b in bounds]
    generous = sqrt((lengths[1] / sqrt(3)) ** 2 + foldy)
    print(f"   tape {lengths[0]:.3f} to {lengths[1]:.3f} fm; bound {bounds[0]:.4f} to {bounds[1]:.4f} fm; short by {short[0]:.2f} to {short[1]:.2f}")
    print(f"   least length for 0.8407 fm: {r_meas * sqrt(12):.3f} fm")
    print(f"   measured radius squared {r_meas ** 2:.6f} = magnetic term {foldy:.6f} + the rest {rest:.6f} fm2;"
          f" the separate term of 3/4 {darwin:.5f}")
    print(f"   most generous middle (length over root 3) with the magnetic term added: {generous:.3f} fm")
    ok = (abs(bounds[0] - 0.2682) < 5e-5 and abs(bounds[1] - 0.3352) < 5e-5 and round(short[0], 2) == 3.13
          and round(short[1], 2) == 2.51 and abs(r_meas * sqrt(12) - 2.912) < 5e-4 and abs(foldy - 0.118946) < 5e-7
          and abs(rest - 0.587830) < 5e-7 and abs(generous - 0.754) < 5e-4 and abs(darwin - 0.03317) < 5e-6)
    check("U11", ok, "every number of its page comes back")


def part_8():
    print()
    print("8. THREE FOLDS TO A CURL, AND THE 39 RINGS (reply 5)")
    data = json.loads(open(os.path.join(HAND, "geometry.json"), encoding="utf-8").read())
    curls = {}
    for a in data["example_rings"]:
        steps = [tuple(s) for s in a["steps"]]
        n = len(steps)
        folds = sum(1 for i in range(n) if TL.TURN[(steps[i], steps[(i + 1) % n])][2] == "f")
        curls[a["id"]] = (folds, folds // 3)
    print("   folds, and curls at three folds to a curl:", {k: v for k, v in curls.items()})
    check("U12", [curls[k][1] for k in ("R-1", "R-2", "R-3", "R-4", "R-5")] == [1, 0, 1, 1, 2],
          "one, none, one, one, two")
    print("   The record does not hold 'three folds make one curl' for a proton: since 29 December a")
    print("   proton has a curl for each quark (WITHDRAWN.md, section 4). What is left of its point: the")
    print("   picture has no way yet to read the number of curls off a path, and a muon's ring of six")
    print("   folds would be two curls by that rule, where a half spin needs an odd number.")
    import coil_twist_combo_look as C
    got = [(f, r) for f, r in C.rings(5, 34) if len(r.folds) == 3 and len(r.wides) == 2]
    fam = data["family_counts_stretches_to_6"]["5_corners"]
    check("U13", len(got) == 39 and sum(fam.values()) == 336,
          f"{len(got)} rings, one to a shape, to 34 tight turns; the handover's family counts add to {sum(fam.values())}")
    print("   How the 39 are counted, which the handover did not say: rings of three folds and two wide")
    print("   bends, each stretch of one hand, no more than 34 tight turns in all, one for each shape. Two")
    print("   rings are one shape when they agree in the number of steps, in every distance between two")
    print("   of their points, in the distances of the folds and of the wide bends from the middle, and")
    print("   in the lengths of their stretches. That is a count of shapes, not of rings as listed from a")
    print("   fixed first step, which is what the handover's 336 is (and with each stretch capped at six).")


def part_9():
    print()
    print("9. THE ELECTRON AND THE MUON (reply 6)")
    # three half spins: count the states by total projection
    proj = {}
    for s in itertools.product((1, -1), repeat=3):
        proj[sum(s)] = proj.get(sum(s), 0) + 1
    n32 = proj[3]
    n12 = proj[1] - n32
    check("U14", n32 == 1 and n12 == 2 and sum(proj.values()) == 8, "one way to 3/2 and two ways to 1/2, eight states")
    print("   So if each of an electron's thirds held a half spin, there would be a partner of spin 3/2,")
    print("   as the delta is to a proton. One half spin across all three (hers) has no such partner.")

    def partitions(n, cap=4):
        if n == 0:
            yield ()
        for a in range(min(cap, n), 0, -1):
            for tail in partitions(n - a, a):
                yield (a,) + tail

    rows = []
    for lay in partitions(7):
        parts = sum((4 - x) ** 2 for x in lay)
        carries = any(sum(c) == 2 for k in range(1, len(lay) + 1) for c in itertools.combinations(lay, k))
        odd = len(lay) % 2 == 1
        locked = carries and 2 in lay and sum(x >= 2 for x in lay) >= 2
        fits = [(105.658 - parts * 0.4332 * c) / 6.9315 for c in (1, 1.1795)]
        rows.append((lay, parts, carries, odd, locked, fits))
        print(f"   {str(lay):<24} parts {parts:>2}  carries the charge: {'yes' if carries else 'no ':<3}  odd: {'yes' if odd else 'no ':<3}"
              f"  both: {'yes' if carries and odd else 'no ':<3}  packets whole too: {'yes' if carries and odd and locked else 'no'}")
    counts = (len(rows), sum(r[2] for r in rows), sum(r[2] and r[3] for r in rows), sum(r[2] and r[3] and r[4] for r in rows),
              sum(r[3] for r in rows))
    allfits = [f for r in rows for f in r[5]]
    near = [sum(abs(r[5][j] - round(r[5][j])) < 0.1 for r in rows) for j in (0, 1)]
    check("U15", counts == (11, 9, 5, 3, 6) and abs(min(allfits) - 10.5991) < 5e-5 and abs(max(allfits) - 15.1807) < 5e-5
          and near == [3, 0],
          f"eleven layouts, {counts[1]} carry the charge, {counts[2]} of those odd, {counts[3]} with packets whole; "
          f"{counts[4]} odd without the sign; fits {min(allfits):.4f} to {max(allfits):.4f}; near whole {near}")
    print("   Out by both tests: 'an electron's curl beside a neutrino's' (4 and 3, one part), the lightest.")
    ratios = [15.169, 241.111, 11.103, 20.488, 20.286, 20.753, 6.518, 16.275, 57.448, 57.411, 93.440, 27.911, 27.580,
              27.373, 31.298, 30.767]
    gaps = [r * 6.9315 for r in ratios]
    best, unit = max((sum(cos(2 * pi * d / (i / 1000)) for d in gaps) / len(gaps), i / 1000) for i in range(4000, 12001))
    within = sum(abs(x - round(x)) < 0.1 for x in ratios)
    check("U16", within == 1 and unit == 4.529 and abs(best - 0.5927) < 5e-5, f"{within} within a tenth; best unit {unit} MeV at {best:.4f}")


def main():
    part_1()
    part_2()
    part_3()
    part_4()
    part_5()
    part_6()
    part_7()
    part_8()
    part_9()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
