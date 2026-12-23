"""A look (sandbox, rule 16), 23 December 2026: her "it kinda is a rate".

Her words (notebook, 23 December, later): "it kinda is a rate, like dark photons are created at a rate based on the
mass which is constant so its a steady rate of photon release per mass size. mass changes, rate immediately changes
and that travels at the speed of light."

The question. A mass releases something at a steady rate. What standing amount does that leave at distance d, and
how does a change in the rate arrive? Three ways the released thing could move on one color's face-diagonal web:

  WAVE.   Each point's level is pulled toward the average of its 12 neighbors and keeps its motion (the plain wave
          rule; two numbers a point: the level and how fast it is changing). Published answer for a wave with a
          steady source (the retarded potential; general knowledge, to verify): level = K x rate(t - d/c) / d.
  WANDER. Each released thing hops to a random neighbor each tick (the chat's `spread.py` rule, run in time).
  FLY.    Each released thing flies straight out at speed c. No run: by counting, the number in a shell is the
          rate times the shell's crossing time, so the amount in each unit of volume is rate / (4 pi d^2 c).

The run. Box 128 a side (wrapped; nothing read after the wave could have come round), source at the middle. The rate
rises smoothly from 0 to 1 over 12 ticks, holds, and from tick 40 rises smoothly to 1.5 (the mass changes).
Wave: level(t+1) = 2 level(t) - level(t-1) + k (sum of 12 neighbors - 12 level) + rate, k = 0.2, so the wave's speed
is c = 2 sqrt(k) = 0.894 cube edges a tick. Level read at three distances along a link's direction, a cube axis and
a body diagonal.

EXPECTATIONS, written before computing:
  E1. WAVE: once the rise has passed, level x d = 1 / (8 pi k) = 0.1989 at every distance and direction, to 2 %.
      A steady release leaves a standing level falling as 1/d.
  E2. WAVE: the rise's midpoint arrives at tick 6 + d/c, the same speed in the three directions, to 1 tick.
  E3. WAVE: after the rate goes to 1.5, level x d goes to 0.2984; the change's midpoint arrives at tick 46 + d/c;
      one tick before the change's first arrival the level is still the old one (the far point does not yet know).
  E4. WANDER: no sharp arrival. At tick 100 the level is a share erfc(d / sqrt(4 D t)) of its final 1/d level
      (D = 1/3): about 0.30 at d = 8.5, 0.04 at d = 17 and 0.003 at d = 24. A change takes a time growing as d^2.
  E5. FLY: 1/d^2 by counting (not run). So only the WAVE gives both the 1/d level and a change at speed c.

ADDED LATER THE SAME DAY, on her "it is not One direction only ... it moves outward in every direction" and "it
moves at the speed of light". The same run with k = 0.25 (give 0.25 as the first argument; output in its own file).
That is the largest k a steady rule allows, and the wave's speed is then 2 sqrt(k) = 1 cube edge a tick, the speed
of light's published rule on the body diagonals.
  E6 (written before that run). At k = 0.25 the rise and the change arrive at 1.000 cube edge a tick in all three
      directions (midpoints within 0.2 tick of 6 + d and 46 + d), the level x d is 1 / (2 pi) = 0.1592 then 0.2387,
      and nothing blows up in 100 ticks.
"""
import math
import sys
import time
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent / "out" / ("steady_release_look_2026-12-23%s.txt" % ("_k" + sys.argv[1] if len(sys.argv) > 1 else ""))
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


L, T, K, TAU, T2 = 128, 100, (float(sys.argv[1]) if len(sys.argv) > 1 else 0.2), 12, 40
C = 2 * math.sqrt(K)
NB = [(a, b, 0) for a in (1, -1) for b in (1, -1)] + [(a, 0, b) for a in (1, -1) for b in (1, -1)] + \
     [(0, a, b) for a in (1, -1) for b in (1, -1)]
PTS = {"along a link": [(6, 6, 0), (12, 12, 0), (17, 17, 0)],
       "along a cube axis": [(8, 0, 0), (16, 0, 0), (24, 0, 0)],
       "along a body diagonal": [(4, 4, 4), (10, 10, 10), (14, 14, 14)]}
