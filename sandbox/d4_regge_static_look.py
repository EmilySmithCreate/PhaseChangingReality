"""Sandbox look, 23 December 2026: an independent reproduction of one headline number of an unreviewed preprint.

Target (rule 13: a target, not a confirmation): R. Kulkarni, "The static weak field of Regge calculus on the D4
lattice: exact linear solution and second-order operator tests", Zenodo, 8 December 2026,
doi:10.5281/zenodo.20952333 (called A below), and its companion "The static limit of D4 is not the FCC
Laplacian", self-hosted, 4 September 2026 (called B). Neither is peer reviewed. The author's code was NOT
opened. Everything below is built from the definitions written in the papers' text:
the complex (A section 3.1 and Appendix A), Regge's action (A Eq. 1), the rest-mass source (A Eqs. 2, 3),
the gauge directions (A Eq. 9), the read-out (A Eq. 11).

What is computed. The second variation of Regge's action about the flat lattice (automatic differentiation on
a periodic 6^4 block, then a Fourier sum over lattice translations: a 15 x 15 matrix H(k)); the static linear
problem H l = 8 pi J for a plane-wave rest-mass density (A Eq. 7), on the representative orthogonal to the four
gauge directions (A section 4.1); the two numbers of A Eq. (11):
    A(k)     = -k^2 h00(k) / (8 pi rho(k))           (Newton's law with the right strength gives 1)
    gamma(k) = tr(P h P) / (-2 h00(k))               (space part over time part; general relativity gives 1)
with h the metric read off the 12 bond amplitudes by the pseudo-inverse of the map h -> d^a d^b h_ab.

==========================================================================================================
EXPECTATIONS, WRITTEN BEFORE THE FIRST RUN (23 December 2026). Nothing below this line was edited after a run
except the section "CHANGES AFTER THE FIRST RUN" at the very end of this docstring.
==========================================================================================================

VALIDATION OF THE MACHINERY (rule 2: reproduce before extending). All must pass before R1 is read.
 V1  Counts on the 6^4 torus: 648 points, 9720 edges (15 a point), 32,400 triangles (50 a point), 15,552
     simplices (24 a point). Source: B section 3 ("at L = 6 the 648 nodes, 9720 edges, 32,400 hinges and
     15,552 simplices"); A section 3.1 ("Each site carries three 16-cells and 24 simplices"); A Table 1
     (15 edge classes: 6 + 6 + 1 + 2). The 50 also follows from Euler's count on a torus (ours).
 V2  Flat lattice: the deficit angle is zero at every triangle (|deficit| < 1e-12), for the D4 complex and
     for the Rocek-Williams hypercubic lattice. Source: A Appendix A ("all deficits vanish to 1e-15").
 V3  Schlafli's identity on a randomly perturbed complex: the gradient of the action equals
     sum over triangles of (deficit) x (gradient of the area), relative difference < 1e-9.
     Source: A Appendix A ("holds to a relative 1e-12"); Regge 1961 by way of A.
 V4  Automatic differentiation against central finite differences of the gradient, one Hessian column:
     relative difference < 1e-6.
 V5  The four vertex-displacement directions (A Eq. 9) are zero modes of H(k) at random k, |H g| < 1e-10 |g|,
     on both lattices.
 V6  Rocek-Williams lattice, published count: at a generic k the 15 x 15 matrix has exactly 5 zero modes
     (4 displacements + the hyperbody diagonal) and rank 10. Source: Rocek and Williams 1984 sections III-V,
     as read in docs/reading/notes/regge_light_paths_2026-12-23.md, Q4.
 V7  Rocek-Williams lattice, published limit ("the free theory of small fluctuations of a Regge skeleton
     about flat space gives the correct continuum limit"): for a random symmetric 4 x 4 matrix eps and edge
     amplitudes d^a d^b eps_ab, the lattice quadratic form (1/2) c^T H(k) c equals the continuum one,
     -(v/4) eps . G_lin(k)[eps], v = volume a point, G_lin = the linearized Einstein tensor built in this
     file from the definitions of the Christoffel symbols and the Ricci tensor. Expect ratio -> 1 as k -> 0:
     |ratio - 1| < 1e-3 at |k| = 0.025, and the deviation falling about 4-fold for each halving of k.
     The overall sign and the factor rest on S_R ~ (1/2) integral sqrt(g) R (A, below Eq. 1) and on the
     variation of that integral being -G^ab (general knowledge, to verify); the check is that two
     independently built objects agree.
 V8  Rocek-Williams lattice with a rest-mass source built the same way as A's (a constant metric fitted by
     least squares to the edges of each unit hypercube, the hyperbody diagonal left out because the action
     does not see it): A(k) -> 1 and gamma(k) -> 1. This one is OURS (an inference from V7 and from general
     relativity's weak field having gamma = 1), not a published number; it tests the source and read-out code.

THE REPRODUCTION.
 R1  (the headline; A abstract, section 4.1, Table 2) On the D4 complex, along [100], [110], [111], [123]:
     A(k) -> 1 and gamma(k) -> 1 as k -> 0. The paper: "In every direction the normalization extrapolates to
     A(0) = 1, and gamma to gamma(0) = 1, to better than 1e-6."
     Our read: fit A0 + a2 k^2 + a4 k^4 to k = 0.0125, 0.025, 0.05, 0.1, 0.15, 0.2 (the paper fits k <= 0.2).
     REPRODUCED if |A0 - 1| < 1e-4 and |gamma0 - 1| < 1e-4 in all four directions; "at the paper's precision"
     if < 1e-6. The limit must not depend on the conventions listed under R2; all are run and all reported.
 R2  (secondary; A Table 2) The k^2 coefficients, [A-1]/k^2 and [gamma-1]/k^2:
        [100] -0.111 +0.097 ;  [110] 0.000 -0.010 ;  [111] +0.037 -0.028 ;  [123] 0.000 -0.004.
     The text does not fully fix two conventions, so they are fixed here, before the run:
       source: "point" = each cell's weight is its volume (2/3) times the density at the cell's center
               (A section 5.1 calls the Table 2 values those "of a point-like source"); PRIMARY.
               "cell" = the density integrated over the cell exactly (A Eq. 2 read literally).
       bond position: "mid" = a bond's amplitude sits at the bond's midpoint; PRIMARY.
               "start" = at its starting point.
     REPRODUCED if all eight coefficients are within 0.002 of the table under the primary pair. If the limits
     pass and the coefficients do not, that is reported as "limits reproduced, coefficients not".
 R3  (A section 4.2) "In every case the bond Hessian H(k) agrees with the original one to 1e-10 at random k"
     for three other spine choices: the second and the third antipodal pair in the half-integer cells, and
     the axis-1 diagonal in place of the time diagonal in the odd cells. Expect max difference < 1e-9.
 R4  (A section 3.3) Every Hessian row and column belonging to a spine is zero (< 1e-12);
     (A section 6.3) the third derivative of the action along one spine is 3/4 for every spine;
     (A section 6.3) for a constant strain h the spine's own second derivative is (1/4)(d^a d^b h_ab - h_aa).
 R5  (B Eq. 4) In an orthonormal basis of symmetric 4 x 4 matrices, the metric part of H(k) per unit |k|^2 has
     eigenvalues 0 (four times), -1/2 (five times), +1 (once), for any direction of k, as k -> 0.
     In our normalization (second variation a lattice point, volume 2 a point) the continuum form gives
     exactly these numbers, so the scale is expected to match as well as the ratios.
 R6  (B Eq. 5) For the static conformal change, squared lengths changed by 2 phi |d|^2 with phi a cosine,
     (1/2) c^T H c / Delta_stat(k) = -1, where Delta_stat(k) = 4 sum_{i<j} cos k_i cos k_j + 4 sum_i cos k_i - 24
     (B Eq. 2): "Along [1000] the ratio is -1 to 1e-10 at every lattice size tested (L = 6, 8, 10)"; off axis the
     deviation is 1.35e-2, 4.14e-3, 1.67e-3 along [1100] and 1.44e-2, 4.28e-3, 1.71e-3 along [1110], at
     k = (2 pi / L) n. B does not say where on an edge phi is taken; two placements are declared: the edge's
     midpoint, and the mean of its two ends. REPRODUCED if one placement gives all nine numbers to the digits
     quoted. B's triangulation is not described beyond "an explicit D4 subdivision"; A's is used here.
 R7  (B Table 1, Eq. 8) Integer sums over the bond sets: T1111, T1122 = 8, 4 (12 in-slice bonds); 4, 0 (the 12
     cross-slice bonds projected, +-e_i with weight two); 12, 4 (both; ratio 3). Delta_stat = -6 k^2 + (1/2) k^4
     + O(k^6) in every direction.

NOT ATTEMPTED (said here so that silence is not read as success): A's position-space tori and Table 3;
everything at second order (A sections 6, 6.1-6.4, Tables 4, 5: beta, the spines without a real root);
B's Green's function, its anisotropy 3.4e-5, the control series and the monopole test (B sections 4, 5).

Run:  <jax python> -I sandbox/d4_regge_static_look.py      (about a minute; writes sandbox/out/..., never overwrites)

==========================================================================================================
CHANGES AFTER THE FIRST RUN (run 1 is kept as sandbox/out/d4_regge_static_look_2026-12-23.txt):
 1. V4 FAILED in run 1 for the D4 complex, by a fault of the check and not of the Hessian: the column compared
    was that of edge number 0, which on the D4 complex is a spine, whose column is exactly zero (R4), so the
    "relative difference" divided rounding noise by rounding noise (1.47e+06). On the Rocek-Williams lattice
    edge 0 is an ordinary edge and the same check gave 9.8e-11. In run 2 the column compared is that of the
    first edge class at the origin (a bond on D4), and the threshold is unchanged. Nothing else was changed:
    the seed, the conventions, the thresholds and every other number are those of run 1.
 2. No convention was added or tuned after R2 failed in run 1.
==========================================================================================================
"""
import itertools
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np  # noqa: E402

