"""A look, 24 December 2026: the math for the field and the wave, in her objects. Algebra checked by number.

Hers (24 December, notebook first): what stands round a mass is a FIELD ("it squeezes there and stretches
outward in all directions"); a WAVE is the change that travels when the mass changes ("a different
stretching, traveling at light speed"); and her request, "can you use this information to define the math
for the cohesive story that fits?". Hers of 23 December: "The carrier is the face diagonals' own lengths, six
at a point"; a link near a mass is longer AND slower to cross ("both"); a change "travels at the speed of
light"; a still mass loses nothing.

What is proposed (ours; the rule is Einstein's for weak gravity, published 1916 and 1918, written in her
objects; nothing here derives it from her collapse):
  * At a point, ten numbers. Six are the shares by which the six face diagonals through it are longer
    (s_a = half of h_ij n_i n_j for the diagonal's direction n). One is the share by which every clock
    there is slow (half of h_00). Three say how much quicker a link is to cross one way than the other
    (h_0i), which a moving mass makes.
  * Each of the ten obeys the same wave rule at light's speed and is fed by its own source: the amount of
    energy feeds the clock and the all-directions stretch, a flow of energy feeds the one-way numbers,
    pushes and pulls inside matter feed the lengths. (Units with G = c = 1.)
  * The source's energy and momentum are neither made nor lost. For a traveling wave of wave vector k and
    beat w that fixes four of the ten from the other six:  w A_0j + k_i A_ij = 0  for the trace-turned
    numbers A (the published "Lorenz condition", which holds exactly when the source conserves).
  * What anything that floats freely can read of a passing wave is the tidal table
        R_ij = 1/2 ( w^2 h_ij + k_i k_j h_00 + w k_i h_0j + w k_j h_0i ).

NOTE, 24 December, after the blind outside review (docs/handoffs/REVIEW_RESPONSE_2026-12-24.md), two
lines of this header are wrong as written and are left as they were run: (1) her "both" answered which
of two causes makes a link longer, not "longer AND slower to cross"; her answer to that was "yes if
this matches observations". (2) The Lorenz condition does not hold "exactly when the source conserves":
a source that conserves makes the condition's miss a free wave, which stays zero only if it starts zero.
And the sources' shares, on one scale: clock (E + p)/4, a length (E - p)/4 + T_nn/2, one-way T_0n.

EXPECTATIONS (written before computing):
  G1. Which of her link sets can hold a stretch in every form. The number of independent stretches a set of
      directions can read (rank of the table from the six h_ij to the stretches): cube edges 3, face
      diagonals 6, body diagonals 4, box diagonals 6. The face diagonals are the only set with exactly six
      directions and rank six: one tensor, nothing over.
  G2. Six face-diagonal stretches give back the stretch table exactly: 1,000 random tables to 1e-12, and by
      the hand formulas  h_xy = s(110) - s(1-10),  h_xx = [s(110)+s(1-10)] + [s(101)+s(10-1)] - [s(011)+s(01-1)].
  G3. The six split into one and five: their sum is the trace of the table (to 1e-12); an
      all-directions-alike stretch of share u makes all six equal u; a stretch-one-way-squeeze-the-other
      table makes them sum to nothing.
  W1. Of the numbers that travel, only two patterns can be read. For 1,000 random directions of travel and
      random sources that conserve: the tidal table equals w^2/2 times the part of the six space numbers
      that is across the direction of travel and has no trace (to 1e-10); its trace is nothing and it has
      nothing along the direction of travel (to 1e-10). So no all-directions wave is readable, though all
      ten numbers travel.
  W2. A round mass that only swells or shrinks gives nothing readable: source table a multiple of the unit
      table: tidal table nothing (to 1e-12).
  W3. If energy could appear from nothing (the four numbers NOT fixed by conservation; here set to nothing),
      the same round swelling gives a readable all-directions wave: the across part of the tidal table is
      -w^2 a / 4 times the unit table (to 1e-12).
  W4. The tidal table does not change when the ten numbers are changed by a mere relabeling of points and
      ticks (to 1e-10): a check that the table is the right one.
  P1. If only an all-directions number traveled, by the plain wave rule, fed by the amount of mass (the toy's
      plain rule as it is): for two equal masses in a round orbit the all-directions wave would be
      sin^2(i) / (1 + cos^2(i)) times the stretch-and-squeeze wave of Einstein's rule in size, i the tilt of
      the orbit to the line of sight: nothing face-on, a third at 45 degrees, equal edge-on. By hand; the
      number check is of the algebra only (to 1e-9).

What this cannot show. Nothing here is a rule on the web: these are the numbers a rule must carry and the
relations it must keep. No lattice rule is known to us that carries all ten at one speed in every direction
on her diagonals (the squeeze candidate of 23 December carries five of the six space numbers and is
unaudited). Weak gravity only. Nothing here says why a collapse would feed the numbers this way.

OUTCOME (under a second; out/field_and_wave_math_look_2026-12-24.txt). All eight HELD (corrected after the audit: this said nine).
  G1: ranks 3, 6, 4, 6. G2: to 9e-16, and by the hand formulas. G3: to 2e-15; the plus pattern along z reads
  0, 0, +1/4, +1/4, -1/4, -1/4 on the six diagonals and the cross pattern +1/2, -1/2, 0, 0, 0, 0.
  W1: to 8e-16 (trace 9e-16, along the travel 8e-16). W2: 2e-16. W3: to 6e-17. W4: 5e-15.
  P1: 0, 1/7, 1/3, 3/5, 1 at tilts of 0, 30, 45, 60, 90 degrees, as by hand.
  What was at risk: only our algebra. Every relation checked is a published one of Einstein's weak-gravity
  rule (or, G1 to G3, plain geometry); none is a finding. Reported, not predicted: of the six space numbers'
  squared size, 0.355 on average is readable.

RUN 2 (mode 'run2'), the same day, after her "I agree w 10 number math" (notebook first). WITHDRAWN.md,
section 5, sets aside "one number on each point" as gravity's carrier, so the clock's number must not need a
home at a point. EXPECTATION written before computing:
  L1. The ten numbers can all be read from the links through a point, with nothing kept at the point itself.
      Each of the six face diagonals has a length share and two crossing-time shares, one each way: 18 link
      numbers. By the published rule a link along n is crossed in a time longer by
          (its length share)  +  (half of h_00)  +/-  (h_0i n_i).
      So: the mean of a link's two crossing times, less its length share, is the clock's share, the SAME on
      all six links; half the difference of its two crossing times is the one-way part along it; and the
      three one-way numbers come back from the six such differences. For 1,000 random sets of ten: all ten
      back to 1e-12, and the six copies of the clock's share agree to 1e-12.
  What this cannot show: that a rule on the web keeps the six copies equal. If they differed, the links
  would carry more than the ten (18 in all), and the extra would have no published meaning.

OUTCOME, run 2 (under a second; out/field_and_wave_math_look_2026-12-24_run2.txt):
  L1 HELD: the ten come back from the 18 link numbers to 1.3e-15, and the six copies of the clock's share
  agree to 5.6e-16. Plain algebra; only our bookkeeping was at risk.

NOTES AFTER THE DAY'S AUDIT BY A FRESH READER (24 December 2026; nothing rerun):
  G1 to G3 and L1 are identities that could not have failed; they are not tests passed.
  L1 builds the 18 link numbers from the ten and inverts them. It shows the ten CAN be written on the
  links; it shows nothing about WITHDRAWN.md, section 5 ("do not propose a point field"): the clock's
  share is still one number for a place, written six times.
  W1 and W3 have no source in them: they keep or break the side condition on a free wave. That the
  condition goes with a source that conserves energy and momentum is published (to verify), not run.
  P1's ratio takes the plain rule's number to be Newton's standing level arriving late by the travel
  time, with length share u, compared with the plus wave's length share.

NOTE AFTER AN OUTSIDE REVIEWER'S CHECK OF THAT AUDIT (24 December 2026; nothing rerun here):
  Run 2's "what this cannot show: that a rule on the web keeps the six copies equal" asked for the wrong
  thing. A link has two ends; six copies kept exactly equal at every point make the clock the same
  everywhere, and nothing falls. See shared_link_look.py: a link's numbers at its middle, the copies
  differing by the slope times half a link.
"""
import sys
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent / "out" / "field_and_wave_math_look_2026-12-24"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


