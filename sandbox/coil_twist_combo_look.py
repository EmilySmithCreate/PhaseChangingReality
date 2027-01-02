"""The hand of a quark's coil with the direction of its twist: all three the same way, or one the other way.

A sandbox look, 30 December 2026 (UTC). Ours, unverified, not registered; it can kill and cannot crown.

WHY. Her words of the day (notebook; spelling fixed), after the quark details of a proton and the heavier
up, up, down were shown to her: "what about a combo where coil direction adds to twist direction rather than
cancels? the twist would want to move to the lighter arrangement hence fast change. why is heavier one also
equidistant? could have to do with separation between coil types. like twist types want to be close to
opposite but coil want to be close to same. non same does a fold at the direction."

WHAT THIS DOES. Counting only. No weight, no ruler, nothing measured, no number fitted.

  A  Three coils, one for each quark (her "A coil holds each quark"), and no other coil on the loop (ours;
     whether a stretch of coil may go without a twist is open and hers). The tape's closing rule (tight
     turns of the two hands in balance, at every size: tape_closing_proof_look.py) then fixes the hands.
     Each quark's twist has a direction, an up's one way and a down's the other (her "1/3 is a 2/3 going the
     wrong direction"). For each makeup and each way of putting the three twists on the three coils: do
     all three combine the same way (all add, or all cancel), or does one combine the other way? And, by
     her two rules as said, which pairs are drawn together by both rules, by one, by neither?
  B  The rings of the lattice (sandbox/tape_rings_look.py; rings made of stretches of one hand between
     corners, so none with a zigzag): which hold exactly three stretches of coil, with which hands; what
     kind of corner sits between neighboring stretches of coil of the same hand and of different hands;
     and how far apart the three coils' middles are.

CORRECTED the same day, on her objection ("this doesnt make sense because the coil also reverses, so a
canceling would stay canceled, and add would stay add"): the paragraph below is WRONG for a tape. A twist is a
turning of the tape about its own line, and a mirror reverses a turning as it reverses a coil's hand
(mirror_twist_look.py, checks M1 to M3), so "adds" stays "adds" and "cancels" stays "cancels". The paragraph
took a twist's direction from the color of the points, but a loop lies on one color and holds twists of both
directions. Nothing computed here changes: parts A to D count "all the same way" against "one the other
way" and the hands on the rings, which stand. What changes is the reading: "all add" and "all cancel" are
two different things, and the count by how many add is in mirror_twist_look.py, part 4. Also hers, the same
hour: "three coils and no other" (the condition of part A, ours) is not what she meant; a proton's loop is
the ring of folds and wide bends. The kept outputs are as they were.

What a mirror does (known, exact: check K1 of coil_hand_look.py): it reverses every hand and keeps the color
of every point. By the record a twist's sign goes by that color. So a mirror turns "adds" into "cancels"
for every quark at once: "all add" is the mirror image of "all cancel". "All three the same way" against
"one the other way" is unchanged by a mirror and by any turning of the loop. Only that is counted here.

CHECKS WRITTEN BEFORE THE FIRST RUN. A1 and A2 are arithmetic done by hand first. L1 to L4 are guesses that
can fail.

  A1  With three coils of 1 to 12 tight turns each, no choice with all three of one hand balances; every
      balanced choice has two of one hand and one of the other, the odd one holding as many tight turns as
      the other two together.
  A2  "All three the same way" can be made from up, up, down and from up, down, down, in one way each (the
      odd twist on the odd-hand coil), and from no other makeup; "one the other way" can be made from all
      four makeups (three ups; up, up, down; up, down, down; three downs).
  L1  (a guess) At least one ring of the proton's kind (five corners: three folds, two wide bends) with at
      most 34 tight turns has exactly three stretches holding coil.
  L2  (a guess; her "non same does a fold at the direction") On every ring read, wherever two neighboring
      stretches of coil are of different hands, the corner between them is a fold.
  L3  (a guess) Wherever two neighboring stretches of coil are of the same hand, the corner between them is
      a wide bend.
  L4  (a guess; her "coil want to be close to same") On every ring with exactly three stretches of coil,
      the middles of the two of one hand are nearer to each other than either is to the third.

RUN 1 (kept: out/coil_twist_combo_look_run1.txt): A1 and A2 held; L1, L2, L3 and L4 FAILED as written. No
ring of the proton's kind holds exactly three stretches of coil (they hold four or five), so part A's "no
other coil" is not what those rings are. Run 2 adds part C and changes nothing else.

  C  (added after run 1, having seen L1 fail; a table, with no check written first) On the rings of the
     proton's kind: how many stretches of coil of each hand; and of the ways to pick three stretches of
     coil for the three quarks, how many are three of one hand and how many two and one.

RUN 2 (kept: out/coil_twist_combo_look_run2.txt): parts A and B as in run 1. Run 3 adds part D and changes
nothing else.

  D  (added after run 2, having seen L2 and L3 fail; a count, with no check written first) Her "non same
     does a fold at the direction" taken as a rule that picks rings: on how many rings is every corner
     between two stretches of coil of different hands a fold; and on how many of those is every fold that
     sits between two stretches of coil a change of hand. (Going once round a loop the hand changes an even
     number of times, so a loop whose every stretch holds coil cannot have a change of hand at each of an
     odd number of folds and nowhere else.)

Largest ring built: 34 tight turns (under six coils). Nothing at 7 coils or more is touched.

Usage: python sandbox/coil_twist_combo_look.py
"""
from __future__ import annotations