o = L // 2


def rate(t):
    r = 1.0 if t >= TAU else 0.5 * (1 - math.cos(math.pi * t / TAU))
    if t >= T2:
        r += 0.5 * (1.0 if t >= T2 + TAU else 0.5 * (1 - math.cos(math.pi * (t - T2) / TAU)))
    return r


def nsum(f):
    s = np.zeros_like(f)
    for h in NB:
        s += np.roll(f, h, axis=(0, 1, 2))
    return s


def run(kind):
    f = np.zeros((L, L, L))
    fp = np.zeros_like(f)
    series = {p: [] for ps in PTS.values() for p in ps}
    for t in range(T + 1):
        for p in series:
            series[p].append(f[o + p[0], o + p[1], o + p[2]])
        if kind == "wave":
            fn = 2 * f - fp + K * (nsum(f) - 12 * f)
            fn[o, o, o] += rate(t)
            fp, f = f, fn
        else:
            fn = nsum(f) / 12.0
            fn[o, o, o] += rate(t)
            f = fn
    return {p: np.array(v) for p, v in series.items()}


def cross(v, level, start):
    for t in range(start, len(v) - 1):
        if v[t] < level <= v[t + 1]:
            return t + (level - v[t]) / (v[t + 1] - v[t])
    return float("nan")


say("A look, 23 December 2026: a steady release from a mass; what stands at distance d and how a change arrives")
say("wave speed c = %.4f cube edges a tick; expected level x d = %.4f, then %.4f" % (C, 1 / (8 * math.pi * K), 1.5 / (8 * math.pi * K)))
say()
t0 = time.time()
w = run("wave")
say("WAVE (%.0f s)" % (time.time() - t0))
k1 = 1 / (8 * math.pi * K)
e1 = e2 = e3 = True
for name, ps in PTS.items():
    for p in ps:
        d = math.sqrt(sum(x * x for x in p))
        v = w[p] * d
        t_first = TAU / 2 + d / C
        t_second = T2 + TAU / 2 + d / C
        plateau1 = v[int(TAU + d / C) + 3: int(T2 + d / C) - 1].mean()
        plateau2 = v[int(T2 + TAU + d / C) + 3:].mean()
        a1 = cross(v, 0.5 * k1, 0)
        a2 = cross(v, 1.25 * k1, int(T2 + d / C) - 2)
        before = v[int(T2 + d / C) - 1]
        say("    %-22s d = %5.2f: level x d %.4f then %.4f; rise's midpoint at tick %5.2f (expected %5.2f); change's midpoint at %5.2f (expected %5.2f); one tick before the change arrives %.4f"
            % (name, d, plateau1, plateau2, a1, t_first, a2, t_second, before))
        e1 &= abs(plateau1 / k1 - 1) < 0.02
        e2 &= abs(a1 - t_first) < 1.0
        e3 &= abs(plateau2 / (1.5 * k1) - 1) < 0.02 and abs(a2 - t_second) < 1.0 and abs(before / k1 - 1) < 0.03
say("    E1 %s   E2 %s   E3 %s" % tuple("HELD" if e else "FAILED" for e in (e1, e2, e3)))
say()
t0 = time.time()
r = run("wander")
say("WANDER (%.0f s); final level x d would be 3 / (2 pi) x 1.5 / ... read as a share of its own final level" % (time.time() - t0))
kf = 1.5 * 12 / (8 * math.pi)            # steady level x d for hopping to a random neighbor, rate 1.5
e4 = True
for name, ps in PTS.items():
    for p in ps:
        d = math.sqrt(sum(x * x for x in p))
        share = r[p][T] * d / kf
        want = math.erfc(d / math.sqrt(4 * (1 / 3) * T))
        say("    %-22s d = %5.2f: at tick %d the level is %.4f of its final 1/d level (rough expectation %.4f)" % (name, d, T, share, want))
        e4 &= share < 0.5 and (d < 12 or share < 0.1)
say("    E4 %s (no point has its final level; far points have almost none)" % ("HELD" if e4 else "FAILED"))
say()
say("FLY (not run; counting): amount in each unit of volume = rate / (4 pi d^2 c): falls as 1/d^2")

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
