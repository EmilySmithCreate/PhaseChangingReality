"""A hydrogen atom on her bookkeeping: four curls, and a box's four long diagonals. A look (sandbox).

Her words of 2 January 2027 (as typed; the first half is a line of ours that she quotes):
  "box has four long diagonals and a hydrogen atom has four curls: draw the hydrogen using my book
  keeping?"

Ours, unaudited, exploratory. It checks the numbers the drawing on the page of rules shows
(`docs/pages/build_rules_page.py`, `hydrogen_svg`), and nothing else. Her bookkeeping, from the record:
a full curl is worth four thirds of twist; a curl holding t thirds weighs (4 - t) squared parts; one
part is 0.4332 MeV; a twist's sign is its charge, a third of a charge for each third of twist; a half
spin for each curl that holds twist, and spins may cancel in pairs. Ours, by her inference of the same
day ("the twist cancels part of the coil, so we know the coil is positive handed, which corresponds to
the negative charge"): a curl has the sign opposite to the twist it holds.

Putting the four curls on the four long diagonals of ONE box is ours, from the weighing of the count
(`sandbox/dark_weight_look.py`, E3). Her own words of the day are "one curl perhaps takes the space of
one box". And a measurement stands against reading the box as where things are: see Y6.

Checks, written before the run (arithmetic and one count on the lattice)
  Y1  up, up, down, electron hold 2, 2, 1 and 3 thirds of twist: 8 of the 16 thirds of four curls;
      what is left is 2, 2, 3 and 1 thirds, which weigh 4, 4, 9 and 1 parts: 18 parts, 7.80 MeV
  Y2  the twists, signed, are +2, +2, -1 and -3 thirds and add to nothing; the charges are +2/3, +2/3,
      -1/3 and -1: a proton at +1, an electron at -1, an atom at 0
  Y3  the curls, each of the sign opposite to its twist, are two of one sign and two of the other
  Y4  a box two cubes long has four long diagonals; two join black points and two join white points
  Y5  four half spins, cancelling in pairs or not, allow a whole spin of 0, 1 or 2; a proton is
      measured at a half spin, so its three leave one half, and with the electron's half that is 0 or 1
      (measured in hydrogen: both, a hair apart in energy; general knowledge, to verify)
  Y6  the curls are under one part in a hundred of the atom's weight (938.783 MeV measured); the rest
      is the proton's coil, 134.31 coils to match. And the electron is found about 53,000 fm from a
      proton 0.84 fm in radius (general knowledge, to verify): some 63,000 times farther out

usage: python -B sandbox/hydrogen_ledger_look.py
"""
from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


COIL = 6.9315
PART = COIL / 16
NAMES = ["up", "up", "down", "electron"]
TWIST = [2, 2, -1, -3]  # thirds, signed: the sign is the charge's

# ----------------------------------------------------------------------------- Y1
heldthirds = [abs(t) for t in TWIST]
left = [4 - t for t in heldthirds]
parts = [x * x for x in left]
check("Y1", heldthirds == [2, 2, 1, 3] and sum(heldthirds) == 8 and left == [2, 2, 3, 1]
      and parts == [4, 4, 9, 1] and sum(parts) == 18 and f"{sum(parts) * PART:.2f}" == "7.80",
      f"thirds held {heldthirds} ({sum(heldthirds)} of {4 * len(TWIST)}); left {left}; parts {parts}, "
      f"{sum(parts)} in all, {sum(parts) * PART:.2f} MeV")

# ----------------------------------------------------------------------------- Y2
charges = [F(t, 3) for t in TWIST]
check("Y2", sum(TWIST) == 0 and sum(charges[:3]) == 1 and charges[3] == -1 and sum(charges) == 0,
      f"twists {TWIST} add to {sum(TWIST)}; charges {[str(c) for c in charges]}: proton "
      f"{sum(charges[:3])}, electron {charges[3]}, atom {sum(charges)}")

# ----------------------------------------------------------------------------- Y3
curl_sign = [-1 if t > 0 else 1 for t in TWIST]
check("Y3", curl_sign.count(1) == 2 and curl_sign.count(-1) == 2,
      f"curl signs {curl_sign} for {NAMES}: two of each")

# ----------------------------------------------------------------------------- Y4
corners = list(itertools.product((0, 2), (0, 1), (0, 1)))
diagonals = []
for a in corners:
    b = (2 - a[0], 1 - a[1], 1 - a[2])
    if a < b:
        diagonals.append((a, b))


def color(p):
    return "black" if sum(p) % 2 == 0 else "white"


colors = [(color(a), color(b)) for a, b in diagonals]
check("Y4", len(diagonals) == 4 and all(x == y for x, y in colors)
      and [x for x, _ in colors].count("black") == 2,
      "the four long diagonals and the colors of their ends: "
      + "; ".join(f"{a} to {b}, {x}" for (a, b), (x, _) in zip(diagonals, colors)))

# ----------------------------------------------------------------------------- Y5
totals = set()
for signs in itertools.product((1, -1), repeat=4):
    totals.add(abs(sum(signs)) // 2)
proton_half = {abs(sum(s)) for s in itertools.product((1, -1), repeat=3)}  # in halves
with_electron = {abs(p + e) // 2 for p in (1, -1) for e in (1, -1)}
check("Y5", totals == {0, 1, 2} and proton_half == {1, 3} and with_electron == {0, 1},
      f"four half spins allow a whole spin of {sorted(totals)}; three allow {sorted(proton_half)} halves "
      f"and a proton is measured at one; with the electron's half: {sorted(with_electron)}")

# ----------------------------------------------------------------------------- Y6
PROTON, ELECTRON, BOUND = 938.27208816, 0.51099895, 13.6e-6
atom = PROTON + ELECTRON - BOUND
share = sum(parts) * PART / atom
coils = (atom - sum(parts) * PART) / COIL
bohr_fm, proton_fm = 52917.7, 0.84
check("Y6", f"{atom:.3f}" == "938.783" and share < 0.01 and f"{coils:.2f}" == "134.31"
      and 62000 < bohr_fm / proton_fm < 64000,
      f"the atom weighs {atom:.3f} MeV; its four curls are {share * 100:.2f} in 100 of that; coils to "
      f"match {coils:.2f}; the electron's distance over the proton's radius {bohr_fm / proton_fm:,.0f}")

print()
print("Which curl sits on which diagonal is ours. No check here says a hydrogen atom is one box.")
print(f"{sum(held)} of {len(held)} checks held.")
