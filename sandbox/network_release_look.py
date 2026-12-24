"""A look, 23 December 2026: a steady release in the structure of network_of_links_look.py (the face web).

Hers (22 and 23 December): the collapse is a steady release at a rate set by the mass; a change in the mass
travels at light's speed; a link near a mass is longer because of the dark photons* standing on it ("both").
An earlier look (steady_release_look.py) found that under a plain wave rule a steady release leaves a standing
level of 1 over the distance. That rule kept one number at a point and remembered the tick before. The
structure here keeps numbers on the links and remembers nothing else. This look asks where, in it, a standing
1-over-distance level can live.

What is run. The face web, every link one tick, theta = 0 (the wave). At one point, each tick, the same amount
q is added to each of the 12 numbers leaving it (turned on smoothly over the first 10 ticks). Read at other
points: s, the sum of the 12 numbers arriving in a tick, and its running total since the start,
        level(x, t) = s(x, 1) + s(x, 2) + ... + s(x, t).

By hand before the run (ours). Put a forcing of beat w in and solve as in network_of_links_look.py:
        s = q * [ -d/2  +  i (d/2) sin(w) / (C(k) - cos(w)) ].
For a steady release (w to 0) the second part vanishes away from the source: the numbers passing a point
settle to NOTHING. What settles is the running total: level(k) = (d/2) q / (C(k) - 1), which far from the
source is  -(3 d / L^2) * (volume for each point) * q / (4 pi r)  =  -(9 / pi) q / r  on the face web
(d = 12, L^2 = 2, one point of a color for every 2 unit cubes). And on every link the two numbers traveling
opposite ways differ by exactly (2/d) times the difference of level between the link's ends (an identity of
the rule, any time, any link not touching the source): the links carry the level's SLOPE, 1 over distance
squared, and its rate of change, and nothing at a place holds the level itself.

EXPECTATIONS (written before computing):
  R1. Away from the source, once the front has passed, the passing numbers die away: at the points of R2 the
      sum arriving in a tick is, over the last 10 ticks, under 1 % of its own largest value during the run.
  R2. The running total stands at -(9/pi) q / r = -2.865 q / r: level * r / q within 3 % of -2.865 at every
      point between 4 and 14 from the source along a cube edge, a face diagonal and the cube's long diagonal.
  R3. The identity: on 2,000 links picked at random (not touching the source), at the last tick, the
      difference of the two numbers against (2/12) of the difference of level: to 1e-10 of q.
  R4. A change travels at the wave's speed: the level at 20 along a cube edge, 19.8 along a face diagonal and
      20.8 along the long diagonal reaches half its final value at tick 5 + r / 0.8165 (29.5, 29.2, 30.5),
      each within 1.5 ticks.

What this cannot show. Nothing here makes a link longer; the look only finds what there is at a place for a
rule to read. One source at rest, one size of block (96), stopped before the front goes round the block.

OUTCOME, run 1 (10 s; out/network_release_look_2026-12-23.txt):
  R1 FAILED: at one of the 16 points the sum arriving in a tick is still 17.5 % of its largest value over the
  last 10 ticks. The run ends 52 ticks after the start and the front passed the farthest points only some
  20 ticks before; whether the passing numbers are dying away or not, this run cannot say.
  R2 FAILED as written, on the SIGN, which is my slip: the level times the distance is +2.82 to +2.89 at the
  16 points, where I wrote -2.865. In size it is 9/pi within 1.5 % at every point (within 0.8 % at 14 of
  them). The slip: summing a turning number over time divides by (1 - exp(+i w)), and I divided by
  (1 - exp(-i w)). By hand, corrected: level = +(9/pi) q / r.
  R3 HELD: the identity to 5.6e-17.
  R4 FAILED as written through the same sign (the half-value was looked for on the wrong side). The levels
  at the three far points at the end are 1.0095, 0.9987, 1.0026 of 9/pi q / r in size.

RUN 2 (mode 'run2'), EXPECTATIONS written before it, with the sign corrected and a larger block (128, 72
ticks) so that the points of R2 have 20 more ticks after the front:
  R1b. The passing numbers are dying away: at each of the 16 points the largest sum arriving in a tick over
       ticks 63 to 72 is smaller than over ticks 43 to 52. (How fast is reported, not predicted.)
  R2b. level * r / q within 2 % of +9/pi = 2.865 at every one of the 16 points.
  R3.  as before.
  R4b. the half-value ticks as written in R4 (29.5, 29.2, 30.5), each within 1.5 ticks.

OUTCOME, run 2 (30 s; out/network_release_look_2026-12-23_run2.txt):
  R1b FAILED: the passing numbers ring on. Over ticks 63 to 72 the largest sum arriving in a tick is 2 to 11 %
  of the run's largest; it is smaller than over ticks 43 to 52 at 13 of the 16 points and larger at 3. So
  'the passing numbers settle to nothing' is not shown by this run; the by-hand formula says they do, and
  what keeps ringing was not found (a guess, not checked: the shortest waves, which have almost no speed).
  R2b HELD: level * r / q is 2.8465 to 2.8810 at the 16 points (9/pi = 2.8648; within 0.7 %).
  R3 HELD (2.6e-17). R4b HELD: half-value at ticks 29.00, 28.82, 30.07 (by hand 29.49, 29.25, 30.46).

RUN 3 (mode 'run3'), 24 December 2026, for her words of that day (notebook first): the dark light "is outcome
that moves, carrying the length from the compacted diagonals outward along the wave", and "the reason for
1/d^2 is the spreading outward, so that the waves become less concentrated at that rate". Read here, ours:
what is released is the numbers put on the source's 12 links each tick; "what is carried outward" through a
link is the number going out along it less the number coming in along it in the same tick. The same rule,
block and source as run 2; nothing new is built. EXPECTATIONS written before it:
  C1. Nothing released is lost or made on the way: after every tick the sum of all the numbers on the web
      is 12 times everything added so far, to 1e-9 of it. (By hand, exact: at a point the numbers leaving
      add up to the numbers arriving.)
  C2. What crosses a closed surface is the release: the amount carried outward in a tick through the surface
      of a box of half-side 8 round the source, averaged over the last 20 ticks, is 12 q within 2 %.
      (Averaged because run 2 found the passing numbers still ringing.)
  C3. It thins as 1 over the distance squared: on a link pointing straight away from the source along a face
      diagonal, from r = j * root 2 to (j + 1) * root 2 for j = 3 to 9, the amount carried outward in a tick,
      averaged over the last 20 ticks, times r * (r + root 2), is (1/6) * (9/pi) * root 2 * q = 0.6752 q
      within 5 % at each of the seven. (This is R3's identity with R2's level; the 5 % is a guess at what
      the ringing leaves.)
What this cannot show: that the amount carried is a length, or that the thinning is a pull. One source at
rest, one rule (the plain one), one block.

OUTCOME, run 3 (29 s; out/network_release_look_2026-12-24_run3.txt):
  C1 HELD: the sum of all the numbers is 12 times everything added, to 6.4e-15, at every tick.
  C2 HELD: through the box's surface (3,372 links) the amount carried outward in a tick averages 12.0000
  over the last 20 ticks (11.92 to 12.08 from tick to tick: the ringing of run 2).
  C3 HELD: times r (r + root 2) the amount carried on a link pointing straight out is 0.6740 to 0.6823 at
  the seven distances (0.998 to 1.010 of the by-hand 0.6752); tick to tick it moves by up to 8 %.
  So in this rule both of her statements hold at once, and the 23 December level with them: what is
  released is all carried outward (C1, C2), what passes through a link thins as 1 over the distance squared
  (C3), and the running total that stands at a place falls as 1 over the distance (R2b). All three follow
  from identities checked before; nothing here was at risk beyond the sizes of the ringing.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_release_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def main():
    start = time.time()
    say("A look, 23 December 2026: a steady release in the structure (the face web)")
    say()
    run2 = len(sys.argv) > 1 and sys.argv[1] == "run2"
    N, T, ramp, q = (128, 72, 10, 1.0) if run2 else (96, 52, 10, 1.0)
    sign = 1.0 if run2 else -1.0
    if run2:
        say("run 2: larger block, the sign of the by-hand level corrected")
    H, opp = steps("face")
    web = Web(N, H, opp)
    d, P = web.d, web.P
    c = N // 2
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    p0 = index[(c, c, c)]
    say("    block %d, points %d; source at the middle; %d ticks; front at about %.0f from the source at the end"
        % (N, P, T, (T - ramp / 2) * np.sqrt(2.0 / 3.0)))

    watch = {}
    for r in range(4, 15, 2):
        watch["edge", float(r)] = index[(c + r, c, c)]
    for j in range(3, 10):
        watch["face diagonal", j * np.sqrt(2)] = index[(c + j, c + j, c)]
    for j in range(4, 9, 2):
        watch["long diagonal", j * np.sqrt(3)] = index[(c + j, c + j, c + j)]
    far = {("edge", 20.0): index[(c + 20, c, c)],
           ("face diagonal", 14 * np.sqrt(2)): index[(c + 14, c + 14, c)],
           ("long diagonal", 12 * np.sqrt(3)): index[(c + 12, c + 12, c + 12)]}
    wi = np.array(list(watch.values()))
    fi = np.array(list(far.values()))

    def turn_on(t):
        x = min(1.0, t / ramp)
        return q * x * x * (3 - 2 * x)

    cells = np.zeros(P * d)
    level = np.zeros(P)
    level_before = np.zeros(P)
    s_watch = np.zeros((T, len(wi)))
    lvl_far = np.zeros((T, len(fi)))
    src = web.src
    for t in range(T):
        arriving = cells[src]
        s = arriving.sum(axis=1)
        level_before[:] = level
        level += s
        leaving = (2.0 / d) * s[:, None] - arriving[:, opp]
        leaving[p0] += turn_on(t + 1)
        cells = leaving.ravel()
        s_watch[t] = s[wi]
        lvl_far[t] = level[fi]

    # ---- R1
    last = np.abs(s_watch[-10:]).max(axis=0)
    peak = np.abs(s_watch).max(axis=0)
    say("R1. The sum arriving in a tick, last 10 ticks over the largest of the run, at the %d points: largest %.4f"
        % (len(wi), (last / peak).max()))
    ok1 = (last / peak).max() < 0.01
    if run2:
        mid = np.abs(s_watch[42:52]).max(axis=0)
        say("    ticks 43 to 52 over the largest: %s" % " ".join("%.3f" % v for v in mid / peak))
        say("    ticks 63 to 72 over the largest: %s" % " ".join("%.3f" % v for v in last / peak))
        ok1 = bool((last < mid).all())
    say("R1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- R2
    say("R2. The running total times the distance (by hand %+.4f)" % (sign * 9 / np.pi))
    ok2 = True
    for (name, r), i in watch.items():
        v = level[i] * r / q
        say("    %-13s r %6.3f: %.4f" % (name, r, v))
        ok2 &= abs(v / (sign * 9 / np.pi) - 1) < (0.02 if run2 else 0.03)
    say("R2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- R3
    rng = np.random.default_rng(3)
    arriving = cells[src]                                    # the numbers arriving at tick T + 1
    worst = 0.0
    n_checked = 0
    while n_checked < 2000:
        x = int(rng.integers(P))
        h = int(rng.integers(d))
        y = web.dest[x, h]
        if p0 in (x, y):
            continue
        f = arriving[y, h] - arriving[x, opp[h]]
        worst = max(worst, abs(f - (2.0 / d) * (level[x] - level[y])))
        n_checked += 1
    say("R3. On 2,000 links: the two numbers' difference against a sixth of the difference of level: within %.1e" % worst)
    ok3 = worst < 1e-10
    say("R3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- R4
    say("R4. When the level reaches half its final value (the turning-on is half done at tick 5)")
    ok4 = True
    for jx, ((name, r), i) in enumerate(far.items()):
        final = sign * (9 / np.pi) * q / r
        y = lvl_far[:, jx] / final
        k = int(np.argmax(y >= 0.5))
        t_half = (k + 1) - (y[k] - 0.5) / (y[k] - y[k - 1]) if k > 0 else float("nan")
        want = ramp / 2 + r / np.sqrt(2.0 / 3.0)
        say("    %-13s r %6.3f: tick %.2f (by hand %.2f); level at the end %.4f of the by-hand level"
            % (name, r, t_half, want, y[-1]))
        ok4 &= abs(t_half - want) < 1.5
    say("R4 %s" % ("HELD" if ok4 else "FAILED"))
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


def run3():
    start = time.time()
    say("A look, 24 December 2026: what a steady release carries outward (the face web), run 3")
    say()
    N, T, ramp, q, last_n = 128, 72, 10, 1.0, 20
    H, opp = steps("face")
    web = Web(N, H, opp)
    d, P = web.d, web.P
    c = N // 2
    pts = np.asarray(web.pts)
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    p0 = index[(c, c, c)]
    Hn = np.asarray(H)
    h_out = int(np.where((Hn == np.array([1, 1, 0])).all(axis=1))[0][0])
    say("    block %d, points %d; source at the middle; %d ticks; averages over the last %d ticks" % (N, P, T, last_n))

    # the box of half-side 8 round the source: every link from a point inside to a point outside
    b = 8
    inside = (np.abs(pts - c).max(axis=1) <= b)
    xs, hs = np.nonzero(inside[:, None] & ~inside[web.dest])
    ys = web.dest[xs, hs]
    say("    box of half-side %d: %d points inside, %d links crossing its surface" % (b, int(inside.sum()), len(xs)))

    # the seven links pointing straight out along a face diagonal
    lx = np.array([index[(c + j, c + j, c)] for j in range(3, 10)])
    ly = web.dest[lx, h_out]
    assert all(tuple(pts[y]) == (c + j + 1, c + j + 1, c) for j, y in zip(range(3, 10), ly))

    def turn_on(t):
        x = min(1.0, t / ramp)
        return q * x * x * (3 - 2 * x)

    cells = np.zeros(P * d)
    src = web.src
    added = 0.0
    worst1 = 0.0
    box_flow = np.zeros(T)
    link_flow = np.zeros((T, len(lx)))
    for t in range(T):
        arriving = cells[src]
        box_flow[t] = (arriving[ys, hs] - arriving[xs, opp[hs]]).sum()
        link_flow[t] = arriving[ly, h_out] - arriving[lx, opp[h_out]]
        s = arriving.sum(axis=1)
        leaving = (2.0 / d) * s[:, None] - arriving[:, opp]
        leaving[p0] += turn_on(t + 1)
        added += d * turn_on(t + 1)
        cells = leaving.ravel()
        worst1 = max(worst1, abs(cells.sum() - added) / added)

    say("C1. The sum of all the numbers against 12 times everything added: within %.1e of it at every tick" % worst1)
    ok1 = worst1 < 1e-9
    say("C1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    mean_box = box_flow[-last_n:].mean()
    say("C2. Carried outward through the box's surface in a tick, last %d ticks: mean %.4f (12 q = %.4f), "
        "smallest %.4f, largest %.4f" % (last_n, mean_box, d * q, box_flow[-last_n:].min(), box_flow[-last_n:].max()))
    ok2 = abs(mean_box / (d * q) - 1) < 0.02
    say("C2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    want = (2.0 / d) * (9 / np.pi) * np.sqrt(2) * q
    say("C3. Carried outward on a link pointing straight out, times r (r + root 2) (by hand %.4f)" % want)
    ok3 = True
    for jx, j in enumerate(range(3, 10)):
        r = j * np.sqrt(2)
        f = link_flow[-last_n:, jx]
        v = f.mean() * r * (r + np.sqrt(2))
        say("    r %6.3f: carried in a tick %.6f (smallest %.6f, largest %.6f); times r (r + root 2): %.4f, %.4f of by hand"
            % (r, f.mean(), f.min(), f.max(), v, v / want))
        ok3 &= abs(v / want - 1) < 0.05
    say("C3 %s" % ("HELD" if ok3 else "FAILED"))
    say()
    say("seconds: %.0f" % (time.time() - start))

    out = Path(str(BASE).replace("2026-12-23", "2026-12-24") + "_run3.txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE).replace("2026-12-23", "2026-12-24") + "_run3_%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "run3":
        run3()
    else:
        main()
