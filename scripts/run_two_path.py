"""T115: two routes to one point under her arrow rule. Usage:

    python scripts/run_two_path.py configs/t115_two_path_m010.json

Writes results/<name>.csv and .meta.json and refuses to overwrite either (graphity/results.py). <name> is the
config file's name without .json. Exact arithmetic; nothing is random, so there are no seeds.

Config keys:
    "m"                 the slow pulse's full period, in shortest waves
    "versions"          the crowd sizes to run: 1 (the control), 2 (her two strings, the scored case), more (read
                        beside)
    "base_pulses"       the mean route, in slow pulses, before the offsets (a whole number)
    "offsets_pulses"    how far the screen is moved back from there, in slow pulses, one row for each
    "samples_per_wave"  samples of the route difference for each shortest wave

One row for each (versions, offset); the columns are those of graphity.two_path.read, with the setting in front.
"""
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

from graphity import __version__
from graphity import two_path
from graphity.results import ResultWriter, provenance


def main(path):
    cfg = json.loads(Path(path).read_text())
    name = Path(path).stem
    if cfg.get("name") != name:
        raise ValueError("the config's name must be its file name without .json")
    m = int(cfg["m"])
    base = int(cfg["base_pulses"])
    started = time.time()
    meta = {"config": cfg, "config_path": str(path), "graphity_version": __version__,
            "numpy_version": np.__version__, "python": platform.python_version(),
            "shortest_wave_cube_edges": float(two_path.SHORTEST_WAVE), **provenance()}
    with ResultWriter(name, meta) as out:
        for n_versions in cfg["versions"]:
            for offset in cfg["offsets_pulses"]:
                row = {"m": m, "versions": int(n_versions), "offset_pulses": float(offset),
                       "window_pulses": two_path.window_pulses(n_versions)}
                row.update(two_path.read(m, int(n_versions), base + float(offset),
                                         int(cfg["samples_per_wave"])))
                out.write(row)
        meta["seconds"] = round(time.time() - started, 3)
    print(f"wrote results/{name}.csv")


if __name__ == "__main__":
    main(sys.argv[1])
