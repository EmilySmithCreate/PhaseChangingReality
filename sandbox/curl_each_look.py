"""Sandbox look, 29 December 2026 (second of the day): her answers of today, as arithmetic.

After her answers of 29 December (notebook): a curl for each quark in a proton; the ladder 16, 9, 4, 1, 0;
one charge rule (each quark pays on its own curl, coils pay nothing); the ball for the charge's cost with
its edge at 1.08 fm; a steady pull (every coil the same weight, so the pull is the same at any distance);
the swing holding the proton open; and her way to test what a coil weighs ("other ways we can calculate
the weight using the math from this system and other measured particles that return the same, where they
would not if the rule was incorrect"). Nothing here is registered. The mass rule is the programme page's,
exactly as sandbox/energy_ledger_look.py has it, and its constants are imported from there.

Measured numbers. Read 29 December 2026 from the Particle Data Group's public service (pdgapi.lbl.gov,
2026 edition): the masses of the electron, muon, tau, proton, neutron, lambda, sigma-zero, the K, K*, D,
D*, D_s, D_s*, omega, pi-zero, eta_c, J/psi, eta_b and Upsilon; D*0 - D0; B* - B; the proton's charge
radius; the neutron's mean-square charge radius and magnetic moment. From memory, to verify: the pion's
and kaon's charge radii, and the string tension's range (a search excerpt of the same day gives the square
root of the tension as 445(3)(6) MeV from one lattice paper and 394 MeV from a charmonium fit).
Borsanyi and others (arXiv:1406.4088), table read in the body 29 December: neutron less proton
1.51(16)(23) = 2.52(17)(24) from the quarks' masses - 1.00(07)(14) from the charge.

EXPECTATIONS, written before this script's first run (the lepton counts were seen in the earlier look;
the rest is arithmetic done by hand in the session, so each is a check of that arithmetic):
  K1  The ladder: (4 - t) squared for t = 0, 1, 2, 3, 4 thirds on one curl is 16, 9, 4, 1, 0. Three rows
      added give the proton 17 parts and the neutron 22.
  K2  On exactly three curls, the lightest way to place five thirds is 2, 2, 1 and the lightest way to
      place four is 2, 1, 1: up-up-down and up-down-down.
  K3  With more curls free to take twist the same rule does not stop there: five thirds on five curls
      (45 parts) is lighter than 2, 2, 1 with two empty coils (49), and three single thirds on three
      curls (27) is lighter than an electron's three on one curl with two empty coils (33).
  K4  One curl with four thirds weighs nothing, the neutrino's row: a neutron "born with one curl and four
      thirds" starts at 0 parts; with two coils caught it is 32 parts and spreading to 2, 1, 1 takes it
      down to 22.
  K5  The ball: an even ball whose average (root-mean-square) radius is the proton's has its edge at
      1.085 fm and costs 0.80 MeV, where the earlier look, with the average as the edge, had 1.03. The
      neutron's lead goes from 1.47 to about 1.70 (measured 1.293). Other shapes of the same average
      radius: a shell 0.86, the measured (exponential) shape 0.93.
  K6  By pairs, as a curl for each quark needs: the proton's three pairs cancel at equal distances, the
      neutron's give -1/3. With the like pair as far out as the two radii put it, the charge part of
      the lead is 0.30 to 0.48 MeV, where the rule needs 1.20 and the published values are 0.58 to
      1.30.
  K7  Her test of the coil's weight. If a coil weighs 6.93 MeV and pays nothing, and nothing else
      differs, two particles made of the same quarks differ by whole coils. Of eleven such differences
      measured to 0.06 of a coil or better, no more than chance (2.2) land within a tenth of a whole
      number; by hand I expect none or one.
  K8  No other weight for a coil between 4 and 12 MeV does better than chance on the same eleven: the
      best unit's score is inside what shuffled differences give 19 times in 20.
  K9  The pull. At the published tension, 0.8 to 1.0 GeV for each fm, a coil of 6.93 MeV takes up 0.007
      to 0.009 fm, and a proton's coils laid end to end make about 1 fm of tape. A closed ring of that
      length cannot hold a charge farther than a quarter of its length from its middle: 0.26 fm, against
      0.84 measured. Short by a factor of three or more.
  K10 Weight times width is not the same for the proton, the pion and the kaon: they differ by more
      than a factor of five. (The proton's comes out at 4.00 in units of h-bar c: a known coincidence.)
  K11 The neutron's magnetic moment alone gives a charge spread of -0.127 fm squared (Foldy's term),
      more than the whole measured -0.1155.
  K12 The muon under "coils pay nothing", for three ways of laying its three thirds (all on one curl;
      2 and 1; one on each of three), with and without the color cost: none of the five counts of coils
      is within a tenth of a whole number.

RUN NOTES are in sandbox/LOG.md under 29 December 2026.

WHAT WAS ADDED AFTER THE FIRST RUN (so no expectation was written for it, and none is claimed):
  Part 6, after run 1: the leftover as other powers of the count, to see how much the square matters.
  Part 7, after the fresh reader's audit of the day (docs/handoffs/AUDIT_2026-12-29.md): the muon laid
      with her own seven thirds, and with six; the tape as two strands sharing the pull; the unit scan
      on nine and on seven of the differences, and scored by "most within a tenth".
  Parts 1 to 5 print the same in runs 2 and 3 as in run 1.

WHAT THE EXPECTATIONS ARE: most of K1 to K12 are sums already done by hand in the session, so the
score checks arithmetic; it is not a set of predictions. K7 is looser in code than in its words
(the code passes at up to four, where the words say no more than chance, 2.2, and "none or one" by
hand); it came out 0.
Two of K7's eleven differences are between charged leptons, not between particles of the same quarks.
K12 lays an electron's three thirds, not her muon's seven; part 7 lays the seven.
K9's quarter of the tape's length bounds how far one charge sits from the middle. The measured radius
weighs the charges by sign and can be 2/sqrt(3) times that, so the shortfall is 2.5 to 3.1 times (1.2
to 1.6 with two strands), not the 2.9 to 3.6 (1.4 to 1.8) this script prints: sandbox/shape_numbers_look.py.

Usage:  python sandbox/curl_each_look.py
"""

