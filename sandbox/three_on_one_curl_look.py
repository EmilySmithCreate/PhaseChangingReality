"""Why three like twists can sit on one curl: her idea of 2 January 2027, looked at on the lattice. A look.

Her words (as typed): "we need to explain why only an electorn can have 3 twists on one curl (if we
havent). I think it has to do with versions and an electron average ofver three versions (or sets of
versions) of different quark colors, and it is over versions that the twist closes, but thinks that need
to catch a twist to do, spin and charge(a non spinning particle can't have charge can it?)"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Exact: whole numbers
and the cube's 24 rotations, through `sandbox/tape24.py`. No ring beyond three steps is read.

What it takes from the record
  - a quark's curl is one whole turn of tight coil of one hand (hers, confirmed 2 January 2027): three
    tight turns, so three steps;
  - the record's electron is the triangle of three folds, and three folds make one curl (her working
    assumption of 28 December 2026);
  - the color of a step is the axis its box lies along (her leaning);
  - twist in thirds; a loop closes as tape when its thirds add to a multiple of three (exact, the
    closing proof; the triangle and a whole turn of coil bring the tape's end back unturned or are
    part of a loop that does);
  - her ladder: a curl holding t thirds weighs (4 - t) squared parts.

Checks, written before the run (S1, S2 and S6 could fail)
  S1  The triangle of three folds has one step of each color, and one rotation of the cube, a third of
      a turn about the triangle's own pole, carries step 1 to step 2 to step 3 to step 1.
  S2  One whole turn of tight coil has one step of each color, and a third of a turn about its pole
      carries each step to the next.
  S3  Like thirds laid on the three steps of a curl, none or one to a step: 1, 3, 3 and 1 ways for 0,
      1, 2 and 3 thirds. The third of a turn of S1 and S2 leaves a layout as it was only for 0 and for
      3; the layouts of 1 and of 2 thirds come in threes, one for each color left odd.
  S4  The thirds on one curl add to a multiple of three only for 0 and for 3. So "closes by itself"
      and "looks the same from all three colors" pick the same two curls: the bare coil and the curl
      with three like thirds.
  S5  With thirds of either sign, none or one to a step: 27 layouts; 3 unchanged by the turn (none,
      three of one sign, three of the other); 9 add to a multiple of three.
  S6  A fold has no hand and a tight turn has one (so an electron's curl of three folds gives a twist
      no coil hand to turn with or against).
  S7  Arithmetic on her ladder: if a twist turned with its coil added as it cancels when turned against,
      (4 + t) squared less (4 - t) squared is 16 t parts: t coils exactly.
"""
import sys
from itertools import product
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


def third_turn(steps):
    """The proper rotations of the cube that carry each step to the next, round and round."""
    n = len(steps)
    return [m for m in T.ROTS if all(T.apply(m, steps[i]) == steps[(i + 1) % n] for i in range(n))]


def axis_of(m):
    return [p for p in T.POLES if T.apply(m, p) == p or T.apply(m, p) == T.neg(p)]


def ways(steps, closed):
    n = len(steps)
    pairs = [(steps[i], steps[(i + 1) % n]) for i in range(n if closed else n - 1)]
    return [T.WAY[p] for p in pairs]


for name, steps, label, closed in (("S1", TRI, "the triangle of three folds", True),
                                   ("S2", COIL, "one whole turn of tight coil", False)):
    cols = sorted(T.color(v) for v in steps)
    rots = third_turn(steps)
    order = T.rot_order(rots[0]) if rots else None
    poles = axis_of(rots[0]) if rots else []
    kinds = [T.KIND_NAME[w[0]] for w in ways(steps, closed)]
    check(name, cols == sorted(set(cols)) and len(cols) == 3 and len(rots) == 1 and order == 3 and len(poles) == 1,
          f"{label}: colors {', '.join(T.color(v) for v in steps)}; {len(rots)} rotation carries each step to the "
          f"next, of order {order}, about the pole {poles[0] if poles else None}; ways on: {sorted(set(kinds))}")

# S3, S4: like thirds, none or one to a step. The third of a turn moves the layout on by one step.
def shift(layout):
    return layout[-1:] + layout[:-1]


by_t = {t: [lay for lay in product((0, 1), repeat=3) if sum(lay) == t] for t in range(4)}
same = {t: [lay for lay in lays if shift(lay) == lay] for t, lays in by_t.items()}
closes = {t: t % 3 == 0 for t in by_t}
print()
print("Like thirds on the three steps of one curl (x, y, z), none or one to a step:")
print(f"   {'thirds':>6} {'layouts':>8} {'unchanged by the turn':>22} {'adds to a whole turn':>21} {'parts':>6}   her ladder's name")
names = {0: "bare coil", 1: "down quark", 2: "up quark", 3: "electron"}
for t in range(4):
    print(f"   {t:>6} {len(by_t[t]):>8} {len(same[t]):>22} {str(closes[t]):>21} {(4 - t) ** 2:>6}   {names[t]}")
check("S3", [len(by_t[t]) for t in range(4)] == [1, 3, 3, 1] and [len(same[t]) for t in range(4)] == [1, 0, 0, 1],
      "1, 3, 3, 1 layouts; only none and three are unchanged by a third of a turn; one and two come in threes")
check("S4", [t for t in range(4) if closes[t]] == [t for t in range(4) if same[t]] == [0, 3],
      "the curls that add to a whole turn alone are the curls that look the same from all three colors: none and three")

# S5: either sign
signed = list(product((-1, 0, 1), repeat=3))
inv = [lay for lay in signed if shift(lay) == lay]
mult3 = [lay for lay in signed if sum(lay) % 3 == 0]
check("S5", len(signed) == 27 and sorted(inv) == [(-1, -1, -1), (0, 0, 0), (1, 1, 1)] and len(mult3) == 9,
      f"27 layouts with either sign; unchanged by the turn: {sorted(inv)}; adding to a multiple of three: {len(mult3)} "
      f"(those three and the six orders of +1, -1, 0)")

# S6: hands
fold_hands = sorted({w[2] for w in ways(TRI, True)})
coil_hands = sorted({w[2] for w in ways(COIL, False)})
all_fold = sorted({T.WAY[(v, w)][2] for v in T.V for w in T.V if T.WAY[(v, w)][0] == -3})
all_tight = sorted({T.WAY[(v, w)][2] for v in T.V for w in T.V if T.WAY[(v, w)][0] == 5})
check("S6", fold_hands == [0] and all_fold == [0] and 0 not in all_tight and len(coil_hands) == 1 and coil_hands[0] != 0,
      f"hands of the triangle's three ways on {fold_hands}; of every fold {all_fold}; of every tight turn {all_tight}; "
      f"of this turn of coil {coil_hands}")

# S7
diffs = [(4 + t) ** 2 - (4 - t) ** 2 for t in (1, 2, 3)]
check("S7", diffs == [16, 32, 48], f"(4 + t) squared less (4 - t) squared for t = 1, 2, 3: {diffs} parts, which is 1, 2, 3 coils")

print()
print(f"{sum(held)} of {len(held)} held")
