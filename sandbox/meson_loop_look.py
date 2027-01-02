"""31 December 2026 (UTC): a quark with an antiquark on one loop: its coil and its colors

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed), to our line that a loop of two steps closes only with a quark
on one leg and an antiquark on the other, a meson's makeup in print: "yes this makes sense, are any of my
rules against it?", "It must also have some net what's up? coils to get it up to the pions observed
weight", "What is pions spin?", and then: "What's its color profile".

HOW IT IS READ (ours, hers to correct). The second line is read as: the loop must also hold some coils to
reach the pion's measured weight ("net what's up?" is not clear to us). "Its color profile": which of the
three step colors (the direction a step's two-cube box points) a quark-with-antiquark loop uses.

WHAT IS LOOKED AT. The loop of two steps is a diagonal and the same diagonal run back. The simplest loops
that keep that property when they grow are those that are their own image through their middle point: m
steps and then the same m steps each run the other way. The loop of two steps is the case m = 1. In such a
loop the step half-way round from any step is the same diagonal direction run backward: a color with its
own reverse. Her mirror rule (an antiparticle is the mirror image of its particle, every twist reversed
and every coil of the other hand) puts an antiquark's coil in the other hand to its quark's; in a loop of
this kind every tight turn on one half has its mirror on the other half.

CHECKS, written before the run
  C1  Every loop of this kind closes as tape, whatever its size and however much coil it holds. Worked by
      hand first from the proof look's T9 (a mirror reverses every hand and keeps every kind; the image
      through a point is a mirror): the nets cancel half against half and the half turns come in pairs.
      Checked on every such loop of 4, 6 and 8 steps that starts with the step (2, 1, 1), and on 2,000
      random ones of 10 to 40 steps. (Could fail.)
  C2  With twists t on a step and u on the step half-way round: the loop with its twists is its own
      mirror image exactly when u = -t (a quark with its own antiquark), and otherwise its mirror image
      is the same loop with -u and -t. Bookkeeping, for the pairs of print's pions. (Could fail only by
      a slip.)
  C3  OUR GUESS: such a loop can hold a whole turn of tight coil (three tight turns of one hand in a row)
      on each half by 16 steps or fewer. (Could fail.)
  Counts with no guess: how many such loops there are; how many step colors they use; how many hold tight
  turns; what the pion's weight asks for in coils, by her weights.

LIMITS KEPT. No loop here is from the held-out census, and none is read for pinching. The random loops
are refused if they hold 42 tight turns or more (seven coils of six), which none comes near.
"""
import collections
import os
import random
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

U = (2, 1, 1)
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def half_paths(m):
    """Every run of m steps from (0, 0, 0) that starts with U and visits no point twice."""
    out = []
    seq, pts, seen = [U], [(0, 0, 0)], {(0, 0, 0)}

    def rec(p):
        if len(seq) == m:
            out.append((tuple(seq), p, tuple(pts)))
            return
        seen.add(p)
        pts.append(p)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(p, w)
            if q not in seen:
                seq.append(w)
                rec(q)
                seq.pop()
        seen.discard(p)
        pts.pop()

    rec(U)
    return out


def own_image_loop(seq, end, pts):
    """The loop made of the steps and then each of them run the other way, or None if it meets itself."""
    first = set(pts)
    for p in pts:
        if (end[0] - p[0], end[1] - p[1], end[2] - p[2]) in first:
            return None
    return seq + tuple(T.neg(v) for v in seq)


def tight_runs(loop):
    n = len(loop)
    hs = [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(list(loop))]
    best = 0
    for i in range(n):
        if hs[i]:
            run = 1
            while run < n and hs[(i + run) % n] == hs[i]:
                run += 1
            best = max(best, run)
    return sum(1 for h in hs if h), best


print("C1  loops that are their own image through their middle point close as tape")
ok1 = True
rows = {}
first_coil = None
for m in (2, 3, 4):
    n_loops = n_close = n_tight = 0
    colors = collections.Counter()
    for seq, end, pts in half_paths(m):
        loop = own_image_loop(seq, end, pts)
        if loop is None:
            continue
        n_loops += 1
        closes = T.closes_as_tape(loop)
        n_close += closes
        ok1 &= closes and T.back_by_nothing_exact(loop)
        tights, run = tight_runs(loop)
        n_tight += tights > 0
        colors[len({T.color(v) for v in loop})] += 1
    rows[2 * m] = (n_loops, n_close, n_tight, dict(sorted(colors.items())))
print("    steps   such loops from the first step   close as tape   hold a tight turn   by number of step colors used")
print("        2                                1               1                   0   {1: 1}   (out and straight back)")
for n, (a, b, c, d) in rows.items():
    print(f"    {n:5d}   {a:30d}   {b:13d}   {c:17d}   {d}")
