"""A look, 23 December 2026: the links change length, no dots touch, the wiring stays as it is.

Hers, the same day (notebook): "or the links don't actually compact all the way, they just compact but no
individual dots touch so gravitational waves is what comes out if the bending which is spread amongst the whole
mass, had a certain amount forming. in net they form but not at any individual point, as you zoom in closely you
lose the wave function". And just before: "is ruler shrinking like diagonal lengthening".

What is looked at. If no dots touch, the wiring near a mass is the wiring far away, and the only thing that
differs is each link's length. Under the working rule (a longer link takes longer to cross) on a line, three
things can then be read at a place: how late light is (the link's length), how slow a clock is (the mover's beat
at rest, theta / n a sub-tick), and how long a ruler is (the mover's own size counted in links, which the rule's
relation cos(E n) = cos(theta) cos(k n) gives as 1 / tan(theta), from the bend of E at k = 0). The measured
fact to face (general knowledge, to verify): light is late by TWICE the share by which clocks run slow, because
rulers are short by the same share as clocks are slow.

Two ways to set the mover's back-turn at a joint are compared, both ours:
  A. the same angle at every joint (as in every run so far);
  B. an angle that grows as the square root of the length of the links at the joint.
B is CHOSEN so that the two comes out. Nothing here is predicted; the look only asks whether B hangs together
(clock, ruler and fall from one rule) and what the fall does.

By hand before the run (ours). A mover at rest where links slowly change has energy theta / n; it falls at
(theta / tan theta) * (d ln n / dx - d ln theta / dx) in units of link-crossings. With A that is the rate found
today (F1). With B, d ln theta = half of d ln n, so HALF that rate at the same slope. With an angle that grows
as the length itself (back-turns at so many a unit of length, not so many a joint), the two cancel: no fall,
and no slow clock.

EXPECTATIONS (written before computing):
  K1. The clock. On even lines of 400 and 408 units a link (2 % longer), measured from a run: with A the beat a
      sub-tick falls by 400/408 (1.961 % slow); with B by sqrt(400/408) (0.985 % slow); each within 1e-4 of
      itself. Light is late by exactly 2 % on the longer line (P2 of today, not rerun).
  K2. The shares (arithmetic from the relation). Light's lateness over the clock's slowness: A about 1 (1.02),
      B about 2 (2.03). The ruler in links: A unchanged; B shorter by about 1 % (1.0 % for a small angle,
      1.1 % at theta 0.4).
  K3. The fall under B, run on the sloped line of F1 (links of about 400 units, longer to the right by 2e-5 of
      themselves a link): toward the longer links at HALF of (theta / tan theta) times the slope, within 3 %,
      for theta 0.2 and 0.4, the two halves of each run agreeing within 5 %.
  K4. The control: an angle that grows as the length itself gives no fall (under 3 % of A's rate) at theta 0.4.
  K5. Nothing is lost in any run (total kept to 1e-9).

What this cannot show. It is one line. It says nothing of three directions, of the wave on the face or box
diagonals, of what sets a link's length near a mass, or of why the back-turn would follow B.

OUTCOME (one run, 180 s; out/compact_no_touch_look_2026-12-23.txt):
  K1 HELD: beat on the longer links over the shorter 0.980392 with A (400/408 = 0.980392) and 0.990130 with B
  (sqrt = 0.990148). The beat for each link crossed reads 0.400369 where the angle is 0.4: the measure is
  off by 9e-4 on both lines alike (a packet of finite width), and the ratio is what was asked.
  K2 FAILED as written, through my arithmetic: I wrote 1.02 and 2.03, taking the slowness as one minus the
  ratio in one place and as the inverse minus one in the other. Computed one way throughout: A 1.0000,
  B 2.0063. The rulers: B shorter by 0.985 % at a small angle and 1.099 % at 0.4, as written.
  K3 HELD: under B the fall is 0.5000 (theta 0.2) and 0.5007 (theta 0.4) of A's by-hand rate; halves agree
  to 0.2 %. A rerun here gave 1.0010 of its by-hand rate, as F1 of today.
  K4 HELD: with the angle growing as the length itself, no fall (0.0000 of A's rate). The mover drifted
  0.151 links at a steady speed over 1600 link-crossings: the starting state is built from an even line and
  is slightly off on a sloped one; a drift, not a fall.
  K5 HELD: total kept to 9.7e-14.
"""
import sys
import time
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent / "out" / "compact_no_touch_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def link_of(J, N):
    x = np.arange(N)
    j = np.clip(np.searchsorted(J, x, side="right") - 1, 0, len(J) - 2)
    return j, x - J[j], (J[j + 1] - J[j]).astype(float)


