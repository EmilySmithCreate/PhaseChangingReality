"""1 January 2027 (UTC): a reviewer's own count program for the second stage, its output set against ours.

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

WHAT THIS IS. On 1 January 2027 the owner handed over two files with no words: `stage2_independent_audit.cpp`
and `stage2_independent_audit.txt`, a count program and its output (kept as received in
`docs/handoffs/stage2_independent_audit_2027-01-01/`, the program with `.txt` added to its name). The
program was read and not run: this laptop has no C++ compiler.

WHAT THE PROGRAM DOES, by reading it (ours). It builds the 24 steps itself. For each way on it writes the
plain fold as four whole numbers, (6 + v.w, v x w) divided by their greatest common divisor, and multiplies
them round a run; a run closes as tape when the last three of the product are nothing. Nothing of ours is
in it: no table of turns, no number from `tape24`. (The count program of 31 December, in
`docs/handoffs/blind_review_logs_2026-12-31/`, carried `tape24`'s table of turns, so only its search was its
own. This one has its own closing test as well.) It searches closed runs from (2,1,1) that visit no point
twice, and for each length prints: all runs; closing runs; closing runs by tight turns, wide bends and folds
alone; runs by those three alone whether or not they close; closing runs in which two steps cross; closing
runs with three tight turns of one hand in a row; closing runs whose two hands are unequal in number; closing
runs with one such three and no other tight turn. Then seven sums in which a run that passes along (2,1,1) k
times counts 840 / k, so that the sum over 840 counts each ring once: all; closing; closing by the three
alone; closing with a crossing; closing with a tight turn; closing with every step of the color x; closing
with no way on of dot product 5, 4, 1 or -1. Then the closing runs by their numbers of right-handed and
left-handed tight turns.

CHECKS, written before the run
  A1  Every number in its output is the number our own code gives, for 3 to N steps: the eight counts, the
      seven sums and the table of hands on each length. (Could fail. Ours on paper before this run, in
      other looks: the runs, the closing runs, those by the three alone, the crossings in both ways of
      counting. Not on paper before: the runs by the three alone whether or not they close, the sums for
      a tight turn, for one color and for no handed turn, and the table of hands.)
  A2  Its sums over 840 are our counts of rings taken once each, as kept on 31 December: rings 2, 52, 692,
      13,242, 223,760, 4,124,178; closing 2, 52, 58, 1,976, 8,750, 154,134; by the three alone 2, 4, 0, 0,
      0, 102; with a crossing 0, 0, 0, 324, 1,110, 24,054. (Could fail.)
  A3  The ring of six steps it prints as its first crossing is a ring, closes as tape, and two of its steps
      cross. (Could fail.)

usage: python -B sandbox/stage2_audit_check_look.py [N, default 8] [path of its output]
"""
from __future__ import annotations

import re
import sys
import time
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
N_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
ITS = Path(sys.argv[2]) if len(sys.argv) > 2 else (
    HERE.parent / "docs/handoffs/stage2_independent_audit_2027-01-01/stage2_independent_audit.txt")
U = (2, 1, 1)
results = []


