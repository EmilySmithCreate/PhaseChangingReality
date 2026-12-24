"""T113: a steady release at one point of the face-diagonal web. Usage:

    python scripts/run_falloff.py configs/t113_walk_q100_r16.json

Writes results/<name>.csv and .meta.json and refuses to overwrite either (graphity/results.py). <name> is the
config file's name without .json, which is also what the cloud's run.sh expects.

Config keys:
    "rule"     "walk" (graphity.falloff.Walk) or "wave" (graphity.falloff.Wave)
    "radius"   the ball's radius in cube edges
    "ticks"    how many ticks to run; the source is on from tick 0 and the web starts empty
    "probes"   distances d at which the shell's mean is followed tick by tick
    "window_start"  the tick from which the wave's time means are taken (ignored by the walk)
    "series_every"  write every this-many-th tick of each probe's series (the arrival times use every tick)
  walk only:   "turn" (the share that forgets its heading each tick), "source" (amount a tick)
  wave only:   "kappa", "source_kind" ("steady": 1 every tick; "vibrating": sin(2 pi t / period)), "period"

Rows (column "kind"):
    profile  one for each distance d = 1 .. radius: n_points in the shell (distance rounding to d), and over
             that shell the mean, least and greatest "height". Walk: the amount on a point at the last tick.
             Wave: phi averaged over ticks window_start .. ticks - 1; "slope2" is the same average of the mean
             over a point's twelve links of (difference of phi across the link)^2 / (link length)^2.
    arrival  one for each probe: "final" (walk: the last tick's shell mean; wave: its mean over the window) and
             the first tick at which the shell mean exceeds 1e-12, half and nine tenths of "final" in size
             (t_first, t_half, t_90). Left blank for a vibrating source, where "final" is not a level.
    series   probe d, tick, the shell mean at that tick.
"""
import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

from graphity import __version__
from graphity import falloff
from graphity.results import ResultWriter, provenance

COLUMNS = ("kind", "d", "n_points", "height", "height_min", "height_max", "slope2", "final", "t_first", "t_half",
           "t_90", "tick", "value")


def _row(**kw):
    row = {c: "" for c in COLUMNS}
    row.update(kw)
    return row


def _first_at_least(series, level):
    hits = np.flatnonzero(np.abs(series) >= level)
    return int(hits[0]) + 1 if len(hits) else ""  # ticks elapsed


def main(config_path, out_dir="results"):
    config_path = Path(config_path)
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    name = config_path.stem
    if cfg.get("name", name) != name:
        raise ValueError("the config's name must be its file name without .json")
    rule = cfg["rule"]
    radius = int(cfg["radius"])
    ticks = int(cfg["ticks"])
    probes = [int(d) for d in cfg["probes"]]
    every = int(cfg.get("series_every", 1))
    if max(probes) > radius:
        raise ValueError("a probe lies outside the ball")

    started = time.time()
    extra = {}
    if rule == "walk":
        sim = falloff.Walk(radius, float(cfg["turn"]), float(cfg.get("source", 1.0)))
        extra["diffusion_constant_by_hand"] = (falloff.walk_diffusion_constant(sim.turn) if sim.turn > 0 else None)
    elif rule == "wave":
        kind = cfg["source_kind"]
        if kind == "steady":
            def source(t):
                return 1.0
        elif kind == "vibrating":
            period = float(cfg["period"])

            def source(t):
                return float(np.sin(2.0 * np.pi * t / period))
        else:
            raise ValueError(f"unknown source_kind {kind!r}")
        sim = falloff.Wave(radius, float(cfg["kappa"]), source)
        extra["wave_speed_by_hand"] = sim.speed
        window_start = int(cfg["window_start"])
        if not 0 <= window_start < ticks:
            raise ValueError("window_start must lie inside the run")
        phi_sum = np.zeros(sim.mask.shape)
        slope_sum = np.zeros(sim.mask.shape)
    else:
        raise ValueError(f"unknown rule {rule!r}")

    shells = falloff.shell_indices(sim.mask, sim.r, radius)
    series = {d: np.zeros(ticks) for d in probes}
    for t in range(ticks):
        sim.step()
        field = sim.total if rule == "walk" else sim.phi
        flat = field.ravel()
        for d in probes:
            series[d][t] = flat[shells[d]].mean()
        if rule == "wave" and t >= window_start:
            phi_sum += sim.phi
            slope_sum += sim.slope_squared()

    if rule == "walk":
        height = sim.total
        slope = None
        extra.update(injected=sim.injected, absorbed=sim.absorbed, inside=sim.amount_inside(),
                     count_residual=sim.amount_inside() + sim.absorbed - sim.injected)
        tail = max(1, ticks // 100)
        extra["relative_change_over_last_hundredth"] = {
            str(d): float(abs(series[d][-1] - series[d][-1 - tail]) / abs(series[d][-1])) if series[d][-1] else None
            for d in probes}
    else:
        n_window = ticks - window_start
        height = phi_sum / n_window
        slope = slope_sum / n_window

    meta = dict(config=cfg, package=__version__, python=platform.python_version(), numpy=np.__version__,
                points_in_ball=int(sim.mask.sum()), **extra, **provenance())
    with ResultWriter(name, meta, out_dir) as out:
        hflat = height.ravel()
        sflat = slope.ravel() if slope is not None else None
        for d in range(1, radius + 1):
            idx = shells[d]
            if len(idx) == 0:
                continue
            vals = hflat[idx]
            out.write(_row(kind="profile", d=d, n_points=len(idx), height=repr(float(vals.mean())),
                           height_min=repr(float(vals.min())), height_max=repr(float(vals.max())),
                           slope2=repr(float(sflat[idx].mean())) if sflat is not None else ""))
        for d in probes:
            s = series[d]
            vibrating = rule == "wave" and cfg["source_kind"] == "vibrating"
            if vibrating:
                out.write(_row(kind="arrival", d=d))
                continue
            final = float(s[-1]) if rule == "walk" else float(s[window_start:].mean())
            out.write(_row(kind="arrival", d=d, final=repr(final), t_first=_first_at_least(s, 1e-12 * abs(final)),
                           t_half=_first_at_least(s, 0.5 * abs(final)), t_90=_first_at_least(s, 0.9 * abs(final))))
        for d in probes:
            for t in range(every - 1, ticks, every):
                out.write(_row(kind="series", d=d, tick=t + 1, value=repr(float(series[d][t]))))
        out.meta["seconds"] = round(time.time() - started, 1)
    print(f"{name}: done in {time.time() - started:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1])
