"""31 December 2026 (UTC): the outside reviewer's second reply (its Document C), made again.

A LOOK, not a result (rule 16). Document C is the reviewer's answer to the packet's second message, the one
that holds our twenty conclusions. It marks seven of them "disagree" and one "cannot check". This look makes
its arithmetic again and, for each of the eight, goes back to the look the conclusion came from. It also
checks the answers a blind read-only session of ours gave to the four follow-up questions the reviewer has
not been sent yet. No guess of hers is tested here.

WHAT IT USES
  Constants and measured values already in sandbox/review_packet_recheck_look.py (imported, not retyped) and
  the eleven same-makeup differences of sandbox/curl_each_look.py (imported). Measured today from the
  Particle Data Group's public service, edition 2026: sigma(1385) +, 0, - at 1382.83 +- 0.34, 1383.81 +- 0.94,
  1387.18 +- 0.55 MeV [B043]; xi(1530) 0, - at 1531.80 +- 0.32, 1534.97 +- 0.63 [B049]; sigma +, 0, - at
  1189.370 +- 0.070, 1192.642 +- 0.024, 1197.449 +- 0.029 [S019M, S021M, S020M]; xi 0, - at 1314.86 +- 0.20,
  1321.711 +- 0.067 [S023M, S022M].
  General knowledge, to verify: every spin, charge and makeup in part 1's table (the same sixteen rows as
  sandbox/half_spin_rule_look.py); the size of the proton's Darwin-Foldy term in part 9.
  The reviewer's own inputs where its numbers are being made again (rounded moments, 0.433 and 6.93 MeV).

CHECKS, written before the run
  T1  (item 1) Her words were "for a half spin, you need a loop with surplus twist": a need, one way round.
      Read that way the rule is stopped by the neutrino, the neutron and the lambda, and by the delta of no
      charge only if a spin of 3/2 counts as "a half spin". The four charged particles of whole spin (pion,
      kaon, rho, W) stop only the other way round ("surplus gives half spin"), which she did not say. So
      "fails for eight of sixteen" counted a reading that was ours. (Could fail: the table decides.)
  T2  (item 3) One, two and three half spins can make 1/2; 0 or 1; 1/2 or 3/2. The rule allows a spin of
      1/2 for three alike, which is not measured: it allows, it does not pick. (Arithmetic.)
  T3  (item 9) In the half-spin state of two alike and one odd, the two alike are never found cancelled and
      each unlike pair is found cancelled exactly three times in four. In the lambda the up and down are
      cancelled always and the up and strange one time in four; in the neutral sigma never, and three
      times in four. (Could fail: computed from the states.)
  T4  (item 9) The reviewer's fit (u 1.8518, d -0.9718) and its five held-out differences come back to
      0.001 from its rounded inputs, and to 0.001 of ours from the full ones. (Could fail.)
  T5  (item 10) Six one-quark states: 56 ways symmetric, as 8 x 2 + 10 x 4; 20 ways antisymmetric, as
      8 x 2 + 1 x 4. (Counted.)
  T6  (items 11, 12, 13) 27 parts are 11.69 or 13.80 MeV; 4.67 - 2.18 - 0.80 = 1.69, over by 30.7 in 100;
      49 against 45 and 33 against 27. (Arithmetic.)
  T7  (item 14) The eleven ways of laying seven thirds on curls of at most four give 10.6 to 15.2 coils,
      as the second message said without showing them; the reviewer's 15.246 and 15.173 come back.
  T8  (item 15) By hand first: sigma(1385)+ less sigma+ is 193.46 MeV, 27.91 coils, within a tenth of 28.
      That difference was not among the eleven the earlier look counted. So "none within a tenth" is true
      of the eleven and not of the fuller list: the reviewer's example holds. (Could fail: the masses.)
  T9  (item 15) With the five spin-gap differences of the sigmas and xis added, no more land within a
      tenth of a whole number of coils than chance gives. By hand I expect one of sixteen where chance
      gives 3.2. (Could fail.)
  T10 (item 15) On the fuller list no single unit between 4 and 12 MeV stands out from differences moved at
      random: matched at least one time in twenty. NOT SURE: the spin gaps bunch (190 to 217), and a bunch
      can favor a unit. (Could fail; if it does, it is reported as it stands.)
  T11 (item 16) Counting every loop as one, as the reviewer did, the neutron's decay is 1 -> 3. Its
      arithmetic is right for what it counted.
  T12 (item 16) With an antiparticle's loop at minus one, a pion at none and light at none, the four
      measured decays balance, a proton ending as a positron and a pion is forbidden, and three downs
      ending as an electron and light is allowed: what the second message said, and did not say how it
      counted.
  T13 (ours, from the blind session; its idea, not hers) A second signed count beside the first, of curls
      that hold twist (three in a three-quark particle, one in an electron or a neutrino), forbids every
      unseen decay on the list and keeps the four measured ones. The two counts together are the standard
      theory's two (three-quark particles; the electron's family).
  T14 (item 19) The reviewer's pull 0.927 GeV a fm, tape 0.929 to 1.161 fm, ring 0.148 to 0.185 fm come
      back. Our 2.5 to 3.1 is the least shortfall: the largest radius point charges on an evenly weighted
      closed ring can give is 2/sqrt(3) of a quarter of its length. As a ring it is short 4.5 to 5.7 times.
  T15 (item 19) No point of a closed path is farther than a quarter of its length from the path's own
      middle (the average of its points): tried on 3,000 random closed paths. (Could fail.)
  T16 (item 20) Push share 1/(k+1): a half for k = 1, a third for k = 2.
  T17 (follow-up, ours) Four ups with an anti-down add to 9 thirds: our follow-up's "0, 3 or 6 thirds"
      left that out. Every grouping to five pieces that closes adds to 0, 3, 6 or 9.
  T18 (follow-up, the blind session's) With a twist cancelling only against its curl's hand, four thirds
      that are neutral and close never weigh less than 8 parts on one to three whole curls.

AFTER THE RUN: notes are in sandbox/LOG.md under 31 December 2026 and in
docs/handoffs/REVIEW_RESPONSE_2026-12-31_second.md.
"""
from __future__ import annotations

