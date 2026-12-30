"""A look (rule 16; ours, unverified; a first look is not a finding): the published neighbors' own
arithmetic, first reproduced, then put on our objects. 27 December 2026 (UTC).

Read for this look (the bodies, from the arXiv sources, not the abstracts):
  FIELD   J. H. Field, "Quantum Mechanics in Space-Time: the Feynman Path Amplitude Description of Physical
          Optics, de Broglie Matter Waves and Quark and Neutrino Flavour Oscillations", arXiv quant-ph/0503026.
          Sections 2, 3, 4, 8, 9; equations (2.1) to (2.3), (2.8), (4.6) to (4.11), (8.5), (9.3) to (9.9).
  HDW     M. J. W. Hall, D.-A. Deckert, H. M. Wiseman, "Quantum phenomena modelled by interactions between
          many classical worlds", arXiv 1402.6144 (Phys. Rev. X 4, 041013). Sections II to VI, appendix C.

The reading note is `docs/reading/notes/2026-12-27_neighbors_path_amplitudes_and_many_worlds.md`.

EXPECTATIONS, WRITTEN BEFORE THE FIRST RUN (each is scored HELD or FAILED below; none is changed afterward).

Part A, reproduce the published numbers (rule 2).
 E1  FIELD (9.9): stripe spacing = wavelength * l / (2 (d + h/2)) with l = 10 cm, d + h/2 = 1 mm,
     wavelength 5893 angstrom. The paper prints 29 micrometers. Expected: between 29.0 and 30.0.
 E2  FIELD, the line after (9.9): the fading of the n-th stripe is printed as exp(-1.8e-11 n) for a source
     lifetime of 5.4 ns. By (9.5) the exponent is (route difference) / (2 c lifetime) and the n-th stripe has a
     route difference of n wavelengths. By hand before this script: 1.8e-7 for each stripe, four powers of
     ten from the printed number. Expected: ours between 1.7e-7 and 1.9e-7, so the printed number is NOT
     reproduced. Which of the two is right is not settled by this look.
 E3  HDW, appendix C and (36), (37): the ground state of N worlds in an oscillator, from the recurrence
     xi_{n+1} = xi_n - 1 / (xi_1 + ... + xi_n) with sum 0 and sum of squares N - 1. Expected to 1e-9:
     N = 2: (-0.70710678, +0.70710678); N = 3: (-1, 0, 1); N = 4: xi_1 = -sqrt(7 + sqrt 17) / (2 sqrt 2)
     = -1.17914, xi_2 = xi_1 + sqrt(7 - sqrt 17) / 2 = -0.33107.
 E4  HDW (33): the energy for each world at that configuration, from their Hamiltonian (21) with their
     potential between worlds (24), is (1 - 1/N) / 2 in units of h-bar omega. Expected to 1e-9 at N = 2, 3, 4,
     11 (the paper's 5/11) and 41; and the paper's force between worlds (25), (26) balances the oscillator's
     pull on every world there (largest unbalanced force below 1e-8): two of their equations checking each
     other.
 E5  HDW, figure 2 (11 worlds): the stepped density 1 / (N (xi_{n+1} - xi_n)) against the bell curve
     exp(-xi^2 / 2) / sqrt(2 pi) at the middle of each step. Not known beforehand; a guess: within 15 % at the
     four central steps, worse at the outer ones. The spread of the worlds is (N - 1) / N of the quantum one
     exactly, by their (C2).

Part B, the published path-amplitude rule on our objects (`graphity.two_path`).
 The published rule (FIELD (4.6) to (4.11)): a route of length r from a source whose hand turns at one rate
 carries the arrow exp(i kappa r) times a factor exp(-i kappa c t) common to all routes; the photon's own
 arrow does not turn in flight, the source's does while it waits to emit. For ONE rate this is `two_path`'s
 arrow exp(2 pi i k r) exactly. What the published rule adds: arrows are added only for the same start and the
 same end (2.3); different starts, and different ends, add as brightness (2.8); and the brightness is summed
 over the time of detection ((8.5), (9.5)). Versions with different wave numbers turn at different rates in
 time, so over a whole beat their cross terms cancel.
 E6  Control: at one instant (time 0) the crowd's brightness here equals `two_path.brightness` to 1e-9, and
     `two_path.read` gives T115's registered reading at the slow pulse's spacing for a crowd of 2: 1, 0.70711,
     0, -0.70711, -1 at the five screen distances, at m = 10, 20, 40 and 80 (to 1e-9 of the exact cosine).
 E7  The same crowds summed over one whole beat of detection time (exactly: 4 n evenly spaced instants):
     (a) the brightness is the same at all five distances, to 1e-9 of its mean; (b) the reading at the slow
     pulse's spacing is 0, below 1e-9; (c) the brightness equals the sum over versions of
     2 (1 + cos(2 pi k (r1 - r2))), to 1e-9: each version interferes only with itself; (d) for a crowd of 2
     the readings at the two versions' own (tight) spacings are 0.5 and 0.5. Expected at every m and for
     crowds of 2, 8 and 32. If this holds, the published rule gives tight stripes that fade with the route
     difference, the same at every distance, and no stripes at the slow pulse's spacing.
 E8  A real screen, one version (k = 1): openings 20 shortest waves apart, screens at 2,000, 4,000 and 8,000
     shortest waves, exact distances sqrt(D^2 + (y -+ a/2)^2). Expected: the first bright stripe off center at
     y = D / a = 100, 200, 400 within 0.1 %: the spacing grows in step with the distance (FIELD (9.9)).
 E9  The same screen with T115's crowd of 2 at m = 40, summed over a beat: the first bright stripe at
     D / (a k_mid) with k_mid = 1 - 1/40, that is 102.56, 205.13, 410.26, within 0.2 %.
 E10 FIELD (9.5): the fading factor exp(-(route difference) / (2 c lifetime)) is what a crowd of wave numbers
     spread as the source's natural line (a Lorentz curve of half width 1 / (2 c lifetime)) gives when its
     members add as brightness. Expected: a numerical sum over that curve reproduces
     exp(-rho d) cos(kappa d) within 0.002 at route differences 0 to 50 wavelengths, for rho = 0.02.

Nothing here is the toy's energy, nothing is random, nothing reads a registered result file.

AFTER RUN 1 (27 December 2026; `sandbox/out/neighbors_path_amplitudes_look_run1.txt`; no expectation and no
arithmetic changed, and the code below is as it ran, so its printed lines keep the earlier numbers):
 - Nine of ten held. E8 FAILED AS WRITTEN: the first bright stripe is at 100.126, 200.251, 400.502, which is
   0.126 % wide of D / a, outside the 0.1 % written. The spacing does double exactly with the distance. The
   cause is our tolerance: wavelength * D / a is the published formula for openings many wavelengths apart;
   on the exact routes the stripe sits at D / (a sqrt(1 - (wavelength / a)^2)), 0.125 % wider at a = 20
   wavelengths, at every distance. E9 held inside its 0.2 % for the same reason.
 - HDW's equation numbers above and in the code were written from memory of the layout and are wrong. Counted
   from the arXiv TeX source: the Hamiltonian is (18), the toy potential between worlds (23), the force (24)
   with (25), the ground-state energy (37), the recurrence (42) with its two conditions (43) (appendix (C7),
   (C6)), the spread of the worlds (C1). Read "(21) with (24)" as (18) with (23); "(25), (26)" as (24), (25);
   "(33)" as (37); "(36), (37)" as (42), (43); "(C2)" as (C1). FIELD's numbers are as printed in the paper.
 - E2 stands as written: by (9.5) the fading for each stripe is 1.8e-7 at a lifetime of 5.4 ns; the paper's
   printed 1.8e-11 is not reproduced by its own formula. Not settled which is right; nothing here leans on it.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from graphity import two_path as tp  # noqa: E402

LINES = []
SCORES = []


def say(text=""):
    LINES.append(text)
    print(text)


def score(name, held, detail):
    SCORES.append((name, held))
    say(f"  {name}: {'HELD' if held else 'FAILED'}  ({detail})")


# ----------------------------------------------------------------------------------------------- part A
def part_a_field():
    say("PART A. FIELD: the printed numbers")
    wavelength = 5893e-10
    length = 0.10
    half_gap = 1e-3
    spacing = wavelength * length / (2.0 * half_gap)
    say(f"  (9.9) spacing = {spacing * 1e6:.3f} micrometers; the paper prints 29")
    score("E1", 29.0e-6 <= spacing <= 30.0e-6, "between 29.0 and 30.0 micrometers")
    c = 299792458.0
    lifetime = 5.4e-9
    per_stripe = wavelength / (2.0 * c * lifetime)
    say(f"  fading exponent for each stripe by (9.5) = {per_stripe:.3e}; the paper prints 1.8e-11")
    score("E2", 1.7e-7 <= per_stripe <= 1.9e-7,
          "ours is 1.8e-7; the printed 1.8e-11 is not reproduced, which is right is not settled here")


def ground_state(n_worlds):
    """HDW appendix C: xi_{n+1} = xi_n - 1/(xi_1 + ... + xi_n), sum 0, sum of squares N - 1. Bisection on xi_1."""
    def run(first):
        xi = [first]
        total = first
        for _ in range(n_worlds - 1):
            xi.append(xi[-1] - 1.0 / total)
            total += xi[-1]
        return np.array(xi), total

    # the sum of all worlds is 0 at the solution; it is negative for xi_1 too far left, so bisect on its sign
    lo, hi = -10.0 * np.sqrt(n_worlds), -1e-6
    def miss(first):
        xi, total = run(first)
        if np.any(np.diff(xi) <= 0) or not np.all(np.isfinite(xi)):
            return np.inf        # the partial sums crossed zero early: xi_1 is too close to 0
        return total
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        value = miss(mid)
        if value == np.inf or value > 0:
            hi = mid
        else:
            lo = mid
    return run(0.5 * (lo + hi))[0]


def energy_per_world(xi):
    """HDW (21) with (24), momenta zero, in units of h-bar omega: (sum xi^2 + sum (1/gap_right - 1/gap_left)^2) / 4N."""
    n = len(xi)
    inv = np.zeros(n + 1)                      # inv[j] = 1 / (xi_j - xi_{j-1}); 0 at the two ends (worlds at infinity)
    inv[1:n] = 1.0 / np.diff(xi)
    bracket = inv[1:] - inv[:-1]
    return (np.sum(xi ** 2) + np.sum(bracket ** 2)) / (4.0 * n)


def largest_unbalanced_force(xi):
    """HDW (25), (26) against the oscillator's pull: the largest net force on any world, in units of h-bar omega / 4.

    In xi units the potential for all worlds is (h-bar omega / 4) (sum xi^2 + sum bracket^2); the force between
    worlds is taken here from the paper's sigma, with the worlds beyond the two ends at infinity."""
    n = len(xi)
    big = 1e300
    ext = np.concatenate(([-2.0 * big, -big], xi, [big, 2.0 * big]))     # two worlds at infinity on each side

    def inv_gap(a, b):
        gap = b - a
        return 0.0 if gap > 1e200 else 1.0 / gap

    def sigma(j):                                            # j indexes ext; sigma for world j
        left = inv_gap(ext[j - 1], ext[j])
        return left ** 2 * (inv_gap(ext[j], ext[j + 1]) - 2.0 * left + inv_gap(ext[j - 2], ext[j - 1]))

    worst = 0.0
    for i in range(n):
        j = i + 2
        between = 2.0 * (sigma(j + 1) - sigma(j))            # -d/dxi of sum bracket^2
        own = -2.0 * xi[i]                                   # -d/dxi of sum xi^2
        worst = max(worst, abs(own + between))
    return worst


