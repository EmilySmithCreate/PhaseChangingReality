"""Gravity acting on a matter wave: a sandbox look (30 December 2026, UTC; ours; nothing registered).

WHY. Her words of 30 December (notebook), in answer to "which wave did you mean": "I don't know, I think I
was saying we need to account for both and how they might interact. That gravity impacts matter waves when
either moves/changes in certain ways". And hers of 24 December, standing: "what slows clocks?
vibration/quarks moving back and forward and around the box diagonals. vibration is slower on tighter
links. vibration is the clock. near mass = tighter links".

WHAT THIS DOES. Arithmetic on published numbers. No ring and no rule of hers is read or tested.

  A  Reproduce (rule 2). The published size of gravity's shift of a neutron's matter wave, for the seven
     rows of table 2 of Abele and Leeb's review (arXiv:1207.2953, read in its own text), from
         shift = 2 pi x wavelength x (neutron mass / Planck's constant)^2 x g x area between the two paths
     and, for the first measurement, from the 1975 paper's own formula (Colella, Overhauser and Werner,
     Phys. Rev. Lett. 34, 1472, read in its own text: wavelength 1.445 angstrom, a = 0.2 cm, d = 3.5 cm,
     "predicts 59.6"). Beside each: what was measured, as the review's table gives it.
  B  The same number three ways. (i) The formula. (ii) The wave is longer on the upper path (it has
     climbed, so it is slower): the change of its count of waves along the path. (iii) An inner ticking at
     weight over Planck's constant, times the fraction by which clocks at the two heights differ (g x height
     / c^2), times the time spent in the arm. (iii) is one published reading (Mueller, Peters and Chu,
     Nature 463, 926, 2010) and is argued against in print (Wolf and others, Class. Quantum Grav. 28,
     145017, 2011: for atoms in free fall the two paths' inner ticks come out equal and the shift arises
     elsewhere); both are read here in abstracts and in the review's one sentence only. The equality of the
     three as NUMBERS, for this apparatus, is algebra and is what is checked.
  C  The other direction: how much gravity one neutron makes, against the smallest mass whose pull has been
     measured (two gold balls of about 90 mg; Westphal and others, Nature 591, 225, 2021, read in a search
     excerpt).

NOT READ, so marked where used: g at the two reactors (9.80 m/s^2 is used; the standard value is 9.80665);
which planes of the silicon crystal the 1975 experiment used (the (220) planes are OUR assumption; the
review names (220) and (440) for the 1997 experiment) and silicon's lattice spacing, 5.431 angstrom (from
memory, to verify); the neutron's mass in kilograms to its last digits (from memory, to verify).

CHECKS WRITTEN BEFORE THE FIRST RUN (each already done by hand, so these check the arithmetic and are not
predictions):
  W1  The review's "theory" column comes back within 0.1 radian on all seven rows.
  W2  The 1975 paper's own formula, with its wavelength, a and d and the (220) planes, gives its printed
      59.6 within 0.1.
  W3  The three ways of part B agree to one part in 10^12.
  W4  For the 1975 apparatus with its two paths 1 cm apart in height, the neutron ticks about 10^19 times in
      the arm and the two paths differ by 9 to 10 ticks.
  W5  One neutron's own slowing of clocks at 1 angstrom is under 10^-43, and 90 mg is more than 10^22
      neutrons.

Usage: python sandbox/wave_gravity_look.py
"""
from __future__ import annotations

import math

H = 6.62607015e-34          # Planck's constant, J s (exact by definition)
C = 299792458.0             # speed of light, m/s (exact by definition)
M_N = 1.67492750e-27        # neutron mass, kg (from memory, to verify; nine digits are not needed)
G_NEWTON = 6.67430e-11      # Newton's constant (from memory, to verify)
G_LOCAL = 9.80              # m/s^2; the reactors' own values were not read
A_SILICON = 5.431e-10       # silicon's lattice spacing, m (from memory, to verify)
ANGSTROM = 1e-10
CM2 = 1e-4

# Table 2 of arXiv:1207.2953 as read: (label, wavelength in angstrom, area in cm^2, theory, measured, error).
# The table's column head says nm; the 1975 paper itself says 1.445 angstrom, so angstrom is used.
# The second row's area is printed "10152" in the extracted text and is read as 10.152.
ROWS = [
    ("1975, first measurement", 1.445, 10.52, 59.8, 54.3, 2.0),
    ("1980, second crystal", 1.419, 10.152, 56.7, 54.2, 0.1),
    ("1980, shorter wave", 1.060, 7.332, 30.6, 28.4, 0.1),
    ("1988, bending measured apart", 1.417, 10.132, 56.50, 56.03, 0.03),
    ("1997, skew crystal, (440)", 1.078, 12.016, 50.97, 49.45, 0.05),
    ("1997, skew crystal, (220)", 2.1440, 11.921, 100.57, 97.58, 0.10),
    ("1997, large crystal, (440)", 1.8796, 30.26, 223.80, 223.38, 0.30),
]

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


def shift_formula(wavelength: float, area: float) -> float:
    """Gravity's shift of the wave, in radians, for two paths enclosing `area` (upright)."""
    return 2.0 * math.pi * wavelength * (M_N / H) ** 2 * G_LOCAL * area