import collections
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import same_hand_stretches_look as H  # noqa: E402
import shape_numbers_look as S  # noqa: E402
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, text: str) -> None:
    RESULTS.append((name, ok, text))
    print(f"  [{name}] {'HELD' if ok else 'FAILED as written'}: {text}")


# ----------------------------------------------------------------------------- A: counting
NAMES = {(1, 1, 1): "three ups", (1, 1, -1): "up, up, down", (1, -1, -1): "up, down, down",
         (-1, -1, -1): "three downs"}


def part_a() -> None:
    print("A. Three coils, one for each quark, and no other coil on the loop")
    balanced = collections.Counter()
    odd_is_sum = True
    for a in itertools.product(range(1, 13), repeat=3):
        for h in itertools.product((1, -1), repeat=3):
            if sum(x * y for x, y in zip(a, h)) != 0:
                continue
            same = len(set(h))
            balanced["all of one hand" if same == 1 else "two and one"] += 1
            odd = [i for i in range(3) if list(h).count(h[i]) == 1]
            if len(odd) != 1 or a[odd[0]] != sum(a) - a[odd[0]]:
                odd_is_sum = False
    print(f"   balanced choices, 1 to 12 tight turns a coil: {dict(balanced)}")
    check("A1", balanced["all of one hand"] == 0 and balanced["two and one"] > 0 and odd_is_sum,
          "three coils that balance are two of one hand and one of the other, the odd one as long as "
          "the other two together")

    # hands (+, +, -): coils 0 and 1 alike, coil 2 the odd one. Twist: up +1, down -1.
    hands = (1, 1, -1)
    table = collections.defaultdict(lambda: {"same": set(), "other": set()})
    pulls = {}
    for t in itertools.product((1, -1), repeat=3):
        makeup = tuple(sorted(t, reverse=True))
        combo = tuple(h * x for h, x in zip(hands, t))
        kind = "same" if len(set(combo)) == 1 else "other"
        # placements that differ only by exchanging the two like-hand coils are one placement
        place = (tuple(sorted(t[:2], reverse=True)), t[2])
        table[makeup][kind].add(place)
        both = one = none = 0
        for i, j in itertools.combinations(range(3), 2):
            n = (t[i] != t[j]) + (hands[i] == hands[j])
            both += n == 2
            one += n == 1
            none += n == 0
        pulls[(makeup, kind, place)] = (both, one, none)
    print("   makeup            all three the same way     one the other way")
    for makeup in ((1, 1, 1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)):
        print(f"   {NAMES[makeup]:<17} {len(table[makeup]['same']):>10} placement(s)     "
              f"{len(table[makeup]['other']):>10} placement(s)")
    same = [m for m in table if table[m]["same"]]
    other = [m for m in table if table[m]["other"]]
    ok = (sorted(same) == sorted([(1, 1, -1), (1, -1, -1)]) and len(other) == 4
          and all(len(table[m]["same"]) == 1 for m in same)
          and all(p[1] != p[0][0] and p[0][0] == p[0][1] for m in same for p in table[m]["same"]))
    check("A2", ok, f"'all the same way': {', '.join(NAMES[m] for m in sorted(same, reverse=True))} "
                    f"(the odd twist on the odd-hand coil); 'one the other way': all {len(other)} makeups")
    print("   pairs drawn together by her two rules as said (a twist to an opposite twist; a coil to coil")
    print("   of the same hand): by both rules, by one, by neither")
    for (makeup, kind, place), v in sorted(pulls.items(), key=lambda kv: (-sum(kv[0][0]), kv[0][1])):
        where = ("odd twist on the odd-hand coil" if kind == "same" else
                 "all alike" if len(set(makeup)) == 1 else "odd twist on a like-hand coil")
        print(f"     {NAMES[makeup]:<15} {('all the same way' if kind == 'same' else 'one the other way'):<18}"
              f" ({where}): both {v[0]}, one {v[1]}, neither {v[2]}")
    print("   (a pair drawn by both rules is always an up and a down on coils of one hand)")
    print()


