"""The spin line and the two motions: a sandbox look (29 December 2026, UTC; ours; nothing registered).

WHY. Her words of the afternoon (notebook, 29 December, "the afternoon"): asked whether the loop's vibration
and the diagonals' swing are one motion or two, "a second one, it is gravity, when the diagonals swing, that
essentially reduces the size of their cube a small amount. then it smooths over versions, stretches others,
creates waves when a particle doesn't just vibrate but moves through space". Her chat session's reads of the
same afternoon (its own, "not mine yet" in her message): gravity is about 10^39 times too weak to hold a
proton; the whole loop's swing is 0.21 fm for a proton and its stretches swing about 1.3 fm wide; the next
line to build is spin alignment, with two targets from one rule (the 294 MeV between the delta and the
nucleon, and the neutron's charge spread, -0.1155 fm^2); and N. Isgur (arXiv:hep-ph/9812243) argues the
Foldy term is cancelled in a quark model.

WHAT THIS DOES. Arithmetic on measured numbers, and one check of our own algebra. No ring of hers is read.

  A  Gravity in a proton, three ways (measured constants).
  B  The two scales: weight times width for the whole proton and for shares of its weight; the published
     width of a point charge's trembling motion.
  C  Where the two measured radii put the charges, read plainly (which is the reading Isgur's paper supports
     for a picture of three quarks).
  D  The published kind of spin rule at first order: three alike quarks held by springs, a spin force that
     acts when two quarks touch, costs for an aligned pair and pays for an opposite pair. OURS, worked today:
         neutron's spread / proton's scalar spread  =  - gap / (4 x spacing)
     where gap is delta less nucleon and spacing is one step of the springs' ladder. The papers that first
     did this (Carlitz, Ellis and Savit 1976; Isgur, Karl and Koniuk 1978; Isgur, Karl and Sprung 1981, as
     cited by Isgur 1999) are journal-only and were NOT read: the relation is to be checked against them.
     The two averages the algebra rests on are checked here by drawing random positions.

CHECKS WRITTEN BEFORE THE FIRST RUN (arithmetic already done by hand, so these check the arithmetic and are
not predictions):
  P1  Gravity between two protons is weaker than their electric push by 10^36 and weaker than the scale of
      the strong force (hbar c) by 10^38; its share of a proton's weight is 1 to 2 parts in 10^39.
  P2  The two averages agree with the algebra within three standard errors: +1.5/(1+s^2) for the like pair
      and -0.75/(1+s^2) for each unlike pair, so the relation's number is 0.25/(1+s^2), s the force's range
      over the springs' width.
  P3  The spacing the relation needs for the measured spread is 400 to 500 MeV with no trembling smear in
      the proton's radius, and under 300 MeV with the 0.27 fm^2 smear that Isgur's note 15 gives.
  P4  The share of the proton's weight whose width (hbar c over the share) equals the measured radius is a
      quarter to within one part in a hundred (the record's "4.0", K10 of curl_each_look).

Usage: python sandbox/spin_line_look.py
"""
import math
import sys

import numpy as np

import curl_each_look as K

G_NEWTON = 6.67430e-11  # m^3 kg^-1 s^-2, CODATA 2018 (from memory; to verify)
M_P_KG = 1.67262192369e-27  # kg, CODATA 2018 (from memory; to verify)
C_LIGHT = 299792458.0  # m/s, exact
MEV_J = 1.602176634e-13  # J, exact
FM = 1.0e-15  # m

# Particle Data Group, public service, 2026 edition, read 29 December 2026 (identifiers B033M, B033, B061M,
# B061, B062M, B063M). Breit-Wigner masses; the pole's real part in the comment.
M_DELTA = 1232.0  # +-2; pole 1210
M_N1440 = 1440.0  # +-30; pole 1370
M_N1520 = 1515.0  # +-5
M_N1535 = 1530.0  # +-15
M_DELTA_POLE = 1210.0
M_N1440_POLE = 1370.0

SMEAR_ISGUR = 0.27  # fm^2, Isgur 1999, note 15: what the quarks' trembling adds to the proton's radius squared
R_P_ERR = 0.0006
R2_N_ERR = 0.0017

OUT = []


def say(text=""):
    OUT.append(text)
    print(text)


def part_a():
    say("A. Gravity in a proton (measured constants)")
    hbarc_si = K.HBARC * MEV_J * FM
    alpha_g = G_NEWTON * M_P_KG ** 2 / hbarc_si
    share = G_NEWTON * M_P_KG / (K.R_P * FM * C_LIGHT ** 2)
    say("   pull between two protons over the strong force's scale (G m^2 / hbar c): %.3e  (1 in %.2e)"
        % (alpha_g, 1 / alpha_g))
    say("   the same over their electric push (divide by 1/137):                     %.3e  (1 in %.2e)"
        % (alpha_g / K.ALPHA, K.ALPHA / alpha_g))
    say("   a proton's own gravity as a share of its weight, G m / (r c^2), r = %.4f fm: %.3e"
        % (K.R_P, share))
    say("   the same number is how much a clock at a proton's edge runs slow, and how much a ruler there")
    say("   differs from flat, in Einstein's account: about %.1f parts in 10^39." % (share * 1e39))
    return alpha_g, share


