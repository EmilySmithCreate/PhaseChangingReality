"""Sandbox look, 29 December 2026: the energy ledger of the tape picture.

After her request of 29 December (notebook): tests and runs that "clearly define the energies associated
with each component and their interactions", to tell an unidentified factor from an emergent or
combinatorial effect from a mis-described one. Nothing here is registered. Part A is arithmetic on
measured masses with the mass rule exactly as the programme page and look 5 of tape_rings_look.py have
it; part B counts small rings. The brief is docs/design/energy_ledger_brief_2026-12-29.md.

The rule as it stands (hers where the page says so; the split and the costs ours, by hand):
  * one part of leftover curl u = m_e / (1 + s_e), s_e the electron's charge share (Weisskopf's
    logarithm, the loop's size taken as the Planck length);
  * a curl with thirds on it weighs (4 x curls - total thirds) squared, in parts;
  * a coil brings a full curl of its own with nothing cancelled: 16 parts;
  * a charge costs a share of the weight, (3 alpha / 2 pi) ln(M_Planck / m), times the charge squared;
  * showing a color costs one whole charge's share (set after seeing the numbers; the page says so).

Measured masses are from memory of the Particle Data Group's 2024 tables: general knowledge, to verify.

EXPECTATIONS, written by hand before the first run:
  L1  The page's numbers come back: 0.433 MeV a part, 18 % share, 6.9 MeV a coil, up 2.04 and 4.60 by
      the rule alone and 2.18 and 4.67 with costs, ratio 0.47, neutron over proton 2.5 then about 1.5,
      the muon's 105.1 and 109.1, the tau between 222 and 223.
  L2  How the charge share is applied moves the count of coils: share on everything 13.07 and 222.6
      (muon, tau); on the leftover curl only 15.17 and 256.3; no share 12.86 and 217.3; share with the
      loop's size growing with its steps about 13.2 and 226.8.
  L3  If a nucleon's coils paid for charge the way the muon's are charged, the neutron would come out
      BELOW the proton: by about 120 MeV (by the whole charge) or about 40 MeV (by the quarks' charges
      squared). With coils paying nothing it is +1.47 MeV. Measured: +1.293.
  L4  With a proton's three folds sharing ONE curl (the working assumption of 28 December) the neutron
      is one part lighter than the proton before any cost, about -1.5 MeV after the proton's charge, and
      no whole number of extra coils brings it within 2 MeV of +1.293. With each quark its own curl
      (the page): +1.47.
  L5  Of 16 ways tried (two leftovers, four ways of charging, two leptons) no more than 3 land within a
      tenth of a whole number of coils, which is what chance gives (3.2).
  L6  A rule with no pair term gives the five measured up-for-down differences of the nucleon and the
      strange baryons as 1.46, 4.98, 1.46, 3.52, 3.52 MeV against 1.293, 8.08, 3.27, 4.81, 6.85: right
      in sign and order, short wherever a strange stretch is in company, by about 1.6 MeV for each.
  L7  The neutrino bounds a wide bend below a millionth of a part. The delta-plus and the proton,
      alike in thirds, colors and charge, differ by about 40 coils' worth.
  C1  (part B) Six-fold rings exist at 3, 4, 5 and 6 coils (known from look 3).
  C2  Their number grows faster than in proportion to the coils.
  C3  Their size (root mean square distance from the middle) at 6 coils is 1.5 to 2.5 times that at 3.
  C4  Close approaches between different parts of a ring are rare: fewer than one a ring on average at
      3 coils. (A guess; nothing by hand behind it.)

RUN 1 (kept): ten of eleven held. C4 FAILED as written, through a faulty measure of ours: it counted
the two points either side of every fold, which sit exactly one step apart by geometry, six a ring
(6.4 to 6.5 a ring at every count, in every ring). Run 2 reads only points at least three steps apart
along the ring; the expectation is unchanged.

RUN 2 (kept): eleven of eleven. Close approaches a ring 0.545, 0.545, 0.414, 0.380 at 3, 4, 5, 6 coils:
they do not rise with the coils.

ADDED FOR RUN 3, written before it ran (after the fresh-reader audit of 28 December came back):
  L8  The muon's two fold curls are pooled before squaring, (8 - 7) squared; its coils are not. Pooling
      the coils the same way, (4 x coils + 1) squared, the muon needs about 3.4 coils and the tau about
      14.7, neither within a tenth of a whole number (by hand: 3.37, 14.67).
  L9  If a proton's coils pay nothing for charge it holds between 130 and 137 of them (by hand 133.9),
      against 116.3 if they pay as a muon's do: the way of charging alone moves its count by more than
      fifteen coils.
  C5  NOT BLIND (the audit reported it at 13 coils and we check it at 3 to 6): no six-fold ring has
      every stretch a whole number of turns, so a "coil" is six tight steps of the total, three of each
      hand, and not an object that can be pointed to on the ring.
  C6  (a guess) Under a third of the rings have two steps that pass through each other between lattice
      points. The looks so far call a ring clear of itself when its points are distinct, which does
      not rule that out.
  F1  (part C) Closing does not pick the number of coils: growing chosen stretches by whole turns gives
      a six-fold ring that closes as tape, points distinct, no step through another, at every whole
      number of coils from 3 to 230; so 13, 222 and 223 all close.
  F2  The same for five corners (three folds, two wide bends): 4 + 6k tight steps for every k from 0
      to 120.

RUN 3 (kept): seventeen of seventeen.

ADDED FOR RUN 4 (part A only), written before it ran:
  L10 The charge's cost counted by pairs of thirds (the product of the two charges over their distance,
      one strength c for every pair) gives neutron - proton = swap - c/3, sigma-minus - sigma-plus =
      2 swap + c/3, xi-minus - xi-zero = swap + 2c/3. With her rule's swap (2.50 MeV) and c set from the
      neutron's lead (3.6 MeV), the sigma and the xi differences each come out 1.8 to 2.0 MeV short, by
      the same amount; that c is about twice what two charges 0.84 fm apart give (1.71 MeV), and with
      1.71 the neutron's lead is 1.92 MeV. (By hand: -1.89, -1.95, 2.1 times, 1.924.)

Run:  python sandbox/energy_ledger_look.py                     (part A, a second)
      python sandbox/energy_ledger_look.py census families     (all parts, a few minutes)
Kept output: sandbox/out/energy_ledger_look_run1.txt, _run2.txt, _run3.txt, _run4_partA.txt
"""
from __future__ import annotations