import itertools
import math
import os
import random
import sys
from fractions import Fraction as F

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curl_each_look as CE  # noqa: E402
import review_packet_recheck_look as P  # noqa: E402

RESULTS = []


def held(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


def near(a, b, tol):
    return abs(a - b) <= tol


# ----------------------------------------------------------------------------- part 1
TABLE = [  # name, net twist in thirds, spin (the sixteen rows of half_spin_rule_look.py)
    ("electron", -3, F(1, 2)), ("neutrino", 0, F(1, 2)), ("proton", 3, F(1, 2)), ("neutron", 0, F(1, 2)),
    ("lambda", 0, F(1, 2)), ("delta ++", 6, F(3, 2)), ("delta +", 3, F(3, 2)), ("delta 0", 0, F(3, 2)),
    ("delta -", -3, F(3, 2)), ("omega -", -3, F(3, 2)), ("pion -", -3, F(0)), ("pion 0", 0, F(0)),
    ("kaon -", -3, F(0)), ("rho -", -3, F(1)), ("photon", 0, F(1)), ("W -", -3, F(1)),
]


def part_1():
    print("PART 1. Item 1: 'for a half spin, you need a loop with surplus twist', read three ways")
    half = [r for r in TABLE if r[2] == F(1, 2)]
    half_odd = [r for r in TABLE if r[2].denominator == 2]
    surplus = [r for r in TABLE if r[1] != 0]
    need_half = [r[0] for r in half if r[1] == 0]
    need_odd = [r[0] for r in half_odd if r[1] == 0]
    gives = [r[0] for r in surplus if r[2].denominator != 2]
    both = [r[0] for r in TABLE if (r[1] != 0) != (r[2].denominator == 2)]
    print(f"  a need (spin 1/2 -> surplus): {len(half)} rows of spin 1/2; stopped by {len(need_half)}: {', '.join(need_half)}")
    print(f"  a need, with 3/2 counted as 'a half spin': {len(half_odd)} rows; stopped by {len(need_odd)}: {', '.join(need_odd)}")
    print(f"  the other way round (surplus -> half spin): {len(surplus)} rows with surplus; stopped by {len(gives)}: {', '.join(gives)}")
    print(f"  both ways at once (ours, the earlier look): stopped by {len(both)} of {len(TABLE)}")
    return dict(need_half=need_half, need_odd=need_odd, gives=gives, both=both)


# ----------------------------------------------------------------------------- part 2
def spins_from(n):
    out, s = [], F(n, 2)
    while s >= 0:
        out.append(s)
        s -= 1
    return out


def part_2():
    print("\nPART 2. Item 3: what one, two and three half spins can make")
    got = {n: spins_from(n) for n in (1, 2, 3)}
    for n, v in got.items():
        print(f"  {n} half spin{'s' if n > 1 else ''}: {', '.join(str(x) for x in v)}")
    print("  three alike: the rule allows 1/2 and 3/2; measured in the lightest particles: 3/2 only.")
    print("  So the rule allows every measured spin of the fourteen rows and does not pick among them.")
    return got


# ----------------------------------------------------------------------------- part 3
SX = np.array([[0, 1], [1, 0]], dtype=complex) / 2
SY = np.array([[0, -1j], [1j, 0]], dtype=complex) / 2
SZ = np.array([[1, 0], [0, -1]], dtype=complex) / 2
I2 = np.eye(2, dtype=complex)


def op(single, site):
    mats = [I2, I2, I2]
    mats[site] = single
    return np.kron(np.kron(mats[0], mats[1]), mats[2])


def dot(i, j):
    return sum(op(s, i) @ op(s, j) for s in (SX, SY, SZ))


def cancelled(psi, i, j):
    """How often the pair (i, j) is found with its two spins cancelled: the weight of its spin-0 part."""
    proj = np.eye(8, dtype=complex) / 4 - dot(i, j)
    return float(np.real(np.vdot(psi, proj @ psi)))


def ket(*bits):
    v = np.zeros(8, dtype=complex)
    v[bits[0] * 4 + bits[1] * 2 + bits[2]] = 1  # 0 is up, 1 is down
    return v


def part_3():
    print("\nPART 3. Item 9: how often each pair is found cancelled (exact, from the states)")
    # sites 0 and 1 lined up (pair spin 1), site 2 against them, total 1/2, pointing up
    lined = (2 * ket(0, 0, 1) - ket(0, 1, 0) - ket(1, 0, 0)) / math.sqrt(6)
    # sites 0 and 1 cancelled (pair spin 0), site 2 carrying the half spin
    anti = (ket(0, 1, 0) - ket(1, 0, 0)) / math.sqrt(2)
    full = ket(0, 0, 0)  # all three lined up, spin 3/2
    rows = [
        ("two alike and one odd, spin 1/2 (sites: alike, alike, odd)", lined, ("alike with alike", "alike with odd", "alike with odd")),
        ("lambda (sites: up, down, strange)", anti, ("up with down", "up with strange", "down with strange")),
        ("neutral sigma (sites: up, down, strange)", lined, ("up with down", "up with strange", "down with strange")),
        ("any makeup at spin 3/2", full, ("first pair", "second pair", "third pair")),
    ]
    out = {}
    for name, psi, labels in rows:
        vals = [cancelled(psi, 0, 1), cancelled(psi, 0, 2), cancelled(psi, 1, 2)]
        out[name] = vals
        print(f"  {name}:")
        for lab, v in zip(labels, vals):
            print(f"      {lab:18s} found cancelled {F(v).limit_denominator(100)} of the time")
    print("  So no one pair is 'the' cancelled pair in a proton: the two ups never, each up-with-down three times in four.")

    def fit(p, n, lam):
        u, d, s = (4 * p + n) / 5, (p + 4 * n) / 5, lam
        pred = {"sigma+": (4 * u - s) / 3, "sigma-": (4 * d - s) / 3, "xi0": (4 * s - u) / 3, "xi-": (4 * s - d) / 3, "omega-": 3 * s}
        return u, d, s, pred

    meas_c = {"sigma+": 2.458, "sigma-": -1.160, "xi0": -1.250, "xi-": -0.6507, "omega-": -2.024}
    theirs = {"sigma+": 0.2157, "sigma-": 0.0689, "xi0": -0.1857, "xi-": 0.1562, "omega-": 0.1826}
    uc, dc, sc, pc = fit(2.793, -1.913, -0.6138)
    uo, do, so, po = fit(P.MOM["p"], P.MOM["n"], P.MOM["lambda"])
    print(f"  the reviewer's fit from its rounded inputs: up {uc:.4f}, down {dc:.4f}, ratio {uc / dc:.4f}")
    print(f"  the same from the full inputs of the earlier look: up {uo:.4f}, down {do:.4f}, ratio {uo / do:.4f}")
    worst_c, worst_o, okc = 0.0, 0.0, True
    for k in pred_order():
        rc = pc[k] - meas_c[k]
        ro = po[k] - P.MOM[k]
        worst_c, worst_o = max(worst_c, abs(rc)), max(worst_o, abs(ro))
        okc = okc and near(rc, theirs[k], 0.001)
        print(f"      {k:7s} its inputs {pc[k]:+.4f} (off {rc:+.4f}; its sheet {theirs[k]:+.4f})   full inputs {po[k]:+.4f} (off {ro:+.4f})")
    print(f"  worst miss: {worst_c:.4f} with its inputs, {worst_o:.4f} with the full ones")
    return dict(pairs=out, okc=okc, uc=uc, dc=dc, uo=uo, do=do, worst_c=worst_c, worst_o=worst_o)


def pred_order():
    return ("sigma+", "sigma-", "xi0", "xi-", "omega-")


# ----------------------------------------------------------------------------- part 4
def part_4():
    print("\nPART 4. Item 10: the count with color and without (six one-quark states: 3 kinds x 2 spins)")
    states = [(f, s) for f in "uds" for s in (1, -1)]
    sym = list(itertools.combinations_with_replacement(range(6), 3))
    anti = list(itertools.combinations(range(6), 3))

    def split(triples):
        top = sum(1 for t in triples if all(states[i][1] == 1 for i in t))  # all three spins up
        return top, (len(triples) - 4 * top) // 2

    s32, s12 = split(sym)
    a32, a12 = split(anti)
    print(f"  with color (the rest symmetric): {len(sym)} = {s12} x 2 + {s32} x 4")
    print(f"  without color (antisymmetric):   {len(anti)} = {a12} x 2 + {a32} x 4")
    return dict(sym=(len(sym), s12, s32), anti=(len(anti), a12, a32))


# ----------------------------------------------------------------------------- part 5
def part_5():
    print("\nPART 5. Items 11 to 13, the reviewer's arithmetic")
    a = (27 * 0.433, 27 * 0.511, 3 * 4.67, 100 * 3 * 4.67 / 1232)
    b = (4.67 - 2.18, 4.67 - 2.18 - 0.80, 4.67 - 2.18 - 0.80 - 1.29333)
    c = (4 + 4 + 9 + 16 + 16, 5 * 9, 1 + 16 + 16, 3 * 9)
    print(f"  27 parts: {a[0]:.3f} MeV at 0.433, {a[1]:.3f} at 0.511; three downs at 4.67: {a[2]:.2f} MeV, {a[3]:.3f} in 100 of 1,232")
    print(f"  4.67 - 2.18 = {b[0]:.2f}; less 0.80 = {b[1]:.2f}; over the measured 1.29333 by {b[2]:.5f}, {100 * b[2] / 1.29333:.1f} in 100")
    print(f"  spreading: {c[0]} against {c[1]}; {c[2]} against {c[3]}")
    return dict(a=a, b=b, c=c)


# ----------------------------------------------------------------------------- part 6
def partitions(n, most):
    if n == 0:
        yield ()
        return
    for k in range(min(n, most), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def part_6():
    print("\nPART 6. Item 14: the muon's seven thirds, every way of laying them on curls of at most four")
    unit = 16 * P.U
    rows = []
    for lay in partitions(7, 4):
        parts = sum((4 - k) ** 2 for k in lay)
        bare = (CE.MMU - parts * P.U) / unit
        paid = (CE.MMU - parts * P.U * (1 + P.S_E)) / unit
        rows.append((lay, parts, bare, paid))
        print(f"  {str(lay):24s} {parts:3d} parts -> {bare:6.2f} coils with no cost on the base, {paid:6.2f} with one whole charge's share")
    lo = min(min(r[2], r[3]) for r in rows)
    hi = max(max(r[2], r[3]) for r in rows)
    print(f"  {len(rows)} ways; from {lo:.2f} to {hi:.2f} coils (a coil is {unit:.4f} MeV here)")
    print(f"  the reviewer's two figures at 6.93: {105.658 / 6.93:.3f} and {(105.658 - 0.511) / 6.93:.3f}")
    return dict(n=len(rows), lo=lo, hi=hi, c1=105.658 / 6.93, c2=(105.658 - 0.511) / 6.93)


# ----------------------------------------------------------------------------- part 7
GAPS = [  # name, difference in MeV, its uncertainty (read today, Particle Data Group service, edition 2026)
    ("sigma(1385)+ - sigma+", 1382.833 - 1189.370, math.hypot(0.34, 0.070)),
    ("sigma(1385)0 - sigma0", 1383.815 - 1192.642, math.hypot(0.94, 0.024)),
    ("sigma(1385)- - sigma-", 1387.183 - 1197.449, math.hypot(0.55, 0.029)),
    ("xi(1530)0 - xi0", 1531.801 - 1314.861, math.hypot(0.32, 0.20)),
    ("xi(1530)- - xi-", 1534.972 - 1321.711, math.hypot(0.63, 0.067)),
]


def part_7():
    print("\nPART 7. Item 15: same makeup, different weights, with the spin gaps the earlier look left out")
    unit = 16 * P.U
    print(f"  a coil paying nothing: {unit:.4f} MeV")
    old = [(p[0], p[1], p[2]) for p in CE.PAIRS]
    near_old = sum(1 for _, d, _ in old if abs(d / unit - round(d / unit)) < 0.1)
    print(f"  the eleven of the earlier look: {near_old} within a tenth of a whole number (as it reported)")
    rows = []
    for name, d, s in GAPS:
        c = d / unit
        off = c - round(c)
        fine = s / unit <= 0.06
        rows.append((name, d, s, c, off, fine))
        print(f"    {name:24s} {d:8.3f} +- {s:.2f} MeV  {c:7.3f} coils  {off:+.3f}  (known to {s / unit:.3f} of a coil{'' if fine else ': coarser than the 0.06 the earlier look asked'})")
    sets = {
        "the eleven": old,
        "thirteen (the eleven and the two gaps known to 0.06 of a coil)": old + [(r[0], r[1], r[2]) for r in rows if r[5]],
        "sixteen (the eleven and all five gaps)": old + [(r[0], r[1], r[2]) for r in rows],
    }
    ws = np.arange(4.0, 12.0005, 0.001)

    def best(dv):
        sc = np.cos(2 * np.pi * dv[None, :] / ws[:, None]).mean(axis=1)
        return float(ws[int(sc.argmax())]), float(sc.max())

    out = {}
    for label, lst in sets.items():
        ds = np.array([x[1] for x in lst])
        n_near = int(sum(1 for d in ds if abs(d / unit - round(d / unit)) < 0.1))
        wb, sb = best(ds)
        rng = random.Random(20261229)
        trials, beat = 2000, 0
        for _ in range(trials):
            jit = ds + np.array([rng.uniform(0.0, 12.0) for _ in ds])
            beat += best(jit)[1] >= sb
        out[label] = (len(ds), n_near, wb, sb, beat, trials)
        print(f"  {label}: within a tenth {n_near} of {len(ds)} (chance gives {0.2 * len(ds):.1f});")
        print(f"      best unit between 4 and 12 MeV: {wb:.3f} MeV, score {sb:.3f}, matched by differences moved at random {beat} times in {trials}")
    return dict(rows=rows, sets=out, near_old=near_old)


# ----------------------------------------------------------------------------- part 8
# each particle: (loops counted as one each, signed loops, signed curls that hold twist)
BODY = {
    "n": (1, 1, 3), "p": (1, 1, 3), "delta": (1, 1, 3), "ddd": (1, 1, 3),
    "e-": (1, 1, 1), "e+": (1, -1, -1), "nu": (1, 1, 1), "anti-nu": (1, -1, -1),
    "mu-": (1, 1, 1), "mu+": (1, -1, -1), "pion": (0, 0, 0), "light": (0, 0, 0),
}
DECAYS = [  # name, from, to, seen?
    ("neutron -> proton, electron, antineutrino", "n", ("p", "e-", "anti-nu"), True),
    ("muon -> electron, antineutrino, neutrino", "mu-", ("e-", "anti-nu", "nu"), True),
    ("delta -> proton or neutron, pion", "delta", ("p", "pion"), True),
    ("pion + -> antimuon, neutrino", "pion", ("mu+", "nu"), True),
    ("proton -> positron, pion", "p", ("e+", "pion"), False),
    ("proton -> positron, two neutrinos", "p", ("e+", "nu", "nu"), False),
    ("neutron -> neutrino, pion", "n", ("nu", "pion"), False),
    ("neutron -> electron, pion +", "n", ("e-", "pion"), False),
    ("neutron -> two neutrinos, antineutrino", "n", ("nu", "nu", "anti-nu"), False),
    ("three downs -> electron, light", "ddd", ("e-", "light"), False),
]


def part_8():
    print("\nPART 8. Item 16: the count of loops, three ways of counting")
    print("  (a pion and light count as no loops in every column; with a pion as one loop the unsigned count")
    print("   needs 1 = 1 + 1 for a delta's decay, which is the reviewer's point)")
    print(f"  {'decay':45s} {'seen':5s} {'every loop one':16s} {'antiparticle -1':17s} {'and curls with twist'}")
    out = []
    for name, a, bs, seen in DECAYS:
        un = (BODY[a][0], sum(BODY[b][0] for b in bs))
        sg = (BODY[a][1], sum(BODY[b][1] for b in bs))
        cu = (BODY[a][2], sum(BODY[b][2] for b in bs))
        ok_un, ok_sg, ok_two = un[0] == un[1], sg[0] == sg[1], sg[0] == sg[1] and cu[0] == cu[1]
        out.append((name, seen, ok_un, ok_sg, ok_two))
        print(f"  {name:45s} {'yes' if seen else 'no':5s} {str(un[0]) + ' -> ' + str(un[1]):7s}{'allowed' if ok_un else 'stopped':9s}"
              f" {str(sg[0]) + ' -> ' + str(sg[1]):8s}{'allowed' if ok_sg else 'stopped':9s} {str(cu[0]) + ' -> ' + str(cu[1]):8s}{'allowed' if ok_two else 'stopped'}")
    print("  In the standard theory's terms: loops = three-quark particles + leptons; curls with twist =")
    print("  3 x three-quark particles + leptons. Keeping both keeps each of the standard theory's two counts.")
    print("  The second count is the blind session's suggestion (ours, not hers); it is the count her spin rule")
    print("  already uses ('a half spin for each curl that holds twist').")
    return out


# ----------------------------------------------------------------------------- part 9
def part_9():
    print("\nPART 9. Item 19: the pull, the tape and the radius")
    sigma = 1 / 2.34 ** 2 / 0.1973  # GeV per fm, the reviewer's inputs
    tape = (0.929 / 1.0, 0.929 / 0.8)
    ring = tuple(x / (2 * math.pi) for x in tape)
    bound = tuple(x * (2 / math.sqrt(3)) / 4 for x in tape)
    r = 0.8407
    print(f"  pull from the published fit: {sigma:.3f} GeV a fm; tape {tape[0]:.3f} to {tape[1]:.3f} fm")
    print(f"  as an even ring: radius {ring[0]:.3f} to {ring[1]:.3f} fm; short of {r} by {r / ring[1]:.1f} to {r / ring[0]:.1f} times")
    print(f"  the most point charges on an evenly weighted closed ring can give (2/sqrt(3) of a quarter of the length):")
    print(f"      {bound[0]:.3f} to {bound[1]:.3f} fm; short by {r / bound[1]:.1f} to {r / bound[0]:.1f} times")
    foldy = 0.75 * (P.HBARC / P.MP) ** 2
    print(f"  one term the measured radius holds beside where the charges sit (the Darwin-Foldy term, general")
    print(f"      knowledge, to verify): {foldy:.4f} fm^2 of the measured {r * r:.4f}, {100 * foldy / (r * r):.1f} in 100")
    rng = random.Random(20261231)
    worst = 0.0
    for _ in range(3000):
        n = rng.randint(3, 12)
        pts = np.array([[rng.gauss(0, 1) for _ in range(3)] for _ in range(n)])
        nxt = np.roll(pts, -1, axis=0)
        seg = np.linalg.norm(nxt - pts, axis=1)
        length = seg.sum()
        mid = ((pts + nxt) / 2 * seg[:, None]).sum(axis=0) / length  # the average of the path's points
        far = np.linalg.norm(pts - mid, axis=1).max()  # the farthest point of a polygon is a corner
        worst = max(worst, far / length)
    print(f"  3,000 random closed paths: the farthest point from the path's middle is at most {worst:.4f} of its length (a quarter is 0.25)")
    return dict(sigma=sigma, tape=tape, ring=ring, bound=bound, short=(r / bound[1], r / bound[0]), short_ring=(r / ring[1], r / ring[0]), worst=worst)


# ----------------------------------------------------------------------------- part 10
def part_10():
    print("\nPART 10. Item 20: the push's share of the weight at rest")
    out = {}
    for k in (1, 2):
        # E(R) = s R + A / R^k at rest: s R = k A / R^k, so the push A / R^k is 1 / (k + 1) of the whole
        out[k] = F(1, k + 1)
        print(f"  a push falling as one over the size to the power {k}: {out[k]} of the weight")
    return out


# ----------------------------------------------------------------------------- part 11
def part_11():
    print("\nPART 11. The blind session's answers to the follow-up questions, two of them made again")
    kinds = {"u": 2, "d": -1, "anti-u": -2, "anti-d": 1}
    quark = {"u": 1, "d": 1, "anti-u": -1, "anti-d": -1}
    nets, bad = set(), 0
    for n in range(1, 6):
        for combo in itertools.combinations_with_replacement(kinds, n):
            net = sum(kinds[c] for c in combo)
            closes = net % 3 == 0
            count3 = sum(quark[c] for c in combo) % 3 == 0
            bad += closes != count3
            if closes:
                nets.add(abs(net))
    four_one = 4 * kinds["u"] + kinds["anti-d"]
    print(f"  groupings of one to five pieces that close as tape add to (thirds, either sign): {sorted(nets)}")
    print(f"  four ups with an anti-down: {four_one} thirds, a charge of {four_one // 3}")
    print(f"  closing and 'quarks less antiquarks is a multiple of three' disagree in {bad} groupings")

    # four thirds of twist, two each way, on one to three whole curls of either hand; each curl holds some
    best = None
    for n in (1, 2, 3):
        for hands in itertools.product((1, -1), repeat=n):
            for where in itertools.product(range(n), repeat=4):
                if set(where) != set(range(n)):
                    continue
                signs = (1, 1, -1, -1)
                tw = [sum(s for s, w in zip(signs, where) if w == i) for i in range(n)]
                parts = sum((4 * h + t) ** 2 for h, t in zip(hands, tw))
                if best is None or parts < best[0]:
                    best = (parts, n, hands, tuple(tw))
    print(f"  four thirds, two each way, cancelling only against the curl's hand: least {best[0]} parts")
    print(f"      (on {best[1]} curls, hands {best[2]}, twists {best[3]}); {best[0] * P.U:.2f} MeV")
    return dict(nets=sorted(nets), four_one=four_one, bad=bad, best=best)


# ----------------------------------------------------------------------------- checks
def main():
    a1 = part_1()
    a2 = part_2()
    a3 = part_3()
    a4 = part_4()
    a5 = part_5()
    a6 = part_6()
    a7 = part_7()
    a8 = part_8()
    a9 = part_9()
    a10 = part_10()
    a11 = part_11()
    print("\nCHECKS")
    held("T1 a need is stopped by three (neutrino, neutron, lambda), by the delta of no charge only if 3/2 counts, and the four charged whole spins stop only the other way round",
         a1["need_half"] == ["neutrino", "neutron", "lambda"] and a1["need_odd"] == ["neutrino", "neutron", "lambda", "delta 0"]
         and a1["gives"] == ["pion -", "kaon -", "rho -", "W -"] and len(a1["both"]) == 8)
    held("T2 one, two, three half spins make 1/2; 0 or 1; 1/2 or 3/2",
         a2[1] == [F(1, 2)] and a2[2] == [F(1), F(0)] and a2[3] == [F(3, 2), F(1, 2)])
    pr = a3["pairs"]
    k_aab = "two alike and one odd, spin 1/2 (sites: alike, alike, odd)"
    k_lam, k_sig = "lambda (sites: up, down, strange)", "neutral sigma (sites: up, down, strange)"
    held("T3 two alike never cancelled, each unlike pair three times in four; lambda 1, 1/4, 1/4; neutral sigma 0, 3/4, 3/4",
         all(near(x, y, 1e-12) for x, y in zip(pr[k_aab], (0, 0.75, 0.75)))
         and all(near(x, y, 1e-12) for x, y in zip(pr[k_lam], (1, 0.25, 0.25)))
         and all(near(x, y, 1e-12) for x, y in zip(pr[k_sig], (0, 0.75, 0.75))))
    held("T4 the reviewer's fit and its five differences come back, and ours from the full inputs is within 0.001 of it",
         a3["okc"] and near(a3["uc"], 1.8518, 0.0001) and near(a3["dc"], -0.9718, 0.0001) and near(a3["uo"], a3["uc"], 0.001)
         and near(a3["do"], a3["dc"], 0.001) and near(a3["worst_o"], a3["worst_c"], 0.002))
    held("T5 56 = 8 x 2 + 10 x 4 with color; 20 = 8 x 2 + 1 x 4 without", a4["sym"] == (56, 8, 10) and a4["anti"] == (20, 8, 1))
    held("T6 the reviewer's arithmetic on items 11 to 13",
         near(a5["a"][0], 11.691, 0.001) and near(a5["a"][1], 13.797, 0.001) and near(a5["a"][3], 1.137, 0.001)
         and near(a5["b"][1], 1.69, 1e-9) and near(100 * a5["b"][2] / 1.29333, 30.7, 0.05) and a5["c"] == (49, 45, 33, 27))
    held("T7 eleven ways of laying seven thirds give 10.6 to 15.2 coils; the reviewer's 15.246 and 15.173 come back",
         a6["n"] == 11 and near(a6["lo"], 10.6, 0.05) and near(a6["hi"], 15.2, 0.05) and near(a6["c1"], 15.246, 0.001) and near(a6["c2"], 15.173, 0.001))
    first = a7["rows"][0]
    held("T8 sigma(1385)+ less sigma+ is within a tenth of 28 coils, and was not among the eleven",
         abs(first[4]) < 0.1 and round(first[3]) == 28 and a7["near_old"] == 0)
    n16 = a7["sets"]["sixteen (the eleven and all five gaps)"]
    n13 = a7["sets"]["thirteen (the eleven and the two gaps known to 0.06 of a coil)"]
    held("T9 with the spin gaps added, no more than chance land within a tenth (by hand: one of sixteen)",
         n16[1] <= 0.2 * n16[0] and n13[1] <= 0.2 * n13[0] and n16[1] == 1)
    held("T10 on the fuller lists no unit between 4 and 12 MeV stands out (matched at least one time in twenty)",
         n16[4] / n16[5] > 0.05 and n13[4] / n13[5] > 0.05)
    d = {x[0]: x for x in a8}
    held("T11 counting every loop as one, the neutron's decay is 1 -> 3 and is stopped",
         not d["neutron -> proton, electron, antineutrino"][2] and not d["muon -> electron, antineutrino, neutrino"][2])
    held("T12 with an antiparticle's loop at minus one: the four measured decays balance, proton -> positron, pion is stopped, three downs -> electron, light is allowed",
         all(x[3] for x in a8 if x[1]) and not d["proton -> positron, pion"][3] and d["three downs -> electron, light"][3]
         and d["neutron -> neutrino, pion"][3])
    held("T13 the second count beside it stops every unseen decay on the list and keeps the four measured",
         all(x[4] for x in a8 if x[1]) and not any(x[4] for x in a8 if not x[1]))
    held("T14 pull 0.927, tape 0.929 to 1.161, ring 0.148 to 0.185; least shortfall 2.5 to 3.1; as a ring 4.5 to 5.7",
         near(a9["sigma"], 0.927, 0.002) and near(a9["tape"][1], 1.161, 0.001) and near(a9["ring"][0], 0.148, 0.001)
         and near(a9["ring"][1], 0.185, 0.001) and near(a9["short"][0], 2.5, 0.05) and near(a9["short"][1], 3.1, 0.05)
         and near(a9["short_ring"][0], 4.5, 0.06) and near(a9["short_ring"][1], 5.7, 0.06))
    held("T15 no point of 3,000 random closed paths is farther than a quarter of the length from the path's middle", a9["worst"] <= 0.25 + 1e-12)
    held("T16 push share a half for k = 1, a third for k = 2", a10[1] == F(1, 2) and a10[2] == F(1, 3))
    held("T17 four ups with an anti-down add to 9 thirds; closing groupings add to 0, 3, 6 or 9; closing is the count of three",
         a11["four_one"] == 9 and a11["nets"] == [0, 3, 6, 9] and a11["bad"] == 0)
    held("T18 four thirds, neutral and closing, never under 8 parts when a twist cancels only against its curl's hand", a11["best"][0] == 8)
    n_ok = sum(1 for _, ok in RESULTS if ok)
    print(f"\n{n_ok} of {len(RESULTS)} checks held.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
