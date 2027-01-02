"""31 December 2026 (UTC): three thirds of a turn round one pole: the triangle, the wide spiral, the tight coil

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

WHY. Two statements of hers stand side by side. 28 December, a working assumption: three folds make one
curl (the record's ring for an electron is the triangle of three folds, which holds no tight turn). 31
December, of a loop with one whole turn of tight coil of one hand on a quark's half and one of the other
hand on its antiquark's half: "that is two curls one for each". We had first read the second as what every
curl is, and that was wrong about the electron (notebook, 31 December).

WHAT IS LOOKED AT. On the handover's eight ways on, each is the last step turned a third of the way round
one of the cube's four corner lines, the poles (the geometry handover, G-4). Three in a row round one pole,
the same way, bring the step back: one whole turn round that pole.

CHECK, written before the run (worked by hand for one step first)
  P1  For every step, every pole and both ways round: the three turns are of one kind, the step comes back,
      and the kind goes by how the step lies to the pole. Across it (step . pole = 0): three folds, and the
      path closes on itself, the triangle. Along it (4): three tight turns, one turn of tight coil, moving
      the path by (4, 4, 4). Between (2): three wide bends, moving it by (2, 2, 2). (Could fail.)

WHAT IT DOES NOT SAY. That a curl IS one whole turn round a pole: that is ours, asked of her, and hers to
say. What the spiral of wide bends is. What a triangle without twist weighs.
"""
import collections
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

EXPECT = {0: (-3, (0, 0, 0)), 2: (-1, (2, 2, 2)), 4: (5, (4, 4, 4))}
seen = collections.Counter()
ok = True
for p in T.POLES:
    thirds = [m for m in T.ROTS if T.apply(m, p) == p and m != T.IDENT]
    ok &= len(thirds) == 2
    for v in T.V:
        for m in thirds:
            w = T.apply(m, v)
            x = T.apply(m, w)
            kind = T.WAY[(v, w)][0]
            moved = tuple(sorted(abs(c) for c in T.add(T.add(v, w), x)))
            lies = abs(T.dot(v, p))
            seen[(lies, kind, moved)] += 1
            ok &= T.apply(m, x) == v and T.WAY[(w, x)][0] == kind and T.WAY[(x, v)][0] == kind
            ok &= EXPECT.get(lies) == (kind, moved)
print("P1  three thirds of a turn round one pole, the same way")
print("    step . pole   the three turns   the path is moved by   cases")
for (lies, kind, moved), n in sorted(seen.items()):
    print(f"    {lies:11d}   {T.KIND_NAME[kind]:15s}   {str(moved):20s}   {n}")
print(f"  P1: {'held' if ok else 'FAILED'}")
print()
print(f"{int(ok)} of 1 checks held. A look: it can kill, not crown.")
