"""Does the measured size take in the proton's moving about? A look (sandbox).

Her words of 2 January 2027 (as typed), beside the page's line "At the published pull between quarks,
the tape a proton's weight buys is too short for its measured size":
  "too short for its measured size. -> but does the measured size account for how the proton is
  spread by its vibrations/movement/travel and turnbacks, jumping through an area, where the area not
  the one tick spread is measured?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). The loops are read
from `tape24.py`, her 24 ways on; the bound in S2 is exact (whole numbers and fractions); the rest is
arithmetic on published numbers.

What the record's line rests on (`HYPOTHESIS.md`, "The pull is steady"; `shape_numbers_look.py`):
three assumptions of ours: the charge sits on the ring; all weight past the quarks is coil at rest,
spread evenly along the tape; one strand carries the whole pull. And one number in print, the pull
between quarks, 0.8 to 1.0 GeV per fm (the page's figure is 0.18 GeV squared).

Published numbers used
  proton: weight 938.27208816 MeV; charge radius 0.8409 fm (Particle Data Group, `S016CR`)
  neutron: weight 939.56542052 MeV; mean-square charge radius -0.1155 fm squared, give or take 0.0017
      (Particle Data Group, `S017MCR`); magnet -1.91304273 nuclear magnetons
  charged pion: weight 139.57039 MeV
  hbar c = 197.3269804 MeV fm
  the quoted proton radius leaves out the jitter of the proton as a whole (the Darwin-Foldy term,
      three fourths of hbar over m c, squared); it is booked as recoil instead (Jentschura, arXiv
      1012.4029, its summary; the convention of the atomic-physics values)
  the jitter of the neutron's magnet alone gives about -0.126 fm squared (the Foldy term; Bawin and
      Coon, arXiv nucl-th/9906014; Isgur, arXiv hep-ph/9812243; what it means is disputed there)

Checks, written before the run
  S1  the tape a proton's weight buys, one strand, all weight coil at rest: between 0.93 and 1.18 fm
      at the three pulls
  S2  exact, on every closed run of two to six steps of her 24 ways on, weight spread evenly along
      the tape: no point of the tape is farther from the middle of the weight than a quarter of the
      tape's length, and a run straight out and straight back reaches exactly a quarter; so two
      charges of +2/3 and one of -1/3 anywhere on the tape give a mean-square spread of at most a
      twelfth of the length squared (0.2887 of the length), reached where the count of steps
      divides by four; for a neutron's charges the spread is no lower than minus a twenty-fourth
  S2b wherever the weight sits on the tape: no two points of a closed run are farther apart than
      half its length, so the spread is at most a third of the length squared (0.5774 of the length)
  S3  the bound holds at every tick and for every shape, so it holds for any average over ticks or
      versions of one tape (an average of numbers, none above a bound, is not above it): at most
      0.27 to 0.34 fm against 0.8409 measured, short 2.5 to 3.1 times, as the record has it
  S4  the jitter of the proton as a whole, as print sizes it: hbar over m c is 0.21 fm across; its
      mean-square piece is 0.033 fm squared, under 5 in 100 of the measured 0.707; added to the
      bound it leaves the proton short more than 2 times
  S5  what the measured size needs from tape alone: at least 2.91 fm of tape stretched straight out
      and back, or 5.28 fm as a round ring with the charges on it; with the whole weight in tape
      that is a pull 2.8 to 5.1 times weaker than the page's
  S6  her jumping, taken for each curl and not for the whole proton (a rough rule from print, factors
      of two not controlled): keeping a nearly weightless curl within r costs about hbar c over r,
      and tape to reach r costs the pull times r; the two are equal at the square root of hbar c
      over the pull, 0.44 to 0.50 fm, with an energy of 0.79 to 0.89 GeV
  S7  print's other piece: a proton is part of the time a neutron and a pion, and the pion's reach is
      hbar over its m c, 1.41 fm, 1.7 times the measured radius
  S8  the neutron: the tape's lowest mean-square spread is -0.037 to -0.057 fm squared against
      -0.1155 measured, short 2.0 to 3.1 times; the jitter of its magnet alone is -0.127 in print

usage: python -B sandbox/measured_size_look.py
"""
from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

HBARC = 197.3269804          # MeV fm
M_P = 938.27208816           # MeV
M_N = 939.56542052           # MeV
M_PI = 139.57039             # MeV
R_P = 0.8409                 # fm
R2_N = -0.1155               # fm squared
MU_N = -1.91304273           # nuclear magnetons
PULLS = (800.0, 180000.0 / HBARC, 1000.0)  # MeV per fm; the middle one is the page's 0.18 GeV squared

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def closed_runs(n):
    """Every closed run of n steps that starts with the first way on. The cube's 24 rotations carry
    the first way on to each of the 24, so the other starts are the same loops turned."""
    first = T.V[0]
    ways = set(T.V)
    for mid in itertools.product(T.V, repeat=n - 2):
        s = first
        for v in mid:
            s = T.add(s, v)
        last = T.neg(s)
        if last in ways:
            yield (first,) + mid + (last,)


def spreads(steps):
    """Squared distances of the loop's points from the middle of the weight (weight even along the
    tape, so the middle is the mean of the points), and the largest squared distance between two
    points; all over the tape's length squared."""
    n = len(steps)
    pts = [(0, 0, 0)]
    for v in steps[:-1]:
        pts.append(T.add(pts[-1], v))
    s = (sum(p[0] for p in pts), sum(p[1] for p in pts), sum(p[2] for p in pts))
    length2 = 6 * n * n
    d2 = [F(sum((n * p[k] - s[k]) ** 2 for k in range(3)), n * n * length2) for p in pts]
    apart = max(F(sum((p[k] - q[k]) ** 2 for k in range(3)), length2) for p in pts for q in pts)
    return d2, apart


