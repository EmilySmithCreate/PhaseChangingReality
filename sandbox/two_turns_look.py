"""One whole turn or two: a first test on the tape of "joined, so it comes back only after two turns". A
look (sandbox).

Her words of 2 January 2027 (as typed), beside our line "a knot in whole-spin stuff can carry a half
spin if it stays joined to its surroundings, because it then needs two whole turns to come back
(Finkelstein and Rubinstein, 1968) ... This is not tested on the tape":
  "-> can we test?"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16).

What is tested, and what is not. The record's rule for closing counts turns of the tape's end and
drops every whole turn: one whole turn is "nothing". The mathematics of turning in three dimensions
has a finer count that keeps one bit more: whether the end has gone through an even or an odd number
of whole turns. One whole turn is not nothing there; two are. (It is the fact behind the belt trick,
and behind a half spin in print; general knowledge, to verify.) This look carries the tape's end
round her loops with that finer count and asks whether it is well defined, what it says of her loops,
and whether it lines up with her rule of spin. It does NOT test the thing Finkelstein and Rubinstein
need: whether a whole turn can be undone by the tape moving. That needs rules for how tape moves,
which the record does not have.

How. The end is carried as in `tape24.py`: at each corner the least turn from one step to the next (a
plain fold), and on each step its twist in thirds about the step. Each turn is kept as a unit
quaternion, which remembers whole turns as even or odd: a loop that closes as tape comes back as +1
(an even number of whole turns) or -1 (odd). A flat ring with no twist comes back as -1, since going
once round a flat ring is itself one whole turn; so "a whole turn stored" below means +1. Floating
point; the answer is a sign, and each product is required to land within 1e-9 of +1 or -1. Runs that
turn straight back are left out (the least turn is not defined there).

Checks, written before the run
  D1  the finer count agrees with the record's rule: on every closed run of three to six steps with
      no turn straight back, the carried end comes back as +1 or -1 exactly when `closes_as_tape`
      says the run closes, and as neither when it says not
  D2  it is well defined: the sign is the same from every starting step, and for the same loop gone
      round the other way
  D3  both signs occur among bare loops that close: most hold no whole turn, and some hold one in
      their shape alone; the smallest of those is found
  D4  the arithmetic of one turn and two: a whole turn of twist put on any step flips the sign; two
      whole turns leave it; a whole turn put in on one step and taken out on another leaves it; and
      where the thirds sit on the loop does not matter, only their sum
  D5  her loops: the triangle of three folds bare, and with a third of twist on each step (the
      record's electron); the ring of four wide bends bare, and with two thirds each way (her
      neutrino); the ring of ten with one whole turn of coil of each hand
  D6  against her rule of spin: the part of the count that comes from twist is the charge's being
      odd or even; set beside measured spins, neither "odd means a half spin" nor "even means a half
      spin" fits (a proton and a neutron have one spin and differ in charge by one)

usage: python -B sandbox/two_turns_look.py
"""
from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []
ONE = (1.0, 0.0, 0.0, 0.0)


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def qmul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return (w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2)


def about(axis, angle):
    n = math.sqrt(sum(c * c for c in axis))
    s = math.sin(angle / 2) / n
    return (math.cos(angle / 2), axis[0] * s, axis[1] * s, axis[2] * s)


def fold(v, w):
    if v == w:
        return ONE
    return about(T.cross(v, w), math.acos(T.dot(v, w) / 6))


def carried(steps, twists=None):
    """The tape's end carried once round: plain folds at the corners, twists (in thirds) on the steps."""
    q = ONE
    n = len(steps)
    for i in range(n):
        if twists and twists[i]:
            q = qmul(about(steps[i], twists[i] * 2 * math.pi / 3), q)
        q = qmul(fold(steps[i], steps[(i + 1) % n]), q)
    return q


def sign(q):
    if max(abs(q[1]), abs(q[2]), abs(q[3])) < 1e-9:
        if abs(q[0] - 1) < 1e-9:
            return 1
        if abs(q[0] + 1) < 1e-9:
            return -1
    return 0


def closed_runs(n):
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


