"""A look (sandbox, rule 16), 23 December 2026: the open conflicts, run with "a longer link takes longer to cross"
as the working rule.

Her words (notebook, 23 December, later still), on our question whether that rule is now her decision: "makes
sense to run stuff this way and see if the current issues/conflicts check out better".

Two parts.

PART 1. A condition our speed law left out. `speed_by_length_look.py` derived "speed = step length over root 3"
for a lossless rule that LEAVES A WAVE OF NO WAVE NUMBER ALONE (U(0) = 1). The notebook, `HYPOTHESIS.md` and our
reply to her stated the law without that condition, and said that a rule on the box diagonals that is the same
every tick would have its speed forced to root 2. By hand, after that was written (ours): without the condition
the same expansion gives only "at most": the long waves of each kind are governed by the first moments squeezed
onto that kind, and squeezing can only lower the sum of squares, so the speed is at most L over root 3. A rule
to test it on: the box rule of this afternoon made the same every tick by giving each point a three-state
counter that says which direction takes the long shift next (6 numbers a point).
EXPECTATIONS, written before computing:
  P1. That rule is lossless (1e-12); it steps on the 24 box diagonals and nothing else; it does NOT leave a wave
      of no wave number alone (U(0) is the counter's turn, not 1); its long waves travel at 4/3 of an edge a tick
      in every direction on all six of its branches (within 1e-3), which is below root 2 = 1.4142. So a rule on
      the box diagonals that is the same every tick EXISTS, and its speed is not forced to root 2.

PART 2. A wave on one line through a stretch near a mass, under three pictures of what the mass does to the
links (lengths in units; the even line has links of 100 units; the stretch is 300 links, 30,000 units; "longer"
is 1 %; the wave is the one-way wave of `longer_segment_look.py`, which crosses every link at one unit a
sub-tick):
  F  "fill the gap": 3 links taken away and the rest stretched so the stretch is still 30,000 units long
     (294 links of 101 and 3 of 102);
  M  as many links, each longer (300 links of 101; the room is 1 % larger);
  T  more links and each longer by the same share (303 links of 101).
EXPECTATIONS, written before computing (the lateness is the extra length, as L1 of `longer_segment_look.py`
found; a mover's clock inside runs at 100/101 in all three, by L2 of the same look, not run again):
  P2. Time by length: the wave arrives late by 0 sub-ticks through F, 300 through M, 603 through T, exactly.
      With one tick a hop instead (by counting hops, not run): 3 ticks EARLY through F, on time through M, 3
      ticks late through T, and no slowing of the clock in any.
  P3. Arithmetic against the measurement (general knowledge, to verify: light past a mass is late by twice
      what the slowing of clocks alone gives): the clock's slowing alone, 1 part in 101 over 30,000 sub-ticks,
      is 297. So F gives none of the measured lateness (0 of 594), M half (300), T all of it (603, within 2 %).

RUN 1 (output time_by_length_checks_look_2026-12-23.txt): P1, P2, P3 HELD as written, but P2's comparison of whole
records was empty: it looked at the first 20,000 sub-ticks, before the wave had arrived anywhere (difference 0
of nothing). The latenesses (0, 300, 603), read from the arrival itself, stand. Found on reading the output.
RUN 2, the comparison made over the whole record. EXPECTATION, written before it:
  P2b. With the hand's quarter turn belonging to the joint, the wave through F crosses 3 joints fewer and
       through T 3 more than on the even line. So its record equals the even line's record (later by the
       lateness) only after 3 quarter turns of the hand are put back: with them the largest difference is below
       1e-12 for all three; without them it is as large as the wave itself for F and T, and below 1e-12 for M.
OUTCOME OF RUN 2 (output time_by_length_checks_look_2026-12-23_run2.txt): P1, P2, P2b, P3 all HELD. With the
quarter turns put back the records agree to 2.2e-33; without them F and T differ by 5.2e-02 where the wave's
largest value is 0.036 (three quarter turns out of step), and M agrees as it is.
"""
import itertools
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent / "out"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)
LONG = ((1, 1, 2), (2, 1, 1), (1, 2, 1))


def shift(sig, ka):
    return np.cos(ka) * I2 - 1j * np.sin(ka) * sig


def tick(k, a):
    return shift(SX, k[0] * a[0]) @ shift(SY, k[1] * a[1]) @ shift(SZ, k[2] * a[2])


def counter_rule(k):
    """6 numbers a point: a counter j = 0, 1, 2 and the 2 numbers of the box rule. One tick: the box tick whose
    long shift is along the counter's direction, and the counter moves on by one."""
    U = np.zeros((6, 6), complex)
    for j in range(3):
        U[2 * ((j + 1) % 3):2 * ((j + 1) % 3) + 2, 2 * j:2 * j + 2] = tick(k, LONG[j])
    return U