from __future__ import annotations

import itertools
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import energy_ledger_look as L  # noqa: E402  (the page's rule and constants, one home)

ALPHA, HBARC, U, S_E, COIL = L.ALPHA, L.HBARC, L.U, L.S_E, L.COIL
AHC = ALPHA * HBARC  # MeV fm

# Particle Data Group, 2026 edition, read 29 December 2026 (pdgapi.lbl.gov)
ME, MMU, MTAU = 0.51099895069, 105.6583755, 1776.93
MP, MN = 938.27208943, 939.5654219
R_P = 0.8407  # fm, +-0.0006
R2_N = -0.1155  # fm^2, +-0.0017
MU_N = -1.9130428  # nuclear magnetons
PAIRS = [  # name, difference in MeV, its uncertainty, note
    ("muon - electron", MMU - ME, 0.0000023, "the page: an electron's loop with coil"),
    ("tau - muon", MTAU - MMU, 0.09, "the page: more coil"),
    ("sigma-zero - lambda", 1192.642 - 1115.683, 0.025, "up, down, strange, both spin one half"),
    ("D*0 - D0", 142.014, 0.030, "charm with anti-up; spins lined up or not"),
    ("D*+ - D+", 2010.27 - 1869.66, 0.064, "charm with anti-down"),
    ("D_s* - D_s", 2112.2 - 1968.35, 0.41, "charm with anti-strange"),
    ("B* - B", 45.18, 0.20, "bottom with a light antiquark"),
    ("J/psi - eta_c", 3096.900 - 2984.09, 0.30, "charm with anti-charm"),
    ("K*+ - K+", 891.88 - 493.677, 0.23, "up with anti-strange (the K* is broad, 51 MeV)"),
    ("K*0 - K0", 895.56 - 497.611, 0.20, "down with anti-strange (broad)"),
    ("omega - pi-zero", 782.66 - 134.9768, 0.13, "up and down with their antiquarks, two arrangements"),
]
COARSE = [  # too broad or too coarsely known for a tenth of a coil; shown, not counted
    ("delta - nucleon", 1232.0 - (MP + MN) / 2, 2.0, "three light quarks; the delta is 117 MeV broad"),
    ("Upsilon - eta_b", 9460.40 - 9398.7, 2.0, "bottom with anti-bottom"),
]
# From memory, to verify
R_PION, R_KAON, M_PION, M_KAON = 0.659, 0.560, 139.57039, 493.677
TENSIONS = (790.0, 910.0, 1000.0)  # MeV per fm: 394 MeV squared, 0.18 GeV^2, 445 MeV squared
PUBLISHED_CHARGE_PART = [("Borsanyi 2015 (lattice)", 1.00, 0.16), ("Gasser, Leutwyler, Rusetsky 2020", 0.58, 0.16),
                         ("Walker-Loud, Carlson, Miller 2012", 1.30, 0.47)]


