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
each tick: 1 in the open, 0 in a wall (the wall swallows, it does not reflect), falling smoothly to 0 in a
border strip so that nothing comes back round the wrapped box. A flat sheet of one wave, its arrow along z,
sent at the wall. The layout is the same on both sides of the line midway between the openings, so the field
with only the far opening open is the mirror image of the field with only the near one open, to rounding
(tested). The field with both open is NOT exactly the sum of the two (it is within about 1 % at a wave length of
8: a closed opening is wall, and this wall sends a little back along itself), so T116 runs both cases.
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


def forward_pair(H, S, k):
    """The beats and patterns (2d by 2) of the two crosswise waves going forward at wave number k."""
    L = np.linalg.norm(H[0])
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    ev, vec = np.linalg.eig(ph[:, None] * S)
    w = -np.angle(ev)
    idx = np.argsort(np.abs(w - (L / 2.0) * np.linalg.norm(k)))[:2]
    return w[idx], vec[:, idx]


def group_speed(H, S, k, dk=1e-4):
    """Cube edges a tick at which a sheet of wave number k moves along k: the slope of the pair's mean beat."""
    nhat = k / np.linalg.norm(k)
    wp, _ = forward_pair(H, S, k + dk * nhat)
    wm, _ = forward_pair(H, S, k - dk * nhat)
    return float((wp.mean() - wm.mean()) / (2 * dk))


def sheet_pattern(H, S, KE, k, arrow):
    """The mix of the forward pair whose gathered arrow E is `arrow` (three numbers, across k)."""
    _, V = forward_pair(H, S, k)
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
