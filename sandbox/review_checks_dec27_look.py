"""A look, 27 December 2026 (UTC): calculations of the outside review of 24 to 27 December, rerun by us.

The review is `docs/handoffs/REVIEW_REPORT_2026-12-27.md` (a fresh session of another model family, given
`REVIEW_HANDOFF_2026-12-27.md` and not our conclusions). It reports numbers of its own. Before its findings
are written into the record as held, the ones that can be rerun in seconds are rerun here with this
repository's code and saved results. Nothing here is new physics; this is a check of a check.

EXPECTATIONS (written before computing; each is "the review's number comes back", and each could fail):
  X1. (Its 1.1.) The box web, a wave going along a cube's long diagonal (1, 1, 1). The two crosswise waves
      are followed from long waves down, one small step of wave number at a time, each time taking the two
      patterns nearest the two before (never less than 0.99 alike). The speed of a packet (the slope of the
      beat against the wave number, cube edges a tick) of the FOLLOWED waves reads 1.053, 0.788, 0.552,
      0.313, -0.074, -0.868 at wave lengths 8, 7.2, 7.1, 7.05, 7 and 4 root 3 cube edges, each to 0.002,
      and passes zero at 7.008 (to 0.002). `arrow_web.group_speed` at the same six reads 1.053, 0.788,
      -1.864, -1.630, -1.249, -2.183: it has left the followed waves by 7.1. At 4 root 3 the positive
      beats nearest the long-wave line are 1.020597, 1.081643, 1.101616 (to 1e-5); the module's
      `forward_pair` takes the last, and `sheet_pattern` refuses at least one arrow across the path.
  X2. (Its 1.12.) The same following along a cube edge (x) and along a face diagonal (xy) at wave lengths
      4 root 3, 7, 8, 16, 24, 32: packet speeds 0.618, 0.665, 0.952, 1.184, 1.208, 1.216 along x and
      0.556, 0.652, 1.027, 1.195, 1.212, 1.218 along xy, to 0.002; and at the six registered T116 settings
      on the box web `arrow_web.group_speed` agrees with the followed waves to 1e-6 (the registered runs
      did not meet the fault of X1).
  X3. (Its 1.15.) From the saved T113 files of the STEADY wave: the square of the slope, fitted over the
      distances registered for the vibrating wave (4 <= d <= R/3), falls with exponents -1.775, -1.974,
      -2.008, -2.041, -2.144, -2.088 at radii 16, 24, 32, 48, 64, 96 (to 0.002), which reads LIKE A LAMP
      from radius 24 up by the registered rule. Rerun at radius 32: the square of the slope of the
      time-averaged field falls as -4.063 (to 0.01); and the still field (the linear equations solved
      outright on the same ball) gives -4.085 (to 0.01).
  X4. (Its 1.14.) The steady wave on balls of radius 16 and 24, the same 28 ticks, the shell at distance 4:
      the two differ by more than 1e-9 no later than tick 22, and at tick 28 by 7.85e-5 (to 10 %) against a
      field of 0.0467 (to 1 %).
  X5. (Its 1.7.) A crowd of 2,048 versions, wave numbers evenly spaced as `two_path.wave_numbers` makes
      them: one route's brightness over its value at the source is 0.405 at 0.25 slow pulses (to 0.001),
      2.36e-6 at 100.25 (to 2 %), and 1 at 1,023.5 (to 1e-6); and the direct sum agrees with the closed
      form [sin(2 pi rho n / (n - 1)) / (n sin(2 pi rho / (n - 1)))]^2 at all three.
  X6. (Its 1.10, 1.11.) In the saved T116 files: c_max reaches 1.0895 in `t116_slits_box_x_l08.csv` and
      c_min reaches -1.0325 in `t116_slits_box_xy_l08.csv` (each to 0.001); the nearest screen at 16 along
      x reads 0.920, which is 8 % from 1.
  X7. (Its 1.4, 1.6.) In the saved T115 files: 40 rows have no value at twice the slow pulse's spacing;
      and at the held-out 80 the two readings written as 0.707 and -0.707 miss the written number by
      0.000107 (to 1e-6) while missing the exact cosine by less than 1e-11.
  X8. (Its 1.9.) A flat sheet sent at a wall with NO opening, on the box web, in a narrow box where
      everything is the same across the path, with the registered sheet, border, wall place and running
      time; compared with the same run with no wall. The squared difference of the two in the stretch from
      8 to 2 wave lengths before the middle, over the squared size of the sheet at the start, is above
      0.1 % at each of the wave lengths 8, 16, 24, 32 (the review: 2.65, 0.415, 0.473, 0.968 %; our box is
      our own build, so the same order of size is what is expected, within a factor of 2).
  X9. (Its 1.13.) The published node's table, in the block form the reading note prints, is symmetric
      and squares to one; the relabelings of its twelve ports that leave it exactly as it is number 48,
      and with signs free to flip 768.
  X10. (Its 1.31.) L6: starting from one strip holding 1 and doubling with each strip, 1,000 is passed at
      the 11th strip, not the 10th; with E_i = E_(i-1) + (2i - 1)(1 + g E_(i-1)) it is passed at strip 17
      for g = 0.01 and 9 for g = 0.1. L3: of the 18 settings (a curl worth 3 to 8 thirds; the power 1, 2,
      3), 3 cannot be made (the electron would weigh nothing) and exactly 1 of the other 15 puts up and
      down both within 6 % of 2.16 and 4.70: a curl of 4 thirds, squared.

OUTCOME: at the end of this file.

CHANGED AFTER RUN 1, 27 December 2026, and said here: run 1 was made before `arrow_web` was mended. The module
now checks its choice of wave against the followed pair and refuses where they differ, which is exactly
where X1 looks. So X1's three calls into the module pass `check=False`, which is the module as it stood for
run 1 and for T116. Nothing else is changed; run 2 is the rerun after the mend.
"""
import csv
import itertools
import math
import sys
from pathlib import Path

