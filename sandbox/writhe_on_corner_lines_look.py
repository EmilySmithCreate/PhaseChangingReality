"""31 December 2026 (UTC): the writhe of rings whose steps are the cube's corner-to-corner lines

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed): "Does the point that I bring in match public physics? It seems
pretty straightforward so I'm sure somebody else had thought of it. What about those braided ribbon guys?"

WHY. `turning_is_writhe_look.py` found that on her box diagonals the turn by which the plain folds bring
the tape back is the published writhe, up to whole turns. A search of this day turned up a published
statement about a neighboring lattice (seen in a search excerpt only; E. J. Janse van Rensburg and
A. Rechnitzer, "Minimal knotted polygons in cubic lattices", arXiv:1107.2162): on the body-centered cubic
lattice, whose steps are the eight corner-to-corner lines (+-1, +-1, +-1), twelve times the writhe of a
ring is a whole number. If so, a writhe a third away from a whole number is not ruled out there, where on
her box diagonals it never happens (the closing proof). This look does two things: it sets our way of
working the writhe against a published statement (rule 2), and it finds out whether a third occurs.

CHECK, written before the run
  B1  Reproduce the published statement: for every ring of up to N steps on the corner-to-corner lines,
      twelve times the writhe is a whole number, to 1e-7. (Could fail: the excerpt may be misread, or the
      code wrong.)
  Counts with no guess: how many rings have each value of the writhe's part of a turn; whether any ring's
  writhe is a third or two thirds away from a whole number, and the smallest such ring if there is one.

The writhe is worked as in `turning_is_writhe_look.py` (the sum over pairs of steps of a solid angle, with
the sign that look found against Gauss's double sum). Argument: N (default 10; about a minute).
"""
import collections
import itertools
import math
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
TOL = 1e-7
STEPS = list(itertools.product((1, -1), repeat=3))
U = (1, 1, 1)


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def norm(a):
    return math.sqrt(dot(a, a))


def tri(a, b, c):
    la, lb, lc = norm(a), norm(b), norm(c)
    return 2 * math.atan2(dot(a, cross(b, c)), la * lb * lc + dot(a, b) * lc + dot(b, c) * la + dot(c, a) * lb)


def writhe(pts):
    n = len(pts)
    tot = 0.0
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            p1, p2, p3, p4 = pts[i], pts[(i + 1) % n], pts[j], pts[(j + 1) % n]
            a, b, c, d = sub(p3, p1), sub(p4, p1), sub(p4, p2), sub(p3, p2)
            tot += tri(a, b, c) + tri(a, c, d)
    return -tot / (2 * math.pi)


def rings(n):
    """Closed runs of n steps from the origin, first step U, never straight back, no point twice."""
    seq = [U]
    pts = [(0, 0, 0), U]
    seen = {(0, 0, 0), U}

    def rec():
        left = n - len(seq)
        p = pts[-1]
        if left == 0:
            if p == (0, 0, 0):
                yield tuple(seq), tuple(pts[:-1])
            return
        for w in STEPS:
            q = add(p, w)
            if max(abs(q[0]), abs(q[1]), abs(q[2])) > left - 1:
                continue
            if q == (0, 0, 0):
                if left != 1:
                    continue
            elif q in seen:
                continue
            seq.append(w)
            pts.append(q)
            seen.add(q)
            yield from rec()
            seq.pop()
            pts.pop()
            seen.discard(q)

    yield from rec()


print("B1  rings on the cube's corner-to-corner lines: twelve times the writhe")
print("  steps     rings   12 x writhe whole   a third or two thirds off   largest |writhe|   twelfths of a turn left over: how many rings")
ok = True
first_third = None
for n in range(4, NMAX + 1, 2):
    t0 = time.time()
    count = whole12 = third = 0
    big = 0.0
    parts = collections.Counter()
    for steps, pts in rings(n):
        count += 1
        wr = writhe(pts)
        big = max(big, abs(wr))
        x = 12 * wr
        if abs(x - round(x)) < TOL:
            whole12 += 1
            k = round(x) % 12
            parts[k] += 1
            if k in (4, 8):
                third += 1
                if first_third is None:
                    first_third = (steps, wr)
    ok &= whole12 == count
    print(f"  {n:5d}   {count:7,d}   {whole12:17,d}   {third:25,d}   {big:16.4f}   "
          + ", ".join(f"{k}: {v:,d}" for k, v in sorted(parts.items())) + f"   ({time.time() - t0:.0f} s)", flush=True)
print(f"  B1: {'held' if ok else 'FAILED'}")
if first_third:
    print(f"      the first ring found a third or two thirds off: writhe {first_third[1]:+.6f}, steps {first_third[0]}")
else:
    print("      no ring found with a writhe a third or two thirds away from a whole number")
print()
print(f"{int(ok)} of 1 checks held. A look: it can kill, not crown.")
