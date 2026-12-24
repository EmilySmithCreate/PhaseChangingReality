"""A look (sandbox, rule 16), 23 December 2026: her hop rule under a ripple that only travels, against the
standing slope already run. The cheapest test of the corkscrew.

Her words (notebook, 23 December, after the outside review): "As a matter quark vibrates it moves toward where a
gravitational wave it interacts is coming from. Like a corkskrew going in and the head getting closer to the
bottle, you move the corkskrew head toward the bottle because that's easier than lifting the bottle up and
strewing into the corkskrew. They both pull on each other with the force of the corkskrew turning". Then:
"Makes sense proceed w test".

The hop rule is the chat's `gravity_looks_2026-12-22/hop.py` unchanged (Feynman's checkerboard): every tick the
mover steps one link, right-goers right and left-goers left, then turns back with an angle theta, "at a rate set
by mass x local clock". On 22 December the local clock was a STANDING slope, theta = theta0 (1 + g x), and the
mover fell toward the slow side at g (times theta0 / tan theta0, the rule's own lattice factor).

Here the local clock is a RIPPLE THAT ONLY TRAVELS: theta = theta0 (1 + eps * amp(x) * env(s) * cos(q s)), with
s = (speed * t) - (x - front) the distance behind the ripple's front. The source is on the LEFT (negative x); the
ripple travels to the RIGHT, at light's speed (one link a tick) unless said. "Toward the source" is negative x.
The ripple arrives with a smooth front (four wavelengths), so the mover starts at rest in still space.

Two readers. (1) The hop rule itself, on a line of N points (the thing tested). (2) Its ray limit (ours): a point
with place x and wave number p moving by the rule's own published relation cos E = cos(theta) cos(p),
dx/dt = dE/dp, dp/dt = -dE/dx, averaged over the starting packet's places and wave numbers. The round figures
come from a point whose mass depends on place and time (ours, worked by hand before the run): where the ripple
depends on x - t only, the point's E - p never changes, which gives a steady drift of eps^2 / 4 of light's speed
in the ripple's direction of travel and no acceleration; where the ripple's size changes slowly with place the
point behaves as a thing of mass theta0 * sqrt(1 + eps(x)^2 / 2), which gives an acceleration of
-(1/2) eps * d(eps)/dx: for a size falling as 1 / d from the source, eps^2 / (2 d), AWAY from the source.

KNOBS, fixed before the run: masses (turn per tick) 0.1, 0.2, 0.4 (hop.py's three); packet width 60 (hop.py's);
ripple wavelength 128 links; ripple sizes eps 0.05 and 0.1; front starts 400 links to the left; ramp 4
wavelengths; the finite train has 12 full wavelengths between its ramps; the falling ripple has its source 1000
links to the left (size eps at the mover's start, never more than 4 eps); standing slope g = 2e-5 (hop.py's).

EXPECTATIONS, written before computing:
  C0. Control: the standing slope alone gives hop.py's numbers again (ratio to -g of 0.993, 0.986, 0.946 for the
      three masses, each within 0.002), and with no slope and no ripple the mover does not move (< 0.001 links).
  E1. A ripple of even size that only travels (a long train): (a) the mover's net motion is AWAY from the source
      for every mass and both sizes; (b) there is no steady acceleration: the drift speed changes by less than
      10 % of itself across the measuring window; (c) the drift speed is eps^2 / 4 within 10 % for masses 0.1
      and 0.2, and within 10 % (mass 0.1) and 3 % (masses 0.2, 0.4) of the ray limit; (d) the drift at eps 0.1
      is 4 times the drift at eps 0.05, within 5 %.
  E2. A train of finite length: after it has gone past, the mover is at rest again (speed below 5 % of
      eps^2 / 4) and has been carried AWAY from the source, by the ray limit's distance within 10 % (mass 0.1)
      and 3 % (0.2, 0.4), and by (eps^2 / 4) * 15 wavelengths = 4.8 links within 10 % for masses 0.1 and 0.2.
  E3. A ripple whose size falls as 1 / d from its source: (a) the mover ACCELERATES AWAY from the source, for
      every mass; (b) at mass 0.2 the acceleration is eps^2 / (2 d) = 5.0e-6 within 25 %; (c) the distance moved
      by the end is the ray limit's within 10 % (mass 0.1) and 5 % (0.2, 0.4).
  E4. Standing slope and travelling ripple together (mass 0.2): the fall is the slope's own; the distance moved
      is the slope's alone plus the ripple's alone, within 2 % of the slope's.
  E5. The other hand (the start R = -L in place of R = L, the rule's other kind of mover): under the standing
      slope and under the ripple its mean place is the same as the first hand's at every reading, to rounding
      (below 1e-9 links). It falls the same way, and drifts the same way.
  Described, no expectation: D1 the same finite train at wavelengths 256, 128, 64, 32, 16, 8 (mass 0.2, eps
  0.1): the wavelength of 16 has the ripple beating at 0.39 a tick, against the mover's own to-and-fro at
  2 * 0.2 = 0.4, the nearest thing in this rule to "the corkscrew turning in step"; reported with the share of
  the mover left in its own kind afterwards. D2 the ripple at 0.8165 of light's speed (the face-diagonal
  candidate's speed with one tick a hop).

What this look can and cannot say: it is one mover on one line under a ripple of the local clock's rate. It can
kill "a passing ripple draws this mover toward its source" for this hop rule; it cannot crown anything. Her dark
photon* wave is not yet defined on the web; that a ripple of the clock's rate stands in for it is ours.

OUTCOME OF RUN 1 (written after it; output `out/ripple_only_travels_look_2026-12-23.txt`): C0 held. E1a, E1b, E1d
held; E1c FAILED on one part: the hop rule matches its ray limit to 1.000 at every mass, but the round figure
eps^2 / 4 is off by more than the 10 % allowed at mass 0.2 (0.89 of it; 0.97 at mass 0.1; 0.57 at mass 0.4).
E2 FAILED on the same part and held on the rest (at rest afterwards to 1e-9; ray limit to 1.000). E3a, E3b, E3c
held. E4 held. E5 held (difference exactly 0). D1: carried away at all six wavelengths, by the same 0.892 of the
round figure at each, the mover's share in its own kind unchanged; no sign of anything special where the ripple
beats in step with the mover's own to-and-fro. D2: at 0.8165 of light's speed, carried away 17.3 links against
4.28. Toward the source in 0 of 19 ripple runs.

WHY THE ROUND FIGURE MISSED, AND A SECOND RUN (mode `heavy`, written after run 1 and before run 2). The round
figure was for a point in smooth space. Worked again by hand with the rule's own relation
(cos E = cos(theta) cos(p), E - p unchanging): the drift is (eps^2 / 4) * F with
F = (theta0 / tan(theta0))^2 - 2 theta0^2, which is 0.973, 0.893, 0.575 at the three masses (measured 0.972,
0.892, 0.571). F is ZERO at tan(theta0) = 1 / sqrt(2), theta0 = 0.6155, and NEGATIVE above it: a mover that
turns back by more than 0.6155 of a radian a tick should be carried TOWARD the source.
  H1. The finite train (eps 0.1, wavelength 128) at masses 0.5, 0.6155, 0.7, 0.9: carried
      (eps^2 / 4) * F * 15 wavelengths = +1.62, 0.00, -1.39, -5.33 links; each within 3 % (the second within
      0.05 links of zero); at rest afterwards. So AWAY at 0.5 and TOWARD the source at 0.7 and 0.9.
  H2. Control at each of those masses: under the standing slope the mover still falls toward the slow side, at
      theta0 / tan(theta0) of g (0.915, 0.870, 0.831, 0.714), within 0.005.
  Described: the falling ripple (source 1000 links behind) at mass 0.9, the sign of the acceleration.

OUTCOME OF RUN 2 (written after it; output `out/ripple_only_travels_look_2026-12-23_heavy.txt`): H1 held (carried
+1.60, -0.03, -1.41, -5.32 links at masses 0.5, 0.6155, 0.7, 0.9; at rest afterwards). H2 held (falls toward the
slow side at 0.917, 0.870, 0.831, 0.714 of g). Described: at mass 0.9 the falling ripple still ACCELERATES the
mover AWAY from the source (+2.5e-6), although the even ripple carries that mover toward it.
"""
import sys
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite_e import hermegauss

