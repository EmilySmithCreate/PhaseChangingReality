"""Tests of graphity.arrow_web (T116): the rule's table, the slab's wiring, one tick, and the layout's mirror.

The table is checked against what the looks of 23 December found (lossless; on the cube edges the published
node's pattern; two crosswise long waves at half a link a tick); the slab's wiring against coordinates worked
out one point at a time; one tick against a plain loop over points; the mirror on a small run.

Added 27 December 2026 after the outside review of that date: the cube table against the published one with
its signs (1.13); the crosswise pair followed down to short waves on the box web, where along a cube's long
diagonal its packet stops at a wave length of 7.008 cube edges and goes backward below; and the refusal of
`forward_pair` where its choice is not the followed pair (1.1)."""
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


def _published_node():
    """Johns's table in the block form printed in the encyclopedia article (the reading note of 23 December)."""
    s0 = 0.5 * np.array([[0, 0, 1, -1], [0, 0, -1, 1], [1, 1, 0, 0], [1, 1, 0, 0]], dtype=float)
    z = np.zeros((4, 4))
    return np.block([[z, s0, s0.T], [s0.T, z, s0], [s0, s0.T, z]])


def _relabelings(A, B, signed, first_only=False):
    """(how many, the first found) relabelings of the ports, perm and signs s, with
    B[perm[i], perm[j]] * s[i] * s[j] == A[i, j] for every i and j; signs all +1 unless `signed`."""
    A2, B2 = np.rint(2 * A).astype(int), np.rint(2 * B).astype(int)
    n = len(A2)
    perm, sign, found = [], [], []
    total = 0

    def fits(j, img, sg):
        for i in range(len(perm)):
            if B2[perm[i], img] * sign[i] * sg != A2[i, j] or B2[img, perm[i]] * sign[i] * sg != A2[j, i]:
                return False
        return B2[img, img] == A2[j, j]

    def go(j):
        nonlocal total
        if first_only and total:
            return
        if j == n:
            total += 1
            if not found:
                found.append((list(perm), list(sign)))
            return
        for img in range(n):
            if img in perm:
                continue
            for sg in ((1, -1) if signed else (1,)):
                if fits(j, img, sg):
                    perm.append(img), sign.append(sg)
                    go(j + 1)
                    perm.pop(), sign.pop()

    go(0)
    return total, (found[0] if found else None)


def test_on_the_cube_edges_the_table_is_the_published_node_signs_and_all():
    """The outside review of 27 December 2026, 1.13: the pattern test above would pass with every sign turned
    over. Here the table is carried from labels by direction of travel to labels by port (a pulse arriving at a
    face and the pulse leaving by that face share a label; the arriving pulse travels the opposite way, and its
    frame's second arrow is the port's second arrow turned over) and matched to the published table entry by
    entry, signs included, under a relabeling of the twelve ports found by search."""
    H, opp = aw.steps("cube")
    S, _, _ = aw.node(H)
    fr = aw.frames(H)
    by_port = np.zeros_like(S)
    for j in range(6):
        for b in range(2):
            turn = float(fr[j][b] @ fr[opp[j]][b])          # +1 or -1: the same arrow in the two frames
            assert abs(abs(turn) - 1.0) < 1e-13
            by_port[:, 2 * j + b] = turn * S[:, 2 * opp[j] + b]
    P = _published_node()
    assert np.allclose(P, P.T) and np.allclose(P @ P, np.eye(12))
    assert np.allclose(by_port, by_port.T, atol=1e-13) and np.allclose(by_port @ by_port, np.eye(12), atol=1e-13)
    n, first = _relabelings(by_port, P, signed=True, first_only=True)
    assert n == 1
    perm, sign = first
    Q = np.zeros((12, 12))
    for i in range(12):
        Q[perm[i], i] = sign[i]                              # port i of ours is port perm[i] of theirs, sign s
    assert np.allclose(Q.T @ P @ Q, by_port, atol=1e-13)     # every entry, with its sign
    # The published table's own relabelings: 48 with no sign turned, 768 with signs free (the review's count;
    # the reading note's "96" was wrong). In this module's frames a relabeling with no sign turned does not exist.
    assert _relabelings(P, P, signed=False)[0] == 48
    assert _relabelings(P, P, signed=True)[0] == 768
    assert _relabelings(by_port, P, signed=False)[0] == 0


