"""The fourth third as the energy of holding; twists with no curl left; one-sided loops. A look (sandbox).

Her words of 2 January 2027 (as typed), beside three lines of ours:
  "The fourth third has no home on the lattice yet. - why we decided that curl is 4/3 twist? so 10
  regular loops and 40 -1/3 twists/ anti twist. it could be that the twist energy being held together
  accounts for the extra 1/3 of energy per 3 1/3 to fully cancel a curl. twists can also go together
  w/o a curl, right? that is the nuetrino?"
  "That figure is 5.36, give or take 0.07, not 5.38. this seems v similar what is the overshoot?"
  "A half twist against a third, energy in step with the twist. have we accounted for the idea it is
  one sided? how would that affect things?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Arithmetic in whole
numbers and fractions; the loops are read from `tape24.py`, her 24 ways on. Nothing here is weighed
toward the measured ratio of dark to ordinary: the ways one-sidedness could enter a weight are hers
to pick, and no ratio is formed for any of them.

Two readings of her sentence, both ours, hers to pick (her ladder: a curl holding t thirds of twist
weighs (4 - t) squared parts: 16, 9, 4, 1, 0 for a bare coil, a down, an up, an electron, a neutrino):
  reading one  the fourth third sits on the curl's side: a curl is one whole turn, three thirds, and
               one third more is the energy that holds it together; each third of twist cancels one
               third, of turn or of that energy
  reading two  the fourth third sits on the twists' side: three like thirds held together are worth
               four, so they cancel a curl fully

Checks, written before the run
  Q1  reading one gives her ladder back, rung for rung: nothing in her table changes, and an
      electron's one part is then the holding energy
  Q2  reading two puts an electron (three like thirds on one curl) on the neutrino's rung, no weight;
      an up and a down stay where they are
  Q3  ten curls and forty thirds: by reading one thirty are turn and ten are holding; the holding is
      a fourth of the whole and a third of the turn (the same two shares as the stresses in print
      that hold a charge together: a fourth of the whole, a third of the electric part)
  Q4  twists with no curl left: of the ways to split four thirds between the two signs, only two
      each way adds to a whole number of turns (her neutrino); four alike and three against one do
      not close
  Q5  one-sided loops on her 24 ways on: closed runs (no straight back) with the three nets zero and
      an odd number of half turns exist; the smallest is found and counted; every one comes back
      turned by exactly half a turn, and taken twice round it closes as tape
  Q6  a half turn and any number of thirds never add to a whole number of turns, and a half turn
      with a half twist does: no loop of thirds is one-sided (as `TOY.md` has it for the flat toy),
      and a one-sided run closes with a half twist and with no number of thirds
  Q7  the overshoot: from 5 to the measured 5.364 (give or take 0.065) a dark diagonal must weigh
      1.073 times an ordinary one; a half against a third is 1.5 times in step and 2.25 by the
      square, about 7 and 17 times the needed excess; her 5.38 is within the error of 5.364

usage: python -B sandbox/fourth_third_look.py
"""
from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


RUNGS = [(0, "bare coil"), (1, "down"), (2, "up"), (3, "electron"), (4, "neutrino")]
LADDER = {t: (4 - t) ** 2 for t, _ in RUNGS}
assert [LADDER[t] for t, _ in RUNGS] == [16, 9, 4, 1, 0]

# ----------------------------------------------------------------------------- Q1
TURN, HOLD = 3, 1  # reading one: three thirds of turn and one third of holding, on the curl's side
one = {t: (TURN + HOLD - t) ** 2 for t, _ in RUNGS}
check("Q1", one == LADDER,
      "reading one (a curl is three thirds of turn and one third of holding energy) gives "
      + ", ".join(f"{one[t]}" for t, _ in RUNGS) + " parts: her ladder, rung for rung. An electron's "
      f"three thirds cancel the whole turn and what is left, {TURN + HOLD - 3} third, is the holding")

# ----------------------------------------------------------------------------- Q2
def worth_two(t):
    """Reading two: the twists' worth; three like thirds held together are worth four."""
    return 4 if t == 3 else t


# her curl of four thirds kept, and the twists re-valued
two_kept = {t: (4 - worth_two(t)) ** 2 for t in (0, 1, 2, 3)}
# the curl taken as three thirds of turn, with no holding on its own side (nothing can go below none)
two = {t: max(TURN - worth_two(t), 0) ** 2 for t in (0, 1, 2, 3)}
assert two == {0: 9, 1: 4, 2: 1, 3: 0}
check("Q2", two_kept[3] == 0 and two_kept[1] == 9 and two_kept[2] == 4,
      f"reading two with her curl of four thirds kept: a down {two_kept[1]}, an up {two_kept[2]}, an "
      f"electron {two_kept[3]} parts: the electron lands on the neutrino's rung. With the curl taken "
      f"as three thirds and no holding on its side: a bare coil {two[0]}, a down {two[1]}, an up "
      f"{two[2]}, an electron {two[3]}: every rung moves")