SETS = {
    "cube edges": [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
    "face diagonals": [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)],
    "body diagonals": [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)],
    "box diagonals": [(a * x, b * y, c * z) for (x, y, z) in [(1, 1, 2), (1, 2, 1), (2, 1, 1)]
                      for a in (1,) for b in (1, -1) for c in (1, -1)],
}
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def table(dirs):
    """rows: directions; columns: h_xx h_yy h_zz h_xy h_xz h_yz; entry: the stretch s = 1/2 h_ij n_i n_j."""
    M = np.zeros((len(dirs), 6))
    for r, v in enumerate(dirs):
        n = unit(v)
        for c, (i, j) in enumerate(PAIRS):
            M[r, c] = 0.5 * n[i] * n[j] * (1 if i == j else 2)
    return M


def sym(v6):
    h = np.zeros((3, 3))
    for c, (i, j) in enumerate(PAIRS):
        h[i, j] = h[j, i] = v6[c]
    return h


def tt(A, n):
    """the part of a 3x3 table across n with no trace."""
    P = np.eye(3) - np.outer(n, n)
    B = P @ A @ P
    return B - 0.5 * P * np.trace(B)


def tidal(h00, h0, hij, k, w):
    return 0.5 * (w * w * hij + np.outer(k, k) * h00 + w * (np.outer(k, h0) + np.outer(h0, k)))


