"""Sandbox look, 30 December 2026 (UTC): is "both hands must balance" true of the tape at EVERY size?

Ours. A look: nothing registered, unaudited. It can kill; it cannot crown.

Why. On 30 December 2026 she kept two rules: "Tape closing and twist in thirds are kept". That a loop closes
as tape only when its right- and left-handed tight turns balance, and its wide bends likewise, is in the
record since 28 December: the handoff of that day (section 2, look 4) has the closing formula, checked on 604
rings, and an argument by hand that the two angles and a full turn are independent; the audit of 28 December
(finding 13) agreed and corrected two signs. This session had not rechecked either, and on 30 December wrote
of the balance as a count and of a near miss (`coil_hand_look.py`, 0.037 of a degree) as if a larger loop
might hit. This look rechecks the argument step by step, so that it is known whether one ever can.

The argument (the same as the handoff's and the audit's, written out; each step is checked below, the last
by exact whole-number arithmetic).

1. Carried rigidly round a corner line, the tape would come back unturned on every closed run of steps,
   because a rotation of the cube that brings a step back to itself is no rotation at all (no symmetry
   axis of the cube lies along a step (2, 1, 1)).
2. A plain fold differs from that rigid carry by a turn about the new step: nothing at a fold, and one
   fixed angle each for a tight turn and a wide bend, with the sign of the turn's hand. Call them A (tight)
   and B (wide). Exactly: cos A = -5/11 and cos B = 1/5.
3. Turns about the tape's own length add. So round any closed run of steps the sticky side comes back
   turned by minus ((net tight) x A + (net wide) x B), and the tape closes when that is a whole number of the
   parts its end may turn in (thirds, for her).
4. The whole-number step. Write z_A = (-5 + 4 s)/11 and z_B = (1 + 2 s)/5 with s x s = -6; these are the
   points on the unit circle at angles A and B. "t x A + l x B is a whole number of q-ths of a turn" says
   z_A^(q t) x z_B^(q l) = 1. Clearing the 11s and 5s gives an equation between numbers a + b s with a, b
   whole. Reading such a number with s = 7 and keeping remainders on division by 11 respects sums and
   products (7 x 7 = 49 = -6 + 55). Under that reading (-5 + 4 s) is 1 and the powers of 11 are 0, while
   (1 + 2 s) and (1 - 2 s) are 4 and 9, never 0. So the equation cannot hold unless the power of z_A is 0.
   Then z_B^(q l) = 1, and reading with s = 3 or s = 2 and remainders on division by 5 (9 = -6 + 15,
   4 = -6 + 10) gives the same contradiction unless the power of z_B is 0 too.
   So t = 0 and l = 0, for thirds and for any other whole-number part of a turn.

Checks written before the first run:
  P1  for all 24 steps and 8 turns, the fold's turn against the rigid carry has cosine exactly -5/11
      (tight), 1/5 (wide bend), 1 (fold), and its sign follows the turn's hand
  P2  round every closed run of steps tried (not only those that close in space), the eight rigid turns
      multiply to no turn at all (exact), and the fold's turning is the sum in step 3 (to a rounding error)
  P3  the remainders in step 4 are as written
  P4  by exact arithmetic, for every pair of powers from -60 to 60, z_A^m x z_B^n = 1 only at m = n = 0
  P5  the near miss: 14 tight turns of one hand and one wide bend the other way come to 0.037 of a degree
      off a whole number of thirds, and not to zero

Run:  python sandbox/tape_closing_proof_look.py     (seconds)
Kept output: sandbox/out/tape_closing_proof_look_run1.txt
"""
from __future__ import annotations

import math
import os
import random
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


# ----------------------------------------------------------------------------- exact vectors
def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def fold_exact(v, w, x):
    """x carried through a plain fold from step v to step w (the least turn taking v to w), in fractions.

    Rodrigues' formula with every square root cancelled: for steps of length root 6, the axis times the
    sine of the bend is (v x w)/6, and the bend's cosine is (v . w)/6.
    """
    d = F(dot(v, w), 6)
    k = cross(v, w)
    kk = dot(k, k)  # 36 - (v.w)^2, never zero for an allowed turn
    kx = cross(k, x)
    kd = dot(k, x)
    return tuple(x[i] * d + F(kx[i], 6) + F(k[i] * kd, kk) * (1 - d) for i in range(3))


