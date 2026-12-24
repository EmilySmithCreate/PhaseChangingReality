"""Box diagonals derived from the cube edges, and light on them: `graphity.diagonals` redone for her lane of 23 December.

The owner's decision of 23 December 2026 (HYPOTHESIS, "Light travels the box diagonals, not the body diagonals"):
light's steps are the diagonals of a box of 1 x 1 x 2 cubes, three of them winding once round a body diagonal.
Her request of 24 December: "can you redo the work using box diagonals?" (the code map in TOY.md said the light
code still put light on the body diagonals). This module is that redo, like for like. `graphity.diagonals` is
kept unchanged, because registered results and their tests were made with it.

What is kept from `graphity.diagonals` (the owner's decisions of 28 October, VISION Updates 142, 143): a
diagonal's length is DERIVED from the cube edges by geometry, with no new constant; a photon spends one tick per
unit of a diagonal's length. Two later words of hers bear on these and are NOT settled here: only the diagonals
count and the edges are a way to draw them (22 December), and "the diagonal's length does not matter or change
anything. it moves at the speed of light." (23 December; a longer link taking longer is her working rule for
runs of the same day, not a decision). The edge lengths here are the three axis entries of the stretch at a
cube, nothing more.

Here, ours:

* A box-diagonal step is any arrangement of (+-1, +-1, +-2): 24 steps. The sum of a step's parts is even, so a
  step joins two points of the same color, and the 24 steps reach every point of the starting point's color
  ((2,1,1) + (2,-1,-1) = (4,0,0); (1,1,2) + (1,-1,-2) = (2,0,0); then (1,1,2) - (0,0,2) = (1,1,0)).
* A step from point p with parts s crosses the box whose lower corner is p + min(s, 0) and whose LONG axis is the
  axis of the part of size 2. The box is two cubes stacked along that axis: lower corners c and c + e_long. A
  step and its reverse cross the same box.
* The box's side along its long axis is the SUM of its two cubes' edge lengths along that axis; its side along
  each short axis is the MEAN of the two cubes' edge lengths along it (a cube's edge length along an axis is the
  mean of its four edges, as in `graphity.diagonals.cube_edge_lengths`). The box's four diagonals all have the
  length sqrt(a^2 + b^2 + long^2). Flat: sqrt(1 + 1 + 4) = sqrt(6).
* First order, one edge along axis a lengthened by d. It bounds four cubes, each longer by d/4 along a. A box
  whose long axis is a and which holds one of them: its long side grows by d/4, its diagonals by (2/sqrt(6)) d/4.
  A box whose long axis is another axis: if it holds one of the four cubes its side along a grows by d/8 and its
  diagonals by (1/sqrt(6)) d/8; if it holds two of them, d/4 and (1/sqrt(6)) d/4. Tests check all three.
* The light reader: the shortest path in ticks over box-diagonal steps between two points of one color
  (Dijkstra), ticks being the summed diagonal lengths. Checked against networkx on a random field (a test).

In flat space the reader's light is not equally fast in every direction (exact, ours): to (4,0,0) it needs two
steps, to (6,6,0) four and to (4,4,4) three, so its speed is 0.8165 along a cube edge, 0.8660 along a face
diagonal, 0.9428 along a body diagonal and 1 along a box diagonal, in units of one link length a tick. On the body
diagonals the same reader gives 0.5774 along a cube edge and 1 along a body diagonal. This is a ray that may only
zigzag; the wave rules of `sandbox/network_arrow_look.py` are the other picture and are not in this module.
"""
import heapq
from itertools import permutations, product

import numpy as np

from graphity.diagonals import cube_edge_lengths

STEPS = sorted({tuple(a * b for a, b in zip(perm, signs))
                for perm in set(permutations((1, 1, 2))) for signs in product((1, -1), repeat=3)})
assert len(STEPS) == 24
ROOT6 = float(np.sqrt(6.0))


def box_lengths(delta):
    """(3, L, L, L): for each long axis a and each box (by lower corner c), the length of the box's diagonals."""
    l = cube_edge_lengths(delta)
    out = np.empty(l.shape, dtype=float)
    for a in range(3):
        b, c = [x for x in range(3) if x != a]
        long_side = l[a] + np.roll(l[a], -1, a)
        side_b = (l[b] + np.roll(l[b], -1, a)) / 2.0
        side_c = (l[c] + np.roll(l[c], -1, a)) / 2.0
        out[a] = np.sqrt(long_side ** 2 + side_b ** 2 + side_c ** 2)
    return out


def step_box(p, s, dims):
    """The box a step s from point p crosses: (long axis, lower corner as a tuple on the torus)."""
    s = np.asarray(s)
    a = int(np.argmax(np.abs(s)))
    corner = tuple(int(x) for x in np.mod(np.asarray(p) + np.minimum(s, 0), dims))
    return a, corner


def same_color(src, dst):
    """Two points are of one color when their coordinate sums differ by an even number."""
    return (int(np.sum(src)) - int(np.sum(dst))) % 2 == 0


def light_ticks(box, src, dst):
    """Shortest path in ticks over box-diagonal steps from src to dst (tuples), on the torus of box.shape[1:].

    `box` is the array of `box_lengths`. src and dst must be of one color; every side of the torus must be even,
    so that color is defined on it.
    """
    dims = np.array(box.shape[1:])
    if np.any(dims % 2):
        raise ValueError("every side of the torus must be even for the two colors to be defined")
    if not same_color(src, dst):
        raise ValueError("a box diagonal joins points of one color; src and dst are of different colors")
    src = tuple(int(x) for x in np.mod(src, dims))
    dst = tuple(int(x) for x in np.mod(dst, dims))
    dist = {src: 0.0}
    heap = [(0.0, src)]
    while heap:
        d, p = heapq.heappop(heap)
        if p == dst:
            return d
        if d > dist[p]:
            continue
        pa = np.array(p)
        for s in STEPS:
            a, corner = step_box(pa, s, dims)
            q = tuple(int(x) for x in np.mod(pa + s, dims))
            nd = d + box[(a,) + corner]
            if nd < dist.get(q, np.inf):
                dist[q] = nd
                heapq.heappush(heap, (nd, q))
    raise RuntimeError("unreachable")
