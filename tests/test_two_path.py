"""Tests of graphity.two_path (T115): the arithmetic, not her rule.

A brute-force sum of arrows one spot at a time, the whole-cycle property the exact readings rest on, a planted
pattern read back, and a bit-for-bit repeat. Nothing is random, so there are no seeds."""
import cmath
import math

import numpy as np
import pytest

from graphity import two_path


@pytest.mark.parametrize("m,n_versions,mean", [(10, 1, 3.0), (10, 2, 3.125), (12, 8, 14.25), (20, 2, 651.0625)])
def test_brightness_matches_a_sum_of_arrows_one_spot_at_a_time(m, n_versions, mean):
    diff, bright = two_path.brightness(m, n_versions, mean, samples_per_wave=8)
    k = two_path.wave_numbers(m, n_versions)
    for i in range(0, len(diff), 37):
        r1 = mean * m + diff[i] / 2.0
        r2 = mean * m - diff[i] / 2.0
        total = sum(cmath.exp(2j * math.pi * kj * r1) + cmath.exp(2j * math.pi * kj * r2) for kj in k)
        assert bright[i] == pytest.approx(abs(total) ** 2, rel=1e-9, abs=1e-9)


@pytest.mark.parametrize("m", [10, 20, 40, 80])
@pytest.mark.parametrize("n_versions", [1, 2, 8, 32])
def test_every_version_makes_whole_cycles_in_the_window(m, n_versions):
    k = two_path.wave_numbers(m, n_versions)
    window = two_path.window_pulses(n_versions) * m
    cycles = k * window
    assert np.allclose(cycles, np.round(cycles), atol=1e-9)
    assert k.max() == pytest.approx(1.0)                       # no version tighter than the shortest wave
    if n_versions > 1:
        assert k.min() == pytest.approx(1.0 - 2.0 / m)


def test_two_versions_sum_to_the_shortest_turning_inside_a_slow_pulse_of_full_period_m():
    m = 20
    k = two_path.wave_numbers(m, 2)
    r = np.linspace(0.0, 3.0 * m, 4001)
    total = sum(np.exp(2j * np.pi * kj * r) for kj in k)
    assert np.allclose(np.abs(total), np.abs(2.0 * np.cos(2.0 * np.pi * r / m)), atol=1e-9)


def test_harmonic_reads_back_a_planted_pattern():
    n = 4096
    x = np.arange(n) / n
    planted = 5.0 * (1.0 + 0.3 * np.cos(2 * np.pi * 7 * x) - 0.2 * np.sin(2 * np.pi * 11 * x))
    assert two_path.harmonic(planted, 7) == pytest.approx((0.3, 0.0), abs=1e-12)
    assert two_path.harmonic(planted, 11) == pytest.approx((0.0, -0.2), abs=1e-12)
    assert two_path.harmonic(planted, 5) == pytest.approx((0.0, 0.0), abs=1e-12)


def test_one_version_is_the_standard_pattern_at_its_own_wavelength():
    out = two_path.read(10, 1, 651.0)
    assert out["v_carrier_tightest"] == pytest.approx(1.0, abs=1e-9)
    assert abs(out["v_pulse"]) < 1e-9 and abs(out["v_largest_slow"]) < 1e-9
    assert out["mean_brightness"] == pytest.approx(2.0, abs=1e-9)


def test_read_repeats_bit_for_bit():
    first, second = two_path.read(10, 8, 651.1875), two_path.read(10, 8, 651.1875)
    assert repr(first) == repr(second)                         # repr, since an unread spacing is nan
    assert two_path.read(10, 2, 651.1875) == two_path.read(10, 2, 651.1875)


def test_bad_settings_are_refused():
    with pytest.raises(ValueError):
        two_path.wave_numbers(3, 2)
    with pytest.raises(ValueError):
        two_path.wave_numbers(10, 0)
    with pytest.raises(ValueError):
        two_path.harmonic(np.ones(16), 8)
