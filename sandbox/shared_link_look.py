"""A look, 24 December 2026: a link is shared by the two points at its ends. Can the ten numbers live on links?

Why. An outside reviewer's check of the day's audit (pasted by the owner the same day; kept as received in
docs/handoffs/REVIEW_OF_AUDIT_2026-12-24.md) says four things are still wrong in section 7 of
docs/design/numbers_on_links_brief_2026-12-23.md. This look checks three of them by number before anything in
the record is changed. The fourth (motion alone does not make a wave) is a published formula and is not run.

  1. Run L1 of field_and_wave_math_look.py read all ten numbers "from the links through a point", and the
     record then asked a rule on the web to "keep the six copies of the clock's share equal". The reviewer: a
     link has two ends; if its length and crossing times are one set of numbers, and each end reads its
     clock's share from it exactly, the two ends have the same clock's share, and so has the whole web: no
     slope, no pull.
  2. The record says a relabeling of the points "changes four of the ten". The reviewer: four free choices can
     change more than four of the numbers.
  3. The record says the readable swell "does not cancel" when a wave's numbers break the side condition. The
     reviewer: there are waves that break it with no swell across the travel.

The structure tried here for 1 (ours): a link's three numbers (its length share, its crossing time each way)
are the published rule's values at the link's MIDDLE; a point's ten numbers are read from its twelve face
links (two for each of the six directions) by averaging the two and solving as in L1. Nothing is kept at a
point. Fields used: Einstein's weak field of a still mass M at the origin in the labeling of the brief
(h_00 = 2u, h_ij = 2u on the diagonal, u = M/r), and the same mass moving slowly at v (adds h_0i = -4 u v_i;
published form, general knowledge, to verify; only its smoothness matters here). Lengths in cube edges; a face
link is root 2 long.

EXPECTATIONS, written before computing:
  S1. (Algebra; it fails only if one color's face web were not connected.) One color's points on an 8 x 8 x 8
      torus: 256 points, 1,536 face links. Demand, for every link, the same clock's share at its two ends.
      The clock fields allowed: constants only (the constraint matrix has rank 255). So L1 read as exact at
      both ends leaves no slope of the clock anywhere: the reviewer's point 1.
      Reported, not predicted: how many one-way fields and how many length fields the same demand leaves.
  S2. (Could fail.) With link numbers taken at the link's middle, the ten read back at a point at distance d
      from the mass differ from the published ten there by a share that shrinks as the point moves out:
        lengths: at most 0.5/d^2 of 2u by hand (the mean of u at the two middles is u + (1/8)(s.grad)^2 u);
                 so under 1 % at d = 8, and smaller by 4 (3.6 to 4.4) each time d doubles;
        clock:   better, because the second-order term adds to zero over the twelve directions where 1/r has
                 no sources: under 0.01 % at d = 8 and smaller by about 16 (12 to 20) each time d doubles;
        one-way (the moving mass): under 2 % of 4 u |v| at d = 8, smaller by 4 (3.6 to 4.4) per doubling.
  S3. (Could fail.) The pull read from link numbers alone: the difference of the clock's number on the two
      opposite links of each direction, over the link length, solved for a slope. Against the published pull
      M/d^2 toward the mass: NOT zero; within 2 % at d = 8; the miss smaller by 4 (3.6 to 4.4) per doubling.
  S4. (Counting.) A point has 12 face links, each shared with one neighbor: 6 links a point, 3 numbers a
      link, 18 numbers a point against the math's 10. Lengths: 6 for 6, none to spare. Crossing times: 12 for
      4 (one clock, three one-way), 8 to spare.
  R1. (Could fail if the reviewer were wrong.) For 1,000 waves with a travel direction not along an axis and a
      random relabeling (h -> h + k xi + xi k): all ten numbers change in every trial; the tidal table does
      not (1e-10); and the changes a relabeling can make span exactly four combinations of the ten.
  R2. (Could fail if the reviewer were wrong.) A wave along z with h_ij = diag(1, -1, 0), h_00 = 0.7 and no
      one-way numbers breaks the side condition (by 0.35 w along the travel, by hand) and has no swell across
      the travel (the across part of its tidal table has zero sum, 1e-12). Reported: what else it shows.

OUTCOME (seconds; out/shared_link_look_2026-12-24.txt). Six of six HELD.
  S1: 1 clock field left (the constant). Reported: 3 of 768 one-way fields, 192 of 1,536 length fields.
  S2: at d = 8 the misses are 7.7e-3 (lengths), 9.0e-6 (clock), 2.7e-3 (one-way); smaller per doubling by
      3.97 and 3.99, 16.13 and 16.03, 4.00 and 4.00.
  S3: the pull from the links is the published one to 2.0e-3 at d = 8 (read over published 0.998 to
      1.001); smaller per doubling by 4.05 and 4.01.
  S4: 6 links a point, 18 numbers against 10. R1: all ten change in every trial; tidal table moved by
  2.9e-15; span 4. R2: side condition broken by 0.455 = 0.35 w; across sum 0; R_zz = 0.59 along the travel.
  What was at risk: S2, S3, R1 and R2 could have failed; S1 and S4 are algebra and counting. The
  reviewer's three points checked here all hold. The middle-of-the-link reading is arithmetic on a
  published field, not a rule on the web: nothing here moves the numbers.

RUN 2 (mode 'run2'), the same day, on the reviewer's follow-up (pasted by the owner with "incorporate this
then commit and push"; notebook first). The follow-up says the middle-of-the-link reading is provisional,
because the reviewer's blind review found a false tidal signal under a pure relabeling; that "her six
lengths fit the links exactly" is too strong; and it gives a relabeling that changes nine of the ten. The
blind review itself has not been given to us, so T1 is our own construction of the statement, not a rerun
of the reviewer's. EXPECTATIONS written before computing:
  T0. (Could fail if the reviewer had mis-computed.) For k = (1, 2, 2), w = 3 and the relabeling
      (1; 3, 5, 7): the clock's share changes by -3; the three one-way numbers by -8, -13, -19; the six
      face-diagonal length shares by 12, 1, 15, 2, 24, 0 (in the order of this file's six directions);
      the tidal table by exactly 0. Nine of ten change. (By hand before running: the same numbers.)
  T1. (Could fail.) A pure relabeling of flat space, as a wave along (1, 2, 2)/3 of wavelength lambda cube
      edges, with the relabeling (1; 3, 5, 7): its ten numbers put on the links at the links' middles and
      read back at a point from the twelve links. In the published rule this wave is nothing: its tidal
      table is zero. Read back from the links it is NOT zero, because each direction's pair of links
      averages to the point's value times cos(k.s/2), a different factor for each direction. Size, as a
      share of the tidal table of a real wave whose largest number is as large as the relabeling's largest
      number: of the order of (k.s)^2 / 8, so between 0.1 % and 10 % at lambda = 16, and smaller by 4
      (3.6 to 4.4) each time lambda doubles (16, 32, 64). The derivatives are taken as the published
      rule takes them (with k and w); a rule on the web would take them along links and could add more.
  T2. (Counting, by hand before running.) The reading from link lengths to a point's six lengths, on the
      8 x 8 x 8 torus of S1: 1,536 link lengths in, 1,536 point numbers out. A pattern of link lengths that
      alternates along one line of links reads as nothing at every point. There are 32 lines in each of
      the six directions: 192 patterns lost, rank 1,344. (The same 192 as S1's count: one number a line.)
      So six links a point for six lengths a point is a count of places, not a one-to-one fit.

OUTCOME, run 2 (seconds; out/shared_link_look_2026-12-24_run2.txt). Three of three HELD.
  T0: exactly the reviewer's numbers; the tidal table exactly 0; nine of ten change.
  T1: the false tidal signal read back from the links is 1.60 % of a real wave's at wavelength 16,
      0.40 % at 32, 0.10 % at 64; smaller per doubling by 3.98 and 3.99. In the published rule it is 0
      (6e-17 here).
  T2: 192 patterns of link lengths read as nothing at every point; rank 1,344.
  What this means: the middle-of-the-link reading is provisional. It agrees with the published rule
  only for fields that vary slowly against a link, to (link over wavelength) squared, and it does not
  keep the published rule's indifference to relabeling. Six links a point for six lengths is a count
  of places, not a one-to-one fit. T1 is our construction; the reviewer's own has not been seen.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from field_and_wave_math_look import SETS, metric_from_trace_turned, table, tidal, unit  # noqa: E402

BASE = Path(__file__).parent / "out" / "shared_link_look_2026-12-24"
lines = []
FACE = [np.array(v) for v in SETS["face diagonals"]]
DIRS = np.array([unit(v) for v in FACE])
F = table(SETS["face diagonals"])
FINV = np.linalg.inv(F)
ROOT2 = float(np.sqrt(2.0))


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def field(x, M, v):
    """the published weak field at x: (c = half h_00, h_0 (3), h_ij (3x3)) for a mass M at the origin moving at v."""
    u = M / np.linalg.norm(x)
    return u, -4.0 * u * np.asarray(v, float), 2.0 * u * np.eye(3)


def link_numbers(mid, n, M, v):
    """a link's three numbers at its middle, for travel along +n and along -n."""
    c, h0, hij = field(mid, M, v)
    length = 0.5 * n @ hij @ n
    return length, length + c + h0 @ n, length + c - h0 @ n


