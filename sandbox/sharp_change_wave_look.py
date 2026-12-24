"""A look (sandbox, rule 16), 23 December 2026: does a SHARP change in the release rate still arrive at one speed?

Why. `steady_release_look.py` (same day) ran the plain wave rule on one color's face-diagonal web,
    level(t+1) = 2 level(t) - level(t-1) + k (sum of the 12 neighbors - 12 level(t)) + rate,
with a rate that rises smoothly over 12 ticks, and read that a change arrives at 2 sqrt(k) cube edges a tick in three
directions. An outside reviewer (22-23 December) says that is true only of long smooth waves and that three things
were not looked at. This script tests the reviewer's three claims; it is written to break them if they can be broken.
The stepping (`NB`, `nsum`, `rate`, `cross`, the read points) is copied from `steady_release_look.py`, which is not
changed. Everything here is ours, unverified; a look, not a finding.

Settings, all fixed before any run and all reported: k = 0.2 (the existing script's first run: its default, the file
`out/steady_release_look_2026-12-23.txt`) and k = 0.25 (its second run, `..._k0.25.txt`); box 128 a side, 100 ticks,
the second change at tick 40, the same nine read points; rise time 12 ticks (the control) and 1 tick (the test);
one extra run in a box 144 a side (k = 0.2, one-tick rise) to see whether the box size matters at all.
Give `smoke` as an argument for a small quick run that checks the code and writes nothing.

The reviewer's claims.
  (1) The exact relation for this rule is 4 sin^2(w/2) = k [12 - 4 (cos qx cos qy + cos qy cos qz + cos qz cos qx)]
      (w = turn of the wave per tick, q = turn per cube edge along x, y, z), so 2 sqrt(k) is the speed only of long
      smooth waves; shorter waves travel at speeds that depend on direction and wavelength.
  (2) With a ONE-tick rise and the same halfway crossing, eight of nine locations miss a 0.2-tick tolerance; at
      about 24 edges the arrival is late by 0.498 tick along a face diagonal, 0.628 along a cube edge, 0.427 along
      a body diagonal.
  (3) The bracket's largest value is 16, so k = 0.25 sits exactly on the edge of stability; one pattern alternating
      tick to tick can grow linearly; in a wrapped box the uniform part grows without limit while the source runs.

EXPECTATIONS, written before computing (E1 to E5 as handed to this script's author; the lines marked "pencil" are
arithmetic done on paper before any run and are part of what is being tested):

  E1 (exact). The relation in (1) holds for this rule: 20 random wave vectors (whole numbers of turns round a box
      30 a side, seed in the code) are stepped with the copied rule from a start that does not use the formula, the
      turn per tick w is measured from the stepped field, and it agrees with the formula to 1e-9 (k = 0.2; the same
      20 at k = 0.25 are reported too). And the group speed from the formula (the speed of a packet of waves),
      tabulated for wavelengths 64, 16, 8, 4 cube edges along [100], [110], [111] at k = 0.2 and 0.25, differs from
      2 sqrt(k) by more than 1 % at wavelength 8 in at least one direction, at each of the two k.
      Pencil, against the reviewer's wording: along [100] at k = 0.25 the relation reduces to sin(w/2) = sin(q/2),
      so w = q exactly and waves running straight along a cube edge travel at exactly 1 at EVERY wavelength; the
      1 % at k = 0.25 must then come from [110] or [111]. Pencil: [100] at k = 0.2, wavelength 8: about 1.7 % slow;
      [111] at k = 0.25, wavelength 8: about 2.8 % slow.
      FAILS if any of the 20 misses 1e-9, or if at either k no direction is off by more than 1 % at wavelength 8.

  E2. Control first: with the twelve-tick rise this script's halfway crossings (the rise's and the change's, nine
      locations, k = 0.2) reproduce the numbers printed in the existing output within 0.02 tick. If the control
      fails the comparison means nothing and E2 is FAILED whatever else is found.
      Then, one-tick rise, k = 0.2, the rise's halfway crossing (the same `cross` at the same level, expected tick
      0.5 + d / (2 sqrt(k)), the existing script's own formula TAU/2 + d/c): at the three far locations (d about 24)
      the arrival is late by more than 0.2 tick in at least two of the three directions, and the lateness is the
      reviewer's 0.498 (face diagonal) / 0.628 (cube edge) / 0.427 (body diagonal) within 0.1 tick each.
      Reported without a verdict: how many of the nine miss 0.2 tick (reviewer: eight); the same for the change's
      crossing and for k = 0.25; the ticks at which the front crosses 10 % and 90 % of the step (how wide the front
      has become); the largest overshoot.
      FAILS if the control misses, or fewer than two far locations are late by more than 0.2 tick, or any of the
      three figures is more than 0.1 tick from the reviewer's. The three parts are printed separately.
      Pencil on the box: a change can move at most one cube edge along x (or y, or z) a tick, because every link
      changes each coordinate by at most 1. The nearest wrapped copy of the source is 128 - 24 = 104 or more such
      steps from every read point, and the run is 100 ticks. So the box cannot change any number read here: the
      box-144 run must agree with the box-128 run to rounding (expected: exactly).

  E3 (a description, no verdict). The FIRST detectable change (|level| above 1e-6 of the first step's final level
      at that point) in each direction, against d / (2 sqrt(k)), and against the earliest tick the wiring allows
      (2 + the number of links to the point; the rate is first nonzero at tick 1 and reaches the source's level at
      tick 2).

  E4 (exact). The bracket's largest value is 16. Pencil: cx cy + cy cz + cz cx is a straight line in each cosine,
      so its least value is at corners of the cube of cosines: all alike gives 3, one unlike the other two gives
      -1; so the least is -1 and the bracket's largest value is 12 + 4 = 16, at q = (pi, 0, 0) (levels alternating
      from one x-layer to the next), and, pencil, on the whole line q = (pi, 0, anything) and its relabelings. So
      4 sin^2(w/2) <= 4 needs 16 k <= 4: steady only for k <= 0.25.
      At k = 0.25 that pattern obeys a(t+1) = -2 a(t) - a(t-1) + push. Pencil, before running: one push at tick 0
      gives |a(t)| = t exactly (linear: 100, 1000, 10000 at those ticks); a steady push gives about t/2 (linear);
      a push that itself alternates tick to tick gives t (t+1) / 2 (quadratic, faster than the "linear" handed to
      me, if "resonantly" is read that way). At k = 0.2 the same pattern stays below 1.25 for one push.
      In a wrapped box 16 a side from a small random start (1e-6, at rest): at k = 0.26 the size grows by a
      steady factor each tick, pencil 1.08 + sqrt(1.08^2 - 1) = 1.4879, so by more than 1e6 within 400 ticks; at
      k = 0.2 it never exceeds 3 times its start (pencil bound 2.24); at k = 0.25 it grows about linearly (the
      size at tick 400 about twice that at tick 200).
      FAILS if a wave vector with a bracket above 16 is found or 16 is not reached; or the one-push size at
      k = 0.25 is not t at the three ticks; or the box at k = 0.26 does not grow by 1.4879 a tick (to 0.001) and
      past 1e6; or the box at k = 0.2 passes 3 times its start. The k = 0.25 box line and the steady and
      alternating pushes are reported and compared with the pencil but do not decide the verdict.

  E5. In a wrapped box with a steady source the box average obeys average(t+1) = 2 average(t) - average(t-1) +
      rate / (number of points) exactly (the neighbor term adds to nothing over the whole box), so with a steady
      rate it grows as t^2 without limit: box 16 a side, 4000 ticks, k = 0.2, the same source; the average matches
      that sum to 1e-9 of itself and its tick-to-tick second difference is rate / points at late ticks. Reported:
      whether the level at a point with the average taken out settles (no verdict), and what the existing script
      does about the average.
      FAILS if the box average departs from that sum, or stops growing.

A sandbox look can kill but not crown. Nothing here is registered.

SAID PLAINLY, after the smoke run and before the full run. The smoke run (box 64, 30 ticks, nothing written) was
meant only to check the code, but 30 ticks is long enough for a one-tick rise to reach d = 24, so it showed the
one-tick lateness ahead of the full run. No expectation or scoring rule above was changed after it. Three changes to
the code were made after it, none to a verdict's rule:
  (a) E5: the array holds both colors' webs and they never touch (every link joins points whose x + y + z have the
      same parity); the source drives one. The smoke run took "the box average" over both and so left half of it
      in. The average is now taken over the source's own color, and "points" in E5 is the number of that color.
  (b) a print of the level tick by tick around the arrival at the three far points (one-tick rise), because the
      smoke run showed fronts too abrupt for a "halfway crossing" read between two ticks to mean much.
  (c) a print of the largest tick-to-tick jump behind the front in two later windows (does the flutter die away?),
      because the smoke run showed the level along a cube axis at k = 0.25 flipping sign from tick to tick.
The one-tick rise changes the rate between tick 0 and tick 1; the three changes are descriptions with no verdict.
"""
import math
import re
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ARGS = sys.argv[1:]
SMOKE = "smoke" in ARGS
TAG = "".join(a[4:] for a in ARGS if a.startswith("tag="))
OUT = HERE / "out" / ("sharp_change_wave_look_2026-12-23%s.txt" % (("_" + TAG) if TAG else ""))
if not SMOKE and OUT.exists():
    sys.exit("refusing to overwrite %s (give tag=NAME for a new file)" % OUT)