def part_a_worlds():
    say("")
    say("PART A. HDW: the ground state of N interacting worlds in an oscillator")
    two = ground_state(2)
    three = ground_state(3)
    four = ground_state(4)
    say(f"  N = 2: {two}")
    say(f"  N = 3: {three}")
    say(f"  N = 4: {four}")
    x1 = -np.sqrt(7.0 + np.sqrt(17.0)) / (2.0 * np.sqrt(2.0))
    x2 = x1 + 0.5 * np.sqrt(7.0 - np.sqrt(17.0))
    ok = (np.allclose(two, [-np.sqrt(0.5), np.sqrt(0.5)], atol=1e-9)
          and np.allclose(three, [-1.0, 0.0, 1.0], atol=1e-9)
          and np.allclose(four, [x1, x2, -x2, -x1], atol=1e-9))
    score("E3", ok, "the recurrence gives the paper's closed forms at N = 2, 3, 4")
    worst_energy = 0.0
    worst_force = 0.0
    for n in (2, 3, 4, 11, 41):
        xi = ground_state(n)
        e = energy_per_world(xi)
        f = largest_unbalanced_force(xi)
        constraint = abs(np.sum(xi ** 2) - (n - 1))
        say(f"  N = {n:2d}: energy for each world = {e:.12f}  (1 - 1/N)/2 = {(1 - 1 / n) / 2:.12f}"
            f"  largest unbalanced force = {f:.2e}  sum of squares - (N - 1) = {constraint:.1e}")
        worst_energy = max(worst_energy, abs(e - (1 - 1 / n) / 2))
        worst_force = max(worst_force, f)
    score("E4", worst_energy < 1e-9 and worst_force < 1e-8,
          f"largest energy miss {worst_energy:.1e}, largest unbalanced force {worst_force:.1e}")
    xi = ground_state(11)
    mids = 0.5 * (xi[1:] + xi[:-1])
    stepped = 1.0 / (11 * np.diff(xi))
    bell = np.exp(-mids ** 2 / 2.0) / np.sqrt(2.0 * np.pi)
    ratio = stepped / bell
    say("  N = 11, each step: middle, stepped density, bell curve, ratio")
    for m, s, b, r in zip(mids, stepped, bell, ratio):
        say(f"    {m:+.4f}  {s:.5f}  {b:.5f}  {r:.4f}")
    central = ratio[3:7]
    say(f"  spread of the 11 worlds = {np.mean(xi ** 2):.6f} of the quantum 1 (their (C2): 10/11 = {10 / 11:.6f})")
    score("E5", bool(np.all(np.abs(central - 1.0) < 0.15)),
          f"four central steps within 15 %: ratios {np.round(central, 4)}; outer steps {np.round(ratio[[0, -1]], 4)}")
    say("  With the force between worlds switched off the same count of worlds all sit at the bottom: spread 0,")
    say("  energy 0 (exact, by inspection of (21)). The bell shape is made by the force, not by the counting.")