def part_a() -> None:
    print("A. The published size of the shift, and what was measured (radians)")
    print(f"   {'run':32s} {'ours':>8s} {'review':>8s} {'measured':>9s} {'measured/theory':>16s}")
    worst = 0.0
    for label, lam, area, theory, measured, err in ROWS:
        ours = shift_formula(lam * ANGSTROM, area * CM2)
        worst = max(worst, abs(ours - theory))
        print(f"   {label:32s} {ours:8.2f} {theory:8.2f} {measured:6.2f}+-{err:<4.2f} {measured / theory:10.3f}")
    check("W1", worst < 0.1, f"largest difference from the review's theory column {worst:.3f} rad")

    # The 1975 paper's own formula: q = 4 pi lambda g M^2 d (d + a cos(theta)) tan(theta) / h^2.
    lam = 1.445 * ANGSTROM
    spacing_220 = A_SILICON / math.sqrt(8.0)
    theta = math.asin(lam / (2.0 * spacing_220))
    a, d = 0.2e-2, 3.5e-2
    q_paper = 4.0 * math.pi * lam * G_LOCAL * (M_N / H) ** 2 * d * (d + a * math.cos(theta)) * math.tan(theta)
    area_paper = 2.0 * d * (d + a * math.cos(theta)) * math.tan(theta)
    print(f"   The 1975 formula: Bragg angle {math.degrees(theta):.2f} degrees on the (220) planes (ours, assumed);")
    print(f"     area between the paths {area_paper / CM2:.2f} cm^2; shift {q_paper:.2f} (the paper prints 59.6)")
    check("W2", abs(q_paper - 59.6) < 0.1, f"{q_paper:.2f} against the paper's 59.6")
    print()


def part_b() -> None:
    print("B. The same number three ways, for the 1975 apparatus (wavelength 1.445 angstrom, 10.52 cm^2)")
    lam = 1.445 * ANGSTROM
    area = 10.52 * CM2
    height = 1.0e-2                      # the two paths 1 cm apart in height (illustrative)
    path = area / height                 # so the level stretch is this long
    hbar = H / (2.0 * math.pi)

    way1 = shift_formula(lam, area)

    # (ii) The wave on the upper path: energy kept, so its wave number drops by m^2 g height / (hbar^2 k).
    k = 2.0 * math.pi / lam
    dk = M_N ** 2 * G_LOCAL * height / (hbar ** 2 * k)
    way2 = dk * path

    # (iii) Inner ticking at weight over Planck's constant; clocks differ by g height / c^2; time in the arm.
    tick_rate = M_N * C ** 2 / H
    speed = H / (M_N * lam)
    time_in_arm = path / speed
    ticks = tick_rate * time_in_arm
    fraction = G_LOCAL * height / C ** 2
    ticks_apart = ticks * fraction
    way3 = 2.0 * math.pi * ticks_apart

    print(f"   (i)   the formula:                                   {way1:.6f} rad")
    print(f"   (ii)  waves lost on the upper path:                  {way2:.6f} rad")
    print(f"   (iii) inner ticks x clocks' difference x time:        {way3:.6f} rad")
    spread = max(way1, way2, way3) - min(way1, way2, way3)
    check("W3", spread / way1 < 1e-12, f"the three differ by {spread / way1:.1e} of the shift")
    print(f"   The pieces of (iii): ticking {tick_rate:.4e} a second; speed {speed:.1f} m/s;")
    print(f"     time in the arm {time_in_arm:.4e} s; ticks in the arm {ticks:.3e};")
    print(f"     clocks 1 cm apart in height differ by {fraction:.4e}; ticks apart {ticks_apart:.3f}")
    check("W4", 9.0 < ticks_apart < 10.0 and 3e18 < ticks < 3e19,
          f"{ticks_apart:.2f} ticks apart out of {ticks:.2e}")
    print(f"   If the clock ran at twice that rate (the trembling motion's rate; general knowledge, to")
    print(f"     verify) the same count would give {2 * way3:.1f} rad, against 54 to 56 measured at this size.")
    print()


def part_c() -> None:
    print("C. The other direction: the gravity a matter wave makes")
    r = 1.0 * ANGSTROM
    own = G_NEWTON * M_N / (r * C ** 2)
    earth_surface = G_LOCAL * 6.371e6 / C ** 2     # g R / c^2, Earth's radius from memory
    neutrons_in_90mg = 90e-6 / M_N
    print(f"   One neutron slows clocks 1 angstrom away by {own:.3e}")
    print(f"   The Earth slows clocks at its surface by about {earth_surface:.2e} (g R / c^2; radius from memory)")
    print(f"   The smallest mass whose pull has been measured, 90 mg, is {neutrons_in_90mg:.2e} neutrons")
    check("W5", own < 1e-43 and neutrons_in_90mg > 1e22,
          f"{own:.2e} and {neutrons_in_90mg:.2e}")
    print()


def main() -> None:
    print("Gravity acting on a matter wave: a look (30 December 2026, UTC; ours; arithmetic on published numbers)")
    print()
    part_a()
    part_b()
    part_c()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held. They check arithmetic; none is a prediction.")


if __name__ == "__main__":
    main()
