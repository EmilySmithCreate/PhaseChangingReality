"""Must a curl be a full unit, or can part of a curl be made up by a twist? And a coil? A look (sandbox).

Her words of 2 January 2027 (as typed):
  "was there a reason a curl needs to be a full unit, vs a partial surl with a twist? how about a coil?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16).

What is asked of the tape. Round a closed run of steps the tape's end comes back turned by some
amount, from the shape alone. If that amount is nothing, the shape closes by itself. If it is not, a
twist of the same size the other way would close it: "part of a curl, made up by a twist". Her twists
come in thirds of a turn. So the question for the lattice is which amounts a shape can leave, and
whether a third is ever one of them. The amounts are exact in `tape24.py` (numbers c + q s with
s x s = -6), so every comparison below is exact; decimals are printed only for reading.

Checks, written before the run
  P1  what an unfinished shape leaves: on every closed run of three to six steps with no turn straight
      back, the end comes back turned by nothing, by exactly half a turn, or by an amount that is no
      whole-number part of a turn (tested for halves up to twelfths); which of the three goes exactly
      by the record's nets
  P2  so thirds of twist never make up a shape: no closed run is left turned by one third or by two
      thirds; one tight turn against one third of twist misses by a fixed angle, printed; a half twist
      makes up exactly the runs left by half a turn, and those are counted
  P3  coil in parts on the lattice: a tight turn is a third of a turn about one corner line (the carry
      of every tight turn is a rotation of order three about a pole), each step has exactly one tight
      way on of each hand, both about one corner line, and three of one hand in a row bring the
      step back
  P4  a loop does not need whole turns of coil: every run that closes holds tight turns of the two
      hands in equal number; the counts that occur are listed, and the smallest loop with a number of
      tight turns that is not a multiple of three is printed (if there is none, that is the finding)
  P5  her ladder with a curl of any size: the measured charges fix the thirds of twist (down 1, up 2,
      electron 3); give the down's curl any size from 1 to 6 thirds and the up's from 2 to 6; only the
      full curl of four thirds for both puts down over up inside print's range; and an electron's curl
      of three thirds would weigh nothing

usage: python -B sandbox/partial_curl_look.py
"""
from __future__ import annotations

import itertools
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def closed_runs(n):
    """Every run of n steps from one first step that comes back to its start, with no turn straight back."""
    first = T.V[0]
    ways = set(T.V)
    for mid in itertools.product(T.V, repeat=n - 2):
        s = first
        for v in mid:
            s = T.add(s, v)
        last = T.neg(s)
        if last in ways:
            steps = (first,) + mid + (last,)
            if all(steps[i] != T.neg(steps[(i + 1) % n]) for i in range(n)):
                yield steps


def left(steps):
    """What the shape leaves: 'nothing', 'half', or 'other' (exact)."""
    (p, q), den = T.end_product(steps)
    if q == 0 and p == den:
        return "nothing"
    if q == 0 and p == -den:
        return "half"
    return "other"


def is_nth(steps, n):
    """The end comes back turned by a whole number of n-ths of a turn: the product, to the power n, is 1."""
    (p, q), den = T.end_product(steps)
    a, b = 1, 0
    for _ in range(n):
        a, b = a * p - 6 * b * q, a * q + b * p
    return b == 0 and a == den ** n


# ----------------------------------------------------------------------------- P1, P2, P4 in one pass
tally = {}
by_nets = True
odd_part = 0
thirds_left = 0
hands_equal = True
coil_counts = Counter()
smallest_partial = None
rows = Counter()
for n in range(3, 7):
    c = Counter()
    for steps in closed_runs(n):
        kind = left(steps)
        c[kind] += 1
        a, b, cc, half, back = T.nets(steps)
        zero = a == b == cc == 0
        want = "nothing" if zero and half % 2 == 0 else "half" if zero else "other"
        if want != kind:
            by_nets = False
        if kind == "other":
            if any(is_nth(steps, m) for m in range(2, 13)):
                odd_part += 1
        if T.back_by_thirds_exact(steps) and kind != "nothing":
            thirds_left += 1
        if kind == "nothing":
            r = sum(1 for t in T.turns_of(steps) if T.WAY[t][0] == 5 and T.WAY[t][2] == 1)
            le = sum(1 for t in T.turns_of(steps) if T.WAY[t][0] == 5 and T.WAY[t][2] == -1)
            if r != le:
                hands_equal = False
            coil_counts[(n, r)] += 1
            if r % 3 and smallest_partial is None:
                smallest_partial = (steps, r)
            # unbroken rows of tight turns of one hand, going round
            hands = [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(steps)]
            if len(set(hands)) > 1:
                k = next(i for i in range(n) if hands[i] != hands[i - 1])
                seq = hands[k:] + hands[:k]
                for h, grp in itertools.groupby(seq):
                    if h:
                        rows[len(list(grp))] += 1
    tally[n] = c

print("What the shape leaves, on closed runs from one first step (no turn straight back):")
for n in range(3, 7):
    c = tally[n]
    print(f"  {n} steps: {sum(c.values()):>6} runs   nothing {c['nothing']:>5}   half a turn {c['half']:>5}   "
          f"another amount {c['other']:>6}")
