"""A look (sandbox; no registration, can kill but not crown): is the edge of the ball why T113's walks read
OTHER on arrival?

T113's laptop sizes (radii 16 to 48, read 24 December 2026): both walks' arrival slope came out between 1.2
and 1.6, where we had written SPREADS SLOWLY (a slope of 2) by hand. Two causes to tell apart:
  A. the edge: the ball swallows what reaches it, so the final height at distance d is lower than in endless
     space by the factor (1 - d / Re), and half of a lower final height is reached sooner, the more so the
     nearer the probe is to the edge. The walk still spreads like heat.
  B. the walk on this web does not spread like heat at these distances.

The exact test: heat spreading from a steady point source in a ball whose edge at Re swallows has a closed
form (general knowledge, the standard series for the heat equation in a ball; derived here, to verify against
a textbook):
    u(r, t) / u(r, final) = 1 - (2 / pi) * sum_n sin(n pi rho) exp(-n^2 pi^2 tau) / n / (1 - rho),
    rho = r / Re,  tau = D t / Re^2,  D = (2 - q) / (3 q),  Re = R + 0.71 root 2 / q  (as registered).
Its half-way time is compared with the measured t_half at every probe of the eight walk runs.

EXPECTATIONS, written before computing:
  E1. If A: at turn 1 the formula's t_half is within 5 % or 2 ticks of the measured one at every probe with
      d >= 8, at all four radii.
  E2. If A: at turn 0.25 (5.7 cube edges between turns) within 15 % or 2 ticks at every probe with d >= 16.
  E3. If A: the formula's slope of log t_half against log d over the registered probes is within 0.05 of
      the measured slope in at least 6 of the 8 runs.
  E4. In endless space (Re very large) the formula gives t_half D / d^2 = 1.10 and a slope of 2.
If E1 or E3 fails, cause B is not excluded and the walk itself needs a look.

Run: python sandbox/walk_arrival_edge_look.py  (reads results/t113_walk_*.csv; writes
sandbox/out/walk_arrival_edge_look_run2.txt, never overwritten).

RUN 1 (kept, sandbox/out/walk_arrival_edge_look_run1.txt): E1 HELD, E2 HELD, E3 FAILED (4 of 8), E4 FAILED.
E4's failure was this file's arithmetic, not the formula: it asked for Re = 1,000,000 with a sum of 6,000
terms, which needs about 80,000 terms at d = 4, so the search for the half-way time stopped at its floor.
CHANGED FOR RUN 2, after seeing run 1, and only this: E4 is computed at Re = 4,000, where 6,000 terms are
enough, and passes if t_half D / d^2 is within 0.03 of 1.10 and the slope within 0.02 of 2 (the edge at
4,000 still takes about 1 %). E1 to E3 and everything they use are untouched.

CORRECTION, 27 December 2026 (the outside review of that date, 1.17; docs/handoffs/REVIEW_RESPONSE_2026-12-27.md).
Checked by reading this file and both saved outputs, and one line of arithmetic:
  * The record wrote that the edge formula "fits every size from 48 up". The saved output does not say
    that: at turn 0.25, radius 48, the measured slope is 1.6124 and the formula's 1.5577, 0.0547 apart, over
    this look's own mark of 0.05. E3 stands as it was read, FAILED at 4 of 8.
  * Run 1's failed E4 was not only too few terms. `tau_half` starts its search at 1e-9, and the right
    answer for d = 4 at Re = 1,000,000 is about 1.76e-11 (1.099 * 16 / 1e12), below that floor; run 1's
    62.5, 15.6, 3.9, 0.98 are the floor itself. More terms alone would not have mended it. Endless space
    needs no large ball: the answer there is the plain closed form, t_half D / d^2 = 1.099.
  * Run 2's E4 was written after run 1 had been seen (said above). It is a fair repair of the arithmetic
    and it is evidence gathered after the result: keep it apart from E1 to E3.
  * A trap for anyone who runs this again: the loop in `main` reads every `results/t113_walk_*.csv`. There
    were 8 when it ran and there are 12 now (the four cloud runs), while the last lines still ask for "at
    least 6". A fresh run would score twelve runs against the mark written for eight, and it would also
    stop at once, since the output name is fixed at run 2. The eight laptop runs are the set E3 was
    written for.
The code is as run.
"""
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"
OUT = HERE / "out" / "walk_arrival_edge_look_run2.txt"

