"""31 December 2026 (UTC): the closing rule on all 24 ways on, written out in full and checked step by step

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed): "Proceed .  back  exactly is one of the 24." This answers our
line of the same day: "Next on my side: Redo the box and ring counts on your 24, define coil and hand
there, and write the closing proof in full." This file is the third of those. The first two are in
`rings_on_24_look.py`; the definitions both use are in `tape24.py`.

WHAT WAS KNOWN. For the code's eight ways on (thirds of a turn round the poles) the rule "a loop closes as
tape only with its tight turns of the two hands in balance, and its wide bends likewise" is proved for
every size in `tape_closing_proof_look.py` (30 December). For all 24 ways on, `eight_cubes_look.py` run 2
checked a rule with three nets and a count of half turns on every set of powers from -12 to 12, and on the
196,674 closed runs of one 2 x 2 x 3 box to 1e-9 of a turn; the reason for every size was owed.

THE ARGUMENT, for every way on but straight back (each step is checked below; nothing here is decimal).

1. For any two steps exactly one of the cube's 24 rotations takes the first to the second (24 steps, 24
   rotations, and no rotation but "none" keeps a step where it is). Carrying the tape by that rotation is
   the RIGID CARRY. Round a closed run of steps the rigid carries, one after another, make a rotation that
   takes the first step to itself; so it is no rotation, and the tape comes back unturned.
2. The PLAIN FOLD is the least rotation that takes the old step to the new one. It differs from the rigid
   carry by a turn of the tape about its own length, the END TURN. Worked exactly for every pair of steps
   the end turn is one of five sizes: nothing; half a turn; or the angle of one of
       z_A = (-5 + 4 s)/11,   z_B = (1 + 2 s)/5,   z_C = (5 + 2 s)/7,     with s x s = -6,
   either way round (the points on the unit circle at 117.036, 78.463 and 44.415 degrees).
3. Turns about the tape's own length add. So round a closed run the plain folds bring the tape back
   turned by minus (a x A + b x B + c x C + h half turns): a, b and c are the NETS (right-handed less
   left-handed end turns of each size) and h is the number of half turns.
4. The tape's end may also be twisted in q-ths of a turn (thirds, for her). It closes when the turning of
   step 3 and the twists make a whole number of turns. Then z_A^a x z_B^b x z_C^c x (-1)^h, raised to the
   power q, is 1; so z_A^(q a) x z_B^(q b) x z_C^(q c) is 1 or -1.
5. THE WHOLE-NUMBER STEP: a product z_A^a x z_B^b x z_C^c of whole powers is 1 or -1 only if a = b = c = 0.
   Write al = -5 + 4 s, be = 1 + 2 s, ga = 5 + 2 s, and al', be', ga' for the same with -s. Then
   z_A = al / 11 and 1 / z_A = al' / 11, and likewise with 5 and 7. Clearing the bottoms, the claim
   "the product is 1 or -1" reads
       (al or al')^|a| x (be or be')^|b| x (ga or ga')^|c|  =  +-  11^|a| x 5^|b| x 7^|c|,
   an equation between numbers m + n s with m, n whole.
   Reading s as a whole number t and keeping remainders on division by a prime p respects sums and
   products whenever t x t + 6 divides by p.
     p = 11: t = 7 or 4. With t = 7, al reads 1 and al' reads 0; with t = 4 the other way round. Pick the
       t for which the one in the product reads 1. All of be, be', ga, ga' read something other than 0,
       and a product of non-zero remainders by a prime is not 0. So the left side is not 0, while the right
       side is 0 unless a = 0. Hence a = 0.
     p = 5:  t = 3 or 2. One of be, be' reads 2 and the other 0; ga and ga' read non-zero. Hence b = 0.
     p = 7:  t = 6 or 1. One of ga, ga' reads 3 and the other 0. Hence c = 0.
6. So a = b = c = 0. Then (-1)^h raised to the power q is 1: for odd q (thirds) h is even and the tape
   comes back turned by exactly nothing; for even q a loop with an odd number of half turns can be closed
   by half a turn of twist.

SO: on all 24 ways on a loop closes as tape, with twists in thirds, only when its three nets are each zero
and its half turns are even in number; then the plain folds bring the tape back by exactly nothing and the
twists must add to a whole number of turns (whole charge).

STRAIGHT BACK is apart: its plain fold is not one rotation. `tape24.py` carries the tape round it by the
cube's own rotation (a half turn about one line across the step) and turns its end by nothing. Steps 1 and
3 then hold with straight backs in the run (check T5b). What the other way of going back does to a loop of
two steps is in `rings_on_24_look.py`.

CHECKS, written before the run (each could fail unless it says otherwise)
  T1  One rotation for each pair of steps; only "none" keeps a step.
  T2  Round closed runs the rigid carries make no rotation: every closed run in a 2 x 2 x 2 box and 3,000
      random closed runs of 4 to 14 steps, straight on and straight back allowed.
  T3  The plain fold is a rotation, takes the old step to the new, and its axis is across both; the rigid
      carry is the plain fold followed by a turn about the new step by the tabled unit number; that number
      lies on the unit circle. Every pair of steps but straight back. Exact.
  T4  The table of step 2: the end turn goes by the dot product of the two steps, as listed; each kind
      with a hand has as many right as left from every step; on the code's eight the hand is the
      handover's hand.
  T5  Step 3, exactly: round closed runs the plain folds make the turn about the first step by the mirror
      number of the product of the end turns. (a) Every closed run in a 2 x 2 x 2 box. (b) 3,000 random
      closed runs with straight on and straight back in them.
  T6  Step 5: the six numbers multiply with their mirror numbers to 121, 25 and 49; 11, 5 and 7 are
      prime; reading s as t respects products (500 random pairs each); the remainders are as stated.
  T7  A guard on the argument, by plain exact arithmetic: for every a, b, c from -12 to 12 the product is
      1 or -1 only at a = b = c = 0; and for every a, b, c from -6 to 6 with h = 0 or 1 the product with
      (-1)^h, cubed, is 1 only at a = b = c = 0 and h = 0.
  T8  On the 196,674 closed runs of one 2 x 2 x 3 box, by whole-number arithmetic and no decimal: the
      tape comes back by a whole number of thirds exactly when the three nets are zero and the half turns
      even, and then by nothing. Expected count 26,154 (`eight_cubes_look.py` run 2, to 1e-9 of a turn).

ADDED AFTER RUN 1 (run 1 kept as it came; nine of nine held)
  T9  A mirror keeps the kind of every way on and reverses its hand; a rotation of the cube keeps both.
      So the three nets change sign in a mirror, the half turns stay, and a loop that closes as tape
      still closes in the mirror. All 48 symmetries of the cube on all 576 pairs of steps. (Could fail.)
"""
import collections
import os
import random
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def fmat(m):
    return tuple(tuple(F(x) for x in r) for r in m)