@pytest.mark.parametrize("kind", ["cube", "face", "body", "box"])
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


ROOT3_TURN = 4.0 * np.sqrt(3.0)      # the corkscrew path's advance, in cube edges
REGISTERED = [("cube", "x", 24), ("face", "x", 24), ("box", "x", 8), ("box", "x", 16), ("box", "x", 24),
              ("box", "x", 32), ("box", "xy", 8), ("box", "xy", 24)]       # T116's eight settings


def _wave_number(direction, lam):
    n = {"x": (1.0, 0.0, 0.0), "xy": (1.0, 1.0, 0.0), "xyz": (1.0, 1.0, 1.0)}[direction]
    n = np.array(n) / np.linalg.norm(n)
    return (2 * np.pi / lam) * n


def test_followed_pair_on_the_box_web_along_the_long_diagonal_slows_stops_and_goes_back():
    """The outside review of 27 December 2026, 1.1, rerun in `sandbox/review_checks_dec27_look.py` (X1): the two
    crosswise waves followed from long waves down, along (1, 1, 1) on the box web."""
    H, _ = aw.steps("box")
    S, _, _ = aw.node(H)
    for lam, want in ((8.0, 1.053), (7.1, 0.552), (ROOT3_TURN, -0.868)):
        k = _wave_number("xyz", lam)
        assert aw.followed_group_speed(H, S, k) == pytest.approx(want, abs=0.002)
        assert aw.follow_pair(H, S, k)[2] > 0.97                                # never lost on the way
    assert aw.followed_group_speed(H, S, _wave_number("xyz", 7.02)) > 0.0       # stops between 7.02 ...
    assert aw.followed_group_speed(H, S, _wave_number("xyz", 7.00)) < 0.0       # ... and 7.00 (7.008)
    w, Q, _ = aw.follow_pair(H, S, _wave_number("xyz", ROOT3_TURN))
    assert np.allclose(w, 1.020597, atol=1e-5)
    E = aw.node(H)[1] @ Q                                                       # still crosswise there
    assert (np.abs(np.ones(3) @ E) ** 2).sum() < 1e-8 * (np.abs(E) ** 2).sum()
    for direction, want in (("x", 0.618), ("xy", 0.556)):                       # forward the other two ways
        assert aw.followed_group_speed(H, S, _wave_number(direction, ROOT3_TURN)) == pytest.approx(want, abs=0.002)


@pytest.mark.parametrize("lam", [7.1, ROOT3_TURN])
def test_forward_pair_refuses_where_its_choice_is_not_the_followed_pair(lam):
    H, _ = aw.steps("box")
    S, KE, _ = aw.node(H)
    k = _wave_number("xyz", lam)
    with pytest.raises(ValueError):
        aw.forward_pair(H, S, k)
    with pytest.raises(ValueError):
        aw.group_speed(H, S, k)
    with pytest.raises(ValueError):
        aw.sheet_pattern(H, S, KE, k, np.array([1.0, -1.0, 0.0]) / np.sqrt(2.0))
    assert aw.group_speed(H, S, k, check=False) < 0.0       # the choice alone, as it stood: a sheet going back
    w, _ = aw.forward_pair(H, S, k, check=False)
    assert abs(w.mean() - aw.follow_pair(H, S, k)[0].mean()) > 0.05             # and another pair of patterns


@pytest.mark.parametrize("kind,direction,lam", REGISTERED)
def test_at_the_registered_settings_the_choice_is_the_followed_pair(kind, direction, lam):
    H, _ = aw.steps(kind)
    S, _, _ = aw.node(H)
    k = _wave_number(direction, lam)
    w, V = aw.forward_pair(H, S, k)                                             # does not refuse
    w0, V0 = aw.forward_pair(H, S, k, check=False)
    assert np.array_equal(w, w0) and np.array_equal(V, V0)                      # the check changes no number
    speed = aw.group_speed(H, S, k)
    assert speed == aw.group_speed(H, S, k, check=False)                        # bit for bit
    assert speed == pytest.approx(aw.followed_group_speed(H, S, k), abs=1e-6)