def part_b():
    say()
    say("B. Two scales (weight times width = hbar c, the page's rule, ours there)")
    nucleon = K.MP
    whole = K.HBARC / nucleon
    say("   whole proton: hbar c / %.3f MeV = %.4f fm   (her chat session's 0.21)" % (nucleon, whole))
    say("   measured radius over that width: %.4f   (the record's 4.0)" % (K.R_P / whole))
    say("   width of an equal share of the weight, hbar c / (M / n):")
    for n in (2, 3, 4, 5, 6):
        say("      n = %d: %.4f fm%s" % (n, n * whole, "   <- the chat session's 'about 1.3' (half the weight over"
                                          " three stretches)" if n == 6 else ""))
    say("   measured radius %.4f +- %.4f fm; n that would give it exactly: %.4f" % (K.R_P, R_P_ERR, K.R_P / whole))
    say("   published width of a point charge's trembling motion (Bjorken and Drell, as cited by Isgur):")
    say("      mean square smear = (3/4) x (hbar c / weight)^2")
    for label, w in (("a third of the proton", nucleon / 3), ("330 MeV (Isgur's quark)", 330.0),
                     ("the whole proton as one point", nucleon)):
        say("      %-30s %.4f fm^2" % (label + ":", 0.75 * (K.HBARC / w) ** 2))
    say("   Isgur's note 15 gives about %.2f fm^2 for the proton, of a measured %.4f fm^2." % (SMEAR_ISGUR, K.R_P ** 2))
    return K.R_P / whole


def part_c():
    say()
    say("C. Where the two measured radii put the charges, read plainly")
    rp2 = K.R_P ** 2
    rn2 = K.R2_N
    e_rp2 = 2 * K.R_P * R_P_ERR
    like2 = rp2 + rn2 / 2
    odd2 = rp2 + 2 * rn2
    e_like2 = math.hypot(e_rp2, R2_N_ERR / 2)
    e_odd2 = math.hypot(e_rp2, 2 * R2_N_ERR)
    say("   proton's radius squared %.4f fm^2; neutron's spread %.4f +- %.4f fm^2; their ratio (a) = %.4f"
        % (rp2, rn2, R2_N_ERR, rn2 / rp2))
    say("   each of the like pair: mean square distance %.4f +- %.4f fm^2  (%.4f +- %.4f fm)"
        % (like2, e_like2, math.sqrt(like2), e_like2 / (2 * math.sqrt(like2))))
    say("   the odd one:           mean square distance %.4f +- %.4f fm^2  (%.4f +- %.4f fm)"
        % (odd2, e_odd2, math.sqrt(odd2), e_odd2 / (2 * math.sqrt(odd2))))
    say("   the odd one sits at %.3f of the like pair's distance" % math.sqrt(odd2 / like2))
    say("   like less odd, mean square: %.4f +- %.4f fm^2 (= -3/2 of the spread; an equal smear on every"
        % (-1.5 * rn2, 1.5 * R2_N_ERR))
    say("   quark drops out of this difference, and moves both distances)")
    with_smear_like = like2 - SMEAR_ISGUR
    with_smear_odd = odd2 - SMEAR_ISGUR
    say("   with Isgur's %.2f fm^2 smear on each quark taken off: like %.3f fm, odd %.3f fm, ratio %.3f"
        % (SMEAR_ISGUR, math.sqrt(with_smear_like), math.sqrt(with_smear_odd),
           math.sqrt(with_smear_odd / with_smear_like)))
    return math.sqrt(odd2 / like2)


