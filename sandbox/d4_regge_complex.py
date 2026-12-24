"""Helper for d4_regge_static_look.py: builds two periodic simplicial complexes from their written descriptions.

(1) The D4 complex of R. Kulkarni, "The static weak field of Regge calculus on the D4 lattice" (Zenodo,
    8 December 2026, unreviewed), section 3.1 and Appendix A "Complex":
    points of Z^4 with even coordinate sum; three 16-cells a site (one centered on each odd point x, with
    corners x +- e_mu; one centered on each n + (1/2,1/2,1/2,1/2), with the eight even corners of the unit
    hypercube at n); each 16-cell cut into eight 4-simplices by coning from one of its four diagonals (the
    "spine"): the time diagonal x +- e_0 for the odd cells, and for the others the antipodal pair of sign
    vectors that comes first in lexicographic order with +1 before -1.
(2) The hypercubic lattice with all diagonals of Rocek and Williams (Z. Phys. C 21 (1984) 371, section II):
    each unit hypercube cut into 24 simplices, one for each order in which the four axes can be stepped
    from corner (0,0,0,0) to corner (1,1,1,1); 15 edges a point.

Nothing here is copied from the author's code (it was not opened). Numpy only.
"""
import itertools

import numpy as np

PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]
PAIR_INDEX = {p: n for n, p in enumerate(PAIRS)}
E4 = np.eye(4, dtype=int)


def canon(d):
    """Displacement with its first nonzero component positive, and the sign that was applied."""
    for c in d:
        if c > 0:
            return tuple(int(v) for v in d), 1
        if c < 0:
            return tuple(int(-v) for v in d), -1
    raise ValueError("zero displacement")


def half_cell_pairs(n):
    """The four antipodal pairs of sign vectors of the 16-cell centered on n + (1/2,1/2,1/2,1/2).

    Corner for sign vector s is n + (1 + s)/2; kept when it is an even point. Order: lexicographic with +1
    before -1 (itertools.product over (1, -1) yields exactly that order).
    """
    n = np.asarray(n)
    pairs, seen = [], set()
    for s in itertools.product((1, -1), repeat=4):
        corner = n + (1 + np.array(s)) // 2
        if corner.sum() % 2 != 0 or s in seen:
            continue
        neg = tuple(-v for v in s)
        pairs.append((s, neg))
        seen.add(s)
        seen.add(neg)
    assert len(pairs) == 4
    return pairs


def d4_cell_simplices(center_kind, x, half_spine=0, odd_spine_axis=0):
    """The eight simplices (5 corners each, integer coordinates) of one 16-cell.

    center_kind 'odd': x is the odd center. 'half': x is n, the cell is centered on n + 1/2.
    """
    x = np.asarray(x)
    sims = []
    if center_kind == "odd":
        others = [m for m in range(4) if m != odd_spine_axis]
        for signs in itertools.product((1, -1), repeat=3):
            sims.append([x - E4[odd_spine_axis], x + E4[odd_spine_axis]]
                        + [x + s * E4[o] for s, o in zip(signs, others)])
    else:
        pairs = half_cell_pairs(x)
        spine = pairs[half_spine]
        rest = [p for m, p in enumerate(pairs) if m != half_spine]

        def corner(s):
            return x + (1 + np.array(s)) // 2

        for choice in itertools.product((0, 1), repeat=3):
            sims.append([corner(spine[0]), corner(spine[1])] + [corner(rest[m][c]) for m, c in enumerate(choice)])
    return sims


def d4_simplices(P, half_spine=0, odd_spine_axis=0):
    """All simplices of the D4 complex on the torus of period P (even) in each of the four directions."""
    assert P % 2 == 0
    sims = []
    for x in itertools.product(range(P), repeat=4):
        if sum(x) % 2 == 1:
            sims += d4_cell_simplices("odd", x, half_spine, odd_spine_axis)
        sims += d4_cell_simplices("half", x, half_spine, odd_spine_axis)
    return np.array(sims)


