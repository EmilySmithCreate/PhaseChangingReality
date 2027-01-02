"""The tape on all 24 ways on, in one place (31 December 2026, UTC). A sandbox module, not a result.

Ours. Standard library only (networkx only inside `box_cycles`). It is imported by
`tape24_closing_proof_look.py` and `rings_on_24_look.py`; it checks nothing itself.

WHY. On 31 December 2026 she said her eight ways on are the eight cubes round a point, three boxes in
each: 24 ways on, every step of the lattice, and then: "back  exactly is one of the 24." The handover's
code (`docs/handoffs/geometry_handover_2026-12-31/tape_lattice.py`) knows only eight of the 24 (the last
step turned a third of the way round a pole). This module carries the handover's definitions over to all
24, with exact arithmetic throughout (fractions, no decimals).

WHAT IS DEFINED (all ours, hers to rename or change)

  Steps       The 24 box diagonals (+-2, +-1, +-1) and their rearrangements, as in the handover (G-2).
  Rigid carry For any two steps exactly one rotation of the cube takes the first to the second (checked
              in the proof look). Carrying the tape by that rotation is the rigid carry. For the code's
              eight it is the handover's third of a turn about a pole.
  Plain fold  The least rotation that takes the old step to the new one (handover G-7), here as a matrix
              of fractions. Straight on: no rotation. Straight back: not one rotation (any line across
              the step will do); see "Straight back" below.
  End turn    The turn of the tape about its own length by which the rigid carry differs from the plain
              fold, as a point on the unit circle c + q s with s x s = -6 (so the angle has cosine c and
              sine q x root 6). It comes in five sizes only: nothing; half a turn; and the angles of
                  Z_A = (-5 + 4 s)/11   117.036 degrees   (tight turns)
                  Z_B = ( 1 + 2 s)/5     78.463 degrees   (wide bends; quarter turns that keep color)
                  Z_C = ( 5 + 2 s)/7     44.415 degrees   (quarter turns that change color)
              either way round.
  Hand        The sign of the end turn: +1, -1, or 0 where the end turns by nothing or by half a turn.
              On the code's eight this is the handover's hand (G-6; checked in the proof look).
  Kind        A way on is named by the dot product d of the old step and the new one (the bend of the
              path is arccos(d / 6)); see KIND_NAME.
  Nets        Round a closed run: right-handed less left-handed end turns of each size (a for A, b for B,
              c for C), the number of half turns, and the number of straight backs.
  Closing     `closes_as_tape`: a = b = c = 0 and the half turns even in number. The reason for every
              size is in `tape24_closing_proof_look.py`.
  Straight back  The cube's one rotation that takes a step to its reverse is a half turn about one line
              across the step. Here the tape is carried round a straight back by that rotation, and its
              end is turned by nothing. That is a choice (ours); what the other choice does is in
              `rings_on_24_look.py`.
"""
from __future__ import annotations

import itertools
import math
from fractions import Fraction as F

# ----------------------------------------------------------------------------- steps
V = sorted(
    {
        tuple(a * b for a, b in zip(p, s))
        for p in set(itertools.permutations((2, 1, 1)))
        for s in itertools.product((1, -1), repeat=3)
    }
)
POLES = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def neg(a):
    return (-a[0], -a[1], -a[2])


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def color(v):
    """The step's color: the direction its two-cube box points (x, y or z)."""
    return "xyz"[[abs(c) for c in v].index(2)]


def cube_of(v):
    """Which of the eight cubes round the point the step goes into."""
    return tuple(1 if c > 0 else -1 for c in v)


# ----------------------------------------------------------------------------- the cube's 24 rotations
def rotations():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = [[0] * 3 for _ in range(3)]
            for i in range(3):
                m[i][perm[i]] = signs[i]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            if det == 1:
                out.append(tuple(tuple(r) for r in m))
    return out


ROTS = rotations()
IDENT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def apply(m, x):
    return tuple(sum(m[i][j] * x[j] for j in range(3)) for i in range(3))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def rot_order(m):
    """How many times the rotation must be repeated to come back to none: 1, 2, 3 or 4."""
    p, k = m, 1
    while p != IDENT:
        p, k = matmul(m, p), k + 1
    return k


# the rigid carry: the rotation of the cube that takes step v to step w
CARRY = {}
for _v in V:
    for _m in ROTS:
        CARRY[(_v, apply(_m, _v))] = _m


# ----------------------------------------------------------------------------- plain fold and end turn, exact
def skew(k):
    return ((0, -k[2], k[1]), (k[2], 0, -k[0]), (-k[1], k[0], 0))


def plain_fold(v, w):
    """The least rotation taking step v to step w, as fractions. Not defined for w = -v."""
    if w == v:
        return tuple(tuple(F(x) for x in r) for r in IDENT)
    if w == neg(v):
        raise ValueError("straight back: the least rotation is not one rotation")
    d = dot(v, w)
    k = cross(v, w)
    kk = dot(k, k)  # 36 - d x d
    c = F(d, 6)
    s = skew(k)
    return tuple(
        tuple((c if i == j else 0) + (1 - c) * F(k[i] * k[j], kk) + F(s[i][j], 6) for j in range(3))
        for i in range(3)
    )


def turn_about(w, z):
    """The rotation about step w by the angle of the unit number z = (c, q), meaning c + q s."""
    c, q = z
    s = skew(w)
    return tuple(
        tuple((c if i == j else 0) + (1 - c) * F(w[i] * w[j], 6) + q * s[i][j] for j in range(3))
        for i in range(3)
    )


