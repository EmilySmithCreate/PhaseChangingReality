"""The second arrow rule of 23 December 2026, run in place on a slab of the web, with a wall of two openings (T116).

OURS, a candidate; not her rule for light until she says so. The rule is the one found as a look in
`sandbox/network_hand_look.py` (run 2, "through") and run in place on a block in
`sandbox/network_hand_block_look.py`; this module is that rule again, in `src`, so that a registered test can
run on it. On the six cube edges it is the published symmetrical condensed node of the transmission-line
method for Maxwell's waves (Johns 1987; `docs/reading/notes/2026-12-23_prior_work_arrow_node_on_diagonals.md`,
checked there against the table as reprinted, the paper itself seen as an abstract only).

THE RULE. On every link, for each direction of travel, an arrow across the link (two numbers, in a frame fixed
for each step). At a point the arriving arrows are gathered two ways, E = their sum and B = the sum of (the
step's direction) x (the arrow); the arrow sent on along the step h is (3/d) [E across h + B x h] less the arrow
that arrived along h, going straight on. As a table: S = 2 PE + 2 PB - 1. It is lossless, and for long waves it
carries exactly two crosswise waves at half a link a tick in every direction (the looks and the audit of 23
December; long waves only: at shorter waves the speed comes to depend on direction).

WHAT IS ADDED HERE (ours). A slab: the web's points in a box wrapped round, thin along z, so that everything is
the same all the way along z. A mask, a number at every point by which the arriving arrows are multiplied after
each tick: 1 in the open, 0 in a wall, falling smoothly to 0 in a border strip so that little comes back round
the wrapped box. The wall sets what arrives on it to zero. That is NOT a wall that sends nothing back: a wall
with no opening sends back 2.8 %, 0.42 %, 0.49 % and 1.0 % of the sheet's squared size at wave lengths 8, 16, 24
and 32 cube edges on the box web (`sandbox/review_checks_dec27_look.py`, X8; corrected 27 December 2026, the
outside review of that date, 1.9: this paragraph used to say "the wall swallows, it does not reflect"). A flat
sheet of one wave, its arrow along z, sent at the wall. The layout is the same on both sides of the line midway
between the openings, so the field with only the far opening open is the mirror image of the field with only the
near one open, to rounding (tested). The field with both open is NOT exactly the sum of the two (in T116's saved
runs the two differ by up to 0.4 to 0.9 % of the largest field at wave lengths 16 to 32, 2.3 % at 8 along a cube
edge and 4.5 % at 8 along a face diagonal: a closed opening is wall, and this wall sends some back), so T116 runs
both cases.

SHORT WAVES (27 December 2026; found by the outside review of that date, 1.1, and rerun by us in
`sandbox/review_checks_dec27_look.py`, X1 and X2). The two crosswise waves are a pair of the update's patterns
that can be FOLLOWED from long waves down, a small step of wave number at a time (`follow_pair`). On the box
web, along a cube's long diagonal (1, 1, 1), the followed pair's packet speed (the slope of its beat against the
wave number) falls from 1.053 cube edges a tick at a wave length of 8 to zero at 7.008 and is negative below
it: -0.868 at 4 root 3 = 6.928, the length of the corkscrew path of ours. A packet of that length along that
direction goes backward. Along a cube edge and along a face diagonal the followed pair still goes forward at
4 root 3 (0.618 and 0.556). `forward_pair` picks its pair by nearness to the long-wave line, which below about
7.1 along (1, 1, 1) is a different pair of patterns from the followed one; it now checks itself against the
followed pair and refuses. T116's eight registered settings are not touched by this: at each of them the two
ways of choosing give the same pair (tested), and the saved speeds are unchanged.
"""
import itertools

import numpy as np

BASES = {"cube": (1, 0, 0), "face": (1, 1, 0), "body": (1, 1, 1), "box": (1, 1, 2)}


