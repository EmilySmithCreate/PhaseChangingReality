"""Can a spin weigh the small amount measured for a neutrino? A look (sandbox).

Her words of 2 January 2027 (as typed; the first two sentences are a line of ours that she quotes):
  "A neutrino with no curl at all has no half spin by your rule, and its half spin is measured. So the
  curl stays, weighing nothing. -> can a spin wigh that minor ammount measured? could it have a small
  effect on the diagonal swings?"

Ours, unaudited, exploratory. Arithmetic on measured numbers, and one exact check on the lattice. It
can show what a weight from spin would have to face; it cannot show that a spin weighs anything.

Numbers used, and where each is from
  - A neutrino's weight is below 0.45 eV (KATRIN, 2025, at 90 in 100 confidence; seen in summary
    2 January 2027).
  - The three neutrinos differ in weight: the differences of the squares of their weights are about
    7.5e-5 and 2.5e-3 eV squared (neutrino oscillations; the NuFIT 6.0 fit of 2024 gives 7.49e-5 and
    2.513e-3; seen in a search summary 2 January 2027, the paper not opened). So the heaviest weighs at
    least 0.050 eV and another at least 0.0087 eV.
  - A photon carries a whole spin and weighs less than 1e-18 eV (the Particle Data Group's limit of
    long standing; later editions list stronger ones; seen in a search summary, the listing not opened).
  - Her bookkeeping: one part is 0.4332 MeV; a curl with x thirds left weighs x squared parts.
  - Her rule of 2 January: mass vibrates, one beat for each turn of the arrow; the pace is print's,
    weight over Planck's constant.
  - Print's picture of a half spin as a circling at the particle's own beat (Schroedinger, 1930;
    Hestenes's reading of it, which is not standard physics; seen in summary): the circle's radius is
    Planck's constant over 4 pi, divided by weight times the speed of light.

Checks, written before the run
  N1  the measured window, 0.050 to 0.45 eV, is 1.2e-7 to 1.0e-6 of a part
  N2  on her ladder that is a curl with 3.4e-4 to 1.0e-3 of a third left: the square makes a curl that
      is nearly cancelled weigh almost nothing
  N3  by her beat rule a neutrino at the window's floor beats 1.2e13 times a second, about ten million
      times slower than an electron
  N4  in print's picture the same half spin sits on a circle about 2 micrometers in radius for that
      neutrino and 193 fm for an electron: weight times radius is the same for both, so the lighter
      the particle, the wider and slower its circle
  N5  one fixed weight for a half spin cannot be a neutrino's whole weight: three neutrinos with the
      same half spin have three different weights (a measurement), and a photon's whole spin weighs
      under 1e-17 of the lightest allowed weight of the heaviest neutrino
  N6  under her mirror rule (every twist turned the other way, every coil of the other hand) a
      neutrino's twists, two thirds each way, come back as the same pair; and the record's ring for a
      neutrino, four wide bends, is its own mirror image up to a turn of the cube. So her bookkeeping
      alone does not tell a neutrino from its antiparticle.

usage: python -B sandbox/neutrino_spin_weight_look.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

PART_EV = 6.9315e6 / 16          # one part, in eV (a coil is 6.9315 MeV)
ELECTRON_EV = 0.51099895e6
H_EV_S = 4.135667696e-15         # Planck's constant, eV s
HBARC_EV_M = 197.3269804e-9      # Planck's constant over 2 pi, times the speed of light, eV m
KATRIN = 0.45                    # eV, upper limit
DM21, DM31 = 7.5e-5, 2.5e-3      # eV squared, rounded from NuFIT 6.0
PHOTON_LIMIT = 1e-18             # eV

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'FAILED'}: {text}")


floor = math.sqrt(DM31)
second = math.sqrt(DM21)
print(f"the heaviest neutrino weighs at least {floor:.4f} eV; another at least {second:.4f} eV; "
      f"each is below {KATRIN} eV")

# N1
lo, hi = floor / PART_EV, KATRIN / PART_EV
check("N1", 1.1e-7 < lo < 1.2e-7 and 1.0e-6 < hi < 1.1e-6,
      f"{floor:.3f} to {KATRIN} eV is {lo:.3g} to {hi:.3g} of a part")

# N2
xlo, xhi = math.sqrt(lo), math.sqrt(hi)
check("N2", 3.3e-4 < xlo < 3.5e-4 and 1.0e-3 < xhi < 1.1e-3,
      f"a curl with {xlo:.3g} to {xhi:.3g} of a third left weighs that much")

# N3
beat_nu, beat_e = floor / H_EV_S, ELECTRON_EV / H_EV_S
check("N3", 1.1e13 < beat_nu < 1.3e13 and 0.9e7 < beat_e / beat_nu < 1.1e7,
      f"{beat_nu:.3g} beats a second at {floor:.3f} eV; an electron {beat_e:.4g}; "
      f"{beat_e / beat_nu:.3g} times slower")

# N4
r_nu, r_e = HBARC_EV_M / (2 * floor), HBARC_EV_M / (2 * ELECTRON_EV)
same = abs(floor * r_nu - ELECTRON_EV * r_e) < 1e-18
check("N4", same and 1.9e-6 < r_nu < 2.0e-6 and 1.92e-13 < r_e < 1.94e-13,
      f"radius {r_nu * 1e6:.2f} micrometers at {floor:.3f} eV and {r_e * 1e15:.1f} fm for an electron; "
      f"weight times radius is the same for both")

# N5
m1 = 0.0
m2, m3 = math.sqrt(m1 ** 2 + DM21), math.sqrt(m1 ** 2 + DM31)
three_differ = len({round(m, 6) for m in (m1, m2, m3)}) == 3
check("N5", three_differ and PHOTON_LIMIT / floor < 1e-16,
      f"with the lightest at nothing the three weigh {m1:.4f}, {m2:.4f} and {m3:.4f} eV: three weights, "
      f"one half spin; a photon's whole spin weighs under {PHOTON_LIMIT / floor:.0e} of {floor:.3f} eV")

# N6: the mirror of her bookkeeping's neutrino, and of the record's ring of four wide bends
twists = (2, -2)
mirrored = tuple(sorted(-t for t in twists))
U = (2, 1, 1)
four = None
for a in T.V:
    for b in T.V:
        for c in T.V:
            r = [U, a, b, c]
            pts, end = T.points_of(r)
            if end == (0, 0, 0) and len(set(pts)) == 4 and all(T.dot(x, y) == -1 for x, y in T.turns_of(r)):
                four = four or r
assert four is not None and T.closes_as_tape(four)


def same_ring(p, q):
    """True when q is p started at another step, run either way round."""
    n = len(p)
    ways = [q[i:] + q[:i] for i in range(n)]
    back = [T.neg(s) for s in reversed(q)]
    ways += [back[i:] + back[:i] for i in range(n)]
    return any(list(p) == list(w) for w in ways)


image = [(-s[0], s[1], s[2]) for s in four]                     # a mirror through a plane of points
hands = [T.WAY[(x, y)][2] for x, y in T.turns_of(four)]
hands_image = [T.WAY[(x, y)][2] for x, y in T.turns_of(image)]
own_image = any(same_ring(four, [T.apply(R, s) for s in image]) for R in T.ROTS)
check("N6", mirrored == tuple(sorted(twists)) and own_image and hands_image == [-h for h in hands],
      f"twists {twists} mirrored are {mirrored}: the same pair; the ring of four wide bends (hands {hands}) "
      f"has the mirror image with hands {hands_image}, which a turn of the cube carries onto the ring itself")

print(f"\n{sum(held)} of {len(held)} checks held")
sys.exit(0 if all(held) else 1)
