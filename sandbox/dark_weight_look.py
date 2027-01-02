"""Her count B of dark against ordinary, weighed by the twist each diagonal holds. A look (sandbox).

Her words of 2 January 2027 (as typed): "20 face diagonals against 4 long diagonals, which is 5 to 1,
your figure. i wonder if a half twist holds more energy than a third, which would bump the dark mass up
a bit to represent 5.38. 1 half twist in a diagonal vs 1/3. except the electron has a whole twist? and
neither count holds any weight or energy yet. can you try to run the energy / weight calc? what else
should we consider?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Arithmetic in
fractions. A close number is not a result (rule 13), and none of these weighings was picked blind: the
plain count (5) and the measured figure (5.36) were known before any of them was written.

What is weighed: way B, one box standing alone, 20 face diagonals (dark) against 4 long diagonals
(ordinary) (`sandbox/dark_ordinary_count_look.py`). The ways of weighing, fixed before the run; every
one is reported (rule 3):
  E1  her words as stated, energy in step with the twist: a half twist on each face diagonal, a third
      on each long diagonal
  E2  the same, energy by the square of the twist
  E3  her question "except the electron has a whole twist?": the four long diagonals hold what a
      hydrogen atom's four curls hold (up, up, down, electron: 2, 2, 1 and 3 thirds), energy in step
  E4  the same, by the square

Not weighed here (each is a different way, hers to pick; no ratio is formed for them):
  - her ladder, where a curl holding t thirds weighs (4 - t) squared parts;
  - her rule for a face, "1/2 twist is full face diagonal curl";
  - the coil, which is nearly all of ordinary matter's weight.

Checks, written before the run (arithmetic; G3's "more than a half" could have gone either way)
  G1  the measured figure is 5.364, give or take 0.065 (Planck 2018's two densities, 0.1200 +- 0.0012
      and 0.02237 +- 0.00015; from memory, to verify); against a plain 5 a dark diagonal must weigh
      1.073 times an ordinary one, give or take 0.013
  G2  E1 is 7.5 to one and E2 is 11.25 to one
  G3  a hydrogen atom's four curls hold 8 thirds, two thirds each on average, which is more than a
      half; E3 is 3.75 and E4 is 2.5
  G4  on her ladder a curl weighs less the more twist it holds: 9, 6.25, 4 and 1 parts for one third,
      a half, two thirds and three thirds
  G5  of a proton's weight, its three curls are 17 parts, 7.36 MeV of 938.27: the rest, 99.2 in 100,
      is coil (one part 0.4332 MeV, the record's)
"""
import math
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


DARK, ORDINARY = 20, 4  # way B, from dark_ordinary_count_look.py (K1, K2)
HALF, THIRD = F(1, 2), F(1, 3)
HYDROGEN = [F(2, 3), F(2, 3), F(1, 3), F(3, 3)]  # up, up, down, electron: the twist each curl holds

# ----------------------------------------------------------------------------- G1
dm, dm_err, b, b_err = 0.1200, 0.0012, 0.02237, 0.00015
measured = dm / b
err = measured * math.sqrt((dm_err / dm) ** 2 + (b_err / b) ** 2)
plain = F(DARK, ORDINARY)
need, need_err = measured / float(plain), err / float(plain)
check("G1", plain == 5 and abs(measured - 5.364) < 0.001 and abs(err - 0.065) < 0.001 and abs(need - 1.073) < 0.001,
      f"plain count {plain} to one; measured {measured:.3f} give or take {err:.3f}; a dark diagonal must weigh "
      f"{need:.3f} times an ordinary one, give or take {need_err:.3f} ({100 * (need - 1):.1f} in 100 more)")

# ----------------------------------------------------------------------------- G2
e1 = DARK * HALF / (ORDINARY * THIRD)
e2 = DARK * HALF ** 2 / (ORDINARY * THIRD ** 2)
check("G2", e1 == F(15, 2) and e2 == F(45, 4),
      f"a half on each face diagonal against a third on each long one: in step with the twist {float(e1)} to "
      f"one, by its square {float(e2)} to one; per diagonal that is {float(HALF / THIRD)} and "
      f"{float(HALF ** 2 / THIRD ** 2)} times, where {need:.3f} is needed")

# ----------------------------------------------------------------------------- G3
total = sum(HYDROGEN)
mean = total / len(HYDROGEN)
e3 = DARK * HALF / total
e4 = DARK * HALF ** 2 / sum(t ** 2 for t in HYDROGEN)
check("G3", len(HYDROGEN) == ORDINARY and total == F(8, 3) and mean == F(2, 3) and mean > HALF
      and e3 == F(15, 4) and e4 == F(5, 2),
      f"hydrogen's four curls hold {total * 3} thirds, {mean} of a twist each on average, more than a half; "
      f"weighed so, in step {float(e3)} to one, by the square {float(e4)} to one")
# the mix of ordinary matter: about a quarter of its weight is helium, so one neutron to seven protons
# (from memory, to verify): 14 protons, 14 electrons, 2 neutrons
thirds = 14 * 5 + 14 * 3 + 2 * 4
curls = 14 * 3 + 14 + 2 * 3
print(f"    with a quarter of the weight in helium (from memory, to verify): {thirds} thirds on {curls} curls, "
      f"{thirds / curls:.2f} thirds each, against hydrogen's 2")

# ----------------------------------------------------------------------------- G4
def parts(t):
    return (4 - t) ** 2


ladder = [parts(F(1)), parts(F(3, 2)), parts(F(2)), parts(F(3))]
check("G4", ladder == [9, F(25, 4), 4, 1] and ladder == sorted(ladder, reverse=True),
      f"her ladder, parts for one third, a half, two thirds, three thirds of twist on a curl: "
      f"{[float(x) for x in ladder]}; more twist, less weight (no ratio formed here)")

# ----------------------------------------------------------------------------- G5
PART, PROTON = 0.4332, 938.272
curl_parts = parts(2) + parts(2) + parts(1)
curl_mev = curl_parts * PART
coil_share = 1 - curl_mev / PROTON
check("G5", curl_parts == 17 and abs(curl_mev - 7.36) < 0.01 and abs(coil_share - 0.992) < 0.001,
      f"a proton's three curls: {curl_parts} parts, {curl_mev:.2f} MeV of {PROTON}; the rest, "
      f"{100 * coil_share:.1f} in 100, is coil")

print()
print("Every weighing run, dark to ordinary (measured 5.36, give or take 0.07):")
print(f"   each diagonal counts as one (counted before)          {float(plain):>6}")
print(f"   E1  a half against a third, in step with the twist    {float(e1):>6}")
print(f"   E2  a half against a third, by the square             {float(e2):>6}")
print(f"   E3  a half against hydrogen's thirds, in step         {float(e3):>6}")
print(f"   E4  a half against hydrogen's thirds, by the square   {float(e4):>6}")
print("None lands on the measured figure; they run from 2.5 to 11.25. Not weighed: her ladder, her rule for")
print("a face, and the coil. Which way energy goes with a twist's size is hers to say.")
print()
print(f"{sum(held)} of {len(held)} held")
