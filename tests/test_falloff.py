"""Checks of graphity.falloff (T113): brute force on a networkx graph, what is conserved, symmetry, and that
the same inputs give the same numbers bit for bit. The kernel has no incremental update and nothing random, so
the "exactness of incremental updates" and "same seed" checks of rule 6 take the forms below."""
import itertools

import networkx as nx
import numpy as np
import pytest

from graphity import falloff
from graphity.falloff import STEPS, Walk, Wave, ball, center_index, shell_indices


def _web_graph(radius):
    """The ball as a networkx graph on coordinate triples (center at the origin)."""
    g = nx.Graph()
    rng = range(-radius, radius + 1)
    pts = [p for p in itertools.product(rng, rng, rng) if sum(p) % 2 == 0 and sum(c * c for c in p) <= radius * radius]
    g.add_nodes_from(pts)
    for p in pts:
        for e in STEPS:
            q = (p[0] + e[0], p[1] + e[1], p[2] + e[2])
            if q in g:
                g.add_edge(p, q)
    return g


def _to_array_index(p, radius):
    return tuple(c + radius + 1 for c in p)


def test_the_twelve_steps():
    assert len(STEPS) == 12 and len(set(STEPS)) == 12
    assert all(sum(c * c for c in e) == 2 for e in STEPS)
    assert all(tuple(-c for c in e) in STEPS for e in STEPS)
    outer = sum(np.outer(e, e) for e in STEPS)
    assert np.array_equal(outer, 8 * np.eye(3, dtype=int))  # one speed in every direction for long waves


def test_ball_matches_networkx_point_count_and_degrees():
    radius = 4
    g = _web_graph(radius)
    mask, r = ball(radius)
    assert int(mask.sum()) == g.number_of_nodes()
    assert mask[center_index(radius)]
    # an inside point has all twelve neighbors
    assert g.degree((0, 0, 0)) == 12
    # no point of the ball sits on the spare outer layer
    assert not mask[0].any() and not mask[-1].any() and not mask[:, 0].any() and not mask[:, :, -1].any()


@pytest.mark.parametrize("turn", [0.0, 0.3, 1.0])
def test_walk_against_brute_force(turn):
    radius, ticks, source = 4, 9, 1.0
    g = _web_graph(radius)
    amounts = {(p, j): 0.0 for p in g.nodes for j in range(12)}
    absorbed = 0.0
    for _ in range(ticks):
        moved = {key: 0.0 for key in amounts}
        for (p, j), a in amounts.items():
            if a == 0.0:
                continue
            e = STEPS[j]
            q = (p[0] + e[0], p[1] + e[1], p[2] + e[2])
            if q in g:
                moved[(q, j)] += a
            else:
                absorbed += a
        new = {}
        for p in g.nodes:
            total = sum(moved[(p, j)] for j in range(12))
            for j in range(12):
                new[(p, j)] = (1.0 - turn) * moved[(p, j)] + turn * total / 12.0
        for j in range(12):
            new[((0, 0, 0), j)] += source / 12.0
        amounts = new

    w = Walk(radius, turn, source)
    for _ in range(ticks):
        w.step()
    for (p, j), a in amounts.items():
        assert w.n[(j,) + _to_array_index(p, radius)] == pytest.approx(a, abs=1e-13)
    assert w.absorbed == pytest.approx(absorbed, abs=1e-12)
    assert float(w.n[:, ~w.mask].sum()) == 0.0  # nothing is kept outside the ball


def test_wave_against_brute_force():
    radius, ticks, kappa = 4, 11, 0.2
    g = _web_graph(radius)

    def src(t):
        return 1.0 if t < 3 else -0.5

    phi = {p: 0.0 for p in g.nodes}
    old = dict(phi)
    for t in range(ticks):
        new = {}
        for p in g.nodes:
            nb = 0.0
            for e in STEPS:
                q = (p[0] + e[0], p[1] + e[1], p[2] + e[2])
                nb += phi.get(q, 0.0)  # zero outside the ball
            new[p] = 2.0 * phi[p] - old[p] + kappa * (nb - 12.0 * phi[p])
        new[(0, 0, 0)] += src(t)
        old, phi = phi, new

    w = Wave(radius, kappa, src)
    for _ in range(ticks):
        w.step()
    for p, v in phi.items():
        assert w.phi[_to_array_index(p, radius)] == pytest.approx(v, abs=1e-12)
    assert float(np.abs(w.phi[~w.mask]).sum()) == 0.0

    # the slope of the ropes, against the graph
    s2 = w.slope_squared()
    for p in [(0, 0, 0), (1, 1, 0), (2, 0, 0)]:
        direct = sum((phi.get((p[0] + e[0], p[1] + e[1], p[2] + e[2]), 0.0) - phi[p]) ** 2 for e in STEPS) / 24.0
        assert s2[_to_array_index(p, radius)] == pytest.approx(direct, abs=1e-12)


