"""T116: two openings on the web under the second arrow rule. Usage:

    python scripts/run_arrow_web_slits.py configs/t116_slits_box_x_l24.json

Writes results/<name>.csv and .meta.json and refuses to overwrite either (graphity/results.py). <name> is the
config file's name without .json. Exact arithmetic; nothing is random, so there are no seeds.

Config keys:
    "web"         which steps the links are: "cube" (the six cube edges: the published node, the control),
                  "face" (the twelve face diagonals) or "box" (the twenty-four diagonals of a box two by one by one)
    "wavelength"  the wave's length in cube edges (every length of the layout is a fixed multiple of it)
    "direction"   "x" (the wave travels along a cube edge) or "xy" (along a face diagonal)

Two runs for each config: both openings open, and one opening open (the other alone is its exact mirror image).
One row for each screen distance; the columns are those of graphity.arrow_web.read_screens with the setting in
front.
"""
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

from graphity import __version__
from graphity import arrow_web as aw
from graphity.results import ResultWriter, provenance


def main(path):
    cfg = json.loads(Path(path).read_text())
    name = Path(path).stem
    if cfg.get("name") != name:
        raise ValueError("the config's name must be its file name without .json")
    web, lam, direction = cfg["web"], int(cfg["wavelength"]), cfg["direction"]
    started = time.time()
    meta = {"config": cfg, "config_path": str(path), "graphity_version": __version__,
            "numpy_version": np.__version__, "python": platform.python_version(), **provenance()}
    with ResultWriter(name, meta) as out:
        lay, slab, e_both, info = aw.run_wall(web, lam, direction, True, True)
        _, _, e_one, _ = aw.run_wall(web, lam, direction, True, False)
        for row in aw.read_screens(lay, slab, e_one, e_both):
            full = {"web": web, "wavelength": lam, "direction": direction, "ticks": info["ticks"],
                    "speed_cube_edges_per_tick": info["speed"], "points_in_slab": info["points"]}
            full.update(row)
            out.write(full)
        meta["dims"] = [int(x) for x in info["dims"]]
        meta["seconds"] = round(time.time() - started, 1)
    print(f"wrote results/{name}.csv in {meta['seconds']} s")


if __name__ == "__main__":
    main(sys.argv[1])