import numpy as np
import scipy.linalg
import scipy.sparse
import scipy.sparse.linalg

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from graphity import arrow_web as aw  # noqa: E402
from graphity import falloff  # noqa: E402
from graphity import two_path  # noqa: E402

OUT = Path(__file__).parent / "out"
RES = ROOT / "results"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


# ---------------------------------------------------------------- following a pair of waves


def modes(H, S, k):
    """Beats and patterns of the update at wave number k; the patterns come out at right angles (Schur)."""
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    T, Z = scipy.linalg.schur(ph[:, None] * S, output="complex")
    return -np.angle(np.diag(T)), Z


def nearest_pair(H, S, k, Q):
    """The two patterns at k nearest the plane Q; (mean beat, new plane, how alike)."""
    w, Z = modes(H, S, k)
    alike = (np.abs(Q.conj().T @ Z) ** 2).sum(axis=0)
    idx = np.argsort(alike)[-2:]
    Qn, _ = np.linalg.qr(Z[:, idx])
    return float(w[idx].mean()), Qn, float(alike[idx].sum() / 2.0), w[idx]


class Follow:
    """The two crosswise forward waves along nhat, followed from a long wave down in small steps."""

    def __init__(self, H, S, nhat, step=0.0005, start=0.05):
        self.H, self.S = H, S
        self.nhat = np.asarray(nhat, float) / np.linalg.norm(nhat)
        self.step = step
        self.k = start
        w, V = aw.forward_pair(H, S, start * self.nhat)   # at a long wave the module's choice is the right one
        self.Q, _ = np.linalg.qr(V)
        self.least = 1.0
        self.track = [(start, float(w.mean()))]

    def to(self, k_target):
        while self.k < k_target - 1e-12:
            self.k = min(self.k + self.step, k_target)
            w, self.Q, alike, _ = nearest_pair(self.H, self.S, self.k * self.nhat, self.Q)
            self.least = min(self.least, alike)
            self.track.append((self.k, w))
        return self

    def here(self, dk=1e-4):
        """(beat, phase speed, packet speed) at the present wave number, by the followed pair."""
        w0, _, _, _ = nearest_pair(self.H, self.S, self.k * self.nhat, self.Q)
        wp, _, _, _ = nearest_pair(self.H, self.S, (self.k + dk) * self.nhat, self.Q)
        wm, _, _, _ = nearest_pair(self.H, self.S, (self.k - dk) * self.nhat, self.Q)
        return w0, w0 / self.k, (wp - wm) / (2 * dk)