IDF = fmat(T.IDENT)


def random_closed_run(rng):
    """A closed run of steps, any way on allowed (straight on and straight back among them)."""
    k = rng.randint(2, 7)
    half = [rng.choice(T.V) for _ in range(k)]
    rest = [T.neg(v) for v in half]
    rng.shuffle(rest)
    return half + rest


print("T1  one rotation of the cube for each pair of steps")
count = collections.Counter()
for v in T.V:
    for m in T.ROTS:
        count[(v, T.apply(m, v))] += 1
ok1 = len(T.ROTS) == 24 and len(count) == 576 and set(count.values()) == {1}
ok1 &= all(T.CARRY[(v, v)] == T.IDENT for v in T.V)
print(f"  rotations {len(T.ROTS)}, pairs of steps reached {len(count)}, times each {sorted(set(count.values()))}")
held("T1", ok1)

print("T2  round a closed run the rigid carries make no rotation")
box222 = list(T.box_cycles(2, 2, 2))
rng = random.Random(20261231)
randoms = [random_closed_run(rng) for _ in range(3000)]
n_on = sum(any(a == b for a, b in T.turns_of(st)) for st in randoms)
n_back = sum(any(a == T.neg(b) for a, b in T.turns_of(st)) for st in randoms)
ok2 = True
for st in box222 + randoms:
    m = T.IDENT
    for t in T.turns_of(st):
        m = T.matmul(T.CARRY[t], m)
    ok2 &= m == T.IDENT
print(f"  {len(box222)} closed runs of the 2 x 2 x 2 box and {len(randoms)} random ones "
      f"({n_on} with a straight-on step, {n_back} with a straight back)")
held("T2", ok2 and len(box222) == 2062 and n_on > 100 and n_back > 100)

print("T3  the plain fold and the end turn, exactly, for every pair of steps but straight back")
ok3 = True
pairs = 0
for v in T.V:
    for w in T.V:
        if w == T.neg(v):
            continue
        pairs += 1
        p = T.plain_fold(v, w)
        ok3 &= T.matmul(p, T.transpose(p)) == IDF
        ok3 &= T.apply(p, v) == w
        if w != v:
            k = T.cross(v, w)
            ok3 &= T.apply(p, k) == k and T.dot(k, v) == 0 and T.dot(k, w) == 0
        z = T.Z[(v, w)]
        ok3 &= z[0] * z[0] + 6 * z[1] * z[1] == 1
        ok3 &= T.matmul(T.turn_about(w, z), p) == fmat(T.CARRY[(v, w)])
print(f"  {pairs} pairs of steps")
held("T3", ok3 and pairs == 552)