N_TERMS = 6000
_n = np.arange(1, N_TERMS + 1, dtype=float)


def fraction(rho, tau):
    s = np.sum(np.sin(_n * math.pi * rho) * np.exp(-_n * _n * math.pi * math.pi * tau) / _n)
    return 1.0 - (2.0 / math.pi) * s / (1.0 - rho)


def tau_half(rho):
    lo, hi = 1e-9, 5.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if fraction(rho, mid) < 0.5:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def model_t_half(d, radius, q):
    r_e = radius + 0.71 * math.sqrt(2.0) / q
    dc = (2.0 - q) / (3.0 * q)
    return tau_half(d / r_e) * r_e * r_e / dc


def slope(xs, ys):
    return float(np.polyfit(np.log(np.asarray(xs, float)), np.log(np.asarray(ys, float)), 1)[0])


def main():
    if OUT.exists():
        sys.exit(f"{OUT} exists; outputs are never overwritten")
    lines = []
    say = lines.append
    e1 = e2 = True
    e3_hits = 0
    runs = 0
    for q_name, q in (("q100", 1.0), ("q025", 0.25)):
        for path in sorted(RESULTS.glob(f"t113_walk_{q_name}_r*.csv")):
            cfg = json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8"))["config"]
            radius = cfg["radius"]
            rows = [r for r in csv.DictReader(path.open(newline="")) if r["kind"] == "arrival" and r["t_half"]]
            ds = [int(r["d"]) for r in rows]
            meas = [int(r["t_half"]) for r in rows]
            mod = [model_t_half(d, radius, q) for d in ds]
            say(f"turn {q}  R = {radius}")
            for d, a, b in zip(ds, meas, mod):
                rel = a / b - 1.0
                say(f"   d = {d:3d}  measured t_half {a:6d}   formula {b:9.2f}   measured/formula - 1 = {rel:+.3f}")
                close = abs(rel) <= (0.05 if q == 1.0 else 0.15) or abs(a - b) <= 2.0
                if q == 1.0 and d >= 8 and not close:
                    e1 = False
                if q == 0.25 and d >= 16 and not close:
                    e2 = False
            if len(ds) >= 2:
                sm, sf = slope(ds, meas), slope(ds, mod)
                runs += 1
                e3_hits += abs(sm - sf) <= 0.05
                say(f"   slope measured {sm:.4f}   formula {sf:.4f}   difference {sm - sf:+.4f}")
    say("")
    say("nearly endless space (Re = 4000, D = 1/3): t_half D / d^2 and the slope")
    big = [(d, tau_half(d / 4000.0) * 1.6e7 / (1.0 / 3.0)) for d in (4, 8, 16, 32)]
    for d, t in big:
        say(f"   d = {d:3d}  t_half D / d^2 = {t / 3.0 / d / d:.4f}")
    s_inf = slope([d for d, _ in big], [t for _, t in big])
    say(f"   slope {s_inf:.4f}")
    e4 = abs(s_inf - 2.0) < 0.02 and all(abs(t / 3.0 / d / d - 1.10) < 0.03 for d, t in big)
    say("")
    say("the formula at the registered probes of the sizes not yet run (turn, R, slope, mean t_half D / d^2):")
    ladder = (4, 6, 8, 12, 16, 24, 32, 48)
    for q in (1.0, 0.25):
        dc = (2.0 - q) / (3.0 * q)
        for radius in (64, 96):
            ds = [d for d in ladder if d <= radius / 2]
            ts = [model_t_half(d, radius, q) for d in ds]
            say(f"   turn {q}  R = {radius}  slope {slope(ds, ts):.4f}  mean {np.mean([t * dc / d / d for d, t in zip(ds, ts)]):.4f}")
    say("")
    say(f"E1 (turn 1, d >= 8, within 5 % or 2 ticks): {'HELD' if e1 else 'FAILED'}")
    say(f"E2 (turn 0.25, d >= 16, within 15 % or 2 ticks): {'HELD' if e2 else 'FAILED'}")
    say(f"E3 (slopes within 0.05 in at least 6 of {runs}): {e3_hits} of {runs}: {'HELD' if e3_hits >= 6 else 'FAILED'}")
    say(f"E4 (nearly endless space gives 1.10 and 2): {'HELD' if e4 else 'FAILED'}")
    text = "\n".join(lines) + "\n"
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(text.encode("utf-8"))
    sys.stdout.reconfigure(encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