import collections
import itertools
import math
import os
import sys

ALPHA = 1 / 137.035999
M_PLANCK = 1.220890e22  # MeV
HBARC = 197.3269804  # MeV fm
ME, MMU, MTAU = 0.51099895, 105.6583755, 1776.86
MP, MN = 938.27208816, 939.56542052
MU_Q, MD_Q = 2.16, 4.70  # at 2 GeV; the page's figures
R_PROTON = 0.8409  # fm
SIGMA_P, SIGMA_0, SIGMA_M = 1189.37, 1192.642, 1197.449
XI_0, XI_M = 1314.86, 1321.71
DELTA = 1232.0
NU_BOUND_EV = 0.8


def share(m, size_over_planck=1.0):
    """Weisskopf's share of the weight for one whole charge; the loop's size in Planck lengths."""
    return (3 * ALPHA / (2 * math.pi)) * (math.log(M_PLANCK / m) - math.log(size_over_planck))


S_E = share(ME)
U = ME / (1 + S_E)
COIL = 16


def held(name, ok):
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


# ----------------------------------------------------------------------------- part A
def weight_all(parts):
    m = parts * U
    for _ in range(60):
        m = parts * U * (1 + share(m))
    return m


def coils_needed(m, base, how):
    """Coils that give the measured weight m of a charged lepton, by how the charge share is applied."""
    if how == "all":
        return (m / (U * (1 + share(m))) - base) / COIL
    if how == "base":
        return (m - base * U * (1 + share(m))) / (COIL * U)
    if how == "none":
        return (m / ME - base) / COIL
    if how == "size":
        n = (m / (U * (1 + share(m))) - base) / COIL
        for _ in range(60):
            steps = 6 * n + 6
            n = (m / (U * (1 + share(m, steps / 3.0))) - base) / COIL
        return n
    raise ValueError(how)


