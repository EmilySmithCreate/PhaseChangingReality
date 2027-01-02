"""A look (sandbox; not registered; ours, unaudited): the two counts she picked, dark against ordinary.

Her words of 2 January 2027 (notebook, "antimatter is made where space opens; her picks for the
count"). On 2 January she asked: "draw me a few options, dont tell the counts, I will tell you witch
to count and why." Four were drawn (A to D) with three ways of weighing. Her picks, the same day:

    "B. The same, with the wall between the two cubes left out. D. From one point. Dark is the face
    diagonals that leave it; ordinary is the box diagonals that leave it. This is the same ratio as
    sharing out all of space.
    a box is the minimum growth area: 2 points are always added at a time, a black and a white, which
    forms its part of a new box."

    "each counts as one"

She also picked the weighing by the twist each diagonal holds, with a rule of hers for the face
("1/2 twist is full face diagonal curl, ..."). That rule is not turned into parts here: it reads more
than one way, and she is asked which before anything is counted with it.

What is counted here, and nothing else:
  B  One box of two cubes. Dark: the two diagonals of every unit square on the outside of the box, the
     wall between the cubes left out. Ordinary: the long diagonals of the box.
  D  From one point. Dark: the face diagonals that leave it. Ordinary: the box diagonals (the steps)
     that leave it.
Each diagonal counts as one. Options A and C were not picked and are not counted. A diagonal is taken
from the positions of its two ends, and only diagonals that join two points of one color are counted
(her "only same color diagonals matter").

Checks written before the first run:
  K1  the box's outside is ten unit squares and the wall is an eleventh; each square has two
      diagonals, one joining black points and one joining white points
  K2  the box has four long diagonals, two joining black points and two joining white points
  K3  from one point, twelve face diagonals and twenty-four steps leave, every one to a point of the
      same color
  K4  "the same ratio as sharing out all of space": on a closed block of side 4 and of side 6, all
      face diagonals against all long diagonals of all boxes is the ratio of D; and every step is the
      long diagonal of exactly one box

Run 1 (kept, `sandbox/out/dark_ordinary_count_look_run1.txt`): K1 to K3 held; K4 DID NOT HOLD at
side 4 and held at side 6. The miss was the check's, not the count's: on a closed block of side 4
two steps that differ only in the sign of their long part (2 and -2) end on the same point, so pairs
of diagonals were counted as one. Run 2 uses sides 6 and 8, where no two steps from a point end on
the same point (checked in K4 itself). The two counts she picked were the same in both runs.

The measured figure, for scale only (general knowledge, to verify; Planck 2018, the two densities
0.1200 +- 0.0012 and 0.02237 +- 0.00015): 5.36, known to about one part in a hundred. A close number
is not a result (rule 13).

Run: python -B sandbox/dark_ordinary_count_look.py
"""
import itertools
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


def color(p):
    return sum(p) % 2          # 0 and 1: the two colors of points; a link joins 0 to 1


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


# ---------------------------------------------------------------- B: one box of two cubes
BOX = (2, 1, 1)                 # two cubes along x
squares = []                    # (axis the square faces, its four corners, is it the wall)
for axis in range(3):
    others = [a for a in range(3) if a != axis]
    for level in range(BOX[axis] + 1):
        for i in range(BOX[others[0]]):
            for j in range(BOX[others[1]]):
                corners = []
                for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    p = [0, 0, 0]
                    p[axis] = level
                    p[others[0]] = i + di
                    p[others[1]] = j + dj
                    corners.append(tuple(p))
                inside = 0 < level < BOX[axis]
                squares.append((axis, corners, inside))
outside = [s for s in squares if not s[2]]
walls = [s for s in squares if s[2]]


def diagonals(corners):
    return [frozenset((corners[0], corners[2])), frozenset((corners[1], corners[3]))]


face_diags = [d for _, corners, _ in outside for d in diagonals(corners)]
one_of_each = all(sorted(color(next(iter(d))) for d in diagonals(c)) == [0, 1] for _, c, _ in squares)
same_color = all(len({color(p) for p in d}) == 1 for d in face_diags)
check("K1", len(outside) == 10 and len(walls) == 1 and one_of_each and same_color
      and len(set(face_diags)) == len(face_diags),
      f"{len(outside)} unit squares outside, {len(walls)} wall; {len(face_diags)} face diagonals, all different, "
      f"{sum(color(next(iter(d))) == 0 for d in face_diags)} joining points of one color and "
      f"{sum(color(next(iter(d))) == 1 for d in face_diags)} of the other")

