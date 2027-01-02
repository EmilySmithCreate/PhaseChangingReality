"""Her box of 2 January 2027: ten face diagonals with a half twist, two box diagonals with three thirds
each, and two thirds left over. A look (sandbox).

Her words of 2 January 2027 (as typed), to our question what a dark diagonal holds in place of coil:
  "I would have thought a dark diagonal holds a curl.

  also mass is related to how much vibration, how much that vibraion increases the swing of the
  diagonals. so if the 10 diagonals each with a half twist have a predicted vibration change the mass
  contained in a box, the dimensions of the box. tightening all those sides has a greater effect than
  tightening the 2 box diagonals eith 3/3 twist each and the extra anti -2/3 meets a regular 2/3 (from
  a box, when they finally meet, that gave anti curl and regular twist, that could be a nutrino?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). A close number is not
a result (rule 13), and nothing here was picked blind: the measured ratio of dark to ordinary (5.36)
and the earlier weighings (7.5, 11.25, 3.75, 2.5) were known.

What is weighed: her layout as she gives it, ten face diagonals each with a half twist against two
box diagonals each with three thirds. The two laws are the two fixed for the earlier weighing
(`sandbox/dark_weight_look.py`): in step with the twist, and by its square. Every one is reported
(rule 3). Also reported with way B's own count of face diagonals, twenty, since her pick of B stands.

Not weighed (each is a different way, hers to pick; no ratio is formed for any of them):
  - a swing's shortening shared out by the diagonal's length (a face diagonal is shorter than a box
    diagonal);
  - the shortening taken as a share of the diagonal's own length;
  - how much a shorter face diagonal, against a shorter box diagonal, tightens the sides of the box;
  - her ladder: a dark diagonal as a curl holding a half twist, against an ordinary diagonal as one
    step of a proton's coil.

Checks, written before the run
  B1  two curls at four thirds each are eight thirds of twist; three thirds on each of two box
      diagonals leaves two thirds over: her "extra anti -2/3". They are the two fourth thirds
  B2  her left-over two thirds of one sign meeting two thirds of the other is two thirds each way:
      net nothing, and the only split of four thirds that adds to a whole number of turns; it is the
      record's neutrino
  B3  a box two cubes long has 10 square faces on its outside and 20 diagonals on them: her "10
      diagonals" is one to a face (our reading of her count)
  B4  a swing pulls a string's two ends together by an amount that goes as the square of its reach:
      a string of fixed length bowed sideways by a small reach has its ends closer by pi squared
      times the reach squared over four times the length; twice the reach, four times the shortening
  B5  her layout by the two laws: in step, 10 halves against 2 wholes is 2.5 to one; by the square
      1.25 to one; with B's 20 face diagonals, 5 and 2.5. Dark comes out the greater in every one
      (her "greater effect"); none is the measured 5.36
  B6  scale, no ratio formed: on her ladder a curl holding a half twist weighs 6.25 parts and a bare
      curl 16; a proton weighs 2,166 parts, in 137.3 whole turns (three curls and 134.30 coils to
      match), which at three tight turns to a whole turn is 412 tight turns

usage: python -B sandbox/box_tightening_look.py
"""
from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


# ----------------------------------------------------------------------------- B1
curls, per_curl, on_each = 2, 4, 3
over = curls * per_curl - curls * on_each
check("B1", curls * per_curl == 8 and over == 2,
      f"{curls} curls ask {curls * per_curl} thirds of twist; {on_each} thirds on each of {curls} box "
      f"diagonals is {curls * on_each}; {over} thirds are left over, one from each curl")

# ----------------------------------------------------------------------------- B2
splits = {(p, 4 - p): (p - (4 - p)) % 3 == 0 for p in range(5)}
check("B2", (over - 2) == 0 and [k for k, ok in splits.items() if ok] == [(2, 2)],
      "two thirds of one sign with two thirds of the other: net 0 thirds; of the splits of four "
      "thirds only (2, 2) adds to a whole number of turns")

# ----------------------------------------------------------------------------- B3
SIZE = (2, 1, 1)
faces = set()
for axis in range(3):
    others = [a for a in range(3) if a != axis]
    for level in (0, SIZE[axis]):
        for u in range(SIZE[others[0]]):
            for v in range(SIZE[others[1]]):
                cell = [0, 0, 0]
                cell[axis], cell[others[0]], cell[others[1]] = level, u, v
                faces.add((axis, tuple(cell)))
check("B3", len(faces) == 10 and 2 * len(faces) == 20,
      f"the box has {len(faces)} square faces on its outside and {2 * len(faces)} diagonals on them")

# ----------------------------------------------------------------------------- B4
def arc_length(reach, span, n=4000):
    """Length of a half sine of the given reach over the given span (Simpson's rule)."""
    h = span / n
    total = 0.0
    for i in range(n + 1):
        x = i * h
        slope = reach * math.pi / span * math.cos(math.pi * x / span)
        w = 1 if i in (0, n) else (4 if i % 2 else 2)
        total += w * math.sqrt(1 + slope * slope)
    return total * h / 3


def shortening(reach, length=1.0):
    lo, hi = 0.5 * length, length
    for _ in range(80):
        mid = (lo + hi) / 2
        if arc_length(reach, mid) > length:
            hi = mid
        else:
            lo = mid
    return length - (lo + hi) / 2


s1, s2 = shortening(0.01), shortening(0.02)
formula = math.pi ** 2 * 0.01 ** 2 / 4
check("B4", abs(s1 / formula - 1) < 0.01 and abs(s2 / s1 - 4) < 0.02,
      f"a string of length 1 with reach 0.01: ends closer by {s1:.3e} (the formula gives {formula:.3e}); "
      f"with reach 0.02: {s2:.3e}, {s2 / s1:.3f} times as much")

# ----------------------------------------------------------------------------- B5
HALF, WHOLE = F(1, 2), F(1)
table = {}
for n_dark, law in itertools.product((10, 20), ("in step", "by the square")):
    p = 1 if law == "in step" else 2
    table[(n_dark, law)] = n_dark * HALF ** p / (2 * WHOLE ** p)
for (n_dark, law), r in table.items():
    print(f"      {n_dark} face diagonals with a half against 2 box diagonals with three thirds, {law}: "
          f"{float(r)} to one")
check("B5", [table[k] for k in sorted(table)] == [F(5, 4), F(5, 2), F(5, 2), F(5)]
      and all(r > 1 for r in table.values()),
      "dark is the greater in all four; the four are "
      + ", ".join(f"{float(r)}" for r in (table[(10, 'in step')], table[(10, 'by the square')],
                                           table[(20, 'in step')], table[(20, 'by the square')]))
      + "; the measured figure is 5.36")

# ----------------------------------------------------------------------------- B6
COIL = 6.9315
PART = COIL / 16
PROTON = 938.27208816
half_twist_curl = (4 - F(3, 2)) ** 2
proton_parts = PROTON / PART
whole_turns = 3 + (PROTON - 17 * PART) / COIL
check("B6", half_twist_curl == F(25, 4) and round(proton_parts) == 2166
      and f"{whole_turns:.1f}" == "137.3" and round(3 * whole_turns) == 412,
      f"a curl holding a half twist: {float(half_twist_curl)} parts; a bare curl 16; a proton "
      f"{proton_parts:,.0f} parts in {whole_turns:.1f} whole turns, {3 * whole_turns:.0f} tight turns")

print()
print("No ratio is formed for the ways listed as not weighed. What turns a twist into a swing, and a")
print("swing into a tighter box, is hers to say.")
print(f"{sum(held)} of {len(held)} checks held.")
