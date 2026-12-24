"""A look (sandbox, rule 16), 22 December 2026: what kind of wave can the carrier hold?  (The handoff's test G3,
as an exact look; run at her word, "whatever runs could most quickly disprove this".)

The measurement (general knowledge, to verify): gravity's waves, as detected, stretch space one way and squeeze
it the other, across their direction of travel, and nothing else has been seen in them (the three-detector
events of 2017). A wave that swells everything alike, or that stretches along its own direction of travel, is
a different kind.

Two questions, both exact linear algebra.

PART 1. Which family of links can hold all six numbers of a bend of space at a point?  A small change of space
at a point is six numbers (a symmetric 3 x 3 table h). A link along the unit direction u changes length by the
share u.h.u / 2. A family of links can hold as many of the six as there are independent directions in it.

PART 2. The working model of the handoff (section 3, ours): ONE number phi on each point, travelling as a wave,
with lengths answering in one of the handoff's three labelings (all lengths longer by phi; lengths along the
line to the source longer by phi; lengths across it shorter). How much of such a wave is the measured kind?

EXPECTATIONS, written before computing:
  E1. Cube edges hold 3 of the six, body diagonals 4, face diagonals all 6, and the face diagonals hold them
      with nothing to spare (6 directions for 6 numbers).
  E2. A stretch-and-squeeze wave travelling along a cube axis in its "diagonal" form (the squeeze along x = y,
      the stretch along x = -y) changes no cube edge at all: the edges cannot see it. The face diagonals see it.
  E3. For every labeling and every direction of travel, the working model's wave has NONE of the measured kind
      in it: the stretch-and-squeeze part is exactly zero. So one number on each point cannot be the whole
      carrier, whatever else it gets right.
  E4. The six face-diagonal lengths at a point can carry a pure stretch-and-squeeze wave in any direction, and
      the wave is read back from them exactly.
"""
import itertools
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "out" / "carrier_kind_look_2026-12-22.txt"
lines = []


def say(text=""):
    print(text)
    lines.append(text)


def unit(v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


FAMILIES = {
    "cube edges": [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
    "body diagonals": [(1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)],
    "face diagonals": [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)],
}
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]


def to_six(h):
    return np.array([h[i, j] for i, j in PAIRS])


def length_map(dirs):
    """Rows: links. Columns: the six numbers of h. Entry: the share by which the link's length changes."""
    rows = []
    for d in dirs:
        u = unit(d)
        rows.append([0.5 * u[i] * u[j] * (1 if i == j else 2) for i, j in PAIRS])
    return np.array(rows)


def parts(h, k):
    """Split a change h, for a wave travelling along k, into its kinds. Returns the size of each."""
    k = unit(k)
    P = np.eye(3) - np.outer(k, k)
    across = P @ h @ P
    swell = 0.5 * np.trace(across) * P                 # everything across the travel direction alike
    squeeze = across - swell                           # stretch one way, squeeze the other: the measured kind
    along = (k @ h @ k) * np.outer(k, k)               # along the direction of travel
    mixed = h - across - along                         # part along, part across
    size = lambda m: float(np.sqrt((m * m).sum()))     # noqa: E731
    return dict(squeeze=size(squeeze), swell=size(swell), along=size(along), mixed=size(mixed))


say("PART 1. How many of the six numbers each family of links can hold")
maps = {}
for name, dirs in FAMILIES.items():
    m = length_map(dirs)
    maps[name] = m
    say(f"    {name:<15} {len(dirs)} directions a point; holds {np.linalg.matrix_rank(m)} of 6")
h_cross = np.zeros((3, 3))
h_cross[0, 1] = h_cross[1, 0] = 1.0                    # travelling along z, squeeze along x = y, stretch along x = -y
h_plus = np.diag([1.0, -1.0, 0.0])                     # travelling along z, stretch along x, squeeze along y
for label, h in (("diagonal form", h_cross), ("upright form", h_plus)):
    say(f"    a stretch-and-squeeze wave along a cube axis, {label}: " + "; ".join(
        f"{name} change by {np.round(maps[name] @ to_six(h), 3).tolist()}" for name in FAMILIES))

say()
say("PART 2. The working model's wave (one number on each point): how much of it is the measured kind")
rng = np.random.default_rng(0)
directions = [(0, 0, 1), (1, 1, 0), (1, 1, 1), (3, -1, 2)] + [rng.normal(size=3) for _ in range(200)]
worst = {}
for label, make in (("all lengths longer by phi", lambda k: 2 * np.eye(3)),
                    ("lengths along the line to the source longer by phi", lambda k: 2 * np.outer(k, k)),
                    ("lengths across the line to the source shorter by phi", lambda k: -2 * (np.eye(3) - np.outer(k, k)))):
    w = dict(squeeze=0.0, swell=0.0, along=0.0, mixed=0.0)
    for k in directions:
        k = unit(k)
        p = parts(make(k), k)
        for key in w:
            w[key] = max(w[key], p[key])
    worst[label] = w
    say(f"    {label}: largest over {len(directions)} directions of travel: stretch-and-squeeze {w['squeeze']:.1e}, "
        f"swelling alike {w['swell']:.3f}, along the travel {w['along']:.3f}, mixed {w['mixed']:.1e}")

say()
say("PART 2b. Can the six face-diagonal lengths at a point carry the measured kind in any direction?")
m = maps["face diagonals"]
inv = np.linalg.inv(m)
err = 0.0
for k in directions:
    k = unit(k)
    e1 = unit(np.cross(k, (0.3, 0.5, 0.8)))
    e2 = np.cross(k, e1)
    for h in (np.outer(e1, e1) - np.outer(e2, e2), np.outer(e1, e2) + np.outer(e2, e1)):
        p = parts(h, k)
        assert p["swell"] < 1e-12 and p["along"] < 1e-12 and p["mixed"] < 1e-12
        back = inv @ (m @ to_six(h))
        err = max(err, float(abs(back - to_six(h)).max()))
say(f"    {2 * len(directions)} pure stretch-and-squeeze waves put on the six lengths and read back: largest "
    f"error {err:.1e}; the table that reads them back has condition number {np.linalg.cond(m):.2f}")
for name in ("cube edges", "body diagonals"):
    mm = maps[name]
    lost = 0.0
    for k in directions:
        k = unit(k)
        e1 = unit(np.cross(k, (0.3, 0.5, 0.8)))
        e2 = np.cross(k, e1)
        for h in (np.outer(e1, e1) - np.outer(e2, e2), np.outer(e1, e2) + np.outer(e2, e1)):
            v = to_six(h)
            back = np.linalg.pinv(mm) @ (mm @ v)
            lost = max(lost, float(np.linalg.norm(back - v) / np.linalg.norm(v)))
    say(f"    the same on the {name}: up to {lost:.2f} of a wave is lost (1.00 = not seen at all)")

OUT.parent.mkdir(exist_ok=True)
OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