# ----------------------------------------------------------------------------------------------- part B
def crowd_brightness(m, n_versions, mean_route_pulses, samples_per_wave=64, instants=None):
    """Brightness over T115's window at the given instants of detection time (in shortest waves of light travel).

    One instant at 0 is `two_path.brightness`. Each version's arrow by a route r at the instant s is
    exp(2 pi i k (r - s)): FIELD (4.11), the source's hand turning at the version's own rate."""
    k = tp.wave_numbers(m, n_versions)
    w = tp.window_pulses(n_versions)
    n = int(samples_per_wave) * int(m) * w
    diff = np.arange(n) * (w * m / n)
    mean = float(mean_route_pulses) * m
    r1 = mean + diff / 2.0
    r2 = mean - diff / 2.0
    if instants is None:
        instants = np.array([0.0])
    total = np.zeros(n)
    for s in instants:
        amp = np.zeros(n, dtype=complex)
        for kj in k:
            amp += np.exp(2j * np.pi * kj * (r1 - s)) + np.exp(2j * np.pi * kj * (r2 - s))
        total += (amp * amp.conj()).real
    return diff, total / len(instants), k


def beat_instants(m, n_versions):
    """4 n evenly spaced instants over one whole beat: every cross term between two versions averages to 0 exactly."""
    spacing = (2.0 / m) / (n_versions - 1)
    period = 1.0 / spacing
    count = 4 * n_versions
    return np.arange(count) * (period / count)


