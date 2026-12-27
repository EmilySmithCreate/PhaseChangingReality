"""Something released steadily at one point of the face-diagonal web: how its height falls with distance, and
how long a change takes to arrive (T113, 24 December 2026).

The web is one color's face diagonals: the points (x, y, z) of whole numbers with x + y + z even, each joined
to its twelve neighbors at the steps (+-1, +-1, 0), (+-1, 0, +-1), (0, +-1, +-1). Lengths are in cube edges,
so a link has length root 2 and each point owns a volume of 2. Only the points inside a ball of the given
radius are kept; what steps outside is gone (the walk) or held at zero (the wave).

Two rules, both exact arithmetic on arrays, nothing random:

* ``Walk``: an amount on each point for each of the twelve headings. One tick: every amount moves one link
  along its heading; what has left the ball is dropped and counted; then at each point a share ``turn`` of
  every amount forgets its heading and is shared equally over the twelve (the rest keeps going straight);
  then the source adds its amount at the center, equally over the twelve. This is the exact expected density
  of a walker that keeps its heading with chance 1 - turn each tick. turn = 1 is the plain random walk.
  Ours; the published object is the persistent (correlated) random walk, whose long-time limit is diffusion
  (general knowledge, to verify).

* ``Wave``: one number phi on each point, phi(t+1) = 2 phi(t) - phi(t-1) + kappa * (sum over the twelve
  neighbors of phi - 12 phi) + source at the center. The ordinary wave rule on a lattice; its speed for long
  waves is sqrt(4 kappa) cube edges a tick in every direction (the twelve steps satisfy sum e e = 8 times the
  identity), and it is stable for kappa <= 1/4. The "slope" of a link is the difference of phi across it
  over the link's length, the reading in which a link is a rope and phi its sideways displacement.

Neither rule is the toy's energy, and neither is her rule: they are the two simplest ways a steady release at
a point can spread on her web, written so that their falloff and their settling can be read off exactly.
"""
import numpy as np

STEPS = tuple(
    e for e in [(a, b, 0) for a in (1, -1) for b in (1, -1)]
    + [(a, 0, b) for a in (1, -1) for b in (1, -1)]
    + [(0, a, b) for a in (1, -1) for b in (1, -1)]
)
LINK_LENGTH_SQUARED = 2.0
SITE_VOLUME = 2.0


def ball(radius):
    """(mask, r): mask is True on the web's points within ``radius`` of the center; r is each cell's distance.

    The arrays have side 2 * radius + 3: one spare layer on every face, never part of the ball, so that a
    step out of the ball always lands inside the array."""
    radius = int(radius)
    if radius < 2:
        raise ValueError("radius must be at least 2")
    n = 2 * radius + 3
    ax = np.arange(n) - (radius + 1)
    x, y, z = np.meshgrid(ax, ax, ax, indexing="ij")
    r2 = x * x + y * y + z * z
    mask = ((x + y + z) % 2 == 0) & (r2 <= radius * radius)
    return mask, np.sqrt(r2.astype(float))


def center_index(radius):
    c = int(radius) + 1
    return (c, c, c)


def shell_indices(mask, r, d_max):
    """For d = 1 .. d_max, the flat indices of the ball's points whose distance rounds to d."""
    flat_mask = mask.ravel()
    nearest = np.rint(r).astype(int).ravel()
    return {d: np.flatnonzero(flat_mask & (nearest == d)) for d in range(1, int(d_max) + 1)}


def _slices(e):
    """(dst, src) so that a[dst] = a[src] moves every value one step along e."""
    dst, src = [], []
    for s in e:
        if s == 1:
            dst.append(slice(1, None))
            src.append(slice(0, -1))
        elif s == -1:
            dst.append(slice(0, -1))
            src.append(slice(1, None))
        else:
            dst.append(slice(None))
            src.append(slice(None))
    return tuple(dst), tuple(src)


_SLICES = tuple(_slices(e) for e in STEPS)


class Walk:
    """The turning walk's expected amounts. See the module docstring for one tick."""

    def __init__(self, radius, turn, source=1.0):
        if not 0.0 <= turn <= 1.0:
            raise ValueError("turn must lie in [0, 1]")
        self.radius = int(radius)
        self.turn = float(turn)
        self.source = float(source)
        self.mask, self.r = ball(self.radius)
        self._keep = self.mask.astype(float) * (1.0 - self.turn)
        self._maskf = self.mask.astype(float)
        self.n = np.zeros((12,) + self.mask.shape)
        self.center = center_index(self.radius)
        self.tick = 0
        self.injected = 0.0
        self.absorbed = 0.0
        self.total = np.zeros(self.mask.shape)

    def step(self):
        n = self.n
        for j in range(12):
            dst, src = _SLICES[j]
            n[j][dst] = n[j][src]  # numpy copies where the two overlap
        total = n.sum(axis=0)
        everything = float(total.sum())
        total *= self._maskf
        inside = float(total.sum())
        self.absorbed += everything - inside
        share = total * (self.turn / 12.0)
        for j in range(12):
            n[j] *= self._keep  # zero outside the ball, 1 - turn inside
            n[j] += share
        self.total = total  # the amount on each point after moving, before the source adds
        n[(slice(None),) + self.center] += self.source / 12.0
        self.injected += self.source
        self.tick += 1

    def amount_inside(self):
        return float(self.n.sum())


class Wave:
    """The lattice wave rule with a source at the center. ``source`` is a function of the tick."""

    def __init__(self, radius, kappa, source):
        if not 0.0 < kappa <= 0.25:
            raise ValueError("kappa must lie in (0, 1/4] for the rule to be stable")
        self.radius = int(radius)
        self.kappa = float(kappa)
        self.source = source
        self.mask, self.r = ball(self.radius)
        self._maskf = self.mask.astype(float)
        self.phi = np.zeros(self.mask.shape)
        self.old = np.zeros(self.mask.shape)
        self.center = center_index(self.radius)
        self.tick = 0

    @property
    def speed(self):
        return float(np.sqrt(4.0 * self.kappa))

    def step(self):
        phi = self.phi
        lap = -12.0 * phi
        for dst, src in _SLICES:
            lap[dst] += phi[src]
        new = 2.0 * phi - self.old + self.kappa * lap
        new[self.center] += self.source(self.tick)
        new *= self._maskf
        self.old = phi
        self.phi = new
        self.tick += 1

    def slope_squared(self):
        """At each point, the mean over its twelve links of (difference of phi across the link)^2 / length^2."""
        phi = self.phi
        acc = np.zeros(phi.shape)
        for dst, src in _SLICES:
            diff = np.zeros(phi.shape)
            diff[dst] = phi[src]
            diff -= phi
            acc += diff * diff
        return acc / (12.0 * LINK_LENGTH_SQUARED)


def walk_diffusion_constant(turn):
    """Long-time spreading rate of the turning walk, cube edges squared a tick (by hand: the steps of one walker
    are correlated as (1 - turn)^k, so D = (2 / 6) * (2 - turn) / turn). Infinite at turn = 0."""
    if turn == 0:
        return float("inf")
    return (LINK_LENGTH_SQUARED / 6.0) * (2.0 - turn) / turn