def part_a():
    ok = []
    print("PART A. The ledger as arithmetic")
    print("\nA1. The page's numbers (reproduce before extending)")
    up0, down0 = 4 * ME, 9 * ME
    up = 4 * U * (1 + (4 / 9) * S_E + S_E)
    down = 9 * U * (1 + (1 / 9) * S_E + S_E)
    ball = 0.6 * ALPHA * HBARC / R_PROTON
    np_rule, np_costs = 5 * ME, (down - up) - ball
    mu1, mu9 = weight_all(COIL * 13 + 1), weight_all(COIL * 13 + 9)
    tau = coils_needed(MTAU, 1, "all")
    print(f"  one part {U:.4f} MeV; electron's share {S_E:.4f}; split {U:.3f} + {ME - U:.3f}")
    print(f"  a coil before costs {COIL * U:.2f} MeV")
    print(f"  up, down by the rule alone {up0:.2f}, {down0:.2f}; with costs {up:.2f}, {down:.2f}; ratio {up / down:.3f}")
    print(f"  the proton's charge in a ball of {R_PROTON} fm: {ball:.3f} MeV")
    print(f"  neutron over proton: rule alone {np_rule:.2f}; with costs {np_costs:.3f}; measured {MN - MP:.3f}")
    print(f"  muon, 13 coils: leftover 1 part {mu1:.1f}, 9 parts {mu9:.1f}; tau wants {tau:.2f} coils")
    ok.append(
        held(
            "L1 the page's numbers come back",
            abs(U - 0.4332) < 5e-4
            and abs(S_E - 0.18) < 0.005
            and abs(COIL * U - 6.9) < 0.05
            and abs(up0 - 2.04) < 0.01
            and abs(down0 - 4.60) < 0.01
            and abs(up - 2.18) < 0.01
            and abs(down - 4.67) < 0.01
            and abs(up / down - 0.47) < 0.005
            and abs(np_rule - 2.5) < 0.1
            and abs(np_costs - 1.5) < 0.1
            and abs(mu1 - 105.1) < 0.05
            and abs(mu9 - 109.1) < 0.05
            and 222 < tau < 223,
        )
    )

    print("\nA2. The count of coils a lepton needs, by how its charge is charged for (leftover 1 part)")
    print("  way of charging                         muon     tau")
    names = {
        "all": "share on everything (the page)",
        "base": "share on the leftover curl only",
        "none": "no share (0.511 MeV a part)",
        "size": "share, loop size growing with steps",
    }
    got = {}
    for how in ("all", "base", "none", "size"):
        got[how] = (coils_needed(MMU, 1, how), coils_needed(MTAU, 1, how))
        print(f"  {names[how]:38s} {got[how][0]:7.2f} {got[how][1]:8.2f}")
    want = {"all": (13.07, 222.6), "base": (15.17, 256.3), "none": (12.86, 217.3), "size": (13.2, 226.8)}
    ok.append(
        held(
            "L2 the four ways give the counts written by hand",
            all(abs(got[k][0] - want[k][0]) < 0.06 and abs(got[k][1] - want[k][1]) < 0.6 for k in want),
        )
    )
    per_decade_mu = (MMU / (U * (1 + share(MMU)))) * (3 * ALPHA / (2 * math.pi)) * math.log(10) / (1 + share(MMU)) / COIL
    per_decade_tau = (MTAU / (U * (1 + share(MTAU)))) * (3 * ALPHA / (2 * math.pi)) * math.log(10) / (1 + share(MTAU)) / COIL
    print(f"  a loop ten times larger moves the count by {per_decade_mu:.2f} coils (muon), {per_decade_tau:.2f} (tau)")
    print(f"  tau less muon, share on everything: {got['all'][1] - got['all'][0]:.2f} coils")

    print("\nA3. The same charging asked of the proton and neutron, each quark with its own curl (17 and 22 parts)")
    s_p = share(MP)
    n_coils = (MP / (U * (1 + s_p)) - 17) / COIL
    n_whole = (22 + COIL * n_coils) * U
    n_quarks = (22 + COIL * n_coils) * U * (1 + (2 / 3) * s_p)
    d_whole, d_quarks = n_whole - MP, n_quarks - MP
    print(f"  coils in the proton if its coils pay the whole charge's share: {n_coils:.1f}")
    print(f"  neutron less proton, coils paying by the whole charge:        {d_whole:+8.1f} MeV")
    print(f"  neutron less proton, coils paying by the quarks' charges sq.: {d_quarks:+8.1f} MeV")
    print(f"  neutron less proton, coils paying nothing (the page):         {np_costs:+8.2f} MeV")
    print(f"  measured:                                                     {MN - MP:+8.3f} MeV")
    print(f"  share of muon-style charging a nucleon's coils can carry within 1 MeV: {1 / abs(d_whole):.3f}, {1 / abs(d_quarks - np_costs):.3f}")
    ok.append(held("L3 about -120, about -40, +1.47", -135 < d_whole < -105 and -48 < d_quarks < -32 and abs(np_costs - 1.47) < 0.02))

    print("\nA4. One shared curl for a proton's three folds, against a curl for each quark")
    shared = ((4 - 4) ** 2 - (4 - 5) ** 2) * U
    after = shared - ball
    nearest = min((abs(after + k * COIL * U - (MN - MP)), k) for k in range(-2, 3))
    print(f"  shared curl: proton (4 - 5) squared = 1 part, neutron (4 - 4) squared = 0: {shared:+.2f} MeV, {after:+.2f} after the proton's charge")
    print(f"  nearest to +1.293 with a whole number of extra coils in the neutron: off by {nearest[0]:.2f} MeV (extra coils {nearest[1]})")
    print(f"  a curl for each quark: 4 + 4 + 9 against 4 + 9 + 9 parts: {np_costs:+.2f} MeV")
    ok.append(held("L4 shared curl cannot reach +1.293 within 2 MeV; own curls +1.47", abs(after + 1.5) < 0.1 and nearest[0] > 2 and abs(np_costs - 1.47) < 0.02))

    print("\nA5. How often a count lands near a whole number (rule 13)")
    near = 0
    rows = []
    for base in (1, 9):
        for how in ("all", "base", "none", "size"):
            for name, m in (("muon", MMU), ("tau", MTAU)):
                c = coils_needed(m, base, how)
                off = abs(c - round(c))
                near += off <= 0.1
                rows.append((base, how, name, c, off))
    for base, how, name, c, off in rows:
        print(f"  leftover {base}, {how:5s}, {name:4s}: {c:8.2f} coils, {off:.2f} from a whole number")
    print(f"  within a tenth of a whole number: {near} of {len(rows)}; chance gives {0.2 * len(rows):.1f}")
    ok.append(held("L5 no more than 3 of 16", near <= 3))

    print("\nA6. Up for down in different company: a rule with no pair term against five measured differences")
    swap = down - up
    cases = [
        ("neutron - proton", swap - ball, MN - MP, 0, 1),
        ("sigma-minus - sigma-plus", 2 * swap, SIGMA_M - SIGMA_P, 1, 2),
        ("sigma-zero - sigma-plus", swap - ball, SIGMA_0 - SIGMA_P, 1, 1),
        ("sigma-minus - sigma-zero", swap + ball, SIGMA_M - SIGMA_0, 1, 1),
        ("xi-minus - xi-zero", swap + ball, XI_M - XI_0, 2, 1),
    ]
    print("  difference                  rule    measured   miss   strange in company   miss a swap")
    per = collections.defaultdict(list)
    for name, rule, meas, ns, nswap in cases:
        miss = rule - meas
        per[ns].append(miss / nswap)
        print(f"  {name:26s} {rule:6.2f}   {meas:7.3f}  {miss:+6.2f}          {ns}            {miss / nswap:+6.2f}")
    means = {k: sum(v) / len(v) for k, v in per.items()}
    print(f"  mean miss a swap with 0, 1, 2 strange stretches in company: {means[0]:+.2f}, {means[1]:+.2f}, {means[2]:+.2f} MeV")
    cg = (SIGMA_M - SIGMA_P) - ((MN - MP) + (XI_M - XI_0))
    print(f"  measured: (sigma-minus - sigma-plus) less (neutron - proton) less (xi-minus - xi-zero) = {cg:+.3f} MeV")
    step1, step2 = means[1] - means[0], means[2] - means[1]
    ok.append(
        held(
            "L6 short by about 1.6 MeV for each strange stretch in company",
            abs(means[0]) < 0.3 and 1.2 < -step1 < 2.2 and 1.2 < -step2 < 2.2,
        )
    )

    print("\nA7. Two parts the rule gives no weight, bounded by measurements")
    bend = NU_BOUND_EV * 1e-6 / 4 / U
    spin = (DELTA - MP) / (COIL * U)
    print(f"  a wide bend (a neutrino's loop is four and weighs under {NU_BOUND_EV} eV): under {bend:.1e} parts each")
    print(f"  delta-plus less proton, alike in thirds, colors and charge: {DELTA - MP:.0f} MeV = {spin:.0f} coils before costs")
    ok.append(held("L7 a wide bend under a millionth of a part; about 40 coils", bend < 1e-6 and 34 < spin < 46))

    print("\nA8. One square for all of a ring's curls, coils included (the way the muon's two fold curls are pooled)")
    pooled = {}
    for name, m in (("muon", MMU), ("tau", MTAU)):
        parts = m / (U * (1 + share(m)))
        pooled[name] = (math.sqrt(parts) - 1) / 4
        print(f"  {name}: {parts:.1f} parts in all; each coil its own: {(parts - 1) / COIL:.2f} coils; pooled before squaring: {pooled[name]:.2f}")
    ok.append(
        held(
            "L8 pooled: about 3.4 and 14.7, neither within a tenth of a whole number",
            abs(pooled["muon"] - 3.4) < 0.1 and abs(pooled["tau"] - 14.7) < 0.1 and all(abs(c - round(c)) > 0.1 for c in pooled.values()),
        )
    )
    free = (MP - (2 * up + down + ball)) / (COIL * U)
    print(f"  the proton's coils if they pay nothing for charge: {free:.1f}; if they pay as a muon's do: {n_coils:.1f}; apart by {free - n_coils:.1f}")
    print(f"  the rung between one count and the next: {COIL * U:.2f} MeV unpaid, {COIL * U * (1 + share(MMU)):.2f} MeV at the muon's share")
    ok.append(held("L9 between 130 and 137, and more than fifteen coils from 116.3", 130 < free < 137 and free - n_coils > 15))

    print("\nA9. The charge's cost by pairs of thirds: the product of two charges over their distance, one strength c for all")
    # sums of products of charges over the three pairs: uud 0, udd -1/3, uus 0, uds -1/3, dds +1/3, uss -1/3, dss +1/3
    c_fit = 3 * (swap - (MN - MP))
    c_ball = ALPHA * HBARC / R_PROTON
    rows9 = [
        ("sigma-minus - sigma-plus", 2 * swap + c_fit / 3, SIGMA_M - SIGMA_P),
        ("sigma-zero - sigma-plus", swap - c_fit / 3, SIGMA_0 - SIGMA_P),
        ("sigma-minus - sigma-zero", swap + 2 * c_fit / 3, SIGMA_M - SIGMA_0),
        ("xi-minus - xi-zero", swap + 2 * c_fit / 3, XI_M - XI_0),
    ]
    print(f"  her rule's down less up: {swap:.3f} MeV; c set from the neutron's lead: {c_fit:.2f} MeV; c for charges {R_PROTON} fm apart: {c_ball:.2f} MeV")
    for name, rule, meas in rows9:
        print(f"  {name:26s} {rule:6.2f}   measured {meas:6.3f}   miss {rule - meas:+.2f}")
    np_ball = swap - c_ball / 3
    print(f"  neutron over proton with c from the measured radius: {np_ball:.2f} (the page's charged ball: {np_costs:.2f}; measured {MN - MP:.3f})")
    m_s, m_x = rows9[0][1] - rows9[0][2], rows9[3][1] - rows9[3][2]
    ok.append(
        held(
            "L10 the sigma and xi differences each 1.8 to 2.0 MeV short; c about twice a 0.84 fm pair; 1.9 with c from the radius",
            -2.0 < m_s < -1.8 and -2.0 < m_x < -1.8 and 1.8 < c_fit / c_ball < 2.4 and abs(np_ball - 1.92) < 0.03,
        )
    )
    return ok