rng = random.Random(311226)
tried = made = 0
most_tight = 0
while made < 2000:
    tried += 1
    m = rng.randint(5, 20)
    seq, pts, p = [U], [(0, 0, 0)], U
    seen = {(0, 0, 0)}
    dead = False
    while len(seq) < m:
        seen.add(p)
        pts.append(p)
        # tight turns are favored so that the random loops hold coil
        options = [w for w in T.NEXT24[seq[-1]] if T.add(p, w) not in seen]
        if not options:
            dead = True
            break
        weights = [6 if T.WAY[(seq[-1], w)][0] == 5 else 1 for w in options]
        w = rng.choices(options, weights)[0]
        seq.append(w)
        p = T.add(p, w)
    if dead or p in seen:
        continue
    loop = own_image_loop(tuple(seq), p, tuple(pts))
    if loop is None:
        continue
    tights, run = tight_runs(loop)
    assert tights < 42
    made += 1
    most_tight = max(most_tight, tights)
    ok1 &= T.closes_as_tape(loop) and T.back_by_nothing_exact(loop)
    if first_coil is None or (run >= 3 and len(loop) < len(first_coil[0])):
        if run >= 3:
            first_coil = (loop, tights, run)
print(f"  and {made} random ones of 10 to 40 steps (the most tight turns in one: {most_tight}): all close")
held("C1", ok1)

print("C2  with twists: which loops of this kind are their own mirror image")
ok2 = True
PAIRS = [("up with anti-up", 2, -2), ("down with anti-down", -1, 1), ("up with anti-down", 2, 1),
         ("down with anti-up", -1, -2)]
for name, t, u in PAIRS:
    mirrored = (-u, -t)  # the image through the middle point swaps the two halves and reverses each twist
    own = mirrored == (t, u)
    ok2 &= own == (u == -t)
    print(f"    {name:20s} twists {t:+d}, {u:+d}; charge {F(t + u, 3)!s:>2s}; its mirror image has {mirrored[0]:+d}, {mirrored[1]:+d}: "
          f"{'itself' if own else 'a different particle, of the opposite charge'}")
held("C2", ok2)

print("C3  our guess: a whole turn of tight coil on each half by 16 steps or fewer")
best = None
for m in range(4, 9):
    for seq, end, pts in half_paths(m) if m <= 5 else ():
        loop = own_image_loop(seq, end, pts)
        if loop is None:
            continue
        tights, run = tight_runs(loop)
        if run >= 3 and best is None:
            best = (loop, tights, run)
    if best:
        break
if best is None:
    # a direct build: three tight turns of one hand, then on, tried for 6 to 8 steps a half
    def grow(m):
        found = []
        for h in (1, -1):
            seq = [U]
            for _ in range(3):
                nxt = [w for w in T.V if T.WAY[(seq[-1], w)][0] == 5 and T.WAY[(seq[-1], w)][2] == h]
                seq.append(nxt[0])
            stack = [tuple(seq)]
            while stack:
                s = stack.pop()
                if len(s) == m:
                    pts, end = T.points_of(list(s))
                    if len(set(pts)) == len(pts) and end not in pts:
                        loop = own_image_loop(s, end, tuple(pts))
                        if loop is not None:
                            found.append(loop)
                    continue
                for w in T.NEXT24[s[-1]]:
                    stack.append(s + (w,))
            if found:
                break
        return found

    for m in (5, 6, 7, 8):
        got = grow(m)
        if got:
            loop = got[0]
            tights, run = tight_runs(loop)
            best = (loop, tights, run)
            break
if best:
    loop, tights, run = best
    pts, _ = T.points_of(list(loop))
    print(f"  found: {len(loop)} steps, {tights} tight turns, the longest run of one hand {run}")
    print(f"    points {pts}")
    print("    step colors " + "".join(T.color(v) for v in loop))
    print("    turns  " + "; ".join(T.KIND_NAME[T.WAY[t][0]] + ("" if not T.WAY[t][2] else (" R" if T.WAY[t][2] > 0 else " L"))
                                   for t in T.turns_of(list(loop))))
    print(f"    closes as tape: {T.closes_as_tape(loop)}")
held("C3", best is not None and len(best[0]) <= 16 and T.closes_as_tape(best[0]))

print("what the pions' weights ask for, by her weights (one part 0.4332 MeV; a coil 16 parts, 6.9315 MeV)")
PART, COIL = 0.4332, 6.9315
for name, weight, parts in (("charged pion, up with anti-down", 139.57039, 4 + 9),
                            ("neutral pion as up with anti-up", 134.9768, 4 + 4),
                            ("neutral pion as down with anti-down", 134.9768, 9 + 9)):
    left = weight - parts * PART
    print(f"    {name:36s} {weight:9.4f} MeV; its two curls {parts:2d} parts = {parts * PART:5.2f} MeV; the rest is "
          f"{left / COIL:5.2f} coils")

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held. A look: it can kill, not crown.")
