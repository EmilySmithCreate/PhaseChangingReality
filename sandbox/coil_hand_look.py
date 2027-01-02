"""The hand of a coil: what a change of hand is on the lattice, and whether a loop can have all its coil of
one hand. A sandbox look (30 December 2026, UTC; ours; nothing registered).

WHY. Her words of 30 December (notebook), on the third drawing: "The stretches are not always through alike,
though sometimes there is a reverse twist that is right next to a twist or two lined up together with coils
and bends on the opposite space"; and "I thought, all matter coil is the same handedness, geometrically how
coil switching handedness look? Curl not anticurl in two hands?"

WHAT THIS DOES. Exact counting on the lattice of sandbox/tape_rings_look.py. No weight, no ruler, nothing
measured. The largest ring built has 18 tight turns (three coils); nothing at 7 coils or more is touched.

  A  The color of the points a loop runs through, and the hand of its tight turns: what a mirror does to
     each, and what a shift by one link does.
  B  What a tight turn of each hand does to the path, and what one hand followed at once by the other does.
  C  Loops whose tight turns are ALL of one hand: do any close in space, and how far round has the sticky
     side turned when they come back?
  D  The five-cornered rings (the proton's kind) read from the wiring: the order of folds, wide bends and
     stretches round the loop.

CHECKS WRITTEN BEFORE THE FIRST RUN:
  K1  Every step joins two points of one color. A mirror reverses the hand of every tight turn and keeps
      every point's color; a shift by one link reverses every point's color and keeps every hand.
  K2  A tight turn of one hand followed at once by a tight turn of the other brings back the first step, for
      all 24 steps and both orders: the path zigzags in a plane and makes no spiral.
  K3  No loop of three to six corners whose tight turns are all of one hand (and which has at least one)
      closes as tape: the sticky side never comes back within a millionth of a turn of a whole number of
      thirds.
  K4  At least one such loop closes in space (the path meets its own start, heading the way it set out).
  K5  In every five-cornered ring with 4, 10 or 16 tight turns, two of the three folds are a single step
      apart with no coil between them, and the two wide bends sit next to each other round the loop.

RUN 1 (kept): K1 to K4 held; K5 FAILED as written. Run 2 prints the corners of the nearest miss in part C
and its size in degrees, and changes nothing else. Run 3 adds part E. Run 4 adds to part E a table of the
loops with at most six corners, with and without a zigzag, and changes nothing else.

  E  Every loop of up to 12 steps that closes as tape, step by step with no stretches assumed: does any hold
     a tight turn of one hand followed at once by a tight turn of the other (a zigzag inside a closed loop)?

CHECK WRITTEN BEFORE PART E FIRST RAN:
  K6  Some loop of up to 12 steps that closes as tape holds such a zigzag.

Usage: python sandbox/coil_hand_look.py
"""
from __future__ import annotations

import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import same_hand_stretches_look as H  # noqa: E402
import shape_numbers_look as S  # noqa: E402
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


def turn_hand(v, w):
    """Signed hand of the tight turn from step v to step w (0 if the turn is not tight)."""
    return R.TURN[(v, w)][0]


def part_a():
    print("A. The color of a loop's points and the hand of its tight turns")
    even = all(sum(v) % 2 == 0 for v in R.V)
    print(f"   every one of the 24 steps moves the tape by an even count of links: {even},")
    print("   so a loop that starts on a black point stays on black points, and one on a white point on white")
    # mirror x -> -x: a symmetry of the set of steps; it keeps x + y + z odd or even
    mirror = lambda v: (-v[0], v[1], v[2])  # noqa: E731
    in_set = all(mirror(v) in R.V for v in R.V)
    flips = all(turn_hand(mirror(v), mirror(w)) == -turn_hand(v, w)
                for (v, w), (t, _l, k) in R.TURN.items() if k == "t")
    keeps_kind = all(R.TURN[(mirror(v), mirror(w))][2] == k for (v, w), (_t, _l, k) in R.TURN.items())
    color_kept = all((-x + y + z) % 2 == (x + y + z) % 2 for x in range(-2, 3) for y in range(-2, 3) for z in range(-2, 3))
    print(f"   a mirror (left for right): steps stay steps: {in_set}; tight stays tight, fold stays fold: {keeps_kind};")
    print(f"   the hand of every tight turn is reversed: {flips}; every point keeps its color: {color_kept}")
    # shift by one link (1, 0, 0): steps and turns are untouched, colors swap
    color_swapped = all((x + 1 + y + z) % 2 != (x + y + z) % 2 for x in range(-2, 3) for y in range(-2, 3) for z in range(-2, 3))
    print(f"   a shift of the whole loop by one link: every step and every hand is as it was; every color is swapped: {color_swapped}")
    print("   so the color of the points and the hand of the coil are two separate things: four kinds of loop,")
    print("   (black, as built), (black, mirrored), (white, as built), (white, mirrored)")
    check("K1", even and in_set and flips and keeps_kind and color_kept and color_swapped,
          "one color of point to a loop; a mirror turns the hands over and keeps the color; a shift does the reverse")
    print()


