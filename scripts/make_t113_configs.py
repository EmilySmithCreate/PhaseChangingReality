"""Write the 24 configs of T113 (PREREGISTRATION.md). Every setting is fixed here, before any run:

    python scripts/make_t113_configs.py

Four rules at six radii. Radii 16, 24, 32 and 48 run on the laptop; 64 runs in the cloud as a second
fitting size; 96 is held out (rule 14). It refuses to overwrite a config that exists.

How long each runs (by hand, written before the runs):
  walk   6 times the slowest mode's decay time of plain spreading in a ball, 6 * Re^2 / (pi^2 D), with
         D = (2 - turn) / (3 turn) and Re = R + 0.71 * sqrt(2) / turn (the ball's radius plus the usual
         allowance at an absorbing edge, 0.71 of the free path). What is left of the transient is then e^-6.
  wave   1.6 R / c ticks, c = sqrt(4 kappa), so that nothing reflected at the ball's edge has come back to
         any probe (all probes lie within R / 3, where the echo arrives at 1.67 R / c or later).
         The time means are taken over the last whole periods of 12 ticks that fit in the second half.
"""
import json
import math
from pathlib import Path

RADII = (16, 24, 32, 48, 64, 96)
PROBE_LADDER = (4, 6, 8, 12, 16, 24, 32, 48)
KAPPA = 0.2
PERIOD = 12
OUT = Path(__file__).resolve().parents[1] / "configs"


def walk_config(radius, turn):
    d = (2.0 - turn) / (3.0 * turn)
    r_e = radius + 0.71 * math.sqrt(2.0) / turn
    ticks = math.ceil(6.0 * r_e * r_e / (math.pi ** 2 * d))
    return dict(rule="walk", radius=radius, turn=turn, source=1.0, ticks=ticks,
                probes=[p for p in PROBE_LADDER if p <= radius // 2], series_every=max(1, ticks // 400))


def wave_config(radius, source_kind):
    c = math.sqrt(4.0 * KAPPA)
    ticks = math.floor(1.6 * radius / c)
    window = PERIOD * max(1, (ticks // 2) // PERIOD)
    cfg = dict(rule="wave", radius=radius, kappa=KAPPA, source_kind=source_kind, ticks=ticks,
               window_start=ticks - window, probes=[p for p in PROBE_LADDER if p <= radius // 3], series_every=1)
    if source_kind == "vibrating":
        cfg["period"] = PERIOD
    return cfg


def main():
    purpose = ("T113 (PREREGISTRATION.md, registered 24 December 2026 before any run): a steady release at one "
               "point of the face-diagonal web; how the height falls with distance and how long a change takes "
               "to arrive. Radius 96 is the held-out size.")
    made = []
    for radius in RADII:
        variants = {
            f"t113_walk_q100_r{radius:03d}": walk_config(radius, 1.0),
            f"t113_walk_q025_r{radius:03d}": walk_config(radius, 0.25),
            f"t113_wave_steady_r{radius:03d}": wave_config(radius, "steady"),
            f"t113_wave_vib_r{radius:03d}": wave_config(radius, "vibrating"),
        }
        for name, cfg in variants.items():
            path = OUT / f"{name}.json"
            if path.exists():
                raise FileExistsError(f"{path} exists; configs are not overwritten")
            full = dict(name=name, _purpose=purpose, **cfg)
            path.write_text(json.dumps(full, indent=2) + "\n", encoding="utf-8", newline="\n")
            made.append((name, cfg["ticks"], cfg["probes"]))
    for name, ticks, probes in made:
        print(f"{name}: {ticks} ticks, probes {probes}")


if __name__ == "__main__":
    main()
