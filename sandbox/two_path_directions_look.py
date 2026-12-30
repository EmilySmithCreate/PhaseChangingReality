"""A look (sandbox; no registration, can kill but not crown), 26 December 2026, night: versions that differ in
the DIRECTION of their arrows at the same place.

Hers (notebook, 26 December, night), to "do the arrows differ slightly from one place to the next along the
wave, or from one version to the next at the same place?": "One version to the next at same place".

Two readings of that, both tried here on T115's two routes (graphity.two_path's window and reader):
  A. Every version turns at the one tight rate, and each starts out pointing its own way: version v carries
     exp(i phi_v) exp(2 pi i r), its direction phi_v the same all along the route.
  B. The versions differ in direction AND in turn length (T115's spread), every version with its own phi_v.

By hand before the run (ours):
  A. The sum is exp(2 pi i r) times the one number S = sum of exp(i phi_v). So the crowd is a single tight
     arrow of size |S|, and two routes give the standard pattern at the TIGHT spacing, with nothing slow.
  B. Write A(r) for the crowd's sum along a route. The brightness at a spot is |A(r1)|^2 + |A(r2)|^2 plus the
     term between the routes, 2 Re[A(r1) conj(A(r2))], and every piece of that term turns with the difference
     of the routes at the mean of two versions' rates, which is a fine rate whenever every version turns at
     about the tight rate. So at slow spacings the two routes never interfere, whatever the directions: what is
     left is each route's own brightness, added.

EXPECTATIONS (written before computing; m = 10; crowds of 2, 8, 32; offsets 0, 0.0625, 0.19; seeds 1, 2, 3):
  E1 (A, directions within 0.3 of a turn of each other): every slow spacing reads under 1e-9; the tight
      spacing reads 1 within 1e-9; the mean brightness is 2 |S|^2 within 1e-9 of itself.
  E2 (A, directions anywhere round the circle): the same three, at whatever |S| the draw gives.
  E3 (B, directions anywhere): the brightness less [P(r1) + P(r2)], P the crowd's own brightness along one
      route, has no slow part: every slow spacing of the difference under 1e-9 of the mean brightness.

Run: python sandbox/two_path_directions_look.py   (output kept in sandbox/out/two_path_directions_look_run1.txt)

CORRECTION, 27 December 2026 (the outside review of that date, 1.8; docs/handoffs/REVIEW_RESPONSE_2026-12-27.md):
the notebook and the log summed this look up as "two routes interfere at the spacing of whatever turns along
the route, and at no other". The header's own line B above says otherwise and is the right one: each piece
of the term between the routes turns at the MEAN of two versions' rates. With versions at 0.8 and 1 one
piece turns at 0.9, a rate no version has (by hand: exp(2 pi i (k_a r1 - k_b r2)) with r1, r2 = R +- D / 2
turns with D at (k_a + k_b) / 2). What holds: with fixed starting directions and rates all in a narrow band
above zero, every spacing between the routes stays inside that band, so none is slow. Also: E1 and E2 are
the identity sum of exp(i phi) exp(2 pi i r) = exp(2 pi i r) times one number, and E3 is the squared sum
written out; the random directions test the code, not the statement in general; and if the directions
cancel exactly (S = 0) the readings here divide by a mean brightness of zero, a case not handled. The code
is as run.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from graphity import two_path  # noqa: E402

M = 10
SAMPLES = 16


def grid(n_versions, mean_pulses):
    w = two_path.window_pulses(n_versions)
    n = SAMPLES * M * w
    diff = np.arange(n) * (w * M / n)
    return w, mean_pulses * M + diff / 2.0, mean_pulses * M - diff / 2.0


def crowd_sum(k, phi, r):
    return sum(np.exp(1j * p) * np.exp(2j * np.pi * kk * r) for kk, p in zip(k, phi))


def slow_max(values, w, scale):
    return max(abs(x) for c in range(1, 4 * w + 1) for x in two_path.harmonic(values, c)) * abs(values.mean()) / scale


def main():
    lines = []
    for label, spread, same_turn in (("E1", 0.3 * 2 * np.pi, True), ("E2", 2 * np.pi, True), ("E3", 2 * np.pi, False)):
        ok = True
        worst_slow, worst_fine, sizes = 0.0, 0.0, []
        for n_versions in (2, 8, 32):
            for offset in (0.0, 0.0625, 0.19):
                for seed in (1, 2, 3):
                    rng = np.random.default_rng(seed)
                    phi = rng.uniform(0.0, spread, n_versions)
                    k = np.ones(n_versions) if same_turn else two_path.wave_numbers(M, n_versions)
                    w, r1, r2 = grid(n_versions, 651 * max(1, n_versions - 1) + offset)
                    a1, a2 = crowd_sum(k, phi, r1), crowd_sum(k, phi, r2)
                    bright = np.abs(a1 + a2) ** 2
                    mean = bright.mean()
                    if same_turn:
                        s2 = abs(np.exp(1j * phi).sum()) ** 2
                        slow = slow_max(bright, w, mean)
                        fine = two_path.harmonic(bright, M * w)[0]
                        ok &= slow < 1e-9 and abs(fine - 1.0) < 1e-9 and abs(mean - 2 * s2) < 1e-9 * max(1.0, s2)
                        worst_fine = max(worst_fine, abs(fine - 1.0))
                        sizes.append(s2 / n_versions ** 2)
                    else:
                        left = bright - (np.abs(a1) ** 2 + np.abs(a2) ** 2)
                        slow = max(
                            abs(x) for c in range(1, 4 * w + 1)
                            for x in (2.0 * (left * np.cos(2 * np.pi * c * np.arange(len(left)) / len(left))).mean(),
                                      2.0 * (left * np.sin(2 * np.pi * c * np.arange(len(left)) / len(left))).mean())
                        ) / mean
                        ok &= slow < 1e-9
                    worst_slow = max(worst_slow, slow)
        if same_turn:
            lines.append(f"{label}. one tight rate, directions spread over {spread / (2 * np.pi):.1f} of a turn: largest "
                         f"slow reading {worst_slow:.1e}; tight spacing off 1 by at most {worst_fine:.1e}; the crowd's "
                         f"brightness over all-in-step ran from {min(sizes):.3f} to {max(sizes):.3f}.  "
                         f"{'HELD' if ok else 'FAILED'}")
        else:
            lines.append(f"{label}. turn lengths spread AND directions anywhere: largest slow part of the term between "
                         f"the routes {worst_slow:.1e} of the mean brightness.  {'HELD' if ok else 'FAILED'}")
    text = "\n".join(lines)
    print(text)
    out = Path(__file__).resolve().parent / "out" / "two_path_directions_look_run1.txt"
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        print(f"(not overwriting {out.name})")
    else:
        out.write_text(text + "\n", newline="\n")


if __name__ == "__main__":
    main()