def part_b():
    print("B. What a tight turn of each hand does")
    same_line = True
    back = True
    for v in R.V:
        line = [p for p in R.POLES if abs(R.dot(v, p)) == 4]
        assert len(line) == 1
        for h in (1, -1):
            w = R.T[R._TIGHT[(v, h)]][v]
            same_line &= R.dot(w, line[0]) == R.dot(v, line[0])
            w2 = R.T[R._TIGHT[(w, -h)]][w]
            back &= w2 == v
    v = (2, 1, 1)
    wp = R.T[R._TIGHT[(v, 1)]][v]
    wm = R.T[R._TIGHT[(v, -1)]][v]
    print(f"   from the step {v}, along the corner line (1, 1, 1): one hand goes on to {wp}, the other to {wm};")
    print(f"   both keep the line and the direction along it (all 24 steps, both hands): {same_line}")
    print("   one hand winds round the line the way a common screw does, the other the opposite way")
    print(f"   one hand then at once the other brings back the first step (all 24 steps, both orders): {back}")
    print("   so with no corner between, a change of hand is a flat zigzag (step, other step, step again): no spiral")
    check("K2", same_line and back, "a hand and at once the other undo each other; a spiral needs one hand kept")
    print()


def one_hand_chains(v0, k, cap):
    """k segments from step v0: a stretch of tight turns of the + hand (or none), then any bend.

    Yields (end point, next step, segments, tight turns used).
    """
    def go(d, v, par, used, left):
        if left == 0:
            yield d, v, par, used
            return
        for a in range(cap - used + 1):
            if a:
                r = R._TIGHT[(v, 1)]
                d1 = R.add(d, R._disp(r, v, a))
                v1 = R._P[r][a % 3][v]
            else:
                d1, v1 = d, v
            e = R.add(d1, v1)
            for b, kd, _hb in R._BEND[v1]:
                yield from go(e, R.T[b][v1], par + ((a, b, kd),), used + a, left - 1)

    yield from go((0, 0, 0), v0, (), 0, k)


def part_c():
    print("C. Loops whose tight turns are all of one hand")
    u = (2, 1, 1)
    any_space = False
    never_tape = True
    closest = None
    for corners, cap in ((3, 18), (4, 18), (5, 18), (6, 12)):
        k1 = (corners + 1) // 2
        k2 = corners - k1
        second = collections.defaultdict(list)
        for w in R.V:
            for d, v, par, used in one_hand_chains(w, k2, cap):
                if v == u:
                    second[(w, d)].append((par, used))
        found = {}
        for d, v, par, used in one_hand_chains(u, k1, cap):
            for par2, used2 in second.get((v, (-d[0], -d[1], -d[2])), ()):
                tight = used + used2
                if tight == 0 or tight > cap:
                    continue
                full = par + par2
                steps = R._expand(u, [(x, b) for x, b, _ in full])
                if not R._simple(steps):
                    continue
                ring = S.Ring(full, steps)
                turned = R.fold_holonomy_turns(list(steps))
                off = abs(((turned * 3 + 0.5) % 1) - 0.5) / 3  # distance from a whole number of thirds, in turns
                kinds = "".join(sorted(kd for _x, _b, kd in full))
                found.setdefault(ring.key(), (tight, kinds, tuple(x for x, _b, _k in full), turned, off))
        sizes = collections.Counter(t for t, *_ in found.values())
        if found:
            any_space = True
            best = min(found.values(), key=lambda x: x[4])
            never_tape &= best[4] > 1e-6
            if closest is None or best[4] < closest[4]:
                closest = best
            by_folds = collections.Counter(k.count("f") for _t, k, *_ in found.values())
            print(f"   {corners} corners, up to {cap} tight turns: {len(found)} loops close in space; tight turns (how many loops): "
                  f"{dict(sorted(sizes.items()))}")
            print(f"      folds in them (how many loops): {dict(sorted(by_folds.items()))}; the nearest any comes to closing "
                  f"as tape: {best[0]} tight turns, stretches {best[2]}, {best[1].count('f')} fold(s) and "
                  f"{best[1].count('l')} wide bend(s), the sticky side {best[4]:.4f} of a turn "
                  f"({best[4] * 360:.3f} of a degree) off the nearest third")
        else:
            print(f"   {corners} corners, up to {cap} tight turns: no loop closes in space")
    if closest is not None:
        print(f"   over all of them the sticky side is never nearer than {closest[4]:.4f} of a turn to a whole number of thirds")
    check("K3", never_tape, "no loop with all its tight turns of one hand closes as tape at these sizes")
    check("K4", any_space, "such loops do close in space" if any_space else "no such loop closes even in space")
    print()