EXISTING = {0.2: HERE / "out" / "steady_release_look_2026-12-23.txt",
            0.25: HERE / "out" / "steady_release_look_2026-12-23_k0.25.txt"}
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def verdict(ok):
    return "HELD" if ok else "FAILED"


# ---------------------------------------------------------------- copied from steady_release_look.py (unchanged rule)
L, T, T2 = (64, 30, 40) if SMOKE else (128, 100, 40)
L_BIG = 72 if SMOKE else 144
NB = [(a, b, 0) for a in (1, -1) for b in (1, -1)] + [(a, 0, b) for a in (1, -1) for b in (1, -1)] + \
     [(0, a, b) for a in (1, -1) for b in (1, -1)]
PTS = {"along a link": [(6, 6, 0), (12, 12, 0), (17, 17, 0)],
       "along a cube axis": [(8, 0, 0), (16, 0, 0), (24, 0, 0)],
       "along a body diagonal": [(4, 4, 4), (10, 10, 10), (14, 14, 14)]}
FAR = {"along a link": (17, 17, 0), "along a cube axis": (24, 0, 0), "along a body diagonal": (14, 14, 14)}
REVIEWER = {"along a link": 0.498, "along a cube axis": 0.628, "along a body diagonal": 0.427}
ALLP = [p for ps in PTS.values() for p in ps]


