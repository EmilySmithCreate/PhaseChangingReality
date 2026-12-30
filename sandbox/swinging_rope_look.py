"""Sandbox look, 24 December 2026 (night): her swinging ropes.

HERS (notebook, 24 December, night, last): "matter vibration tightens the body diagonals, because instead of
flat, they are vibrating and that makes the distance between nodes shorter like a double dutch team swinging
the ropes"; "it is because the lengths of the box diagonals are shorter not longer"; "like less space the
quark cannot vibrate as quickly like a racecar that needs to slow on a tight curve in the road. or the turn
takes up some of the energy that is typically in the vibration travel?"; and her question "can half be from
the matter and half from the field it produces?"

WHAT IS LOOKED AT. One link as a rope that swings. Two shares can then be read off it:
  the STEP share s: the rope keeps its own length, so its two ends sit closer than that length by s;
  the PACE share p: whatever runs along the rope takes longer for each length of rope by p.
A clock that is a trip round a closed loop of ropes loses the pace only (it ends where it began). Light
passing by has to get somewhere, so it loses both. The measurements want light late by twice the clock's
share, so they want s = p (to about 2 parts in 100,000; general knowledge, to verify).

OURS, PUT IN BY HAND (three assumptions, not hers, not derived):
  R1. the rope's own swing is a wave that runs along the rope at speed c_rope (1 = light's speed);
  R2. whatever runs on the rope moves at light's speed IN TOTAL while the rope carries it sideways, and it
      stays on the rope ("the turn takes up some of the energy that is typically in the vibration travel");
  R3. the swing is a standing wave, y = A sin(k x) cos(c_rope k t), x along the line between the two ends.
Nothing here is a web: one rope, in a plane. It says nothing about why the swing near a mass would have the
size G M / (c^2 d), nor about the wiring.

EXPECTATIONS, WRITTEN BEFORE THE RUN (by hand, to leading order in the swing: s = A^2 k^2 / 8,
p = c_rope^2 A^2 k^2 / 8).
  E1. With c_rope = 1 and small swings (A k = 0.004, the sun's-edge size, and 0.04): s is A^2 k^2 / 8 to
      within 1 %, and p / s is 1 to within 1 %. COULD FAIL: the sideways carrying and the slope of the rope
      also enter as a product, which we expect to average to nothing over the starting points; if it does
      not, p / s is not 1.
  E2. Same settings: light's lateness over the clock's lateness is 2 to within 1 %.
  E3. Control, c_rope = 0.5 at A k = 0.04: p / s = 0.25 and the ratio of E2 is 1 + s / p = 5, each within
      1 %. This is what shows E1 is not built into the arithmetic: the equal shares are assumption R1 at
      light's speed, nothing else.
  E4. A large swing (A k = 0.4, a share of about 0.02): p / s is off 1 by more than 0.1 % and less than
      20 %. The equality is expected only to leading order.

CORRECTION, 27 December 2026 (the outside review of that date, 1.20; docs/handoffs/REVIEW_RESPONSE_2026-12-27.md):
what this look can and cannot be quoted for. The header above is right that the equal shares are assumption
R1 at light's speed handed back (E3), and only to leading order (E4); later summaries wrote "equal exactly
when the rope's swing runs at light's speed", and the look's own output says otherwise: p / s is 1.00085 at
A k = 0.04 and 1.09 at 0.4. Three more things, checked by reading the code:
  * "light late" is not a third measurement. From the definitions in `shares` (s = 1 - 1 / arc_ratio,
    p = time / (gained * arc_ratio) - 1, light = time / gained - 1), light = (p + s) / (1 - s) for any
    numbers at all (by hand). So E2 follows from E1, and E3's "5" from its "0.25".
  * No closed clock is built. A runner is sent along one open, moving curve, and "a clock loses the pace
    only" is said, not run. The rope is not held to its own length either: its length over the distance
    between its ends is a mean over place and time (`arc_ratio`).
  * The measurement named above ("to about 2 parts in 100,000") is Cassini's bound on one number of a stated
    theory of gravity's delay of light. It is not a measurement of s and p, and it says nothing about a
    rope until the rope's shares are tied to that delay by a derivation, which this look does not give.
So: a possible leading-order mechanism worth a real test, not a derivation of light's measured delay.
"""
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
OUT_DIR = Path(__file__).resolve().parent / "out"