def part_d():
    print("D. The five-cornered rings read from the wiring")
    seen = collections.defaultdict(dict)
    for full, steps in S.five_corner_rings(16):
        ring = S.Ring(full, steps)
        seen[ring.tight].setdefault(ring.key(), full)
    ok = True
    for tight in sorted(seen):
        for full in seen[tight].values():
            n = len(full)
            # round the loop: corner j comes after stretch j; stretch j lies between corner j-1 and corner j
            kinds = [kd for _a, _b, kd in full]
            sig = [a for a, _b, _k in full]
            words = []
            for j in range(n):
                a = sig[j]
                words.append("one step" if a == 0 else f"coil of {abs(a)} ({'one' if a > 0 else 'other'} hand)")
                words.append("FOLD" if kinds[j] == "f" else "WIDE BEND")
            # folds a single step apart: a zero stretch whose two corners are both folds
            near = any(sig[j] == 0 and kinds[j] == "f" and kinds[j - 1] == "f" for j in range(n))
            wide_next = any(kinds[j] == "l" and kinds[(j + 1) % n] == "l" for j in range(n))
            between = [abs(sig[(j + 1) % n]) for j in range(n) if kinds[j] == "l" and kinds[(j + 1) % n] == "l"]
            ok &= near and wide_next
            print(f"   {tight:2d} tight turns: " + " - ".join(words))
            print(f"      two folds a single step apart: {near}; the two wide bends next to each other: {wide_next}"
                  + (f" (coil of {between[0]} between them)" if between else ""))
    check("K5", ok, "two folds a step apart and the two wide bends side by side, in every five-cornered ring read"
          if ok else "not so in every five-cornered ring read")
    print()


def balanced_rings(n):
    """Every self-avoiding closed ring of n steps through the first step (2, 1, 1) whose tight turns balance
    and whose loose turns balance, as step sequences, one for each ring up to where it starts."""
    u = (2, 1, 1)
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in R.V:
        for last, d, s_t, s_l, seq in R._walks(w, m, "tlf"):
            second[(w, last, d)].append((s_t, s_l, seq))
    seen = set()
    out = []
    for last, d, s_t, s_l, seq in R._walks(u, h, "tlf"):
        for w in R.NEXT[last]:
            j1 = R.TURN[(last, w)]
            for x in R.V:
                if (x, u) not in R.TURN:
                    continue
                j2 = R.TURN[(x, u)]
                for s_t2, s_l2, seq2 in second.get((w, x, (-d[0], -d[1], -d[2])), ()):
                    if s_t + s_t2 + j1[0] + j2[0] or s_l + s_l2 + j1[1] + j2[1]:
                        continue
                    full = seq + seq2
                    c = min(full[i:] + full[:i] for i in range(n))
                    if c in seen or not R._simple(full):
                        continue
                    seen.add(c)
                    out.append(full)
    return out


def part_e(nmax=12):
    print(f"E. Every loop of up to {nmax} steps that closes as tape, with no stretches assumed")
    total = with_zig = with_coil = 0
    first = None
    few = collections.Counter()   # loops with a zigzag and at most six corners: (folds, wide bends, tight turns)
    plain = collections.Counter()  # loops with a tight turn, no zigzag and at most six corners
    for n in range(3, nmax + 1):
        rings = balanced_rings(n)
        zig = 0
        coil = 0
        for full in rings:
            hands = [R.TURN[(full[i], full[(i + 1) % n])][0] for i in range(n)]
            has_zig = any(hands[i] * hands[(i + 1) % n] < 0 for i in range(n))
            zig += has_zig
            coil += any(hands)
            ks = collections.Counter(R.TURN[(full[i], full[(i + 1) % n])][2] for i in range(n))
            if any(hands) and ks["f"] + ks["l"] <= 6:
                (few if has_zig else plain)[(ks["f"], ks["l"], ks["t"])] += 1
            if has_zig and first is None:
                first = (n, "".join({1: "R", -1: "L", 0: R.TURN[(full[i], full[(i + 1) % n])][2]}[hands[i]]
                                    for i in range(n)))
        total += len(rings)
        with_zig += zig
        with_coil += coil
        print(f"   {n:2d} steps: {len(rings):6d} loops close as tape; {coil:6d} have a tight turn; "
              f"{zig:6d} hold one hand followed at once by the other")
    if first:
        print(f"   the smallest: {first[0]} steps, turns in order {first[1]} (R, L: a tight turn of one hand or the other; "
              "f: a fold; l: a wide bend)")
    print(f"   so of {with_coil} loops with a tight turn, {with_zig} hold a zigzag: there the hand changes with no corner between,")
    print("   and those two turns make no spiral. The counts by corners and stretches (a stretch is one hand between two")
    print("   corners) leave such loops out")
    print("   among loops with at most six corners (folds, wide bends, tight turns): how many, counted through one step")
    print("   and up to where they start, so that one shape is counted in each of its turnings:")
    for key in sorted(set(few) | set(plain)):
        print(f"      {key[0]} folds, {key[1]} wide bends, {key[2]:2d} tight turns: {plain.get(key, 0):5d} with stretches only, "
              f"{few.get(key, 0):5d} with a zigzag")
    check("K6", with_zig > 0, f"{with_zig} loops of up to {nmax} steps hold a zigzag" if with_zig
          else f"no loop of up to {nmax} steps that closes as tape holds a zigzag")
    print()


def main() -> None:
    print("The hand of a coil: a look (30 December 2026, UTC; ours; exact counting)")
    print()
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held.")


if __name__ == "__main__":
    main()
