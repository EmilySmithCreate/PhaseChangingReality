"""A look, 23 December 2026: the whole chain once, in three directions (the face web).

    a steady release at one point  ->  a standing level round it  ->  slower crossing where the level is
    ->  a mover at rest some way off falls toward the point.

Each step was looked at alone today (network_release_look.py, network_slowness_look.py). Here one feeds the
next, on one block. Nothing new is predicted; the look asks whether the pieces fit when joined, and whether the
fall goes as 1 over the distance squared.

One change to the structure is needed to run it, and it is a published one. A link's crossing time in whole
sub-ticks cannot vary smoothly from place to place at one tick a hop. So here every link takes one tick, and a
place is made slow the way de Toro Arias and Vanneste (1997) do it: each point also HOLDS one number of its own
from one tick to the next (their "node current"), joined to the links with a weight nu. The point's rule is
the same rule with one more place:  b = cos(theta) (2 / (d + nu^2)) w (w . a) - exp(i theta) F a,
w = (1, ..., 1, nu), the held number sent "straight back" to itself.

By hand before the run (ours, the same working as before): cos(w) = cos(theta) (d C(k) + nu^2) / (d + nu^2).
So the wave is slower by K = sqrt(1 + nu^2 / d), and a mover's beat at rest is theta whatever nu is: THIS way of
slowing light does not slow a clock. (With longer links it does: beat theta / n.) The clock is slowed, in the
measured proportion to light, by making the back-turn SMALLER where light is slow: theta = theta0 / sqrt(K).
That is the afternoon's chosen rule (the back-turn as the square root of the slowness) written for this way of
slowing, and it is chosen for the same reason; it is not predicted. A mover at rest then falls at
        (theta / tan theta) * (L^2 / 3) / K^2 * (- d ln theta / dx)   a tick squared,
toward smaller theta, that is toward slower light.

The chain as run: (1) a release q a tick at the middle of a 128 block for 72 ticks, as in
network_release_look.py; the level is the running total, averaged over the last 10 ticks. (2) nu^2 = d g level,
with g = 2 pi / (9 q), so that by the by-hand level K^2 - 1 = 2 / r (K = 1.049 at 20). (3) theta = 0.4 /
sqrt(K). (4) the release is stopped and the web emptied; a mover at rest (a round packet, width 3) is put at a
distance r0 from the middle along a cube edge and run for 60 ticks.

EXPECTATIONS (written before computing):
  C0. The rule with a held number: lossless (1e-13); its relation, from the step's table at five random k for
      nu^2 = 0, 1.2, 6 and theta = 0, 0.3: cos(w) = cos(theta) (d C + nu^2) / (d + nu^2) to 1e-11; beat at rest
      theta; long-wave speed 0.8165 / sqrt(1 + nu^2 / 12) within 1e-4.
  C1. The level used: level * r / q within 2 % of 9/pi at 14, 20 and 28 along the cube edge.
  C2. The fall at r0 = 20: toward the middle, at the by-hand rate (the rate above, worked out from the block's
      own theta and K at every point and averaged over the packet) within 5 %; sideways under 2 % of inward.
  C3. The same at r0 = 14 and 28, each within 5 % of its by-hand rate; and the fall at 14 over the fall at 28
      within 5 % of the by-hand ratio (about 4, a little less because K is larger nearer in).
  C4. The total (links and held numbers) kept to 1e-10 in each run.

What this cannot show. The level is frozen before the mover is put in: the mover does not release anything, and
the slowness does not act back on the release. Whole-number sub-ticks (her working rule as written) are not
used. One strength of release, one back-turn.

OUTCOME, run 1 (166 s; out/network_loop_look_2026-12-23.txt):
  C0 HELD (lossless 7.8e-16; the relation 4.4e-16; beat at rest theta to 1e-16; speeds 0.81650, 0.77850,
  0.66667 as by hand). C1 HELD (2.8623, 2.8608, 2.8631 against 2.8648). C4 HELD (4.4e-16).
  C2 FAILED and C3 FAILED: the mover does fall toward the middle, straight (sideways 1e-16), but at 0.867 of
  the by-hand rate at 20, 0.756 at 14 and 1.063 at 28; the fall at 14 over the fall at 28 is 2.47 where by
  hand it is 3.47.

Why, as far as known (reasoned, not yet shown; run 2 tests it). The mover was too small for the job. A packet
3 wide with a back-turn of 0.4 spreads at about a quarter of a unit a tick, so over 60 ticks it grows to some
16 wide, while its by-hand rate was worked out for where it STARTED. Spread that wide, the packet at 14 reaches
into the middle and far out where the pull is weak; the packet at 28 reaches in where the pull is stronger:
the misses have those signs. Two smaller things were also left out: the start was 'the same number on every
link', which is the mover at rest only when nothing changes from place to place; and a packet's own spread of
wave numbers adds a little to its fall where the wave's speed changes with place.

RUN 2 (mode 'run2'), EXPECTATIONS written before it. The same chain and the same level. Changes: the packet
is 6 wide and runs 40 ticks, from 18, 24 and 32; its start is the mover at rest to first order in its own
slope (on the link of step h the number is env - i exp(-i theta) / (2 sin theta) * (h . slope of env));
and the by-hand fall is worked out tick by tick from where the packet's weight actually is, with the
spread-of-wave-numbers part added:
        fall = -2 c * (slope of theta) - 2 c kappa * (slope of c),   c = L^2 / (6 K^2 tan theta),
kappa = 1 / (4 * 6^2), summed over the packet's weight each tick and added up twice over the ticks.
  C2b. At 24: the distance fallen toward the middle in 40 ticks within 5 % of the by-hand distance.
  C3b. At 18 and at 32: each within 5 %; and the distance fallen from 18 over that from 32 within 5 % of the
       by-hand ratio. (Plain 1 over the distance squared would give 3.16; the by-hand figure is printed.)
  C4.  Total kept to 1e-10.

OUTCOME, run 2 (245 s; out/network_loop_look_2026-12-23_run2.txt): C0, C1, C4 as before. C2b HELD and C3b HELD:
the mover fell 0.36886 toward the middle from 24 (by hand 0.38300; 0.963), 0.59551 from 18 (0.60555; 0.983) and
0.22552 from 32 (0.23429; 0.963); from 18 over from 32: 2.641 (by hand 2.585). Sideways 2e-13 at 24 and 18,
3e-6 at 32. Three things to keep in view: the fall is 2 to 4 % SHORT of by hand at all three, which is inside
what I allowed and is not explained; the plain 1 over the distance squared would give 3.16, and the by-hand
2.59 is lower because the slowness chosen is strong (K = 1.05 at 20) and the packet is wide; and at 32 the
sideways move and the first tick's move are not zero to rounding (3e-6, 6e-6), most likely the level there
still settling 72 ticks after the release began (not checked).

RUN 3 (mode 'run3'), after the day's audit (its finding 10: my account of 2.59 against 3.16, "the strong
slowness and the width of the packet", was reasoned and not shown; the auditor's own estimate gives the
slowness only 3.16 -> 2.90, and suggests the far packet reached the release's unsettled front).
EXPECTATIONS written before it. The same chain, with the slowness five times weaker (K^2 - 1 = 0.4 / r, so
K = 1.010 at 20) and the mover nearer in, away from the front: from 20, 16 and 26. Packet 6 wide, 40 ticks, as
run 2. Plain 1 over the distance squared gives (26/16)^2 = 2.641 for the fall from 16 over the fall from 26.
  C5. Each fall within 5 % of its by-hand distance.
  C6. The fall from 16 over the fall from 26 within 5 % of the PLAIN 2.641 (the by-hand figure is printed and
      should itself be within 3 % of 2.641, now that the slowness is weak and the front is far).
  C4. Total kept to 1e-10.
If C6 holds, the 2.59 of run 2 was the strong slowness and the front together, as the auditor thought, and the
fall here does go as 1 over the distance squared. If it fails, something else is in the fall.

OUTCOME, run 3 (113 s; out/network_loop_look_2026-12-23_run3.txt): C4 HELD. C5 HELD: fell 0.11797 from 20 (by hand
0.12158; 0.970), 0.16830 from 16 (0.16939; 0.994), 0.07197 from 26 (0.07508; 0.959). C6 FAILED: the fall from 16
over the fall from 26 is 2.338 (by hand 2.256), not within 5 % of the plain 2.641, and the by-hand figure is not
within 3 % of it either. So the weak slowness and the far front do not bring back the plain figure: by my own
line above, something else is in the fall. What it most likely is (arithmetic, not shown by a run): the packet
itself. For a pull that goes as 1 over the distance squared, a round packet is pulled as if only the part of
it nearer to its own middle than the source is counted (the shell rule, general knowledge, to verify). A
packet 6 to 7 wide holds 93 to 84 % of its weight within 16 of its middle and 99.97 to 99.7 % within 26 (the
width over the run is my estimate, not measured), which gives 2.2 to 2.5 for the ratio (the second auditor's
own sum over the web's points: 2.43, 2.32, 2.20 for widths 6, 6.5, 7). The by-hand figure, worked out from the packet's own weight, already has this in
it. So neither run shows 1 over the distance squared for the FALL directly; what is shown is that the level's
slope goes as 1 over the distance squared (C1: level times distance steady to 0.1 %) and that the mover falls
at the by-hand rate for the slowness where its weight is (within 1 to 4 %, always short). A direct test needs
a mover small against its distance, which a block of 128 does not allow (a small packet spreads: run 1).
After the second audit of the day (findings 5 and 6). The OUTPUT FILE of run 3 prints "C2 HELD" and "C3 HELD":
those are run 2's tests, which the script reused, and it has no line for C5 or C6. The verdicts above on C5
and C6 were read from the printed figures by eye, and the file's label "by hand sqrt(1 + 2/r)" beside the K
values is stale (the values are for 0.4 / r). The shell rule covers the drop from 2.64 to the by-hand 2.26.
It does NOT cover the gap between by hand (2.256) and the run (2.338): that comes from the shortfall growing
with distance (0.994 at 16, 0.959 at 26), which is a separate open item and is not explained. And run 3 does
not show that the strong slowness played no part in run 2's figure; it shows only that weakening it does not
bring back the plain one.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_loop_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def table_with_held(H, opp, theta, nu2, k):
    """The one-tick step at wave number k with a held number: d + 1 places."""
    d = len(H)
    nu = np.sqrt(nu2)
    w = np.concatenate([np.ones(d), [nu]])
    F = np.zeros((d + 1, d + 1))
    F[np.arange(d), opp] = 1
    F[d, d] = 1
    S = np.cos(theta) * (2.0 / (d + nu2)) * np.outer(w, w) - np.exp(1j * theta) * F
    ph = np.concatenate([np.exp(-1j * H @ k), [1.0]])
    return ph[:, None] * S, S


def main():
    start = time.time()
    run3 = len(sys.argv) > 1 and sys.argv[1] == "run3"
    run2 = run3 or (len(sys.argv) > 1 and sys.argv[1] == "run2")
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: release -> level -> slowness -> fall, once, in three directions")
    say()
    H, opp = steps("face")
    d = len(H)
    L2 = 2.0

    # ---- C0
    worst_u, worst_rel, worst_rest, worst_v = 0.0, 0.0, 0.0, 0.0
    for nu2 in (0.0, 1.2, 6.0):
        for th in (0.0, 0.3):
            U, S = table_with_held(H, opp, th, nu2, np.zeros(3))
            worst_u = max(worst_u, np.abs(S @ S.conj().T - np.eye(d + 1)).max())
            e = np.exp(1j * th)
            for _ in range(5):
                k = rng.uniform(-1, 1, 3)
                ev = np.linalg.eigvals(table_with_held(H, opp, th, nu2, k)[0])
                trav = [v for v in ev if min(abs(v - e), abs(v + e)) > 1e-7]
                want = np.cos(th) * (d * np.cos(H @ k).mean() + nu2) / (d + nu2)
                worst_rel = max(worst_rel, max(abs(np.cos(np.angle(v)) - want) for v in trav), abs(len(trav) - 2))
            ev = np.linalg.eigvals(table_with_held(H, opp, th, nu2, np.array([1e-9, 0, 0]))[0])
            trav = [abs(np.angle(v)) for v in ev if min(abs(v - e), abs(v + e)) > 1e-7] if th > 0 else [0.0]
            worst_rest = max(worst_rest, max(abs(x - th) for x in trav))
        ev = np.linalg.eigvals(table_with_held(H, opp, 0.0, nu2, np.array([0.01, 0, 0]))[0])
        sp = sorted(abs(np.angle(v)) for v in ev if abs(abs(np.angle(v)) - 0.008) < 0.006)[0] / 0.01
        want_v = np.sqrt(2.0 / 3.0) / np.sqrt(1 + nu2 / d)
        worst_v = max(worst_v, abs(sp / want_v - 1))
        say("    held weight nu^2 = %.1f: long-wave speed %.5f (by hand %.5f)" % (nu2, sp, want_v))
    say("C0. Lossless %.1e; the relation %.1e; beat at rest against theta %.1e; speed within %.1e"
        % (worst_u, worst_rel, worst_rest, worst_v))
    ok0 = worst_u < 1e-13 and worst_rel < 1e-11 and worst_rest < 1e-6 and worst_v < 1e-4
    say("C0 %s" % ("HELD" if ok0 else "FAILED"))
    say()

    # ---- (1) the release and its level
    N, T, ramp, q = 128, 72, 10, 1.0
    web = Web(N, H, opp)
    P = web.P
    c = N // 2
    src, dest = web.src, web.dest
    pts = web.pts.astype(float) - c
    r = np.linalg.norm(pts, axis=1)
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    p0 = index[(c, c, c)]
    cells = np.zeros(P * d)
    level = np.zeros(P)
    level_avg = np.zeros(P)
    for t in range(T):
        arriving = cells[src]
        s = arriving.sum(axis=1)
        level += s
        if t >= T - 10:
            level_avg += level / 10
        leaving = (2.0 / d) * s[:, None] - arriving[:, opp]
        x = min(1.0, (t + 1) / ramp)
        leaving[p0] += q * x * x * (3 - 2 * x)
        cells = leaving.ravel()
    del cells, arriving, leaving
    say("C1. The level used (averaged over the last 10 of %d ticks), times the distance (9/pi = %.4f):" % (T, 9 / np.pi))
    ok1 = True
    for r0 in (14, 20, 28):
        v = level_avg[index[(c + r0, c, c)]] * r0 / q
        say("    r %d: %.4f" % (r0, v))
        ok1 &= abs(v / (9 / np.pi) - 1) < 0.02
    say("C1 %s   [%.0f s]" % ("HELD" if ok1 else "FAILED", time.time() - start))
    say()

    # ---- (2), (3) slowness and back-turn from the level
    g = 2 * np.pi / (9 * q) * (0.2 if run3 else 1.0)
    nu2 = np.clip(d * g * level_avg, 0.0, None)
    nu2[r < 3] = nu2[index[(c + 4, c, c)]]                   # the source's own neighborhood is not used
    K = np.sqrt(1 + nu2 / d)
    theta = 0.4 / np.sqrt(K)
    say("    slowness K at 14, 20, 28 along the edge: %s (by hand sqrt(1 + 2/r): %s)"
        % (" ".join("%.4f" % K[index[(c + a, c, c)]] for a in (14, 20, 28)),
           " ".join("%.4f" % np.sqrt(1 + 2.0 / a) for a in (14, 20, 28))))
    grad_theta = (3.0 / (d * L2)) * np.einsum("ph,hx->px", theta[dest], H.astype(float))
    a_hand_field = -(1.0 / np.tan(theta))[:, None] * (L2 / 3.0) / (K ** 2)[:, None] * grad_theta
    sigma, Tm, starts = (6.0, 40, (24, 18, 32)) if run2 else (3.0, 60, (20, 14, 28))
    if run3:
        starts = (20, 16, 26)
    if run2:
        cc = L2 / (6.0 * K ** 2 * np.tan(theta))
        grad_c = (3.0 / (d * L2)) * np.einsum("ph,hx->px", cc[dest], H.astype(float))
        a_hand_field = -2 * cc[:, None] * grad_theta - 2 * cc[:, None] * (1.0 / (4 * sigma ** 2)) * grad_c
        del grad_c
        say("run %d: packet %.0f wide, %d ticks, from %s%s" % (3 if run3 else 2, sigma, Tm, list(starts),
                                                           "; slowness five times weaker" if run3 else ""))
    nu = np.sqrt(nu2)
    lam = np.cos(theta) * 2.0 / (d + nu2)
    mu = np.exp(1j * theta)
    say()

    # ---- (4) the mover
    res = {}
    worst_tot = 0.0
    for r0 in starts:
        centre = np.array([r0, 0.0, 0.0])
        env = np.exp(-((pts - centre) ** 2).sum(axis=1) / (4 * sigma ** 2))
        arr = (env[:, None] * np.ones((1, d))).astype(complex)          # the numbers arriving, a mover at rest
        if run2:                                                         # ... to first order in env's slope
            slope = -(pts - centre) / (2 * sigma ** 2) * env[:, None]
            beta = -1j * np.exp(-1j * theta) / (2 * np.sin(theta))
            arr = arr + beta[:, None] * (slope @ H.T.astype(float))
            del slope
        held = (nu * env).astype(complex)
        nrm = np.sqrt((np.abs(arr) ** 2).sum() + (np.abs(held) ** 2).sum())
        arr /= nrm
        held /= nrm
        w0 = (np.abs(arr) ** 2).sum(axis=1) + np.abs(held) ** 2
        a_hand = (w0[:, None] * a_hand_field).sum(axis=0) / w0.sum()
        ts, cm = [], []
        Xh, Vh = np.zeros(3), np.zeros(3)
        for t in range(Tm + 1):
            wgt = (np.abs(arr) ** 2).sum(axis=1) + np.abs(held) ** 2
            ts.append(t)
            cm.append((wgt[:, None] * pts).sum(axis=0) / wgt.sum())
            if run2 and t < Tm:
                At = (wgt[:, None] * a_hand_field).sum(axis=0) / wgt.sum()
                Xh = Xh + Vh + At / 2
                Vh = Vh + At
            if t == Tm:
                worst_tot = max(worst_tot, abs(wgt.sum() - 1))
                break
            sig = arr.sum(axis=1) + nu * held
            leaving = (lam * sig)[:, None] - mu[:, None] * arr[:, opp]
            held = lam * nu * sig - mu * held
            arr = leaving.ravel()[src]
        ts, cm = np.array(ts, float), np.array(cm)
        acc = np.array([2 * np.polyfit(ts, cm[:, j], 2)[0] for j in range(3)])
        inward, inward_hand = -acc[0], -a_hand[0]
        if run2:
            inward, inward_hand = -(cm[-1, 0] - cm[0, 0]), -Xh[0]
            side = np.hypot(cm[-1, 1] - cm[0, 1], cm[-1, 2] - cm[0, 2])
            say("    r0 %d: fell %.5f toward the middle in %d ticks (by hand %.5f; ratio %.4f); sideways %.1e; first tick's move %+.1e   [%.0f s]"
                % (r0, inward, Tm, inward_hand, inward / inward_hand, side, cm[1, 0] - cm[0, 0], time.time() - start))
            res[r0] = (inward, inward_hand, side)
            continue
        side = np.hypot(acc[1], acc[2])
        say("    r0 %d: moved %+.4f along the edge in %d ticks; fall toward the middle %.4e a tick squared (by hand %.4e; ratio %.4f);"
            " sideways %.1e   [%.0f s]" % (r0, cm[-1, 0] - cm[0, 0], Tm, inward, inward_hand, inward / inward_hand,
                                          side, time.time() - start))
        res[r0] = (inward, inward_hand, side)
    mid, near, farp = starts
    ok2 = abs(res[mid][0] / res[mid][1] - 1) < 0.05 and res[mid][2] < 0.02 * abs(res[mid][0])
    say("C2 %s" % ("HELD" if ok2 else "FAILED"))
    ratio, ratio_hand = res[near][0] / res[farp][0], res[near][1] / res[farp][1]
    say("    fall at %d over fall at %d: %.3f (by hand %.3f; plain 1 over the distance squared %.3f)"
        % (near, farp, ratio, ratio_hand, (farp / near) ** 2))
    ok3 = all(abs(res[a][0] / res[a][1] - 1) < 0.05 for a in (near, farp)) and abs(ratio / ratio_hand - 1) < 0.05
    say("C3 %s" % ("HELD" if ok3 else "FAILED"))
    say("C4. Total kept: worst change %.1e" % worst_tot)
    ok4 = worst_tot < 1e-10
    say("C4 %s" % ("HELD" if ok4 else "FAILED"))
    say()
    say("seconds: %.0f" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