def _tape():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import tape_rings_look as T

    return T


def _cross3(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def crossings(pts, steps):
    """Pairs of steps that pass through each other between lattice points. Exact, in whole numbers.

    p + s a = q + t b with 0 < s, t < 1. Two steps can meet only inside a unit cube both their boxes hold.
    """
    cells = collections.defaultdict(list)
    for i, (p, a) in enumerate(zip(pts, steps)):
        lo = [min(p[k], p[k] + a[k]) for k in range(3)]
        hi = [max(p[k], p[k] + a[k]) for k in range(3)]
        for x in range(lo[0], hi[0]):
            for y in range(lo[1], hi[1]):
                for z in range(lo[2], hi[2]):
                    cells[(x, y, z)].append(i)
    seen = set()
    count = 0
    for members in cells.values():
        for ii in range(len(members)):
            for jj in range(ii + 1, len(members)):
                i, j = members[ii], members[jj]
                if (i, j) in seen:
                    continue
                seen.add((i, j))
                a, b = steps[i], steps[j]
                nrm = _cross3(a, b)
                dd = _dot3(nrm, nrm)
                if dd == 0:
                    continue
                w = tuple(pts[j][k] - pts[i][k] for k in range(3))
                if _dot3(w, nrm) != 0:
                    continue
                s = _dot3(_cross3(w, b), nrm)
                t = _dot3(_cross3(w, a), nrm)
                if 0 < s < dd and 0 < t < dd:
                    count += 1
    return count


def _points(T, steps):
    pts = []
    p = (0, 0, 0)
    for s in steps:
        pts.append(p)
        p = T.add(p, s)
    return pts


# ----------------------------------------------------------------------------- part B
def part_b(tmax=36):
    T = _tape()

    print(f"\nPART B. A census of six-fold rings holding 3 to {tmax // 6} coils (7 to 14 coils are left unread, held out)")
    u = (2, 1, 1)
    flat = {v: [b for b, kd, _ in T._BEND[v] if kd == "f"] for v in T.V}

    def chains(v0, k):
        out = [((0, 0, 0), v0, 0, 0, ())]
        for _ in range(k):
            nxt = []
            for d, v, s_t, tot, par in out:
                for a in range(tmax // 2 + 1):
                    if tot + a > tmax:
                        break
                    for h in (1,) if a == 0 else (1, -1):
                        if a:
                            r = T._TIGHT[(v, h)]
                            d1 = T.add(d, T._disp(r, v, a))
                            v1 = T._P[r][a % 3][v]
                        else:
                            d1, v1 = d, v
                        e = T.add(d1, v1)
                        for b in flat[v1]:
                            nxt.append((e, T.T[b][v1], s_t + h * a, tot + a, par + ((a * h, b),)))
            out = nxt
        return out

    second = collections.defaultdict(list)
    for w in T.V:
        for d, v, s_t, tot, par in chains(w, 3):
            if v == u:
                second[(w, d, s_t)].append((tot, par))
    rings = collections.defaultdict(dict)
    for d, v, s_t, tot, par in chains(u, 3):
        for tot2, par2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t), ()):
            total = tot + tot2
            if total > tmax or total == 0:
                continue
            steps = T._expand(u, par + par2)
            if not T._simple(steps):
                continue
            n = len(steps)
            canon = min(tuple(steps[i:] + steps[:i]) for i in range(n))
            rings[total].setdefault(canon, (steps, par + par2))

    table = {}
    extra = {}
    print("  coils  tight steps   rings   stretch patterns   size (rms)   longest reach   close approaches a ring   rings with one")
    for total in sorted(rings):
        sizes, reaches, contacts, withc = [], [], [], 0
        pats = set()
        whole_turns = mirror = crossed = 0
        for steps, par in rings[total].values():
            pts = _points(T, steps)
            signed = [a for a, _ in par]
            whole_turns += all(a % 3 == 0 for a in signed)
            mirror += sorted(a for a in signed if a > 0) == sorted(-a for a in signed if a < 0)
            crossed += crossings(pts, steps) > 0
            n = len(pts)
            cx = [sum(q[i] for q in pts) / n for i in range(3)]
            sizes.append(math.sqrt(sum((q[i] - cx[i]) ** 2 for q in pts for i in range(3)) / n))
            reach, c = 0.0, 0
            for i in range(n):
                for j in range(i + 1, n):
                    d2 = sum((pts[i][k] - pts[j][k]) ** 2 for k in range(3))
                    reach = max(reach, d2)
                    # run 1 used ">= 2", which counts the two points either side of every fold
                    if min(j - i, n - (j - i)) >= 3 and d2 <= 6:
                        c += 1
            reaches.append(math.sqrt(reach))
            contacts.append(c)
            withc += c > 0
            lens = tuple(abs(a) for a, _ in par)
            pats.add(min(lens[i:] + lens[:i] for i in range(6)))
        m = len(sizes)
        table[total] = (m, sum(sizes) / m, sum(contacts) / m)
        extra[total] = (m, whole_turns, mirror, crossed)
        print(
            f"  {total / 6:5.1f}  {total:6d}     {m:7d}   {len(pats):8d}          {sum(sizes) / m:7.2f}      {sum(reaches) / m:7.2f}"
            f"            {sum(contacts) / m:7.3f}              {withc / m:6.3f}"
        )
    ok = []
    whole = [t for t in (18, 24, 30, 36) if t <= tmax]
    ok.append(held("C1 rings at 3, 4, 5 and 6 coils", all(t in table for t in whole)))
    if all(t in table for t in whole):
        m3, m6 = table[18][0], table[whole[-1]][0]
        ok.append(held("C2 the number of rings grows faster than the coils", m6 / m3 > whole[-1] / 18))
        ratio = table[whole[-1]][1] / table[18][1]
        print(f"  size at {whole[-1] // 6} coils over size at 3: {ratio:.2f}")
        ok.append(held("C3 size ratio between 1.5 and 2.5", 1.5 <= ratio <= 2.5))
        ok.append(held("C4 fewer than one close approach a ring at 3 coils", table[18][2] < 1))
        other = sorted(t for t in table if t % 6)
        print(f"  tight-step totals that close and are not whole coils: {other if other else 'none'}")
    print("  coils   rings   every stretch whole turns   right and left stretches alike   a step passes through another")
    for total in sorted(extra):
        m, wt, mi, cr = extra[total]
        print(f"  {total / 6:5.1f} {m:7d} {wt:15d} {mi:28d} {cr:30d}   ({cr / m:.3f})")
    tot_m = sum(v[0] for k, v in extra.items() if k % 6 == 0)
    ok.append(held("C5 no ring with every stretch a whole number of turns", sum(v[1] for v in extra.values()) == 0))
    ok.append(held("C6 under a third of the rings have a step passing through another", sum(v[3] for k, v in extra.items() if k % 6 == 0) < tot_m / 3))
    return ok


