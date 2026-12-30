"""T116's reader: the registered words, by the letter (PREREGISTRATION.md, T116). Usage:

    python scripts/analyse_t116.py results/t116_slits_cube_x_l24.csv [more csv files]

For each file: the readings at each screen distance and the word. The thresholds are the registered ones and
are fixed here, not read from a config.
"""
import csv
import sys
from pathlib import Path

STANDARD_AT_LEAST = 0.90      # v_wave at every screen distance
LENGTH_WITHIN = 0.05          # and the best-fitting wave length within this of the wave's own, at every one
DEPENDS_SPREAD = 0.10         # greatest v_wave less least v_wave
NO_STRIPES_BELOW = 0.10       # |v_wave| at every screen distance
EDGE = 1e-9                   # rounding allowed at the two limits that count as inside


def word(rows):
    """The registered word for one config from its rows (one for each screen distance)."""
    v = [float(r["v_wave"]) for r in rows]
    length = [abs(float(r["best_length_over_lam"]) - 1.0) for r in rows]
    # Both limits count as inside, as the registration's words say. In binary arithmetic abs(1.05 - 1.0) comes
    # out a hair above 0.05, so a hair (EDGE) is allowed (the outside review of 27 December 2026, 1.11; no
    # saved word changes).
    if min(v) >= STANDARD_AT_LEAST - EDGE and max(length) <= LENGTH_WITHIN + EDGE:
        return "STANDARD AT THE WAVE'S OWN LENGTH"
    if max(v) - min(v) > DEPENDS_SPREAD:
        return "DEPENDS ON DISTANCE"
    if max(abs(x) for x in v) < NO_STRIPES_BELOW:
        return "NO STRIPES"
    return "MIXED"


def main(paths):
    for path in paths:
        rows = sorted(csv.DictReader(Path(path).open()), key=lambda r: float(r["screen_wavelengths"]))
        r0 = rows[0]
        print(f"\n{path}\n  web {r0['web']}, wave {r0['wavelength']} cube edges, along {r0['direction']}, "
              f"{r0['ticks']} ticks, {r0['points_in_slab']} points: {word(rows)}")
        print("    screen (waves)  points   v_wave   v_sine  best length  v there  dimmest/brightest  both less sum")
        for r in rows:
            print(f"    {float(r['screen_wavelengths']):6.1f}        {int(r['points']):6d}  {float(r['v_wave']):+8.4f} "
                  f"{float(r['v_sine']):+8.4f}   {float(r['best_length_over_lam']):8.3f}  {float(r['v_at_best']):7.4f}"
                  f"       {float(r['dimmest_over_brightest']):8.4f}       {float(r['both_less_sum']):8.4f}")


if __name__ == "__main__":
    main(sys.argv[1:])
