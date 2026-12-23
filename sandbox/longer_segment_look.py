"""A look (sandbox, rule 16), 23 December 2026: what a longer segment does to a wave and to a mover, when a longer
link takes longer to cross.

Her words (notebook, 23 December, after the outside review, later): "A longer link takes longer to cross ...
seems like what we should do some runs and follow ups on. a wave is going in its screw shape, and the wave gets
out of sync instead of keeping the 90 degree curl route, what would happen to the wave if the medium it moves
through has a longer segment?"

The model, in her objects, on one line (ours; the hop rule of `gravity_looks_2026-12-22/hop.py` with links given
lengths). A line of JOINTS. Between two joints a LINK, a whole number of units long. Everything crosses every
link at light's speed, one unit a sub-tick, both ways: a longer link takes longer in exact proportion. Two things
travel on it:
  the WAVE (her dark photon*, massless): it never turns back; at every joint its hand turns a quarter turn
  (its number is multiplied by i);
  the MOVER (matter): at every joint it turns back with an angle theta, "the same number of backturns" a hop,
  whatever the link's length.
With every link 1 unit long the mover's rule is hop.py's rule exactly. Lossless by construction.

By hand before the run (ours): on a line of links n units long the mover at rest beats at theta / n a sub-tick,
and its relation between beat E and wave number k is cos(E n) = cos(theta) cos(k n). Where links slowly grow
longer the beat falls, so the mover should fall toward the longer links, at (theta / tan theta) times the share
by which links lengthen for each unit of distance: the same law as hop.py's fall toward slower clocks.

KNOBS, fixed before the run: ordinary link 10 units; long link 11 units (10 % longer); the long segment 300
links; mover's turn-back 0.2 and 0.4 (hop.py's); packet width 600 units; the slope for the fall: links longer by
2e-6 of themselves for each unit of distance (hop.py's 2e-5 a link), 16,000 sub-ticks (hop.py's 1,600 ticks);
the moving mover's wave number 0.02 a unit (0.2 a link).

EXPECTATIONS, written before computing:
  C0. Sanity: nothing is lost (total stays 1 to 1e-10 in every run); a mover at rest on an even line does not
      move (< 0.01 unit).
  L1. The wave through the long segment: (a) none of it comes back (below 1e-12); (b) at a joint beyond the
      segment its whole record is the record on the even line, 300 sub-ticks later, number for number (largest
      difference below 1e-12). So it is LATE by the extra length and its hand is IN STEP at every joint, because
      the quarter turn belongs to the joint. (By arithmetic, not run: if the quarter turn instead belonged to
      10 units of travel, the hand would be 300 / 10 = 30 quarter turns ahead at the far joint, half a turn out
      of step; on a line that still sends nothing back.)
  L2. The mover's clock: at rest it beats theta for each link crossed on both lines (within 1e-3), so for each
      sub-tick the beat on 11-unit links is 10/11 = 0.909 of the beat on 10-unit links. Longer links, slower
      clock, with nothing else changed.
  L3. The fall: on a line whose links grow slowly longer to the right, a mover at rest accelerates to the
      RIGHT, toward the longer links, at (theta / tan theta) * 2e-6 units a sub-tick squared, within 3 %, for
      theta 0.2 and 0.4 (0.987 and 0.946 of 2e-6).
  L4. A moving mover through the long segment, entered and left over a ramp of 100 links: (a) less than 0.5 %
      of it comes back; (b) inside it moves FASTER (0.560 of light against 0.425, from the relation above), so
      at the end it is ahead of the same mover on the even line, by the distance the relation gives, within 3 %.
      Described, no expectation: the same with no ramp (a sudden change).

What this look can and cannot say. It is one line. It can show what "a longer link takes longer" does to a
clock, a fall and a wave's lateness in the hop rule. It cannot say anything about the screw's route in three
directions (no lossless rule with links of unequal crossing time exists here for the face web), nor how much
light is late past a mass: by general knowledge (to verify) Einstein's lateness is twice what slow clocks alone
give, the other half coming from the room itself being larger, and a line has no room to be larger in.

OUTCOME OF RUN 1 (23 December, 20 s; output longer_segment_look_2026-12-23.txt), as it came out:
  C0 HELD (total kept to 1.5e-13). L1 HELD: the wave is late by exactly the extra length (300 sub-ticks), its
  whole record equal to the even line's 300 sub-ticks later (difference 1.9e-79). L2 HELD: the beat for each link
  crossed is theta on both lines (0.40008, 0.40010), so for each sub-tick 0.90913 on the longer links (10/11 =
  0.90909).
  L3 FAILED as written: the mover does fall toward the longer links (the sign held), at 1.045 and 1.019 of the
  by-hand rate for theta 0.2 and 0.4; I had allowed 3 %.
  L4 FAILED as written, on both parts: 9.0 % came back through the ramp (I had allowed 0.5 %; 2.6 % with the
  sudden change), and the part going on was ahead by 0.615 of the by-hand distance (0.738 with the sudden change).

What I think went wrong, found AFTER run 1 (so it proves nothing until run 2), from a scratch probe that varied
the link's length (5, 10, 20 units), the packet's width, the slope and the run's length: the L3 ratios came out
between 1.010 and 1.056 and the two halves of one run disagreed with each other by up to 8 %; a heavy mover
(theta 0.8) gave no steady fall at all. So the measure is noisy, and the noise is mine: with links of 10 units a
slope of 2e-5 a link can only be made by mixing 9s, 10s and 11s, a mix that is rough by 10 % of a link from one
link to the next, and my L4 ramp was a RANDOM mix of 10s and 11s. A mover is partly turned back at every joint,
so an uneven mix of lengths scatters it (the wave, which never turns back, is untouched). And my L4 measure
counted a part sent back from the FAR end of the segment as "going on": by arithmetic 793.3 - 0.026 * 8200 = 580
against the 585.6 measured.

RUN 2 ("finer": python longer_segment_look.py finer). The same rule with the same proportions on a finer line,
so that lengths can change smoothly: for the fall, links of 400 units with joints set to the nearest unit (rough
by 1/400 of a link in place of 1/10), the same slope for each link (2e-5 of itself a link) and the same number
of link-crossings (1,600); for the segment, links of 50 and 55 units (10 and 11 times 5), everything else times
5, with a ramp that steps 51, 52, 53, 54 (25 links each) in place of the random mix. The part "gone on" is now
what lies beyond the far end of the changed stretch at the end. A faster way of running the same rule is used
(the joints' turns of many sub-ticks at once); it is checked against the plain one first.
EXPECTATIONS FOR RUN 2, written before it:
  F0. The fast way gives the plain way's numbers (largest difference below 1e-12 on a short case).
  F1. The fall on the finer line: toward the longer links at (theta / tan theta) of the slope within 3 %, for
      theta 0.2, 0.4 and 0.8 (0.987, 0.946, 0.777), and the two halves of each run agree within 3 %.
  F2. The segment: (a) sudden change: about 2.6 % sent back at each end, so 0.948 gone on (within 0.01), and
      the part gone on ahead of the even line's mover by the by-hand distance within 3 %; (b) stepped ramp: less
      than 1 % not gone on (by hand one step of 2 % sends back about 0.1 %, and there are ten steps), ahead by
      the by-hand distance within 3 %; (c) the random mix again, on the finer line: more than five times the
      stepped ramp's share not gone on.

OUTCOME OF RUN 2 (23 December, 265 s; output longer_segment_look_2026-12-23_finer.txt), as it came out:
  F0 HELD (difference 0.0e+00). C0 HELD (1.5e-13).
  F1 HELD: the fall toward the longer links is 0.9996, 1.0010 and 1.0014 of the by-hand rate for theta 0.2, 0.4
  and 0.8 (0.9862, 0.9470, 0.7781 of the slope), the two halves of each run within 0.3 % of each other. So
  run 1's L3 miss was the rough mix of 9s, 10s and 11s, as thought, and the law is (theta / tan theta) times
  the share by which links lengthen: the same law as hop.py's fall toward slower clocks.
  F2a HELD: with a sudden change 0.9482 goes on (0.948 by hand: 2.6 % sent back at each end) and the part gone
  on is ahead by 1.005 of the by-hand distance. So run 1's L4 miss in distance was my measure.
  F2b FAILED on one part: with the stepped ramp 2.23 % did not go on (I had allowed 1 %); the distance held
  (1.008). The ramp cut what is sent back from 5.2 % to 2.2 %, not to under 1 %. My allowance added the ten
  steps' shares (0.1 % each) as if they could not reinforce one another; they can (steps 25 links apart, the
  mover's wavelength 31 links), up to 10 % if all ten did. Thought, not shown.
  F2c HELD: the random mix sends back 17.2 %, 7.7 times the stepped ramp's.

RUN 3 ("smooth": python longer_segment_look.py smooth). The same segment once more with the change spread
evenly: links of 200 and 220 units (10 and 11 times 20), the ramp one unit longer every 5 links (steps of half a
percent, 5 links apart, far closer together than the mover's wavelength of 31 links).
EXPECTATION FOR RUN 3, written before it:
  S1. Less than 0.2 % does not go on (by a rule of thumb from memory, to verify: a change spread evenly over a
      length sends back about the sudden change's share divided by the square of wave number times length,
      here 2.6 % / (0.25 * 100)^2 = 0.004 % an end; fifty times that is allowed for the steps), and the part
      gone on is ahead of the even line's mover by the by-hand distance within 3 %.

OUTCOME OF RUN 3 (23 December, 338 s; output longer_segment_look_2026-12-23_smooth.txt): S1 FAILED as written,
on both parts: 0.206 % did not go on (0.2 % allowed) and the distance ahead came out 0.868 of the by-hand one.
Both misses are at least partly my measure, found on reading the output: the run stopped with the mover only
about 3 of its own widths beyond the far end, so "not gone on" includes the mover's own tail (about 0.1 % by
arithmetic), and I had changed the even line's reference to the part beyond the same place, which was only
0.886 of that mover (run 2 took its whole mean). So run 3 shows only this: with an even ramp at most 0.2 %
does not go on, against 5.2 % for the sudden change and 2.2 % for the stepped ramp.

RUN 4 (the same mode `smooth`, changed: 30,000 link-times in place of 24,000 so that the mover ends about
seven widths beyond the far end; the even line's reference is that mover's whole mean, as in run 2; the share
behind the START of the changed stretch is printed too). EXPECTATION, written before it:
  S2. Less than 0.2 % is not beyond the far end (I expect far less), and the part gone on is ahead of the even
      line's mover by the by-hand distance within 3 %.

OUTCOME OF RUN 4 (23 December, 405 s; output longer_segment_look_2026-12-23_smooth_run2.txt): S2 HELD. With the
even ramp 0.027 % is not beyond the far end (0.022 % is behind the start of the changed stretch, so sent back),
against 5.2 % for the sudden change, 2.2 % for four steps and 17 % for the random mix; the part gone on is ahead
by 1.003 of the by-hand distance. Nothing lost (1.8e-13). The rule of thumb in S1 (0.004 % an end) was too low
by about three times; it is from memory and still to verify.
"""
import sys
import time
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent / "out" / "longer_segment_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def joints_from_lengths(lengths, first):
    return first + np.concatenate([[0], np.cumsum(lengths)]).astype(int)