def joint_angles(J, theta0, n0, power):
    """The back-turn at every joint: theta0 times (mean length of the links at the joint / n0) to the power."""
    lens = np.diff(J).astype(float)
    at = np.empty(len(J))
    at[1:-1] = (lens[:-1] + lens[1:]) / 2
    at[0], at[-1] = lens[0], lens[-1]
    return theta0 * (at / n0) ** power


def rest_state(J, N, th, center, sig):
    """A mover at rest, built link by link from the rule's relation with the angle of each link's first joint."""
    x = np.arange(N, dtype=float)
    j, m, n = link_of(J, N)
    t = th[j]
    c, s = np.cos(t), np.sin(t)
    w = t / n
    R0 = -1j * s
    L0 = np.exp(-1j * t) - c
    env = np.exp(-(x - center) ** 2 / (4 * sig ** 2))
    R = env * R0 * np.exp(1j * w * m)
    L = np.where(m == 0, env * L0, env * L0 * np.exp(1j * w * (n - m)))
    nrm = np.sqrt((np.abs(R) ** 2 + np.abs(L) ** 2).sum())
    return R / nrm, L / nrm


def run_fast(J, N, th, R, L, T, every, watch_at=None):
    """The rule with the joints' turns of many sub-ticks done at once (as run_mover_fast of
    longer_segment_look.py, with an angle for each joint). Returns times, mean place, and the number watched."""
    c, s = np.cos(th)[None, :], np.sin(th)[None, :]
    R, L = R.copy(), L.copy()
    x = np.arange(N, dtype=float)
    gap = int(min(np.diff(J).min(), N - J[-1] + J[0]))
    B = max(1, gap - 1)
    t, ts, xm, rec = 0, [], [], []
    while t < T:
        b = min(B, T - t, every - t % every)
        tau = np.arange(t + 1, t + b + 1)
        iR = (J[None, :] - tau[:, None]) % N
        iL = (J[None, :] + tau[:, None]) % N
        r, l = R[iR], L[iL]
        R[iR], L[iL] = c * r - 1j * s * l, -1j * s * r + c * l
        t += b
        if t % every == 0:
            p = np.roll(np.abs(R) ** 2, t % N) + np.roll(np.abs(L) ** 2, -(t % N))
            ts.append(t)
            xm.append((p * x).sum() / p.sum())
            if watch_at is not None:
                rec.append(R[(watch_at - t) % N])
    return np.array(ts, float), np.array(xm), np.roll(R, T % N), np.roll(L, -(T % N)), np.array(rec)