@pytest.mark.parametrize("direction,lam,saved", [("x", 8, 0.9521162966347196), ("xy", 8, 1.0266338159636845),
                                                 ("xy", 24, 1.2124455702960946)])
def test_the_speeds_saved_by_t116_come_back(direction, lam, saved):
    """The speeds in results/t116_slits_box_*.csv, written on another machine. The speed is a difference of two
    beats over 2e-4, so rounding in the beats (1e-16) shows at 1e-12 to 1e-11 from one machine to the next."""
    H, _ = aw.steps("box")
    S, _, _ = aw.node(H)
    assert aw.group_speed(H, S, _wave_number(direction, lam)) == pytest.approx(saved, abs=1e-10)


def test_the_readers_two_inclusive_limits_count_as_inside():
    """T116's words: at least 0.90, and a best length within 5 % of the wave's own, both limits inside. In binary
    arithmetic abs(1.05 - 1.0) is a hair over 0.05 (the outside review of 27 December 2026, 1.11)."""
    from scripts.analyse_t116 import word

    def rows(v, length):
        return [{"v_wave": str(v), "best_length_over_lam": str(x)} for x in length]

    assert word(rows(0.90, (1.05, 0.95, 1.0))) == "STANDARD AT THE WAVE'S OWN LENGTH"
    assert word(rows(0.95, (1.051, 1.0, 1.0))) == "MIXED"
    assert word(rows(0.899, (1.0, 1.0, 1.0))) == "MIXED"


def test_run_wall_refuses_a_run_of_no_ticks():
    with pytest.raises(ValueError):
        aw.run_wall("face", 8, "x", ticks=0)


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


def test_cube_web_beats_are_the_published_dispersion_relation():
    """Rule 2, added 27 December 2026 (later, after the neighbors were read): on the cube web the tick's beats
    are those of the printed dispersion relation of the symmetrical condensed node, Trenkic's thesis (Nottingham
    1995), eq. (7.22): 4 cos^2(beat) = cos X cos Y + cos Y cos Z + cos Z cos X + 1. Eight of the twelve beats
    obey it; the other four are 0 or pi (still, or flipping every tick). Along a cube edge a packet goes at half
    a link a tick at every wave length (his eq. 7.28); along a cube's long diagonal the relation's low branch
    turns over at X = pi/2, a wave of 4 / root 3 = 2.309 cube edges (read from 7.22 by us)."""
    H, _ = aw.steps("cube")
    S, _, _ = aw.node(H)
    rng = np.random.default_rng(20261227)
    for _ in range(50):
        K = rng.uniform(-np.pi, np.pi, 3)
        w, _ = aw._modes(H, S, K)
        c = np.cos(K)
        miss = np.abs(4.0 * np.cos(w) ** 2 - (c[0] * c[1] + c[1] * c[2] + c[2] * c[0] + 1.0))
        order = np.argsort(miss)
        assert miss[order[:8]].max() < 1e-9
        assert np.allclose(np.abs(np.cos(w[order[8:]])), 1.0, atol=1e-9)
    x = np.array([1.0, 0.0, 0.0])
    for lam in (32.0, 8.0, 4.0 * np.sqrt(3.0)):
        assert abs(aw.followed_group_speed(H, S, (2 * np.pi / lam) * x) - 0.5) < 1e-6
    xyz = np.ones(3) / np.sqrt(3.0)
    assert aw.followed_group_speed(H, S, (2 * np.pi / 2.40) * xyz) > 0
    assert aw.followed_group_speed(H, S, (2 * np.pi / 2.25) * xyz) < 0
    assert aw.followed_group_speed(H, S, (2 * np.pi / (4.0 * np.sqrt(3.0))) * xyz) > 0.45
