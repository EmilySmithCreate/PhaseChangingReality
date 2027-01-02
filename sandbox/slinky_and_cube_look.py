"""How big a proton is with its coils pulled straight; and an electron's three steps in a single cube. A
look (sandbox).

Her words of 2 January 2027 (as typed), the first beside our line "No point of a closed loop is ever
farther from the loop's middle than a quarter of its length", the second beside "takes its three steps
from three boxes, one along each of x, y and z":
  "-> i dont understand: so its got ~130 coils, half of each hand. how big would the proton be if those
  slinky's fully stretched out?"
  "-> but consider an electron, yes the steps are from 3 boxes, 3 colors, but compressed we can think of
  them being in a single cube of no color/all the 3 colors"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). The lattice is read
from `tape24.py`, her 24 ways on; K1, K5 and K6 are exact; K2 to K4 are arithmetic on the record's
numbers: a coil 6.9315 MeV, 134.30 coils in a proton (a fit), print's pull 0.8 to 1.0 GeV per fm (the
page's figure 0.18 GeV squared), the measured charge radius 0.8409 fm.

Checks, written before the run
  K1  exact: a whole turn of tight coil is three steps, each the square root of 6 long, and it moves
      4 root 3 along its corner line: wound, a coil is already 2 root 2 over 3 (0.943) of its tape's
      length, so pulling it straight adds 6 in 100
  K2  the tape in one coil at print's pull: 0.007 to 0.009 fm; in 134.3 coils 0.93 to 1.16 fm; in each
      of two slinkies of 67, one of each hand, 0.47 to 0.58 fm
  K3  pulled out as far as a closed loop goes, the tape runs out along one slinky and back along the
      other: half the tape from end to end, 0.47 to 0.58 fm, and each end a quarter of the tape from
      the middle, 0.23 to 0.29 fm; the charge is measured, on average, 0.84 fm from the middle
  K4  coils the measured size would need at this length of tape per coil: 336 to 420 pulled straight
      out and back, 610 to 762 as a round ring, against 134
  K5  exact: an electron's loop in the record, the triangle of three folds: its three points fit in a
      cube two units on a side; its three boxes, one lying along each of x, y and z, sit inside that
      cube, meet face to face in pairs and fill six of its eight unit cubes; the two left over are
      opposite corners, on the corner-to-corner line that is the triangle's own axis; the triangle's
      middle is the cube's middle, a point of the lattice; a third of a turn about that line carries
      each step, and each box, to the next
  K6  exact: what else fits in one such cube: of the closed runs of two to six steps from one first
      step, count those whose points fit in a cube two units on a side, and the step colors they use;
      a whole turn of tight coil does not fit

usage: python -B sandbox/slinky_and_cube_look.py
"""
from __future__ import annotations

import itertools
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

HBARC = 197.3269804
M_P = 938.27208816
R_P = 0.8409
COIL = 6.9315                # MeV
COILS = 134.30
PULLS = (800.0, 180000.0 / HBARC, 1000.0)   # MeV per fm

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def axis_of(step):
    return "xyz"[[abs(c) for c in step].index(2)]


def points(steps):
    pts = [(0, 0, 0)]
    for v in steps[:-1]:
        pts.append(T.add(pts[-1], v))
    return pts


def span(pts):
    return tuple(max(p[k] for p in pts) - min(p[k] for p in pts) for k in range(3))


# K1
coil = [(2, 1, 1), (1, 2, 1), (1, 1, 2)]
net = tuple(sum(v[k] for v in coil) for k in range(3))
tape2 = 9 * 6                 # (3 root 6) squared
along2 = sum(c * c for c in net)   # (4 root 3) squared
ratio2 = F(along2, tape2)
check("K1", net == (4, 4, 4) and all(T.dot(coil[i], coil[(i + 1) % 3]) == 5 for i in range(3)) and ratio2 == F(8, 9),
      f"three steps, tape {math.sqrt(tape2):.3f} units, moved {math.sqrt(along2):.3f} along the corner line: "
      + f"{math.sqrt(ratio2):.4f} of the tape (its square is {ratio2}); pulled straight it is "
      + f"{100 * (1 / math.sqrt(ratio2) - 1):.1f} in 100 longer")

# K2
per_coil = [COIL / p for p in PULLS]
tape = [COILS * x for x in per_coil]
each = [67 * x for x in per_coil]
check("K2", all(0.0069 <= x <= 0.0087 for x in per_coil) and all(0.93 <= x <= 1.17 for x in tape),
      "tape in one coil: " + ", ".join(f"{x:.4f}" for x in per_coil) + " fm; in 134.3 coils: "
      + ", ".join(f"{x:.2f}" for x in tape) + " fm; in each slinky of 67: " + ", ".join(f"{x:.2f}" for x in each) + " fm")