# S1
lengths = [M_P / p for p in PULLS]
check("S1", all(0.93 <= x <= 1.18 for x in lengths),
      "tape a proton's weight buys: " + ", ".join(f"{x:.3f}" for x in lengths)
      + " fm at pulls of " + ", ".join(f"{p / 1000:.3f}" for p in PULLS) + " GeV per fm")

# S2, S2b
assert all(T.dot(v, v) == 6 for v in T.V) and len(T.V) == 24
worst_far, worst_proton, worst_neutron, worst_apart = F(0), F(0), F(0), F(0)
reached = {}
counts = {}
for n in range(2, 7):
    count = 0
    top = F(0)
    for steps in closed_runs(n):
        count += 1
        d2, apart = spreads(steps)
        far, near = max(d2), min(d2)
        proton = F(4, 3) * far - F(1, 3) * near
        neutron = F(2, 3) * near - F(2, 3) * far
        worst_far = max(worst_far, far)
        worst_proton = max(worst_proton, proton)
        worst_neutron = min(worst_neutron, neutron)
        worst_apart = max(worst_apart, apart)
        top = max(top, proton)
    counts[n] = count
    reached[n] = top
ok2 = (worst_far == F(1, 16) and worst_proton == F(1, 12) and worst_neutron == F(-1, 24)
       and reached[4] == F(1, 12) and all(reached[n] <= F(1, 12) for n in reached))
check("S2", ok2,
      "closed runs from one first step: " + ", ".join(f"{counts[n]} of {n} steps" for n in counts)
      + f"; farthest point from the middle, squared, over the length squared: {worst_far} (a quarter"
      + f" of the length); a proton's charges at most {worst_proton} ({math.sqrt(worst_proton):.4f} of"
      + f" the length); a neutron's no lower than {worst_neutron}; largest by count of steps: "
      + ", ".join(f"{n}: {reached[n]}" for n in reached))
check("S2b", worst_apart == F(1, 4),
      f"two points farthest apart, squared, over the length squared: {worst_apart} (half the length);"
      + f" so wherever the weight sits the spread is at most {math.sqrt(1 / 3):.4f} of the length: "
      + ", ".join(f"{x * math.sqrt(1 / 3):.3f}" for x in lengths) + " fm, still under 0.8409")

# S3
bounds = [x * math.sqrt(1 / 12) for x in lengths]
short = [R_P / b for b in bounds]
check("S3", all(0.27 <= b <= 0.34 for b in bounds) and all(2.4 <= s <= 3.2 for s in short),
      "at most " + ", ".join(f"{b:.3f}" for b in bounds) + " fm at every tick and in any average;"
      + " measured 0.8409 fm; short " + ", ".join(f"{s:.2f}" for s in short) + " times")

# S4
across = HBARC / M_P
piece = 0.75 * across ** 2
with_jitter = [math.sqrt(b * b + piece) for b in bounds]
check("S4", abs(across - 0.2103) < 1e-4 and piece / R_P ** 2 < 0.05 and all(R_P / w > 2 for w in with_jitter),
      f"the whole proton's jitter is {across:.4f} fm across; its piece {piece:.4f} fm squared, "
      + f"{100 * piece / R_P ** 2:.1f} in 100 of the measured {R_P ** 2:.4f}; bound and jitter together "
      + ", ".join(f"{w:.3f}" for w in with_jitter) + " fm, short "
      + ", ".join(f"{R_P / w:.2f}" for w in with_jitter) + " times")

# S5
need_line = math.sqrt(12) * R_P
need_ring = 2 * math.pi * R_P
pull_line, pull_ring = M_P / need_line, M_P / need_ring
check("S5", abs(need_line - 2.913) < 1e-3 and abs(need_ring - 5.283) < 1e-3,
      f"tape needed: {need_line:.3f} fm straight out and back, {need_ring:.3f} fm as a round ring; "
      + f"pulls that buy it with the whole weight: {pull_line / 1000:.3f} and {pull_ring / 1000:.3f} GeV per fm"
      + f" ({pull_line * HBARC / 1e6:.4f} and {pull_ring * HBARC / 1e6:.4f} GeV squared), "
      + f"{PULLS[1] / pull_line:.2f} and {PULLS[1] / pull_ring:.2f} times weaker than the page's")

# S6
balance = [math.sqrt(HBARC / p) for p in PULLS]
energy = [2 * math.sqrt(HBARC * p) for p in PULLS]
check("S6", all(0.44 <= r <= 0.50 for r in balance) and all(790 <= e <= 890 for e in energy),
      "jitter against tape balances at " + ", ".join(f"{r:.3f}" for r in balance) + " fm, energy "
      + ", ".join(f"{e:.0f}" for e in energy) + " MeV (rough: factors of two not controlled)")

# S7
reach = HBARC / M_PI
check("S7", abs(reach - 1.414) < 1e-3, f"a pion's reach: {reach:.3f} fm, {reach / R_P:.2f} times the measured radius")

# S8
lengths_n = [M_N / p for p in PULLS]
lowest = [-x * x / 24 for x in lengths_n]
foldy = 1.5 * MU_N * (HBARC / M_N) ** 2
check("S8", all(-0.058 <= v <= -0.036 for v in lowest) and abs(foldy + 0.1266) < 1e-3,
      "a neutron's lowest spread on the tape: " + ", ".join(f"{v:.4f}" for v in lowest)
      + f" fm squared; measured {R2_N}; short " + ", ".join(f"{R2_N / v:.2f}" for v in lowest)
      + f" times; the jitter of its magnet alone, in print: {foldy:.4f} fm squared")

print(f"\n{sum(held)} of {len(held)} checks held")