pts = [p for p in itertools.product(range(3), range(2), range(2))]
long_diags = {frozenset((p, q)) for p in pts for q in pts
              if sorted(abs(a - b) for a, b in zip(p, q)) == [1, 1, 2]}
ld_colors = sorted(color(next(iter(d))) for d in long_diags)
check("K2", len(long_diags) == 4 and ld_colors == [0, 0, 1, 1]
      and all(len({color(p) for p in d}) == 1 for d in long_diags),
      f"{len(long_diags)} long diagonals; colors of their ends {ld_colors}")

b_dark, b_ord = len(face_diags), len(long_diags)

# ---------------------------------------------------------------- D: from one point
FACE = sorted({p for s in itertools.product((1, -1), repeat=2)
               for p in itertools.permutations((s[0], s[1], 0))})
STEP = sorted({p for s in itertools.product((1, -1), repeat=3)
               for p in itertools.permutations((2 * s[0], s[1], s[2]))})
check("K3", len(FACE) == 12 and len(STEP) == 24 and all(color(v) == 0 for v in FACE + STEP),
      f"{len(FACE)} face diagonals and {len(STEP)} steps leave a point; every one ends on the point's own color")
d_dark, d_ord = len(FACE), len(STEP)

# ---------------------------------------------------------------- all of space, on a closed block
ok4 = True
notes = []
for L in (6, 8):
    allp = list(itertools.product(range(L), repeat=3))

    def wrap(p):
        return tuple(c % L for c in p)

    # the block is large enough: no two diagonals from one point end on the same point
    origin = (0, 0, 0)
    if len({wrap(v) for v in STEP}) != len(STEP) or len({wrap(v) for v in FACE}) != len(FACE):
        ok4 = False
        notes.append(f"side {L} is too small")
        continue

    faces_all = {frozenset((p, wrap(add(p, v)))) for p in allp for v in FACE}
    steps_all = {frozenset((p, wrap(add(p, v)))) for p in allp for v in STEP}
    # every box: a corner and a direction for its long side; its four long diagonals
    owners = {}
    boxes = 0
    for p in allp:
        for axis in range(3):
            boxes += 1
            others = [a for a in range(3) if a != axis]
            for s1, s2 in itertools.product((0, 1), repeat=2):
                a = list(p)
                a[others[0]] += s1
                a[others[1]] += s2
                b = list(p)
                b[axis] += 2
                b[others[0]] += 1 - s1
                b[others[1]] += 1 - s2
                d = frozenset((wrap(a), wrap(b)))
                owners[d] = owners.get(d, 0) + 1
    ratio = Fraction(len(faces_all), len(steps_all))
    good = (ratio == Fraction(d_dark, d_ord) and set(owners) == steps_all and set(owners.values()) == {1}
            and len(owners) == 4 * boxes)
    ok4 = ok4 and good
    notes.append(f"side {L}: {len(faces_all)} face diagonals, {len(steps_all)} long diagonals in {boxes} boxes, "
                 f"ratio {ratio}")
check("K4", ok4, "; ".join(notes) + "; every step is the long diagonal of exactly one box")

# ---------------------------------------------------------------- the counts she picked
MEASURED, ERR = 5.36, 0.07
print()
print("The counts she picked, each diagonal counting as one:")
for name, dark, ordn in (("B, one box, outside faces", b_dark, b_ord), ("D, from one point", d_dark, d_ord)):
    r = Fraction(dark, ordn)
    print(f"  {name}: dark {dark} against ordinary {ordn}; dark to ordinary {r} = {float(r):.3f}; "
          f"the measured {MEASURED} is {MEASURED / float(r):.2f} times it")
print(f"  B and D differ by a factor of {Fraction(b_dark, b_ord) / Fraction(d_dark, d_ord)}.")
print(f"  B is {100 * (MEASURED - b_dark / b_ord) / MEASURED:.1f}% under the measured figure, "
      f"{(MEASURED - b_dark / b_ord) / ERR:.1f} times its error of about {ERR} (the error is from memory, to verify).")
print(f"\n{sum(held)} of {len(held)} checks held")