def part_a():
    print("A. The fold's turn against the rigid carry, for all 24 steps and 8 turns (exact, in fractions)")
    want = {"tight": F(-5, 11), "loose": F(1, 5), "flat": F(1)}
    seen = {"tight": set(), "loose": set(), "flat": set()}
    signs = {"tight": set(), "loose": set()}
    ok = True
    for v in R.V:
        f = cross(v, (3, 5, -7))  # any whole-number vector across the step
        for r in range(8):
            w = R.T[r][v]
            k = R.kind(v, r)
            folded = fold_exact(v, w, f)
            turned = _rigid(r, f)
            c = F(dot(folded, turned)) / dot(f, f)
            seen[k].add(c)
            if c != want[k]:
                ok = False
            if k != "flat":
                side = dot(cross(folded, turned), w)  # its sign is the sign of the turn about the new step
                signs[k].add((1 if side > 0 else -1) * R.hand(v, r))
    for k in ("tight", "loose", "flat"):
        print(f"   {k:5s}: cosine of the turn {sorted(seen[k])}")
    print(f"   sign of the turn times the hand: tight {sorted(signs['tight'])}, wide bend {sorted(signs['loose'])}")
    print(f"   so A = {math.degrees(math.acos(-5 / 11)):.6f} and B = {math.degrees(math.acos(1 / 5)):.6f} degrees")
    one_sign = len(signs["tight"]) == 1 and len(signs["loose"]) == 1
    check("P1", ok and one_sign, "cosines -5/11, 1/5 and 1 on all 192 turns; the sign follows the hand"
          if ok and one_sign else "not as written")
    print()


def _rigid(r, x):
    """x turned a third of the way round pole r, as tape_rings_look turns a step (exact)."""
    s = R.AX[r]
    y = (x[0] * s[0], x[1] * s[1], x[2] * s[2])
    y = (y[2], y[0], y[1]) if R.SENSE[r] > 0 else (y[1], y[2], y[0])
    return (y[0] * s[0], y[1] * s[1], y[2] * s[2])


def part_b():
    print("B. Round a closed run of steps (it need not close in space): the rigid turns, and the sum")
    # the turn that takes one step to the next is unique
    which = {}
    unique = True
    for v in R.V:
        for r in range(8):
            key = (v, R.T[r][v])
            if key in which:
                unique = False
            which[key] = r
        # sanity: the rigid turn as written here is the one tape_rings_look uses
        for r in range(8):
            assert _rigid(r, v) == R.T[r][v]
    print(f"   one turn for each pair of neighboring steps: {unique}")
    rng = random.Random(20261230)
    a_t = math.acos(-5 / 11) / (2 * math.pi)
    a_l = math.acos(1 / 5) / (2 * math.pi)
    tried = 0
    identity = True
    worst = 0.0
    unbalanced = 0
    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    while tried < 20000:
        n = rng.randint(3, 60)
        steps = [rng.choice(R.V)]
        for _ in range(n - 1):
            steps.append(rng.choice(R.NEXT[steps[-1]]))
        if (steps[-1], steps[0]) not in R.TURN:
            continue
        tried += 1
        # the rigid turns, multiplied round the run, acting on the three axes
        img = list(basis)
        for i in range(n):
            r = which[(steps[i], steps[(i + 1) % n])]
            img = [_rigid(r, x) for x in img]
        if tuple(img) != basis:
            identity = False
        tt = sum(R.TURN[(steps[i], steps[(i + 1) % n])][0] for i in range(n))
        ll = sum(R.TURN[(steps[i], steps[(i + 1) % n])][1] for i in range(n))
        if tt or ll:
            unbalanced += 1
        got = R.fold_holonomy_turns(steps)
        want = -(tt * a_t + ll * a_l)
        worst = max(worst, abs(((got - want + 0.5) % 1) - 0.5))
    print(f"   {tried} closed runs of 3 to 60 steps tried, {unbalanced} of them not balanced")
    print(f"   the rigid turns multiply to no turn on every one: {identity}")
    print(f"   the fold's turning against minus ((net tight) x A + (net wide) x B): largest difference {worst:.2e} of a turn")
    check("P2", unique and identity and worst < 1e-9,
          "no turn from the rigid carry on any closed run; the folds' turning is the sum" if identity and worst < 1e-9
          else "not as written")
    print()