print("T4  the table of end turns, by the dot product of the two steps")
EXPECT = {6: ("0", 1), 5: ("A", 2), 4: ("B", 2), 3: ("half", 2), 2: ("half", 1), 1: ("C", 4),
          -1: ("B", 4), -2: ("half", 1), -3: ("0", 2), -4: ("half", 2), -5: ("half", 2), -6: ("0", 1)}
ok4 = True
for v in T.V:
    seen = collections.defaultdict(list)
    for w in T.V:
        d, size, hand = T.WAY[(v, w)]
        seen[d].append((size, hand))
    for d, (size, ways) in EXPECT.items():
        ok4 &= len(seen[d]) == ways and all(s == size for s, _ in seen[d])
        if size in "ABC":
            ok4 &= sum(h for _, h in seen[d]) == 0 and all(h != 0 for _, h in seen[d])
        else:
            ok4 &= all(h == 0 for _, h in seen[d])
code_pairs = 0
for (v, w), (th, wh, letter, _) in TL.TURN.items():
    d, size, hand = T.WAY[(v, w)]
    code_pairs += 1
    ok4 &= d in T.CODE_KINDS
    ok4 &= {"t": "A", "w": "B", "f": "0"}[letter] == size and hand == th + wh
ok4 &= code_pairs == 192 and sum(1 for k in T.WAY.values() if k[0] in T.CODE_KINDS) == 192
print("    dot  ways  bend of the path  the tape's end turns        kind (our name)")
import math  # noqa: E402

for d in T.KINDS:
    size, ways = EXPECT[d]
    bend = math.degrees(math.acos(d / 6))
    end = {"0": "nothing", "half": "half a turn", "A": "+-117.036 deg (z_A)", "B": "+- 78.463 deg (z_B)",
           "C": "+- 44.415 deg (z_C)"}[size]
    if d == -6:
        end = "nothing (by choice)"
    mark = "  [the code's eight]" if d in T.CODE_KINDS else ""
    print(f"    {d:3d}  {ways:4d}  {bend:12.2f}      {end:24s}    {T.KIND_NAME[d]}{mark}")
with_hand = sum(1 for w in T.V if T.WAY[((2, 1, 1), w)][2] != 0)
print(f"  ways on with a hand: {with_hand} of 24 (half right, half left); without: {24 - with_hand}")
held("T4", ok4 and with_hand == 12)

print("T5  round a closed run the plain folds turn the tape by minus the sum of the end turns (exact)")


def folds_round(st, carry_back):
    m = IDF
    for a, b in T.turns_of(st):
        if b == T.neg(a):
            if not carry_back:
                return None
            p = fmat(T.CARRY[(a, b)])
        else:
            p = T.plain_fold(a, b)
        m = T.matmul(p, m)
    return m


def end_number(st):
    z = T.ONE
    for t in T.turns_of(st):
        z = T.mul(z, T.Z[t])
    return z


ok5a = all(folds_round(st, False) == T.turn_about(st[0], T.conj(end_number(st))) for st in box222)
print(f"  (a) {len(box222)} closed runs of the 2 x 2 x 2 box")
held("T5a", ok5a)
ok5b = all(folds_round(st, True) == T.turn_about(st[0], T.conj(end_number(st))) for st in randoms)
print(f"  (b) {len(randoms)} random closed runs, straight on and straight back among their turns")
held("T5b", ok5b)

print("T6  the whole-number step")
AL, BE, GA = (-5, 4), (1, 2), (5, 2)


