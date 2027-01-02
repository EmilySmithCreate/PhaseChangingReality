"""31 December 2026 (UTC): the ring counts on the 24 ways on, counted two ways, for a fresh reviewer

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

WHY. Her words of this day: "I want to give the files to a new blind reviewer. Do we need any other
context other than those two downloads?" The message written for that reviewer asks for a count in the
plainest words we could find: closed runs that start at the origin with the step (2, 1, 1), visit no
point twice and are back after n steps. `rings_on_24_look.py` counts something a little different: rings
that pass along the step (2, 1, 1), each ring once however many times it passes along that step. A ring
that holds the step k times is k closed runs. Tried to seven steps before this file was written, the two
counts part at five steps (730 against 692), so the reviewer's count and our table could not have been
laid side by side.

CHECK, written after that first try and before the run to eight steps
  W1  Counting each closed run as one part in k of a ring, where k is how many of its steps are
      (2, 1, 1), gives the table of `rings_on_24_look.py` run 2 for 3 to 8 steps: rings 2, 52, 692,
      13,242, 223,760, 4,124,178; of them closing as tape 2, 52, 58, 1,976, 8,750, 154,134; of those, by
      the handover's eight ways on alone 2, 4, 0, 0, 0, 102. (Could fail.)
  Counts with no guess: the closed runs themselves, how many close, and how many close by the eight.

The search is the meeting-in-the-middle search of `rings_on_24_look.py`, written out again here; the
closing test is `tape24`'s (three nets zero and the half turns even). Argument: the largest number of
steps (default 8; about two minutes).
"""
import collections
import os
import sys
import time
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
U = (2, 1, 1)
TABLE = {3: (2, 2, 2), 4: (52, 52, 4), 5: (692, 58, 0), 6: (13242, 1976, 0), 7: (223760, 8750, 0),
         8: (4124178, 154134, 102)}

TAB = {}
for (v, w), (d, size, hand) in T.WAY.items():
    TAB[(v, w)] = (hand if size == "A" else 0, hand if size == "B" else 0, hand if size == "C" else 0,
                   1 if size == "half" else 0, d in T.CODE_KINDS)


def half_walks(first, m):
    """Every run of m steps that starts with `first`, never goes straight back, and visits no point twice."""
    out = []
    pts = [(0, 0, 0)]
    seen = {(0, 0, 0)}
    seq = [first]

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

    rec(first)
    return out


def closed_runs(n):
    """Every closed run of n steps that starts with U at the origin and visits no point twice."""
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in T.V:
        for seq, d, pts in half_walks(w, m):
            second[d].append((seq, pts))
    for seq1, d, pts1 in half_walks(U, h):
        s1 = set(pts1)
        for seq2, pts2 in second.get(T.neg(d), ()):
            if seq2[0] == T.neg(seq1[-1]) or U == T.neg(seq2[-1]):
                continue
            for p in pts2:
                if (d[0] + p[0], d[1] + p[1], d[2] + p[2]) in s1:
                    break
            else:
                yield seq1 + seq2


print("Closed runs from the step (2, 1, 1) that visit no point twice, beside rings counted once each")
print("  steps   closed runs   can close   can close, by the eight alone      rings   can close   by the eight alone")
ok = True
for n in range(3, NMAX + 1):
    t0 = time.time()
    runs = close = close8 = 0
    rings = ringsc = rings8 = F(0)
    for steps in closed_runs(n):
        a = b = c = h = 0
        eight = True
        for i in range(n):
            x = TAB[(steps[i], steps[(i + 1) % n])]
            a += x[0]
            b += x[1]
            c += x[2]
            h += x[3]
            eight = eight and x[4]
        closes = a == b == c == 0 and h % 2 == 0
        part = F(1, steps.count(U))
        runs += 1
        rings += part
        if closes:
            close += 1
            ringsc += part
            if eight:
                close8 += 1
                rings8 += part
    ok &= n not in TABLE or (rings, ringsc, rings8) == TABLE[n]
    print(f"  {n:5d}   {runs:11,d}   {close:9,d}   {close8:29,d}   {str(rings):>8s}   {str(ringsc):>9s}   {str(rings8):>18s}"
          f"   ({time.time() - t0:.0f} s)", flush=True)
print(f"  W1: {'held' if ok else 'FAILED'}")
print()
print(f"{int(ok)} of 1 checks held. A look: it can kill, not crown.")