def part_b_crowd():
    say("")
    say("PART B. The published rule on T115's crowd")
    base, offsets = 651, [0.0, 0.0625, 0.125, 0.1875, 0.25]
    exact = [np.cos(4.0 * np.pi * off) for off in offsets]
    worst_control = 0.0
    worst_same = 0.0
    for m in (10, 20, 40, 80):
        got = [tp.read(m, 2, base + off)["v_pulse"] for off in offsets]
        worst_control = max(worst_control, float(np.max(np.abs(np.array(got) - np.array(exact)))))
        d0, b0, _ = crowd_brightness(m, 2, base + 0.0625)
        d1, b1 = tp.brightness(m, 2, base + 0.0625)
        worst_same = max(worst_same, float(np.max(np.abs(b0 - b1))))
        say(f"  m = {m:2d}, crowd of 2, one instant (T115 as run): slow-pulse reading at the five distances = "
            + ", ".join(f"{g:+.5f}" for g in got))
    score("E6", worst_control < 1e-9 and worst_same < 1e-9,
          f"largest miss against the exact cosine {worst_control:.1e}; against two_path.brightness {worst_same:.1e}")

    say("")
    say("  Summed over one whole beat of detection time (FIELD (2.8), (8.5), (9.5)):")
    worst_a = worst_b = worst_c = 0.0
    tight = {}
    for m in (10, 20, 40, 80):
        for n_versions in (2, 8, 32):
            inst = beat_instants(m, n_versions)
            c = tp.slow_cycles(n_versions)
            rows = []
            for off in offsets:
                diff, bright, k = crowd_brightness(m, n_versions, base + off, instants=inst)
                rows.append(bright)
                worst_b = max(worst_b, abs(tp.harmonic(bright, c)[0]), abs(tp.harmonic(bright, c)[1]))
                each_alone = np.zeros_like(diff)
                for kj in k:
                    each_alone += 2.0 * (1.0 + np.cos(2.0 * np.pi * kj * diff))
                worst_c = max(worst_c, float(np.max(np.abs(bright - each_alone))) / float(bright.mean()))
            rows = np.array(rows)
            worst_a = max(worst_a, float(np.max(np.abs(rows - rows[0]))) / float(rows.mean()))
            if n_versions == 2:
                w = tp.window_pulses(2)
                lo = tp.harmonic(rows[0], int(round(k.min() * w * m)))[0]
                hi = tp.harmonic(rows[0], int(round(k.max() * w * m)))[0]
                tight[m] = (lo, hi)
    say(f"  (a) largest change of brightness with distance, over its mean: {worst_a:.1e}")
    say(f"  (b) largest reading at the slow pulse's spacing: {worst_b:.1e}")
    say(f"  (c) largest miss against 'each version interferes with itself alone': {worst_c:.1e}")
    say("  (d) crowd of 2, readings at the two versions' own spacings: "
        + "; ".join(f"m={m}: {lo:.6f}, {hi:.6f}" for m, (lo, hi) in tight.items()))
    ok_d = all(abs(lo - 0.5) < 1e-9 and abs(hi - 0.5) < 1e-9 for lo, hi in tight.values())
    score("E7", worst_a < 1e-9 and worst_b < 1e-9 and worst_c < 1e-9 and ok_d,
          "same at every distance; nothing at the slow pulse's spacing; each version with itself alone")

    # what is left: tight stripes under an envelope in the route difference
    m, n_versions = 40, 2
    diff, bright, k = crowd_brightness(m, n_versions, base, instants=beat_instants(m, n_versions))
    say("")
    say("  What is left for a crowd of 2 at m = 40: stripes one tight turn apart, their depth against the")
    say("  route difference (in shortest waves): depth = |cos(2 pi difference / m)| by the algebra")
    for d_at in (0, 2, 5, 8, 10, 12, 15, 20):
        sel = (diff >= d_at - 0.55) & (diff <= d_at + 0.55)
        seg = bright[sel]
        depth = (seg.max() - seg.min()) / (seg.max() + seg.min())
        say(f"    difference {d_at:2d}: depth of stripes {depth:.4f}   algebra {abs(np.cos(2 * np.pi * d_at / m)):.4f}")


