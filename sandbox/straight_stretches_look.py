"""2 January 2027 (UTC): what evidence is there of straight stretches, and is the size problem theirs?

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (2 January 2027, UTC, as typed; the first sentence is ours, quoted by her): "A straight stretch
has no weight in your ledger, so nothing yet picks how big a loop is. what evidence do we have of straight
stretches?"

WHAT IS MEANT. A "straight-on" is the way on that repeats the last step: one of her 24, with no turn in it.
A straight stretch is two or more steps in a row the same way. It is not her "stretch of coil" of
30 December: coil is tight turns winding along a corner line, and coil weighs (16 parts a coil).

WHY. On 1 January the blind reviewer showed that a ring with each step taken k times running is a ring k
times the size that closes the same, and we wrote that nothing yet picks how big a loop is. She asks what
evidence there is of straight stretches at all. Two things can be counted exactly: how much the rings that
close lean on going straight on, and whether rings with no coil come in every size without it. If they
do, straight stretches are the plainest case of the problem and not its cause.

CHECKS, written before the run (H0 was added after the first run: see the note at the end)
  H0  Reproduce first. The closing rings counted here are the record's: 2, 52, 60, 2,094, 9,548 at 3 to 7
      steps (171,632 at 8), of which the tape passes through itself in 0, 0, 0, 352, 1,190 (26,548).
  H1  Counts, no guess. Of the closed runs of 3 to N steps from the step (2,1,1) that visit no point twice
      and close as tape: how many hold a straight-on; how many hold no tight turn (no coil); how many hold
      neither. The same four counts again for the rings whose tape does not pass through itself.
  H2  OUR GUESS: at every length from 3 to N there is a closing ring with no coil and no straight-on.
      (Could fail.)
  H3  OUR GUESS: such rings grow without end. There are steps a, b, e for which the loop a, b taken k
      times, then e, then the same steps each the other way, is a ring with no tight turn and no
      straight-on that closes as tape, for every k from 1 to 30 (6 to 122 steps). (Could fail: no such
      three steps.)
  H4  Counts, no guess. By the handover's eight ways on alone (tight turns, wide bends, folds), which hold
      no straight-on at all: closed runs of 3 to M steps made of folds and wide bends only, and how many
      of them close as tape. This asks whether rings with no coil came in every size before the 24.

  H5  Added after the second run, its guess written before it ran. The record's electron is the triangle of
      three folds. OUR GUESS: the triangle is the only ring made of folds alone, at every length to 20
      steps, so a larger electron of folds needs some other way on between them. (Could fail.) Beside
      it, a count with no guess: rings made of wide bends alone, to 14 steps.

NOTE ON THE FIRST RUN (kept as run 1). The first run let a ring pass through its own starting point: the start
was left out of the points already visited. Its counts at six and seven steps (2,126 and 9,660) were above
the record's (2,094 and 9,548), which is how it was caught. The start is now counted as visited, H0 was
added so that the record's counts must come out before anything is read, and every family and count below
also asks that the tape not pass through itself. All four checks had held in the first run as well. Run 2
is the corrected look without H5; run 3 is the whole of it.

usage: python -B sandbox/straight_stretches_look.py [N, default 7] [M, default 10] [folds to, default 20] [wide bends to, default 14]
"""
from __future__ import annotations

import collections
import sys
from fractions import Fraction as F
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
N_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 7
M_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
F_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 20
W_MAX = int(sys.argv[4]) if len(sys.argv) > 4 else 14
U = (2, 1, 1)
ORIGIN = (0, 0, 0)
results = []


