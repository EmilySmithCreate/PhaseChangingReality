"""Sandbox look, 23 December 2026: does the author's way of placing the mass explain the Table 2 miss?

Follows sandbox/d4_regge_static_look.py (same day), whose check R2 FAILED: the k^2 coefficients of Table 2 of
R. Kulkarni, "The static weak field of Regge calculus on the D4 lattice" (Zenodo, 8 December 2026,
doi:10.5281/zenodo.20952333; unreviewed; called A below) were off by 0.055 to 0.107 against a tolerance of
0.002. An outside reviewer of our record claims the cause is where the mass is put, and gives numbers. This
script tests the reviewer's claims. It imports the lattice, the action and the helpers of the first look and
changes none of them.

WHAT WAS KNOWN WHEN THIS TEXT WAS WRITTEN (said so that the order is clear).
 - The author's public archive HAD been opened and read by now (the independence of the first look ends here):
   github.com/raghu91302/ssmtheory, file d4_static_scripts.zip (commit bc704c7, 8 December 2026), which holds
   kspace_response.py and static_d4.py. They were read as text and not run.
 - The reviewer's numbers (below) were known. No number of this script had been computed.

THE AUTHOR'S SOURCE, AS READ IN HIS SCRIPT (kspace_response.py lines 4-8, 16, 18; quoted in the output).
   j0 = the source vector of a UNIFORM density (one number for each of the 12 bond classes), the same for
        every wave number;
   the right-hand side at wave number k is  8 pi j0_b exp(-i k.d_b / 2)   (d_b = the bond's displacement);
   the solution is the pseudo-inverse of H(k) applied to it (eigenvalues below 1e-9 of the largest dropped);
   A and gamma are read from the REAL part of the metric.
 In words: every bond class gets a fixed share of the mass whatever the wavelength, booked at the bond's
 starting point; moved to the midpoint bookkeeping of H(k) that is a phase on the source BEFORE solving.
 Ours (first look, "point, mid"): each cell's share is its volume times the density at the cell's center, so
 the source vector changes with k and is real; "point, start" moved the ANSWER by the same phase AFTER solving.

SOURCES RUN HERE (all are run and all are reported; none was added after seeing a result).
   ours          J_b(k) = sum over the 6 cells round the bond of (coefficient) x exp(i k.(cell center - bond midpoint))
   author        J_b(k) = J_b(0) exp(-i k.d_b / 2)                  (J_b(0) is ours at k = 0, density 1)
   author_re     J_b(k) = J_b(0) cos(k.d_b / 2)                     (the real part of the author's)
   phase_only    J_b(k) = [ours at k] x exp(-i k.d_b / 2)           (the phase, keeping our cell centers)
   flat_only     J_b(k) = J_b(0)                                    (no cell centers, no phase)
 The last two answer "is the phase the only change needed?".

DEFINITIONS FIXED BEFORE THE RUN.
 Solver: as in the first look, the solution c at right angles to the four gauge directions (A Eq. 9):
   c = Q (Q^T H Q)^-1 Q^T (8 pi J), Q = the complement of the gauge directions. Second solver, for comparison:
   the author's eigenvalue pseudo-inverse. Read-out: A = -k^2 Re h00 / (8 pi), gamma = Re tr(P h P) / (-2 Re h00),
   h from the 12 bond amplitudes by the pseudo-inverse of the metric map (the first look's read-out).
   A is NOT rescaled to 1 anywhere in the primary numbers (the author's script divides A by its own k -> 0
   value along [100]; that is used only in the fit called "author's own").
 "Fraction unmatched" (PRIMARY definition, used for E2):  |H c - 8 pi J| / |8 pi J| ,
   plain Euclidean length over the 12 bond classes, each bond counted equally (all have squared length 2),
   with c the solver's answer. Because H(k) is symmetric and its zero directions are the gauge directions,
   this equals the length of the part of the source lying along the gauge directions over the source's length.
 Other definitions, printed beside it to see whether the picture changes:
   squared      the same, squared (share of the squared length)
   largest      largest unmatched entry over largest entry of the source
   stress       the same lengths after contracting with the metric map (10 numbers, the stress table M^T J)
   T00          the unmatched part's 00 entry of that table over the source's 00 entry (the mass density)
 Fits. PRIMARY (the first look's, so that only the source differs from R2): v0 + v2 k^2 + v4 k^4 by least
   squares on k = 0.0125, 0.025, 0.05, 0.1, 0.15, 0.2. Second windows: "author's own" = k = 0.05, 0.1, 0.15, 0.2,
   A first divided by the intercept of a straight line in k^2 along [100], then numpy.polyfit of degree 2 in
   k^2 (kspace_response.py lines 23-25); "small" = k = 0.0125, 0.025, 0.0375, 0.05, same model as primary.

EXPECTATIONS, WRITTEN BEFORE THE FIRST RUN (the three E lines are the reviewer's claims as given to this agent).
 E1  The author's source ("author") gives A Table 2 within 0.002 in all four directions, eight numbers:
        [100] -0.111 +0.097 ;  [110] 0.000 -0.010 ;  [111] +0.037 -0.028 ;  [123] 0.000 -0.004
     (the reviewer's five-decimal values: -0.11111 +0.09722 ; 0.00000 -0.01042 ; +0.03704 -0.02778 ;
     0.00000 -0.00386), under the PRIMARY fit.
     FAILS if any of the eight differs from the table by 0.002 or more under the primary fit. The two second
     windows are reported on their own lines (E1 window lines); a miss there is reported as "does not survive
     a second window" and does not change E1 itself.
 E2  The fraction unmatched (primary definition) at wave number 0.2 is as the reviewer says, within a factor
     of 1.5:
       E2a  ours: below 2e-12 (reviewer). HELD if below 3e-12 in all four directions.
       E2b  author (complex): 5.95 % to 6.20 % (reviewer). HELD if every one of the four directions lies
            between 5.95/1.5 = 3.97 % and 6.20 x 1.5 = 9.30 %.
       E2c  author_re along [111]: 0.199 % (reviewer). HELD if between 0.1327 % and 0.2985 %.
     E2 FAILS if any of the three fails. Each is printed on its own line.
 E3  With the author's source A(0) and gamma(0) still go to 1: |A0 - 1| < 1e-4 and |gamma0 - 1| < 1e-4 in all
     four directions, primary fit, A not rescaled. FAILS if any of the eight limits is 1e-4 or more from 1.
     (Also printed: whether they are within 1e-6, the paper's stated precision.)

CHECKS OF THIS SCRIPT'S OWN MACHINERY (must pass before the E lines are read).
 C1  With the source "ours" this script gives the first look's primary column again (from its saved output,
     run 2): [100] -0.0833 +0.0417 ; [110] -0.0278 +0.0035 ; [111] -0.0093 +0.0093 ; [123] -0.0278 +0.0100,
     each within 1e-4; and A, gamma agree with the first look's own function static_response to 1e-10.
 C2  The 12 x 12 bond block of H(k) is real and symmetric (< 1e-12) and has exactly four zero directions, the
     gauge ones, at every k used (|H g| < 1e-10 |g| for each gauge vector g, and four eigenvalues below 1e-9
     of the largest).
 C3  The two solvers give the same answer for every source (relative difference < 1e-8).

PREDICTIONS OF OURS, BY ALGEBRA, BEFORE THE RUN (ours, unverified; not the reviewer's).
 P1  A and gamma from "author" and from "author_re" are identical (< 1e-10): H(k) is real and only the real
     part of the metric is read, so the imaginary part of the author's source never reaches Table 2.
 P2  Along [100] the real part of the author's source is exactly compatible (fraction unmatched < 1e-10);
     along [110], [111], [123] it is not, and the fraction grows as k^2 (between k = 0.1 and 0.2 a growth of
     3.5 to 4.5 fold). Reason: the source's overlap with the gauge direction along axis i is
     4 sin(k_i) [jt + js (cos k_j + cos k_l)] with jt + 2 js = 0 (dust has no spatial stress).

LOOKS WITHOUT A WRITTEN EXPECTATION (exploratory; reported whatever they give).
 X1  The table under phase_only and flat_only (is the phase the only change?).
 X2  The fraction unmatched under the other four definitions, for all sources and directions, at k = 0.05,
     0.1, 0.2, 0.4.
 X3  How much the off-axis coefficients depend on HOW the incompatible part of the author's source is thrown
     away. The solver throws it away at right angles (weights 1, 1 on in-slice and time-mixed bonds). Two
     other ways are run: the part removed is D G a, with D = weights (1, 4) and (4, 1) on (in-slice,
     time-mixed) bonds and a chosen so that the remainder is compatible. If the eight numbers move by more
     than the tolerance 0.002, the table depends on that silent choice.
 X4  The first look's check V5 as its docstring states it (|H g| < 1e-10 |g|) beside the form its code uses
     (|H g| / (|H| |g|)), at five random k (a point raised by the reviewer).

NOT DONE: nothing in position space; nothing at second order; the author's code was not executed, so "the
author's source" is our reading of his script applied to OUR Hessian (the reviewer's claim is stated the same
way).

Run:  PYTHONIOENCODING=utf-8 <jax python> -I sandbox/d4_regge_source_look.py
      (about a minute; writes sandbox/out/d4_regge_source_look_2026-12-23.txt, or _run2, _run3, ...; never overwrites)
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np  # noqa: E402

import d4_regge_complex as dc  # noqa: E402
import d4_regge_action as da  # noqa: E402
import d4_regge_static_look as sl  # noqa: E402

jnp = da.jnp
SEED = 20261223
KS = list(sl.KS)                              # 0.0125 ... 0.2, the first look's window (PRIMARY)
KS_AUTHOR = [0.05, 0.1, 0.15, 0.2]            # kspace_response.py: ks[:4]
KS_SMALL = [0.0125, 0.025, 0.0375, 0.05]
KS_UNM = [0.05, 0.1, 0.2, 0.4]
DIRS = dict(sl.DIRS)
TABLE2 = dict(sl.TABLE2)
REVIEWER = {"[100]": (-0.11111, 0.09722), "[110]": (0.00000, -0.01042), "[111]": (0.03704, -0.02778),
            "[123]": (0.00000, -0.00386)}
FIRST_LOOK = {"[100]": (-0.0833, 0.0417), "[110]": (-0.0278, 0.0035), "[111]": (-0.0093, 0.0093),
              "[123]": (-0.0278, 0.0100)}
SOURCES = ["ours", "author", "author_re", "phase_only", "flat_only"]
TOL = 0.002

_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    _lines.append(s)


def main():
    t0 = time.time()
    say("d4_regge_source_look.py   run started", time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()))
    say("seed", SEED, "| numpy", np.__version__, "| jax", da.jax.__version__)
    say("")
    say("The author's script, kspace_response.py (d4_static_scripts.zip, github.com/raghu91302/ssmtheory, commit bc704c7), read not run:")
    say("   line 4   Wc=cx.cell_weights(lambda x: np.ones(x.shape[:-1])); Wc/= Wc.sum()")
    say("   line 5   J=cx.matter_grad_cell(cx.L0,Wc)")
    say("   line 8   for e in cx.bonds: j0[cls_to_b[cx.ecls[e]]]+=J[e]")
    say("   line 16  k=kk*kh; Hk=st.H(k[None])[0]; ph=np.exp(-1j*k@(st.dvb.T/2))")
    say("   line 18  x=U[:,keep]@((U[:,keep].conj().T@(8*np.pi*j0*ph))/w[keep])")
    say("   line 20  A.append(-h[0,0].real); G.append((np.trace(PT@hs@PT)/2).real/(-h[0,0].real))")
    say("")

    # ---------------- lattice, Hessian, source: all from the first look's modules ----------------
    P = 6
    cx = dc.assemble(dc.d4_simplices(P), P)
    cls = dc.class_list(cx, "d4")
    fn = da.make_functions(cx)
    ent = sl.bloch_entries(cx, fn, cls)
    bonds = list(range(12))
    d_b = ent["d"][bonds]
    in_slice = d_b[:, 0] == 0
    src = sl.source_entries(dc.d4_cells_near_origin(3), set(cls[:12]), cls)
    wt = {kd: 2.0 / 3.0 for kd in ("odd", "half_even", "half_odd")}
    M = sl.metric_map(d_b)
    Mpinv = np.linalg.pinv(M)
    say(f"D4 complex on a 6^4 torus built; Hessian entries {len(ent['v'])}; source terms {len(src)}   ({time.time() - t0:.0f} s)")

    worst = {"H_imag": 0.0, "H_asym": 0.0, "gauge_abs": 0.0, "null_counts": set(), "solver_diff": 0.0,
             "J_imag": 0.0}

    def k4_of(n3, km):
        u = np.array(n3, dtype=float) / np.linalg.norm(n3)
        return np.array([0.0, *(km * u)])

    def Hb(k4):
        Hk = sl.H_of_k(ent, k4)[np.ix_(bonds, bonds)]
        worst["H_imag"] = max(worst["H_imag"], float(np.max(np.abs(Hk.imag))))
        worst["H_asym"] = max(worst["H_asym"], float(np.max(np.abs(Hk.real - Hk.real.T))))
        return Hk.real

    def J_cells(k4):
        J = sl.J_of_k(src, ent["n"], k4, wt)[bonds]
        worst["J_imag"] = max(worst["J_imag"], float(np.max(np.abs(J.imag))))
        return J.real

    J0 = J_cells(np.zeros(4))
    say("uniform-density source vector J(0) on the 12 bond classes (6 in-slice, then 6 time-mixed):")
    say("   " + np.array2string(J0, precision=6, suppress_small=True))
    say(f"   its stress table M^T J(0), components {sl.COMPS}:")
    say("   " + np.array2string(M.T @ J0, precision=6, suppress_small=True))

    def source(name, k4):
        half = d_b @ k4 / 2.0
        if name == "ours":
            return J_cells(k4).astype(complex)
        if name == "author":
            return J0 * np.exp(-1j * half)
        if name == "author_re":
            return (J0 * np.cos(half)).astype(complex)
        if name == "author_im":
            return -1j * J0 * np.sin(half)
        if name == "phase_only":
            return J_cells(k4) * np.exp(-1j * half)
        if name == "flat_only":
            return J0.astype(complex)
        raise ValueError(name)

    cache = {}

    def resp(name, dname, km, dweights=None):
        """Solve and read. dweights: None = the solver's own (right-angle) removal; else (w_slice, w_mixed)."""
        key = (name, dname, km, dweights)
        if key in cache:
            return cache[key]
        k4 = k4_of(DIRS[dname], km)
        H = Hb(k4)
        G = sl.gauge_vectors(d_b, k4)
        U, s, _ = np.linalg.svd(G, full_matrices=True)
        assert s[3] > 1e-8 * s[0], "gauge vectors degenerate"
        Q = U[:, 4:]
        PG = U[:, :4] @ U[:, :4].T
        rhs = 8.0 * np.pi * source(name, k4)
        rhs_used = rhs
        if dweights is not None:
            D = np.where(in_slice, dweights[0], dweights[1])[:, None] * G
            rhs_used = rhs - D @ np.linalg.solve(G.T @ D, G.T @ rhs)
        c = Q @ np.linalg.solve(Q.T @ H @ Q, Q.T @ rhs_used)
        r = H @ c - rhs
        # the author's solver, for comparison (only meaningful for the right-angle removal)
        w, V = np.linalg.eigh(H)
        keep = np.abs(w) > 1e-9 * np.abs(w).max()
        x = V[:, keep] @ ((V[:, keep].conj().T @ rhs) / w[keep])
        if dweights is None:
            worst["solver_diff"] = max(worst["solver_diff"], float(np.linalg.norm(x - c) / np.linalg.norm(c)))
        worst["null_counts"].add(int((~keep).sum()))
        worst["gauge_abs"] = max(worst["gauge_abs"], float(np.max(np.linalg.norm(H @ G, axis=0) / np.linalg.norm(G, axis=0))))
        hx = Mpinv @ c
        h = sl.eps_from_comps(hx.real)
        k2 = float(k4 @ k4)
        khat = k4[1:] / np.sqrt(k2)
        Pp = np.eye(3) - np.outer(khat, khat)
        nr = float(np.linalg.norm(rhs))
        T, Tr = M.T @ rhs, M.T @ r
        with np.errstate(all="ignore"):   # the purely imaginary source has no real metric; only its "f" is used
            out = _read(h, hx, k2, Pp, r, rhs, nr, PG, T, Tr)
        cache[key] = out
        return out

    def _read(h, hx, k2, Pp, r, rhs, nr, PG, T, Tr):
        out = {
            "A": float(-k2 * h[0, 0] / (8.0 * np.pi)),
            "gamma": float(np.trace(Pp @ h[1:, 1:] @ Pp) / (-2.0 * h[0, 0])),
            "f": float(np.linalg.norm(r)) / nr,
            "f_proj": float(np.linalg.norm(PG @ rhs)) / nr,
            "f_max": float(np.max(np.abs(r)) / np.max(np.abs(rhs))),
            "f_stress": float(np.linalg.norm(Tr) / np.linalg.norm(T)),
            "f_T00": float(abs(Tr[0]) / abs(T[0])),
            "h_imag_rel": float(np.max(np.abs(hx.imag)) / np.max(np.abs(hx.real))),
        }
        return out

    def fit_primary(name, dname, ks, dweights=None):
        rs = [resp(name, dname, km, dweights) for km in ks]
        A0, A2 = sl.fit_limit(ks, [r["A"] for r in rs])
        g0, g2 = sl.fit_limit(ks, [r["gamma"] for r in rs])
        return A0, A2, g0, g2

    def fit_author(name):
        """kspace_response.py lines 23-25: A divided by the [100] straight-line intercept, then polyfit degree 2 in k^2."""
        k2 = np.array(KS_AUTHOR) ** 2
        A100 = np.array([resp(name, "[100]", km)["A"] for km in KS_AUTHOR])
        A0n = np.polyfit(k2, A100, 1)[1]
        out = {}
        for dname in DIRS:
            A = np.array([resp(name, dname, km)["A"] for km in KS_AUTHOR]) / A0n
            g = np.array([resp(name, dname, km)["gamma"] for km in KS_AUTHOR])
            out[dname] = (np.polyfit(k2, A - 1.0, 2)[1], np.polyfit(k2, g - 1.0, 2)[1])
        return out, A0n

    def worst_diff(table, ref):
        return max(max(abs(table[n][0] - ref[n][0]), abs(table[n][1] - ref[n][1])) for n in DIRS)

    def row(table):
        return " ; ".join(f"{n} {table[n][0]:+.5f} {table[n][1]:+.5f}" for n in DIRS)

    verdict = []

    # ---------------- the table under every source and every fit ----------------
    say("\n=== The k^2 coefficients, [A-1]/k^2 and [gamma-1]/k^2, for every source and every fit ===")
    say("  paper (A Table 2):   " + " ; ".join(f"{n} {TABLE2[n][0]:+.3f} {TABLE2[n][1]:+.3f}" for n in DIRS))
    say("  reviewer:            " + row(REVIEWER))
    tables, limits = {}, {}
    for name in SOURCES:
        prim, lim = {}, {}
        for dname in DIRS:
            A0, A2, g0, g2 = fit_primary(name, dname, KS)
            prim[dname] = (A2, g2)
            lim[dname] = (A0, g0)
        small = {dname: (lambda t: (t[1], t[3]))(fit_primary(name, dname, KS_SMALL)) for dname in DIRS}
        auth, A0n = fit_author(name)
        tables[name] = {"primary": prim, "author's own": auth, "small": small}
        limits[name] = lim
        say(f"\n  -- source: {name}")
        for fitname in ("primary", "author's own", "small"):
            t = tables[name][fitname]
            say(f"     {fitname:13s} {row(t)}   | largest difference from the paper {worst_diff(t, TABLE2):.5f}, from the reviewer {worst_diff(t, REVIEWER):.5f}")
        say(f"     limits (primary fit, A not rescaled): " + " ; ".join(f"{n} A0-1 {lim[n][0] - 1:+.2e} g0-1 {lim[n][1] - 1:+.2e}" for n in DIRS))
        say(f"     the author's own rescaling constant for A (straight-line intercept along [100]): {A0n:.8f}")

    say("\n  A(k) - 1 and gamma(k) - 1 for the source 'author', k = " + ", ".join(str(k) for k in KS))
    for dname in DIRS:
        rs = [resp("author", dname, km) for km in KS]
        say(f"  {dname}: A - 1 = " + ", ".join(f"{r['A'] - 1:+.3e}" for r in rs))
        say(f"         gamma - 1 = " + ", ".join(f"{r['gamma'] - 1:+.3e}" for r in rs))
        say(f"         largest imaginary part of the metric over largest real part: {max(r['h_imag_rel'] for r in rs):.2e}")

    # ---------------- fraction unmatched ----------------
    say("\n=== Fraction of the equation left unmatched: |H c - 8 pi J| / |8 pi J| (primary definition) ===")
    unm_sources = SOURCES + ["author_im"]
    say("  at k = 0.2:")
    for name in unm_sources:
        say(f"   {name:11s} " + " ; ".join(f"{n} {resp(name, n, 0.2)['f']:.3e}" for n in DIRS))
    say("\n  all k, all definitions (norm = primary; proj = length of the source's part along the gauge directions over its length;")
    say("  squared; largest entry; stress = after contracting with the metric map; T00 = mass-density entry of that):")
    for name in unm_sources:
        for dname in DIRS:
            for km in KS_UNM:
                r = resp(name, dname, km)
                say(f"   {name:11s} {dname} k = {km:<5} norm {r['f']:.3e}  proj {r['f_proj']:.3e}  squared {r['f'] ** 2:.3e}  largest {r['f_max']:.3e}  stress {r['f_stress']:.3e}  T00 {r['f_T00']:.3e}")
    say("\n  growth of the primary fraction from k = 0.1 to k = 0.2 (2 = grows as k, 4 = grows as k^2), and fraction / k^2 at k = 0.2:")
    for name in ("author", "author_re", "author_im", "phase_only", "flat_only"):
        parts = []
        for dname in DIRS:
            f1, f2 = resp(name, dname, 0.1)["f"], resp(name, dname, 0.2)["f"]
            parts.append(f"{dname} x{(f2 / f1 if f1 > 1e-13 else float('nan')):.2f}, {f2 / 0.04:.4f}")
        say(f"   {name:11s} " + " ; ".join(parts))

    # ---------------- X3: how the incompatible part is thrown away ----------------
    say("\n=== X3 (exploratory, ours): the table for the source 'author' under three ways of discarding the incompatible part ===")
    x3 = {}
    for label, dw in (("right angle (the solver's; weights 1, 1)", None), ("weights 1 in-slice, 4 time-mixed", (1.0, 4.0)),
                      ("weights 4 in-slice, 1 time-mixed", (4.0, 1.0))):
        t = {dname: (lambda q: (q[1], q[3]))(fit_primary("author_re", dname, KS, dw)) for dname in DIRS}
        x3[label] = t
        say(f"   {label:42s} {row(t)}   | from the paper {worst_diff(t, TABLE2):.5f}")
    base = x3["right angle (the solver's; weights 1, 1)"]
    x3_shift = max(worst_diff(t, base) for t in x3.values())
    say(f"   (run on the real part, which by P1 is all that reaches the table) largest movement of any of the eight numbers: {x3_shift:.5f}   (tolerance of the comparison: {TOL})")

    # ---------------- X4: V5 of the first look, stated form against coded form ----------------
    say("\n=== X4 the first look's V5: |H g| / |g| (as its docstring states) against |H g| / (|H| |g|) (as its code computes), D4, five random k ===")
    rng = np.random.default_rng(SEED)
    x4_stated, x4_coded, x4_normH = 0.0, 0.0, []
    for _ in range(5):
        k = rng.uniform(-1.0, 1.0, size=4)
        Hk = sl.H_of_k(ent, k)
        G = sl.gauge_vectors(ent["d"], k)
        x4_stated = max(x4_stated, float(np.max(np.linalg.norm(Hk @ G, axis=0) / np.linalg.norm(G, axis=0))))
        x4_coded = max(x4_coded, float(np.linalg.norm(Hk @ G) / (np.linalg.norm(Hk) * np.linalg.norm(G))))
        x4_normH.append(float(np.linalg.norm(Hk)))
    say(f"   stated form, largest over the four gauge vectors: {x4_stated:.2e};  coded form: {x4_coded:.2e};  |H| between {min(x4_normH):.2f} and {max(x4_normH):.2f}")
    say(f"   both below 1e-10: {x4_stated < 1e-10 and x4_coded < 1e-10}")

    # ---------------- checks ----------------
    c1_tab = worst_diff(tables["ours"]["primary"], FIRST_LOOK)
    c1_fn = 0.0
    for dname, n3 in DIRS.items():
        for km in KS:
            k4 = k4_of(n3, km)
            ref = sl.static_response(Hb(k4), d_b, J_cells(k4), k4[1:])
            mine = resp("ours", dname, km)
            c1_fn = max(c1_fn, abs(ref["A"] - mine["A"]), abs(ref["gamma"] - mine["gamma"]))
    verdict.append(("PASS" if (c1_tab < 1e-4 and c1_fn < 1e-10) else "FAIL",
                    f"C1 source 'ours' gives the first look's primary column (largest difference from its 4-decimal print {c1_tab:.1e}; from its function {c1_fn:.1e})"))
    c2 = (worst["H_imag"] < 1e-12 and worst["H_asym"] < 1e-12 and worst["gauge_abs"] < 1e-10 and worst["null_counts"] == {4})
    verdict.append(("PASS" if c2 else "FAIL",
                    f"C2 bond block of H(k) real, symmetric, exactly 4 zero directions = gauge (imaginary {worst['H_imag']:.1e}, asymmetry {worst['H_asym']:.1e}, |H g|/|g| {worst['gauge_abs']:.1e}, zero counts {sorted(worst['null_counts'])})"))
    verdict.append(("PASS" if worst["solver_diff"] < 1e-8 else "FAIL",
                    f"C3 the two solvers agree for every source and k (largest relative difference {worst['solver_diff']:.1e})"))

    # ---------------- E lines ----------------
    e1 = worst_diff(tables["author"]["primary"], TABLE2)
    verdict.append(("HELD" if e1 < TOL else "FAILED",
                    f"E1 the author's source gives A Table 2 within {TOL}, eight numbers, primary fit (largest difference {e1:.5f}; from the reviewer's five decimals {worst_diff(tables['author']['primary'], REVIEWER):.5f})"))
    for fitname in ("author's own", "small"):
        d = worst_diff(tables["author"][fitname], TABLE2)
        verdict.append(("HELD" if d < TOL else "FAILED",
                        f"   E1 window line: the same under the fit \"{fitname}\" (largest difference {d:.5f})"))
    fa = [resp("ours", n, 0.2)["f"] for n in DIRS]
    fb = [resp("author", n, 0.2)["f"] for n in DIRS]
    fc = resp("author_re", "[111]", 0.2)["f"]
    e2a = max(fa) < 3e-12
    e2b = all(0.0595 / 1.5 <= v <= 0.0620 * 1.5 for v in fb)
    e2c = 0.00199 / 1.5 <= fc <= 0.00199 * 1.5
    verdict.append(("HELD" if e2a else "FAILED", f"E2a ours, k = 0.2: fraction unmatched below 3e-12 in all four directions (largest {max(fa):.2e}; reviewer: below 2e-12)"))
    verdict.append(("HELD" if e2b else "FAILED", f"E2b author's complex source, k = 0.2: {min(fb) * 100:.3f} % to {max(fb) * 100:.3f} % over the four directions (reviewer: 5.95 % to 6.20 %; allowed 3.97 % to 9.30 %)"))
    verdict.append(("HELD" if e2c else "FAILED", f"E2c real part of the author's source, [111], k = 0.2: {fc * 100:.4f} % (reviewer: 0.199 %; allowed 0.1327 % to 0.2985 %)"))
    verdict.append(("HELD" if (e2a and e2b and e2c) else "FAILED", "E2 (all three of E2a, E2b, E2c)"))
    lim = max(max(abs(limits["author"][n][0] - 1), abs(limits["author"][n][1] - 1)) for n in DIRS)
    verdict.append(("HELD" if lim < 1e-4 else "FAILED", f"E3 with the author's source A(0) and gamma(0) go to 1 within 1e-4, four directions, A not rescaled (largest |limit - 1| = {lim:.2e})"))
    verdict.append(("HELD" if lim < 1e-6 else "FAILED", "   E3 at the paper's stated precision (< 1e-6)"))

    # ---------------- P lines (ours) ----------------
    p1 = max(max(abs(resp("author", n, km)["A"] - resp("author_re", n, km)["A"]),
                 abs(resp("author", n, km)["gamma"] - resp("author_re", n, km)["gamma"])) for n in DIRS for km in KS)
    verdict.append(("HELD" if p1 < 1e-10 else "FAILED", f"P1 (ours) A and gamma from the author's source and from its real part are identical (largest difference {p1:.1e})"))
    f100 = max(resp("author_re", "[100]", km)["f"] for km in KS_UNM)
    growth = {n: resp("author_re", n, 0.2)["f"] / resp("author_re", n, 0.1)["f"] for n in ("[110]", "[111]", "[123]")}
    p2 = f100 < 1e-10 and all(3.5 < g < 4.5 for g in growth.values())
    verdict.append(("HELD" if p2 else "FAILED", f"P2 (ours) real part of the author's source: exactly compatible along [100] (largest fraction {f100:.1e}); off axis the fraction grows as k^2 (growth 0.1 -> 0.2: "
                    + ", ".join(f"{n} x{g:.2f}" for n, g in growth.items()) + ")"))

    # ---------------- X1 summary lines (no expectation; stated as facts of this run) ----------------
    say("\n=== X1 summary: is the phase the only change needed? (largest difference from the paper, primary fit) ===")
    for name in SOURCES:
        say(f"   {name:11s} {worst_diff(tables[name]['primary'], TABLE2):.5f}")

    say("\n=== Verdicts (thresholds as written in the docstring before the first run) ===")
    for mark, text in verdict:
        say(f"  {mark:6s}  {text}")
    say(f"\nfinished in {time.time() - t0:.0f} s")

    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    base = os.path.join(outdir, "d4_regge_source_look_2026-12-23")
    path, n = base + ".txt", 1
    while os.path.exists(path):
        n += 1
        path = f"{base}_run{n}.txt"
    with open(path, "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(_lines) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
