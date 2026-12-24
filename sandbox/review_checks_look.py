"""A look, 24 December 2026: four of the blind outside review's calculations, rerun by us.

The review is `docs/handoffs/REVIEW_REPORT_2026-12-24.md` (a fresh session of another model family, given
the question and not our conclusions). It reports numbers of its own. Before its findings are written into
the record as held, the four that can be rerun in seconds are rerun here with our own code. Nothing here
is new physics; this is a check of a check.

EXPECTATIONS (written before computing; each is "the review's number comes back", and each could fail):
  V1. (Its 1.1.) A wave along x with h_xy = 1 and h_0y = -1 is a pure relabeling: its tidal table in the
      published rule is exactly zero. Read from the links at their middles (the reading of
      `shared_link_look.py`) it comes back as h_xy = C and h_0y = -(1 + C)/2, C = cos(k/2), and shows a
      false tidal entry (k^2 / 4)(C - 1): -0.01173873, -0.00074079, -0.00004641, -0.00000290 at
      wavelengths 8, 16, 32, 64 cube edges, to the places printed.
  V2. (Its 1.2.) Undoing the trace-turning for 1,000 random sources: the clock's share is fed by
      (E + p)/4, a link's length share by (E - p)/4 + T_nn/2, a one-way number by T_0n, each times
      K = 16 pi G / c^4 (E the energy, p the sum of the three pushes, T_nn the push along the link), to
      1e-12. For matter with no pushes the clock's source and a length's are then EQUAL; in the brief's
      sentence as it stood (clock: E + p; length: half of (E - p) plus T_nn) they differ by a factor 2.
  V3. (Its 1.6.) The positive root of (3 root 2 + 4t)^2 (5 + 2t) = 32 (9/2 + 3t), t = w^2, is
      w = 0.5766172371439903 to 1e-12. With the repository's own `build()` of `network_squeeze_look.py`,
      on 200 directions never used before (a new seed) at wave number 0.005: the spread of the fast
      (stretch-and-squeeze) speed at that weight is under 1e-5, and at least ten times smaller than at
      the weight 0.001 above and 0.001 below; the fast speed is 0.99857 to 1e-4.
  V4. (Its 1.12.) Of the 20 choices of three faces of a cube combining, 16 leave one black dot, 16 leave
      one white dot, and 12 do both; every choice of four or five faces does both.

OUTCOME: at the end of this file.
"""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).parent))
from field_and_wave_math_look import metric_from_trace_turned, tidal  # noqa: E402
from shared_link_look import DIRS, FACE, FINV  # noqa: E402
import network_squeeze_look as nsq  # noqa: E402
import faces_at_once_look as fao  # noqa: E402