# ----------------------------------------------------------------------------- numbers a + b s, s*s = -6
def mul(x, y):
    return (x[0] * y[0] - 6 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def power(x, n):
    out = (F(1), F(0))
    for _ in range(n):
        out = mul(out, x)
    return out


def part_c():
    print("C. The whole-number step")
    g, d, dbar = (-5, 4), (1, 2), (1, -2)
    norm_g = g[0] * g[0] + 6 * g[1] * g[1]
    norm_d = d[0] * d[0] + 6 * d[1] * d[1]
    print(f"   (-5 + 4s) times its mirror (-5 - 4s) = {norm_g} = 11 x 11; (1 + 2s)(1 - 2s) = {norm_d} = 5 x 5")
    r11 = {name: (x[0] + 7 * x[1]) % 11 for name, x in (("-5+4s", g), ("1+2s", d), ("1-2s", dbar))}
    r5a = (d[0] + 3 * d[1]) % 5
    r5b = (dbar[0] + 2 * dbar[1]) % 5
    print(f"   s read as 7, remainders on division by 11 (7 x 7 + 6 = {7 * 7 + 6} = 5 x 11): {r11}")
    print(f"   s read as 3, remainder of (1 + 2s) on division by 5 (3 x 3 + 6 = {3 * 3 + 6}): {r5a}")
    print(f"   s read as 2, remainder of (1 - 2s) on division by 5 (2 x 2 + 6 = {2 * 2 + 6}): {r5b}")
    ok = (norm_g == 121 and norm_d == 25 and (7 * 7 + 6) % 11 == 0 and (3 * 3 + 6) % 5 == 0 and (2 * 2 + 6) % 5 == 0
          and r11 == {"-5+4s": 1, "1+2s": 4, "1-2s": 9} and r5a == 2 and r5b == 2)
    check("P3", ok, "remainders 1, 4, 9 on division by 11 and 2, 2 on division by 5; none is 0" if ok
          else "not as written")

    z_a = (F(-5, 11), F(4, 11))
    z_b = (F(1, 5), F(2, 5))
    inv_a = (F(-5, 11), F(-4, 11))
    inv_b = (F(1, 5), F(-2, 5))
    assert mul(z_a, inv_a) == (1, 0) and mul(z_b, inv_b) == (1, 0)
    top = 60
    pa = {m: power(z_a if m >= 0 else inv_a, abs(m)) for m in range(-top, top + 1)}
    pb = {n: power(z_b if n >= 0 else inv_b, abs(n)) for n in range(-top, top + 1)}
    hits = [(m, n) for m in pa for n in pb if mul(pa[m], pb[n]) == (1, 0)]
    print(f"   exact products z_A^m x z_B^n for m, n from {-top} to {top}: equal to 1 at {hits}")
    check("P4", hits == [(0, 0)], "only at m = n = 0" if hits == [(0, 0)] else f"also at {hits}")
    print()


def part_d():
    print("D. The near miss of coil_hand_look.py, by the sum")
    a = math.degrees(math.acos(-5 / 11))
    b = math.degrees(math.acos(1 / 5))
    total = 14 * a - b
    off = total - 120 * round(total / 120)
    print(f"   14 x A - B = {total:.6f} degrees = {total / 360:.6f} turns; nearest whole number of thirds "
          f"{round(total / 120)} thirds; off by {off:+.6f} of a degree")
    check("P5", 0.03 < abs(off) < 0.045, f"off by {abs(off):.3f} of a degree, and by part C never by nothing")
    best = []
    for t in range(1, 2001):
        for l in range(-6, 7):
            tot = t * a + l * b
            o = abs(tot - 120 * round(tot / 120))
            best.append((o, t, l))
    best.sort()
    print("   the five nearest among 1 to 2000 tight turns of one hand with -6 to +6 wide bends (not a prediction;")
    print("   a float count, to show how near a miss can come at larger sizes):")
    for o, t, l in best[:5]:
        print(f"      {t:5d} tight, {l:+d} wide: off by {o:.6f} of a degree")
    print()


def main() -> None:
    print("Does the tape close only with both hands in balance, at every size? A look (30 December 2026, UTC; ours)")
    print()
    part_a()
    part_b()
    part_c()
    part_d()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held.")
    print()
    print("What follows if the argument in this file's heading is sound (ours, unaudited): a closed run of steps")
    print("closes as tape, with its end turned only in thirds or in any other whole-number part of a turn, only when")
    print("its right- and left-handed tight turns balance and its wide bends balance. For every size. A loop with all")
    print("its coil of one hand then never closes as tape, however long.")


if __name__ == "__main__":
    main()
