"""Box diagonals derived from the edges (graphity.box_diagonals): the steps and their colors, the flat values, the
first-order rule, the light reader against networkx, and the delay near curl. The like-for-like redo of
tests/test_diagonals.py for the owner's lane of 23 December 2026."""
import networkx as nx
import numpy as np
import pytest

from graphity import box_diagonals as bd
from graphity import diagonals, lengths

DIMS = (8, 8, 8)
ROOT6 = np.sqrt(6)


def test_the_24_steps_join_one_color_and_reach_all_of_it():
    assert len(bd.STEPS) == 24
    assert all(sorted(abs(x) for x in s) == [1, 1, 2] for s in bd.STEPS)
    assert all(sum(s) % 2 == 0 for s in bd.STEPS)                      # a step never changes color
    assert all(tuple(-x for x in s) in bd.STEPS for s in bd.STEPS)     # every step has its reverse
    # every point of the starting color on a 6 x 6 x 6 torus is reached, and no point of the other color
    dims = np.array((6, 6, 6))
    seen = {(0, 0, 0)}
    frontier = [(0, 0, 0)]
    while frontier:
        p = frontier.pop()
        for s in bd.STEPS:
            q = tuple(int(x) for x in np.mod(np.array(p) + s, dims))
            if q not in seen:
                seen.add(q)
                frontier.append(q)
    assert len(seen) == 6 ** 3 // 2
    assert all(sum(p) % 2 == 0 for p in seen)


def test_three_steps_wind_once_round_a_body_diagonal():
    winding = [(1, 1, 2), (2, 1, 1), (1, 2, 1)]
    assert all(s in bd.STEPS for s in winding)
    assert tuple(np.sum(winding, axis=0)) == (4, 4, 4)


def test_flat_box_diagonals_are_root_six_and_the_flat_travel_times():
    box = bd.box_lengths(np.zeros((3, 16, 16, 16)))
    assert np.allclose(box, ROOT6)
    assert np.isclose(bd.light_ticks(box, (0, 0, 0), (1, 1, 2)), ROOT6)
    assert np.isclose(bd.light_ticks(box, (0, 0, 0), (4, 0, 0)), 2 * ROOT6)      # (2,1,1) + (2,-1,-1)
    assert np.isclose(bd.light_ticks(box, (0, 0, 0), (6, 6, 0)), 4 * ROOT6)      # x + y grows by 3 a step at most
    assert np.isclose(bd.light_ticks(box, (0, 0, 0), (4, 4, 4)), 3 * ROOT6)      # one turn round the body diagonal
    # the reader's speed by direction, in link lengths a tick
    assert np.isclose(4 / (2 * ROOT6), 0.8165, atol=1e-4)
    assert np.isclose(6 * np.sqrt(2) / (4 * ROOT6), 0.8660, atol=1e-4)
    assert np.isclose(4 * np.sqrt(3) / (3 * ROOT6), 0.9428, atol=1e-4)


def test_a_step_and_its_reverse_cross_the_same_box():
    dims = np.array(DIMS)
    rng = np.random.default_rng(5)
    for _ in range(200):
        p = rng.integers(0, 8, size=3)
        s = np.array(bd.STEPS[int(rng.integers(24))])
        assert bd.step_box(p, s, dims) == bd.step_box(p + s, -s, dims)


def test_a_box_is_crossed_by_exactly_its_own_eight_steps():
    """Pins `step_box` from a box's corners alone (added 24 December 2026 after the day's audit: no test did)."""
    dims = np.array(DIMS)
    e = np.eye(3, dtype=int)
    for a, c in [(0, (2, 3, 4)), (1, (7, 0, 5)), (2, (1, 6, 7))]:     # the last two wrap round the torus
        b1, b2 = [x for x in range(3) if x != a]
        own = set()
        for i in (0, 1):
            for j in (0, 1):
                low = np.array(c) + i * e[b1] + j * e[b2]                             # a corner at the box's lower end
                high = np.array(c) + (1 - i) * e[b1] + (1 - j) * e[b2] + 2 * e[a]     # the corner opposite it
                own.add((tuple(int(x) for x in np.mod(low, dims)), tuple(int(x) for x in high - low)))
                own.add((tuple(int(x) for x in np.mod(high, dims)), tuple(int(x) for x in low - high)))
        assert len(own) == 8
        found = {(p, s) for p in np.ndindex(*DIMS) for s in bd.STEPS if bd.step_box(p, s, dims) == (a, c)}
        assert found == own