def held(name, ok):
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


def w(t):
    """Parts of one curl holding t thirds (the page's rule)."""
    return (4 - t) ** 2


def lightest(thirds, curls, most=4):
    best = None
    for lay in itertools.combinations_with_replacement(range(most, -1, -1), curls):
        if sum(lay) == thirds:
            tot = sum(w(t) for t in lay)
            if best is None or tot < best[0]:
                best = (tot, lay)
    return best


def part_1():
    ok = []
    print("PART 1. The ladder and the layouts (exact)")
    ladder = [w(t) for t in range(5)]
    print(f"  thirds on one curl 0, 1, 2, 3, 4 -> parts {ladder}  (bare coil, down, up, electron, neutrino)")
    p, n = w(2) + w(2) + w(1), w(2) + w(1) + w(1)
    print(f"  proton, three rows: {w(2)} + {w(2)} + {w(1)} = {p} parts = {p * U:.3f} MeV before costs")
    print(f"  neutron, three rows: {w(2)} + {w(1)} + {w(1)} = {n} parts = {n * U:.3f} MeV before costs")
    print(f"  one curl for all: proton (4 - 5)^2 = {w(5)}, neutron (4 - 4)^2 = {w(4)}")
    ok.append(held("K1 the ladder and the two sums", ladder == [16, 9, 4, 1, 0] and p == 17 and n == 22))

    print("\n  Lightest layouts on exactly three curls (thirds: parts, layout):")
    got = {}
    for t in (3, 4, 5, 6):
        got[t] = lightest(t, 3)
        print(f"    {t} thirds: {got[t][0]:3d} parts as {got[t][1]}")
    ok.append(held("K2 five thirds sit 2, 2, 1 and four sit 2, 1, 1", got[5] == (17, (2, 2, 1)) and got[4] == (22, (2, 1, 1))))

    print("\n  The same rule with more curls free (empty coils count 16 each):")
    a = w(2) + w(2) + w(1) + 2 * w(0)
    b = 5 * w(1)
    c = w(3) + 2 * w(0)
    d = 3 * w(1)
    e = w(2) + w(0)
    f = 2 * w(1)
    print(f"    five thirds on five curls: 2,2,1,0,0 = {a};  1,1,1,1,1 = {b}")
    print(f"    three thirds on three curls: 3,0,0 = {c};  1,1,1 = {d}   (an electron's thirds beside two coils)")
    print(f"    one step: a curl of two thirds beside an empty coil, 2,0 = {e};  1,1 = {f}")
    print(f"    lightest of five thirds on five curls: {lightest(5, 5)}")
    ok.append(held("K3 with coils free the thirds go on spreading", b < a and d < c and f < e and lightest(5, 5)[1] == (1, 1, 1, 1, 1)))

    born, caught, spread = w(4), w(4) + 2 * w(0), w(2) + w(1) + w(1)
    print(f"\n  A neutron 'born with one curl and four thirds': {born} parts (the neutrino's row);")
    print(f"    with two coils caught {caught}; spread 2, 1, 1 over the three {spread}: down by {caught - spread} parts = {(caught - spread) * U:.2f} MeV")
    ok.append(held("K4 born at 0, 32 with two coils, 22 once spread", (born, caught, spread) == (0, 32, 22)))
    return ok