import d4_regge_complex as dc  # noqa: E402
import d4_regge_action as da  # noqa: E402

jnp = da.jnp
SEED = 20261223
KS = [0.0125, 0.025, 0.05, 0.1, 0.15, 0.2]
DIRS = {"[100]": (1, 0, 0), "[110]": (1, 1, 0), "[111]": (1, 1, 1), "[123]": (1, 2, 3)}
TABLE2 = {"[100]": (-0.111, 0.097), "[110]": (0.000, -0.010), "[111]": (0.037, -0.028), "[123]": (0.000, -0.004)}
COMPS = [(m, n) for m in range(4) for n in range(m, 4)]

_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    _lines.append(s)


# ---------------------------------------------------------------------------------------------------------
# Hessian in Fourier space
# ---------------------------------------------------------------------------------------------------------
def bloch_entries(cx, fn, classes):
    """Nonzero second derivatives between the 15 edges at the origin and all edges, with displacements.

    Midpoint convention: an edge of class a starting at x sits at x + d_a / 2.
    """
    P = cx["P"]
    L0 = jnp.asarray(cx["L0"])
    cidx = {d: n for n, d in enumerate(classes)}
    cls_of_edge = np.array([cidx[tuple(int(v) for v in d)] for d in cx["edge_disp"]])
    darr = np.array(classes, dtype=float)
    origin = (0, 0, 0, 0)
    bb, aa, rr, vv = [], [], [], []
    for b, d in enumerate(classes):
        v = np.zeros(len(cx["L0"]))
        v[cx["edge_index"][(origin, d)]] = 1.0
        col = np.asarray(fn["hvp"](L0, jnp.asarray(v)))
        for e in np.nonzero(np.abs(col) > 1e-13)[0]:
            dx = ((cx["edge_start"][e] + P // 2) % P) - P // 2
            assert np.all(dx > -(P // 2)), "torus too small: ambiguous displacement"
            a = cls_of_edge[e]
            bb.append(b)
            aa.append(a)
            rr.append(dx + 0.5 * (darr[a] - darr[b]))
            vv.append(col[e])
    return {"b": np.array(bb), "a": np.array(aa), "r": np.array(rr), "v": np.array(vv), "n": len(classes),
            "d": darr}


def H_of_k(ent, k):
    H = np.zeros((ent["n"], ent["n"]), dtype=complex)
    np.add.at(H, (ent["b"], ent["a"]), ent["v"] * np.exp(1j * (ent["r"] @ np.asarray(k, dtype=float))))
    return H


def gauge_vectors(d, k):
    """A Eq. (9) for u = u0 exp(i k x), midpoint convention, the common factor i dropped: 4 sin(k.d/2) d_mu."""
    return 4.0 * np.sin(d @ k / 2.0)[:, None] * d


def metric_map(d):
    """Rows d^a d^b h_ab in the 10 components (m <= n); off-diagonal components counted twice."""
    return np.array([[dd[m] * dd[n] * (1.0 if m == n else 2.0) for (m, n) in COMPS] for dd in d])


def eps_from_comps(x):
    e = np.zeros((4, 4))
    for (m, n), val in zip(COMPS, x):
        e[m, n] = val
        e[n, m] = val
    return e


def einstein_lin(k, eps):
    """Linearized Einstein tensor of h = eps exp(i k x) on flat Euclidean space, from the definitions.

    Christoffel (first order): Gamma^a_bc = (i/2)(k_b eps_ac + k_c eps_ab - k_a eps_bc).
    Ricci (first order): R_bd = d_a Gamma^a_bd - d_d Gamma^a_ab. Einstein: G = R_bd - (1/2) delta_bd R.
    """
    gam = 0.5j * (np.einsum("b,ac->abc", k, eps) + np.einsum("c,ab->abc", k, eps) - np.einsum("a,bc->abc", k, eps))
    ric = 1j * np.einsum("a,abd->bd", k, gam) - 1j * np.einsum("d,aab->bd", k, gam)
    ric = ric.real
    return ric - 0.5 * np.eye(4) * np.trace(ric)


# ---------------------------------------------------------------------------------------------------------
# Source
# ---------------------------------------------------------------------------------------------------------
def source_entries(cells, fit_set, classes):
    """(class, coefficient, offset, kind) for J = dI_m/dL at the origin's edges; A Eqs. (2), (3) at flat space.

    For each cell: least-squares constant metric from its edges in fit_set; d sqrt(g00) = (1/2) d g00.
    """
    cidx = {d: n for n, d in enumerate(classes)}
    out = []
    for kind, center, corners in cells:
        if not any(not np.any(c) for c in corners):
            continue
        rows, keys = [], []
        for u, v in itertools.combinations(corners, 2):
            dcan, sg = dc.canon(v - u)
            if dcan not in fit_set:
                continue
            start = u if sg > 0 else v
            rows.append([dcan[m] * dcan[n] * (1.0 if m == n else 2.0) for (m, n) in COMPS])
            keys.append((tuple(int(c) for c in start), dcan))
        w = np.linalg.pinv(np.array(rows))[0]
        for (start, dcan), wi in zip(keys, w):
            if start == (0, 0, 0, 0):
                out.append((cidx[dcan], 0.5 * wi, center - 0.5 * np.array(dcan), kind, len(rows)))
    return out


def J_of_k(src, n, k, weight):
    J = np.zeros(n, dtype=complex)
    for a, coef, off, kind, _ in src:
        J[a] += coef * weight[kind] * np.exp(1j * (off @ k))
    return J


def simplex_cos_integral(V, k, npts=10):
    """Integral of cos(k.y) over the 4-simplex with corners V (5 x 4), Gauss-Legendre after a Duffy map."""
    x, w = np.polynomial.legendre.leggauss(npts)
    x, w = 0.5 * (x + 1.0), 0.5 * w
    u1, u2, u3, u4 = np.meshgrid(x, x, x, x, indexing="ij")
    w4 = np.einsum("i,j,k,l->ijkl", w, w, w, w)
    e = [V[1] - V[0], V[2] - V[1], V[3] - V[2], V[4] - V[3]]
    y = (V[0][None, None, None, None, :] + u1[..., None] * e[0] + (u1 * u2)[..., None] * e[1]
         + (u1 * u2 * u3)[..., None] * e[2] + (u1 * u2 * u3 * u4)[..., None] * e[3])
    jac = abs(np.linalg.det(np.array(e))) * u1 ** 3 * u2 ** 2 * u3
    return float(np.sum(w4 * jac * np.cos(y @ k)))


def cell_form_factor(kind, k):
    """Integral of cos(k.y) over one 16-cell centered on the origin (exactly A's W_c for a plane wave)."""
    if kind == "odd":
        pairs = [(dc.E4[m].astype(float), -dc.E4[m].astype(float)) for m in range(4)]
    else:
        n = np.zeros(4, dtype=int) if kind == "half_even" else np.array([0, 0, 0, 1])
        pairs = [(0.5 * np.array(s), -0.5 * np.array(s)) for s, _ in dc.half_cell_pairs(n)]
    tot = 0.0
    for choice in itertools.product((0, 1), repeat=3):
        V = np.array([pairs[0][0], pairs[0][1]] + [pairs[m + 1][c] for m, c in enumerate(choice)])
        tot += simplex_cos_integral(V, k)
    return tot


# ---------------------------------------------------------------------------------------------------------
# Static linear response
# ---------------------------------------------------------------------------------------------------------
def static_response(H, d, J, k3, start_convention=False):
    """Solve H c = 8 pi J on the complement of the gauge directions; read A and gamma (A Eq. 11)."""
    k = np.array([0.0, *k3])
    G = gauge_vectors(d, k)
    U, s, _ = np.linalg.svd(G, full_matrices=True)
    assert s[3] > 1e-8 * s[0], "gauge vectors degenerate"
    Q = U[:, 4:]
    rhs = 8.0 * np.pi * J
    Hq = Q.T @ H @ Q
    c = Q @ np.linalg.solve(Hq, Q.T @ rhs)
    resid = np.linalg.norm(H @ c - rhs) / np.linalg.norm(rhs)
    gauge_leak = np.linalg.norm(H @ G) / (np.linalg.norm(H) * np.linalg.norm(G))
    M = metric_map(d)
    cc = c.astype(complex)
    if start_convention:
        cc = cc * np.exp(-0.5j * (d @ k))
    hx = np.linalg.pinv(M) @ cc
    h = eps_from_comps(hx.real)
    him = float(np.max(np.abs(hx.imag)))
    k2 = float(k @ k)
    khat = np.array(k3) / np.sqrt(k2)
    Pp = np.eye(3) - np.outer(khat, khat)
    A = -k2 * h[0, 0] / (8.0 * np.pi)
    gamma = np.trace(Pp @ h[1:, 1:] @ Pp) / (-2.0 * h[0, 0])
    nonmetric = np.linalg.norm(c - M @ (np.linalg.pinv(M) @ c)) / np.linalg.norm(c)
    return {"A": A, "gamma": gamma, "resid": resid, "gauge_leak": gauge_leak, "cond": np.linalg.cond(Hq),
            "h_imag": him, "nonmetric": nonmetric, "h": h}


def fit_limit(ks, vals):
    """Least squares for v0 + v2 k^2 + v4 k^4; returns (v0, v2)."""
    ks = np.array(ks)
    X = np.stack([np.ones_like(ks), ks ** 2, ks ** 4], axis=1)
    coef, *_ = np.linalg.lstsq(X, np.array(vals), rcond=None)
    return coef[0], coef[1]


# ---------------------------------------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------------------------------------
def machinery_checks(name, cx, fn, rng, first_class):
    res = {}
    L0 = jnp.asarray(cx["L0"])
    area, deficit = fn["areas_and_deficits"](L0)
    res["max_flat_deficit"] = float(np.max(np.abs(np.asarray(deficit))))
    res["max_flat_grad"] = float(np.max(np.abs(np.asarray(fn["grad"](L0)))))
    Lp = jnp.asarray(cx["L0"] * (1.0 + 0.02 * rng.uniform(-1, 1, size=len(cx["L0"]))))
    _, defp = fn["areas_and_deficits"](Lp)
    g_auto = np.asarray(fn["grad"](Lp))
    g_schl = np.asarray(fn["grad_frozen"](Lp, defp))
    res["schlafli_rel"] = float(np.linalg.norm(g_auto - g_schl) / np.linalg.norm(g_auto))
    res["perturbed_max_deficit"] = float(np.max(np.abs(np.asarray(defp))))
    v = np.zeros(len(cx["L0"]))
    v[cx["edge_index"][((0, 0, 0, 0), first_class)]] = 1.0  # run 1 used edge 0, a spine on D4 (zero column)
    col = np.asarray(fn["hvp"](L0, jnp.asarray(v)))
    t = 1e-5
    fd = (np.asarray(fn["grad"](jnp.asarray(cx["L0"] + t * v))) - np.asarray(fn["grad"](jnp.asarray(cx["L0"] - t * v)))) / (2 * t)
    res["hvp_vs_fd_rel"] = float(np.linalg.norm(col - fd) / np.linalg.norm(col))
    say(f"  [{name}] flat: max |deficit| = {res['max_flat_deficit']:.2e}, max |gradient| = {res['max_flat_grad']:.2e}")
    say(f"  [{name}] perturbed 2%: max |deficit| = {res['perturbed_max_deficit']:.3f}; Schlafli relative difference = {res['schlafli_rel']:.2e}")
    say(f"  [{name}] one Hessian column, autodiff vs finite differences: relative difference = {res['hvp_vs_fd_rel']:.2e}")
    return res


def null_count(Hk, tol=1e-9):
    ev = np.linalg.eigvalsh(0.5 * (Hk + Hk.conj().T))
    return int(np.sum(np.abs(ev) < tol * np.max(np.abs(ev)))), ev


def continuum_ratio(ent, vol, rng, kmag):
    khat = rng.normal(size=4)
    khat /= np.linalg.norm(khat)
    x = rng.normal(size=10)
    eps = eps_from_comps(x)
    out = []
    for km in kmag:
        k = km * khat
        H = H_of_k(ent, k).real
        c = np.einsum("ea,ab,eb->e", ent["d"], eps, ent["d"])
        q_lat = 0.5 * c @ H @ c
        q_cont = -(vol / 4.0) * np.sum(eps * einstein_lin(k, eps))
        out.append(q_lat / q_cont)
    return out


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    verdict = {}
    say("d4_regge_static_look.py   run started", time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
    say("seed", SEED, "| numpy", np.__version__, "| jax", da.jax.__version__)
    say("")

    # ---------------- the two complexes ----------------
    say("=== Building the complexes ===")
    P = 6
    cx = dc.assemble(dc.d4_simplices(P), P)
    cls = dc.class_list(cx, "d4")
    npts = P ** 4 // 2
    counts = (npts, len(cx["L0"]), len(cx["hinge_edges"]), cx["n_simplices"])
    say(f"  D4, 6^4 torus: points {counts[0]}, edges {counts[1]}, triangles {counts[2]}, simplices {counts[3]}")
    say(f"  D4 edge classes ({len(cls)}): {cls}")
    verdict["V1 counts 648/9720/32400/15552, 15 classes"] = (counts == (648, 9720, 32400, 15552) and len(cls) == 15)
    Pr = 4
    cr = dc.assemble(dc.rw_simplices(Pr), Pr)
    clr = dc.class_list(cr, "rw")
    say(f"  Rocek-Williams, 4^4 torus: points {Pr ** 4}, edges {len(cr['L0'])}, triangles {len(cr['hinge_edges'])}, simplices {cr['n_simplices']}; classes {len(clr)}")
    fn = da.make_functions(cx)
    fr = da.make_functions(cr)
    say(f"  ({time.time() - t0:.0f} s)")

    say("\n=== V2-V4 machinery ===")
    m_d4 = machinery_checks("D4", cx, fn, rng, cls[0])
    m_rw = machinery_checks("RW", cr, fr, rng, clr[0])
    verdict["V2 flat deficits zero (both lattices)"] = max(m_d4["max_flat_deficit"], m_rw["max_flat_deficit"]) < 1e-12
    verdict["V3 Schlafli identity (both)"] = max(m_d4["schlafli_rel"], m_rw["schlafli_rel"]) < 1e-9
    verdict["V4 autodiff vs finite differences (both)"] = max(m_d4["hvp_vs_fd_rel"], m_rw["hvp_vs_fd_rel"]) < 1e-6

    ent = bloch_entries(cx, fn, cls)
    enr = bloch_entries(cr, fr, clr)
    say(f"\n  Hessian entries kept: D4 {len(ent['v'])}, RW {len(enr['v'])}; largest displacement component: D4 {np.max(np.abs(ent['r'])):.1f}, RW {np.max(np.abs(enr['r'])):.1f}")

    say("\n=== V5, V6 zero modes at random k ===")
    worst_g = {"D4": 0.0, "RW": 0.0}
    worst_im = 0.0
    nulls = {"D4": set(), "RW": set()}
    for trial in range(5):
        k = rng.uniform(-1.0, 1.0, size=4)
        for nm, en in (("D4", ent), ("RW", enr)):
            Hk = H_of_k(en, k)
            worst_im = max(worst_im, float(np.max(np.abs(Hk.imag))), float(np.max(np.abs(Hk - Hk.T))))
            G = gauge_vectors(en["d"], k)
            worst_g[nm] = max(worst_g[nm], float(np.linalg.norm(Hk @ G) / (np.linalg.norm(Hk) * np.linalg.norm(G))))
            nz, ev = null_count(Hk.real)
            nulls[nm].add(nz)
            if trial == 0:
                say(f"  [{nm}] k = {np.round(k, 3)}: eigenvalues {np.array2string(np.sort(ev), precision=4, suppress_small=True)}")
    say(f"  largest imaginary or antisymmetric part of H(k), midpoint convention: {worst_im:.2e}")
    say(f"  |H g| / (|H| |g|) for the four displacement directions: D4 {worst_g['D4']:.2e}, RW {worst_g['RW']:.2e}")
    say(f"  number of zero modes at 5 random k: D4 {sorted(nulls['D4'])} (expected 7 = 4 + 3 spines), RW {sorted(nulls['RW'])} (expected 5)")
    verdict["V5 displacements are zero modes (both)"] = max(worst_g.values()) < 1e-10
    verdict["V6 RW: exactly 5 zero modes, rank 10"] = nulls["RW"] == {5}
    verdict["   D4: exactly 7 zero modes (4 + 3 spines), rank 8"] = nulls["D4"] == {7}

    say("\n=== V7 lattice quadratic form over the continuum one (random k direction, random eps) ===")
    kmag = [0.2, 0.1, 0.05, 0.025]
    ok7 = True
    for nm, en, vol in (("RW", enr, 1.0), ("D4", ent, 2.0)):
        for rep in range(2):
            r = continuum_ratio(en, vol, rng, kmag)
            dev = [x - 1.0 for x in r]
            say(f"  [{nm}] |k| = {kmag}: ratio - 1 = " + ", ".join(f"{x:+.3e}" for x in dev)
                + "   ; fall per halving: " + ", ".join(f"{dev[i] / dev[i + 1]:.2f}" for i in range(3)))
            if nm == "RW":
                ok7 = ok7 and abs(dev[-1]) < 1e-3 and all(3.0 < dev[i] / dev[i + 1] < 5.0 for i in range(3))
            else:
                verdict["   D4: quadratic form -> continuum (same test)"] = verdict.get("   D4: quadratic form -> continuum (same test)", True) and abs(dev[-1]) < 1e-3
    verdict["V7 RW: quadratic form -> continuum, k^2 approach"] = ok7

    # ---------------- sources ----------------
    bonds = list(range(12))
    d_b = ent["d"][bonds]
    src_d4 = source_entries(dc.d4_cells_near_origin(3), set(cls[:12]), cls)
    nb = {e[4] for e in src_d4}
    say(f"\n  D4 source: {len(src_d4)} (cell, bond) terms at the origin's 12 bonds; bonds a cell: {sorted(nb)}; cells a bond: {len(src_d4) / 12:.1f}")
    hyper = (1, 1, 1, 1)
    keep_rw = [n for n, d in enumerate(clr) if d != hyper]
    src_rw = source_entries(dc.rw_cells_near_origin(2), set(clr) - {hyper}, clr)

    def run_static(en, idx, src, k3, weight, start=False):
        k = np.array([0.0, *k3])
        Hk = H_of_k(en, k).real[np.ix_(idx, idx)]
        J = J_of_k(src, en["n"], k, weight)
        assert np.max(np.abs(J.imag)) < 1e-12
        return static_response(Hk, en["d"][idx], J.real[idx], k3, start)

    say("\n=== V8 (ours) Rocek-Williams lattice, rest-mass source, static response ===")
    ok8 = True
    for nm, n3 in DIRS.items():
        u = np.array(n3) / np.linalg.norm(n3)
        rs = [run_static(enr, keep_rw, src_rw, km * u, {"cube": 1.0}) for km in KS]
        A0, A2 = fit_limit(KS, [r["A"] for r in rs])
        g0, g2 = fit_limit(KS, [r["gamma"] for r in rs])
        say(f"  {nm}: A0 - 1 = {A0 - 1:+.2e}, gamma0 - 1 = {g0 - 1:+.2e}; k^2 coefficients {A2:+.4f}, {g2:+.4f}; solve residual at k = {KS[0]}, {KS[-1]}: {rs[0]['resid']:.1e}, {rs[-1]['resid']:.1e}")
        ok8 = ok8 and abs(A0 - 1) < 1e-4 and abs(g0 - 1) < 1e-4
    verdict["V8 (ours) RW: A -> 1 and gamma -> 1"] = ok8

    # ---------------- R1, R2 ----------------
    say("\n=== R1, R2  D4 complex: A(k) and gamma(k), A Eq. (11) ===")
    vol_cell = 2.0 / 3.0
    ff_check = {kd: cell_form_factor(kd, np.zeros(4)) for kd in ("odd", "half_even", "half_odd")}
    say(f"  cell volumes by quadrature (expected 2/3 each): {ff_check}")
    results = {}
    for src_name in ("point", "cell"):
        for pos in ("mid", "start"):
            say(f"\n  -- source: {src_name}; bond position: {pos}" + ("   (PRIMARY)" if (src_name, pos) == ("point", "mid") else ""))
            for nm, n3 in DIRS.items():
                u = np.array(n3) / np.linalg.norm(n3)
                rs = []
                for km in KS:
                    k = np.array([0.0, *(km * u)])
                    if src_name == "point":
                        wt = {kd: vol_cell for kd in ("odd", "half_even", "half_odd")}
                    else:
                        wt = {kd: cell_form_factor(kd, k) for kd in ("odd", "half_even", "half_odd")}
                    rs.append(run_static(ent, bonds, src_d4, km * u, wt, start=(pos == "start")))
                Av = [r["A"] for r in rs]
                gv = [r["gamma"] for r in rs]
                A0, A2 = fit_limit(KS, Av)
                g0, g2 = fit_limit(KS, gv)
                results[(src_name, pos, nm)] = (A0, A2, g0, g2)
                say(f"  {nm}: A(k) - 1 = " + ", ".join(f"{a - 1:+.3e}" for a in Av))
                say(f"        gamma(k) - 1 = " + ", ".join(f"{g - 1:+.3e}" for g in gv))
                say(f"        fit: A0 - 1 = {A0 - 1:+.2e}, gamma0 - 1 = {g0 - 1:+.2e}; [A-1]/k^2 = {A2:+.4f} (paper {TABLE2[nm][0]:+.3f}), [gamma-1]/k^2 = {g2:+.4f} (paper {TABLE2[nm][1]:+.3f})")
                say(f"        worst: solve residual {max(r['resid'] for r in rs):.1e}, gauge leak {max(r['gauge_leak'] for r in rs):.1e}, condition number {max(r['cond'] for r in rs):.1e}, imaginary part of h {max(r['h_imag'] for r in rs):.1e}")
    lim = max(max(abs(v[0] - 1), abs(v[2] - 1)) for v in results.values())
    verdict["R1 A(0) = 1 and gamma(0) = 1, all directions, all conventions (< 1e-4)"] = lim < 1e-4
    verdict["   R1 at the paper's precision (< 1e-6)"] = lim < 1e-6
    say(f"\n  largest |limit - 1| over 4 directions x 4 conventions: {lim:.2e}")
    for conv in (("point", "mid"), ("point", "start"), ("cell", "mid"), ("cell", "start")):
        worst = max(max(abs(results[(*conv, nm)][1] - TABLE2[nm][0]), abs(results[(*conv, nm)][3] - TABLE2[nm][1])) for nm in DIRS)
        say(f"  k^2 coefficients, {conv}: largest difference from A Table 2 = {worst:.4f}")
        if conv == ("point", "mid"):
            verdict["R2 k^2 coefficients within 0.002 of A Table 2 (primary conventions)"] = worst < 0.002
    for km in (0.1, 0.4):
        r = run_static(ent, bonds, src_d4, (km, 0.0, 0.0), {kd: vol_cell for kd in ("odd", "half_even", "half_odd")})
        say(f"  non-metric part of the solution along [100] at k = {km}: norm ratio {r['nonmetric']:.2e}, squared {r['nonmetric'] ** 2:.2e}   (paper: 'share' 1.9e-4 at 0.1, 3.0e-3 at 0.4; its definition is not given)")
    # symmetric partners (A section 4.2: cubic symmetry)
    for a_, b_ in (((1, 1, 0), (1, -1, 0)), ((1, 1, 1), (1, 1, -1)), ((1, 2, 3), (3, 2, 1))):
        vals = []
        for n3 in (a_, b_):
            u = np.array(n3) / np.linalg.norm(n3)
            rs = [run_static(ent, bonds, src_d4, km * u, {kd: vol_cell for kd in ("odd", "half_even", "half_odd")}) for km in KS]
            vals.append((fit_limit(KS, [r["A"] for r in rs])[1], fit_limit(KS, [r["gamma"] for r in rs])[1]))
        say(f"  cubic partners {a_} and {b_}: k^2 coefficients {vals[0][0]:+.4f}, {vals[0][1]:+.4f}  vs  {vals[1][0]:+.4f}, {vals[1][1]:+.4f}")

    # ---------------- R3 ----------------
    say("\n=== R3 other spine choices: bond Hessian at random k ===")
    ks_r = [rng.uniform(-1.0, 1.0, size=4) for _ in range(3)]
    worst3 = 0.0
    for label, kw in (("half-integer cells: second pair", {"half_spine": 1}), ("half-integer cells: third pair", {"half_spine": 2}),
                      ("odd cells: axis-1 diagonal", {"odd_spine_axis": 1})):
        cv = dc.assemble(dc.d4_simplices(P, **kw), P)
        clv = dc.class_list(cv, "d4")
        assert clv[:12] == cls[:12]
        fv = da.make_functions(cv)
        defl = float(np.max(np.abs(np.asarray(fv["areas_and_deficits"](jnp.asarray(cv["L0"]))[1]))))
        env = bloch_entries(cv, fv, clv)
        diff = max(float(np.max(np.abs(H_of_k(env, k)[:12, :12] - H_of_k(ent, k)[:12, :12]))) for k in ks_r)
        worst3 = max(worst3, diff)
        say(f"  {label}: spines {clv[12:]}; flat max |deficit| {defl:.1e}; max |difference of bond Hessian| = {diff:.2e}")
    cx8 = dc.assemble(dc.d4_simplices(8), 8)
    en8 = bloch_entries(cx8, da.make_functions(cx8), cls)
    d8 = max(float(np.max(np.abs(H_of_k(en8, k) - H_of_k(ent, k)))) for k in ks_r)
    say(f"  (our own check) same complex on an 8^4 torus: max |difference of H(k)| = {d8:.2e}")
    verdict["R3 bond Hessian the same for three other spine choices (< 1e-9)"] = worst3 < 1e-9
    verdict["   own check: 6^4 and 8^4 tori give the same H(k)"] = d8 < 1e-10

    # ---------------- R4 ----------------
    say("\n=== R4 spines ===")
    Hk = H_of_k(ent, ks_r[0])
    spine_rows = float(max(np.max(np.abs(Hk[12:, :])), np.max(np.abs(Hk[:, 12:]))))
    say(f"  largest Hessian entry in a spine row or column: {spine_rows:.2e}")
    L0 = jnp.asarray(cx["L0"])
    thirds = []
    for d in cls[12:]:
        idx = cx["edge_index"][((0, 0, 0, 0), d)]
        v = np.zeros(len(cx["L0"]))
        v[idx] = 1.0
        vj = jnp.asarray(v)
        third = da.jax.jvp(lambda L: fn["hvp"](L, vj), (L0,), (vj,))[1]
        thirds.append(float(third[idx]))
    say(f"  third derivative of the action along one spine, for the 3 spine classes: {thirds}  (paper: 3/4)")
    hmat = eps_from_comps(rng.normal(size=10))
    t = 1e-4
    strain = np.einsum("ea,ab,eb->e", cx["edge_disp"], hmat, cx["edge_disp"])
    js_ok = 0.0
    for d in cls[12:]:
        idx = cx["edge_index"][((0, 0, 0, 0), d)]
        v = np.zeros(len(cx["L0"]))
        v[idx] = 1.0
        up = float(fn["hvp"](jnp.asarray(cx["L0"] + t * strain), jnp.asarray(v))[idx])
        dn = float(fn["hvp"](jnp.asarray(cx["L0"] - t * strain), jnp.asarray(v))[idx])
        meas = (up - dn) / (2 * t)
        da_ = np.array(d, dtype=float)
        pred = 0.25 * (da_ @ hmat @ da_ - np.trace(hmat))
        js_ok = max(js_ok, abs(meas - pred))
        say(f"  spine {d}: own second derivative under a constant strain, measured {meas:+.6f}, paper's formula {pred:+.6f}")
    verdict["R4 spine rows zero; third derivative 3/4; strain formula"] = (spine_rows < 1e-12 and max(abs(x - 0.75) for x in thirds) < 1e-8 and js_ok < 1e-5)

    # ---------------- R5 ----------------
    say("\n=== R5 spectrum of the metric part, per unit |k|^2 (B Eq. 4: 0 x4, -1/2 x5, +1 x1) ===")
    Bdiag = np.diag([1.0 if m == n else 1.0 / np.sqrt(2.0) for (m, n) in COMPS])
    M15 = metric_map(ent["d"])
    ok5 = True
    for trial in range(3):
        khat = rng.normal(size=4)
        khat /= np.linalg.norm(khat)
        for km in (0.1, 0.01):
            Hk = H_of_k(ent, km * khat).real
            ev = np.sort(np.linalg.eigvalsh(Bdiag @ M15.T @ Hk @ M15 @ Bdiag)) / km ** 2
            say(f"  direction {np.round(khat, 3)}, |k| = {km}: {np.array2string(ev, precision=5, suppress_small=True)}")
            if km == 0.01:
                ok5 = ok5 and np.allclose(ev, [-0.5] * 5 + [0.0] * 4 + [1.0], atol=2e-4)
    verdict["R5 spectrum 0 x4, -1/2 x5, +1 x1 (B Eq. 4)"] = ok5

    # ---------------- R6 ----------------
    say("\n=== R6 static conformal change against the static operator (B Eq. 5) ===")
    paper6 = {"[100]": (0.0, 0.0, 0.0), "[110]": (1.35e-2, 4.14e-3, 1.67e-3), "[111]": (1.44e-2, 4.28e-3, 1.71e-3)}
    best6 = {}
    for place in ("midpoint", "mean of the two ends"):
        allok = True
        for nm, n3 in (("[100]", (1, 0, 0)), ("[110]", (1, 1, 0)), ("[111]", (1, 1, 1))):
            devs = []
            for Lb in (6, 8, 10):
                k3 = 2.0 * np.pi / Lb * np.array(n3, dtype=float)
                k = np.array([0.0, *k3])
                Hk = H_of_k(ent, k).real
                c = 2.0 * np.sum(ent["d"] ** 2, axis=1)
                if place != "midpoint":
                    c = c * np.cos(ent["d"] @ k / 2.0)
                q = 0.5 * c @ Hk @ c
                cs = np.cos(k3)
                delta = 4.0 * (cs[0] * cs[1] + cs[0] * cs[2] + cs[1] * cs[2]) + 4.0 * cs.sum() - 24.0
                devs.append(q / delta + 1.0)
            say(f"  phi at the {place}, {nm}: ratio + 1 at L = 6, 8, 10: " + ", ".join(f"{x:+.4e}" for x in devs)
                + f"   (paper, magnitude: {paper6[nm]})")
            if nm == "[100]":
                allok = allok and max(abs(x) for x in devs) < 1e-9
            else:
                allok = allok and all(abs(abs(x) - p) < 0.006 * p + 5e-6 for x, p in zip(devs, paper6[nm]))
        best6[place] = allok
    verdict["R6 B Eq. (5): exact along [100], quoted deviations off axis (one placement)"] = any(best6.values())
    say(f"  placements that reproduce all nine numbers: {[p for p, ok in best6.items() if ok]}")

    # ---------------- R7 ----------------
    say("\n=== R7 integer sums over bond sets (B Table 1) and the expansion (B Eq. 8) ===")
    roots = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=4) if sum(abs(c) for c in v) == 2]
    assert len(roots) == 24
    inslice = [r[1:] for r in roots if r[0] == 0]
    cross = [r[1:] for r in roots if r[0] != 0]

    def t4(vs):
        return int(sum(v[0] ** 4 for v in vs)), int(sum(v[0] ** 2 * v[1] ** 2 for v in vs))

    tt = (t4(inslice), t4(cross), t4(inslice + cross))
    say(f"  T1111, T1122: in-slice {tt[0]} (paper 8, 4); cross-slice projections {tt[1]} (paper 4, 0); both {tt[2]} (paper 12, 4)")
    ok7b = tt == ((8, 4), (4, 0), (12, 4))
    for nm, n3 in DIRS.items():
        u = np.array(n3) / np.linalg.norm(n3)
        vals = []
        for km in (0.2, 0.1, 0.05):
            cs = np.cos(km * u)
            delta = 4.0 * (cs[0] * cs[1] + cs[0] * cs[2] + cs[1] * cs[2]) + 4.0 * cs.sum() - 24.0
            vals.append((delta + 6.0 * km ** 2) / km ** 4)
        say(f"  {nm}: (Delta_stat + 6 k^2) / k^4 at k = 0.2, 0.1, 0.05: " + ", ".join(f"{x:.5f}" for x in vals) + "   (paper: 1/2)")
        ok7b = ok7b and abs(vals[-1] - 0.5) < 1e-3
    verdict["R7 B Table 1 integers and the k^4 coefficient 1/2"] = ok7b

    say("\n=== Verdicts (thresholds were written in the docstring before the first run) ===")
    for key, ok in verdict.items():
        say(f"  {'PASS' if ok else 'FAIL'}  {key}")
    say(f"\nfinished in {time.time() - t0:.0f} s")

    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    base = os.path.join(outdir, "d4_regge_static_look_2026-12-23")
    path, n = base + ".txt", 1
    while os.path.exists(path):
        n += 1
        path = f"{base}_run{n}.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(_lines) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
