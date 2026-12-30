"""Two routes to one point under her arrow rule, for T115 (registered 26 December 2026).

HERS (the programme page, piece 9, her decisions of 21 December 2026; the story version, "Where could a version's
arrow come from?"): a version's arrow turns once for each full turn of its corkscrew, so where it points is the
route's length divided by the length of one turn; the tight turn is the shortest wave there is; a photon is the
crowd of its versions adding their arrows, and versions slightly out of step give a sum that rises and falls
slowly, "a long, red wave".

OURS, a stand-in, hers to confirm: HOW the versions are out of step. Here a crowd is n versions whose WAVE
NUMBERS (turns for each shortest wave of route) run evenly from a little under 1 up to 1, the tight turn. That
is even spacing in the number of turns for a length, not in the turn's length: a turn's length is one over the
wave number, and the turn lengths of a crowd of more than two are therefore NOT evenly spaced (corrected
27 December 2026, the outside review of that date, 1.5: this paragraph used to say "turn lengths run evenly";
with two versions the two ways of spacing give the same crowd). The sum of two of them (her two guitar strings)
is the shortest wave's turning inside a slow rise and fall whose full period, sign included, is `m` shortest
waves. Nothing here is the toy's energy, and nothing is random.

Lengths are counted in shortest waves. One shortest wave is `SHORTEST_WAVE` cube edges: three box-diagonal steps
can wind once round a cube's long diagonal and advance 4 root 3 cube edges doing it (`STATE.md`, 24 December
2026). That winding is a path of OURS that the steps allow; no rule yet makes light follow it, and no rule makes
its advance the shortest wave there is (`HYPOTHESIS.md` says so; the outside review of 27 December 2026, 1.2).
So the number is a unit of length here and not a result: it enters no reading, and changing it changes none.

A version with wave number k (turns for each shortest wave of route; k = 1 is the tight turn) arriving by a route
of length r carries the arrow exp(2 pi i k r). At a spot reached by two routes of lengths r1 and r2 the arrows of
every version by both routes are added and the length of the total is squared: the published rule, used as the
story says it is used.

What is read is the brightness as the difference of the two routes, r1 - r2, runs over a whole window at a fixed
mean route (r1 + r2) / 2: moving across the screen changes the difference, moving the screen back changes the
mean. The window is chosen so that every term of the brightness makes a whole number of cycles in it, which makes
the readings below exact sums and not fits.
"""
import numpy as np

SHORTEST_WAVE = 4.0 * np.sqrt(3.0)       # cube edges advanced in one turn of our winding path on the box lane; a unit


def wave_numbers(m, n_versions):
    """Turns for each shortest wave of route, one number for each version: 1 alone, or n evenly from 1 - 2/m to 1.

    The wave numbers are what is evenly spaced; the turn lengths (one over each) are not, for n above 2.
    With two versions the sum is exp(2 pi i (1 - 1/m) r) * 2 cos(2 pi r / m): the slow rise and fall has the full
    period m (its brightness peaks every m / 2). No version turns more tightly than the shortest wave."""
    if m < 4 or int(m) != m:
        raise ValueError("m must be a whole number of at least 4")
    if n_versions < 1 or int(n_versions) != n_versions:
        raise ValueError("n_versions must be a whole number of at least 1")
    if n_versions == 1:
        return np.array([1.0])
    return 1.0 - 2.0 / m + (2.0 / m) * np.arange(n_versions) / (n_versions - 1)


def window_pulses(n_versions):
    """The window of route difference, in slow pulses of length m: 2 for one or two versions, else n - 1.

    Every term of the brightness then makes a whole number of cycles in the window (checked in the tests)."""
    return max(2, int(n_versions) - 1)


def brightness(m, n_versions, mean_route_pulses, samples_per_wave=64):
    """(difference of the two routes, brightness) over one window, at a mean route of `mean_route_pulses` * m.

    Returns two arrays of length samples_per_wave * m * window_pulses(n_versions); the differences start at 0 and
    are evenly spaced; lengths are in shortest waves."""
    k = wave_numbers(m, n_versions)
    w = window_pulses(n_versions)
    n = int(samples_per_wave) * int(m) * w
    diff = np.arange(n) * (w * m / n)
    mean = float(mean_route_pulses) * m
    r1 = mean + diff / 2.0
    r2 = mean - diff / 2.0
    total = np.zeros(n, dtype=complex)
    for kj in k:
        total += np.exp(2j * np.pi * kj * r1) + np.exp(2j * np.pi * kj * r2)
    return diff, (total * total.conj()).real


def harmonic(values, cycles):
    """The cosine and sine parts of `values` at `cycles` whole cycles a window, each over the mean of `values`.

    A brightness mean * (1 + V cos(2 pi cycles x / window)) reads (V, 0): V is the stripes' visibility, 1 for the
    standard two-slit pattern, and its sign says whether the middle stripe is bright or dark."""
    values = np.asarray(values, dtype=float)
    n = len(values)
    if int(cycles) != cycles or not 0 < cycles < n / 2:
        raise ValueError("cycles must be a whole number between 1 and half the number of samples")
    x = 2.0 * np.pi * cycles * np.arange(n) / n
    mean = values.mean()
    return (2.0 * (values * np.cos(x)).mean() / mean, 2.0 * (values * np.sin(x)).mean() / mean)


def slow_cycles(n_versions):
    """Cycles a window of the pattern whose spacing is the slow pulse's full period m: the standard pattern's."""
    return window_pulses(n_versions)


def read(m, n_versions, mean_route_pulses, samples_per_wave=64):
    """Everything T115 reads at one setting, as a dict.

    v_pulse, v_double, v_half: the visibility at the slow pulse's own spacing (the standard pattern for a wave of
    that length), at twice it and at half of it. v_largest_slow and its spacing: the largest visibility among
    all spacings from a quarter of the slow pulse up to the whole window. v_carrier_*: the visibility at the
    spacings of the tightest version, the loosest version and midway (the stripes too fine to see)."""
    diff, bright = brightness(m, n_versions, mean_route_pulses, samples_per_wave)
    w = window_pulses(n_versions)
    c = slow_cycles(n_versions)
    out = {"mean_brightness": float(bright.mean()),
           "v_pulse": harmonic(bright, c)[0], "v_pulse_sine": harmonic(bright, c)[1],
           "v_half": harmonic(bright, 2 * c)[0]}
    out["v_double"] = harmonic(bright, c // 2)[0] if c % 2 == 0 else float("nan")
    best, best_cycles = 0.0, 0
    for cyc in range(1, 4 * c + 1):
        cos_part, sin_part = harmonic(bright, cyc)
        size = float(np.hypot(cos_part, sin_part))
        if size > abs(best) + 1e-12:
            best, best_cycles = (cos_part if abs(cos_part) >= abs(sin_part) else sin_part), cyc
    out["v_largest_slow"] = float(best)
    out["largest_slow_spacing_pulses"] = (w / best_cycles) if best_cycles else float("nan")
    k = wave_numbers(m, n_versions)
    for name, kk in (("v_carrier_loosest", k.min()), ("v_carrier_mid", (k.min() + k.max()) / 2.0),
                     ("v_carrier_tightest", k.max())):
        cyc = kk * w * m
        if abs(cyc - round(cyc)) > 1e-9:
            raise AssertionError("a carrier term does not make whole cycles in the window")
        out[name] = harmonic(bright, int(round(cyc)))[0]
    return out
