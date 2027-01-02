"""A look (sandbox; not registered): does a loop of three steps always hold one step of each color?

Her question of 2 January 2027 (notebook, "ways of counting dark against ordinary, drawn without
counts"): "do the 3 colors together cancel? or is colorless for particles that only take up one cube of
a box and can therefore be all colors at once or color doesnt matter for them."

Objects (hers, as they stand): a step is the long diagonal of a box two cubes long, one of the 24
vectors with one part of size 2 and two of size 1; a step's color is the axis its long side lies
along (her "color as which box", 31 December 2026). A fold is a way on with dot -3.

Statements checked, all exact:
  S1  Every loop of three steps has one step of each color.
  S2  Every loop of three steps is three folds (each step meets the next with dot -3).
  S3  No loop of three steps fits in one cube: each spans two cubes along every axis.
  S4  The record's electron triangle (three_on_one_curl_look.py) is one of these loops.

This is a count of loops of three steps. It is not a count of diagonals toward the ratio of dark to
ordinary, which stays parked until she picks what to count.

Run: python -B sandbox/three_steps_color_look.py
"""
import itertools
import sys

sys.stdout.reconfigure(encoding="utf-8")

V = sorted({p for s in itertools.product((1, -1), repeat=3)
            for p in itertools.permutations((2 * s[0], s[1], s[2]))})
assert len(V) == 24


def color(v):
    return [abs(c) for c in v].index(2)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


held = 0
total = 0


def check(name, ok, detail):
    global held, total
    total += 1
    held += bool(ok)
    print(f"{name}  {'HELD' if ok else 'FAILED'}  {detail}")


loops = [(a, b, c) for a in V for b in V for c in V if all(x + y + z == 0 for x, y, z in zip(a, b, c))]
colors = sorted({tuple(sorted(color(v) for v in lp)) for lp in loops})
check("S1", colors == [(0, 1, 2)],
      f"{len(loops)} ordered loops of three steps; sets of colors found {colors}")

dots = sorted({dot(lp[i], lp[(i + 1) % 3]) for lp in loops for i in range(3)})
check("S2", dots == [-3], f"dots between a step and the next, over every loop {dots}")

spans = set()
for a, b, c in loops:
    pts = [(0, 0, 0), a, tuple(x + y for x, y in zip(a, b))]
    spans.add(tuple(max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3)))
check("S3", spans == {(2, 2, 2)}, f"extent along x, y, z over every loop {sorted(spans)}")

TRI = ((2, 1, 1), (-1, -2, 1), (-1, 1, -2))
check("S4", TRI in loops, f"the triangle {TRI}, points (0, 0, 0), (2, 1, 1), (1, -1, 2)")

print(f"\n{held} of {total} held")