def steps(kind):
    """The steps of one kind (rows of whole numbers), and for each the row of its opposite."""
    out = set()
    for perm in set(itertools.permutations(BASES[kind])):
        for sg in itertools.product((1, -1), repeat=3):
            out.add(tuple(int(p * s) for p, s in zip(perm, sg)))
    H = np.array(sorted(out))
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    return H, opp


def frames(H):
    """Two unit arrows across each step (the frame its two numbers are written in)."""
    fr = []
    for h in H.astype(float):
        n = h / np.linalg.norm(h)
        t = np.array([1.0, 0.0, 0.0]) if abs(n[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        e1 = t - n * (n @ t)
        e1 /= np.linalg.norm(e1)
        fr.append((e1, np.cross(n, e1)))
    return fr


def node(H):
    """(S, KE, KB): the point's table (2d by 2d, real), and the two gatherings (3 by 2d each)."""
    d = len(H)
    fr = frames(H)
    KE = np.zeros((3, 2 * d))
    KB = np.zeros((3, 2 * d))
    for i, h in enumerate(H.astype(float)):
        n = h / np.linalg.norm(h)
        for a in range(2):
            KE[:, 2 * i + a] = fr[i][a]
            KB[:, 2 * i + a] = np.cross(n, fr[i][a])
    PE = (3.0 / (2 * d)) * KE.T @ KE
    PB = (3.0 / (2 * d)) * KB.T @ KB
    return 2 * PE + 2 * PB - np.eye(2 * d), KE, KB


def _modes(H, S, k):
    """(beats, patterns) of one tick at wave number k; the patterns come out at right angles to one another.

    One tick on a wave of wave number k is the table times a turn for each step: a lossless (unitary) matrix.
    Its patterns are found as those of a symmetric (Hermitian) mix of it, so that patterns with the same beat
    are still at right angles; each is checked to be a pattern of the tick itself."""
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    M = ph[:, None] * S
    Mh = M.conj().T
    for c in (0.6180339887498949, -1.3247179572447460, 2.2360679774997896):
        _, Z = np.linalg.eigh((M + Mh) / 2.0 + c * (M - Mh) / 2.0j)
        MZ = M @ Z
        ev = np.einsum("ij,ij->j", Z.conj(), MZ)
        if np.abs(MZ - Z * ev[None, :]).max() < 1e-9:
            return -np.angle(ev), Z
    raise AssertionError("the tick's patterns could not be separated")


def _nearest_pair(H, S, k, Q):
    """The two patterns at k most like the plane Q (2d by 2, at right angles): (beats, new plane, how alike)."""
    w, Z = _modes(H, S, k)
    alike = (np.abs(Q.conj().T @ Z) ** 2).sum(axis=0)
    idx = np.argsort(alike)[-2:]
    Qn, _ = np.linalg.qr(Z[:, idx])
    return w[idx], Qn, float(alike[idx].sum() / 2.0)


def _nearest_the_line(H, S, k):
    """The two patterns whose beats are nearest the long-wave line, beat = half a link times the wave number."""
    L = np.linalg.norm(H[0])
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    ev, vec = np.linalg.eig(ph[:, None] * S)
    w = -np.angle(ev)
    idx = np.argsort(np.abs(w - (L / 2.0) * np.linalg.norm(k)))[:2]
    return w[idx], vec[:, idx]


FOLLOW_FROM = 0.05      # the wave number (a wave of 126 cube edges) at which the following starts
FOLLOW_STEP = 0.005     # its largest step of wave number
FOLLOW_ALIKE = 0.98     # a step is halved until the pair is at least this like the pair before it


def follow_pair(H, S, k):
    """The two crosswise forward waves at wave number k, FOLLOWED from a long wave down along k's direction.

    At the wave number FOLLOW_FROM the pair is the two patterns nearest the long-wave line (there is no doubt
    there). From there to k in steps of at most FOLLOW_STEP, each time taking the two patterns most like the pair
    before; a step that leaves the pair less than FOLLOW_ALIKE like the last is halved. Returns (beats, the
    pair's plane as 2d by 2 at right angles, the least likeness met on the way). For k at or below FOLLOW_FROM
    the pair nearest the line is returned as it is."""
    k = np.asarray(k, dtype=float)
    kn = float(np.linalg.norm(k))
    nhat = k / kn
    w, V = _nearest_the_line(H, S, min(kn, FOLLOW_FROM) * nhat)
    Q, _ = np.linalg.qr(V)
    at, h, least = min(kn, FOLLOW_FROM), FOLLOW_STEP, 1.0
    while at < kn:
        nxt = min(at + h, kn)
        wn, Qn, alike = _nearest_pair(H, S, nxt * nhat, Q)
        if alike < FOLLOW_ALIKE and nxt - at > 1e-6:
            h = (nxt - at) / 2.0
            continue
        at, w, Q, least = nxt, wn, Qn, min(least, alike)
        h = min(FOLLOW_STEP, 2.0 * h)
    return w, Q, least


def followed_group_speed(H, S, k, dk=1e-4):
    """Cube edges a tick at which a packet of the FOLLOWED pair moves along k: the slope of its mean beat.

    May be zero or negative (the packet stands or goes backward); nothing is refused here."""
    k = np.asarray(k, dtype=float)
    nhat = k / np.linalg.norm(k)
    _, Q, _ = follow_pair(H, S, k)
    wp, _, _ = _nearest_pair(H, S, k + dk * nhat, Q)
    wm, _, _ = _nearest_pair(H, S, k - dk * nhat, Q)
    return float((wp.mean() - wm.mean()) / (2 * dk))


def forward_pair(H, S, k, check=True):
    """The beats and patterns (2d by 2) of the two patterns nearest the long-wave line at wave number k.

    What is picked: of all the update's patterns at k, the two whose beats are nearest (half a link) times the
    wave number, the line the two crosswise waves lie on when the wave is long. For long waves those two ARE the
    crosswise forward waves. For short waves they need not be (on the box web along (1, 1, 1) they are another
    pair below a wave length of about 7.1 cube edges: the module docstring, "SHORT WAVES"). With `check` (the
    default) the choice is compared with the pair followed from long waves (`follow_pair`), and a ValueError
    says so when they are not the same pair. `check=False` is the choice alone, as this function stood when
    T116 was run; the arithmetic of the choice is unchanged."""
    w, V = _nearest_the_line(H, S, k)
    if check:
        _, Q, least = follow_pair(H, S, k)
        Qv, _ = np.linalg.qr(V)
        alike = float((np.abs(Q.conj().T @ Qv) ** 2).sum() / 2.0)
        if least < 0.9:
            raise ValueError("the crosswise pair could not be followed from long waves down to this wave number")
        if alike < 0.9:
            raise ValueError("at this wave number the two patterns nearest the long-wave line are not the "
                             "crosswise pair followed from long waves (likeness %.3f): the wave is too short "
                             "for this choice in this direction" % alike)
    return w, V


def group_speed(H, S, k, dk=1e-4, check=True):
    """Cube edges a tick at which a sheet of wave number k moves along k: the slope of the pair's mean beat.

    With `check` (the default) the pair is checked at both ends of the slope (`forward_pair`), and a speed that
    is not positive is refused with a ValueError: such a sheet does not go forward."""
    nhat = k / np.linalg.norm(k)
    wp, _ = forward_pair(H, S, k + dk * nhat, check=check)
    wm, _ = forward_pair(H, S, k - dk * nhat, check=check)
    speed = float((wp.mean() - wm.mean()) / (2 * dk))
    if check and not speed > 0.0:
        raise ValueError("the sheet's packet speed is %.4f cube edges a tick: it does not go forward" % speed)
    return speed


def sheet_pattern(H, S, KE, k, arrow, check=True):
    """The mix of the forward pair whose gathered arrow E is `arrow` (three numbers, across k)."""
    _, V = forward_pair(H, S, k, check=check)
    c, *_ = np.linalg.lstsq(KE @ V, np.asarray(arrow, dtype=complex), rcond=None)
    pat = V @ c
    if np.abs(KE @ pat - arrow).max() > 1e-9:
        raise AssertionError("the forward pair cannot make that arrow")
    return pat


class Slab:
    """The web's points in a box of `dims` cube edges, wrapped round every way.

    Steps that keep a point's color (face, box) use one color's points, those with an even sum of coordinates;
    steps that change it (cube, body) use every point. Every side of the box must be even."""

    def __init__(self, dims, H):
        dims = np.array(dims, dtype=int)
        if (dims % 2).any():
            raise ValueError("every side of the box must be even")
        self.dims, self.H, self.d = dims, H, len(H)
        grid = np.indices(tuple(dims)).reshape(3, -1).T
        if int(H[0].sum()) % 2 == 0:
            grid = grid[grid.sum(axis=1) % 2 == 0]
        self.pts = grid
        self.P = len(grid)
        self.index = -np.ones(tuple(dims), dtype=np.int32)
        self.index[grid[:, 0], grid[:, 1], grid[:, 2]] = np.arange(self.P, dtype=np.int32)
        src = np.empty((self.P, self.d), dtype=np.int32)
        for j, h in enumerate(H):
            q = (grid - h[None, :]) % dims[None, :]
            src[:, j] = self.index[q[:, 0], q[:, 1], q[:, 2]]      # the point this arrow left: p - h
        if (src < 0).any():
            raise AssertionError("a step leaves the set of points")
        self.src = src
        self._cols = np.arange(self.d)[None, :]

    def step(self, arr, S, mask=None):
        """One tick: every point sends its arrows on by the table, each arrives one step away; then the mask."""
        leaving = (arr @ S.T).reshape(self.P, self.d, 2)
        arr = leaving[self.src, self._cols, :].reshape(self.P, 2 * self.d)
        if mask is not None:
            arr *= mask[:, None]
        return arr


class Layout:
    """Where everything is, in cube edges, for a wave of length `lam` going along `direction` ('x' or 'xy').

    Along the path (coordinate a, zero at the box's middle): a border strip, the sheet, the wall at a_wall, the
    screens, a border strip. Across it (coordinate t): the two openings at t = +half_sep and -half_sep. All of it
    scales with lam; the numbers are fixed here and are the registered ones."""

    def __init__(self, lam, direction):
        self.lam = float(lam)
        self.direction = direction
        if direction == "x":
            self.n, self.t = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])
        elif direction == "xy":
            self.n, self.t = np.array([1.0, 1.0, 0.0]) / np.sqrt(2), np.array([-1.0, 1.0, 0.0]) / np.sqrt(2)
        else:
            raise ValueError("direction must be 'x' or 'xy'")
        lam = self.lam
        self.a_lo, self.a_hi = -11.0 * lam, 11.0 * lam
        self.t_half = 8.5 * lam
        self.border = 2.0 * lam
        self.a_wall = 1.5 * lam
        self.wall_thick = 3.0
        self.half_sep = 1.5 * lam
        self.opening = lam / 3.0
        self.flat_from, self.flat_to = -8.0 * lam, 0.0
        self.ramp = lam
        self.t_plateau = 5.5 * lam
        self.screens = (3.0, 4.5, 6.0)                 # distances beyond the wall, in wave lengths
        self.read_t = 3.5 * lam
        self.read_diff = 1.5 * lam
        self.travel = 10.3 * lam                       # how far the sheet has gone when the screens are read

    def dims(self):
        if self.direction == "x":
            side = (self.a_hi - self.a_lo, 2 * self.t_half)
        else:
            s = ((self.a_hi - self.a_lo) + 2 * self.t_half) / np.sqrt(2) + 4
            side = (s, s)
        return tuple(int(2 * np.ceil(x / 2.0)) for x in side) + (2,)

    def coords(self, slab):
        """(a, t) of every point of the slab, measured from the box's middle."""
        self.center = np.array([slab.dims[0] // 2, slab.dims[1] // 2, 0])
        rel = slab.pts - self.center[None, :]
        if self.direction == "x":
            return rel[:, 0].astype(float), rel[:, 1].astype(float)
        # whole numbers first, so that a point and its mirror image get exactly opposite t
        return (rel[:, 0] + rel[:, 1]) / np.sqrt(2), (rel[:, 1] - rel[:, 0]) / np.sqrt(2)

    def mask(self, slab, open_plus=True, open_minus=True):
        a, t = self.coords(slab)
        edge = np.minimum.reduce([a - self.a_lo, self.a_hi - a, t + self.t_half, self.t_half - t])
        m = np.ones(slab.P)
        strip = edge < self.border
        m[strip] = np.exp(-0.6 * ((self.border - edge[strip]) / self.border) ** 2)
        m[edge <= 0] = 0.0
        wall = np.abs(a - self.a_wall) <= self.wall_thick / 2.0
        hole = np.zeros(slab.P, dtype=bool)
        if open_plus:
            hole |= np.abs(t - self.half_sep) <= self.opening / 2.0
        if open_minus:
            hole |= np.abs(t + self.half_sep) <= self.opening / 2.0
        m[wall & ~hole] = 0.0
        return m

    def sheet(self, slab, H, S, KE):
        """(the arrows at the start, the wave number, the sheet's speed): a flat sheet, its arrow along z."""
        k = (2 * np.pi / self.lam) * self.n
        pat = sheet_pattern(H, S, KE, k, np.array([0.0, 0.0, 1.0]))
        a, t = self.coords(slab)

        def ramp(x):                                    # 0 at x <= 0, 1 at x >= 1, smooth between
            return np.sin(0.5 * np.pi * np.clip(x, 0.0, 1.0)) ** 2

        env = ramp((a - (self.flat_from - self.ramp)) / self.ramp) * ramp(((self.flat_to + self.ramp) - a) / self.ramp)
        env = env * ramp(((self.t_plateau + self.ramp) - np.abs(t)) / self.ramp)
        rel = (slab.pts - self.center[None, :]).astype(float)
        arr = (env * np.exp(1j * (rel @ k)))[:, None] * pat[None, :]
        return arr, k, group_speed(H, S, k)

    def mirror(self, slab):
        """For every point, the point across the line t = 0 (the same a, the opposite t)."""
        rel = slab.pts - self.center[None, :]
        if self.direction == "x":
            img = np.stack([rel[:, 0], -rel[:, 1], rel[:, 2]], axis=1)
        else:
            img = np.stack([rel[:, 1], rel[:, 0], rel[:, 2]], axis=1)
        q = (img + self.center[None, :]) % slab.dims[None, :]
        out = slab.index[q[:, 0], q[:, 1], q[:, 2]]
        if (out < 0).any():
            raise AssertionError("a point's mirror image is not a point")
        return out

    def reflect(self, E):
        """A gathered arrow carried across the line t = 0: its part along t turns over."""
        return E - 2.0 * (E @ self.t)[:, None] * self.t[None, :]


def run_wall(kind, lam, direction, open_plus=True, open_minus=False, ticks=None):
    """Send the sheet at the wall (by default with only the opening at +t open); return what T116 reads from.

    Returns (layout, slab, E, info): E the gathered arrow (three numbers) at every point after the run."""
    H, _ = steps(kind)
    S, KE, _ = node(H)
    lay = Layout(lam, direction)
    slab = Slab(lay.dims(), H)
    arr, k, speed = lay.sheet(slab, H, S, KE)
    mask = lay.mask(slab, open_plus=open_plus, open_minus=open_minus)
    arr *= (mask > 0)[:, None]
    if ticks is None:
        ticks = int(round(lay.travel / speed))
    if ticks < 1:
        raise ValueError("a run of fewer than one tick: the sheet would not move")
    for _ in range(ticks):
        arr = slab.step(arr, S, mask)
    return lay, slab, arr @ KE.T, {"ticks": ticks, "speed": speed, "points": slab.P,
                                   "dims": [int(x) for x in slab.dims]}


def read_screens(lay, slab, E_one, E_both):
    """T116's readings at each screen, from the field with one opening open and the field with both.

    The field with only the other opening open is the mirror image of E_one. At a screen point the two openings
    alone give brightnesses I1 and I2, and together I12. What the two routes do together is
        C = (I12 - I1 - I2) / (2 root(I1 I2)),
    which for two waves that simply add is the cosine of the angle between their arrows. The standard pattern
    is C = cos(2 pi (r2 - r1) / lam), r1 and r2 the distances from the two openings' middles.

    For each screen: the fit of C to V cos(2 pi diff / lam) + U sin(...), over points with |t| <= read_t and
    |diff| <= read_diff, every stretch of diff counted alike; the wave length that fits C best, over lam; and
    the least brightness of one opening alone in that window, over its greatest (how dim the dimmest point
    used is); and `both_less_sum`, the largest difference there between the field with both open and the sum
    of the two fields with one open, over the largest field with both open (what a closed opening's wall sends
    back: the two-opening field is not exactly the sum, which is why the both-open run is made)."""
    a, t = lay.coords(slab)
    E_other = lay.reflect(E_one[lay.mirror(slab)])
    out = []
    band = 0.4 if lay.direction == "x" else 0.3
    for dist in lay.screens:
        a_screen = lay.a_wall + dist * lay.lam
        if lay.direction == "xy":                      # the nearest line of points
            a_screen = np.round(a_screen * np.sqrt(2)) / np.sqrt(2)
        on = (np.abs(a - a_screen) <= band) & (np.abs(t) <= lay.read_t)
        depth = a_screen - lay.a_wall
        diff = np.hypot(depth, t[on] + lay.half_sep) - np.hypot(depth, t[on] - lay.half_sep)
        keep = np.abs(diff) <= lay.read_diff
        order = np.argsort(t[on][keep])
        diff = diff[keep][order]
        i1 = (np.abs(E_one[on][keep][order]) ** 2).sum(axis=1)
        i2 = (np.abs(E_other[on][keep][order]) ** 2).sum(axis=1)
        i12 = (np.abs(E_both[on][keep][order]) ** 2).sum(axis=1)
        c = (i12 - i1 - i2) / (2.0 * np.sqrt(i1 * i2))
        wgt = np.abs(np.gradient(diff))

        def fit(length):                                # (V, U, what the fit leaves over)
            x = 2 * np.pi * diff / length
            basis = np.stack([np.cos(x), np.sin(x)], axis=1) * np.sqrt(wgt)[:, None]
            sol, *_ = np.linalg.lstsq(basis, c * np.sqrt(wgt), rcond=None)
            left = ((basis @ sol - c * np.sqrt(wgt)) ** 2).sum()
            return sol[0], sol[1], left

        v, u, _ = fit(lay.lam)
        trial = lay.lam * np.linspace(0.8, 1.2, 401)
        fits = [fit(length) for length in trial]
        best = int(np.argmin([f[2] for f in fits]))     # the length that leaves the least over
        out.append({"screen_wavelengths": dist, "points": int(len(diff)), "v_wave": float(v), "v_sine": float(u),
                    "best_length_over_lam": float(trial[best] / lay.lam),
                    "v_at_best": float(np.hypot(fits[best][0], fits[best][1])),
                    "dimmest_over_brightest": float(min(i1.min(), i2.min()) / max(i1.max(), i2.max())),
                    "c_min": float(c.min()), "c_max": float(c.max()),
                    "both_less_sum": float(np.abs(E_both[on][keep] - E_one[on][keep] - E_other[on][keep]).max()
                                           / np.abs(E_both[on][keep]).max())})
    return out