def rate(t, tau, t2=T2):
    r = 1.0 if t >= tau else 0.5 * (1 - math.cos(math.pi * t / tau))
    if t >= t2:
        r += 0.5 * (1.0 if t >= t2 + tau else 0.5 * (1 - math.cos(math.pi * (t - t2) / tau)))
    return r


def nsum(f):
    s = np.zeros_like(f)
    for h in NB:
        s += np.roll(f, h, axis=(0, 1, 2))
    return s


def run_wave(box, ticks, k, tau):
    o = box // 2
    f = np.zeros((box, box, box))
    fp = np.zeros_like(f)
    series = {p: [] for p in ALLP + [(0, 0, 0)]}
    for t in range(ticks + 1):
        for p in series:
            series[p].append(f[o + p[0], o + p[1], o + p[2]])
        fn = 2 * f - fp + k * (nsum(f) - 12 * f)
        fn[o, o, o] += rate(t, tau)
        fp, f = f, fn
    # f is now the field at tick ticks + 1; fp the field at tick `ticks`
    return {p: np.array(v) for p, v in series.items()}, float(fp.mean())


def cross(v, level, start):
    for t in range(max(start, 0), len(v) - 1):
        if v[t] < level <= v[t + 1]:
            return t + (level - v[t]) / (v[t + 1] - v[t])
    return float("nan")


# ---------------------------------------------------------------- the formula under test
def bracket(q):
    cx, cy, cz = math.cos(q[0]), math.cos(q[1]), math.cos(q[2])
    return 12 - 4 * (cx * cy + cy * cz + cz * cx)


def w_formula(q, k):
    return 2 * math.asin(min(1.0, math.sqrt(max(0.0, k * bracket(q))) / 2))


def group_speed(q, k, n):
    """n . grad_q w from the formula: 2 sin(w) dw = k dB."""
    w = w_formula(q, k)
    s = [math.sin(x) for x in q]
    c = [math.cos(x) for x in q]
    g = [4 * s[0] * (c[1] + c[2]), 4 * s[1] * (c[0] + c[2]), 4 * s[2] * (c[0] + c[1])]
    return sum(k * gi / (2 * math.sin(w)) * ni for gi, ni in zip(g, n))


