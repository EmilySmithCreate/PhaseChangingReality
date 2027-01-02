"""Are an electron's three thirds its own turns? Her answer of 2 January 2027, looked at on the lattice. A look.

Her words (as typed), to our question "Is the electron's curl the triangle of three folds, or one whole
turn of tight coil with the other hand's turn all twist?": "this is interesting. it has 3 -1/3 whole turn
of tight coil with the other hand and the other hand would be -4/3 not -3/3. i would expect the coil/folds
to be turned on the twists vs it having 3 folds and 3 separate twists"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Exact: whole numbers,
fractions and numbers a + b x root 2, through `sandbox/tape24.py`. No ring beyond four steps is read.

What it takes from the record
  - her ladder: a full curl is four thirds of twist; a curl holding t thirds weighs (4 - t) squared parts;
  - a quark's curl is one whole turn of tight coil of one hand (hers, confirmed 2 January 2027);
  - the record's electron is the triangle of three folds (her working assumption of 28 December 2026);
  - a twist is a turn of the tape about its own length, in thirds of a whole turn (the tape picture);
  - a loop closes as tape only with its tight turns of the two hands equal in number (exact, the proof).

Checks, written before the run (W2 to W7 could fail; W1 and W8 are arithmetic)
  W1  Her ladder: the other hand's whole turn held all as twist is four thirds and weighs nothing, the
      neutrino's rung; three thirds leave one part, the electron. So "-4/3 not -3/3" is her ladder.
  W2  The cube has eight turns of a third (four poles, either way). Applied to a step each one is a way
      on: two tight turns (about the pole the step leans along), two folds (about the pole it lies
      across), four wide bends (the other two poles); every tight turn, fold and wide bend comes this
      way; and each moves the step's color on to another, three in a row bringing it back.
  W3  How each third of a turn shows on the tape: a fold is all bend (120 degrees) with the end not
      turned; a tight turn is a bend of 33.56 degrees and an end turn of 117.04; a wide bend is a bend
      of 99.59 and an end turn of 78.46.
  W4  A third of a turn of the tape about its own length is not one of the cube's 24 turns, on any
      step. A fold followed by such a third, taken as one turn, is not one either: its angle has cosine
      -7/8 (151.04 degrees), for every fold and either way.
  W5  The triangle has no sense of its own: a turn of the cube carries it onto itself run the other
      way. A tight turn keeps its hand under every turn of the cube and run backwards, and a mirror
      reverses it.
  W6  At a fold the cube's turn and the least turn are the same turn (so the fold is the third of a turn
      and nothing else); three of them round the triangle are one whole turn about its pole.
  W7  Every step leans along one pole, lies across one, and meets the other two alike. The triangle
      about a pole has its three steps leaning along the three other poles, one each; a whole turn of
      tight coil about a pole has its three steps lying across the three other poles, one each.
  W8  One whole turn of tight coil standing as a stretch is three tight turns joining four steps, the
      fourth the same as the first.
  W9  (added for run 2, on the fresh reader's audit of this day; arithmetic on the closing rule) Like
      thirds on one loop add to a whole number of turns for none and for three, and not for one, two
      or four. So four thirds of one sign do not close; her neutrino's four are two each way.

What no check here says: whether an electron's three thirds are its own turns. That is hers.
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


TRI = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
COIL = [(2, 1, 1), (1, 2, 1), (1, 1, 2)]
THIRDS = [m for m in T.ROTS if T.rot_order(m) == 3]


def pole_of(m):
    return [p for p in T.POLES if T.apply(m, p) == p][0]


# ----------------------------------------------------------------------------- W1
parts = {t: (4 - t) ** 2 for t in range(5)}
check("W1", parts[4] == 0 and parts[3] == 1 and parts[0] == 16,
      f"parts for 0 to 4 thirds: {[parts[t] for t in range(5)]}; all four thirds weigh nothing (the neutrino's "
      f"rung), three leave one part (the electron)")

# ----------------------------------------------------------------------------- W2
ok2 = len(THIRDS) == 8
seen = {5: set(), -3: set(), -1: set()}
for v in T.V:
    by_kind = {}
    for m in THIRDS:
        w = T.apply(m, v)
        d = T.WAY[(v, w)][0]
        lean = abs(T.dot(v, pole_of(m)))
        by_kind.setdefault(d, []).append(lean)
        seen.setdefault(d, set()).add((v, w))
        ok2 &= T.color(w) != T.color(v) and T.apply(m, T.apply(m, w)) == v
    ok2 &= sorted(by_kind) == [-3, -1, 5]
    ok2 &= by_kind[5] == [4, 4] and by_kind[-3] == [0, 0] and sorted(by_kind[-1]) == [2, 2, 2, 2]
every = {d: {(v, w) for v in T.V for w in T.V if T.WAY[(v, w)][0] == d} for d in (5, -3, -1)}
ok2 &= all(seen[d] == every[d] for d in (5, -3, -1))
check("W2", ok2,
      f"{len(THIRDS)} turns of a third; on every step 2 tight turns (pole leaned along), 2 folds (pole lain "
      f"across), 4 wide bends; they are all {len(every[5])} tight turns, {len(every[-3])} folds and "
      f"{len(every[-1])} wide bends; each changes the step's color and three in a row bring it back")

# ----------------------------------------------------------------------------- W3
def bend(d):
    return math.degrees(math.acos(d / 6))


sizes = {d: sorted({T.WAY[p][1] for p in every[d]}) for d in (5, -3, -1)}
ends = {"0": 0.0, "A": abs(T.degrees(T.Z_A)), "B": abs(T.degrees(T.Z_B))}
check("W3", sizes == {5: ["A"], -3: ["0"], -1: ["B"]},
      f"fold: bend {bend(-3):.2f}, end turn {ends['0']:.2f}; tight turn: bend {bend(5):.2f}, end turn "
      f"{ends['A']:.2f}; wide bend: bend {bend(-1):.2f}, end turn {ends['B']:.2f} (degrees)")

# ----------------------------------------------------------------------------- W4: numbers a + b x root 2
def r2mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def r2add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def twist_third(w, sign):
    """A third of a turn about step w (either way), entries as (a, b) meaning a + b x root 2."""
    s = T.skew(w)
    return tuple(
        tuple((F(-1, 2) * (i == j) + F(w[i] * w[j], 4), F(sign * s[i][j], 4)) for j in range(3))
        for i in range(3)
    )


def r2matmul(a, b):
    out = []
    for i in range(3):
        row = []
        for j in range(3):
            acc = (F(0), F(0))
            for k in range(3):
                acc = r2add(acc, r2mul(a[i][k], b[k][j]))
            row.append(acc)
        out.append(tuple(row))
    return tuple(out)


def lift(m):
    return tuple(tuple((F(x), F(0)) for x in r) for r in m)


def is_cube_turn(m):
    return all(x[1] == 0 for r in m for x in r) and tuple(tuple(x[0] for x in r) for r in m) in set(T.ROTS)


def is_rotation(m):
    mt = tuple(tuple(m[j][i] for j in range(3)) for i in range(3))
    p = r2matmul(m, mt)
    return all(p[i][j] == (F(int(i == j)), F(0)) for i in range(3) for j in range(3))


ok4 = True
traces = set()
for v in T.V:
    for sign in (1, -1):
        tw = twist_third(v, sign)
        cube = r2matmul(tw, r2matmul(tw, tw))
        ok4 &= is_rotation(tw) and cube == lift(T.IDENT) and not is_cube_turn(tw)
        moved = [(sum(tw[i][j][0] * v[j] for j in range(3)), sum(tw[i][j][1] * v[j] for j in range(3))) for i in range(3)]
        ok4 &= moved == [(F(c), F(0)) for c in v]  # it leaves its own step where it was
for (v, w) in every[-3]:
    fold = lift(T.CARRY[(v, w)])
    for sign in (1, -1):
        both = r2matmul(twist_third(w, sign), fold)
        tr = r2add(r2add(both[0][0], both[1][1]), both[2][2])
        traces.add(tr)
        ok4 &= is_rotation(both) and not is_cube_turn(both)
cosines = sorted({((tr[0] - 1) / 2, tr[1] / 2) for tr in traces})
check("W4", ok4 and cosines == [(F(-7, 8), F(0))],
      f"a third about the tape's own length is a rotation, three make a whole turn, and it is none of the "
      f"cube's 24 on any of the 24 steps; a fold and such a third as one turn: cosine {cosines[0][0]} "
      f"({math.degrees(math.acos(float(cosines[0][0]))):.2f} degrees) for all {len(every[-3])} folds, either way, "
      f"none of the cube's 24")

# ----------------------------------------------------------------------------- W5
def cyc(steps):
    n = len(steps)
    return {tuple(steps[(i + k) % n] for i in range(n)) for k in range(n)}


tri_back = [T.neg(v) for v in reversed(TRI)]
flips = [m for m in T.ROTS if tuple(T.apply(m, v) for v in TRI) in cyc(tri_back)]
tight = sorted(every[5])
keeps = all(T.WAY[(T.apply(m, v), T.apply(m, w))][2] == T.WAY[(v, w)][2] for m in T.ROTS for (v, w) in tight)
backwards = all(T.WAY[(T.neg(w), T.neg(v))][2] == T.WAY[(v, w)][2] for (v, w) in tight)


def mirror(v):
    return (-v[0], v[1], v[2])


mirrored = all(T.WAY[(mirror(v), mirror(w))][2] == -T.WAY[(v, w)][2] for (v, w) in tight)
check("W5", len(flips) == 3 and all(T.rot_order(m) == 2 for m in flips) and keeps and backwards and mirrored,
      f"{len(flips)} half turns of the cube carry the triangle onto itself run the other way; every tight turn "
      f"keeps its hand under all 24 turns and run backwards, and a mirror reverses it")

# ----------------------------------------------------------------------------- W6
same_turn = all(T.plain_fold(v, w) == tuple(tuple(F(x) for x in r) for r in T.CARRY[(v, w)]) for (v, w) in every[-3])
m1 = T.CARRY[(TRI[0], TRI[1])]
round_tri = T.matmul(T.CARRY[(TRI[2], TRI[0])], T.matmul(T.CARRY[(TRI[1], TRI[2])], m1))
one_turn = m1 == T.CARRY[(TRI[1], TRI[2])] == T.CARRY[(TRI[2], TRI[0])] and T.rot_order(m1) == 3
check("W6", same_turn and one_turn and round_tri == T.IDENT,
      f"at all {len(every[-3])} folds the cube's turn is the least turn; the triangle's three folds are one and "
      f"the same third of a turn about the pole {pole_of(m1)}, and three make a whole turn")

# ----------------------------------------------------------------------------- W7
def leans(v):
    return sorted(abs(T.dot(v, p)) for p in T.POLES)


def along(v):
    return [p for p in T.POLES if abs(T.dot(v, p)) == 4][0]


def across(v):
    return [p for p in T.POLES if T.dot(v, p) == 0][0]


ok7 = all(leans(v) == [0, 2, 2, 4] for v in T.V)
tri_pole = pole_of(m1)
coil_pole = pole_of(T.CARRY[(COIL[0], COIL[1])])
tri_along = sorted(along(v) for v in TRI)
coil_across = sorted(across(v) for v in COIL)
ok7 &= all(across(v) == tri_pole for v in TRI) and tri_along == sorted(p for p in T.POLES if p != tri_pole)
ok7 &= all(along(v) == coil_pole for v in COIL) and coil_across == sorted(p for p in T.POLES if p != coil_pole)
check("W7", ok7,
      f"every step: along one pole, across one, alike to two; the triangle lies across {tri_pole} and its steps "
      f"lean along {tri_along}; the turn of coil leans along {coil_pole} and its steps lie across {coil_across}")

# ----------------------------------------------------------------------------- W8
stretch = COIL + [COIL[0]]
ways = [T.WAY[(stretch[i], stretch[i + 1])] for i in range(3)]
check("W8", all(w[0] == 5 for w in ways) and len({w[2] for w in ways}) == 1 and stretch[3] == stretch[0],
      f"steps {stretch}: three tight turns of hand {ways[0][2]:+d} joining four steps, the fourth as the first")

# ----------------------------------------------------------------------------- W9
closing = {t: t % 3 == 0 for t in range(5)}
check("W9", [t for t in range(5) if closing[t]] == [0, 3] and (2 - 2) % 3 == 0,
      "like thirds that add to a whole number of turns: none and three; one, two and four do not. Four of "
      "one sign do not close; two each way (her neutrino) add to nothing and do")

print()
print("Where the lattice has a four beside a three (ours; a match of counts, not a reason):")
print("   four poles: a curl's three steps take one pole each of three, and the fourth is the one it goes round;")
print("   one whole turn of tight coil as a stretch: four steps joined by three tight turns.")
print("The closing rule balances three tight turns of one hand with three of the other, not four.")
print("No check here says whether an electron's three thirds are its own turns: that is hers.")
print()
print(f"{sum(held)} of {len(held)} held")