def close(a, b, tol):
    return abs(a - b) <= tol


def main():
    n = 1
    while (OUT / f"review_checks_dec27_look_run{n}.txt").exists():
        n += 1
    out = OUT / f"review_checks_dec27_look_run{n}.txt"
    held = {}
    say("review_checks_dec27_look, 27 December 2026 (UTC)")
    say()

    H, _ = aw.steps("box")
    S, KE, _ = aw.node(H)
    root3 = 4.0 * math.sqrt(3.0)

    # ---- X1
    say("X1. Box web, along (1, 1, 1): the followed crosswise pair against the module's choice")
    lams = [8.0, 7.2, 7.1, 7.05, 7.0, root3]
    want_f = [1.053, 0.788, 0.552, 0.313, -0.074, -0.868]
    want_m = [1.053, 0.788, -1.864, -1.630, -1.249, -2.183]
    nhat = np.ones(3) / math.sqrt(3.0)
    f = Follow(H, S, nhat)
    ok = True
    for lam, wf, wm in zip(lams, want_f, want_m):
        f.to(2 * math.pi / lam)
        beat, vph, vg = f.here()
        mod = aw.group_speed(H, S, (2 * math.pi / lam) * nhat, check=False)
        say(f"   wave length {lam:7.4f}: followed beat {beat:.6f}, packet speed {vg:+.4f} (review {wf:+.3f});"
            f" module {mod:+.4f} (review {wm:+.3f})")
        ok &= close(vg, wf, 0.002) and close(mod, wm, 0.002)
    say(f"   least likeness of one step's pair to the last, over {len(f.track)} steps: {f.least:.5f}")
    ok &= f.least > 0.99
    ks = np.array([t[0] for t in f.track])
    ws = np.array([t[1] for t in f.track])
    vgs = np.gradient(ws, ks)
    cross = np.flatnonzero((vgs[:-1] > 0) & (vgs[1:] <= 0))
    if len(cross):
        i = int(cross[0])
        k0 = ks[i] + (ks[i + 1] - ks[i]) * vgs[i] / (vgs[i] - vgs[i + 1])
        say(f"   the followed packet speed passes zero at wave length {2 * math.pi / k0:.4f} (review 7.00812)")
        ok &= close(2 * math.pi / k0, 7.008, 0.002)
    else:
        say("   the followed packet speed never passes zero")
        ok = False
    k = (2 * math.pi / root3) * nhat
    w_all, _ = modes(H, S, k)
    target = (np.linalg.norm(H[0]) / 2.0) * np.linalg.norm(k)
    pos = np.sort(w_all[(w_all > 0.9) & (w_all < 1.3)])
    say(f"   at 4 root 3 the long-wave line is at {target:.6f}; the beats between 0.9 and 1.3: "
        + ", ".join(f"{x:.6f}" for x in pos))
    wsel, _ = aw.forward_pair(H, S, k, check=False)
    say(f"   the module's forward_pair takes {wsel[0].real:.6f}, {wsel[1].real:.6f}; the followed pair is at "
        f"{f.here()[0]:.6f}")
    for want in (1.020597, 1.081643, 1.101616):
        ok &= bool(np.any(np.abs(pos - want) < 1e-5))
    ok &= close(float(np.mean(wsel).real), 1.101616, 1e-5)
    refused = 0
    for arrow in (np.array([1.0, -1.0, 0.0]) / math.sqrt(2), np.array([1.0, 1.0, -2.0]) / math.sqrt(6)):
        try:
            aw.sheet_pattern(H, S, KE, k, arrow, check=False)
        except AssertionError:
            refused += 1
    say(f"   sheet_pattern at 4 root 3 along (1, 1, 1): refused {refused} of 2 arrows across the path")
    ok &= refused >= 1
    held["X1"] = ok
    say(f"   X1: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X2
    say("X2. Box web, along x and along xy: followed phase and packet speeds; the registered settings")
    lam2 = [32.0, 24.0, 16.0, 8.0, 7.0, root3]
    want = {"x": [1.216, 1.208, 1.184, 0.952, 0.665, 0.618], "xy": [1.218, 1.212, 1.195, 1.027, 0.652, 0.556]}
    registered = {"x": (8.0, 16.0, 24.0, 32.0), "xy": (8.0, 24.0)}
    ok = True
    for name, nh in (("x", (1.0, 0.0, 0.0)), ("xy", (1.0, 1.0, 0.0))):
        f = Follow(H, S, nh)
        nh = f.nhat
        for lam, wv in zip(lam2, want[name]):
            f.to(2 * math.pi / lam)
            beat, vph, vg = f.here()
            mod = aw.group_speed(H, S, (2 * math.pi / lam) * nh)
            mark = ""
            if lam in registered[name]:
                mark = "  [a registered setting]"
                ok &= close(mod, vg, 1e-6)
            say(f"   along {name:2s}, wave length {lam:7.4f}: phase {vph:.4f}, packet {vg:+.4f} (review {wv:+.3f});"
                f" module {mod:+.4f}{mark}")
            ok &= close(vg, wv, 0.002)
        say(f"   along {name}: least likeness {f.least:.5f}")
        ok &= f.least > 0.99
    held["X2"] = ok
    say(f"   X2: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X3
    say("X3. T113: the square of the slope of the STEADY wave, read as the vibrating wave's was")

    def fit(ds, vals):
        return float(np.polyfit(np.log(np.asarray(ds, float)), np.log(np.asarray(vals, float)), 1)[0])

    want3 = {16: -1.775, 24: -1.974, 32: -2.008, 48: -2.041, 64: -2.144, 96: -2.088}
    ok = True
    for R, wv in want3.items():
        rows = list(csv.DictReader((RES / f"t113_wave_steady_r{R:03d}.csv").open(newline="")))
        ds = [int(r["d"]) for r in rows if r["kind"] == "profile" and 4 <= int(r["d"]) <= R / 3.0]
        s2 = [float(r["slope2"]) for r in rows if r["kind"] == "profile" and 4 <= int(r["d"]) <= R / 3.0]
        s = fit(ds, s2)
        word = "LIKE A LAMP" if abs(s + 2.0) <= 0.20 else ("ONE OVER DISTANCE" if abs(s + 1.0) <= 0.10 else "OTHER")
        say(f"   radius {R:3d}: steady source, slope squared falls as {s:+.4f} (review {wv:+.3f}): {word}")
        ok &= close(s, wv, 0.002)
        if R >= 24:
            ok &= word == "LIKE A LAMP"
    R, ticks, window_start, kappa = 32, 57, 33, 0.2
    sim = falloff.Wave(R, kappa, lambda t: 1.0)
    phi_sum = np.zeros(sim.mask.shape)
    slope_sum = np.zeros(sim.mask.shape)
    for t in range(ticks):
        sim.step()
        if t >= window_start:
            phi_sum += sim.phi
            slope_sum += sim.slope_squared()
    shells = falloff.shell_indices(sim.mask, sim.r, R)
    ds = [d for d in range(4, R + 1) if d <= R / 3.0]

    def slope2_of(field):
        keep = sim.phi
        sim.phi = field
        s2 = sim.slope_squared()
        sim.phi = keep
        return s2

    mean_field = phi_sum / (ticks - window_start)
    a_each = fit(ds, [(slope_sum / (ticks - window_start)).ravel()[shells[d]].mean() for d in ds])
    a_first = fit(ds, [slope2_of(mean_field).ravel()[shells[d]].mean() for d in ds])
    say(f"   radius 32, rerun: slope squared each tick, then averaged: {a_each:+.4f} (review -2.0079)")
    say(f"   radius 32, rerun: the field averaged first, then its slope squared: {a_first:+.4f} (review -4.0632)")
    ok &= close(a_each, -2.0079, 0.002) and close(a_first, -4.063, 0.01)
    mask = sim.mask
    idx = -np.ones(mask.shape, dtype=np.int64)
    idx[mask] = np.arange(int(mask.sum()))
    rows_, cols_, vals_ = [], [], []
    pts = np.argwhere(mask)
    me = idx[mask]
    rows_.append(me), cols_.append(me), vals_.append(np.full(len(me), 12.0))
    for e in falloff.STEPS:
        q = pts + np.array(e)[None, :]
        nb = idx[q[:, 0], q[:, 1], q[:, 2]]
        inside = nb >= 0
        rows_.append(me[inside]), cols_.append(nb[inside]), vals_.append(np.full(int(inside.sum()), -1.0))
    A = scipy.sparse.csr_matrix((np.concatenate(vals_), (np.concatenate(rows_), np.concatenate(cols_))))
    b = np.zeros(len(me))
    b[idx[falloff.center_index(R)]] = 1.0 / kappa
    sol, info = scipy.sparse.linalg.cg(A, b, rtol=1e-12, maxiter=20000)
    still = np.zeros(mask.shape)
    still[mask] = sol
    a_still = fit(ds, [slope2_of(still).ravel()[shells[d]].mean() for d in ds])
    h_still = fit(ds, [still.ravel()[shells[d]].mean() for d in ds])
    say(f"   radius 32, the still field solved outright (solver flag {info}): height falls as {h_still:+.4f}, "
        f"slope squared as {a_still:+.4f} (review -4.0847)")
    ok &= close(a_still, -4.085, 0.01)
    held["X3"] = ok
    say(f"   X3: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X4
    say("X4. T113's wave edge: the steady wave on balls of radius 16 and 24, the shell at distance 4")
    series = {}
    for R in (16, 24):
        sim = falloff.Wave(R, 0.2, lambda t: 1.0)
        sh = falloff.shell_indices(sim.mask, sim.r, 4)[4]
        s = []
        for t in range(28):
            sim.step()
            s.append(sim.phi.ravel()[sh].mean())
        series[R] = np.array(s)
    diff = np.abs(series[16] - series[24])
    first = int(np.flatnonzero(diff > 1e-9)[0]) + 1 if (diff > 1e-9).any() else None
    say(f"   first tick at which the two differ by more than 1e-9: {first} (review: by tick 22)")
    say(f"   at tick 28: difference {diff[-1]:.3e} (review 7.85e-5), field {series[24][-1]:.5f} (review 0.04672)")
    say(f"   a long wave's speed is {math.sqrt(0.8):.4f} cube edges a tick: out 16 and back to 4 would take "
        f"{28 / math.sqrt(0.8):.1f} ticks")
    ok = first is not None and first <= 22 and close(diff[-1], 7.85e-5, 0.8e-5) and close(series[24][-1], 0.0467, 0.0005)
    held["X4"] = ok
    say(f"   X4: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X5
    say("X5. T115's crowd made large: one route's brightness over its value at the source, 2,048 versions")
    nver, m = 2048, 10
    kk = two_path.wave_numbers(m, nver)
    ok = True
    for rho, wv, tol in ((0.25, 0.405, 0.001), (100.25, 2.36e-6, 0.05e-6), (1023.5, 1.0, 1e-6)):
        direct = abs(np.exp(2j * np.pi * kk * rho * m).sum()) ** 2 / nver ** 2
        closed = (math.sin(2 * math.pi * rho * nver / (nver - 1)) / (nver * math.sin(2 * math.pi * rho / (nver - 1)))) ** 2
        say(f"   at {rho:8.2f} slow pulses: direct sum {direct:.6e}, closed form {closed:.6e} (review {wv:g})")
        ok &= close(direct, wv, tol) and close(direct, closed, 1e-6 * max(1.0, 0.0) if wv > 1e-3 else 1e-9)
    held["X5"] = ok
    say(f"   X5: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X6
    say("X6. The saved T116 files")
    ok = True
    table = {}
    for path in sorted(RES.glob("t116_slits_*.csv")):
        rows = sorted(csv.DictReader(path.open(newline="")), key=lambda r: float(r["screen_wavelengths"]))
        table[path.stem] = rows
        say(f"   {path.stem:26s} v_wave " + ", ".join(f"{float(r['v_wave']):.3f}" for r in rows)
            + "; best length " + ", ".join(f"{float(r['best_length_over_lam']):.3f}" for r in rows)
            + f"; c from {min(float(r['c_min']) for r in rows):+.4f} to {max(float(r['c_max']) for r in rows):+.4f}"
            + f"; both less sum up to {max(float(r['both_less_sum']) for r in rows):.4f}")
    cmax = max(float(r["c_max"]) for r in table["t116_slits_box_x_l08"])
    cmin = min(float(r["c_min"]) for r in table["t116_slits_box_xy_l08"])
    v16 = float(table["t116_slits_box_x_l16"][0]["v_wave"])
    ok = close(cmax, 1.0895, 0.001) and close(cmin, -1.0325, 0.001) and close(v16, 0.920, 0.001)
    held["X6"] = ok
    say(f"   X6: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X7
    say("X7. The saved T115 files")
    nans = 0
    worst_written, worst_exact = 0.0, 0.0
    for mm in (10, 20, 40, 80):
        for r in csv.DictReader((RES / f"t115_two_path_m{mm:03d}.csv").open(newline="")):
            if r["v_double"].strip().lower() == "nan":
                nans += 1
            if mm == 80 and int(r["versions"]) == 2:
                v = float(r["v_pulse"])
                if 0.5 < abs(v) < 0.9:
                    worst_written = max(worst_written, abs(abs(v) - 0.707))
                    worst_exact = max(worst_exact, abs(abs(v) - math.cos(math.pi / 4)))
    say(f"   rows with no value at twice the spacing: {nans} (review 40)")
    say(f"   held-out 80, the two middle readings: off the written 0.707 by {worst_written:.9f} (review 0.000106781); "
        f"off the exact cosine by {worst_exact:.1e}")
    ok = nans == 40 and close(worst_written, 0.000106781, 1e-6) and worst_exact < 1e-11
    held["X7"] = ok
    say(f"   X7: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X8
    say("X8. A wall with no opening, box web, a narrow box the same all the way across")
    ok = True
    for lam, wv in ((8, 2.65), (16, 0.415), (24, 0.473), (32, 0.968)):
        lay = aw.Layout(lam, "x")
        nx = int(2 * np.ceil((lay.a_hi - lay.a_lo) / 2.0))
        slab = aw.Slab((nx, 4, 2), H)
        a = (slab.pts[:, 0] - nx // 2).astype(float)
        kvec = (2 * np.pi / lam) * lay.n
        pat = aw.sheet_pattern(H, S, KE, kvec, np.array([0.0, 0.0, 1.0]))

        def ramp(x):
            return np.sin(0.5 * np.pi * np.clip(x, 0.0, 1.0)) ** 2

        env = ramp((a - (lay.flat_from - lay.ramp)) / lay.ramp) * ramp(((lay.flat_to + lay.ramp) - a) / lay.ramp)
        start = (env * np.exp(1j * (a * kvec[0])))[:, None] * pat[None, :]
        edge = np.minimum(a - lay.a_lo, lay.a_hi - a)
        open_mask = np.ones(slab.P)
        strip = edge < lay.border
        open_mask[strip] = np.exp(-0.6 * ((lay.border - edge[strip]) / lay.border) ** 2)
        open_mask[edge <= 0] = 0.0
        wall_mask = open_mask.copy()
        wall_mask[np.abs(a - lay.a_wall) <= lay.wall_thick / 2.0] = 0.0
        ticks = int(round(lay.travel / aw.group_speed(H, S, kvec)))
        runs = []
        for msk in (open_mask, wall_mask):
            arr = start * (msk > 0)[:, None]
            for _ in range(ticks):
                arr = slab.step(arr, S, msk)
            runs.append(arr)
        up = (a >= -8.0 * lam) & (a <= -2.0 * lam)
        back = float((np.abs(runs[1][up] - runs[0][up]) ** 2).sum() / (np.abs(start) ** 2).sum())
        say(f"   wave length {lam:2d}, {ticks} ticks: sent back into the stretch before the middle {100 * back:.3f} % "
            f"(review {wv} %)")
        ok &= back > 0.001 and 0.5 * wv <= 100 * back <= 2.0 * wv
    held["X8"] = ok
    say(f"   X8: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X9
    say("X9. The published node's table (the block form printed in the reading note): its relabelings")
    S0 = 0.5 * np.array([[0, 0, 1, -1], [0, 0, -1, 1], [1, 1, 0, 0], [1, 1, 0, 0]], dtype=float)
    Z4 = np.zeros((4, 4))
    P12 = np.block([[Z4, S0, S0.T], [S0.T, Z4, S0], [S0, S0.T, Z4]])
    sym = bool(np.allclose(P12, P12.T))
    one = bool(np.allclose(P12 @ P12, np.eye(12)))
    M2 = np.rint(2 * P12).astype(int)

    def count(signed):
        total = 0
        perm, sign = [], []

        def fits(j, img, sg):
            for i in range(len(perm)):
                if M2[perm[i], img] * sign[i] * sg != M2[i, j] or M2[img, perm[i]] * sign[i] * sg != M2[j, i]:
                    return False
            return M2[img, img] == M2[j, j]

        def go(j):
            nonlocal total
            if j == 12:
                total += 1
                return
            for img in range(12):
                if img in perm:
                    continue
                for sg in ((1, -1) if signed else (1,)):
                    if fits(j, img, sg):
                        perm.append(img), sign.append(sg)
                        go(j + 1)
                        perm.pop(), sign.pop()

        go(0)
        return total

    plain, with_signs = count(False), count(True)
    say(f"   symmetric: {sym}; squares to one: {one}; relabelings that leave it as it is: {plain} (review 48; our "
        f"note 96); with signs free: {with_signs} (review and our note 768)")
    ok = sym and one and plain == 48 and with_signs == 768
    held["X9"] = ok
    say(f"   X9: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- X10
    say("X10. The handoff's L6 and L3")
    e, strips = 1.0, 1
    while e < 1000:
        e, strips = 2 * e, strips + 1
    say(f"   doubling from one strip holding 1: 1,000 is passed at strip {strips} (the handoff: 10)")
    ok = strips == 11
    for g, wv in ((0.01, 17), (0.1, 9)):
        e, i = 0.0, 0
        while e < 1000:
            i += 1
            e = e + (2 * i - 1) * (1 + g * e)
        say(f"   squared with gravity's gain g = {g}: passed at strip {i} (the handoff: {wv})")
        ok &= i == wv
    hits, cannot = [], 0
    for c, p in itertools.product(range(3, 9), (1, 2, 3)):
        if c == 3:
            cannot += 1
            continue
        up = 0.511 * ((c - 2) / (c - 3)) ** p
        down = 0.511 * ((c - 1) / (c - 3)) ** p
        if abs(up / 2.16 - 1) <= 0.06 and abs(down / 4.70 - 1) <= 0.06:
            hits.append((c, p, up, down))
    say(f"   L3: {cannot} settings cannot be made; hits among the other 15: "
        + "; ".join(f"curl {c} thirds, power {p}: up {u:.3f}, down {d:.3f}" for c, p, u, d in hits))
    ok &= cannot == 3 and len(hits) == 1 and hits[0][:2] == (4, 2)
    held["X10"] = ok
    say(f"   X10: {'HELD' if ok else 'FAILED'}")
    say()

    say("HELD: " + ", ".join(k for k, v in held.items() if v))
    say("FAILED: " + (", ".join(k for k, v in held.items() if not v) or "none"))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"\nwritten: {out}")


if __name__ == "__main__":
    main()