def main():
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: the open conflicts with a longer link taking longer to cross")
    say()

    # ---- P1
    worst = 0.0
    for _ in range(2000):
        k = rng.uniform(-np.pi, np.pi, 3)
        U = counter_rule(k)
        worst = max(worst, np.abs(U.conj().T @ U - np.eye(6)).max())
    n = 8
    grid = 2 * np.pi * np.fft.fftfreq(n)
    W = np.zeros((n, n, n, 6, 6), complex)
    for i, j, l in itertools.product(range(n), repeat=3):
        W[i, j, l] = counter_rule(np.array((grid[i], grid[j], grid[l])))
    A = np.fft.fftn(W, axes=(0, 1, 2)) / n ** 3
    steps = {tuple(((v + n // 2) % n) - n // 2 for v in idx)
             for idx in itertools.product(range(n), repeat=3) if np.abs(A[idx]).max() > 1e-12}
    box = set()
    for perm in set(itertools.permutations((1, 1, 2))):
        for sg in itertools.product((1, -1), repeat=3):
            box.add(tuple(a * b for a, b in zip(perm, sg)))
    U0 = counter_rule(np.zeros(3))
    off = np.abs(U0 - np.eye(6)).max()
    ph0 = np.sort(np.angle(np.linalg.eigvals(U0)))
    kk = 1e-4
    sp = []
    for _ in range(200):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        ph = np.angle(np.linalg.eigvals(counter_rule(kk * d)))
        near = np.array([-2 * np.pi / 3, 0, 2 * np.pi / 3])
        sp.extend(np.abs(ph - near[np.abs(ph[:, None] - near[None, :]).argmin(axis=1)]) / kk)
    sp = np.array(sp)
    say("P1. the box rule made the same every tick with a three-state counter (6 numbers a point):")
    say("    lossless within %.1e over 2,000 random waves; steps used %d, the 24 box diagonals exactly: %s"
        % (worst, len(steps), steps == box))
    say("    a wave of no wave number: U(0) differs from 1 by %.2f; its six beats are %s of a turn"
        % (off, ", ".join("%.4f" % (p / (2 * np.pi)) for p in ph0)))
    say("    long waves (wave number %.0e, 200 random directions, all six branches): speed %.6f to %.6f edges a"
        " tick (4/3 = %.6f; root 2 = %.6f)" % (kk, sp.min(), sp.max(), 4 / 3, np.sqrt(2)))
    ok1 = worst < 1e-12 and steps == box and off > 0.5 and np.abs(sp - 4 / 3).max() < 1e-3
    say("P1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- P2
    n0, lead, M = 100, 30, 300
    layouts = {
        "even": [n0] * (lead + M + 60),
        "F (fill the gap)": [n0] * lead + [101] * 294 + [102] * 3 + [n0] * 60,
        "M (as many, longer)": [n0] * lead + [101] * 300 + [n0] * 60,
        "T (more and longer)": [n0] * lead + [101] * 303 + [n0] * 60,
    }
    first = 4000
    watch_x = None
    recs, info = {}, {}
    for name, lengths in layouts.items():
        J = first + np.concatenate([[0], np.cumsum(lengths)]).astype(int)
        N = int(J[-1] + 3000)
        la = np.array(lengths)
        changed = np.flatnonzero(la != n0)
        far = (changed[-1] + 1 if len(changed) else lead + M) + 20     # the joint watched: 20 links beyond
        x = np.arange(N, dtype=float)
        R = np.exp(-(x - 2000.0) ** 2 / (4 * 300.0 ** 2)) * np.exp(1j * 0.3 * x)
        R /= np.sqrt((np.abs(R) ** 2).sum())
        T = int(J[far] - 2000 + 3000)
        rec = np.zeros(T, complex)
        for t in range(T):
            R = np.roll(R, 1)
            R[J] = 1j * R[J]
            rec[t] = R[J[far]]
        recs[name] = rec
        info[name] = (int(np.abs(rec).argmax()), len(lengths) and int(la[lead:far - 20].sum()), far - 20 - lead)
    e_peak = info["even"][0]
    say("P2. the wave through a stretch of 300 links (30,000 units on the even line); arrival at the joint 20 links"
        " beyond the stretch; time by length")
    want = {"F (fill the gap)": 0, "M (as many, longer)": 300, "T (more and longer)": 603}
    ok2 = True
    for name in list(layouts)[1:]:
        peak, length, nlinks = info[name]
        late = peak - e_peak
        # the even line's record is taken at a joint the same number of links beyond; compare whole records
        m = min(len(recs[name]) - late, len(recs["even"]))
        d_raw = np.abs(recs[name][late:late + m] - recs["even"][:m]).max()
        d = np.abs(recs[name][late:late + m] - (1j) ** (nlinks - M) * recs["even"][:m]).max()
        big = np.abs(recs["even"]).max()
        say("    %-20s whole record against the even line's %d later: largest difference %.1e as it is, %.1e with"
            " %+d quarter turns of the hand put back (the wave's largest value is %.3f)"
            % (name, late, d_raw, d, nlinks - M, big))
        ok2 &= (d_raw < 1e-12) == (nlinks == M) and (nlinks == M or d_raw > 0.5 * big)
        say("    %-20s %d links, %d units: late by %d sub-ticks (expected %d); its record against the even line's"
            " %d later: largest difference %.1e; with one tick a hop (counted, not run): %+d ticks"
            % (name, nlinks, length, late, want[name], late, d, nlinks - M))
        ok2 &= late == want[name] and d < 1e-12
    say("P2 %s" % ("HELD" if ok2 else "FAILED"))
    say()
    clock = 30000 * (1 - 100 / 101)
    say("P3. the clock's slowing alone over the stretch: %.1f sub-ticks; twice that: %.1f. F gives %d, M %d, T %d"
        % (clock, 2 * clock, 0, 300, 603))
    ok3 = abs(603 / (2 * clock) - 1) < 0.02 and abs(300 / clock - 1) < 0.02
    say("P3 %s" % ("HELD" if ok3 else "FAILED"))

    out_path = OUT / "time_by_length_checks_look_2026-12-23.txt"
    k = 2
    while out_path.exists():                              # results are append-only: never overwrite an output
        out_path = OUT / ("time_by_length_checks_look_2026-12-23_run%d.txt" % k)
        k += 1
    out_path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out_path)


if __name__ == "__main__":
    sys.exit(main())
