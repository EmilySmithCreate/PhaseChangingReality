"""Her question of 23 December 2026: "Why 6 become three not 6 become 1? Then maybe 0?" (sandbox look)

In the one-cube closure (sandbox/one_cube_closure_look.py, the same quarter-turn screw on all three pairs of
faces) the hole's six black face diagonals become three, and each of the three is a link that leaves the one
merged black point and comes back to it: a loop. This look asks of those three loops, exactly: can one be shrunk
away by sliding it across the pieces of space? Can two together, or all three together? The count is done in
whole numbers modulo 2 (a loop gone round twice counts as nothing), which is enough here because the fill run's
E7 found every unshrinkable loop of this space closes up after twice round.

Expectations, written before running (ours):
L1. Each face of the hole is joined to exactly one other face and carries one black diagonal, so six become
    three in every closure that fits (seen: all 106). They cannot become one by the join alone.
L2. None of the three loops shrinks by itself.
L3 (a guess). The three are the three different kinds of unshrinkable loop this space has (it has two
    independent kinds, so three in all counting their combination): then no two together shrink, and all
    three together do. So in the loop count: 6 become 3, the 3 are worth 2, and any one gone round twice is 0.
L4 (a description). The four black-to-white links: out along one and back along another is a loop; which of
    those shrink.
Fails: L2 if a single loop shrinks; L3 if a pair shrinks or the three together do not.
"""
import itertools as I
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from one_cube_closure_look import Complex, screw, col  # noqa: E402

OUT = Path(__file__).resolve().parent / "out" / "hole_loops_look_2026-12-23.txt"
n = 2
while OUT.exists():
    OUT = OUT.with_name("hole_loops_look_2026-12-23_run%d.txt" % n)
    n += 1
lines = []


def say(t):
    print(t, flush=True)
    lines.append(t)
    OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


K = Complex(1, [screw(i, 1) for i in range(3)])
ne = len(K.eid)
# every triangle (one of each class) as a set of its three links, modulo 2, held as a whole number's bits
basis = {}


def reduce(v):
    while v:
        h = v.bit_length() - 1
        if h not in basis:
            return v
        v ^= basis[h]
    return 0


seen = set()
for t in K.tets:
    for tr in I.combinations(t, 3):
        r = K.T.f(frozenset(tr))
        if r in seen:
            continue
        seen.add(r)
        v = 0
        for a, b in I.combinations(tr, 2):
            v ^= 1 << K.eid[K.E.f(frozenset((a, b)))]
        v = reduce(v)
        if v:
            basis[v.bit_length() - 1] = v
say("space: %d links, %d triangles; rank of the triangles' edges modulo 2: %d" % (ne, len(seen), len(basis)))
hv = list(I.product((0, 1), repeat=3))
diag = sorted({K.eid[K.E.f(frozenset((a, b)))] for a in hv for b in hv if a < b and col(a) == 0 and col(b) == 0})
edge = sorted({K.eid[K.E.f(frozenset((a, b)))] for a in hv for b in hv if a < b and col(a) != col(b) and sum(x != y for x, y in zip(a, b)) == 1})
say("L1 joined face diagonals: %d classes; joined cube edges: %d classes" % (len(diag), len(edge)))
shr = lambda ids: reduce(sum(1 << i for i in ids)) == 0
single = [shr([d]) for d in diag]
pairs = [shr([a, b]) for a, b in I.combinations(diag, 2)]
triple = shr(diag)
say("L2 does one loop shrink by itself? %s" % single)
say("L3 do two together shrink? %s ; do all three together shrink? %s" % (pairs, triple))
say("L2 " + ("HELD" if not any(single) else "FAILED"))
say("L3 " + ("HELD" if (not any(pairs) and triple) else "FAILED"))
say("L4 out along one black-to-white link and back along another: shrinks? " + str({(i, j): shr([a, b]) for (i, a), (j, b) in I.combinations(enumerate(edge), 2)}))
for i, d in enumerate(diag):
    eq = [(j, k) for (j, a), (k, b) in I.combinations(enumerate(edge), 2) if shr([d, a, b])]
    say("   face-diagonal loop %d is the same kind as going out and back along links %s" % (i, eq))
say("written " + OUT.name)