def even_joints(N, n):
    return np.arange(0, N, n)


def link_of(J, N):
    """For every site: its link's first joint index j, the offset m from that joint, the link's length n."""
    x = np.arange(N)
    j = np.searchsorted(J, x, side="right") - 1
    j = np.clip(j, 0, len(J) - 2)
    m = x - J[j]
    n = (J[j + 1] - J[j]).astype(float)
    return j, m, n


def mover_state(J, N, theta, center, sig, kappa=0.0):
    """The mover's own state on the line: at rest (kappa 0) or moving (kappa = wave number times link length),
    built from the rule's relation link by link. kappa is used only where links are of one length."""
    x = np.arange(N, dtype=float)
    j, m, n = link_of(J, N)
    c, s = np.cos(theta), np.sin(theta)
    E = np.arccos(c * np.cos(kappa))
    w = E / n
    R0 = -1j * s * np.exp(1j * kappa)
    L0 = np.exp(-1j * E) - c * np.exp(-1j * kappa)
    env = np.exp(-(x - center) ** 2 / (4 * sig ** 2))
    R = env * R0 * np.exp(1j * kappa * j) * np.exp(1j * w * m)
    L = np.where(m == 0, env * L0 * np.exp(1j * kappa * j),
                 env * L0 * np.exp(1j * kappa * (j + 1)) * np.exp(1j * w * (n - m)))
    nrm = np.sqrt((np.abs(R) ** 2 + np.abs(L) ** 2).sum())
    return R / nrm, L / nrm