# K3
end_to_end = [x / 2 for x in tape]
from_middle = [x / 4 for x in tape]
check("K3", all(0.46 <= x <= 0.59 for x in end_to_end) and all(x < R_P / 2.8 for x in from_middle),
      "pulled out as a loop: " + ", ".join(f"{x:.2f}" for x in end_to_end) + " fm end to end, each end "
      + ", ".join(f"{x:.2f}" for x in from_middle) + f" fm from the middle; measured, the charge sits {R_P} fm"
      + " from the middle on average; cut open into one line (which a loop is not) it would be "
      + ", ".join(f"{x:.2f}" for x in tape) + " fm long")

# K4
need_line = [math.sqrt(12) * R_P / x for x in per_coil]
need_ring = [2 * math.pi * R_P / x for x in per_coil]
check("K4", all(330 <= x <= 425 for x in need_line) and all(605 <= x <= 765 for x in need_ring),
      "coils needed for the measured size: " + ", ".join(f"{x:.0f}" for x in need_line)
      + " pulled straight out and back, " + ", ".join(f"{x:.0f}" for x in need_ring) + " as a round ring; the fit has 134")

# K5
tri = [(1, 1, 2), (1, -2, -1), (-2, 1, -1)]
pts = points(tri)
lo = tuple(min(p[k] for p in pts) for k in range(3))
boxes = []
for a, v in zip(pts, tri):
    b = T.add(a, v)
    boxes.append(tuple((min(a[k], b[k]), max(a[k], b[k])) for k in range(3)))
units = set(itertools.product(range(2), repeat=3))
filled = []
for box in boxes:
    cells = {c for c in units if all(box[k][0] <= lo[k] + c[k] and lo[k] + c[k] + 1 <= box[k][1] for k in range(3))}
    filled.append(cells)
covered = set().union(*filled)
left = sorted(units - covered)
touch = []
for i in range(3):
    a, b = boxes[i], boxes[(i + 1) % 3]
    overlap = [min(a[k][1], b[k][1]) - max(a[k][0], b[k][0]) for k in range(3)]
    touch.append(sorted(overlap))
normal = T.cross(tri[0], tri[1])
middle = tuple(F(sum(p[k] for p in pts), 3) for k in range(3))
cube_middle = tuple(F(lo[k] + 1) for k in range(3))
third = None
for m in T.ROTS:
    if all(T.apply(m, tri[i]) == tri[(i + 1) % 3] for i in range(3)):
        third = m
ok5 = (span(pts) == (2, 2, 2) and sorted(axis_of(v) for v in tri) == ["x", "y", "z"]
       and all(len(c) == 2 for c in filled) and len(covered) == 6 and len(left) == 2
       and all(left[0][k] != left[1][k] for k in range(3)) and all(t == [0, 1, 1] for t in touch)
       and middle == cube_middle and all(m.denominator == 1 for m in middle) and third is not None
       and T.rot_order(third) == 3
       and abs(T.dot(normal, tuple(left[1][k] - left[0][k] for k in range(3)))) == sum(abs(c) for c in normal))
check("K5", ok5,
      f"points {pts} span {span(pts)}; boxes along {[axis_of(v) for v in tri]}; unit cubes filled"
      + f" {len(covered)} of 8, left {left}; each pair of boxes meets on a face; the triangle's middle"
      + f" {tuple(str(m) for m in middle)} is the cube's middle; its axis is along {normal}; a third of a"
      + " turn about it carries each step to the next")

# K6
first = T.V[0]
ways = set(T.V)
table = {}
for n in range(2, 7):
    fit, total, colors = 0, 0, set()
    for mid in itertools.product(T.V, repeat=n - 2):
        s = first
        for v in mid:
            s = T.add(s, v)
        last = T.neg(s)
        if last not in ways:
            continue
        total += 1
        steps = (first,) + mid + (last,)
        if max(span(points(steps))) <= 2:
            fit += 1
            colors.add("".join(sorted({axis_of(v) for v in steps})))
    table[n] = (fit, total, sorted(colors))
coil_span = span(points(coil + [(0, 0, 0)])[:4] + [T.add(T.add(coil[0], coil[1]), coil[2])])
check("K6", table[3][0] == table[3][1] and table[2][0] == 1 and max(coil_span) > 2,
      "closed runs that fit in one cube two units on a side, of all from one first step: "
      + "; ".join(f"{n} steps: {fit} of {total}, step colors {colors}" for n, (fit, total, colors) in table.items())
      + f"; a whole turn of tight coil spans {coil_span} and does not fit")

print(f"\n{sum(held)} of {len(held)} checks held")