def part_d(seed=20261229, n=4_000_000, s=0.5, batches=20):
    say()
    say("D. The published kind of spin rule at first order (ours, worked today; to check against the papers)")
    rng = np.random.default_rng(seed)
    norm = (2 * math.pi * s * s) ** -1.5
    rows = []
    worst_identity = 0.0
    per = n // batches
    for _ in range(batches):
        rho = rng.normal(0.0, math.sqrt(0.5), size=(per, 3))
        lam = rng.normal(0.0, math.sqrt(0.5), size=(per, 3))
        r1 = rho / math.sqrt(2) + lam / math.sqrt(6)
        r2 = -rho / math.sqrt(2) + lam / math.sqrt(6)
        r3 = -2 * lam / math.sqrt(6)
        o = (lam ** 2).sum(1) - (rho ** 2).sum(1)
        neutron = -((r1 ** 2).sum(1) + (r2 ** 2).sum(1)) / 3 + 2 * (r3 ** 2).sum(1) / 3
        worst_identity = max(worst_identity, float(np.abs(neutron - o / 3).max()))
        vals = []
        for a, b in ((r1, r2), (r1, r3), (r2, r3)):
            d2 = ((a - b) ** 2).sum(1)
            g = norm * np.exp(-d2 / (2 * s * s))
            vals.append((float(g.mean()), float((o * g).mean() - o.mean() * g.mean())))
        rows.append(vals)
    arr = np.array(rows)  # batches x pairs x (mean g, cov)
    ratio = arr[:, :, 1] / arr[:, :, 0]
    mean = ratio.mean(0)
    err = ratio.std(0, ddof=1) / math.sqrt(batches)
    expect = (1.5 / (1 + s * s), -0.75 / (1 + s * s), -0.75 / (1 + s * s))
    say("   three alike quarks on springs, widths in units of the springs' width; the spin force a bump of")
    say("   range s = %.2f; %d random positions in %d batches; seed %d" % (s, per * batches, batches, seed))
    say("   the neutron's charge-weighted spread equals (lambda^2 - rho^2)/3 at every draw: largest miss %.1e"
        % worst_identity)
    names = ("like pair", "odd with like 1", "odd with like 2")
    ok = True
    for name, m, e, x in zip(names, mean, err, expect):
        inside = abs(m - x) <= 3 * e
        ok = ok and inside
        say("   how the force between the %-16s moves (lambda^2 - rho^2): %+.4f +- %.4f; algebra %+.4f  %s"
            % (name + ":", m, e, x, "agrees" if inside else "DISAGREES"))
    number = (2.0 / 9.0) * (0.25 * mean[0] - 0.5 * (mean[1] + mean[2])) * (1 + s * s)
    number_err = (2.0 / 9.0) * math.sqrt((0.25 * err[0]) ** 2 + (0.5 * err[1]) ** 2 + (0.5 * err[2]) ** 2) * (1 + s * s)
    say("   the relation's number, times (1 + s^2): %.4f +- %.4f; algebra 0.2500" % (number, number_err))
    say("   so: neutron's spread = - (gap / (4 x spacing)) x proton's scalar spread / (1 + s^2);")
    say("   a spin force with a range gives less than one that acts only on touching (s = 0).")

    nucleon = (K.MP + K.MN) / 2
    a_meas = K.R2_N / K.R_P ** 2
    gap = M_DELTA - nucleon
    gap_pole = M_DELTA_POLE - nucleon
    say()
    say("   gap: delta less nucleon = %.1f MeV (Breit-Wigner mass 1232 +- 2); %.1f by the pole's real part"
        % (gap, gap_pole))
    need = gap / (4 * abs(a_meas))
    scalar = K.R_P ** 2 - SMEAR_ISGUR
    need_smear = gap * scalar / (4 * abs(K.R2_N))
    say("   spacing the relation needs for the measured spread %.4f fm^2:" % K.R2_N)
    say("      no smear in the proton's radius (scalar spread %.4f fm^2): %.0f MeV" % (K.R_P ** 2, need))
    say("      with Isgur's smear taken off   (scalar spread %.4f fm^2): %.0f MeV" % (scalar, need_smear))
    say("   what the measured excited nucleons give for one step, by six readings (Particle Data Group 2026):")
    readings = (
        ("N(1520) less nucleon", M_N1520 - nucleon),
        ("N(1535) less nucleon", M_N1535 - nucleon),
        ("N(1440) less nucleon, as one step", M_N1440 - nucleon),
        ("N(1440) pole less nucleon, as one step", M_N1440_POLE - nucleon),
        ("N(1520) less the spin-weighted mean of nucleon and delta", M_N1520 - (2 * nucleon + 4 * M_DELTA) / 6),
        ("N(1440) less nucleon, as two steps", (M_N1440 - nucleon) / 2),
    )
    say("      %-58s %8s %12s %12s" % ("reading", "spacing", "no smear", "with smear"))
    for label, w in readings:
        say("      %-58s %8.0f %12.4f %12.4f"
            % (label, w, -gap / (4 * w) * K.R_P ** 2, -gap / (4 * w) * scalar))
    say("      measured: %.4f +- %.4f fm^2" % (K.R2_N, R2_N_ERR))
    return ok, need, need_smear


def main():
    alpha_g, share = part_a()
    n_exact = part_b()
    part_c()
    ok, need, need_smear = part_d()
    say()
    say("CHECKS")
    p1 = 1e-37 < alpha_g / K.ALPHA < 1e-35 and 1e-39 < alpha_g < 1e-38 and 1e-39 <= share <= 2e-39
    p3 = 400 <= need <= 500 and need_smear < 300
    p4 = abs(n_exact - 4) <= 0.04
    for name, held in (("P1 gravity's three figures", p1), ("P2 the two averages", ok),
                       ("P3 the spacing needed", p3), ("P4 a quarter of the weight", p4)):
        say("   %-28s %s" % (name, "held" if held else "FAILED as written"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
