"""Spin, the coil that turns with it, and a half out of two photons. A look (sandbox).

Her words of 2 January 2027 (as typed), the first beside the page's line "The three neutrinos have
the same half spin and three different weights", the second beside "A spin that turns slowly. By her
rule of one beat for each turn, a neutrino of 0.05 eV beats 1.2 x 10^13 times a second, ten million
times slower than an electron":
  "-> spin interacting with the coil, assuming connected coil turns with the spin. a photon moves in
  a line of root 6 diagonals with no turn. so what if the spin is 1 where there is no angular
  momentum. but 2 photons together make 1 curl, where half the spin is converted to angular momentum
  oriented on the quark and the other half can still me separately measured. (I have a weak
  understanding of angular momentum and I'll learn if you can correct this idea thoughtfully)"
  "-> spin speed is realted to mass."

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16).

Words. Angular momentum is the amount of turning a thing carries. It comes in two kinds that add:
going round something (orbital), and the thing's own spin. Only the sum is kept. Both are counted in
units of hbar: going round comes in whole units, a particle's own spin is fixed for its kind (an
electron a half, a photon one) and only its direction changes.

Published facts used
  two spins j1 and j2 add to every value from their difference to their sum in whole steps (print's
      rule for adding angular momentum; a theory's structure that reproduces the counted lines of
      spectra; general knowledge, to verify)
  two photons are seen to make an electron and a positron together, 6085 pairs in one experiment
      (STAR, arXiv 1910.12400, its summary)
  the quarks' own spins carry about a third of a proton's half spin, 0.30 give or take 0.04 and 0.09;
      the rest is going round and the glue (HERMES, in arXiv hep-ex/0106021, its summary; a review,
      arXiv 2009.01291)
  a knot in a field of whole spin can carry a half, if it stays joined to its surroundings
      (Finkelstein and Rubinstein, Journal of Mathematical Physics 9, 1762, 1968, its abstract)
  neutrino weights: the heaviest at least 0.0500 eV, another at least 0.0087 eV, each under 0.45 eV
      (`neutrino_spin_weight_look.py`, with its sources)
  1 eV over h is 2.417989242e14 beats a second; hbar c = 197.3269804 MeV fm

Checks, written before the run
  A1  two spins of one add to 0, 1 or 2, and with any whole amount of going round the total is
      whole: no half comes out of two photons however the turning is shared between spin and going
      round. One thing of half spin alone always totals a half-odd number; two of them (a pair)
      total a whole number and can balance two photons
  A2  her rule of one beat for each turn makes the rate of turning go exactly in step with the
      weight: beats a second over weight is the same for an electron, a proton and a neutrino
  A3  one half spin at every weight: a twist with no weight at rest, going round a circle at the
      speed of light with half a unit, weighs hbar c over twice the radius; radius times weight is
      the same for all: 193 fm for an electron, 0.105 fm for a proton, 1.97 micrometers for a
      neutrino of 0.0500 eV and 11.3 micrometers for one of 0.0087 eV
  A4  coil carried round with a free neutrino's spin cannot be coil at its weight at rest: one coil
      is 6.93 MeV, more than ten million times the most a neutrino can weigh
  A5  a wheel with a fixed spin: the more it carries round, the slower it turns and the less energy
      the turning holds (the spin squared over twice what is carried); so of two neutrinos the
      lighter is the one joined to more, 5.7 times more for 0.0087 against 0.0500 eV
  A6  exact, on her 24 ways on: a step is the square root of 6 long in the lattice's units, and a
      step followed by the same step has no turn and no end turn: a straight run is a line

usage: python -B sandbox/spin_and_coil_look.py
"""
from __future__ import annotations

import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

HBARC = 197.3269804          # MeV fm
BEATS_PER_EV = 2.417989242e14
M_E, M_P = 0.51099895e6, 938.27208816e6   # eV
NU = (0.0500, 0.0087)        # eV, lower bounds
NU_MOST = 0.45               # eV
COIL = 6.9315e6              # eV

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def add_spins(j1, j2):
    out, j = [], abs(j1 - j2)
    while j <= j1 + j2:
        out.append(j)
        j += 1
    return out


def totals(spins, most_round=4):
    """Every total of the given spins and a whole amount of going round, up to most_round."""
    reach = {F(0)}
    for s in list(spins) + [None]:
        nxt = set()
        for j in reach:
            for add in (range(most_round + 1) if s is None else [s]):
                nxt.update(add_spins(j, F(add)))
        reach = nxt
    return sorted(reach)


# A1
half = F(1, 2)
two_photons = add_spins(F(1), F(1))
from_photons = totals([F(1), F(1)])
one_half = totals([half])
pair = totals([half, half])
check("A1", two_photons == [0, 1, 2] and all(j.denominator == 1 for j in from_photons)
      and all(j.denominator == 2 for j in one_half) and all(j.denominator == 1 for j in pair),
      f"two ones add to {[str(j) for j in two_photons]}; with going round, totals "
      + f"{[str(j) for j in from_photons][:4]}... all whole; one half alone {[str(j) for j in one_half][:3]}..."
      + f" never whole; a pair of halves {[str(j) for j in pair][:4]}... all whole")

# A2
rates = {"electron": M_E * BEATS_PER_EV, "proton": M_P * BEATS_PER_EV, "neutrino of 0.0500 eV": NU[0] * BEATS_PER_EV,
         "neutrino of 0.0087 eV": NU[1] * BEATS_PER_EV}
check("A2", abs(rates["electron"] / rates["neutrino of 0.0500 eV"] - M_E / NU[0]) < 1e-3,
      "beats a second: " + ", ".join(f"{k} {v:.3e}" for k, v in rates.items())
      + f"; an electron's over the neutrino's {rates['electron'] / rates['neutrino of 0.0500 eV']:.3e}, the ratio"
      + " of their weights")

# A3
radius = {"electron": HBARC * 1e6 / (2 * M_E), "proton": HBARC * 1e6 / (2 * M_P),
          "neutrino of 0.0500 eV": HBARC * 1e6 / (2 * NU[0]), "neutrino of 0.0087 eV": HBARC * 1e6 / (2 * NU[1])}
check("A3", abs(radius["electron"] - 193.08) < 0.01 and abs(radius["proton"] - 0.1052) < 1e-4
      and abs(radius["neutrino of 0.0500 eV"] / 1e9 - 1.973) < 1e-3 and abs(radius["neutrino of 0.0087 eV"] / 1e9 - 11.34) < 0.01,
      "radius for a half spin: " + ", ".join(
          f"{k} {v:.4g} fm" if v < 1e6 else f"{k} {v / 1e9:.3g} micrometers" for k, v in radius.items()))

# A4
check("A4", COIL / NU_MOST > 1e7,
      f"one coil over a neutrino's weight: {COIL / NU[0]:.3g} times 0.0500 eV, {COIL / NU_MOST:.3g} times the"
      + " most it can weigh")

# A5
check("A5", abs(NU[0] / NU[1] - 5.75) < 0.01,
      f"at one fixed spin the energy of turning goes as one over what is carried: the neutrino of {NU[1]} eV"
      + f" carries {NU[0] / NU[1]:.2f} times what the one of {NU[0]} eV does (or goes round a circle that much wider)")

# A6
straight = all(T.dot(v, v) == 6 and T.Z[(v, v)] == T.ONE for v in T.V)
check("A6", straight and len(T.V) == 24,
      f"each of the 24 steps has length squared 6 (length {math.sqrt(6):.4f}); a step repeated has no end turn")

print(f"\n{sum(held)} of {len(held)} checks held")