def rw_simplices(P):
    """All simplices of the Rocek-Williams hypercubic lattice on the torus of period P."""
    sims = []
    for x in itertools.product(range(P), repeat=4):
        x = np.array(x)
        for perm in itertools.permutations(range(4)):
            v = [x.copy()]
            for m in perm:
                v.append(v[-1] + E4[m])
            sims.append(v)
    return np.array(sims)


def assemble(sims, P):
    """Edges, triangles (hinges) and incidence tables of a periodic complex given as unwrapped simplices."""
    sims = np.asarray(sims)
    ns = len(sims)
    edge_index, edge_start, edge_disp = {}, [], []
    hinge_index, hinge_edges = {}, []
    simp_edges = np.zeros((ns, 10), dtype=np.int64)
    simp_hinges = np.zeros((ns, 10), dtype=np.int64)
    for s in range(ns):
        V = sims[s]
        for n, (i, j) in enumerate(PAIRS):
            dc, sg = canon(V[j] - V[i])
            start = V[i] if sg > 0 else V[j]
            key = (tuple(int(c) for c in start % P), dc)
            idx = edge_index.get(key)
            if idx is None:
                idx = len(edge_index)
                edge_index[key] = idx
                edge_start.append(key[0])
                edge_disp.append(dc)
            simp_edges[s, n] = idx
        for n, (i, j) in enumerate(PAIRS):
            rest = [m for m in range(5) if m != i and m != j]
            key = tuple(sorted(tuple(int(c) for c in V[m] % P) for m in rest))
            idx = hinge_index.get(key)
            if idx is None:
                idx = len(hinge_index)
                hinge_index[key] = idx
                hinge_edges.append([simp_edges[s, PAIR_INDEX[(rest[0], rest[1])]],
                                    simp_edges[s, PAIR_INDEX[(rest[0], rest[2])]],
                                    simp_edges[s, PAIR_INDEX[(rest[1], rest[2])]]])
            simp_hinges[s, n] = idx
    edge_disp = np.array(edge_disp)
    return {
        "P": P,
        "n_simplices": ns,
        "edge_index": edge_index,
        "edge_start": np.array(edge_start),
        "edge_disp": edge_disp,
        "L0": (edge_disp ** 2).sum(axis=1).astype(float),
        "simp_edges": simp_edges,
        "simp_hinges": simp_hinges,
        "hinge_edges": np.array(hinge_edges, dtype=np.int64),
    }


def class_list(cx, kind):
    """Edge classes (displacements) in a fixed order.

    D4: the 6 bonds in the slice, the 6 time-mixed bonds, then the spines. RW: by length, then by tuple.
    """
    disps = sorted({tuple(int(v) for v in d) for d in cx["edge_disp"]})
    if kind == "d4":
        bonds = [d for d in disps if sum(v * v for v in d) == 2]
        spines = [d for d in disps if sum(v * v for v in d) != 2]
        bonds.sort(key=lambda d: (d[0], tuple(-v for v in d)))
        spines.sort(key=lambda d: (-d[0], tuple(-v for v in d)))
        return bonds + spines
    return sorted(disps, key=lambda d: (sum(v * v for v in d), tuple(-v for v in d)))


def d4_cells_near_origin(reach=3, half_spine=0):
    """16-cells whose corners may include the origin: (kind, center, corners), unwrapped."""
    cells = []
    rng = range(-reach, reach + 1)
    for x in itertools.product(rng, repeat=4):
        xa = np.array(x)
        if sum(x) % 2 != 0:
            corners = [xa + s * E4[m] for m in range(4) for s in (1, -1)]
            cells.append(("odd", xa.astype(float), corners))
        pairs = half_cell_pairs(xa)
        corners = [xa + (1 + np.array(s)) // 2 for p in pairs for s in p]
        kind = "half_even" if sum(x) % 2 == 0 else "half_odd"
        cells.append((kind, xa + 0.5, corners))
    return cells


def rw_cells_near_origin(reach=2):
    cells = []
    for x in itertools.product(range(-reach, reach + 1), repeat=4):
        xa = np.array(x)
        corners = [xa + np.array(c) for c in itertools.product((0, 1), repeat=4)]
        cells.append(("cube", xa + 0.5, corners))
    return cells