def first_bright_off_center(distance, gap, wave_numbers_list):
    """The first bright stripe off the center line of a screen at `distance`, openings `gap` apart; exact routes.

    Brightness summed over a beat is the sum over versions of 2 (1 + cos(2 pi k (r2 - r1))) (shown in E7)."""
    guess = distance / gap
    y = np.linspace(0.5 * guess, 1.5 * guess, 200001)
    r1 = np.sqrt(distance ** 2 + (y - gap / 2.0) ** 2)
    r2 = np.sqrt(distance ** 2 + (y + gap / 2.0) ** 2)
    bright = np.zeros_like(y)
    for kj in wave_numbers_list:
        bright += 2.0 * (1.0 + np.cos(2.0 * np.pi * kj * (r2 - r1)))
    return float(y[int(np.argmax(bright))])


def part_b_screen():
    say("")
    say("PART B. A real screen: openings 20 shortest waves apart, exact distances")
    gap = 20.0
    ok8 = ok9 = True
    for distance in (2000.0, 4000.0, 8000.0):
        one = first_bright_off_center(distance, gap, [1.0])
        k = tp.wave_numbers(40, 2)
        crowd = first_bright_off_center(distance, gap, k)
        want_one = distance / gap
        want_crowd = distance / (gap * float(k.mean()))
        say(f"  screen at {distance:6.0f}: one version, first bright stripe at {one:8.3f} (D/a = {want_one:.2f});"
            f" crowd of 2 (m = 40) summed over a beat at {crowd:8.3f} (D/(a k_mid) = {want_crowd:.2f})")
        ok8 = ok8 and abs(one / want_one - 1.0) < 1e-3
        ok9 = ok9 and abs(crowd / want_crowd - 1.0) < 2e-3
    score("E8", ok8, "one version: the spacing is wavelength * D / a, growing in step with D")
    score("E9", ok9, "the crowd summed over a beat: the spacing is that of its middle wave number, growing with D")