check("P1", by_nets and odd_part == 0 and all(tally[n]["other"] for n in (4, 5, 6)),
      "the end comes back by nothing, by exactly half a turn, or by an amount that is no whole-number part "
      "of a turn (halves to twelfths tested); which one goes exactly by the nets")
# added after the first run, which showed P1 not holding: its three parts, one by one
print(f"  P1 in parts: goes exactly by the nets: {by_nets}; runs left by a whole-number part of a turn other "
      f"than a half: {odd_part}; runs left by another amount at 4, 5, 6 steps: "
      f"{[tally[n]['other'] for n in (4, 5, 6)]} (the check as written expected some at each)")

deg_a = T.degrees(T.Z_A)
deg_b = T.degrees(T.Z_B)
deg_c = T.degrees(T.Z_C)
print(f"  the three sizes a corner can leave: {deg_a:.3f}, {deg_b:.3f} and {deg_c:.3f} degrees "
      f"({deg_a / 360:.4f}, {deg_b / 360:.4f} and {deg_c / 360:.4f} of a turn); a third of a turn is 120")
halves = sum(tally[n]["half"] for n in tally)
check("P2", thirds_left == 0 and abs((120 - deg_a) - 2.964) < 0.001,
      f"no closed run is left turned by one third or two thirds; one tight turn against one third of twist "
      f"misses by {120 - deg_a:.3f} degrees; a half twist makes up exactly the runs left by half a turn: "
      f"{halves} of them here ({', '.join(str(tally[n]['half']) for n in range(3, 7))} at 3, 4, 5, 6 steps)")

# ----------------------------------------------------------------------------- P3
order3 = True
one_each = True
same_line = True
back_in_three = True
for v in T.V:
    tight = [w for w in T.V if T.dot(v, w) == 5]
    hands = sorted(T.WAY[(v, w)][2] for w in tight)
    if hands != [-1, 1]:
        one_each = False
    poles = []
    for w in tight:
        m = T.CARRY[(v, w)]
        if T.rot_order(m) != 3:
            order3 = False
        fixed = [p for p in T.POLES if T.apply(m, p) in (p,)]
        poles.append(tuple(fixed))
        # three of the same hand in a row
        h = T.WAY[(v, w)][2]
        a, b = v, w
        for _ in range(2):
            nxt = [x for x in T.V if T.dot(b, x) == 5 and T.WAY[(b, x)][2] == h]
            a, b = b, nxt[0]
        if b != v:
            back_in_three = False
    if len(poles) != 2 or poles[0] != poles[1] or len(poles[0]) != 1:
        same_line = False
check("P3", order3 and one_each and same_line and back_in_three,
      "a tight turn is a third of a turn about one corner line; each step has one tight way on of each hand, "
      "both about the same corner line; three of one hand in a row bring the step back")

# ----------------------------------------------------------------------------- P4
print("Tight turns of each hand in the runs that close (steps: number of each hand -> how many runs):")
for n in range(3, 7):
    got = {r: k for (m, r), k in sorted(coil_counts.items()) if m == n}
    print(f"  {n} steps: " + ", ".join(f"{r} of each hand: {k}" for r, k in got.items()))
print(f"  unbroken rows of tight turns of one hand (length: how many): "
      + ", ".join(f"{k}: {v}" for k, v in sorted(rows.items())))
if smallest_partial:
    steps, r = smallest_partial
    pts, _ = T.points_of(steps)
    print(f"  smallest with a number that is not a multiple of three: {len(steps)} steps, {r} of each hand")
    print(f"    steps {steps}")
    print(f"    ways on {[T.KIND_NAME[T.WAY[t][0]] for t in T.turns_of(steps)]}")
    print(f"    visits no point twice: {len(set(pts)) == len(pts)}")
check("P4", hands_equal and smallest_partial is not None,
      "every run that closes holds tight turns of the two hands in equal number, and the number need not "
      "be a multiple of three: a loop can hold a third or two thirds of a turn of coil of each hand")

# ----------------------------------------------------------------------------- P5
LOW, HIGH = 1 / (0.462 + 0.020), 1 / (0.462 - 0.020)  # print's up over down 0.462 +- 0.020, turned over
print(f"Her ladder with a curl of any size: weight (curl less twist) squared; down holds 1 third, up 2.")
print(f"  print's down over up: {1 / 0.462:.3f} ({LOW:.3f} to {HIGH:.3f})")
inside = []
for cd in range(1, 7):
    row = []
    for cu in range(2, 7):
        wd, wu = (cd - 1) ** 2, (cu - 2) ** 2
        if wu == 0:
            row.append("   up 0")
            continue
        ratio = wd / wu
        if LOW <= ratio <= HIGH:
            inside.append((cd, cu))
        row.append(f"{ratio:7.3f}")
    print(f"  down's curl {cd} thirds, up's curl 2 to 6: " + " ".join(row))
electron = [(c, (c - 3) ** 2) for c in (3, 4, 5)]
print(f"  an electron (3 thirds of twist) on a curl of 3, 4, 5 thirds weighs {[w for _, w in electron]} parts")
check("P5", inside == [(4, 4)] and electron[0][1] == 0 and electron[1][1] == 1,
      "of the thirty sizes tried, only the full curl of four thirds for both quarks puts down over up inside "
      "print's range (2.250); an electron on a curl of three thirds would weigh nothing")

print()
print(f"{sum(held)} of {len(held)} checks held")