def hops(p):
    a = [abs(x) for x in p]
    return max(max(a), (sum(a) + 1) // 2)


say("A look, 23 December 2026: a SHARP change in the release rate on the plain wave rule; the outside reviewer's three claims tested")
say("rule copied from steady_release_look.py; box %d, %d ticks, second change at tick %d%s" % (L, T, T2, "   [SMOKE RUN: small sizes, nothing written, verdicts mean nothing]" if SMOKE else ""))
say("said plainly: a small smoke run (box 64, 30 ticks, nothing written) came before this one and showed the one-tick lateness early; no expectation or")
say("scoring rule was changed after it; three code changes were (see the end of the script's docstring): the E5 average over the source's own color, and two descriptive prints.")
say()

# ================================================================ E1
say("E1. The relation 4 sin^2(w/2) = k [12 - 4 (cos qx cos qy + cos qy cos qz + cos qz cos qx)], measured by stepping")
LB = 30
rng = np.random.default_rng(20261223)
vecs = []
while len(vecs) < 20:
    n = tuple(int(x) for x in rng.integers(0, LB, 3))
    if any(n) and n not in vecs:
        vecs.append(n)
gx, gy, gz = np.meshgrid(np.arange(LB), np.arange(LB), np.arange(LB), indexing="ij")
e1_worst = {}
for k in (0.2, 0.25):
    worst_w = worst_om = worst_spread = worst_resid = 0.0
    for n in vecs:
        q = [2 * math.pi * x / LB for x in n]
        ph = q[0] * gx + q[1] * gy + q[2] * gz
        f = np.cos(ph)                      # a start that does not use the formula:
        fp = np.cos(ph + 0.7)               # the same wave shifted by an arbitrary 0.7 of a radian one tick earlier
        ex = np.exp(-1j * ph)
        amp = [np.mean(fp * ex), np.mean(f * ex)]
        for t in range(40):
            fn = 2 * f - fp + k * (nsum(f) - 12 * f)
            fp, f = f, fn
            amp.append(np.mean(f * ex))
        amp = np.array(amp)
        big = max(abs(amp[1:-1]))
        oms = [(2 - (amp[i + 1] + amp[i - 1]) / amp[i]) for i in range(1, len(amp) - 1) if abs(amp[i]) > 0.3 * big]
        ibest = 1 + int(np.argmax(abs(amp[1:-1])))
        om = 2 - (amp[ibest + 1] + amp[ibest - 1]) / amp[ibest]
        w_meas = math.acos(max(-1.0, min(1.0, 1 - om.real / 2)))
        worst_w = max(worst_w, abs(w_meas - w_formula(q, k)))
        worst_om = max(worst_om, abs(om - k * bracket(q)))
        worst_spread = max(worst_spread, max(abs(x - om) for x in oms))
        # one plane wave only? rebuild the field from its one amplitude (twice it, unless the wave is its own mirror)
        a_end = amp[-1] if abs(np.mean(ex * ex)) > 0.5 else 2 * amp[-1]
        worst_resid = max(worst_resid, float(np.max(np.abs(f - (a_end * np.conj(ex)).real))))
    e1_worst[k] = worst_w
    say("    k = %.2f: 20 random wave vectors in a box %d: largest |w measured - w formula| = %.2e; largest |4 sin^2(w/2) measured - k x bracket| = %.2e;"
        % (k, LB, worst_w, worst_om))
    say("              the measured value is the same at every tick to %.2e; the stepped field stays one plane wave to %.2e" % (worst_spread, worst_resid))
e1a = e1_worst[0.2] < 1e-9
say("    wave vectors used (turns round the box): %s" % " ".join("%d,%d,%d" % n for n in vecs))
say()
say("    group speed from the formula (cube edges a tick) and its difference from 2 sqrt(k):")
DIRS = {"[100]": (1.0, 0.0, 0.0), "[110]": (1 / math.sqrt(2), 1 / math.sqrt(2), 0.0), "[111]": (1 / math.sqrt(3),) * 3}
WL = (64, 16, 8, 4)
say("        k     direction  " + "  ".join("wavelength %-2d       " % wl for wl in WL))
e1b = True
fd_worst = 0.0
for k in (0.2, 0.25):
    c0 = 2 * math.sqrt(k)
    off8 = []
    for dname, n in DIRS.items():
        cells = []
        for wl in WL:
            qm = 2 * math.pi / wl
            q = [qm * x for x in n]
            vg = group_speed(q, k, n)
            h = 1e-6
            fd = (w_formula([(qm + h) * x for x in n], k) - w_formula([(qm - h) * x for x in n], k)) / (2 * h)
            fd_worst = max(fd_worst, abs(fd - vg))
            pct = 100 * (vg / c0 - 1)
            cells.append("%.4f (%+6.2f %%)" % (vg, pct))
            if wl == 8:
                off8.append(abs(pct))
        say("        %.2f  %-9s  %s" % (k, dname, "  ".join("%-20s" % c for c in cells)))
    say("        %.2f  2 sqrt(k) = %.4f; at wavelength 8 the largest difference is %.2f %%, the smallest %.2f %%" % (k, c0, max(off8), min(off8)))
    e1b &= max(off8) > 1.0
say("    (group speed checked against a numerical slope of the formula: largest difference %.1e)" % fd_worst)
say("    E1 %s   [stepping agrees with the formula to 1e-9 at k = 0.2: %s; more than 1 %% off at wavelength 8 in some direction at each k: %s]"
    % (verdict(e1a and e1b), verdict(e1a), verdict(e1b)))
say()

# ================================================================ E2, E3
PAT = re.compile(r"^\s+(along a [a-z ]+?)\s+d =\s*([\d.]+): level x d\s*([\d.]+) then\s*([\d.]+); rise's midpoint at tick\s*([\d.]+) "
                 r"\(expected\s*([\d.]+)\); change's midpoint at\s*([\d.]+) \(expected\s*([\d.]+)\)")


def read_existing(path):
    rows = []
    for ln in path.read_bytes().decode("utf-8").splitlines():
        m = PAT.match(ln)
        if m:
            rows.append((m.group(1).strip(), float(m.group(2)), float(m.group(5)), float(m.group(7))))
    return rows[:9]


say("E2, E3. The existing run again (twelve-tick rise: the control) and with a one-tick rise")
res = {}
means = {}
for k in (0.2, 0.25):
    for tau in (12, 1):
        t0 = time.time()
        res[(k, tau)], means[(k, tau)] = run_wave(L, T, k, tau)
        say("    ran k = %.2f, rise %2d tick(s), box %d, %d ticks (%.0f s)" % (k, tau, L, T, time.time() - t0))
t0 = time.time()
big, _ = run_wave(L_BIG, T, 0.2, 1)
box_diff = max(float(np.max(np.abs(big[p] - res[(0.2, 1)][p]))) for p in ALLP)
say("    ran k = 0.20, rise  1 tick, box %d, %d ticks (%.0f s): largest difference from the box-%d run at any read point and tick = %.1e"
    % (L_BIG, T, time.time() - t0, L, box_diff))
say()

meas = {}
for (k, tau), w in res.items():
    c = 2 * math.sqrt(k)
    k1 = 1 / (8 * math.pi * k)
    for name, ps in PTS.items():
        for p in ps:
            d = math.sqrt(sum(x * x for x in p))
            v = w[p] * d
            a1 = cross(v, 0.5 * k1, 0)
            a2 = cross(v, 1.25 * k1, int(T2 + d / c) - 2)
            lo, hi = int(tau + d / c) + 3, int(T2 + d / c) - 1
            first = next((t for t in range(len(v)) if abs(v[t]) > 1e-6 * k1), float("nan"))
            meas[(k, tau, p)] = dict(name=name, d=d, a1=a1, a2=a2, late1=a1 - (tau / 2 + d / c), late2=a2 - (T2 + tau / 2 + d / c),
                                     t10=cross(v, 0.1 * k1, 0), t90=cross(v, 0.9 * k1, 0),
                                     over=(max(v[:hi]) / k1 - 1) if hi > 0 else float("nan"),
                                     plateau=(v[lo:hi].mean() / k1) if hi > lo else float("nan"),
                                     first=first, texp=d / c)

# the control
ctrl_ok = {}
for k in (0.2, 0.25):
    rows = read_existing(EXISTING[k])
    worst = 0.0
    ok = len(rows) == 9
    for (name, d_old, a1_old, a2_old), p in zip(rows, ALLP):
        m = meas[(k, 12, p)]
        if name != m["name"] or abs(d_old - m["d"]) > 0.006:
            ok = False
        dev = max(abs(m["a1"] - a1_old), abs(m["a2"] - a2_old))
        dev = float("inf") if dev != dev else dev
        worst = max(worst, dev)
    ctrl_ok[k] = ok and worst < 0.02
    say("    CONTROL, k = %.2f, twelve-tick rise: %d lines read from %s; largest difference between this script's halfway crossings and the printed ones = %.4f tick  -> %s"
        % (k, len(rows), EXISTING[k].name, worst, "reproduced" if ctrl_ok[k] else "NOT reproduced"))
say()
for k in (0.2, 0.25):
    c = 2 * math.sqrt(k)
    say("    k = %.2f (2 sqrt(k) = %.4f). Lateness = halfway crossing minus the existing script's expected tick (rise time / 2 + d / (2 sqrt(k)), plus 40 for the change); + is late." % (k, c))
    say("        %-22s %6s | twelve-tick rise: rise   change | one-tick rise: rise   change | one-tick front: 10 %% at   50 %% at   90 %% at  overshoot  level x d / expected" % ("", "d"))
    for name, ps in PTS.items():
        for p in ps:
            a, b = meas[(k, 12, p)], meas[(k, 1, p)]
            say("        %-22s %6.2f |               %+7.3f %+7.3f |            %+7.3f %+7.3f |               %7.2f  %7.2f  %7.2f   %+6.1f %%   %.4f"
                % (name, a["d"], a["late1"], a["late2"], b["late1"], b["late2"], b["t10"], b["a1"], b["t90"], 100 * b["over"], b["plateau"]))
    for which, key in (("rise", "late1"), ("change", "late2")):
        miss = sum(1 for p in ALLP if not abs(meas[(k, 1, p)][key]) < 0.2)
        miss12 = sum(1 for p in ALLP if not abs(meas[(k, 12, p)][key]) < 0.2)
        say("        one-tick %s: %d of 9 locations miss 0.2 tick (twelve-tick: %d of 9)" % (which, miss, miss12))
    say()
say("    The reviewer's three figures (d about 24) beside this script's, one-tick rise:")
say("        %-22s reviewer | k = 0.20: rise   change | k = 0.25: rise   change | twelve-tick control, k = 0.20: rise   change" % "")
far_late = {}
for name, p in FAR.items():
    far_late[name] = meas[(0.2, 1, p)]["late1"]
    say("        %-22s  %.3f   |          %+7.3f %+7.3f |          %+7.3f %+7.3f |                               %+7.3f %+7.3f"
        % (name, REVIEWER[name], meas[(0.2, 1, p)]["late1"], meas[(0.2, 1, p)]["late2"], meas[(0.25, 1, p)]["late1"], meas[(0.25, 1, p)]["late2"],
           meas[(0.2, 12, p)]["late1"], meas[(0.2, 12, p)]["late2"]))
e2a = ctrl_ok[0.2]
e2b = sum(1 for x in far_late.values() if x > 0.2) >= 2
e2c = all(abs(far_late[n] - REVIEWER[n]) < 0.1 for n in FAR)
say("    E2 %s   [control reproduces the existing output within 0.02 tick (k = 0.2): %s; late by more than 0.2 tick in at least two of three directions at d about 24: %s; the reviewer's three figures within 0.1 tick each (k = 0.2, the rise): %s]"
    % (verdict(e2a and e2b and e2c), verdict(e2a), verdict(e2b), verdict(e2c)))
say("       (k = 0.25 control: %s)" % ("reproduced" if ctrl_ok[0.25] else "NOT reproduced"))
say("    The level tick by tick at the three far points, one-tick rise, as a share of the final level of the first step (1.000 = arrived):")
for k in (0.2, 0.25):
    c = 2 * math.sqrt(k)
    k1 = 1 / (8 * math.pi * k)
    for name, p in FAR.items():
        d = math.sqrt(sum(x * x for x in p))
        t_a = int(d / c) - 4
        ts = [t for t in range(t_a, t_a + 16) if 0 <= t < len(res[(k, 1)][p])]
        say("        k = %.2f %-22s (expected halfway at tick %.2f; wiring allows tick %d) ticks %d-%d: %s"
            % (k, name, 0.5 + d / c, 2 + hops(p), ts[0], ts[-1], " ".join("%+.3f" % (res[(k, 1)][p][t] * d / k1) for t in ts)))
say("    Does the tick-to-tick flutter behind the front die away? Largest jump between two ticks, as a share of the first step's final level, in two")
say("    windows at the far points: A = 14 to 26 ticks after the rise's expected arrival, B = from 14 ticks after the change's expected arrival to the end:")
for k in (0.2, 0.25):
    c = 2 * math.sqrt(k)
    k1 = 1 / (8 * math.pi * k)
    for tau in (12, 1):
        cells = []
        for name, p in FAR.items():
            d = math.sqrt(sum(x * x for x in p))
            v = res[(k, tau)][p] * d / k1
            a0, b0 = int(d / c) + 14, int(T2 + d / c) + 14
            ja = float(np.max(np.abs(np.diff(v[a0:a0 + 13])))) if len(v) > a0 + 2 else float("nan")
            jb = float(np.max(np.abs(np.diff(v[b0:])))) if len(v) > b0 + 2 else float("nan")
            cells.append("%s A %.4f B %.4f" % (name[8:], ja, jb))
        say("        k = %.2f, rise %2d tick(s): %s" % (k, tau, ";  ".join(cells)))
say()
say("E3 (description). First tick at which |level| passes 1e-6 of the first step's final level at that point")
say("        the step is sent between ticks 0 and 1; 'wiring' = 2 + links to the point, the earliest tick at which the level there can differ from 0")
for k in (0.2, 0.25):
    c = 2 * math.sqrt(k)
    for name, ps in PTS.items():
        for p in ps:
            a, b = meas[(k, 12, p)], meas[(k, 1, p)]
            say("        k = %.2f %-22s d = %5.2f: d / (2 sqrt(k)) = %5.2f; wiring allows tick %2d; first detectable: one-tick rise tick %s (%+.2f against 0.5 + d/c), twelve-tick rise tick %s"
                % (k, name, a["d"], a["texp"], 2 + hops(p), b["first"], b["first"] - (0.5 + a["texp"]), a["first"]))
say()

# ================================================================ E4
say("E4. The edge of stability")
grid = np.linspace(-math.pi, math.pi, 49)
cg = np.cos(grid)
B = 12 - 4 * (cg[:, None, None] * cg[None, :, None] + cg[None, :, None] * cg[None, None, :] + cg[None, None, :] * cg[:, None, None])
bmax = float(B.max())
n_at = int(np.sum(B > 16 - 1e-9))
rq = np.random.default_rng(7).uniform(-math.pi, math.pi, (2000000, 3))
cr = np.cos(rq)
br = 12 - 4 * (cr[:, 0] * cr[:, 1] + cr[:, 1] * cr[:, 2] + cr[:, 2] * cr[:, 0])
line = [bracket((math.pi, 0.0, z)) for z in np.linspace(0, math.pi, 7)]
say("    bracket on a 49 x 49 x 49 grid of wave vectors: largest %.12f, reached at %d grid points; at q = (pi, 0, 0): %.12f; along q = (pi, 0, qz), qz = 0 .. pi: %s"
    % (bmax, n_at, bracket((math.pi, 0.0, 0.0)), " ".join("%.6f" % x for x in line)))
say("    2,000,000 random wave vectors: largest bracket %.6f (none above 16: %s). So steady needs 16 k <= 4: k <= 0.25." % (float(br.max()), "yes" if br.max() <= 16 + 1e-12 else "NO"))
e4a = abs(bmax - 16) < 1e-12 and br.max() <= 16 + 1e-12 and abs(bracket((math.pi, 0.0, 0.0)) - 16) < 1e-12


def mode(om, push, ticks, marks):
    ap, a, out = 0.0, 0.0, {}
    top = 0.0
    for t in range(ticks + 1):
        top = max(top, abs(a))
        if t in marks:
            out[t] = a
        ap, a = a, (2 - om) * a - ap + push(t)
    return out, top


MARKS = (100, 1000, 10000)
say("    the pattern q = (pi, 0, 0) alone: a(t+1) = (2 - 16 k) a(t) - a(t-1) + push; |a| at ticks 100, 1000, 10000:")
pushes = {"one push at tick 0": lambda t: 1.0 if t == 0 else 0.0, "a steady push of 1": lambda t: 1.0,
          "a push alternating +1, -1": lambda t: 1.0 if t % 2 == 0 else -1.0}
e4b = True
for k in (0.2, 0.25):
    for pname, push in pushes.items():
        out, top = mode(16 * k, push, 10000, MARKS)
        say("        k = %.2f, %-26s: %s   (largest over 10000 ticks: %.6g)" % (k, pname, "  ".join("%.6g" % abs(out[t]) for t in MARKS), top))
        if k == 0.25 and pname == "one push at tick 0":
            e4b = all(abs(abs(out[t]) - t) < 1e-9 for t in MARKS)
out, _ = mode(16 * 0.26, pushes["one push at tick 0"], 1000, (100, 1000))
say("        k = 0.26, one push at tick 0        : %.4g at tick 100, %.4g at tick 1000 (past the largest number the machine holds before tick 10000)" % (abs(out[100]), abs(out[1000])))
say("    wrapped box 16 a side, small random start at rest (size 1e-6, average removed), no source; size = root mean square level:")
BT = (0, 100, 200, 300, 400)
grow = {}
for k in (0.2, 0.25, 0.26):
    r0 = np.random.default_rng(11)
    f = 1e-6 * r0.standard_normal((16, 16, 16))
    f -= f.mean()
    fp = f.copy()
    size = {0: float(np.sqrt(np.mean(f * f)))}
    top = size[0]
    for t in range(1, 401):
        fn = 2 * f - fp + k * (nsum(f) - 12 * f)
        fp, f = f, fn
        s = float(np.sqrt(np.mean(f * f)))
        top = max(top, s)
        if t in BT:
            size[t] = s
    grow[k] = (size, top)
    say("        k = %.2f: size / start at ticks 100, 200, 300, 400 = %s; largest over 400 ticks %.4g; tick 400 / tick 200 = %.4g; factor per tick over the last 100 ticks = %.5f"
        % (k, "  ".join("%.4g" % (size[t] / size[0]) for t in BT[1:]), top / size[0], size[400] / size[200], (size[400] / size[300]) ** 0.01))
fac = (grow[0.26][0][400] / grow[0.26][0][300]) ** 0.01
fac_exact = 1.08 + math.sqrt(1.08 ** 2 - 1)
e4c = abs(fac - fac_exact) < 1e-3 and grow[0.26][0][400] / grow[0.26][0][0] > 1e6
e4d = grow[0.2][1] / grow[0.2][0][0] < 3
say("        pencil factor per tick at k = 0.26: %.5f" % fac_exact)
say("    E4 %s   [largest bracket is 16, at (pi, 0, 0): %s; one push at k = 0.25 grows exactly as t: %s; box at k = 0.26 grows by 1.4879 a tick: %s; box at k = 0.2 stays within 3 times its start: %s]"
    % (verdict(e4a and e4b and e4c and e4d), verdict(e4a), verdict(e4b), verdict(e4c), verdict(e4d)))
say("    in the full runs above, the level AT the source at ticks %d, %d, %d (one-tick rise): k = 0.20: %s;  k = 0.25: %s"
    % (T // 4, T // 2, T, "  ".join("%.4f" % res[(0.2, 1)][(0, 0, 0)][t] for t in (T // 4, T // 2, T)),
       "  ".join("%.4f" % res[(0.25, 1)][(0, 0, 0)][t] for t in (T // 4, T // 2, T))))
for k in (0.2, 0.25):
    s = res[(k, 1)][(0, 0, 0)]
    half = len(s) // 2
    say("        k = %.2f: largest tick-to-tick jump of the source's level, ticks %d-%d: %.4f; ticks %d-%d: %.4f"
        % (k, 10, half, float(np.max(np.abs(np.diff(s[10:half])))), half, len(s) - 1, float(np.max(np.abs(np.diff(s[half:]))))))
say()

# ================================================================ E5
say("E5. The box average in a wrapped box with a steady source")
LS, TS, KS = 16, (400 if SMOKE else 4000), 0.2
NS = LS ** 3 // 2                           # points of the source's own color (see the note at the end of the docstring)
o = LS // 2
sx, sy, sz = np.meshgrid(np.arange(LS), np.arange(LS), np.arange(LS), indexing="ij")
OWN = ((sx + sy + sz) % 2) == ((3 * o) % 2)
f = np.zeros((LS, LS, LS))
fp = np.zeros_like(f)
avg, exact, at_p = [], [0.0], []
P5 = (4, 4, 0)
other = 0.0
for t in range(TS + 1):
    avg.append(float(f[OWN].mean()))
    other = max(other, float(np.max(np.abs(f[~OWN]))))
    at_p.append(float(f[o + P5[0], o + P5[1], o + P5[2]]))
    fn = 2 * f - fp + KS * (nsum(f) - 12 * f)
    fn[o, o, o] += rate(t, 12)
    fp, f = f, fn
    exact.append(2 * exact[-1] - (exact[-2] if len(exact) > 1 else 0.0) + rate(t, 12) / NS)
avg, exact, at_p = np.array(avg), np.array(exact[:TS + 1]), np.array(at_p)
rel = float(np.max(np.abs(avg[50:] - exact[50:]) / exact[50:]))
ta, tb = TS // 4, TS
slope = math.log(avg[tb] / avg[ta]) / math.log(tb / ta)
sd = [(avg[t + 1] - 2 * avg[t] + avg[t - 1]) * NS for t in (TS // 4, TS // 2, TS - 1)]
say("    box %d, k = %.1f, the same source (rate 1, then 1.5 from tick 40), %d ticks; averages over the %d points of the source's color (the other color's largest level: %.1e):"
    % (LS, KS, TS, NS, other))
say("        box average at ticks %d, %d, %d: %.6g, %.6g, %.6g; the sum average(t+1) = 2 average(t) - average(t-1) + rate / points gives %.6g, %.6g, %.6g"
    % (TS // 4, TS // 2, TS, avg[TS // 4], avg[TS // 2], avg[TS], exact[TS // 4], exact[TS // 2], exact[TS]))
say("        largest difference from that sum, as a share of it (ticks 50 on): %.1e; second difference x points at ticks %d, %d, %d: %.6f, %.6f, %.6f (rate = 1.5)"
    % (rel, TS // 4, TS // 2, TS - 1, sd[0], sd[1], sd[2]))
say("        growth between ticks %d and %d goes as t to the power %.3f (t^2 with a start-up offset gives a little over 2)" % (ta, tb, slope))
win = slice(3 * TS // 4, TS + 1)
rem = at_p - avg
inf_level = 1.5 / (8 * math.pi * KS) / math.sqrt(sum(x * x for x in P5))
say("        level at (4,4,0), d = 5.66: raw %.4f, %.4f, %.4f at ticks %d, %d, %d (it rises with the average, without limit)"
    % (at_p[TS // 4], at_p[TS // 2], at_p[TS], TS // 4, TS // 2, TS))
say("        the same with the box average taken out, over the last quarter of the run: mean %.4f, lowest %.4f, highest %.4f (the open-space standing level there would be %.4f)"
    % (float(rem[win].mean()), float(rem[win].min()), float(rem[win].max()), inf_level))
e5 = rel < 1e-9 and all(abs(x - 1.5) < 1e-5 for x in sd) and avg[TS] > 3.9 * avg[TS // 2]
say("    E5 %s   [the box average follows the exact sum and grows as t^2 without limit]" % verdict(e5))
say("    what the existing script does about it: nothing is taken out; it reads before the wrap can matter.")
for k in (0.2, 0.25):
    kk = 1 / (8 * math.pi * k)
    say("        existing run, k = %.2f, twelve-tick rise: average over the source's color at tick %d = %.6f; the standing level read at d = 24 is %.6f. The average is not an offset under the read points:"
        % (k, T, 2 * means[(k, 12)], 1.5 * kk / 24))
say("        it is the 1/d level itself filling a ball that has not yet reached the box's wrap. Earliest tick at which a wrapped copy of the source could change a read point:")
img = min(2 + min(hops((p[0] - sx * L, p[1] - sy * L, p[2] - sz * L)) for sx in (-1, 0, 1) for sy in (-1, 0, 1) for sz in (-1, 0, 1) if (sx, sy, sz) != (0, 0, 0)) for p in ALLP)
say("        tick %d (box %d); the run ends at tick %d. The box-%d run above differs from the box-%d run by %.1e." % (img, L, T, L_BIG, L, box_diff))
say()
say("VERDICTS   E1 %s   E2 %s   E4 %s   E5 %s   (E3 is a description)" % (verdict(e1a and e1b), verdict(e2a and e2b and e2c), verdict(e4a and e4b and e4c and e4d), verdict(e5)))

if SMOKE:
    print("smoke run: nothing written")
else:
    OUT.parent.mkdir(exist_ok=True)
    if OUT.exists():
        sys.exit("refusing to overwrite %s" % OUT)
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("written:", OUT)