def part_2():
    ok = []
    print("\nPART 2. The charge's cost in a proton")
    up = 4 * U * (1 + (4 / 9) * S_E + S_E)
    down = 9 * U * (1 + (1 / 9) * S_E + S_E)
    swap = down - up
    lead = MN - MP
    old = 0.6 * AHC / 0.8409
    edge = R_P * math.sqrt(5 / 3)
    ball = 0.6 * AHC / edge
    shell = AHC / (2 * R_P)
    expo = (5 / 32) * AHC * math.sqrt(12) / R_P
    print(f"  down less up, each with its own costs: {swap:.3f} MeV; measured lead {lead:.4f}")
    print(f"  the earlier look's ball (the average radius used as the edge): {old:.3f} -> lead {swap - old:.3f}")
    print(f"  an even ball of the same average radius: edge {edge:.3f} fm, {ball:.3f} MeV -> lead {swap - ball:.3f}")
    print(f"  a shell: {shell:.3f} -> {swap - shell:.3f};  the measured (exponential) shape: {expo:.3f} -> {swap - expo:.3f}")
    ok.append(
        held(
            "K5 the ball at 0.80 and the lead near 1.70",
            abs(edge - 1.085) < 0.002 and abs(ball - 0.80) < 0.005 and abs(swap - ball - 1.70) < 0.01
            and abs(shell - 0.86) < 0.005 and abs(expo - 0.93) < 0.005,
        )
    )

    print("\n  By pairs (a curl for each quark: three charges, each already paying on its own curl)")
    qp, qn = (2 / 3, 2 / 3, -1 / 3), (-1 / 3, -1 / 3, 2 / 3)
    sp = sum(a * b for a, b in itertools.combinations(qp, 2))
    sn = sum(a * b for a, b in itertools.combinations(qn, 2))
    print(f"    sum of charge times charge over the three pairs: proton {sp:+.4f}, neutron {sn:+.4f}")
    # two targets, read plainly (charges at the twists, no magnetic-moment term):
    #   proton  (4/3) b - (1/3) a = R_P^2 ;  neutron (2/3) a - (2/3) b = R2_N   (b: like pair, a: odd one)
    diff = -R2_N * 1.5
    b2 = R_P**2 - diff / 3
    a2 = b2 - diff
    rl, ro = math.sqrt(b2), math.sqrt(a2)
    print(f"    the two radii fix where the twists sit on average: like pair {rl:.3f} fm out, the odd one {ro:.3f} fm")
    needed = swap - lead
    rows = []
    for label, dll in (("like pair opposite each other", 2 * rl), ("like pair a third of the way round", rl * math.sqrt(3))):
        fixed = AHC / (3 * dll)
        spreadv = fixed * math.sqrt(6 / math.pi)
        rows.append((fixed, spreadv))
        print(f"    {label}: {dll:.3f} fm apart -> charge part {fixed:.3f} MeV; spread over versions (bell-shaped) {spreadv:.3f}")
    print(f"    needed for the measured lead: {needed:.3f} MeV, which is a like pair {AHC / (3 * needed):.2f} fm apart")
    for name, v, s in PUBLISHED_CHARGE_PART:
        print(f"    published charge part, {name}: {v:.2f} +- {s:.2f}")
    lo, hi = min(r[0] for r in rows), max(r[1] for r in rows)
    print(f"    so by pairs the lead is {swap - hi:.2f} to {swap - lo:.2f} MeV, against {lead:.3f}")
    ok.append(held("K6 pairs give 0.30 to 0.48 where 1.20 is needed", abs(sp) < 1e-12 and abs(sn + 1 / 3) < 1e-12 and 0.29 < lo and hi < 0.49 and abs(needed - 1.20) < 0.01))
    return ok, swap, ball