# ----------------------------------------------------------------------------- Q3
curls, thirds = 10, 40
turn, hold = curls * TURN, curls * HOLD
check("Q3", curls * 4 == thirds and F(hold, thirds) == F(1, 4) and F(hold, turn) == F(1, 3),
      f"{curls} curls are fully cancelled by {thirds} thirds; by reading one {turn} are turn and {hold} "
      f"are holding: {F(hold, thirds)} of the whole, {F(hold, turn)} of the turn")

# ----------------------------------------------------------------------------- Q4
splits = {(p, 4 - p): (p - (4 - p)) % 3 == 0 for p in range(5)}
closing = sorted(k for k, ok in splits.items() if ok)
check("Q4", closing == [(2, 2)],
      "four thirds split between the two signs as (plus, minus): "
      + ", ".join(f"{k} {'closes' if ok else 'does not close'}" for k, ok in sorted(splits.items()))
      + ". Only two each way closes")

# ----------------------------------------------------------------------------- Q5
FIRST = (2, 1, 1)
ORIGIN = (0, 0, 0)


def closed_runs(n):
    out = []

    def go(run, pos):
        k = len(run)
        if k == n:
            if pos == ORIGIN:
                out.append(tuple(run))
            return
        rem = n - k
        if T.dot(pos, pos) > 6 * rem * rem:
            return
        for w in T.V:
            run.append(w)
            go(run, T.add(pos, w))
            run.pop()

    go([FIRST], FIRST)
    return out


found = {}
all_half_turn = True
all_twice = True
for n in range(3, 7):
    runs = closed_runs(n)
    one_sided = []
    for run in runs:
        a, b, c, half, back = T.nets(run)
        if back or a or b or c or half % 2 == 0:
            continue
        one_sided.append(run)
        (p, q), den = T.end_product(run)
        all_half_turn &= (q == 0 and p == -den)
        all_twice &= T.closes_as_tape(run + run) and not T.closes_as_tape(run)
    found[n] = (len(runs), len(one_sided))
    print(f"      {n} steps: {len(runs):,} closed runs from one first step, {len(one_sided):,} one-sided")
sizes = [n for n, (_, k) in found.items() if k]
smallest = sizes[0] if sizes else None
example = None
if smallest:
    for run in closed_runs(smallest):
        a, b, c, half, back = T.nets(run)
        if not back and a == b == c == 0 and half % 2 == 1:
            example = run
            break
check("Q5", smallest is not None and all_half_turn and all_twice,
      f"the smallest one-sided closed run has {smallest} steps ({found[smallest][1]:,} of them from one "
      f"first step); every one-sided run to 6 steps comes back turned by exactly half a turn, and "
      f"taken twice round it closes as tape")
if example:
    kinds = [T.WAY[t][0] for t in T.turns_of(example)]
    print(f"      one of the smallest: {example}")
    print(f"      its ways on, by kind: {kinds} (half turns are kinds 3, 2, -2, -4, -5)")

# ----------------------------------------------------------------------------- Q6
thirds_fix = [(F(1, 2) + F(k, 3)).denominator == 1 for k in range(3)]
half_fix = (F(1, 2) + F(1, 2)).denominator == 1
check("Q6", not any(thirds_fix) and half_fix,
      "half a turn with 0, 1 or 2 thirds more is never a whole number of turns; with a half twist it "
      "is. So a loop of thirds is never one-sided, and a one-sided run closes with a half twist only")

# ----------------------------------------------------------------------------- Q7
measured, err = 0.1200 / 0.02237, 0.065
need = measured / 5
step, square = F(1, 2) / F(1, 3), (F(1, 2) / F(1, 3)) ** 2
over_step, over_square = (float(step) - 1) / (need - 1), (float(square) - 1) / (need - 1)
check("Q7", abs(need - 1.073) < 5e-4 and step == F(3, 2) and square == F(9, 4)
      and abs(5.38 - measured) < err,
      f"needed: a dark diagonal {need:.3f} times an ordinary one ({(need - 1) * 100:.0f} in 100 more). "
      f"A half against a third: {float(step)} times in step, {float(square)} by the square, which is "
      f"{over_step:.0f} and {over_square:.0f} times the needed excess. Her 5.38 against {measured:.3f}: "
      f"{abs(5.38 - measured):.3f} apart, a quarter of the error ({err})")

print()
print("Not weighed here: what one-sidedness does to a dark diagonal's weight. The ways it could enter")
print("are hers to pick, and no ratio is formed for any of them.")
print(f"{sum(held)} of {len(held)} checks held.")