HERE = Path(__file__).parent
BASE = HERE / "out" / "ripple_only_travels_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def make_field(theta0, g=0.0, eps=0.0, lam=128.0, speed=1.0, front=-400.0, ramp_l=4, plateau_l=None, D=None):
    """theta(x, t). plateau_l None: a long train (never ends). D: distance to the source behind (size as 1/d)."""
    q = 2 * np.pi / lam
    ramp = ramp_l * lam
    plateau = None if plateau_l is None else plateau_l * lam

    def field(x, t):
        th = 1.0 + g * x
        if eps:
            s = speed * t - (x - front)
            e = np.sin(0.5 * np.pi * np.clip(s / ramp, 0.0, 1.0)) ** 2
            if plateau is not None:
                e = e * np.cos(0.5 * np.pi * np.clip((s - ramp - plateau) / ramp, 0.0, 1.0)) ** 2
            a = eps if D is None else eps * D / np.maximum(x + D, D / 4)
            th = th + a * e * np.cos(q * s)
        return theta0 * th

    return field


def walk(theta0, T, N, field, hand=1, sig=60.0, every=20):
    """hop.py's rule: step one link, then turn with the angle the field gives at that place and time."""
    x = (np.arange(N) - N // 2).astype(float)
    env = np.exp(-x ** 2 / (4 * sig ** 2))
    env /= np.sqrt((env ** 2).sum() * 2)
    R = env.astype(complex)
    L = hand * env.astype(complex)
    ts, xm = [], []
    for t in range(T):
        R = np.roll(R, 1)
        L = np.roll(L, -1)
        th = field(x, t + 1.0)
        c, s = np.cos(th), np.sin(th)
        R, L = c * R - 1j * s * L, -1j * s * R + c * L
        if (t + 1) % every == 0:
            p = np.abs(R) ** 2 + np.abs(L) ** 2
            ts.append(t + 1)
            xm.append((p * x).sum() / p.sum())
    return np.array(ts, float), np.array(xm), (R, L)


def own_kind_share(R, L, theta0):
    """Share of the mover in the rule's forward-beating states at turn theta0 (uniform space)."""
    N = len(R)
    k = 2 * np.pi * np.fft.fftfreq(N)
    r, l = np.fft.fft(R), np.fft.fft(L)
    c, s = np.cos(theta0), np.sin(theta0)
    E = np.arccos(c * np.cos(k))
    sr, sl = np.exp(-1j * k) * r, np.exp(1j * k) * l          # the step
    ur, ul = c * sr - 1j * s * sl, -1j * s * sr + c * sl      # then the turn
    den = -2j * np.sin(E)
    pr, pl = (ur - np.exp(1j * E) * r) / den, (ul - np.exp(1j * E) * l) / den
    return float((np.abs(pr) ** 2 + np.abs(pl) ** 2).sum() / (np.abs(r) ** 2 + np.abs(l) ** 2).sum())


def ray(theta0, T, field, sig=60.0, dt=0.5, every=20, nx=15, npm=9):
    """The rule's ray limit: points moving by cos E = cos(theta) cos(p), averaged over the starting packet."""
    xn, wx = hermegauss(nx)
    pn, wp = hermegauss(npm)
    X, P = np.meshgrid(sig * xn, pn / (2 * sig), indexing="ij")
    W = np.outer(wx, wp)
    W = (W / W.sum()).ravel()
    x, p = X.ravel().copy(), P.ravel().copy()
    h = 1e-3

    def d(x, p, t):
        th = field(x, t)
        dth = (field(x + h, t) - field(x - h, t)) / (2 * h)
        E = np.arccos(np.cos(th) * np.cos(p))
        sE = np.sin(E)
        return np.cos(th) * np.sin(p) / sE, -np.sin(th) * np.cos(p) / sE * dth

    ts, xm = [], []
    n = int(round(T / dt))
    per = int(round(every / dt))
    for i in range(n):
        t = i * dt
        k1x, k1p = d(x, p, t)
        k2x, k2p = d(x + 0.5 * dt * k1x, p + 0.5 * dt * k1p, t + 0.5 * dt)
        k3x, k3p = d(x + 0.5 * dt * k2x, p + 0.5 * dt * k2p, t + 0.5 * dt)
        k4x, k4p = d(x + dt * k3x, p + dt * k3p, t + dt)
        x = x + dt / 6 * (k1x + 2 * k2x + 2 * k3x + k4x)
        p = p + dt / 6 * (k1p + 2 * k2p + 2 * k3p + k4p)
        if (i + 1) % per == 0:
            ts.append((i + 1) * dt)
            xm.append((W * x).sum())
    return np.array(ts), np.array(xm)


def speed_in(ts, xm, t0, t1):
    m = (ts >= t0) & (ts <= t1)
    return np.polyfit(ts[m], xm[m], 1)[0]


def accel_in(ts, xm, t0, t1):
    m = (ts >= t0) & (ts <= t1)
    return 2 * np.polyfit(ts[m] - t0, xm[m], 2)[0]


def main():
    start = time.time()
    masses = (0.1, 0.2, 0.4)
    g = 2e-5
    lam = 128.0
    say("A look, 23 December 2026: the hop rule under a ripple that only travels (source on the left; toward the")
    say("source is negative, away from it positive; lengths in links, times in ticks, light's speed 1)")
    say()

    # ---- C0
    say("C0. Control: the standing slope alone, as hop.py ran it (g = %.0e, 1600 ticks)" % g)
    want = {0.1: 0.993, 0.2: 0.986, 0.4: 0.946}
    ok0 = True
    slope_1600 = {}
    for th in masses:
        ts, xm, _ = walk(th, 1600, 6000, make_field(th, g=g), every=100)
        a = 2 * np.polyfit(ts, xm, 2)[0]
        slope_1600[th] = (ts, xm)
        say("    mass %.1f: moved %.2f links, acceleration %.3e, ratio to -g %.3f (hop.py: %.3f; theta/tan(theta) = %.3f)"
            % (th, xm[-1], a, a / -g, want[th], th / np.tan(th)))
        ok0 &= abs(a / -g - want[th]) < 0.002
    ts, xm, _ = walk(0.2, 1600, 6000, make_field(0.2), every=100)
    say("    no slope, no ripple: moved %.6f links" % xm[-1])
    ok0 &= abs(xm[-1]) < 1e-3
    say("C0 %s" % ("HELD" if ok0 else "FAILED"))
    say()

    # ---- E1
    say("E1. A ripple of even size that only travels (long train, wavelength 128, 3600 ticks; drift read over")
    say("    ticks 2000 to 3600, and over each half of that)")
    T1, N1 = 3600, 12000
    e1 = {}
    ok1a = ok1b = ok1c = True
    for th in masses:
        for eps in (0.05, 0.1):
            f = make_field(th, eps=eps, lam=lam)
            ts, xm, _ = walk(th, T1, N1, f)
            tr, xr = ray(th, T1, f)
            v = speed_in(ts, xm, 2000, 3600)
            va, vb = speed_in(ts, xm, 2000, 2800), speed_in(ts, xm, 2800, 3600)
            vr = speed_in(tr, xr, 2000, 3600)
            e1[(th, eps)] = (ts, xm, v)
            say("    mass %.1f, eps %.2f: moved %+.3f links; drift %+.4e (first half %+.4e, second %+.4e); "
                "eps^2/4 = %.4e (ratio %.3f); ray limit %+.4e (ratio %.3f)"
                % (th, eps, xm[-1], v, va, vb, eps ** 2 / 4, v / (eps ** 2 / 4), vr, v / vr))
            ok1a &= (xm[-1] > 0) and (v > 0)
            ok1b &= abs(vb - va) < 0.10 * abs(v)
            if th in (0.1, 0.2):
                ok1c &= abs(v / (eps ** 2 / 4) - 1) < 0.10
            ok1c &= abs(v / vr - 1) < (0.10 if th == 0.1 else 0.03)
    ok1d = True
    for th in masses:
        r = e1[(th, 0.1)][2] / e1[(th, 0.05)][2]
        say("    mass %.1f: drift at eps 0.1 over drift at eps 0.05 = %.3f (4 if it goes as eps squared)" % (th, r))
        ok1d &= abs(r / 4 - 1) < 0.05
    q = 2 * np.pi / lam
    say("    for scale: a standing slope as steep as this ripple's steepest (eps q = %.2e at eps 0.1) would give an"
        % (0.1 * q))
    say("    acceleration of %.2e, a speed of %.2f of light after 100 ticks; the ripple gives a steady %.4f of light"
        % (0.1 * q, 0.1 * q * 100, e1[(0.2, 0.1)][2]))
    say("E1a (away from the source) %s" % ("HELD" if ok1a else "FAILED"))
    say("E1b (no steady acceleration) %s" % ("HELD" if ok1b else "FAILED"))
    say("E1c (size) %s" % ("HELD" if ok1c else "FAILED"))
    say("E1d (goes as eps squared) %s" % ("HELD" if ok1d else "FAILED"))
    say()

    # ---- E2
    say("E2. A finite train (4 + 12 + 4 wavelengths of 128, eps 0.1; 5000 ticks; speed read over ticks 4400 to 5000)")
    T2, N2 = 5000, 16000
    ok2 = True
    for th in masses:
        f = make_field(th, eps=0.1, lam=lam, plateau_l=12)
        ts, xm, _ = walk(th, T2, N2, f)
        tr, xr = ray(th, T2, f)
        vend = speed_in(ts, xm, 4400, 5000)
        hand = 0.1 ** 2 / 4 * 15 * lam
        say("    mass %.1f: carried %+.3f links; ray limit %+.3f (ratio %.3f); (eps^2/4) * 15 wavelengths = %.3f "
            "(ratio %.3f); speed afterwards %+.2e (%.1f %% of eps^2/4)"
            % (th, xm[-1], xr[-1], xm[-1] / xr[-1], hand, xm[-1] / hand, vend, 100 * abs(vend) / (0.1 ** 2 / 4)))
        ok2 &= xm[-1] > 0
        ok2 &= abs(vend) < 0.05 * 0.1 ** 2 / 4
        ok2 &= abs(xm[-1] / xr[-1] - 1) < (0.10 if th == 0.1 else 0.03)
        if th in (0.1, 0.2):
            ok2 &= abs(xm[-1] / hand - 1) < 0.10
    say("E2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- E3
    say("E3. A ripple whose size falls as 1/d from a source 1000 links behind (eps 0.1 at the start; long train;")
    say("    3600 ticks; acceleration read over ticks 2000 to 3600)")
    ok3a = ok3b = ok3c = True
    for th in masses:
        f = make_field(th, eps=0.1, lam=lam, D=1000.0)
        ts, xm, _ = walk(th, T1, N1, f)
        tr, xr = ray(th, T1, f)
        a = accel_in(ts, xm, 2000, 3600)
        ar = accel_in(tr, xr, 2000, 3600)
        a_even = accel_in(*e1[(th, 0.1)][:2], 2000, 3600)
        hand = 0.1 ** 2 / (2 * 1000.0)
        say("    mass %.1f: moved %+.3f links (ray limit %+.3f, ratio %.3f; even-sized ripple moved %+.3f); "
            "acceleration %+.3e (ray limit %+.3e; eps^2/(2d) = %.3e, ratio %.3f; even-sized ripple %+.1e)"
            % (th, xm[-1], xr[-1], xm[-1] / xr[-1], e1[(th, 0.1)][1][-1], a, ar, hand, a / hand, a_even))
        ok3a &= (a > 0) and (xm[-1] > e1[(th, 0.1)][1][-1])
        if th == 0.2:
            ok3b &= abs(a / hand - 1) < 0.25
        ok3c &= abs(xm[-1] / xr[-1] - 1) < (0.10 if th == 0.1 else 0.05)
    say("E3a (accelerates away from the source) %s" % ("HELD" if ok3a else "FAILED"))
    say("E3b (size at mass 0.2) %s" % ("HELD" if ok3b else "FAILED"))
    say("E3c (matches the ray limit) %s" % ("HELD" if ok3c else "FAILED"))
    say()

    # ---- E4
    say("E4. Standing slope and travelling ripple together (mass 0.2, g = %.0e, eps 0.1, 3600 ticks)" % g)
    th = 0.2
    ts_s, xm_s, _ = walk(th, T1, N1, make_field(th, g=g))
    ts_b, xm_b, _ = walk(th, T1, N1, make_field(th, g=g, eps=0.1, lam=lam))
    xm_r = e1[(th, 0.1)][1]
    left = xm_b[-1] - xm_s[-1] - xm_r[-1]
    a_s, a_b = 2 * np.polyfit(ts_s, xm_s, 2)[0], 2 * np.polyfit(ts_b, xm_b, 2)[0]
    say("    slope alone moved %+.3f; ripple alone %+.3f; both together %+.3f; together minus the two apart %+.4f "
        "(%.3f %% of the slope's)" % (xm_s[-1], xm_r[-1], xm_b[-1], left, 100 * abs(left / xm_s[-1])))
    say("    acceleration: slope alone %.4e, both together %.4e (ratio %.4f)" % (a_s, a_b, a_b / a_s))
    ok4 = abs(left / xm_s[-1]) < 0.02
    say("E4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- E5
    say("E5. The other hand (start R = -L), mass 0.2")
    ts, xo, _ = walk(th, 1600, 6000, make_field(th, g=g), hand=-1, every=100)
    d_slope = np.abs(xo - slope_1600[th][1]).max()
    ts, xo2, _ = walk(th, T1, N1, make_field(th, eps=0.1, lam=lam), hand=-1)
    d_rip = np.abs(xo2 - e1[(th, 0.1)][1]).max()
    say("    standing slope: other hand moved %+.4f links (first hand %+.4f); largest difference at any reading %.1e"
        % (xo[-1], slope_1600[th][1][-1], d_slope))
    say("    travelling ripple: other hand moved %+.4f links (first hand %+.4f); largest difference %.1e"
        % (xo2[-1], e1[(th, 0.1)][1][-1], d_rip))
    ok5 = d_slope < 1e-9 and d_rip < 1e-9
    say("E5 %s" % ("HELD" if ok5 else "FAILED"))
    say()

    # ---- D1
    say("D1 (described). The finite train at other wavelengths (mass 0.2, eps 0.1; 4 + 12 + 4 wavelengths)")
    th = 0.2
    toward = 0
    for lm in (256.0, 128.0, 64.0, 32.0, 16.0, 8.0):
        Td = int(400 + 20 * lm + 1500)
        Nd = 2 * (Td + 1000)
        f = make_field(th, eps=0.1, lam=lm, plateau_l=12)
        ts, xm, (R, L) = walk(th, Td, Nd, f)
        vend = speed_in(ts, xm, Td - 500, Td)
        hand = 0.1 ** 2 / 4 * 15 * lm
        share = own_kind_share(R, L, th)
        say("    wavelength %3d (ripple beat %.3f a tick; mover's own to-and-fro 0.400): carried %+.4f links "
            "((eps^2/4) * 15 wavelengths = %.3f, ratio %.3f); speed afterwards %+.2e; share left in its own kind %.5f"
            % (lm, 2 * np.pi / lm, xm[-1], hand, xm[-1] / hand, vend, share))
        toward += xm[-1] < 0
    x0 = (np.arange(6000) - 3000).astype(float)
    env = np.exp(-x0 ** 2 / (4 * 60.0 ** 2)).astype(complex)
    say("    (share in its own kind at the start: %.5f)" % own_kind_share(env, env, th))
    say("    carried toward the source in %d of 6 wavelengths" % toward)
    say()

    # ---- D2
    say("D2 (described). The ripple at 0.8165 of light's speed (mass 0.2, eps 0.1, wavelength 128, finite train)")
    w = np.sqrt(2.0 / 3.0)
    Td = 6000
    f = make_field(th, eps=0.1, lam=lam, plateau_l=12, speed=w)
    ts, xm, (R, L) = walk(th, Td, 16000, f)
    tr, xr = ray(th, Td, f)
    vend = speed_in(ts, xm, Td - 500, Td)
    say("    carried %+.4f links (ray limit %+.4f); speed afterwards %+.2e; share left in its own kind %.5f"
        % (xm[-1], xr[-1], vend, own_kind_share(R, L, th)))
    say()
    say("wall time %.0f s" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    n = 2
    while out.exists():                       # results are append-only: never overwrite an output
        out = Path(str(BASE) + "_run%d.txt" % n)
        n += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def heavy():
    start = time.time()
    g, lam, eps = 2e-5, 128.0, 0.1
    say("A look, 23 December 2026, second run: the ripple that only travels, on heavy movers (source on the left;")
    say("toward the source is negative; lengths in links, times in ticks)")
    say()
    say("H2. Control: the standing slope alone (g = %.0e, 1600 ticks)" % g)
    okh2 = True
    for th in (0.5, 0.6155, 0.7, 0.9):
        ts, xm, _ = walk(th, 1600, 6000, make_field(th, g=g), every=100)
        a = 2 * np.polyfit(ts, xm, 2)[0]
        say("    mass %.4f: moved %+.2f links; ratio to -g %.4f; theta/tan(theta) = %.4f"
            % (th, xm[-1], a / -g, th / np.tan(th)))
        okh2 &= (xm[-1] < 0) and abs(a / -g - th / np.tan(th)) < 0.005
    say("H2 %s" % ("HELD" if okh2 else "FAILED"))
    say()
    say("H1. The finite train (4 + 12 + 4 wavelengths of 128, eps 0.1; 5000 ticks)")
    okh1 = True
    for th in (0.5, 0.6155, 0.7, 0.9):
        f = make_field(th, eps=eps, lam=lam, plateau_l=12)
        ts, xm, (R, L) = walk(th, 5000, 16000, f)
        tr, xr = ray(th, 5000, f)
        F = (th / np.tan(th)) ** 2 - 2 * th ** 2
        hand = eps ** 2 / 4 * F * 15 * lam
        vend = speed_in(ts, xm, 4400, 5000)
        say("    mass %.4f: carried %+.4f links; by hand %+.4f (F = %+.4f); ray limit %+.4f; speed afterwards %+.1e; "
            "share left in its own kind %.5f" % (th, xm[-1], hand, F, xr[-1], vend, own_kind_share(R, L, th)))
        if abs(hand) < 0.05:
            okh1 &= abs(xm[-1]) < 0.05
        else:
            okh1 &= abs(xm[-1] / hand - 1) < 0.03
        okh1 &= abs(vend) < 0.05 * eps ** 2 / 4
    say("H1 %s" % ("HELD" if okh1 else "FAILED"))
    say()
    say("Described: the ripple whose size falls as 1/d (source 1000 links behind), mass 0.9, 3600 ticks")
    th = 0.9
    f = make_field(th, eps=eps, lam=lam, D=1000.0)
    ts, xm, _ = walk(th, 3600, 12000, f)
    tr, xr = ray(th, 3600, f)
    say("    moved %+.3f links (ray limit %+.3f); acceleration over ticks 2000 to 3600 %+.3e (ray limit %+.3e)"
        % (xm[-1], xr[-1], accel_in(ts, xm, 2000, 3600), accel_in(tr, xr, 2000, 3600)))
    say()
    say("wall time %.0f s" % (time.time() - start))
    out = Path(str(BASE) + "_heavy.txt")
    n = 2
    while out.exists():
        out = Path(str(BASE) + "_heavy_run%d.txt" % n)
        n += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    sys.exit(heavy() if sys.argv[1:] == ["heavy"] else main())
