"""A look (sandbox; no registration, can kill but not crown), 26 December 2026, night: T115's crowd, made large.

After T115 was read, hers (notebook, 26 December, night): "With bigger crowds it washes out: 0.25 for 8 versions
and 0.06 for 32. And we think there are 10 to the hundredth power ie infinity to within a thousandth or more."
and, to whether versions out of step means slightly different turn lengths: "Yes slightly different, arrow
directions, Regge calc."

So: the same stand-in as T115 (graphity.two_path: n versions, turn lengths spread evenly from the shortest wave
up, the slow pulse m shortest waves long), with the crowd made large. Two questions.
  1. What is left of the stripes at the slow pulse's spacing as the crowd grows?
  2. Along ONE route, with no second route at all: how bright is the crowd's own sum, as a share of its
     brightness at the source where every version is in step?

By hand before the run (ours):
  1. T115's reading wrote (2/n) cos(4 pi s) for n versions. At offset 0 that is 2/n.
  2. The sum of n arrows exp(2 pi i k_j r), k_j evenly from 1 - 2/m to 1, has the size
         | sin(2 pi rho n / (n - 1)) / (n sin(2 pi rho / (n - 1))) |     of its size at the source,
     rho the distance in slow pulses. For a large crowd and rho well below n / 2 this is |sin(2 pi rho) /
     (2 pi rho)|: it never rises above 1 / (2 pi rho), so the brightness is under 1 / (2 pi rho)^2. The evenly
     spread crowd comes back into step only every (n - 1) / 2 slow pulses, which for her count of versions is
     further than anything.

EXPECTATIONS (written before computing):
  E1. v_pulse at offset 0, m = 10, for n = 2, 8, 32, 128, 512, 2048: equal to 2/n within 1e-9.
  E2. One route, m = 10, n = 2048, at rho = 0.25, 0.75, 1.25, 10.25, 100.25: the brightness over its value at
      the source equals the closed form above squared within 1e-9, and is 0.405, 0.0450, 0.0162, 2.4e-4,
      2.5e-6 to two figures.
  E3. The same at m = 40: the same five numbers (the answer is in slow pulses, whatever their length).

Run: python sandbox/two_path_crowd_look.py   (prints; output kept in sandbox/out/two_path_crowd_look_run1.txt)

CORRECTION, 27 December 2026 (the outside review of that date, 1.5 and 1.7;
docs/handoffs/REVIEW_RESPONSE_2026-12-27.md). Four things, the code as run:
  * "turn lengths spread evenly" (above, and in `graphity.two_path`) is not what is computed.
    `two_path.wave_numbers` spaces the WAVE NUMBERS evenly (turns for each shortest wave of route); a turn
    length is one over that, so the turn lengths are not evenly spaced. The closed form here is for even
    wave numbers, which is what the code sums. With two versions the two are the same; with many they are
    different crowds.
  * This look does not show that such a crowd "sends no light anywhere" (the notebook's and the log's words
    for it). One route's brightness is 0.405 of its value at the source at a quarter of a slow pulse and
    2.36e-6 at 100.25, small and not zero, and it comes back to exactly 1 at 1,023.5 slow pulses for 2,048
    versions (rerun in `sandbox/review_checks_dec27_look.py`, X5). What it shows: an even, equally weighted
    spread of rates that never changes falls out of step fast. Nothing here moves in time, and no energy
    reaching a detector is worked out.
  * "under 1 / (2 pi rho)^2" is a bound on the large-crowd form sin(2 pi rho) / (2 pi rho), not on the sum
    of n arrows, which revives every (n - 1) / 2 slow pulses.
  * "to two figures" is coded as within 5 % (`two_figures`), which is a different test; the last written
    number, 2.5e-6, misses it (the sum is 2.36e-6), and that failure stands as recorded.
Checked by reading the code and by the rerun named.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from graphity import two_path  # noqa: E402


def one_route_share(m, n_versions, rho):
    k = two_path.wave_numbers(m, n_versions)
    total = np.exp(2j * np.pi * k * (rho * m)).sum()
    return abs(total) ** 2 / n_versions ** 2


def closed_form(n_versions, rho):
    top = math.sin(2 * math.pi * rho * n_versions / (n_versions - 1))
    bottom = n_versions * math.sin(2 * math.pi * rho / (n_versions - 1))
    return (top / bottom) ** 2


def main():
    lines = []
    ok1 = True
    lines.append("E1. the stripes at the slow pulse's spacing, offset 0, m = 10")
    for n in (2, 8, 32, 128, 512, 2048):
        v = two_path.read(10, n, 651 * (n - 1) if n > 2 else 651, samples_per_wave=4)["v_pulse"]
        ok1 &= abs(v - 2.0 / n) < 1e-9
        lines.append(f"    versions {n:5d}: v_pulse {v:.10f}   2/n {2.0 / n:.10f}")
    lines.append(f"    E1 {'HELD' if ok1 else 'FAILED'}")
    written = {0.25: 0.405, 0.75: 0.0450, 1.25: 0.0162, 10.25: 2.4e-4, 100.25: 2.5e-6}
    for label, m in (("E2", 10), ("E3", 40)):
        ok = True
        lines.append(f"{label}. one route alone, 2048 versions, m = {m}: brightness over its value at the source")
        for rho, want in written.items():
            got = one_route_share(m, 2048, rho)
            form = closed_form(2048, rho)
            two_figures = abs(got - want) <= 0.05 * want
            ok &= abs(got - form) < 1e-9 and two_figures
            lines.append(f"    {rho:7.2f} slow pulses from the source: {got:.3e}   closed form {form:.3e}   "
                         f"written {want:.3e}   bound 1/(2 pi rho)^2 {1 / (2 * math.pi * rho) ** 2:.3e}")
        lines.append(f"    {label} {'HELD' if ok else 'FAILED'}")
    text = "\n".join(lines)
    print(text)
    out = Path(__file__).resolve().parent / "out" / "two_path_crowd_look_run1.txt"
    if out.exists():
        print(f"(not overwriting {out.name})")
    else:
        out.write_text(text + "\n", newline="\n")


if __name__ == "__main__":
    main()