def main():
    start = time.time()
    say("A look, 23 December 2026: the links change length, no dots touch, the wiring stays as it is")
    say()
    worst = 0.0
    n0 = 400

    # ---- K1: the clock on even lines
    say("K1. The clock at rest on even lines of 400 and 408 units a link (theta 0.4 on the 400 line)")
    beats = {}
    for name, power in (("A", 0.0), ("B", 0.5)):
        for n in (400, 408):
            links = 600
            N = n * links
            J = np.arange(0, N, n)
            J = J[(J > 0)]
            th = joint_angles(J, 0.4, n0, power)
            R, L = rest_state(J, N, th, N / 2, 40.0 * n)
            mid = int(J[len(J) // 2])
            ts, xm, R, L, rec = run_fast(J, N, th, R, L, 60 * n, every=n, watch_at=mid)
            worst = max(worst, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
            ph = np.unwrap(np.angle(rec))
            per_link = -np.polyfit(np.arange(len(ph)), ph, 1)[0]
            beats[name, n] = per_link / n
            say("    %s, links of %d: angle at a joint %.6f; beat for each link crossed %.6f; a sub-tick %.8f; moved %.3f units"
                % (name, n, th[len(th) // 2], per_link, per_link / n, xm[-1] - N / 2))
    rA = beats["A", 408] / beats["A", 400]
    rB = beats["B", 408] / beats["B", 400]
    say("    A: beat on the longer links over the shorter %.6f (400/408 = %.6f)" % (rA, 400 / 408))
    say("    B: beat on the longer links over the shorter %.6f (sqrt(400/408) = %.6f)" % (rB, np.sqrt(400 / 408)))
    ok1 = abs(rA / (400 / 408) - 1) < 1e-4 and abs(rB / np.sqrt(400 / 408) - 1) < 1e-4
    say("K1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- K2: the shares
    say("K2. The shares on the 2 % longer links (light late by 0.02 exactly)")
    late = 408 / 400 - 1
    ok2 = True
    for name, r, want_ratio in (("A", rA, 1.02), ("B", rB, 2.03)):
        slow = 1 / r - 1
        say("    %s: clock slow by %.5f; light's lateness over the clock's slowness %.4f" % (name, slow, late / slow))
        ok2 &= abs(late / slow - want_ratio) < 0.01
    for t0 in (0.01, 0.4):
        tB = t0 * np.sqrt(408 / 400)
        say("    ruler in links (1 / tan of the angle), angle %.2f: A unchanged; B %.5f of itself (shorter by %.3f %%)"
            % (t0, np.tan(t0) / np.tan(tB), 100 * (1 - np.tan(t0) / np.tan(tB))))
    ok2 &= abs((1 - np.tan(0.01) / np.tan(0.01 * np.sqrt(1.02))) - 0.00985) < 2e-4
    ok2 &= abs((1 - np.tan(0.4) / np.tan(0.4 * np.sqrt(1.02))) - 0.011) < 5e-4
    say("K2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- K3, K4: the fall
    eps, links, Tl = 2e-5, 1000, 1600
    g = eps / n0
    N = n0 * (links + 2)
    jj = np.arange(-links // 2, links // 2 + 1)
    X = n0 * (jj + eps * jj ** 2 / 2.0)
    J = np.unique(np.round(X).astype(int) + N // 2)
    J = J[(J > 100) & (J < N - 100)]
    lens = np.diff(J)
    say("K3, K4. The fall on the sloped line (links %d to %d units, longer to the right by %.0e of themselves a link);"
        % (lens.min(), lens.max(), eps))
    say("    mover at rest; %d link-crossings" % Tl)
    res = {}
    for name, power, thetas in (("A", 0.0, (0.4,)), ("B", 0.5, (0.2, 0.4)), ("C (angle as the length)", 1.0, (0.4,))):
        for t0 in thetas:
            th = joint_angles(J, t0, n0, power)
            R, L = rest_state(J, N, th, N / 2, 60.0 * n0)
            ts, xm, R, L, _ = run_fast(J, N, th, R, L, Tl * n0, every=Tl * n0 // 80)
            worst = max(worst, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
            a = 2 * np.polyfit(ts, xm, 2)[0]
            h = len(ts) // 2
            a1 = 2 * np.polyfit(ts[:h], xm[:h], 2)[0]
            a2 = 2 * np.polyfit(ts[h:], xm[h:], 2)[0]
            full = t0 / np.tan(t0) * g
            res[name[0], t0] = (a / full, a1 / full, a2 / full)
            say("    %s, theta %.1f: moved %+.3f links; fall over A's by-hand rate %.4f (first half %.4f, second half %.4f)"
                % (name, t0, (xm[-1] - N / 2) / n0, a / full, a1 / full, a2 / full))
    okA = abs(res["A", 0.4][0] - 1) < 0.03
    ok3 = all(abs(res["B", t0][0] - 0.5) < 0.015 and abs(res["B", t0][1] / res["B", t0][2] - 1) < 0.05
              for t0 in (0.2, 0.4))
    ok4 = abs(res["C", 0.4][0]) < 0.03
    say("    A again (as F1 of today): %s" % ("held" if okA else "FAILED"))
    say("K3 %s" % ("HELD" if ok3 else "FAILED"))
    say("K4 %s" % ("HELD" if ok4 else "FAILED"))
    say()
    say("K5. Total kept: worst change %.1e" % worst)
    say("K5 %s" % ("HELD" if worst < 1e-9 else "FAILED"))
    say()
    say("seconds: %.0f" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    k = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % k)
        k += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