def part_3():
    ok = []
    print("\nPART 3. What a coil weighs, asked of pairs of particles made of the same quarks (her test)")
    unit = COIL * U
    print(f"  a coil paying nothing: {unit:.4f} MeV. Difference, in coils, distance from a whole number, the weight a coil")
    print("  would need for the nearest whole number to be right:")
    near = 0
    for name, d, s, note in PAIRS:
        c = d / unit
        off = c - round(c)
        near += abs(off) < 0.1
        print(f"    {name:20s} {d:10.3f} +- {s:<9.2g} {c:8.3f}  {off:+.3f}   {d / round(c):.4f}   {note}")
    for name, d, s, note in COARSE:
        print(f"    {name:20s} {d:10.3f} +- {s:<9.2g} {d / unit:8.3f}  (not counted: {note})")
    n = len(PAIRS)
    print(f"  within a tenth of a whole number: {near} of {n}; chance gives {0.2 * n:.1f}")
    ok.append(held("K7 no more than chance land on whole coils", near <= 0.2 * n + 2))

    try:
        import numpy as np
    except ImportError:
        print("  (numpy not found: the scan of other units is skipped)")
        return ok
    ds = np.array([p[1] for p in PAIRS])
    ws = np.arange(4.0, 12.0005, 0.001)

    def best(dv):
        sc = np.cos(2 * np.pi * dv[None, :] / ws[:, None]).mean(axis=1)
        i = int(sc.argmax())
        return float(ws[i]), float(sc[i]), sc

    wb, sb, sc = best(ds)
    at = lambda x: float(sc[int(round((x - 4.0) / 0.001))])  # noqa: E731
    rng = random.Random(20261229)
    trials, beat = 2000, 0
    tops = []
    for _ in range(trials):
        jit = ds + np.array([rng.uniform(0.0, 12.0) for _ in ds])
        t = best(jit)[1]
        tops.append(t)
        beat += t >= sb
    tops.sort()
    print(f"  score (1 if every difference is a whole number of the unit, about 0 if none): at {unit:.3f} MeV {at(unit):+.3f};")
    print(f"    at 8.05 MeV (a coil at the muon's share) {at(8.05):+.3f}")
    print(f"    best unit between 4 and 12 MeV: {wb:.3f} MeV, score {sb:.3f}")
    print(f"    differences each moved by a random 0 to 12 MeV (seed 20261229, {trials} trials): best score is {tops[trials // 2]:.3f} half the time, {tops[int(0.95 * trials)]:.3f} one time in 20;")
    print(f"    they match or beat the real best {beat} times in {trials}")
    ok.append(held("K8 no unit between 4 and 12 MeV stands out", beat / trials > 0.05))
    return ok


def part_4(swap, ball):
    ok = []
    print("\nPART 4. The pull, the distance a coil takes up, and the swing")
    unit = COIL * U
    base = 2 * 4 * U * (1 + (4 / 9) * S_E + S_E) + 9 * U * (1 + (1 / 9) * S_E + S_E)
    coils = (MP - base - ball) / unit
    print(f"  proton: three quarks with their costs {base:.2f} MeV, the ball {ball:.2f}; the rest is {coils:.1f} coils paying nothing")
    reach = []
    for t in TENSIONS:
        per = unit / t
        tape = coils * per
        reach.append(tape / 4)
        print(f"    pull {t / 1000:.2f} GeV for each fm: one coil takes up {per:.4f} fm; the proton's coils make {tape:.2f} fm of tape;")
        print(f"      a closed ring that long holds nothing farther than {tape / 4:.2f} fm from its middle")
    need = 4 * R_P
    print(f"  measured: the charge sits {R_P} fm out on average. For that the ring must be at least {need:.2f} fm long,")
    print(f"    which is a pull of at most {(MP - base - ball) / need / 1000:.2f} GeV for each fm, or coils {need / coils:.3f} fm each")
    ok.append(held("K9 the tape is short by a factor of three or more", all(R_P / r >= 3 for r in reach) and all(0.0069 <= unit / t <= 0.0089 for t in TENSIONS)))

    print("\n  A steady pull against a swing whose energy goes as one over the size: energy = pull x size + k / size.")
    print("    At the size where it rests the two halves are equal (exact): half of the weight would be swing.")
    print("    For a pull that goes as the volume (the bag) the swing is three quarters.")
    half = (MP - base - ball) / 2 / unit
    print(f"    Half and half would leave {half:.0f} coils, not {coils:.0f}.")

    hw = lambda r, m: r * m / HBARC  # noqa: E731
    vals = (hw(R_P, MP), hw(R_PION, M_PION), hw(R_KAON, M_KAON))
    print(f"\n  weight times width, in units of h-bar c: proton {vals[0]:.3f}, pion {vals[1]:.3f}, kaon {vals[2]:.3f}")
    ok.append(held("K10 weight times width differs more than fivefold", max(vals) / min(vals) > 5 and abs(vals[0] - 4.0) < 0.01))

    foldy = 1.5 * MU_N * (HBARC / MN) ** 2
    print(f"\n  Foldy's term, from the neutron's magnetic moment alone: {foldy:.4f} fm^2; measured spread {R2_N}; what is left {R2_N - foldy:+.4f}")
    ok.append(held("K11 the magnetic moment's term is -0.127, more than the whole", abs(foldy + 0.1266) < 0.0006 and foldy < R2_N))
    return ok