def held(name, ok):
    results.append(bool(ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


# ----------------------------------------------------------------------------- its output, read as data
its = {}
example = None
cur = None
for line in ITS.read_bytes().decode("utf-8").splitlines():
    m = re.match(r"^(\d+) total (\d+) closed (\d+) restricted close (\d+) restricted all (\d+) crossed (\d+) "
                 r"coil (\d+) imbalance (\d+) oneonly (\d+)\s*$", line)
    if m:
        cur = int(m.group(1))
        its[cur] = {"counts": tuple(int(x) for x in m.groups()[1:])}
        continue
    m = re.match(r"^unique x840((?: \d+){7})\s*$", line)
    if m and cur is not None:
        its[cur]["sums"] = tuple(int(x) for x in m.group(1).split())
        continue
    if line.startswith(" [") and cur is not None:
        its[cur]["hands"] = {(int(a), int(b)): int(c) for a, b, c in re.findall(r"\[(\d+),(\d+)\]=(\d+)", line)}
        continue
    m = re.match(r"^crossing n=(\d+):(.*)$", line)
    if m:
        example = tuple(tuple(int(x) for x in t.split(",")) for t in re.findall(r"\(([-\d,]+)\)", m.group(2)))
print(f"its output: lengths {sorted(its)}; example ring of {len(example) if example else 0} steps read")


# ----------------------------------------------------------------------------- ours
def crosses(steps):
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


def closed_runs(n):
    seq = [U]
    seen = {(0, 0, 0)}

    def rec(pos, left):
        if left == 0:
            if pos == (0, 0, 0) and seq[-1] != T.neg(seq[0]):
                yield tuple(seq)
            return
        seen.add(pos)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(pos, w)
            if left == 1:
                if q != (0, 0, 0):
                    continue
            elif q in seen or T.dot(q, q) > 6 * (left - 1) * (left - 1):
                continue
            seq.append(w)
            yield from rec(q, left - 1)
            seq.pop()
        seen.discard(pos)

    yield from rec(U, n - 1)


NAMES = ("runs", "closing", "closing, three kinds", "three kinds", "crossing", "three in a row", "hands unequal",
         "one three alone")
SUMS = ("all", "closing", "three kinds", "crossing", "tight turn", "one color", "no handed turn")
ONCE = {"all": {3: 2, 4: 52, 5: 692, 6: 13242, 7: 223760, 8: 4124178},
        "closing": {3: 2, 4: 52, 5: 58, 6: 1976, 7: 8750, 8: 154134},
        "three kinds": {3: 2, 4: 4, 5: 0, 6: 0, 7: 0, 8: 102},
        "crossing": {3: 0, 4: 0, 5: 0, 6: 324, 7: 1110, 8: 24054}}
ok1 = ok2 = True
for n in range(3, N_MAX + 1):
    t0 = time.time()
    c = [0] * 8
    s = [0] * 7
    hands = {}
    for r in closed_runs(n):
        turns = T.turns_of(list(r))
        dots = [T.dot(v, w) for v, w in turns]
        eight = all(d in T.CODE_KINDS for d in dots)
        weight = 840 // r.count(U)
        c[0] += 1
        s[0] += weight
        c[3] += eight
        if not T.closes_as_tape(list(r)):
            continue
        hs = [T.WAY[t][2] if d == 5 else 0 for t, d in zip(turns, dots)]
        right, left = hs.count(1), hs.count(-1)
        row = any(hs[i] and hs[i] == hs[(i + 1) % n] == hs[(i + 2) % n] for i in range(n))
        cr = crosses(r)
        c[1] += 1
        c[2] += eight
        c[4] += cr
        c[5] += row
        c[6] += right != left
        c[7] += row and right + left == 3
        s[1] += weight
        s[2] += weight * eight
        s[3] += weight * cr
        s[4] += weight * (5 in dots)
        s[5] += weight * all(abs(v[0]) == 2 for v in r)
        s[6] += weight * all(d not in (5, 4, 1, -1) for d in dots)
        hands[(right, left)] = hands.get((right, left), 0) + 1
    same = (n in its and its[n]["counts"] == tuple(c) and its[n]["sums"] == tuple(s)
            and its[n]["hands"] == hands)
    ok1 &= same
    print(f"{n} steps ({time.time() - t0:.0f} s): all of its numbers are ours: {same}")
    print("    counts  " + "; ".join(f"{a} {b:,d}" for a, b in zip(NAMES, c)))
    print("    rings once each (its sums over 840)  " + "; ".join(f"{a} {b // 840:,d}" for a, b in zip(SUMS, s)))
    print("    closing runs by tight turns (right, left)  "
          + "; ".join(f"({a},{b}) {v:,d}" for (a, b), v in sorted(hands.items())))
    if n in its and not same:
        print(f"    ITS: {its[n]}")
    for i, key in enumerate(("all", "closing", "three kinds", "crossing")):
        ok2 &= s[i] % 840 == 0 and s[i] // 840 == ONCE[key][n] and (n not in its or its[n]["sums"][i] == s[i])
ok1 &= sorted(its) == list(range(3, max(its) + 1)) and (N_MAX < max(its) or max(its) == N_MAX)
held("A1", ok1)
held("A2", ok2)

pts, end = T.points_of(list(example))
ok3 = (len(example) == 6 and end == (0, 0, 0) and len(set(pts)) == len(pts) and T.closes_as_tape(list(example))
       and crosses(example))
print(f"its first crossing ring: {example}")
held("A3", ok3)
print(f"\n{sum(results)} of {len(results)} checks held. A look: it can kill, not crown.")