def metric_from_trace_turned(A00, A0, Aij):
    tr = -A00 + np.trace(Aij)
    return A00 + 0.5 * tr, A0.copy(), Aij - 0.5 * np.eye(3) * tr


def main():
    rng = np.random.default_rng(24)
    say("A look, 24 December 2026: the math for the field and the wave, in her objects")
    say()

    # ---- G1
    want = {"cube edges": 3, "face diagonals": 6, "body diagonals": 4, "box diagonals": 6}
    ok = True
    say("G1. Independent stretches each set of directions can read")
    for name, dirs in SETS.items():
        r = int(np.linalg.matrix_rank(table(dirs), tol=1e-10))
        say("    %-15s %2d directions, rank %d (expected %d)" % (name, len(dirs), r, want[name]))
        ok &= r == want[name]
    say("G1 %s" % ("HELD" if ok else "FAILED"))
    say()

    # ---- G2
    F = table(SETS["face diagonals"])
    Finv = np.linalg.inv(F)
    worst = worst_hand = 0.0
    for _ in range(1000):
        v = rng.normal(size=6)
        s = F @ v
        worst = max(worst, np.abs(Finv @ s - v).max())
        hxy = s[0] - s[1]
        hxx = (s[0] + s[1]) + (s[2] + s[3]) - (s[4] + s[5])
        worst_hand = max(worst_hand, abs(hxy - v[3]), abs(hxx - v[0]))
    say("G2. Six face-diagonal stretches back to the table: within %.1e; by the hand formulas: within %.1e"
        % (worst, worst_hand))
    say("    (the table's condition number %.2f)" % np.linalg.cond(F))
    ok2 = worst < 1e-12 and worst_hand < 1e-12
    say("G2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- G3
    w1 = 0.0
    for _ in range(1000):
        v = rng.normal(size=6)
        w1 = max(w1, abs((F @ v).sum() - (v[0] + v[1] + v[2])))
    u = 0.37
    s_swell = F @ np.array([2 * u, 2 * u, 2 * u, 0, 0, 0])
    plus = F @ np.array([1.0, -1.0, 0, 0, 0, 0])
    cross = F @ np.array([0, 0, 0, 1.0, 0, 0])
    say("G3. Sum of the six against the trace: within %.1e" % w1)
    say("    an all-directions stretch of share %.2f: the six stretches %s" % (u, " ".join("%.4f" % x for x in s_swell)))
    say("    a wave along z, plus pattern (h_xx = 1, h_yy = -1): %s, sum %.1e" % (" ".join("%+.3f" % x for x in plus), plus.sum()))
    say("    a wave along z, cross pattern (h_xy = 1):          %s, sum %.1e" % (" ".join("%+.3f" % x for x in cross), cross.sum()))
    ok3 = w1 < 1e-12 and np.abs(s_swell - u).max() < 1e-12 and abs(plus.sum()) < 1e-12 and abs(cross.sum()) < 1e-12
    say("G3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- W1, W4
    worst_eq = worst_tr = worst_long = worst_gauge = 0.0
    readable_share = []
    for _ in range(1000):
        n = unit(rng.normal(size=3))
        w = float(rng.uniform(0.2, 3.0))
        k = w * n
        Aij = sym(rng.normal(size=6))
        A0 = -(k @ Aij) / w                       # conservation: w A_0j + k_i A_ij = 0
        A00 = -(k @ A0) / w
        h00, h0, hij = metric_from_trace_turned(A00, A0, Aij)
        R = tidal(h00, h0, hij, k, w)
        target = 0.5 * w * w * tt(Aij, n)
        scale = 0.5 * w * w * np.abs(Aij).max()
        worst_eq = max(worst_eq, np.abs(R - target).max() / scale)
        worst_tr = max(worst_tr, abs(np.trace(R)) / scale)
        worst_long = max(worst_long, np.abs(R @ n).max() / scale)
        readable_share.append((tt(Aij, n) ** 2).sum() / (Aij ** 2).sum())
        xi0, xi = rng.normal(), rng.normal(size=3)   # a relabeling: h_mu_nu -> h_mu_nu + k_mu xi_nu + k_nu xi_mu
        g00 = h00 + 2 * (-w) * xi0
        g0 = h0 + (-w) * xi + k * xi0
        gij = hij + np.outer(k, xi) + np.outer(xi, k)
        worst_gauge = max(worst_gauge, np.abs(tidal(g00, g0, gij, k, w) - R).max() / scale)
    say("W1. 1,000 random waves from sources that conserve: tidal table against w^2/2 times the across, traceless")
    say("    part of the six space numbers: within %.1e; its trace: %.1e; its part along the travel: %.1e"
        % (worst_eq, worst_tr, worst_long))
    say("    share of the six space numbers' squared size that is readable: mean %.3f (2 patterns of 6)"
        % float(np.mean(readable_share)))
    ok_w1 = max(worst_eq, worst_tr, worst_long) < 1e-10
    say("W1 %s" % ("HELD" if ok_w1 else "FAILED"))
    say()

    # ---- W2, W3
    n = unit([0.3, -0.5, 0.8])
    w, a = 1.7, 0.9
    k = w * n
    Aij = a * np.eye(3)
    A0 = -(k @ Aij) / w
    A00 = -(k @ A0) / w
    R2 = tidal(*metric_from_trace_turned(A00, A0, Aij), k, w)
    say("W2. A round swelling, source conserving: largest entry of the tidal table %.1e" % np.abs(R2).max())
    ok_w2 = np.abs(R2).max() < 1e-12
    say("W2 %s" % ("HELD" if ok_w2 else "FAILED"))
    R3 = tidal(*metric_from_trace_turned(0.0, np.zeros(3), Aij), k, w)
    P = np.eye(3) - np.outer(n, n)
    across = P @ R3 @ P
    want3 = -(w * w * a / 4) * P
    say("W3. The same with energy NOT conserved: across part of the tidal table against -w^2 a/4 times the unit")
    say("    table across: within %.1e; its size %.4f (an all-directions wave that could be read)"
        % (np.abs(across - want3).max(), w * w * a / 4))
    ok_w3 = np.abs(across - want3).max() < 1e-12
    say("W3 %s" % ("HELD" if ok_w3 else "FAILED"))
    say("W4. The tidal table under a relabeling of points and ticks: moved by at most %.1e" % worst_gauge)
    ok_w4 = worst_gauge < 1e-10
    say("W4 %s" % ("HELD" if ok_w4 else "FAILED"))
    say()

    # ---- P1
    say("P1. If only an all-directions number traveled (the plain rule): two equal masses in a round orbit")
    ok_p = True
    for deg in (0, 30, 45, 60, 90):
        i = np.radians(deg)
        nn = np.array([np.sin(i), 0.0, np.cos(i)])
        best_b = best_t = 0.0
        for ph in np.linspace(0, 2 * np.pi, 720, endpoint=False):
            Qdd = -2.0 * np.array([[np.cos(ph), np.sin(ph), 0], [np.sin(ph), -np.cos(ph), 0], [0, 0, 0]])
            breathing = nn @ Qdd @ nn                 # strain 2 du = (1/d) n n Qdd
            T = 2.0 * tt(Qdd, nn)                     # h_TT = (2/d) Qdd_TT
            e1 = unit(np.cross(nn, [0, 1, 0])) if deg else np.array([1.0, 0, 0])
            hplus = e1 @ T @ e1
            best_b, best_t = max(best_b, abs(breathing)), max(best_t, abs(hplus))
        hand = np.sin(i) ** 2 / (1 + np.cos(i) ** 2)
        say("    tilt %2d degrees: all-directions wave over the plus wave %.6f (by hand %.6f)" % (deg, best_b / best_t, hand))
        ok_p &= abs(best_b / best_t - hand) < 1e-9
    say("P1 %s" % ("HELD" if ok_p else "FAILED"))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def run2():
    rng = np.random.default_rng(242)
    say("A look, 24 December 2026, run 2: the ten numbers read from the links alone")
    say()
    dirs = np.array([unit(v) for v in SETS["face diagonals"]])
    F = table(SETS["face diagonals"])
    Finv = np.linalg.inv(F)
    worst = worst_copies = 0.0
    for _ in range(1000):
        v6 = rng.normal(size=6)
        h00 = float(rng.normal())
        h0 = rng.normal(size=3)
        length = F @ v6                                   # the six length shares
        t_plus = length + 0.5 * h00 + dirs @ h0           # crossing-time share, one way
        t_minus = length + 0.5 * h00 - dirs @ h0          # and the other
        clock = 0.5 * (t_plus + t_minus) - length         # six copies of half h_00
        one_way = 0.5 * (t_plus - t_minus)                # h_0i n_i on each link
        h0_back = np.linalg.lstsq(dirs, one_way, rcond=None)[0]
        worst_copies = max(worst_copies, float(np.ptp(clock)))
        worst = max(worst, np.abs(Finv @ length - v6).max(), abs(2 * clock.mean() - h00),
                    np.abs(h0_back - h0).max())
    say("L1. 18 link numbers back to the ten: within %.1e; the six copies of the clock's share agree to %.1e"
        % (worst, worst_copies))
    ok = worst < 1e-12 and worst_copies < 1e-12
    say("L1 %s" % ("HELD" if ok else "FAILED"))
    out = Path(str(BASE) + "_run2.txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run2_%d.txt" % kk)
        kk += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    sys.exit(run2() if len(sys.argv) > 1 and sys.argv[1] == "run2" else main())