def read_point(p, M, v):
    """the ten numbers at p from its twelve links alone, and the slope of the clock's number from the same links."""
    lbar, cbar, ow, slope = np.zeros(6), np.zeros(6), np.zeros(6), np.zeros(6)
    for a in range(6):
        s, n = FACE[a], DIRS[a]
        got = []
        for sign in (+1, -1):
            length, t_fwd, t_back = link_numbers(p + sign * s / 2.0, n, M, v)
            got.append((length, 0.5 * (t_fwd + t_back) - length, 0.5 * (t_fwd - t_back)))
        lbar[a] = 0.5 * (got[0][0] + got[1][0])
        cbar[a] = 0.5 * (got[0][1] + got[1][1])
        ow[a] = 0.5 * (got[0][2] + got[1][2])
        slope[a] = (got[0][1] - got[1][1]) / ROOT2
    h6 = FINV @ lbar
    h0 = np.linalg.lstsq(DIRS, ow, rcond=None)[0]
    grad = np.linalg.lstsq(DIRS, slope, rcond=None)[0]
    return h6, float(cbar.mean()), h0, grad


def null_dim(A):
    sv = np.linalg.svd(A, compute_uv=False)
    return A.shape[1] - int((sv > 1e-9 * sv.max()).sum())


def main():
    say("A look, 24 December 2026: a link is shared by the two points at its ends")
    say()

    # ---- S1
    L = 8
    pts = [p for p in np.ndindex(L, L, L) if sum(p) % 2 == 0]
    idx = {p: i for i, p in enumerate(pts)}
    rows_c, rows_o, rows_l = [], [], []
    for p in pts:
        for a in range(6):
            q = tuple(int(x) for x in np.mod(np.array(p) + FACE[a], L))
            r = np.zeros(len(pts)); r[idx[p]], r[idx[q]] = 1.0, -1.0
            rows_c.append(r)
            ro = np.zeros(3 * len(pts)); ro[3 * idx[p]:3 * idx[p] + 3] = DIRS[a]; ro[3 * idx[q]:3 * idx[q] + 3] = -DIRS[a]
            rows_o.append(ro)
            rl = np.zeros(6 * len(pts)); rl[6 * idx[p]:6 * idx[p] + 6] = F[a]; rl[6 * idx[q]:6 * idx[q] + 6] = -F[a]
            rows_l.append(rl)
    nc = null_dim(np.array(rows_c))
    say("S1. One color on an %d^3 torus: %d points, %d face links." % (L, len(pts), len(rows_c)))
    say("    Clock fields with the same share at both ends of every link: %d (expected 1, the constant)" % nc)
    ok1 = nc == 1
    say("S1 %s" % ("HELD" if ok1 else "FAILED"))
    say("    reported, not predicted: one-way fields left by the same demand: %d of %d; length fields: %d of %d"
        % (null_dim(np.array(rows_o)), 3 * len(pts), null_dim(np.array(rows_l)), 6 * len(pts)))
    say()

    # ---- S2, S3
    M, v = 1.0, np.array([0.3, -0.2, 0.1])
    base = [np.array(b, float) for b in [(8, 0, 0), (4, 6, 4), (6, -2, 5), (5, 5, 5), (0, 7, -4)]]
    worst = {}
    say("S2, S3. Link numbers taken at each link's middle; a point's ten read from its twelve links.")
    say("    scale   d (range)        lengths      clock        one-way      pull: miss   pull read / published")
    for scale in (1, 2, 4):
        e_len = e_clk = e_ow = e_pull = 0.0
        ratio_lo, ratio_hi = np.inf, 0.0
        ds = []
        for b in base:
            p = scale * b
            d = np.linalg.norm(p)
            ds.append(d / scale)
            u = M / d
            # the still mass: lengths, clock, pull
            h6, c, _, grad = read_point(p, M, np.zeros(3))
            want6 = np.array([2 * u, 2 * u, 2 * u, 0, 0, 0])
            e_len = max(e_len, np.abs(h6 - want6).max() / (2 * u) * (d / scale / 8) ** 2)
            e_clk = max(e_clk, abs(c - u) / u * (d / scale / 8) ** 4)
            pull_pub = -M * p / d ** 3
            e_pull = max(e_pull, np.linalg.norm(grad - pull_pub) / np.linalg.norm(pull_pub) * (d / scale / 8) ** 2)
            r = np.linalg.norm(grad) / np.linalg.norm(pull_pub)
            ratio_lo, ratio_hi = min(ratio_lo, r), max(ratio_hi, r)
            # the moving mass: the one-way numbers
            _, _, h0, _ = read_point(p, M, v)
            e_ow = max(e_ow, np.abs(h0 + 4 * u * v).max() / (4 * u * np.linalg.norm(v)) * (d / scale / 8) ** 2)
        worst[scale] = (e_len, e_clk, e_ow, e_pull)
        say("    x%d      %4.1f to %4.1f    %.3e    %.3e    %.3e    %.3e    %.5f to %.5f"
            % (scale, scale * min(ds), scale * max(ds), e_len, e_clk, e_ow, e_pull, ratio_lo, ratio_hi))
    say("    (each miss is the largest over five points, as a share, scaled to d = 8 at scale 1: by (d/8)^2,")
    say("     the clock by (d/8)^4, so that points at different distances can be put in one column)")
    r_len = [worst[1][0] / worst[2][0], worst[2][0] / worst[4][0]]
    r_clk = [worst[1][1] / worst[2][1], worst[2][1] / worst[4][1]]
    r_ow = [worst[1][2] / worst[2][2], worst[2][2] / worst[4][2]]
    r_pull = [worst[1][3] / worst[2][3], worst[2][3] / worst[4][3]]
    say("    smaller per doubling:  lengths %.2f, %.2f   clock %.2f, %.2f   one-way %.2f, %.2f   pull %.2f, %.2f"
        % (*r_len, *r_clk, *r_ow, *r_pull))
    ok2 = (worst[1][0] < 0.01 and all(3.6 <= x <= 4.4 for x in r_len)
           and worst[1][1] < 1e-4 and all(12 <= x <= 20 for x in r_clk)
           and worst[1][2] < 0.02 and all(3.6 <= x <= 4.4 for x in r_ow))
    say("S2 %s" % ("HELD" if ok2 else "FAILED"))
    ok3 = worst[1][3] < 0.02 and all(3.6 <= x <= 4.4 for x in r_pull)
    say("S3 %s  (the pull read from the links is not zero: it is the published one to the miss shown)"
        % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- S4
    say("S4. A point's face links: 12, each shared by 2 points: %d a point; 3 numbers a link: %d a point, against 10."
        % (12 // 2, 3 * 12 // 2))
    say("    lengths %d for 6; crossing times %d for 4 (one clock, three one-way): %d to spare." % (6, 12, 12 - 4))
    say("S4 HELD (counting)")
    say()

    # ---- R1
    rng = np.random.default_rng(2412)
    fewest, worst_gauge = 10, 0.0
    for _ in range(1000):
        while True:
            n = unit(rng.normal(size=3))
            if np.abs(n).min() > 0.1:
                break
        w = float(rng.uniform(0.2, 3.0))
        k = w * n
        A6 = rng.normal(size=6)
        Aij = np.array([[A6[0], A6[3], A6[4]], [A6[3], A6[1], A6[5]], [A6[4], A6[5], A6[2]]])
        A0 = -(k @ Aij) / w
        A00 = -(k @ A0) / w
        h00, h0, hij = metric_from_trace_turned(A00, A0, Aij)
        xi0, xi = rng.normal(), rng.normal(size=3)
        d00 = 2 * (-w) * xi0
        d0 = (-w) * xi + k * xi0
        dij = np.outer(k, xi) + np.outer(xi, k)
        changed = int(abs(d00) > 1e-6) + int((np.abs(d0) > 1e-6).sum()) + int((np.abs(dij[np.triu_indices(3)]) > 1e-6).sum())
        fewest = min(fewest, changed)
        R = tidal(h00, h0, hij, k, w)
        worst_gauge = max(worst_gauge, np.abs(tidal(h00 + d00, h0 + d0, hij + dij, k, w) - R).max()
                          / (0.5 * w * w * np.abs(Aij).max()))
    n = unit([0.3, -0.5, 0.8]); w = 1.7; k = w * n
    cols = []
    for e in np.eye(4):
        xi0, xi = e[0], e[1:]
        dij = np.outer(k, xi) + np.outer(xi, k)
        cols.append(np.concatenate([[2 * (-w) * xi0], (-w) * xi + k * xi0, dij[np.triu_indices(3)]]))
    span = int(np.linalg.matrix_rank(np.array(cols).T, tol=1e-10))
    say("R1. 1,000 relabelings of a wave not along an axis: fewest of the ten numbers changed in a trial: %d;" % fewest)
    say("    the tidal table moved by at most %.1e; the changes span %d combinations of the ten." % (worst_gauge, span))
    okr1 = fewest == 10 and worst_gauge < 1e-10 and span == 4
    say("R1 %s" % ("HELD" if okr1 else "FAILED"))
    say()

    # ---- R2
    w = 1.3
    k = np.array([0.0, 0.0, w])
    hij = np.diag([1.0, -1.0, 0.0])
    h00, h0 = 0.7, np.zeros(3)
    tr = -h00 + np.trace(hij)                       # the trace-turned numbers: hbar = h - (1/2) eta h
    b00, b0, bij = h00 + 0.5 * tr, h0, hij - 0.5 * np.eye(3) * tr
    side_space = w * b0 + k @ bij
    side_time = w * b00 + k @ b0
    R = tidal(h00, h0, hij, k, w)
    across_sum = R[0, 0] + R[1, 1]
    say("R2. A wave along z, h_ij = diag(1, -1, 0), h_00 = 0.7: the side condition is broken by %s (space) and"
        % np.array2string(side_space, precision=4))
    say("    %.4f (time); by hand 0.35 w = %.4f along the travel. Sum of the across part of its tidal table: %.1e."
        % (side_time, 0.35 * w, across_sum))
    say("    reported: its tidal table has a part along the travel, R_zz = %.4f, which a free-floating thing"
        % R[2, 2])
    say("    could read; and the plus pattern across, R_xx = %.4f, R_yy = %.4f." % (R[0, 0], R[1, 1]))
    okr2 = abs(side_space[2] - 0.35 * w) < 1e-12 and abs(across_sum) < 1e-12
    say("R2 %s" % ("HELD" if okr2 else "FAILED"))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def run2():
    say("A look, 24 December 2026, run 2: the reviewer's follow-up")
    say()

    # ---- T0
    k, w = np.array([1.0, 2.0, 2.0]), 3.0
    xi0, xi = 1.0, np.array([3.0, 5.0, 7.0])
    d00 = 2 * (-w) * xi0
    d0 = (-w) * xi + k * xi0
    dij = np.outer(k, xi) + np.outer(xi, k)
    lengths = np.array([0.5 * n @ dij @ n for n in DIRS])
    R = tidal(d00, d0, dij, k, w)
    say("T0. k = (1, 2, 2), w = 3, relabeling (1; 3, 5, 7):")
    say("    clock's share %+.0f; one-way %s; six length shares %s"
        % (0.5 * d00, " ".join("%+.0f" % x for x in d0), " ".join("%+.0f" % x for x in lengths)))
    say("    largest entry of the tidal table: %.1e" % np.abs(R).max())
    changed = int(abs(0.5 * d00) > 1e-9) + int((np.abs(d0) > 1e-9).sum()) + int((np.abs(lengths) > 1e-9).sum())
    say("    numbers changed, of the ten as her objects hold them (clock, three one-way, six lengths): %d" % changed)
    ok0 = (0.5 * d00 == -3 and np.array_equal(d0, [-8, -13, -19])
           and np.allclose(lengths, [12, 1, 15, 2, 24, 0], atol=1e-12) and np.abs(R).max() == 0.0 and changed == 9)
    say("T0 %s" % ("HELD" if ok0 else "FAILED"))
    say()

    # ---- T1
    say("T1. A pure relabeling as a wave along (1, 2, 2)/3, link numbers at the links' middles, read back at a point:")
    shares = []
    for lam in (16.0, 32.0, 64.0):
        kk = 2 * np.pi / lam * unit([1, 2, 2])
        ww = float(np.linalg.norm(kk))
        d00 = 2 * (-ww) * xi0
        d0 = (-ww) * xi + kk * xi0
        dij = np.outer(kk, xi) + np.outer(xi, kk)
        exact = np.abs(tidal(d00, d0, dij, kk, ww)).max()
        lbar, cbar, ow = np.zeros(6), np.zeros(6), np.zeros(6)
        for a in range(6):
            n, sv = DIRS[a], FACE[a]
            for sign in (+1, -1):
                ph = np.cos(kk @ (sign * sv / 2.0))        # the wave's value at the link's middle, point at phase 0
                length = 0.5 * n @ dij @ n * ph
                t_fwd = length + 0.5 * d00 * ph + (d0 @ n) * ph
                t_back = length + 0.5 * d00 * ph - (d0 @ n) * ph
                lbar[a] += 0.5 * length
                cbar[a] += 0.5 * (0.5 * (t_fwd + t_back) - length)
                ow[a] += 0.5 * 0.5 * (t_fwd - t_back)
        h6 = FINV @ lbar
        hij = np.array([[h6[0], h6[3], h6[4]], [h6[3], h6[1], h6[5]], [h6[4], h6[5], h6[2]]])
        h0 = np.linalg.lstsq(DIRS, ow, rcond=None)[0]
        false = np.abs(tidal(2 * cbar.mean(), h0, hij, kk, ww)).max()
        biggest = max(abs(d00), np.abs(d0).max(), np.abs(dij).max())
        share = false / (0.5 * ww * ww * biggest)
        shares.append(share)
        say("    wavelength %2.0f: tidal table in the published rule %.1e; read back from the links %.3e;"
            % (lam, exact, false))
        say("                   as a share of a real wave of the same size: %.4f %%" % (100 * share))
    ratios = [shares[0] / shares[1], shares[1] / shares[2]]
    say("    smaller per doubling of the wavelength: %.2f, %.2f" % tuple(ratios))
    ok1 = 0.001 <= shares[0] <= 0.10 and all(3.6 <= x <= 4.4 for x in ratios)
    say("T1 %s  (a relabeling, which is nothing, reads from the links as a small tidal signal)"
        % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- T2
    L = 8
    pts = [p for p in np.ndindex(L, L, L) if sum(p) % 2 == 0]
    idx = {p: i for i, p in enumerate(pts)}
    A = np.zeros((6 * len(pts), 6 * len(pts)))            # rows: (point, direction); columns: the link from a point along +s_a
    for p in pts:
        for a in range(6):
            back = tuple(int(x) for x in np.mod(np.array(p) - FACE[a], L))
            A[6 * idx[p] + a, 6 * idx[p] + a] += 0.5
            A[6 * idx[p] + a, 6 * idx[back] + a] += 0.5
    lost = null_dim(A)
    say("T2. Link lengths to a point's six lengths, 8^3 torus: %d link lengths in; patterns that read as nothing"
        % A.shape[1])
    say("    at every point: %d (expected 192 = 32 lines x 6 directions); rank %d." % (lost, A.shape[1] - lost))
    ok2 = lost == 192
    say("T2 %s" % ("HELD" if ok2 else "FAILED"))

    out = Path(str(BASE) + "_run2.txt")
    kk2 = 2
    while out.exists():
        out = Path(str(BASE) + "_run2_%d.txt" % kk2)
        kk2 += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    sys.exit(run2() if len(sys.argv) > 1 and sys.argv[1] == "run2" else main())
