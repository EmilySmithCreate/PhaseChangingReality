"""A look, 23 December 2026: does the arrows' mover fall where its back-turn changes from place to place.

network_hand_mover_look.py found, from the step's table, a mover in the arrow rule:
        S = cos(theta) (2P - 1) - i sin(theta) F,     w^2 = theta^2 + (theta / tan theta) (L/2)^2 k^2.
On the plain rule the afternoon's fall came from the same kind of relation: a mover at rest where its rest beat
changes from place to place moves toward the smaller beat. This look runs that for the arrows, in place, in
the plainest setting: a flat sheet of the mover (the same all the way across), at rest, in a column where the
back-turn rises gently along x. Nothing here makes light slow: only the back-turn's slope is tried, which is
the part of the fall that every one of the afternoon's back-turn rules has.

By hand before the run (ours, the afternoon's working with L^2/3 replaced by L^2/4): a packet's wave number
changes by minus the slope of its beat in place, and it moves at the slope of its beat in wave number, so
from rest
        fall = - (L^2 / 4) (slope of theta) / tan(theta)      a tick squared, toward the smaller back-turn,
taken where the sheet's weight is.

The run: one color's points, a column of 1600 layers along a cube edge, joined end to end; the sheet is uniform
across, so one point stands for each layer (the same reduction as network_slowness_look.py's column). The
sheet is the at-rest pattern whose gathered arrow E points along y, 40 wide along x, in the middle. Back-turn
theta0 (1 + eps (x - middle)) with theta0 = 0.3 and eps = 2e-4 (so theta runs from 0.25 to 0.35 over the
column; the two ends do not match where the column joins itself, and the sheet stays far from there). 400
ticks. Face web and box web.

EXPECTATIONS (written before computing):
  F1. Total kept to 1e-10.
  F2. With the same back-turn everywhere the sheet does not move: under 1e-9 of a unit in 400 ticks.
  F3. With the rising back-turn the sheet moves toward SMALLER x, and the fall fitted over the run (twice the
      second-order term of the middle's place against time) is within 3 % of the by-hand fall worked out at
      the start from where the weight is, on both webs.
  F4. The sheet's gathered arrow stays along y: more than 99.9 % of |E|^2 at the end.

What this cannot show. A flat sheet along a cube edge only; one back-turn and one slope; no slowness of light,
so no "twice", no release, no level. The start is the at-rest pattern to zeroth order in the sheet's slope.

OUTCOME (5 s; out/network_hand_fall_look_2026-12-23.txt): all four HELD. With the same back-turn everywhere the
  sheet moved 1e-14. With the back-turn rising it moved toward smaller x by 7.76 (face) and 23.23 (box) in 400
  ticks; the fitted fall is 0.9987 (face) and 0.9961 (box) of the by-hand fall. Total kept to 5e-13; the
  gathered arrow stayed along y (1.000000). Unaudited.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import steps  # noqa: E402
from network_hand_look import build  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_hand_fall_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def run(kind, eps, Nx=1600, T=400, th0=0.3, sigma=40.0):
    H, opp = steps(kind)
    d = len(H)
    L2 = float(H[0] @ H[0])
    S0, PE, PB, KE, KB, F = build(H, opp, 0.0, True, through=True)
    S0 = S0.real
    x = np.arange(Nx, dtype=float) - Nx // 2
    theta = th0 * (1 + eps * x)
    ct, st = np.cos(theta)[:, None], np.sin(theta)[:, None]
    pat = KE.T @ np.array([0.0, 1.0, 0.0])                    # the at-rest pattern with E along y
    arr = (np.exp(-x ** 2 / (4 * sigma ** 2))[:, None] * pat[None, :]).astype(complex)
    arr /= np.sqrt((np.abs(arr) ** 2).sum())
    hx = np.repeat(H[:, 0], 2)                                 # each place's step along x
    w0 = (np.abs(arr) ** 2).sum(axis=1)
    slope = np.gradient(theta, x)
    hand_fall = -((L2 / 4.0) * slope / np.tan(theta) * w0).sum() / w0.sum()
    ts, cm = [], []
    for t in range(T + 1):
        wgt = (np.abs(arr) ** 2).sum(axis=1)
        ts.append(t)
        cm.append((wgt * x).sum() / wgt.sum())
        if t == T:
            break
        leaving = ct * (arr @ S0.T) - 1j * st * (arr @ F.T)
        new = np.empty_like(leaving)
        for j in range(2 * d):
            new[:, j] = np.roll(leaving[:, j], hx[j])          # arrives at x from x - h_x
        arr = new
    total = (np.abs(arr) ** 2).sum()
    E = arr @ KE.T
    e2 = (np.abs(E) ** 2).sum()
    along_y = (np.abs(E[:, 1]) ** 2).sum() / e2
    ts, cm = np.array(ts, float), np.array(cm)
    fall = 2 * np.polyfit(ts, cm - cm[0], 2)[0]
    edge = max(wgt[:200].sum(), wgt[-200:].sum())
    return dict(moved=cm[-1] - cm[0], fall=fall, hand=hand_fall, kept=abs(total - 1), along_y=along_y, edge=edge)


def main():
    start = time.time()
    say("A look, 23 December 2026: the arrows' mover where its back-turn changes from place to place")
    say()
    ok1 = ok2 = ok3 = ok4 = True
    for kind in ("face", "box"):
        r0 = run(kind, 0.0)
        say("  %s web, the same back-turn everywhere: moved %+.2e in 400 ticks; total kept %.1e; |E|^2 along y %.6f"
            % (kind, r0["moved"], r0["kept"], r0["along_y"]))
        r1 = run(kind, 2e-4)
        say("  %s web, back-turn rising by 2e-4 of itself a unit: moved %+.5f in 400 ticks; fall %+.6e a tick squared"
            " (by hand %+.6e; ratio %.4f); total kept %.1e; |E|^2 along y %.6f; weight near the column's ends %.1e"
            % (kind, r1["moved"], r1["fall"], r1["hand"], r1["fall"] / r1["hand"], r1["kept"], r1["along_y"], r1["edge"]))
        ok1 &= r0["kept"] < 1e-10 and r1["kept"] < 1e-10
        ok2 &= abs(r0["moved"]) < 1e-9
        ok3 &= r1["moved"] < 0 and abs(r1["fall"] / r1["hand"] - 1) < 0.03
        ok4 &= r0["along_y"] > 0.999 and r1["along_y"] > 0.999
        say("    [%.0f s]" % (time.time() - start))
    say()
    say("F1 (total kept) %s" % ("HELD" if ok1 else "FAILED"))
    say("F2 (no slope, no move) %s" % ("HELD" if ok2 else "FAILED"))
    say("F3 (falls toward the smaller back-turn at the by-hand rate within 3 %%) %s" % ("HELD" if ok3 else "FAILED"))
    say("F4 (the gathered arrow stays along y) %s" % ("HELD" if ok4 else "FAILED"))
    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