def run_mover(J, N, theta, R, L, T, every=200, watch=None):
    c, s = np.cos(theta), np.sin(theta)
    x = np.arange(N, dtype=float)
    ts, xm, rec = [], [], []
    for t in range(T):
        R = np.roll(R, 1)
        L = np.roll(L, -1)
        r, l = R[J], L[J]
        R[J], L[J] = c * r - 1j * s * l, -1j * s * r + c * l
        if (t + 1) % every == 0:
            p = np.abs(R) ** 2 + np.abs(L) ** 2
            ts.append(t + 1)
            xm.append((p * x).sum() / p.sum())
        if watch is not None and (t + 1) % watch[1] == 0:
            rec.append(watch[0](R, L))
    return np.array(ts, float), np.array(xm), R, L, rec


def main():
    start = time.time()
    n0, n1, M = 10, 11, 300
    say("A look, 23 December 2026: a longer segment, when a longer link takes longer to cross (one line; lengths in")
    say("units, an ordinary link %d units, a long link %d; times in sub-ticks; light's speed 1 unit a sub-tick)" % (n0, n1))
    say()
    worst_norm = 0.0

    # ---- L1: the wave
    say("L1. The wave (never turns back; its hand turns a quarter turn at every joint) through %d long links" % M)
    N = 24000
    first, lead = 2000, 300
    J_even = first + n0 * np.arange(0, 2000)
    J_even = J_even[J_even < N - 200]
    J_long = joints_from_lengths([n0] * lead + [n1] * M + [n0] * 1200, first)
    J_long = J_long[J_long < N - 200]
    far = lead + M + 100                                  # the joint watched: 100 links beyond the segment
    x = np.arange(N, dtype=float)
    env = np.exp(-(x - 1000.0) ** 2 / (4 * 150.0 ** 2)) * np.exp(1j * 0.3 * x)
    env /= np.sqrt((np.abs(env) ** 2).sum())
    T = 12000
    recs = {}
    for name, J in (("even", J_even), ("long", J_long)):
        R = env.copy()
        rec = np.zeros(T, complex)
        back = 0.0
        for t in range(T):
            R = np.roll(R, 1)
            R[J] = 1j * R[J]
            rec[t] = R[J[far]]
        recs[name] = rec
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2).sum() - 1))
    late = M * (n1 - n0)
    diff = np.abs(recs["long"][late:] - recs["even"][:T - late]).max()
    peak_e, peak_l = int(np.abs(recs["even"]).argmax()), int(np.abs(recs["long"]).argmax())
    say("    it is a one-way wave: the rule has no way back for it, so the share coming back is 0 exactly")
    say("    at the joint 100 links beyond the segment: arrives at sub-tick %d on the even line, %d through the long"
        % (peak_e, peak_l))
    say("    segment: late by %d (the extra length is %d); its whole record against the even line's record %d"
        % (peak_l - peak_e, late, late))
    say("    sub-ticks later: largest difference %.1e (the record's largest value is %.3f)"
        % (diff, np.abs(recs["even"]).max()))
    ok1 = diff < 1e-12 and (peak_l - peak_e) == late
    say("L1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- L2: the clock
    say("L2. The mover's clock at rest, on an even line of 10-unit links and on one of 11-unit links (theta 0.4)")
    theta = 0.4
    beats = {}
    ok2 = True
    for n in (n0, n1):
        N = 660 * 20
        J = even_joints(N, n)
        R, L = mover_state(J, N, theta, N / 2, 600.0)
        R0c, L0c = R.copy(), L.copy()
        ph = []
        watch = (lambda R, L: np.vdot(R0c, R) + np.vdot(L0c, L), n)
        ts, xm, R, L, rec = run_mover(J, N, theta, R, L, 40 * n, every=n, watch=watch)
        ph = -np.unwrap(np.angle(np.array(rec)))
        per_link = (ph[-1] - ph[0]) / (len(ph) - 1)
        beats[n] = per_link / n
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        say("    links of %d units: beat for each link crossed %.5f (theta = %.5f); for each sub-tick %.6f; moved %.4f units"
            % (n, per_link, theta, beats[n], xm[-1] - N / 2))
        ok2 &= abs(per_link / theta - 1) < 1e-3 and abs(xm[-1] - N / 2) < 0.01
    say("    beat on 11-unit links over beat on 10-unit links: %.5f (10/11 = %.5f)" % (beats[n1] / beats[n0], n0 / n1))
    ok2 &= abs(beats[n1] / beats[n0] - n0 / n1) < 1e-3
    say("L2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- L3: the fall
    g = 2e-6
    say("L3. The fall: links longer to the right by %.0e of themselves for each unit of distance; mover at rest;" % g)
    say("    16,000 sub-ticks")
    N = 60000
    eps = g * n0                                          # for each link
    jj = np.arange(-3000, 3001)
    X = n0 * (jj + eps * jj ** 2 / 2.0)
    J = np.unique(np.round(X).astype(int) + N // 2)
    J = J[(J > 100) & (J < N - 100)]
    lens = np.diff(J)
    say("    link lengths on this line: %d to %d units (9s, 10s and 11s mixed so that the average length grows evenly);"
        % (lens.min(), lens.max()))
    mid = np.abs(J - N // 2) < 3000
    say("    average length left of the middle %.4f, right of it %.4f"
        % (np.diff(J[(J > N // 2 - 3000) & (J <= N // 2)]).mean(), np.diff(J[(J >= N // 2) & (J < N // 2 + 3000)]).mean()))
    ok3 = True
    for theta in (0.2, 0.4):
        R, L = mover_state(J, N, theta, N / 2, 600.0)
        ts, xm, R, L, _ = run_mover(J, N, theta, R, L, 16000, every=200)
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        a = 2 * np.polyfit(ts, xm, 2)[0]
        want = theta / np.tan(theta) * g
        say("    theta %.1f: moved %+.2f units; acceleration %+.4e toward the longer links; by hand %.4e (ratio %.3f);"
            " ratio to the plain share %.3f" % (theta, xm[-1] - N / 2, a, want, a / want, a / g))
        ok3 &= a > 0 and abs(a / want - 1) < 0.03
    say("L3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- L4: a moving mover through the long segment
    say("L4. A moving mover (theta 0.4, wave number 0.2 a link) through %d long links" % M)
    theta, kappa = 0.4, 0.2
    c = np.cos(theta)
    E0 = np.arccos(c * np.cos(kappa))
    w = E0 / n0
    v0 = c * np.sin(kappa) / np.sin(E0)
    k1 = np.arccos(np.cos(w * n1) / c)
    v1 = c * np.sin(k1) / np.sin(w * n1)
    say("    by hand: speed %.4f of light on 10-unit links, %.4f on 11-unit links" % (v0, v1))
    N = 44000
    first, x_start = 1000, 5000.0
    T = 24000
    ramp = 100
    ramp_up = np.where(np.random.default_rng(20261223).random(ramp) < np.linspace(0, 1, ramp), n1, n0)
    ramp_dn = ramp_up[::-1]
    layouts = {
        "even": [n0] * 4200,
        "ramp": [n0] * 800 + list(ramp_up) + [n1] * M + list(ramp_dn) + [n0] * 2600,
        "sudden": [n0] * 800 + [n1] * M + [n0] * 2900,
    }
    res = {}
    for name, lengths in layouts.items():
        J = joints_from_lengths(lengths, first)
        J = J[J < N - 200]
        R, L = mover_state(J, N, theta, x_start, 600.0, kappa)
        ts, xm, R, L, _ = run_mover(J, N, theta, R, L, T, every=400)
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        p = np.abs(R) ** 2 + np.abs(L) ** 2
        xx = np.arange(N, dtype=float)
        seg_start = first + n0 * 800
        back = p[xx < seg_start - 3000].sum() if name != "even" else 0.0
        fwd = p[xx >= seg_start - 3000]
        xf = (fwd * xx[xx >= seg_start - 3000]).sum() / fwd.sum()
        res[name] = (xm, back, xf, J)
        say("    %-6s line: at the end the part going on is at %.1f units; share come back %.2e" % (name, xf, back))
    for name in ("ramp", "sudden"):
        lengths = np.array(layouts[name])
        long_len = lengths[lengths == n1].sum() + 0  # units of line made of long links (ramp's long links included)
        # time saved: the long stretch is crossed at v1 where the even line's mover goes at v0
        ahead_want = long_len * (v1 / v0 - 1) * v0 / v1 * 1.0
        ahead = res[name][2] - res["even"][2]
        say("    %-6s: ahead of the even line's mover by %.1f units; by hand %.1f (the long links' %d units crossed at"
            " %.3f in place of %.3f; ratio %.3f)" % (name, ahead, ahead_want, long_len, v1, v0, ahead / ahead_want))
        if name == "ramp":
            ok4 = res[name][1] < 0.005 and abs(ahead / ahead_want - 1) < 0.03 and ahead > 0
    say("L4 %s" % ("HELD" if ok4 else "FAILED"))
    say()
    say("C0. Nothing lost: largest change of the total in any run %.1e" % worst_norm)
    say("C0 %s" % ("HELD" if worst_norm < 1e-10 else "FAILED"))
    say()
    say("wall time %.0f s" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    k = 2
    while out.exists():                                   # results are append-only: never overwrite an output
        out = Path(str(BASE) + "_run%d.txt" % k)
        k += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def run_mover_fast(J, N, theta, R, L, T, every):
    """The same rule as run_mover, with the joints' turns of many sub-ticks done at once. R and L are kept in
    travelling frames (R at time t is the stored R moved t units right, L the stored L moved t units left), so a
    sub-tick moves nothing and only the joints' turns are computed. Within fewer sub-ticks than the shortest
    link, no two turns touch the same stored number, so they can be done together."""
    c, s = np.cos(theta), np.sin(theta)
    R, L = R.copy(), L.copy()
    x = np.arange(N, dtype=float)
    gap = int(min(np.diff(J).min(), N - J[-1] + J[0]))
    B = max(1, gap - 1)
    t, ts, xm = 0, [], []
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
    return np.array(ts, float), np.array(xm), np.roll(R, T % N), np.roll(L, -(T % N))


def finer():
    start = time.time()
    say("A look, 23 December 2026, run 2: a longer segment on a finer line (the same rule and proportions as run 1)")
    say()
    worst_norm = 0.0

    # ---- F0: the fast way against the plain way
    N = 6000
    J = joints_from_lengths([10, 11, 9, 10, 12, 10, 11] * 60, 500)
    R, L = mover_state(J, N, 0.4, 2600.0, 300.0)
    ts1, xm1, R1, L1, _ = run_mover(J, N, 0.4, R.copy(), L.copy(), 3000, every=100)
    ts2, xm2, R2, L2 = run_mover_fast(J, N, 0.4, R, L, 3000, every=100)
    d = max(np.abs(R1 - R2).max(), np.abs(L1 - L2).max(), np.abs(xm1 - xm2).max())
    say("F0. The fast way against the plain way, 3,000 sub-ticks on an uneven line: largest difference %.1e" % d)
    ok0 = d < 1e-12
    say("F0 %s" % ("HELD" if ok0 else "FAILED"))
    say()

    # ---- F1: the fall on the finer line
    n0, eps, links, Tl = 400, 2e-5, 1000, 1600
    g = eps / n0
    say("F1. The fall: links of about %d units, longer to the right by %.0e of themselves a link (%.0e a unit);"
        % (n0, eps, g))
    say("    mover at rest; %d link-crossings (%d sub-ticks)" % (Tl, Tl * n0))
    N = n0 * (links + 2)
    jj = np.arange(-links // 2, links // 2 + 1)
    X = n0 * (jj + eps * jj ** 2 / 2.0)
    J = np.unique(np.round(X).astype(int) + N // 2)
    J = J[(J > 100) & (J < N - 100)]
    lens = np.diff(J)
    say("    link lengths on this line: %d to %d units, joints set to the nearest unit" % (lens.min(), lens.max()))
    ok1 = True
    for theta in (0.2, 0.4, 0.8):
        R, L = mover_state(J, N, theta, N / 2, 60.0 * n0)
        ts, xm, R, L = run_mover_fast(J, N, theta, R, L, Tl * n0, every=Tl * n0 // 80)
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        a = 2 * np.polyfit(ts, xm, 2)[0]
        h = len(ts) // 2
        a1 = 2 * np.polyfit(ts[:h], xm[:h], 2)[0]
        a2 = 2 * np.polyfit(ts[h:], xm[h:], 2)[0]
        want = theta / np.tan(theta) * g
        say("    theta %.1f: moved %+.2f links; acceleration over the slope %.4f (by hand %.4f; ratio %.4f);"
            " first half %.4f, second half %.4f of the by-hand rate"
            % (theta, (xm[-1] - N / 2) / n0, a / g, want / g, a / want, a1 / want, a2 / want))
        ok1 &= a > 0 and abs(a / want - 1) < 0.03 and abs(a1 / a2 - 1) < 0.03
    say("F1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- F2: the segment
    n0, n1, M, f = 50, 55, 300, 5
    theta, kappa = 0.4, 0.2
    c = np.cos(theta)
    E0 = np.arccos(c * np.cos(kappa))
    w = E0 / n0

    def speed(n):
        k = np.arccos(np.cos(w * n) / c)
        return c * np.sin(k) / np.sin(w * n)

    v0 = speed(n0)
    say("F2. A moving mover (theta 0.4, wave number 0.2 a link) through %d long links; links of %d and %d units"
        % (M, n0, n1))
    say("    by hand: speed %.4f of light on %d-unit links, %.4f on %d-unit links" % (v0, n0, speed(n1), n1))
    N, first, x_start, T = 44000 * f, 1000 * f, 5000.0 * f, 24000 * f
    step_up = [51] * 25 + [52] * 25 + [53] * 25 + [54] * 25
    mix_up = list(np.where(np.random.default_rng(20261223).random(100) < np.linspace(0, 1, 100), n1, n0))
    layouts = {
        "even": [n0] * 4200,
        "sudden": [n0] * 800 + [n1] * M + [n0] * 2900,
        "stepped": [n0] * 800 + step_up + [n1] * M + step_up[::-1] + [n0] * 2600,
        "mixed": [n0] * 800 + mix_up + [n1] * M + mix_up[::-1] + [n0] * 2600,
    }
    xx = np.arange(N, dtype=float)
    res = {}
    for name, lengths in layouts.items():
        J = joints_from_lengths(lengths, first)
        J = J[J < N - 200]
        R, L = mover_state(J, N, theta, x_start, 600.0 * f, kappa)
        ts, xm, R, L = run_mover_fast(J, N, theta, R, L, T, every=T)
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        p = np.abs(R) ** 2 + np.abs(L) ** 2
        la = np.array(lengths)
        changed = np.flatnonzero(la != n0)
        far_end = first + (la[:changed[-1] + 1].sum() if len(changed) else n0 * 800)
        on = p[xx > far_end].sum()
        x_on = (p * xx)[xx > far_end].sum() / on
        want = sum(n * (1 - v0 / speed(n)) for n in la[la != n0])
        res[name] = (on, x_on, want)
    for name in ("sudden", "stepped", "mixed"):
        on, x_on, want = res[name]
        ahead = x_on - res["even"][1]
        say("    %-7s: share gone on %.4f (not gone on %.2e); ahead of the even line's mover by %.1f units; by hand"
            " %.1f (ratio %.3f)" % (name, on, 1 - on, ahead, want, ahead / want))
    say("    even   : share beyond the same place %.6f" % res["even"][0])
    a_ok = abs(res["sudden"][0] - 0.948) < 0.01 and abs((res["sudden"][1] - res["even"][1]) / res["sudden"][2] - 1) < 0.03
    b_ok = (1 - res["stepped"][0]) < 0.01 and abs((res["stepped"][1] - res["even"][1]) / res["stepped"][2] - 1) < 0.03
    c_ok = (1 - res["mixed"][0]) > 5 * (1 - res["stepped"][0])
    say("F2a %s   F2b %s   F2c %s" % tuple("HELD" if o else "FAILED" for o in (a_ok, b_ok, c_ok)))
    say()
    say("C0. Nothing lost: largest change of the total in any run %.1e" % worst_norm)
    say("C0 %s" % ("HELD" if worst_norm < 1e-10 else "FAILED"))
    say()
    say("wall time %.0f s" % (time.time() - start))

    out = Path(str(BASE) + "_finer.txt")
    k = 2
    while out.exists():                                   # results are append-only: never overwrite an output
        out = Path(str(BASE) + "_finer_run%d.txt" % k)
        k += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def smooth():
    start = time.time()
    n0, n1, M, f = 200, 220, 300, 20
    theta, kappa = 0.4, 0.2
    c = np.cos(theta)
    w = np.arccos(c * np.cos(kappa)) / n0

    def speed(n):
        k = np.arccos(np.cos(w * n) / c)
        return c * np.sin(k) / np.sin(w * n)

    v0 = speed(n0)
    say("A look, 23 December 2026, run 4: the long segment entered and left over an even ramp (links of %d and %d"
        % (n0, n1))
    say("units; the ramp one unit longer every 5 links, 100 links; theta 0.4, wave number 0.2 a link)")
    say("    by hand: speed %.4f of light on %d-unit links, %.4f on %d-unit links" % (v0, n0, speed(n1), n1))
    N, first, x_start, T = 44000 * f, 1000 * f, 5000.0 * f, 30000 * f
    up = [int(round(n0 + (n1 - n0) * (i + 0.5) / 100)) for i in range(100)]
    layouts = {
        "even": [n0] * 4200,
        "smooth": [n0] * 800 + up + [n1] * M + up[::-1] + [n0] * 2600,
    }
    xx = np.arange(N, dtype=float)
    res, worst_norm = {}, 0.0
    far_end = None
    seg_start = first + n0 * 800
    for name in ("smooth", "even"):
        la = np.array(layouts[name])
        J = joints_from_lengths(la, first)
        J = J[J < N - 200]
        R, L = mover_state(J, N, theta, x_start, 600.0 * f, kappa)
        ts, xm, R, L = run_mover_fast(J, N, theta, R, L, T, every=T)
        worst_norm = max(worst_norm, abs((np.abs(R) ** 2 + np.abs(L) ** 2).sum() - 1))
        p = np.abs(R) ** 2 + np.abs(L) ** 2
        if name == "smooth":
            changed = np.flatnonzero(la != n0)
            far_end = first + la[:changed[-1] + 1].sum()
            want = sum(n * (1 - v0 / speed(n)) for n in la[la != n0])
        on = p[xx > far_end].sum()
        res[name] = (on, (p * xx)[xx > far_end].sum() / on, (p * xx).sum() / p.sum(), p[xx < seg_start].sum())
    on, x_on = res["smooth"][:2]
    ahead = x_on - res["even"][2]
    say("    smooth : share gone on %.6f (not gone on %.2e); ahead of the even line's mover by %.1f units; by hand"
        " %.1f (ratio %.3f)" % (on, 1 - on, ahead, want, ahead / want))
    say("    smooth : share behind the start of the changed stretch %.2e" % res["smooth"][3])
    say("    even   : share beyond the same place %.6f; its whole mean is the reference" % res["even"][0])
    ok = (1 - on) < 0.002 and abs(ahead / want - 1) < 0.03
    say("S2 %s" % ("HELD" if ok else "FAILED"))
    say("C0. Nothing lost: largest change of the total %.1e: %s" % (worst_norm, "HELD" if worst_norm < 1e-10 else "FAILED"))
    say("wall time %.0f s" % (time.time() - start))
    out = Path(str(BASE) + "_smooth.txt")
    k = 2
    while out.exists():                                   # results are append-only: never overwrite an output
        out = Path(str(BASE) + "_smooth_run%d.txt" % k)
        k += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    mode = sys.argv[1:]
    sys.exit(finer() if mode == ["finer"] else smooth() if mode == ["smooth"] else main())