def shares(ak, c_rope, n_start=24, n_periods=40, steps_per_period=400):
    """Step share, pace share, light's lateness, for a standing wave of slope amplitude ak (k = 1)."""
    k = 1.0
    A = ak / k
    w_r = c_rope * k

    def y_x(x, t):
        return A * k * np.cos(k * x) * np.cos(w_r * t)

    def y_t(x, t):
        return -A * w_r * np.sin(k * x) * np.sin(w_r * t)

    def dxdt(x, t):
        # total speed 1; the rope carries the runner sideways at y_t; the runner keeps to the rope.
        sl = y_x(x, t)
        vt = y_t(x, t)
        root = np.sqrt(1.0 + sl * sl)
        b = vt * sl / root
        along = -b + np.sqrt(b * b + 1.0 - vt * vt)  # speed along the rope
        return along / root

    # starting points: a grid over one wavelength and one period of the swing
    lam = 2 * np.pi / k
    per = 2 * np.pi / w_r
    x0, t0 = np.meshgrid(np.arange(n_start) * lam / n_start, np.arange(n_start) * per / n_start)
    x = x0.ravel().copy()
    t = t0.ravel().copy()
    x_start = x.copy()
    total_time = n_periods * 2 * np.pi  # in units where light crosses one wavelength-over-2pi a unit
    n_steps = n_periods * steps_per_period
    h = total_time / n_steps
    for _ in range(n_steps):
        k1 = dxdt(x, t)
        k2 = dxdt(x + 0.5 * h * k1, t + 0.5 * h)
        k3 = dxdt(x + 0.5 * h * k2, t + 0.5 * h)
        k4 = dxdt(x + h * k3, t + h)
        x = x + (h / 6.0) * (k1 + 2 * k2 + 2 * k3 + k4)
        t = t + h
    gained = float(np.mean(x - x_start))  # distance between ends covered, mean over starts

    # the rope's own length over the distance between its ends, mean over place and time (exact quadrature)
    m = 2000
    xs = (np.arange(m) + 0.5) * lam / m
    ts = (np.arange(m) + 0.5) * per / m
    X, T = np.meshgrid(xs, ts)
    arc_ratio = float(np.mean(np.sqrt(1.0 + y_x(X, T) ** 2)))

    s = 1.0 - 1.0 / arc_ratio  # ends closer than the rope's own length by s
    p = total_time / (gained * arc_ratio) - 1.0  # time for each length of rope, over light's
    light_late = total_time / gained - 1.0  # light, per distance between ends
    return s, p, light_late


def main():
    lines = []

    def say(msg=""):
        print(msg)
        lines.append(msg)

    say("swinging rope look, 24 December 2026")
    say("columns: A k, c_rope, step share s, s over A^2k^2/8, pace share p, p / s, light late / clock late")
    results = {}
    for ak, cr in [(0.004, 1.0), (0.04, 1.0), (0.04, 0.5), (0.4, 1.0)]:
        s, p, late = shares(ak, cr)
        results[(ak, cr)] = (s, p, late)
        say(f"  {ak:6.3f}  {cr:4.2f}  s = {s:.6e}  ({s / (ak * ak / 8):.5f})  p = {p:.6e}  "
            f"p/s = {p / s:.5f}  light/clock = {late / p:.5f}")

    def near(v, target, tol=0.01):
        return abs(v / target - 1.0) < tol

    e1 = all(near(results[(ak, 1.0)][0], ak * ak / 8) and near(results[(ak, 1.0)][1] / results[(ak, 1.0)][0], 1.0)
             for ak in (0.004, 0.04))
    e2 = all(near(results[(ak, 1.0)][2] / results[(ak, 1.0)][1], 2.0) for ak in (0.004, 0.04))
    s, p, late = results[(0.04, 0.5)]
    e3 = near(p / s, 0.25) and near(late / p, 5.0)
    s, p, late = results[(0.4, 1.0)]
    off = abs(p / s - 1.0)
    e4 = 0.001 < off < 0.2
    say()
    say(f"E1 {'HELD' if e1 else 'FAILED'}   E2 {'HELD' if e2 else 'FAILED'}   "
        f"E3 {'HELD' if e3 else 'FAILED'}   E4 {'HELD' if e4 else 'FAILED'} (p/s off 1 by {off:.4f})")
    say(f"{sum([e1, e2, e3, e4])} of 4 expectations held")

    OUT_DIR.mkdir(exist_ok=True)
    n = 1
    while (OUT_DIR / f"swinging_rope_look_run{n}.txt").exists():
        n += 1
    target = OUT_DIR / f"swinging_rope_look_run{n}.txt"
    target.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", target)


if __name__ == "__main__":
    main()


# OUTCOME (run 1, 24 December 2026; sandbox/out/swinging_rope_look_run1.txt). Four of four held.
#   A k    c_rope  s            s/(A^2k^2/8)  p            p/s      light late / clock late
#   0.004  1.00    1.999992e-06  1.00000      2.000008e-06  1.00001  2.00000
#   0.040  1.00    1.999151e-04  0.99958      2.000851e-04  1.00085  1.99955
#   0.040  0.50    1.999151e-04  0.99958      4.998659e-05  0.25004  5.00037
#   0.400  1.00    1.919749e-02  0.95987      2.095906e-02  1.09176  1.95345
# Reading (ours): on one rope, with R1 to R3, the step share and the pace share are equal to leading order
# exactly when the rope's own wave runs at light's speed; then light is late by twice the clock's share.
# The control shows this is the assumption R1 and not the arithmetic. The departure from equal is about four
# times the share. Not shown: any web; why a swing near a mass has the size G M / (c^2 d); the falloff with
# distance; the wiring. A first look, not a finding.