# ----------------------------------------------------------------------------- B: the lattice
def rings(corners: int, cap: int):
    """Every ring of `corners` corners made of stretches of one hand, closing as tape, at most cap tight
    turns; one of each shape (Ring.key)."""
    u = (2, 1, 1)
    k1 = (corners + 1) // 2
    k2 = corners - k1
    second = collections.defaultdict(list)
    for w in R.V:
        for d, v, s_t, s_l, nf, par, used in S._chains(w, k2, cap):
            if v == u:
                second[(w, d, s_t, s_l)].append((par, used))
    out = {}
    for d, v, s_t, s_l, nf, par, used in S._chains(u, k1, cap):
        for par2, used2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t, -s_l), ()):
            if used + used2 > cap or used + used2 == 0:
                continue
            full = par + par2
            steps = R._expand(u, [(a, b) for a, b, _ in full])
            if R._simple(steps):
                rg = S.Ring(full, steps)
                out.setdefault(rg.key(), (full, rg))
    return list(out.values())


def read(full, rg):
    """Signed tight turns of each stretch, and the kind of the corner after each stretch."""
    sig = [a for a, _b, _k in full]
    kinds = [k for _a, _b, k in full]
    return sig, kinds


def part_b() -> None:
    print("B. The rings of the lattice (stretches of one hand between corners; none with a zigzag)")
    sets = [(4, 24), (5, 34), (6, 12)]
    corner_table = collections.Counter()   # (corners, same hand?, kind of corner)
    three = []                             # rings with exactly three stretches of coil
    l1 = 0
    all_one_hand = 0
    for corners, cap in sets:
        got = rings(corners, cap)
        by_coils = collections.Counter()
        for full, rg in got:
            sig, kinds = read(full, rg)
            coil = [i for i, a in enumerate(sig) if a != 0]
            by_coils[len(coil)] += 1
            n = len(sig)
            for i in range(n):
                j = (i + 1) % n
                if sig[i] != 0 and sig[j] != 0:
                    corner_table[(corners, (sig[i] > 0) == (sig[j] > 0), kinds[i])] += 1
            if len(coil) == 3:
                hs = [sig[i] > 0 for i in coil]
                if len(set(hs)) == 1:
                    all_one_hand += 1
                three.append((corners, full, rg, sig, kinds, coil))
                if corners == 5 and len(rg.folds) == 3 and len(rg.wides) == 2:
                    l1 += 1
        print(f"   {corners} corners, to {cap} tight turns: {len(got)} rings; by the number of stretches "
              f"holding coil: {dict(sorted(by_coils.items()))}")
    check("L1", l1 > 0, f"{l1} rings of the proton's kind hold exactly three stretches of coil")
    print(f"   rings with exactly three stretches of coil: {len(three)}; all three of one hand: {all_one_hand}")

    print("   the corner between two neighboring stretches of coil:")
    print("     corners   hands       fold   wide bend")
    diff_wide = same_fold = 0
    for corners, _cap in sets:
        for same in (False, True):
            f = corner_table[(corners, same, "f")]
            w = corner_table[(corners, same, "l")]
            print(f"     {corners:>7}   {'same' if same else 'different':<9} {f:>6} {w:>11}")
            if same:
                same_fold += f
            else:
                diff_wide += w
    check("L2", diff_wide == 0, f"{diff_wide} corners between coils of different hands are wide bends")
    check("L3", same_fold == 0, f"{same_fold} corners between coils of the same hand are folds")

    print("   the rings with exactly three stretches of coil (tight turns signed by hand; corners in order")
    print("   round the loop, f a fold, w a wide bend; squared distances between the coils' middles):")
    nearer = 0
    for corners, full, rg, sig, kinds, coil in three:
        hs = [sig[i] > 0 for i in coil]
        odd = [k for k in range(3) if hs.count(hs[k]) == 1][0]
        like = [k for k in range(3) if k != odd]
        m = [H.stretch_middle(rg, i) for i in coil]
        d_like = H.d2(m[like[0]], m[like[1]])
        d_odd = [H.d2(m[odd], m[k]) for k in like]
        ok = d_like < min(d_odd)
        nearer += ok
        order = " ".join(f"{a:+d}" if a else "0" for a in sig)
        ks = "".join("f" if k == "f" else "w" for k in kinds)
        print(f"     {corners} corners, {rg.tight:>2} tight turns: stretches [{order}], corners {ks}; "
              f"like-hand pair {float(d_like):.2f}, odd to each {float(d_odd[0]):.2f} and {float(d_odd[1]):.2f}"
              f"{'' if ok else '   <- the like-hand pair is not the nearest'}")
    check("L4", bool(three) and nearer == len(three),
          f"the two coils of one hand are the nearest pair on {nearer} of {len(three)} rings")
    print()


