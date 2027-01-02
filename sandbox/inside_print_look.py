"""Sandbox look, 2 January 2027: which of the rule's weights sit inside a published calculation's range.

After her question of 2 January 2027 (notebook): "are there examples where while or particle calc'd mass
is not right on the money, it is within the confidence interval of a published models estimate?". Nothing
here is registered. It is arithmetic on numbers the record already holds: the rule and its costs as in
energy_ledger_look.py (one home), the ball and the pairs as in curl_each_look.py, and print's figures as
sourced in docs/design/energy_ledger_brief_2026-12-29.md (Borsanyi and others, Science 347, 1452 (2015),
arXiv:1406.4088, Table 1, read in the body 29 December 2026 and again 2 January 2027; the other three
values of the charge part read in search excerpts 29 December; the quark weights and their ratio from the
Particle Data Group's tables as the page of rules has them).

Two ways of putting a published figure's two errors together are both shown (rule 3): in quadrature, which
is the usual way, and added straight, which is wider.

EXPECTATIONS, written before this script's first run. The numbers were first worked by hand in the session
from the kept outputs of the two earlier looks, so each is a check of that arithmetic and not a test of
anything new:
  N1  The lead (neutron less proton) on the page is built of four pieces: the curls alone, 5 parts, 2.166
      MeV; the share each quark pays for showing a color, +0.389; the share each pays for its own charge,
      -0.060; and the proton's charge as an even ball of the measured size, -0.796. Before the ball 2.495;
      with it 1.698.
  N2  Against print's lead, 1.51(16)(23): the three ball shapes (1.698, 1.638, 1.567) are inside by either
      way of adding the errors; no ball (2.495) and the four figures by pairs (2.02 to 2.20) are outside by
      either.
  N3  Against print's part from the quarks' weights, 2.52(17)(24): before the ball, 2.495, is inside by
      either way; the curls alone, 2.166, is outside in quadrature and inside added straight.
  N4  Against print's part from the charge, 1.00(07)(14): the even ball 0.796 is outside in quadrature and
      inside added straight; the shell 0.856 and the measured shape 0.927 are inside by either. Of the four
      published values of the charge part, none holds all three ball shapes together with the pairs.
  N5  The quark weights by the curls alone, 1.733 and 3.899 MeV, are both outside print's 2.16 +- 0.07 and
      4.70 +- 0.07; their ratio 2.25 is inside print's 2.075 to 2.262. With each quark's shares added they
      are 2.18 and 4.68, inside both, ratio 2.14 inside; the color share was set after seeing the numbers
      (the brief says so), so that match is a fit.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curl_each_look as K  # noqa: E402  (the ball, the radii, the measured masses)
import energy_ledger_look as L  # noqa: E402  (the rule and its costs)

U, S_E = L.U, L.S_E
AHC, R_P, R2_N = K.AHC, K.R_P, K.R2_N
LEAD_MEASURED = K.MN - K.MP

# print: value, first error, second error (Borsanyi and others 2015, Table 1)
P_LEAD = (1.51, 0.16, 0.23)
P_QUARK = (2.52, 0.17, 0.24)
P_CHARGE = (1.00, 0.07, 0.14)
OTHER_CHARGE = [  # value, error(s); as sourced in the brief
    ("Borsanyi and others 2015", 1.00, (0.07, 0.14)),
    ("Gasser, Leutwyler, Rusetsky 2020", 0.58, (0.16,)),
    ("Walker-Loud, Carlson, Miller 2012", 1.30, (0.03, 0.47)),
    ("Thomas, Wang, Young 2014", 1.04, (0.11,)),
]
P_UP, P_DOWN = (2.16, 0.07), (4.70, 0.07)
P_UP_OVER_DOWN = (0.462, 0.020)


def quad(errs):
    return math.sqrt(sum(e * e for e in errs))


def inside(x, value, errs):
    """(inside with the errors in quadrature, inside with the errors added straight)."""
    return abs(x - value) <= quad(errs), abs(x - value) <= sum(errs)


def word(pair):
    q, s = pair
    return "inside" if q and s else ("outside" if not q and not s else "outside in quadrature, inside added straight")


def held(name, ok):
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


def main():
    ok = []
    print("PART 1. How the page's lead of 1.70 MeV is built")
    curls = 5 * U
    color = 5 * U * S_E
    own = U * S_E * (9 * (1 / 9) - 4 * (4 / 9))
    up = 4 * U * (1 + (4 / 9) * S_E + S_E)
    down = 9 * U * (1 + (1 / 9) * S_E + S_E)
    before = down - up
    edge = R_P * math.sqrt(5 / 3)
    ball = 0.6 * AHC / edge
    shell = AHC / (2 * R_P)
    expo = (5 / 32) * AHC * math.sqrt(12) / R_P
    print(f"  one part {U:.4f} MeV; the electron's charge share {S_E:.4f}")
    print(f"  the curls alone, 5 parts: {curls:.3f}")
    print(f"  each quark's share for showing a color: {color:+.3f}")
    print(f"  each quark's share for its own charge: {own:+.3f}")
    print(f"  before the ball: {before:.3f}   (sum of the three {curls + color + own:.3f})")
    print(f"  the proton's charge as an even ball: -{ball:.3f}  -> lead {before - ball:.3f}; measured {LEAD_MEASURED:.4f}")
    ok.append(held("N1 the four pieces", abs(curls - 2.166) < 0.001 and abs(color - 0.389) < 0.001 and abs(own + 0.060) < 0.001
                   and abs(before - (curls + color + own)) < 1e-9 and abs(before - 2.495) < 0.001
                   and abs(ball - 0.796) < 0.001 and abs(before - ball - 1.698) < 0.001))

    print("\nPART 2. Every way of figuring the charge's cost that the record holds, against print's lead")
    # the pairs, as in curl_each_look.py, part 2
    diff = -R2_N * 1.5
    b2 = R_P**2 - diff / 3
    rl = math.sqrt(b2)
    pairs = []
    for label, dll in (("like pair opposite", 2 * rl), ("like pair a third round", rl * math.sqrt(3))):
        fixed = AHC / (3 * dll)
        pairs.append((label + ", fixed", fixed))
        pairs.append((label + ", spread over versions", fixed * math.sqrt(6 / math.pi)))
    ways = [("even ball", ball), ("shell", shell), ("the measured (exponential) shape", expo), ("no ball", 0.0)] + pairs
    q, s = quad(P_LEAD[1:]), sum(P_LEAD[1:])
    print(f"  print: {P_LEAD[0]:.2f}, give or take {q:.2f} in quadrature ({P_LEAD[0] - q:.2f} to {P_LEAD[0] + q:.2f}), "
          f"{s:.2f} added straight ({P_LEAD[0] - s:.2f} to {P_LEAD[0] + s:.2f}); the measured {LEAD_MEASURED:.4f} is "
          f"{word(inside(LEAD_MEASURED, P_LEAD[0], P_LEAD[1:]))}")
    res = {}
    for label, cost in ways:
        lead = before - cost
        res[label] = inside(lead, P_LEAD[0], P_LEAD[1:])
        print(f"    {label}: charge part {cost:.3f} -> lead {lead:.3f}: {word(res[label])}")
    balls_in = all(res[k] == (True, True) for k in ("even ball", "shell", "the measured (exponential) shape"))
    rest_out = all(res[k] == (False, False) for k, _ in [("no ball", 0)] + pairs)
    ok.append(held("N2 the three balls inside, no ball and the pairs outside", balls_in and rest_out))

    print("\nPART 3. Piece by piece")
    q, s = quad(P_QUARK[1:]), sum(P_QUARK[1:])
    print(f"  print's part from the quarks' weights: {P_QUARK[0]:.2f}, give or take {q:.2f} ({P_QUARK[0] - q:.2f} to "
          f"{P_QUARK[0] + q:.2f}) or {s:.2f} ({P_QUARK[0] - s:.2f} to {P_QUARK[0] + s:.2f})")
    a, b = inside(before, P_QUARK[0], P_QUARK[1:]), inside(curls, P_QUARK[0], P_QUARK[1:])
    print(f"    before the ball {before:.3f}: {word(a)};  the curls alone {curls:.3f}: {word(b)}")
    ok.append(held("N3 before the ball inside; the curls alone outside in quadrature, inside added straight",
                   a == (True, True) and b == (False, True)))

    print("  print's part from the charge, four published values:")
    tally = {}
    for name, v, errs in OTHER_CHARGE:
        qq, ss = quad(errs), sum(errs)
        row = []
        for label, cost in ways:
            if label == "no ball":
                continue
            row.append((label, inside(cost, v, errs)))
        tally[name] = row
        print(f"    {name}: {v:.2f}, give or take {qq:.2f} ({v - qq:.2f} to {v + qq:.2f})" + (f" or {ss:.2f}" if len(errs) > 1 else ""))
        for label, pr in row:
            print(f"        {label}: {word(pr)}")
    bor = dict(tally["Borsanyi and others 2015"])
    none_all = all(not all(pr[0] for _, pr in row) for row in tally.values())
    ok.append(held("N4 the even ball just outside print's charge part, shell and measured shape inside; no value holds all",
                   bor["even ball"] == (False, True) and bor["shell"] == (True, True)
                   and bor["the measured (exponential) shape"] == (True, True) and none_all))

    print("\nPART 4. The quark weights")
    r_lo, r_hi = 1 / (P_UP_OVER_DOWN[0] + P_UP_OVER_DOWN[1]), 1 / (P_UP_OVER_DOWN[0] - P_UP_OVER_DOWN[1])
    print(f"  print: up {P_UP[0]:.2f} +- {P_UP[1]:.2f}, down {P_DOWN[0]:.2f} +- {P_DOWN[1]:.2f}, down over up {r_lo:.3f} to {r_hi:.3f}")
    rows = [("by the curls alone", 4 * U, 9 * U), ("with each quark's shares", up, down)]
    flags = []
    for label, u_, d_ in rows:
        iu, idn, ir = abs(u_ - P_UP[0]) <= P_UP[1], abs(d_ - P_DOWN[0]) <= P_DOWN[1], r_lo <= d_ / u_ <= r_hi
        flags.append((iu, idn, ir))
        print(f"    {label}: up {u_:.3f} ({'inside' if iu else 'outside'}), down {d_:.3f} ({'inside' if idn else 'outside'}), "
              f"down over up {d_ / u_:.3f} ({'inside' if ir else 'outside'})")
    print("    (the color share was set after seeing the numbers: the second row is a fit)")
    ok.append(held("N5 alone: weights outside, ratio inside; with shares: all inside",
                   flags[0] == (False, False, True) and flags[1] == (True, True, True)
                   and abs(4 * U - 1.733) < 0.001 and abs(9 * U - 3.899) < 0.001 and abs(up - 2.18) < 0.005 and abs(down - 4.68) < 0.005))

    print(f"\n{sum(ok)} of {len(ok)} checks held")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