@pytest.mark.parametrize("turn", [0.25, 1.0])
def test_walk_keeps_count_of_everything(turn):
    w = Walk(6, turn, source=3.0)
    for _ in range(80):
        w.step()
    assert w.absorbed > 0.0  # some has reached the edge by now
    assert w.amount_inside() + w.absorbed == pytest.approx(w.injected, rel=1e-12)
    assert (w.n >= 0.0).all()


def test_walk_before_anything_reaches_the_edge_loses_nothing():
    w = Walk(8, 0.5)
    for _ in range(5):  # five links reach at most distance 5 root 2 < 8
        w.step()
    assert w.absorbed == 0.0
    assert w.amount_inside() == pytest.approx(5.0, rel=1e-14)


def test_plain_walk_is_the_average_over_neighbors():
    radius = 5
    w = Walk(radius, 1.0)
    g = _web_graph(radius)
    dens = {p: 0.0 for p in g.nodes}
    for _ in range(7):
        new = {p: sum(dens[q] for q in g.neighbors(p)) / 12.0 for p in g.nodes}
        dens = new
        dens[(0, 0, 0)] += 1.0
        w.step()
    for p, v in dens.items():
        assert float(w.n[(slice(None),) + _to_array_index(p, radius)].sum()) == pytest.approx(v, abs=1e-13)


def test_results_have_the_cubes_symmetry():
    w = Walk(6, 0.4)
    wv = Wave(6, 0.2, lambda t: 1.0)
    for _ in range(25):
        w.step()
        wv.step()
    for field in (w.total, wv.phi):
        assert np.allclose(field, field.transpose(1, 0, 2), atol=1e-13)
        assert np.allclose(field, field.transpose(2, 1, 0), atol=1e-13)
        assert np.allclose(field, field[::-1], atol=1e-13)
        assert np.allclose(field, field[:, :, ::-1], atol=1e-13)


def test_same_inputs_same_numbers_bit_for_bit():
    def run_walk():
        w = Walk(5, 0.3)
        for _ in range(30):
            w.step()
        return w.n.copy(), w.absorbed

    a, b = run_walk(), run_walk()
    assert np.array_equal(a[0], b[0]) and a[1] == b[1]

    def run_wave():
        w = Wave(5, 0.2, lambda t: np.sin(0.5 * t))
        for _ in range(30):
            w.step()
        return w.phi.copy()

    assert np.array_equal(run_wave(), run_wave())


def test_shells_partition_the_ball():
    radius = 6
    mask, r = ball(radius)
    shells = shell_indices(mask, r, radius)
    counted = sum(len(v) for v in shells.values())
    assert counted == int(mask.sum()) - 1  # every point but the center, each in one shell
    assert len(shells[1]) == 12  # the twelve neighbors, at distance root 2, round to 1


def test_wave_speed_and_spreading_rate_by_hand():
    assert Wave(3, 0.2, lambda t: 0.0).speed == pytest.approx(np.sqrt(0.8))
    assert falloff.walk_diffusion_constant(1.0) == pytest.approx(1.0 / 3.0)
    assert falloff.walk_diffusion_constant(0.25) == pytest.approx(7.0 / 3.0)


def test_spreading_rate_of_a_walk_that_never_turns_is_infinite():
    """Its docstring said so and the division failed (the outside review of 27 December 2026, 1.18)."""
    assert falloff.walk_diffusion_constant(0) == float("inf")
    assert falloff.walk_diffusion_constant(0.0) == float("inf")


def test_bad_inputs_are_refused():
    with pytest.raises(ValueError):
        Walk(5, 1.5)
    with pytest.raises(ValueError):
        Wave(5, 0.3, lambda t: 0.0)
    with pytest.raises(ValueError):
        ball(1)