def part_c() -> None:
    print("C. The proton's kind of ring (three folds, two wide bends), to 34 tight turns: the hands of its")
    print("   stretches of coil (added after run 1; a table, no check written first)")
    by = collections.defaultdict(lambda: [0, 0, 0, 0])   # (tight, coils of each hand) -> rings, 3 alike, 2+1, any 3 alike
    for full, rg in rings(5, 34):
        if not (len(rg.folds) == 3 and len(rg.wides) == 2):
            continue
        sig, _kinds = read(full, rg)
        hs = [a > 0 for a in sig if a != 0]
        pos, neg = hs.count(True), hs.count(False)
        alike = two_one = 0
        for trio in itertools.combinations(hs, 3):
            if len(set(trio)) == 1:
                alike += 1
            else:
                two_one += 1
        row = by[(rg.tight, tuple(sorted((pos, neg), reverse=True)))]
        row[0] += 1
        row[1] += alike
        row[2] += two_one
        row[3] += alike > 0
    print("     tight turns   coils of each hand   rings   picks of three: one hand   two and one"
          "   rings with a pick of one hand")
    tot = [0, 0, 0, 0]
    for (tight, split), row in sorted(by.items()):
        print(f"     {tight:>11}   {split[0]} and {split[1]:<14} {row[0]:>7} {row[1]:>25} {row[2]:>13} {row[3]:>31}")
        tot = [x + y for x, y in zip(tot, row)]
    print(f"     {'all':>11}   {'':<20} {tot[0]:>7} {tot[1]:>25} {tot[2]:>13} {tot[3]:>31}")
    print()


def part_d() -> None:
    print("D. Her 'non same does a fold at the direction' as a rule that picks rings (added after run 2; a")
    print("   count, no check written first)")
    print("     rings                               all   every change of hand at a fold   and every fold"
          " between coils a change")
    for corners, cap, label, want in ((4, 24, "4 corners, to 24 tight turns", None),
                                      (5, 34, "the proton's kind, to 34", (3, 2)),
                                      (6, 12, "6 corners, to 12", None)):
        n = one = both = 0
        kept = collections.Counter()
        for full, rg in rings(corners, cap):
            if want and (len(rg.folds), len(rg.wides)) != want:
                continue
            sig, kinds = read(full, rg)
            m = len(sig)
            pairs = [(i, (i + 1) % m) for i in range(m) if sig[i] != 0 and sig[(i + 1) % m] != 0]
            a = all(kinds[i] == "f" for i, j in pairs if (sig[i] > 0) != (sig[j] > 0))
            b = all((sig[i] > 0) != (sig[j] > 0) for i, j in pairs if kinds[i] == "f")
            n += 1
            one += a
            both += a and b
            if a and b:
                kept[rg.tight] += 1
        print(f"     {label:<32} {n:>6} {one:>32} {both:>38}"
              + (f"   (tight turns: {dict(sorted(kept.items()))})" if kept else ""))
    print()


def main() -> None:
    print("The hand of a quark's coil with the direction of its twist. A look (30 December 2026, UTC; ours)")
    print()
    part_a()
    part_b()
    part_c()
    part_d()
    held = sum(ok for _n, ok, _t in RESULTS)
    print(f"Checks written before the run: {held} of {len(RESULTS)} held"
          + ("" if held == len(RESULTS) else "; failed as written: "
             + ", ".join(n for n, ok, _t in RESULTS if not ok)))


if __name__ == "__main__":
    main()