def wmul(a, b):
    return (a[0] * b[0] - 6 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def bar(a):
    return (a[0], -a[1])


def read(a, t, p):
    return (a[0] + a[1] * t) % p


ok6 = wmul(AL, bar(AL)) == (121, 0) and wmul(BE, bar(BE)) == (25, 0) and wmul(GA, bar(GA)) == (49, 0)
ok6 &= T.Z_A == (F(-5, 11), F(4, 11)) and T.Z_B == (F(1, 5), F(2, 5)) and T.Z_C == (F(5, 7), F(2, 7))
ok6 &= all(all(p % k for k in range(2, p)) for p in (11, 5, 7))
roots = {p: [t for t in range(p) if (t * t + 6) % p == 0] for p in (11, 5, 7)}
ok6 &= roots == {11: [4, 7], 5: [2, 3], 7: [1, 6]}
rng6 = random.Random(6)
for p, ts in roots.items():
    for t in ts:
        for _ in range(500):
            x = (rng6.randint(-99, 99), rng6.randint(-99, 99))
            y = (rng6.randint(-99, 99), rng6.randint(-99, 99))
            ok6 &= read(wmul(x, y), t, p) == read(x, t, p) * read(y, t, p) % p
            ok6 &= read((x[0] + y[0], x[1] + y[1]), t, p) == (read(x, t, p) + read(y, t, p)) % p
print("    prime  s read as   al  al'  be  be'  ga  ga'")
table = {}
for p, ts in roots.items():
    for t in ts:
        row = [read(x, t, p) for x in (AL, bar(AL), BE, bar(BE), GA, bar(GA))]
        table[(p, t)] = row
        print(f"    {p:5d}  {t:9d}   {row[0]:2d}  {row[1]:3d}  {row[2]:2d}  {row[3]:3d}  {row[4]:2d}  {row[5]:3d}")
# p = 11: one of al, al' reads 1 and the other 0; the other four never read 0
ok6 &= sorted(table[(11, 7)][:2]) == [0, 1] and sorted(table[(11, 4)][:2]) == [0, 1]
ok6 &= table[(11, 7)][0] == 1 and table[(11, 4)][1] == 1
ok6 &= all(r != 0 for t in (4, 7) for r in table[(11, t)][2:])
# p = 5: one of be, be' reads 2 and the other 0; ga, ga' never read 0
ok6 &= table[(5, 3)][2:4] == [2, 0] and table[(5, 2)][2:4] == [0, 2]
ok6 &= all(r != 0 for t in (2, 3) for r in table[(5, t)][4:])
# p = 7: one of ga, ga' reads 3 and the other 0
ok6 &= table[(7, 6)][4:] == [3, 0] and table[(7, 1)][4:] == [0, 3]
held("T6", ok6)

print("T7  a guard on the argument: plain exact arithmetic on small powers")
PA = {n: T.power(T.Z_A, n) for n in range(-12, 13)}
PB = {n: T.power(T.Z_B, n) for n in range(-12, 13)}
PC = {n: T.power(T.Z_C, n) for n in range(-12, 13)}
units = []
for a in range(-12, 13):
    for b in range(-12, 13):
        ab = T.mul(PA[a], PB[b])
        for c in range(-12, 13):
            z = T.mul(ab, PC[c])
            if z[1] == 0 and abs(z[0]) == 1:
                units.append((a, b, c))
cubes = []
for a in range(-6, 7):
    for b in range(-6, 7):
        for c in range(-6, 7):
            z = T.mul(T.mul(PA[a], PB[b]), PC[c])
            for h in (0, 1):
                zz = T.mul(z, T.MINUS) if h else z
                if T.power(zz, 3) == T.ONE:
                    cubes.append((a, b, c, h))
print(f"  powers from -12 to 12 whose product is 1 or -1: {units}")
print(f"  powers from -6 to 6 and h = 0 or 1 whose product, cubed, is 1: {cubes}")
held("T7", units == [(0, 0, 0)] and cubes == [(0, 0, 0, 0)])

print("T8  one 2 x 2 x 3 box, whole-number arithmetic: thirds exactly when the nets are zero and the half turns even")
total = by_rule = by_thirds = both = nothing = odd_half = 0
for st in T.box_cycles(2, 2, 3):
    total += 1
    rule = T.closes_as_tape(st)
    thirds = T.back_by_thirds_exact(st)
    by_rule += rule
    by_thirds += thirds
    both += rule and thirds
    nothing += T.back_by_nothing_exact(st)
    a, b, c, half, _ = T.nets(st)
    odd_half += a == b == c == 0 and half % 2 == 1
print(f"  closed runs {total}; by the rule {by_rule}; back by a whole number of thirds {by_thirds}; both {both}; "
      f"back by nothing {nothing}")
print(f"  with the three nets zero and an odd number of half turns (back by half a turn): {odd_half}")
held("T8", total == 196674 and by_rule == by_thirds == both == nothing == 26154)

print("T9  a mirror keeps the kind of every way on and reverses its hand; a rotation keeps both (added after run 1)")
import itertools  # noqa: E402

ok9 = True
n_rot = n_mir = 0
for perm in itertools.permutations(range(3)):
    for signs in itertools.product((1, -1), repeat=3):
        m = [[0] * 3 for _ in range(3)]
        for i in range(3):
            m[i][perm[i]] = signs[i]
        m = tuple(tuple(r) for r in m)
        is_rot = m in T.ROTS
        n_rot += is_rot
        n_mir += not is_rot
        for (v, w), (d, size, hand) in T.WAY.items():
            d2, size2, hand2 = T.WAY[(T.apply(m, v), T.apply(m, w))]
            ok9 &= d2 == d and size2 == size and hand2 == (hand if is_rot else -hand)
print(f"  rotations {n_rot}, mirrors and turns with a mirror {n_mir}, pairs of steps {len(T.WAY)}")
held("T9", ok9 and n_rot == 24 and n_mir == 24)

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held. A look: it can kill, not crown.")
