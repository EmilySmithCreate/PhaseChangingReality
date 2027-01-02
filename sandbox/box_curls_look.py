"""Four curls on one box's four long diagonals, against matter staying in the box it is born in. A look
(sandbox).

Her words of 2 January 2027 (as typed), under the caption of the page's drawing of hydrogen on one box:
  "so what if each of the 4 diagonals makes a curl and antitwist or an anticurl and a twist. that
  contradicts the idea in the start of the universe matter had to stay inside the box it is born with."

The idea it is set against, hers of the same day (notebook): "one curl perhaps takes the space of one
box", "if each box forms independently, this works and makes sense. matter being able to leave its
box comes later, one light can travel and leaves boxes open", and of 1 January, "the steps are
compacted by the energy that cannot escape ther box".

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Whole numbers; the
lattice is read from `tape24.py`, her 24 ways on.

Checks, written before the run
  X1  a box two cubes long has 8 corners and 4 long diagonals; each corner lies on exactly one of
      them; two join black points and two join white; each is one of her 24 ways on; all four cross
      at the middle of the box, which is not a point
  X2  so one box's long diagonals never join end to end: the only closed runs that stay on them go
      out and back along a single diagonal (every closed run of up to six steps is tried)
  X3  a curl as the record draws it does not fit in one box: the three steps of a whole turn of
      tight coil are the long diagonals of three different boxes, one lying along each of x, y and
      z; so are the three steps of the triangle of three folds
  X4  her what-if on one box, by her bookkeeping: four curls, two of each sign (two black diagonals,
      two white), holding twists of +2, +2, -1 and -3 thirds: the twists add to nothing, and the
      thirds are four each way, so matter and antimatter come out equal
  X5  what the what-if leaves outside the box: on her ledger a proton is 134 coils and a box has
      four long diagonals

usage: python -B sandbox/box_curls_look.py
"""
from __future__ import annotations

import itertools
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def black(p):
    return sum(p) % 2 == 0


# X1: the box with corners (0..1, 0..1, 0..2)
corners = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 2)]
diagonals = []
for a, b in itertools.combinations(corners, 2):
    step = tuple(b[k] - a[k] for k in range(3))
    if all(step[k] != 0 for k in range(3)):
        diagonals.append((a, b, step))
on = {c: sum(1 for a, b, _ in diagonals if c in (a, b)) for c in corners}
colors = sorted("black" if black(a) else "white" for a, b, _ in diagonals)
same_color = all(black(a) == black(b) for a, b, _ in diagonals)
are_ways = all(step in T.V for _, _, step in diagonals)
middles = {tuple(F(a[k] + b[k], 2) for k in range(3)) for a, b, _ in diagonals}
middle = next(iter(middles))
check("X1", len(corners) == 8 and len(diagonals) == 4 and set(on.values()) == {1} and same_color
      and colors == ["black", "black", "white", "white"] and are_ways and len(middles) == 1
      and any(v.denominator != 1 for v in middle),
      f"{len(diagonals)} long diagonals, each corner on {set(on.values())} of them; colors {colors};"
      + f" steps {[s for _, _, s in diagonals]}; all cross at {tuple(str(v) for v in middle)}")

# X2: closed runs that stay on this box's long diagonals
ends = {}
for a, b, _ in diagonals:
    ends[a], ends[b] = b, a
found = set()
for start in corners:
    for n in range(2, 7):
        at, path = start, [start]
        for _ in range(n):
            at = ends[at]            # the one long diagonal at this corner
            path.append(at)
        if at == start:
            found.add((n, frozenset(path)))
kinds = sorted({(n, len(pts)) for n, pts in found})
v = diagonals[0][2]
back = (v, T.neg(v))
try:
    closes = T.closes_as_tape(back)
except Exception as err:             # the module may not define a fold straight back
    closes = f"not defined ({type(err).__name__})"
check("X2", all(pts == 2 for _, pts in kinds) and {n for n, _ in kinds} == {2, 4, 6},
      f"closed runs on one box's long diagonals, as (steps, points visited): {kinds}: out and back only;"
      + f" the lattice module on a run out and back closing as tape: {closes}")

# X3: the boxes a curl's steps belong to
def long_axis(step):
    return "xyz"[[abs(c) for c in step].index(2)]


coil = [(2, 1, 1), (1, 2, 1), (1, 1, 2)]
tri = [(1, 1, 2), (1, -2, -1), (-2, 1, -1)]
ok3 = (all(s in T.V for s in coil + tri) and all(T.dot(coil[i], coil[(i + 1) % 3]) == 5 for i in range(3))
       and all(T.dot(tri[i], tri[(i + 1) % 3]) == -3 for i in range(3))
       and tuple(sum(s[k] for s in tri) for k in range(3)) == (0, 0, 0)
       and sorted(long_axis(s) for s in coil) == ["x", "y", "z"] and sorted(long_axis(s) for s in tri) == ["x", "y", "z"])
check("X3", ok3, "a whole turn of tight coil takes boxes lying along " + ", ".join(long_axis(s) for s in coil)
      + "; the triangle of three folds takes boxes lying along " + ", ".join(long_axis(s) for s in tri)
      + ": three boxes each, never one")

# X4: her what-if by her bookkeeping
twists = {"up": 2, "up ": 2, "down": -1, "electron": -3}
curl_signs = {k: (-1 if t > 0 else 1) for k, t in twists.items()}
plus = sum(t for t in twists.values() if t > 0)
minus = -sum(t for t in twists.values() if t < 0)
check("X4", sum(twists.values()) == 0 and sum(curl_signs.values()) == 0 and plus == minus == 4,
      f"twists {list(twists.values())} add to {sum(twists.values())}; curls {list(curl_signs.values())} add to"
      + f" {sum(curl_signs.values())}; thirds of twist {plus} one way and {minus} the other")

# X5
coils = 134.30
check("X5", coils / len(diagonals) > 30,
      f"a proton's {coils} coils against {len(diagonals)} long diagonals: {coils / len(diagonals):.0f} coils"
      + " for each diagonal that are not in the box")

print(f"\n{sum(held)} of {len(held)} checks held")