def part_5():
    ok = []
    print("\nPART 5. The muon as the test case, coils paying nothing")
    unit = COIL * U
    lays = [
        ("3 on one curl (an electron's)", ME),
        ("2 and 1, no color cost", 4 * U * (1 + (4 / 9) * S_E) + 9 * U * (1 + (1 / 9) * S_E)),
        ("2 and 1, with the color cost", 4 * U * (1 + (4 / 9) * S_E + S_E) + 9 * U * (1 + (1 / 9) * S_E + S_E)),
        ("1, 1, 1, no color cost", 3 * 9 * U * (1 + (1 / 9) * S_E)),
        ("1, 1, 1, with the color cost", 3 * 9 * U * (1 + (1 / 9) * S_E + S_E)),
    ]
    near = 0
    for name, base in lays:
        c = (MMU - base) / unit
        near += abs(c - round(c)) < 0.1
        print(f"    {name:32s} base {base:6.3f} MeV -> {c:6.2f} coils")
    ok.append(held("K12 no layout of the muon's thirds gives a whole number of coils", near == 0))
    return ok


def part_6():
    """Added after run 1, for her question about the shape of the rule. No expectation was written."""
    print("\nPART 6. The shape of 'twist by curl gives weight' (added after run 1; no expectation written)")
    print("  The rule is a surface over the flat sheet of (curls, thirds): zero along the line thirds = 4 x curls,")
    print("  rising as the square of the distance from that line. Whole curls and whole thirds are points on it;")
    print("  with one curl there are five: 16, 9, 4, 1, 0. The one choice in it is the square.")
    print("  Other powers of the leftover, same unit (the electron is 1 at every power):")
    for p in (1, 2, 3):
        up0, down0 = 2**p, 3**p
        up = up0 * (1 + (4 / 9) * S_E + S_E)
        down = down0 * (1 + (1 / 9) * S_E + S_E)
        print(f"    power {p}: up {up0}, down {down0}, bare coil {4**p} parts; up over down {up0 / down0:.3f}, with the costs {up / down:.3f}")
    print("  measured up over down: about 0.47 (0.46 to 0.50 in published averages; from memory, to verify)")
    return []


def _partitions(n, most):
    if n == 0:
        yield ()
        return
    for k in range(min(n, most), 0, -1):
        for rest in _partitions(n - k, k):
            yield (k,) + rest