def test_one_edge_lengthens_the_boxes_round_it_by_the_first_order_rule():
    delta = np.zeros((3,) + DIMS)
    d = 1e-6
    delta[0, 2, 3, 4] = d                                    # the x-link whose lower point is (2, 3, 4)
    grown = bd.box_lengths(delta) - ROOT6
    cubes = {(2, 3, 4), (2, 2, 4), (2, 3, 3), (2, 2, 3)}     # the four cubes the edge bounds
    expected = np.zeros((3,) + DIMS)
    for a in range(3):
        e = np.eye(3, dtype=int)[a]
        for c in np.ndindex(*DIMS):
            held = sum(tuple(int(x) for x in np.mod(np.array(c) + k * e, DIMS)) in cubes for k in (0, 1))
            if a == 0:
                expected[(a,) + c] = held * (2 / ROOT6) * d / 4          # the long side grows by d/4 a cube
            else:
                expected[(a,) + c] = held * (1 / ROOT6) * d / 8          # a short side is the mean of two cubes
    assert np.allclose(grown, expected, rtol=1e-4, atol=1e-13)
    assert np.count_nonzero(expected[0]) == 8 and np.count_nonzero(expected[1]) == 6
    assert np.isclose(expected[1].max(), (1 / ROOT6) * d / 4)            # a box holding two of the four cubes


def test_uniform_stretch_along_one_axis_exactly():
    d = 0.05
    delta = np.zeros((3,) + DIMS)
    delta[0] = d
    box = bd.box_lengths(delta)
    assert np.allclose(box[0], np.sqrt((2 + 2 * d) ** 2 + 2))            # long axis along the stretch
    assert np.allclose(box[1], np.sqrt((1 + d) ** 2 + 1 + 4))
    assert np.allclose(box[2], np.sqrt((1 + d) ** 2 + 1 + 4))
    assert np.isclose(bd.light_ticks(box, (0, 0, 0), (4, 0, 0)), 2 * np.sqrt((2 + 2 * d) ** 2 + 2))
    # the same stretch on the body diagonals, for the comparison the module's notes make
    assert np.allclose(diagonals.diagonal_lengths(delta), np.sqrt((1 + d) ** 2 + 2))


def test_the_light_reader_against_networkx_on_a_random_field():
    dims = (6, 6, 6)
    rng = np.random.default_rng(11)
    delta = rng.random((3,) + dims) * 0.2 - 0.1
    box = bd.box_lengths(delta)
    g = nx.Graph()
    for p in np.ndindex(*dims):
        if sum(p) % 2:
            continue
        for s in bd.STEPS:
            a, corner = bd.step_box(p, s, np.array(dims))
            q = tuple(int(x) for x in np.mod(np.array(p) + s, dims))
            w = float(box[(a,) + corner])
            if g.has_edge(p, q):
                w = min(w, g[p][q]["weight"])              # two steps can join the same pair on a small torus
            g.add_edge(p, q, weight=w)
    far = nx.single_source_dijkstra_path_length(g, (0, 0, 0))
    targets = [(1, 1, 2), (2, 0, 0), (3, 3, 0), (2, 4, 2), (5, 1, 0), (3, 2, 3), (0, 0, 4), (4, 5, 3)]
    for t in targets:
        assert np.isclose(bd.light_ticks(box, (0, 0, 0), t), far[t], rtol=1e-12)
    assert np.isclose(bd.light_ticks(box, (2, 4, 2), (0, 0, 0)), far[(2, 4, 2)], rtol=1e-12)   # the same both ways


def test_points_of_different_colors_and_odd_sides_are_refused():
    box = bd.box_lengths(np.zeros((3,) + DIMS))
    with pytest.raises(ValueError):
        bd.light_ticks(box, (0, 0, 0), (1, 0, 0))
    with pytest.raises(ValueError):
        bd.light_ticks(bd.box_lengths(np.zeros((3, 7, 8, 8))), (0, 0, 0), (2, 0, 0))


def test_a_relaxed_halo_lengthens_box_diagonals_near_curl_for_negative_alpha():
    f = np.zeros((3,) + DIMS); f[0, 4, 4, 4] = 8.0
    delta, _ = lengths.relax(f, -0.5)
    box = bd.box_lengths(delta)
    assert box[0, 4, 4, 4] > ROOT6 > box[0, 0, 0, 0]
    near = bd.light_ticks(box, (2, 4, 4), (6, 4, 4))
    far = bd.light_ticks(box, (2, 0, 0), (6, 0, 0))
    assert near > far


def test_whole_number_input_gives_the_same_lengths_as_decimal_input():
    # found by the blind outside review of 24 December 2026: the output inherited the input's number type,
    # so a field of whole numbers gave a flat box diagonal of 2, not root 6
    assert np.allclose(bd.box_lengths(np.zeros((3, 6, 6, 6), dtype=int)), ROOT6)
    whole = np.random.default_rng(13).integers(-1, 2, size=(3, 6, 6, 6))
    assert whole.dtype.kind == "i"
    assert np.array_equal(bd.box_lengths(whole), bd.box_lengths(whole.astype(float)))
    assert bd.box_lengths(whole).dtype == np.float64
