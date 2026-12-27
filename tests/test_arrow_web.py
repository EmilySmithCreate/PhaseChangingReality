"""Tests of graphity.arrow_web (T116): the rule's table, the slab's wiring, one tick, and the layout's mirror.

The table is checked against what the looks of 23 December found (lossless; on the cube edges the published
node's pattern; two crosswise long waves at half a link a tick); the slab's wiring against coordinates worked
out one point at a time; one tick against a plain loop over points; the mirror on a small run."""
import numpy as np
import pytest

from graphity import arrow_web as aw


@pytest.mark.parametrize("kind,d", [("cube", 6), ("face", 12), ("body", 8), ("box", 24)])
def test_table_is_lossless_and_the_two_gatherings_are_separate(kind, d):
    H, opp = aw.steps(kind)
    assert len(H) == d and (H[opp] == -H).all()
    S, KE, KB = aw.node(H)
    assert np.allclose(S.T @ S, np.eye(2 * d), atol=1e-13)
    PE, PB = (3.0 / (2 * d)) * KE.T @ KE, (3.0 / (2 * d)) * KB.T @ KB
    assert np.allclose(PE @ PE, PE, atol=1e-13) and np.allclose(PB @ PB, PB, atol=1e-13)
    assert np.allclose(PE @ PB, 0.0, atol=1e-13)
    assert np.linalg.matrix_rank(PE) == 3 and np.linalg.matrix_rank(PB) == 3


def test_on_the_cube_edges_the_table_has_the_published_node_pattern():
    H, opp = aw.steps("cube")
    S, _, _ = aw.node(H)
    assert np.allclose(np.abs(S)[np.abs(S) > 1e-12], 0.5, atol=1e-13)          # every entry 0 or +-1/2
    assert ((np.abs(S) > 1e-12).sum(axis=1) == 4).all()                         # four in each row
    for i in range(6):
        for a in range(2):
            for b in range(2):
                assert abs(S[2 * i + a, 2 * i + b]) < 1e-13                     # none straight through
                assert abs(S[2 * opp[i] + a, 2 * i + b]) < 1e-13                # none straight back


@pytest.mark.parametrize("kind", ["cube", "face", "box"])
@pytest.mark.parametrize("khat", [(1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0)])
def test_long_waves_are_two_crosswise_waves_at_half_a_link_a_tick(kind, khat):
    H, _ = aw.steps(kind)
    S, KE, _ = aw.node(H)
    khat = np.array(khat, dtype=float) / np.linalg.norm(khat)
    k = 0.02 * khat
    L = np.linalg.norm(H[0])
    w, V = aw.forward_pair(H, S, k)
    assert np.allclose(w / 0.02, L / 2.0, rtol=1e-3)
    E = KE @ V
    assert (np.abs(khat @ E) ** 2).sum() < 1e-6 * (np.abs(E) ** 2).sum()        # nothing lengthwise
    assert aw.group_speed(H, S, k) == pytest.approx(L / 2.0, rel=1e-3)


def test_sheet_pattern_gathers_to_the_arrow_asked_for():
    H, _ = aw.steps("box")
    S, KE, _ = aw.node(H)
    k = (2 * np.pi / 24.0) * np.array([1.0, 0.0, 0.0])
    pat = aw.sheet_pattern(H, S, KE, k, np.array([0.0, 0.0, 1.0]))
    assert np.allclose(KE @ pat, [0.0, 0.0, 1.0], atol=1e-9)


@pytest.mark.parametrize("kind", ["cube", "face", "box"])
def test_slab_wiring_against_coordinates_one_point_at_a_time(kind):
    H, _ = aw.steps(kind)
    slab = aw.Slab((8, 6, 2), H)
    if kind == "cube":
        assert slab.P == 8 * 6 * 2
    else:
        assert slab.P == 8 * 6 * 2 // 2 and (slab.pts.sum(axis=1) % 2 == 0).all()
    rng = np.random.default_rng(3)
    for p in rng.integers(0, slab.P, 40):
        for j, h in enumerate(H):
            want = (slab.pts[p] - h) % slab.dims
            assert (slab.pts[slab.src[p, j]] == want).all()


