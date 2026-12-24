"""A look (sandbox, rule 16), 22 December 2026: how does the fall rate in `hop.py` depend on the mover's mass?

`sandbox/gravity_looks_2026-12-22/hop.py` (the chat's look) has a mover that always steps one link at light speed
and turns back at a rate theta, its mass, times the local clock; the clock slopes by g a link. Einstein's rate is
g for every mass. The chat's run gave 0.993, 0.986 and 0.946 of that rate at theta = 0.1, 0.2 and 0.4: the rate
depends on the mass, and different materials are measured to fall alike to about 1 part in 10^15.

The rule's own published relation between energy E and wave number k is cos E = cos theta cos k (Feynman's
checkerboard as a walk; general knowledge, to verify). From it, ours: a mover at rest has energy theta and
responds to a push as a mass tan theta, so under a clock slope g it falls at g theta / tan theta.

EXPECTATION, written before this run and after seeing the chat's three numbers: the ratio to Einstein's rate is
theta / tan theta (about 1 - theta^2 / 3) at every mass, including 0.8 and 0.05, which the chat did not run, once
the packet is wide and the run long enough for the trembling of a light mover to average out.

Same rule as `hop.py`, reimplemented here; sampled every 50 ticks.
"""
import math
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "out" / "hop_formula_look_2026-12-22.txt"


def run(theta0, g, ticks, n, sigma):
    x = np.arange(n) - n / 2
    env = np.exp(-x**2 / (4 * sigma**2))
    env /= np.sqrt((env**2).sum() * 2)
    right = env.astype(complex)
    left = env.astype(complex)
    th = theta0 * (1 + g * x)
    c, s = np.cos(th), np.sin(th)
    track = []
    for t in range(ticks):
        right = np.roll(right, 1)
        left = np.roll(left, -1)
        right, left = c * right - 1j * s * left, -1j * s * right + c * left
        if t % 50 == 49:
            p = abs(right)**2 + abs(left)**2
            track.append((t + 1, (p * x).sum() / p.sum()))
    return np.array(track)


G = 2e-5
lines = [f"clock slope {G} a link; ratio = measured fall rate / Einstein's; formula = theta / tan(theta)"]
for theta in (0.05, 0.1, 0.2, 0.4, 0.8):
    for sigma, ticks in ((60.0, 1600), (240.0, 1600), (240.0, 400)):
        d = run(theta, G, ticks, 16000, sigma)
        a = 2 * np.polyfit(d[:, 0], d[:, 1], 2)[0]
        lines.append(f"mass {theta:<4}  packet {sigma:>3.0f} links, {ticks:>4} ticks: ratio {a / -G:.4f}   "
                     f"formula {theta / math.tan(theta):.4f}   1 - theta^2/3 = {1 - theta * theta / 3:.4f}")
print("\n".join(lines))
OUT.parent.mkdir(exist_ok=True)
OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