def part_b_line_shape():
    say("")
    say("PART B. FIELD (9.5): the fading factor as a crowd spread like the source's natural line")
    kappa, rho = 2.0 * np.pi, 0.02
    half_range = 40.0
    x = np.linspace(kappa - half_range, kappa + half_range, 4000001)
    weight = (rho / np.pi) / ((x - kappa) ** 2 + rho ** 2)
    dx = x[1] - x[0]
    worst = 0.0
    for d in (0.0, 1.0, 5.25, 12.5, 25.0, 50.0):
        numeric = float(np.sum(weight * np.cos(x * d)) * dx)
        closed = float(np.exp(-rho * d) * np.cos(kappa * d))
        worst = max(worst, abs(numeric - closed))
        say(f"  route difference {d:5.2f}: crowd added as brightness {numeric:+.5f}   exp(-rho d) cos(kappa d) {closed:+.5f}")
    score("E10", worst < 2e-3, f"largest miss {worst:.1e}")


def main():
    part_a_field()
    part_a_worlds()
    part_b_crowd()
    part_b_screen()
    part_b_line_shape()
    say("")
    held = sum(1 for _, h in SCORES if h)
    say(f"SCORES: {held} of {len(SCORES)} held: " + ", ".join(f"{n} {'held' if h else 'FAILED'}" for n, h in SCORES))
    out = Path(__file__).resolve().parent / "out" / "neighbors_path_amplitudes_look_run1.txt"
    if out.exists():
        raise SystemExit(f"{out} exists; not overwritten")
    out.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
