"""T115's reader: the registered words, by the letter (PREREGISTRATION.md, T115). Usage:

    python scripts/analyse_t115.py results/t115_two_path_m010.csv [more csv files]

For each file: a table of the visibilities at each offset, and for the scored case (two versions) the word.
The thresholds are the registered ones and are fixed here, not read from a config.
"""
import csv
import sys
from pathlib import Path

STANDARD_AT_LEAST = 0.98      # v_pulse at every offset
DEPENDS_SPREAD = 0.10         # greatest v_pulse less least v_pulse
CARRIER_ONLY_BELOW = 0.02     # |v_pulse| at every offset
WRONG_SPACING_AT_LEAST = 0.50


def word(rows):
    """The registered word for one crowd size from its rows (one for each offset)."""
    v = [float(r["v_pulse"]) for r in rows]
    if min(v) >= STANDARD_AT_LEAST:
        return "STANDARD AT THE SLOW PULSE"
    if max(v) - min(v) > DEPENDS_SPREAD:
        return "DEPENDS ON DISTANCE"
    if max(abs(x) for x in v) < CARRIER_ONLY_BELOW:
        other = [abs(float(r["v_largest_slow"])) for r in rows]
        spacing = {round(float(r["largest_slow_spacing_pulses"]), 6) for r in rows}
        if min(other) >= WRONG_SPACING_AT_LEAST and len(spacing) == 1 and spacing != {1.0}:
            return "WRONG SPACING"
        return "CARRIER ONLY"
    return "MIXED"


def main(paths):
    for path in paths:
        rows = list(csv.DictReader(Path(path).open()))
        print(f"\n{path}")
        for n_versions in sorted({int(r["versions"]) for r in rows}):
            mine = sorted((r for r in rows if int(r["versions"]) == n_versions),
                          key=lambda r: float(r["offset_pulses"]))
            scored = " (scored)" if n_versions == 2 else " (control)" if n_versions == 1 else " (read beside)"
            print(f"  versions {n_versions}{scored}: {word(mine)}")
            print("    offset   v_pulse  v_double   v_half  largest slow (spacing)   carrier: loosest, mid, tightest")
            for r in mine:
                print(f"    {float(r['offset_pulses']):6.4f}  {float(r['v_pulse']):+8.5f}  "
                      f"{float(r['v_double']):+8.5f} {float(r['v_half']):+8.5f}  "
                      f"{float(r['v_largest_slow']):+8.5f} ({float(r['largest_slow_spacing_pulses']):.4f})      "
                      f"{float(r['v_carrier_loosest']):+.5f} {float(r['v_carrier_mid']):+.5f} "
                      f"{float(r['v_carrier_tightest']):+.5f}")


if __name__ == "__main__":
    main(sys.argv[1:])