def test_one_tick_against_a_plain_loop_and_total_kept():
    H, _ = aw.steps("face")
    S, _, _ = aw.node(H)
    slab = aw.Slab((6, 6, 2), H)
    rng = np.random.default_rng(5)
    arr = rng.normal(size=(slab.P, 2 * slab.d)) + 1j * rng.normal(size=(slab.P, 2 * slab.d))
    fast = slab.step(arr.copy(), S)
    slow = np.zeros_like(arr)
    where = {tuple(pt): i for i, pt in enumerate(slab.pts)}
    for q in range(slab.P):
        leaving = S @ arr[q]
        for j, h in enumerate(H):
            p = where[tuple((slab.pts[q] + h) % slab.dims)]
            slow[p, 2 * j:2 * j + 2] = leaving[2 * j:2 * j + 2]
    assert np.allclose(fast, slow, atol=1e-12)
    assert (np.abs(fast) ** 2).sum() == pytest.approx((np.abs(arr) ** 2).sum(), rel=1e-12)
    assert np.array_equal(slab.step(arr.copy(), S), fast)                       # the same again, bit for bit


def test_slab_refuses_an_odd_side():
    H, _ = aw.steps("face")
    with pytest.raises(ValueError):
        aw.Slab((7, 6, 2), H)


@pytest.mark.parametrize("direction", ["x", "xy"])
def test_layout_mask_is_the_same_on_both_sides_and_the_wall_has_two_openings(direction):
    H, _ = aw.steps("face")
    lay = aw.Layout(8, direction)
    slab = aw.Slab(lay.dims(), H)
    both = lay.mask(slab, True, True)
    mir = lay.mirror(slab)
    assert np.array_equal(both, both[mir])
    assert np.array_equal(lay.mask(slab, True, False), lay.mask(slab, False, True)[mir])
    a, t = lay.coords(slab)
    wall = np.abs(a - lay.a_wall) <= lay.wall_thick / 2.0
    open_here = wall & (both > 0)
    assert open_here.any() and (np.abs(np.abs(t[open_here]) - lay.half_sep) <= lay.opening / 2.0 + 1e-9).all()
    assert (both[wall & ~open_here] == 0).all()
    assert both.max() == 1.0 and both.min() == 0.0


def test_one_opening_alone_is_the_mirror_image_of_the_other_alone():
    lay, slab, e_plus, info = aw.run_wall("face", 8, "x", True, False, ticks=60)
    _, _, e_minus, _ = aw.run_wall("face", 8, "x", False, True, ticks=60)
    image = lay.reflect(e_plus[lay.mirror(slab)])
    assert np.abs(e_minus - image).max() < 1e-12 * max(1.0, np.abs(e_plus).max())
    assert info["ticks"] == 60 and info["points"] == slab.P


def test_read_screens_reads_a_planted_standard_pattern():
    H, _ = aw.steps("face")
    lay = aw.Layout(8, "x")
    slab = aw.Slab(lay.dims(), H)
    a, t = lay.coords(slab)
    s_plus = np.array([lay.a_wall, lay.half_sep])
    r_plus = np.hypot(a - s_plus[0], t - s_plus[1])
    e_one = np.zeros((slab.P, 3), dtype=complex)
    e_one[:, 2] = np.exp(2j * np.pi * r_plus / lay.lam)            # a wave of length lam from the + opening
    e_other = lay.reflect(e_one[lay.mirror(slab)])
    for row in aw.read_screens(lay, slab, e_one, e_one + e_other):
        assert row["v_wave"] == pytest.approx(1.0, abs=1e-6)
        assert row["v_sine"] == pytest.approx(0.0, abs=1e-6)
        assert row["best_length_over_lam"] == pytest.approx(1.0, abs=0.002)
        assert row["both_less_sum"] < 1e-12
