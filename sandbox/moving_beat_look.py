"""A look (sandbox, rule 16), 23 December 2026: does the hop rule slow a moving thing's beat by the accepted amount,
and is the slow clock near a mass the same number as a moving clock's?

Her words (notebook, 23 December, later): "near a mass it makes the same number of backturns. less ticks? still
trying to work it out. we know both speed and mass affect time passage on a clock. the only true speed is light
speed and light goes that speed everywhere. what is accepted simple explaination we'll see if we can use that or
part".

The accepted statements (general knowledge, to verify): (1) a clock moving at speed v beats slower by
sqrt(1 - v^2) (light's speed = 1); (2) a clock standing at distance r from a mass beats slower by exactly the
amount of a clock moving at the speed a thing reaches falling to r from far away, v = sqrt(2 m / r)
(m = G M / c^2).

The hop rule (the chat's `hop.py`; Feynman's checkerboard): every step one link a tick; a turn-back with angle
theta each tick. Its published relation between beat E and wave number k: cos E = cos theta cos k. A thing at rest
beats at theta. A moving thing's own beat is E - k v, with v = dE/dk its speed.

EXPECTATIONS, written before computing:
  E1. (E - k v) / theta = sqrt(1 - v^2) for small theta: within 0.1 % at theta = 0.05 for v up to 0.9, and off by
      a share of order theta^2 at theta = 0.4.
  E2. sqrt(1 - 2m/r) equals sqrt(1 - v^2) at v = sqrt(2m/r) (an identity), and for the Earth's surface
      (v = 11.186 km/s) the slowing is 6.96e-10, the number the handoff checks gave for G M / (c^2 R).
"""
import math
from pathlib import Path

OUT = Path(__file__).parent / "out" / "moving_beat_look_2026-12-23.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def at_speed(theta, v_target):
    lo, hi = 0.0, math.pi / 2
    for _ in range(200):                      # find k with speed v_target
        k = (lo + hi) / 2
        E = math.acos(math.cos(theta) * math.cos(k))
        v = math.cos(theta) * math.sin(k) / math.sin(E)
        if v < v_target:
            lo = k
        else:
            hi = k
    return k, E, v


say("A look, 23 December 2026: a moving thing's beat in the hop rule")
ok1 = True
for theta in (0.05, 0.2, 0.4):
    for v_t in (0.3, 0.6, 0.9):
        k, E, v = at_speed(theta, v_t)
        own = (E - k * v) / theta
        want = math.sqrt(1 - v * v)
        say("    turn-back %.2f, speed %.1f of light: own beat %.5f of its beat at rest; accepted %.5f; ratio %.5f"
            % (theta, v, own, want, own / want))
        if theta == 0.05:
            ok1 &= abs(own / want - 1) < 1e-3
say("E1 %s" % ("HELD" if ok1 else "FAILED"))
say()
c = 299792.458
v_esc = 11.186
slow = 1 - math.sqrt(1 - (v_esc / c) ** 2)
say("Earth's surface: a clock moving at the falling-in speed %.3f km/s is slow by %.3e; G M / (c^2 R) = 6.961e-10" % (v_esc, slow))
say("E2 %s" % ("HELD" if abs(slow / 6.961e-10 - 1) < 0.005 else "FAILED"))

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