# D1, D2, D3
agree = True
defined = True
tally = {}
smallest_stored = None
closing = []
for n in range(3, 7):
    plus = minus = 0
    for steps in closed_runs(n):
        s = sign(carried(steps))
        if (s != 0) != bool(T.closes_as_tape(steps)):
            agree = False
        if s == 0:
            continue
        if n <= 5:
            closing.append(steps)
        for k in range(1, n):
            if sign(carried(steps[k:] + steps[:k])) != s:
                defined = False
        if sign(carried(tuple(T.neg(v) for v in reversed(steps)))) != s:
            defined = False
        if s == 1:
            plus += 1
            if smallest_stored is None:
                smallest_stored = steps
        else:
            minus += 1
    tally[n] = (minus, plus)
check("D1", agree, "the finer count closes exactly the runs the record's rule closes; closing runs by steps, "
      + "as (no whole turn stored, one stored): " + ", ".join(f"{n}: {t}" for n, t in tally.items()))
check("D2", defined, "the sign is the same from every starting step and for the loop gone round the other way")
check("D3", sum(t[0] for t in tally.values()) > 0 and sum(t[1] for t in tally.values()) > 0,
      f"both signs occur; the smallest bare loop that holds a whole turn in its shape: {smallest_stored}")

# D4
ok4 = True
for steps in closing:
    n = len(steps)
    base = sign(carried(steps))
    for i in range(n):
        one = [0] * n
        one[i] = 3
        two = [0] * n
        two[i] = 6
        if sign(carried(steps, one)) != -base or sign(carried(steps, two)) != base:
            ok4 = False
        for j in range(n):
            if j != i:
                pair = [0] * n
                pair[i], pair[j] = 3, -3
                spread = [0] * n
                spread[i], spread[j] = 2, 1
                if sign(carried(steps, pair)) != base or sign(carried(steps, spread)) != -base:
                    ok4 = False
check("D4", ok4, f"on all {len(closing)} closing runs of three to five steps: one whole turn of twist flips the "
      + "sign, two leave it, one in and one out leave it, and two thirds here with one third there count as a whole turn")

# D5
tri = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
four = None
for a, b, c in itertools.product(T.V, repeat=3):
    d = T.neg(T.add(T.add(a, b), c))
    ring = [a, b, c, d]
    if d in T.V and all(T.dot(ring[i], ring[(i + 1) % 4]) == -1 for i in range(4)) and T.closes_as_tape(ring):
        four = ring
        break
half = [(2, 1, 1), (-2, -1, 1), (-2, -1, -1), (-1, -2, -1), (-1, -1, -2)]
ten = half + [T.neg(v) for v in half]
word = {1: "a whole turn stored", -1: "no whole turn stored", 0: "does not close"}
rows = [("the triangle of three folds, bare", sign(carried(tri))),
        ("the triangle with a third of twist on each step", sign(carried(tri, [1, 1, 1]))),
        ("the triangle with a third on one step", sign(carried(tri, [1, 0, 0]))),
        ("four wide bends, bare", sign(carried(four))),
        ("four wide bends with two thirds each way", sign(carried(four, [2, -2, 0, 0]))),
        ("ten steps, one whole turn of coil of each hand, bare", sign(carried(ten)))]
ok5 = (rows[0][1] == -1 and rows[1][1] == 1 and rows[2][1] == 0 and rows[3][1] != 0 and rows[4][1] == rows[3][1]
       and rows[5][1] != 0)
check("D5", ok5, "; ".join(f"{name}: {word[s]}" for name, s in rows))

# D6: charge odd or even against measured spin (spins in halves: 1 is a half spin)
measured = [("electron", -1, 1), ("proton", 1, 1), ("neutron", 0, 1), ("neutrino", 0, 1), ("charged pion", 1, 0),
            ("neutral pion", 0, 0), ("photon", 0, 2), ("delta, charge 2", 2, 3), ("delta, charge 1", 1, 3)]
odd_is_half = sum(1 for _, q, s in measured if (q % 2 == 1) == (s % 2 == 1))
even_is_half = sum(1 for _, q, s in measured if (q % 2 == 0) == (s % 2 == 1))
check("D6", odd_is_half < len(measured) and even_is_half < len(measured),
      f"of {len(measured)} particles, 'an odd charge means a half-odd spin' fits {odd_is_half} and 'an even charge"
      + f" means a half-odd spin' fits {even_is_half}: the twist's share of the count is not the spin")

print(f"\n{sum(held)} of {len(held)} checks held")