def held(name, ok):
    results.append(bool(ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def closed_runs(n, allowed=None):
    """Closed runs of n steps from U that visit no point twice; allowed = the dot products a way on may have."""
    seq = [U]
    seen = {ORIGIN}

    def rec(pos, left):
        if left == 0:
            d = T.dot(seq[-1], seq[0])
            if pos == ORIGIN and d != -6 and (allowed is None or d in allowed):
                yield tuple(seq)
            return
        seen.add(pos)
        for w in T.NEXT24[seq[-1]]:
            if allowed is not None and T.dot(seq[-1], w) not in allowed:
                continue
            q = T.add(pos, w)
            if left == 1:
                if q != ORIGIN:
                    continue
            elif q in seen or T.dot(q, q) > 6 * (left - 1) * (left - 1):
                continue
            seq.append(w)
            yield from rec(q, left - 1)
            seq.pop()
        seen.discard(pos)

    yield from rec(U, n - 1)


def crosses(steps):
    """True when two steps of the run pass through each other between points (as in the looks of 1 January)."""
    pts, _ = T.points_of(list(steps))
    n = len(steps)
    for i in range(n):
        for j in range(i + 1, n):
            v, w = steps[i], steps[j]
            k = T.cross(v, w)
            kk = T.dot(k, k)
            if kk == 0:
                continue
            d = tuple(pts[j][c] - pts[i][c] for c in range(3))
            if T.dot(d, k) != 0:
                continue
            t = F(T.dot(T.cross(d, w), k), kk)
            u = F(T.dot(T.cross(d, v), k), kk)
            if 0 < t < 1 and 0 < u < 1:
                return True
    return False


def is_ring(steps):
    pts, end = T.points_of(list(steps))
    return end == ORIGIN and len(set(pts)) == len(pts)


# ----------------------------------------------------------------------------- H1 and H2
print(f"H1, H2  closing rings of 3 to {N_MAX} steps from one step: straight-ons and coil")
print("    all = every closing ring; clear = those whose tape does not pass through itself")
print("    steps   which   closing   with a straight-on   with no coil   with no coil and no straight-on   most straight-ons in one")
RECORD = {3: (2, 0), 4: (52, 0), 5: (60, 0), 6: (2094, 352), 7: (9548, 1190), 8: (171632, 26548)}
ok0 = True
ok2 = True
for n in range(3, N_MAX + 1):
    t0 = time.time()
    tally = {"all": [0, 0, 0, 0, 0], "clear": [0, 0, 0, 0, 0]}
    for r in closed_runs(n):
        if not T.closes_as_tape(list(r)):
            continue
        dots = [T.dot(a, b) for a, b in T.turns_of(list(r))]
        s = dots.count(6)
        for which in ("all",) if crosses(r) else ("all", "clear"):
            c = tally[which]
            c[0] += 1
            c[1] += s > 0
            c[4] = max(c[4], s)
            if 5 not in dots:
                c[2] += 1
                c[3] += s == 0
    for which in ("all", "clear"):
        c = tally[which]
        print(f"    {n:5d}   {which:5s}   {c[0]:7,d}   {c[1]:18,d}   {c[2]:12,d}   {c[3]:31,d}   {c[4]:24d}")
    print(f"            ({time.time() - t0:.0f} s)")
    if n in RECORD:
        ok0 &= (tally["all"][0], tally["all"][0] - tally["clear"][0]) == RECORD[n]
    ok2 &= tally["clear"][3] > 0
held("H0 (the record's counts come out)", ok0)
held("H1 (counts)", True)
held("H2 (our guess)", ok2)

# ----------------------------------------------------------------------------- H3
print("H3  a family with no coil and no straight-on that grows: a, b taken k times, then e, then all reversed")
found = []
for b in T.V:
    for e in T.V:
        good = True
        for k in range(1, 31):
            half = [U, b] * k + [e]
            loop = half + [T.neg(v) for v in half]
            dots = [T.dot(x, y) for x, y in T.turns_of(loop)]
            if (5 in dots or 6 in dots or -6 in dots or not is_ring(loop) or not T.closes_as_tape(loop)
                    or crosses(loop)):
                good = False
                break
        if good:
            found.append((b, e))
print(f"    pairs (b, e) with a = (2,1,1) that work for every k from 1 to 30: {len(found)}")
if found:
    b, e = found[0]
    half = [U, b] * 2 + [e]
    loop = half + [T.neg(v) for v in half]
    kinds = collections.Counter(T.KIND_NAME[T.dot(x, y)] for x, y in T.turns_of(loop))
    big = [U, b] * 30 + [e]
    big = big + [T.neg(v) for v in big]
    pts, _ = T.points_of(big)
    span = tuple(max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3))
    print(f"    for example b = {b}, e = {e}; at k = 2 (10 steps) its ways on: {dict(kinds)}")
    print(f"    at k = 30 it has {len(big)} steps and spans {span} along the three axes; at k = 1 it has 6 steps")
held("H3 (our guess)", len(found) > 0)

# ----------------------------------------------------------------------------- H4
print(f"H4  the handover's eight ways on: closed runs of folds and wide bends only, 3 to {M_MAX} steps")
print("    steps   closed runs of folds and wide bends only   close as tape   and the tape does not pass through itself")
for n in range(3, M_MAX + 1):
    t0 = time.time()
    runs = closing = clear = 0
    for r in closed_runs(n, allowed=(-1, -3)):
        runs += 1
        if T.closes_as_tape(list(r)):
            closing += 1
            clear += not crosses(r)
    print(f"    {n:5d}   {runs:42,d}   {closing:13,d}   {clear:40,d}   ({time.time() - t0:.0f} s)")
held("H4 (counts)", True)

# ----------------------------------------------------------------------------- H5
print(f"H5  rings of one kind of turn alone: folds to {F_MAX} steps, wide bends to {W_MAX} steps")
for name, kind, top in (("folds", -3, F_MAX), ("wide bends", -1, W_MAX)):
    t0 = time.time()
    rows = []
    for n in range(3, top + 1):
        runs = closing = clear = 0
        for r in closed_runs(n, allowed=(kind,)):
            runs += 1
            if T.closes_as_tape(list(r)):
                closing += 1
                clear += not crosses(r)
        if runs:
            rows.append((n, runs, closing, clear))
    print(f"    {name} alone, lengths with a closed run (steps, closed runs, close as tape, and do not pass through"
          f" themselves): {rows}   ({time.time() - t0:.0f} s)")
    if name == "folds":
        held("H5 (our guess: the triangle is the only ring of folds alone)", [r[0] for r in rows] == [3])

print(f"\n{sum(results)} of {len(results)} checks held. A look: it can kill, not crown.")