OUT = Path(__file__).parent / "out"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def main():
    n = 1
    while (OUT / f"review_checks_look_run{n}.txt").exists():
        n += 1
    out = OUT / f"review_checks_look_run{n}.txt"
    held = []
    say("review_checks_look, 24 December 2026")
    say()

    # ---- V1
    say("V1. The review's zero-tide wave (h_xy = 1, h_0y = -1, along x), read from the links' middles:")
    want = {8: -0.01173873, 16: -0.00074079, 32: -0.00004641, 64: -0.00000290}
    ok = True
    for lam in (8, 16, 32, 64):
        k = 2 * np.pi / lam
        kk, ww = np.array([k, 0.0, 0.0]), k
        d00, d0 = 0.0, np.array([0.0, -1.0, 0.0])
        dij = np.zeros((3, 3))
        dij[0, 1] = dij[1, 0] = 1.0
        exact = np.abs(tidal(d00, d0, dij, kk, ww)).max()
        lbar, cbar, ow = np.zeros(6), np.zeros(6), np.zeros(6)
        for a in range(6):
            nn, sv = DIRS[a], FACE[a]
            for sign in (+1, -1):
                ph = np.cos(kk @ (sign * sv / 2.0))
                length = 0.5 * nn @ dij @ nn * ph
                t_fwd = length + 0.5 * d00 * ph + (d0 @ nn) * ph
                t_back = length + 0.5 * d00 * ph - (d0 @ nn) * ph
                lbar[a] += 0.5 * length
                cbar[a] += 0.5 * (0.5 * (t_fwd + t_back) - length)
                ow[a] += 0.5 * 0.5 * (t_fwd - t_back)
        h6 = FINV @ lbar
        hij = np.array([[h6[0], h6[3], h6[4]], [h6[3], h6[1], h6[5]], [h6[4], h6[5], h6[2]]])
        h0 = np.linalg.lstsq(DIRS, ow, rcond=None)[0]
        R = tidal(2 * cbar.mean(), h0, hij, kk, ww)
        C = np.cos(k / 2)
        form = k * k / 4 * (C - 1)
        say(f"    wavelength {lam:2d}: published tidal table {exact:.1e}; read back h_xy = {hij[0, 1]:.8f} (C = {C:.8f}),"
            f" h_0y = {h0[1]:.8f} (-(1+C)/2 = {-(1 + C) / 2:.8f})")
        say(f"                   false tidal entry R_xy = {R[0, 1]:.8f}; (k^2/4)(C-1) = {form:.8f}; the review's {want[lam]:.8f}")
        ok &= exact == 0.0 and abs(R[0, 1] - want[lam]) < 6e-9 and abs(R[0, 1] - form) < 1e-14
        ok &= abs(hij[0, 1] - C) < 1e-12 and abs(h0[1] + (1 + C) / 2) < 1e-12
    held.append(("V1", bool(ok)))
    say("V1 %s" % ("HELD" if ok else "FAILED"))
    say()

    # ---- V2
    rng = np.random.default_rng(20261224)
    worst, ratio_new, ratio_old = 0.0, [], []
    for _ in range(1000):
        T = rng.normal(size=(4, 4))
        T = T + T.T
        E, p = T[0, 0], np.trace(T[1:, 1:])
        h00, h0, hij = metric_from_trace_turned(T[0, 0], T[0, 1:], T[1:, 1:])     # K = 1
        nn = rng.normal(size=3)
        nn /= np.linalg.norm(nn)
        tnn = nn @ T[1:, 1:] @ nn
        worst = max(worst, abs(0.5 * h00 - (E + p) / 4), abs(0.5 * nn @ hij @ nn - ((E - p) / 4 + tnn / 2)),
                    np.abs(h0 - T[0, 1:]).max())
    E, p, tnn = 1.0, 0.0, 0.0
    new = ((E + p) / 4) / ((E - p) / 4 + tnn / 2)
    old = (E + p) / (0.5 * (E - p) + tnn)
    ok = worst < 1e-12 and new == 1.0 and old == 2.0
    held.append(("V2", bool(ok)))
    say(f"V2. 1,000 random sources: largest miss of the three forms {worst:.1e}. Matter with no pushes: clock's source"
        f" over a length's = {new:.0f} in the review's form, {old:.0f} in the brief's sentence as it stood.")
    say("V2 %s" % ("HELD" if ok else "FAILED"))
    say()

    # ---- V3
    r2 = np.sqrt(2.0)
    roots = np.roots(np.polymul(np.polymul([4, 3 * r2], [4, 3 * r2]), [2, 5]) - np.array([0, 0, 96, 144]))
    t = float([x.real for x in roots if abs(x.imag) < 1e-12 and x.real > 0][0])
    w = float(np.sqrt(t))
    gD, gO = 4.5 + 3 * t, 5 + 2 * t
    a, b = (3 * r2 + 4 * t) / np.sqrt(gD * gO), 2 * r2 / gO
    say(f"V3. positive root: t = {t:.16f}, w = {w:.16f} (the review's 0.5766172371439903); a = {a:.12f}, 2b = {2 * b:.12f}")
    Hf, _ = nsq.steps("face")
    long_steps = [tuple(2 * c for c in v) for v in itertools.product((-1, 0, 1), repeat=3)
                  if sum(abs(c) for c in v) == 1]
    H = np.array([tuple(h) for h in Hf] + long_steps)
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    d = len(H)
    rng = np.random.default_rng(2026122499)
    dirs = [v / np.linalg.norm(v) for v in rng.normal(size=(200, 3))]

    def spread(wt, k0=0.005):
        S, PH, PB, KH, KB, F = nsq.build(H, opp, np.array([1.0] * 12 + [wt] * 6))
        fast, slow = [], []
        for kh in dirs:
            ph = np.repeat(np.exp(-1j * H.astype(float) @ (k0 * kh)), 2)
            ev, vec = np.linalg.eig(ph[:, None] * S)
            for j in range(2 * d):
                wj = -np.angle(ev[j])
                if 1e-7 < wj < 0.05:
                    (fast if nsq.kinds((KH @ vec[:, j]).reshape(3, 3), kh)[0] > 0.5 else slow).append(wj / k0)
        fast, slow = np.array(fast), np.array(slow)
        return (fast.max() - fast.min()) / fast.mean(), fast.mean(), (slow.mean() if slow.size else float("nan")), len(fast)

    res = {}
    for wt in (w - 0.001, w, w + 0.001, 0.576616):
        res[wt] = spread(wt)
        say(f"    weight {wt:.9f}: spread of the fast speed over 200 new directions {res[wt][0]:.3e};"
            f" fast {res[wt][1]:.7f}, slow {res[wt][2]:.7f}; fast waves found {res[wt][3]}")
    ok = (abs(w - 0.5766172371439903) < 1e-12 and abs(a - 2 * b) < 1e-12 and res[w][0] < 1e-5
          and res[w - 0.001][0] > 10 * res[w][0] and res[w + 0.001][0] > 10 * res[w][0]
          and abs(res[w][1] - 0.99857) < 1e-4)
    held.append(("V3", bool(ok)))
    say("V3 %s" % ("HELD" if ok else "FAILED"))
    say()

    # ---- V4
    corners = list(itertools.product((0, 1), repeat=3))
    faces = [[p for p in corners if p[axis] == side] for axis in range(3) for side in (0, 1)]
    tally = {}
    for kf in (3, 4, 5):
        cnt = {"black": 0, "white": 0, "both": 0}
        sets = list(itertools.combinations(range(6), kf))
        for s in sets:
            one = {}
            for col, name in ((0, "black"), (1, "white")):
                pts = [p for p in corners if fao.color(p) == col]
                pairs = [tuple(p for p in faces[i] if fao.color(p) == col) for i in s]
                one[name] = fao.merged_count(pts, pairs) == 1
                cnt[name] += one[name]
            cnt["both"] += one["black"] and one["white"]
        tally[kf] = (cnt, len(sets))
        say(f"V4. {kf} faces combining: of {len(sets)} choices, one black dot in {cnt['black']}, one white dot in"
            f" {cnt['white']}, both in {cnt['both']}")
    ok = (tally[3][0] == {"black": 16, "white": 16, "both": 12} and tally[4][0]["both"] == 15 and tally[5][0]["both"] == 6)
    held.append(("V4", bool(ok)))
    say("V4 %s" % ("HELD" if ok else "FAILED"))
    say()
    say(f"{sum(h for _, h in held)} of {len(held)} held: " + ", ".join(f"{n} {'held' if h else 'FAILED'}" for n, h in held))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"written: {out}")


if __name__ == "__main__":
    main()

# OUTCOME (run 1, 24 December 2026; output sandbox/out/review_checks_look_run1.txt). Four of four held.
#   V1 HELD: -0.01173873, -0.00074079, -0.00004641, -0.00000290; the readings h_xy = C, h_0y = -(1 + C)/2.
#   V2 HELD: largest miss 8.9e-16; clock's source over a length's is 1 in the review's form, 2 in the
#   brief's sentence as it stood.   V3 HELD: w = 0.5766172371439906; spread 2.7e-7 at the root, 2.4e-4 at
#   0.001 either side; fast 0.9985664, slow 0.4992831. (At 0.576616, the older fitted figure, the spread
#   at this wave number is 1.0e-7: the best weight at a finite wave number sits a hair off the root.)
#   V4 HELD: 16, 16, 12 of 20; four faces 15 of 15; five faces 6 of 6.
