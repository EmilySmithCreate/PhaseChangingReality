"""The reader of T113 (PREREGISTRATION.md): falloff slope, arrival slope and their verdict words for every
T113 result found. Usage:

    python scripts/analyse_t113.py [results_dir]

It only reads. Every choice here is the registered one: the falloff is the least-squares slope of log height
against log distance over 4 <= d <= R/2 (walk, after dividing by 1 - d / Re) or 4 <= d <= R/3 (wave); the
arrival is the slope of log t_half against log distance over the probes.
"""
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

RULES = ("walk_q100", "walk_q025", "wave_steady", "wave_vib")


def slope(xs, ys):
    if len(xs) < 2:
        return None
    return float(np.polyfit(np.log(np.asarray(xs, float)), np.log(np.asarray(ys, float)), 1)[0])


def falloff_word(s):
    if s is None:
        return "NOT READ"
    if abs(s + 1.0) <= 0.10:
        return "ONE OVER DISTANCE"
    if abs(s + 2.0) <= 0.20:
        return "LIKE A LAMP"
    return "OTHER"


def arrival_word(s):
    if s is None:
        return "NOT READ"
    if abs(s - 1.0) <= 0.15:
        return "AT A FIXED SPEED"
    if abs(s - 2.0) <= 0.30:
        return "SPREADS SLOWLY"
    return "OTHER"


def read_one(csv_path):
    cfg = json.loads(csv_path.with_suffix(".meta.json").read_text(encoding="utf-8"))["config"]
    rows = list(csv.DictReader(csv_path.open(newline="")))
    radius = cfg["radius"]
    walk = cfg["rule"] == "walk"
    vib = (not walk) and cfg["source_kind"] == "vibrating"
    if walk:
        q = cfg["turn"]
        r_e = radius + 0.71 * math.sqrt(2.0) / q
        d_hi = radius / 2.0
    else:
        d_hi = radius / 3.0
    ds, hs = [], []
    for r in rows:
        if r["kind"] != "profile":
            continue
        d = int(r["d"])
        if not 4 <= d <= d_hi:
            continue
        h = float(r["slope2"]) if vib else float(r["height"])
        if walk:
            h /= 1.0 - d / r_e
        ds.append(d)
        hs.append(h)
    out = dict(radius=radius, falloff=slope(ds, hs), n_distances=len(ds))
    if not vib and ds:
        out["d_times_height"] = float(np.mean([d * h for d, h in zip(ds, hs)]))
    pd, pt = [], []
    for r in rows:
        if r["kind"] == "arrival" and r["t_half"] != "":
            pd.append(int(r["d"]))
            pt.append(int(r["t_half"]))
    out["arrival"] = slope(pd, pt) if not vib else None
    if pd and not vib:
        if walk:
            dc = (2.0 - q) / (3.0 * q)
            out["t_half_D_over_d2"] = float(np.mean([t * dc / (d * d) for d, t in zip(pd, pt)]))
        else:
            out["d_over_t_half"] = float(np.mean([d / t for d, t in zip(pd, pt)]))
    return out


def main(results_dir="results"):
    results_dir = Path(results_dir)
    for rule in RULES:
        print(f"== {rule}")
        for path in sorted(results_dir.glob(f"t113_{rule}_r*.csv")):
            o = read_one(path)
            f, a = o["falloff"], o["arrival"]
            extra = "  ".join(f"{k} = {o[k]:.4f}" for k in ("d_times_height", "t_half_D_over_d2", "d_over_t_half")
                              if k in o)
            print(f"  R = {o['radius']:3d}  falloff {f if f is None else round(f, 4)} over {o['n_distances']} "
                  f"distances: {falloff_word(f)};  arrival {a if a is None else round(a, 4)}: {arrival_word(a)}"
                  f"  [{extra}]")


if __name__ == "__main__":
    main(*sys.argv[1:])