def part_7(ball):
    """Added after the fresh reader's audit of 29 December (docs/handoffs/AUDIT_2026-12-29.md). No expectations."""
    print("\nPART 7. Added after the audit of the day; no expectation written")
    unit = COIL * U

    print("  7a. Her muon of 28 December is a six-cornered ring with seven thirds (four of them 'the neutrino's'),")
    print("      not an electron's three. Every way of laying 7, and 6, thirds on curls of at most four, coils paying")
    print("      nothing: parts, then coils with no cost on the base, then with one whole charge's share on it.")
    for total in (7, 6):
        lays = list(_partitions(total, 4))
        near = [0, 0]
        for lay in lays:
            parts = sum(w(t) for t in lay)
            c0 = (MMU - parts * U) / unit
            c1 = (MMU - parts * U * (1 + S_E)) / unit
            near[0] += abs(c0 - round(c0)) < 0.1
            near[1] += abs(c1 - round(c1)) < 0.1
            print(f"      {total} thirds as {str(lay):24s} {parts:3d} parts -> {c0:6.2f}  {c1:6.2f}")
        print(f"      within a tenth of a whole number: {near[0]} and {near[1]} of {len(lays)}; chance gives {0.2 * len(lays):.1f}")

    print("\n  7b. The tape again. K9 took the published pull as the pull of ONE strand of her ring. A closed ring has")
    print("      two strands between any two points on it; if the two share the published pull, each coil is twice as long:")
    base = 2 * 4 * U * (1 + (4 / 9) * S_E + S_E) + 9 * U * (1 + (1 / 9) * S_E + S_E)
    coils = (MP - base - ball) / unit
    for t in TENSIONS:
        one, two = coils * unit / t / 4, coils * unit / (t / 2) / 4
        print(f"      pull {t / 1000:.2f}: reach {one:.2f} fm with one strand (short {R_P / one:.1f} times), {two:.2f} fm with two (short {R_P / two:.1f} times)")

    try:
        import numpy as np
    except ImportError:
        return
    print("\n  7c. The unit scan again. The eleven are not eleven independent numbers (two D pairs and two K* pairs are")
    print("      near-copies), and two are leptons, not quarks. Best score, and how often shuffled numbers match it:")
    ws = np.arange(4.0, 12.0005, 0.001)

    def best(dv):
        sc = np.cos(2 * np.pi * dv[None, :] / ws[:, None]).mean(axis=1)
        return float(ws[int(sc.argmax())]), float(sc.max())

    def most_near(dv):
        off = np.abs(dv[None, :] / ws[:, None] - np.round(dv[None, :] / ws[:, None]))
        cnt = (off < 0.1).sum(axis=1)
        return float(ws[int(cnt.argmax())]), int(cnt.max())

    names = [p[0] for p in PAIRS]
    sets = {
        "all eleven": names,
        "nine (one of each near-copy dropped)": [n for n in names if n not in ("D*+ - D+", "K*0 - K0")],
        "seven (quarks only, no near-copies)": [n for n in names if n not in ("D*+ - D+", "K*0 - K0", "muon - electron", "tau - muon")],
    }
    for label, keep in sets.items():
        ds = np.array([p[1] for p in PAIRS if p[0] in keep])
        wb, sb = best(ds)
        wn, cn = most_near(ds)
        rng = random.Random(20261229)
        trials, beat, beat_n = 2000, 0, 0
        for _ in range(trials):
            jit = ds + np.array([rng.uniform(0.0, 12.0) for _ in ds])
            beat += best(jit)[1] >= sb
            beat_n += most_near(jit)[1] >= cn
        print(f"      {label}: best unit {wb:.3f} MeV, score {sb:.3f}, matched {beat} times in {trials};")
        print(f"        the most any one unit puts within a tenth: {cn} of {len(ds)} (at {wn:.3f} MeV), matched {beat_n} times in {trials}")


def main():
    ok = part_1()
    k2, swap, ball = part_2()
    ok += k2
    ok += part_3()
    ok += part_4(swap, ball)
    ok += part_5()
    part_6()
    part_7(ball)
    print(f"\n{sum(ok)} of {len(ok)} expectations held.")
    print("What this does not show: that any ring is a particle; what a coil weighs (it shows only that same-quark")
    print("differences are not whole coils at any one weight); anything about a strange quark, a meson or the delta in")
    print("her picture, which she has not defined (those rows are our extension of her rule); where the twists sit.")
    print("Part 4 reads 'the charge sits on the ring and the weight is spread along it', which is ours.")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