# ----------------------------------------------------------------------------- part C
def part_c(top=230, top5=120):
    T = _tape()
    print("\nPART C. Does closing pick the number of coils? Rings grown by whole turns")
    u = (2, 1, 1)

    def find(corners, nmax, loose_ok, want, total):
        k1 = (corners + 1) // 2
        k2 = corners - k1
        second = collections.defaultdict(list)
        for w in T.V:
            for d, v, s_t, s_l, nf, par in T._chains(w, k2, nmax, loose_ok):
                if v == u:
                    second[(w, d, s_t, s_l)].append((nf, par))
        out = []
        for d, v, s_t, s_l, nf, par in T._chains(u, k1, nmax, loose_ok):
            for nf2, par2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t, -s_l), ()):
                full = par + par2
                if (nf + nf2, corners - nf - nf2) != want or sum(abs(a) for a, _ in full) != total:
                    continue
                if T._simple(T._expand(u, full)):
                    out.append(full)
        return out

    def starts(full):
        v = u
        out = []
        for ah, b in full:
            out.append(v)
            if ah:
                r = T._TIGHT[(v, 1 if ah > 0 else -1)]
                for _ in range(abs(ah)):
                    v = T.T[r][v]
            v = T.T[b][v]
        return out

    def choices(full):
        """Sets of stretches that can each take a whole turn more and still close: pitches cancel, hands balance."""
        st = starts(full)
        opts = [[0] + ([1 if ah > 0 else -1] if ah else [1, -1]) for ah, _ in full]
        good = []
        for ch in itertools.product(*opts):
            if not any(ch) or sum(ch) != 0:
                continue
            tot = (0, 0, 0)
            for h, v in zip(ch, st):
                if h:
                    tot = T.add(tot, T._S3[(T._TIGHT[(v, h)], v)])
            if tot == (0, 0, 0):
                good.append(ch)
        return sorted(good, key=lambda c: sum(map(abs, c)))

    def closes(par, want):
        steps = T._expand(u, par)
        if not T._simple(steps):
            return False
        n = len(steps)
        turns = [T.TURN[(steps[i], steps[(i + 1) % n])] for i in range(n)]
        if sum(t[0] for t in turns) or sum(t[1] for t in turns):
            return False
        kinds = collections.Counter(t[2] for t in turns)
        if (kinds.get("f", 0), kinds.get("l", 0)) != want:
            return False
        return crossings(_points(T, steps), steps) == 0

    def grow(bases, want, unit, limit, tries=60):
        """Tight-step totals reached by families that pass at every size up to the limit."""
        reached = set()
        tried = passed = 0
        for full in bases:
            base = sum(abs(a) for a, _ in full)
            for ch in choices(full):
                if tried >= tries:
                    break
                per = 3 * sum(map(abs, ch))
                sizes = [base + per * t for t in range(0, (limit - base) // per + 1)]
                if set(sizes) <= reached:
                    continue
                tried += 1
                good = True
                for t, total in enumerate(sizes):
                    par = tuple(((ah + 3 * t * h) if h else ah, b) for (ah, b), h in zip(full, ch))
                    if not closes(par, want):
                        good = False
                        break
                if good:
                    passed += 1
                    reached |= set(sizes)
            if tried >= tries:
                break
        return reached, tried, passed

    ok = []
    bases6 = find(6, 9, False, (6, 0), 18) + find(6, 12, False, (6, 0), 24)
    print(f"  six folds: {len(bases6)} rings at 3 and 4 coils to grow from (found through one first step, rotations not removed)")
    got6, tried, passed = grow(bases6, (6, 0), 6, 6 * top)
    missing = [c for c in range(3, top + 1) if 6 * c not in got6]
    print(f"  families tried {tried}, passing at every size {passed}; whole numbers of coils from 3 to {top} not reached: {missing if missing else 'none'}")
    print(f"  13 coils: {'closes' if 78 in got6 else 'not reached'}; 222: {'closes' if 1332 in got6 else 'not reached'}; 223: {'closes' if 1338 in got6 else 'not reached'}")
    ok.append(held(f"F1 every whole number of coils from 3 to {top} closes for six folds", not missing))
    bases5 = find(5, 4, True, (3, 2), 4) + find(5, 6, True, (3, 2), 10)
    print(f"  five corners (three folds, two wide bends): {len(bases5)} rings at 4 and 10 tight steps to grow from")
    got5, tried, passed = grow(bases5, (3, 2), 6, 4 + 6 * top5)
    missing5 = [k for k in range(0, top5 + 1) if 4 + 6 * k not in got5]
    print(f"  families tried {tried}, passing at every size {passed}; k from 0 to {top5} with 4 + 6k not reached: {missing5 if missing5 else 'none'}")
    ok.append(held(f"F2 five corners close at 4 + 6k tight steps for every k to {top5}", not missing5))
    return ok


def main(argv):
    ok = part_a()
    if "census" in argv:
        ok += part_b()
    if "families" in argv:
        ok += part_c()
    print(f"\nSUMMARY: {sum(ok)} of {len(ok)} expectations held")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