def end_unit(v, w):
    """The tape's end turn at the way on v -> w: rigid carry against plain fold, as (c, q). None for w = -v."""
    if w == v:
        return (F(1), F(0))
    if w == neg(v):
        return None
    r = matmul(CARRY[(v, w)], transpose(plain_fold(v, w)))
    c = (r[0][0] + r[1][1] + r[2][2] - 1) / 2
    q = (r[2][1] - r[1][2]) / (2 * w[0])
    return (c, q)


# ----------------------------------------------------------------------------- numbers c + q s with s x s = -6
ONE = (F(1), F(0))
MINUS = (F(-1), F(0))
Z_A = (F(-5, 11), F(4, 11))
Z_B = (F(1, 5), F(2, 5))
Z_C = (F(5, 7), F(2, 7))
SIZES = {"A": Z_A, "B": Z_B, "C": Z_C}


def mul(a, b):
    return (a[0] * b[0] - 6 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(z):
    return (z[0], -z[1])


def power(z, n):
    if n < 0:
        z, n = conj(z), -n  # on the unit circle the inverse is the mirror number
    out = ONE
    for _ in range(n):
        out = mul(out, z)
    return out


def degrees(z):
    return math.degrees(math.atan2(float(z[1]) * math.sqrt(6), float(z[0])))


def size_and_hand(z):
    if z == ONE:
        return ("0", 0)
    if z == MINUS:
        return ("half", 0)
    for name, u in SIZES.items():
        if z == u:
            return (name, 1)
        if z == conj(u):
            return (name, -1)
    return ("other", 0)


# ----------------------------------------------------------------------------- the 24 ways on
KIND_NAME = {
    6: "straight on",
    5: "tight turn",
    4: "quarter turn, color kept",
    3: "half turn, bend 60",
    2: "half turn, bend 71, color kept",
    1: "quarter turn, color changed",
    -1: "wide bend",
    -2: "half turn, bend 109, color kept",
    -3: "fold",
    -4: "half turn, bend 132, color kept",
    -5: "half turn, bend 146",
    -6: "straight back",
}
KINDS = sorted(KIND_NAME, reverse=True)
CODE_KINDS = (5, -1, -3)  # the handover's eight: tight turns, wide bends, folds

Z = {}  # (v, w) -> end turn as a unit number; straight back: ONE, by the choice in the docstring
WAY = {}  # (v, w) -> (kind d, size, hand)
for _v in V:
    for _w in V:
        _d = dot(_v, _w)
        if _d == -6:
            Z[(_v, _w)] = ONE
            WAY[(_v, _w)] = (_d, "0", 0)
            continue
        _z = end_unit(_v, _w)
        Z[(_v, _w)] = _z
        WAY[(_v, _w)] = (_d,) + size_and_hand(_z)

NEXT24 = {v: [w for w in V if w != neg(v)] for v in V}  # every way on but straight back


def _whole(z):
    den = z[0].denominator * z[1].denominator // math.gcd(z[0].denominator, z[1].denominator)
    return (int(z[0] * den), int(z[1] * den)), den


WHOLE = {k: _whole(z) for k, z in Z.items()}  # the same unit numbers as (p + q s) / den with p, q, den whole


def turns_of(steps):
    n = len(steps)
    return [(steps[i], steps[(i + 1) % n]) for i in range(n)]


def nets(steps):
    """(a, b, c, half turns, straight backs) round a closed run of steps."""
    a = b = c = half = back = 0
    for t in turns_of(steps):
        d, size, hand = WAY[t]
        if d == -6:
            back += 1
        elif size == "A":
            a += hand
        elif size == "B":
            b += hand
        elif size == "C":
            c += hand
        elif size == "half":
            half += 1
    return a, b, c, half, back


def closes_as_tape(steps):
    """The three nets zero and the half turns even in number (the proof look gives the reason)."""
    a, b, c, half, _ = nets(steps)
    return a == b == c == 0 and half % 2 == 0


def end_product(steps):
    """The product of the end turns round a closed run, as ((p, q), den) with whole p, q, den: (p + q s)/den."""
    p, q, den = 1, 0, 1
    for t in turns_of(steps):
        (a, b), dd = WHOLE[t]
        p, q = p * a - 6 * q * b, p * b + q * a
        den *= dd
    return (p, q), den


def back_by_nothing_exact(steps):
    (p, q), den = end_product(steps)
    return q == 0 and p == den


def back_by_thirds_exact(steps):
    """The tape comes back turned by a whole number of thirds: the product of the end turns, cubed, is 1."""
    (p, q), den = end_product(steps)
    p2, q2 = p * p - 6 * q * q, 2 * p * q
    p3, q3 = p2 * p - 6 * q2 * q, p2 * q + q2 * p
    return q3 == 0 and p3 == den ** 3


def makeup(steps):
    """How many of each kind of way on, in the order of KINDS (straight on first, straight back last)."""
    out = dict.fromkeys(KINDS, 0)
    for t in turns_of(steps):
        out[WAY[t][0]] += 1
    return tuple(out[d] for d in KINDS)


def points_of(steps, start=(0, 0, 0)):
    p, out = start, []
    for v in steps:
        out.append(p)
        p = add(p, v)
    return out, p


def box_cycles(a, b, c):
    """Every closed run of three or more steps inside a box a x b x c that visits no point twice (networkx)."""
    import networkx as nx

    pts = list(itertools.product(range(a + 1), range(b + 1), range(c + 1)))
    inside = set(pts)
    g = nx.Graph()
    g.add_nodes_from(pts)
    for p in pts:
        for v in V:
            q = add(p, v)
            if q in inside:
                g.add_edge(p, q)
    for cy in nx.simple_cycles(g):
        n = len(cy)
        if n >= 3:
            yield [tuple(cy[(i + 1) % n][k] - cy[i][k] for k in range(3)) for i in range(n)]
