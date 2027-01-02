"""What a mirror does to a tape's twist and to a coil's hand together: does "adds" stay "adds"?

A sandbox look, 30 December 2026 (UTC). Ours, unverified, not registered; it can kill and cannot crown.

WHY. Her objection of the day (notebook) to a line of ours in coil_twist_combo_look.py, "a mirror turns
every 'adds' into 'cancels'": "this doesnt make sense because the coil also reverses, so a canceling would
stay canceled, and add would stay add".

Our line took a twist's direction from the record's rule that a twist's sign is the color of the point,
which a mirror keeps. But a loop lies wholly on one color of point (check K1 of coil_hand_look.py), and it
holds an up's twist and a down's, which turn opposite ways. So within a loop the color cannot be what tells
the two directions apart. What does is the way the tape turns about its own line, and that is a turning.

WHAT THIS DOES. Exact checks of geometry on the lattice of sandbox/tape_rings_look.py, and a count. No
weight, no ruler, nothing measured. No ring is built.

CHECKS WRITTEN BEFORE THE FIRST RUN (M1 to M3 are geometry we expect to hold; M4 is arithmetic done by hand
first):

  M1  A mirror turns a turning by an angle about a line into a turning by minus that angle about the
      mirrored line (1,000 random lines and angles).
  M2  At every allowed turn (24 steps, 8 ways on) the mirrored turn is of the same kind (tight, wide bend,
      fold), of the opposite hand, and turns the tape's end by minus as much.
  M3  Along 2,000 random runs of 12 turns the mirrored run has minus the net tight turns, minus the net wide
      bends and minus the summed turning of the tape's end.
  M4  So with a twist's direction taken as the way the tape turns, a coil's hand times its twist's direction
      is the same after a mirror: "adds" stays "adds". Counted on three coils that balance (two of one hand
      and one of the other, either way round), an up's twist one way and a down's the other: no quark's
      coil adding, or all three, can be made only from up, up, down and up, down, down; one adding, or two,
      can be made from all four makeups. Where exactly one adds, the one that adds is an up in three ups and
      in up, up, down, and a down in up, down, down and in three downs.

RUN 1 (kept: out/mirror_twist_look_run1.txt): M1 to M4 held. Run 2 adds part 5 and changes nothing else.

Part 5 was added for her second message of the same hour, on our condition "three coils and no other" in
coil_twist_combo_look.py: "i don't think I meant this. proton is not 3 way symmetrical because it doesn't
have 3 of same that would need 3 way symmetry it has 2 of one and one of another so we are looking at folds
and bends." (spelling fixed). So three alike belong on a loop with three-way symmetry and a proton on the
ring of folds and wide bends.

CHECK WRITTEN BEFORE RUN 2 (geometry we expect to hold):

  M5  A turn of a third about any of the four corner lines, either way, keeps the kind and the hand of
      every allowed turn. So on a loop that is one piece laid down three times a third of a turn apart
      (same_hand_stretches_look.threefold_rings builds them so, each piece with its two hands in balance),
      the three matching stretches of coil are of one hand, and three alike twists on them all add or all
      cancel: never one adding and two cancelling.

RUN 2 (kept: out/mirror_twist_look_run2.txt): M1 to M5 held. Run 3 adds parts 6 to 8 and changes nothing
else.

Parts 6 to 8 were added for her next messages of the same evening: her "yes" to "is an antiparticle the
mirror image of its particle, every twist turned the other way and every coil of the other hand?"; and, to
our "a twist's direction is the sign of its charge": "no can it be the twist direction in relation to the
curl direction."

CHECKS WRITTEN BEFORE RUN 3 (both arithmetic done by hand first):

  M6  With the hands of three coils fixed, moving the twists from coil to coil changes how many add by two
      or by nothing. For up, up, down on coils that are two of one hand and one of the other: none or two
      add with the hands one way round, one or three with the hands the other way round. So "none adding"
      and "one adding" are never one move of a twist apart: a coil has to be of the other hand.
      (Noted after run 3, by hand: that is among the same three coils. A twist moved onto a spare coil of
      the other hand, which her "segments w/o twist are in the particle" allows, changes how many add by
      one. The drawing three_ups_puzzle_drawing.py shows that move.)
  M7  A mirror standing on a plane of points keeps the color of every point; a mirror standing halfway
      between two planes of points swaps the colors; both send steps to steps. So "the mirror image" and
      "on the other color of point" are not at odds: which color a mirror image lies on goes by where the
      mirror stands.

  8   (a table, no check written first) Three things that each come two ways: a twist's direction, the
      hand of its coil, and the direction of its curl if that is a third thing. A mirror reverses the first
      two (M2). For each candidate for the sign of a charge, three measured facts as tests: a mirror image
      keeps its charge; "every twist the other way and every coil of the other hand" (her yes, the curl
      not named) gives the opposite charge; and it keeps which coils add, so the weight under her
      combination is the same.

RUN 3 (kept: out/mirror_twist_look_run3.txt): M1 to M7 held. Run 4 adds part 9, rewords the closing lines of
part 8, and changes nothing else.

PART 8 WAS TOO NARROW (the fresh reader's audit of the same evening, docs/handoffs/AUDIT_2026-12-30.md, its
last part; checked and taken). Three faults. Its column C is the same on every row, so it tests no
candidate: two tests, not three. Its test B takes the curl as left alone in her antiparticle, which is our
assumption and not her word (her "yes" was to a question that did not name the curl). And it left
candidates out: the hand of the coil against the curl passes wherever the twist against the curl does, and
so does a mark that a mirror keeps and her antiparticle reverses. So "only the twist against the curl" was
wrong as written. What the checks are worth, from the same audit: M1 to M3 and M5 are identities of
geometry and M4, M6 and M7 arithmetic; none could have come out otherwise. They confirm her correction.

CHECK WRITTEN BEFORE RUN 4 (arithmetic done by hand first):

  M8  Take two facts from print as tests: A, a mirror image keeps its charge; B, an antiparticle has the
      opposite charge. A mirror reverses every twist and every coil's hand (M2), and so does her
      antiparticle (her "yes"). Let the curl's direction be a third mark, and let the mirror and the
      antiparticle each keep it or reverse it (four cases). Let the sign of a charge go by any of the
      seven products of the three marks. Then: where the mirror and the antiparticle do the same to the
      curl, no product passes both A and B (an antiparticle that is the whole mirror image cannot have
      both a kept and an opposite charge); where the mirror reverses the curl and the antiparticle keeps
      it, exactly two pass, the twist against the curl and the coil's hand against the curl; where the
      mirror keeps the curl and the antiparticle reverses it, exactly two pass, the curl alone and all
      three together.

Usage: python sandbox/mirror_twist_look.py
"""
from __future__ import annotations

import collections
import itertools
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, text: str) -> None:
    RESULTS.append((name, ok))
    print(f"  [{name}] {'HELD' if ok else 'FAILED as written'}: {text}")


def mirror(v):
    return (-v[0], v[1], v[2])


def way_on(v, w):
    """The one of the eight ways on that takes step v to step w."""
    found = [r for r in range(8) if R.T[r][v] == w]
    assert len(found) == 1
    return found[0]


def part_1() -> None:
    print("1. A turning in a mirror")
    rng = random.Random(20261230)
    worst = 0.0
    for _ in range(1000):
        axis = R._unit((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1)))
        ang = rng.uniform(-math.pi, math.pi)
        x = (rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-1, 1))
        seen = mirror(R._rot(axis, ang, x))               # the turned thing, seen in the mirror
        made = R._rot(mirror(axis), -ang, mirror(x))      # the mirrored thing, turned the other way
        worst = max(worst, max(abs(a - b) for a, b in zip(seen, made)))
    check("M1", worst < 1e-12, f"a mirror reverses a turning about a line; largest difference {worst:.1e}")
    print()


def part_2() -> None:
    print("2. Every allowed turn, and its mirror image")
    same_kind = opposite_hand = minus_end = 0
    n = 0
    by_kind = collections.defaultdict(set)
    for v in R.V:
        for r in range(8):
            w = R.T[r][v]
            r2 = way_on(mirror(v), mirror(w))
            n += 1
            same_kind += R.kind(v, r) == R.kind(mirror(v), r2)
            opposite_hand += R.hand(v, r) == -R.hand(mirror(v), r2)
            a, b = R.end_twist_degrees(v, r), R.end_twist_degrees(mirror(v), r2)
            minus_end += abs(a + b) < 1e-9
            by_kind[R.kind(v, r)].add(round(abs(a), 2))
    print(f"   turns read: {n}; same kind in the mirror: {same_kind}; opposite hand: {opposite_hand}; "
          f"the tape's end turned by minus as much: {minus_end}")
    for k in ("tight", "loose", "flat"):
        name = {"tight": "tight turn", "loose": "wide bend", "flat": "fold"}[k]
        print(f"   {name}: the end turns by {sorted(by_kind[k])} degrees either way")
    check("M2", same_kind == opposite_hand == minus_end == n,
          "the mirror keeps the kind of every turn, reverses its hand and reverses the turning of the tape's end")
    print()


def part_3() -> None:
    print("3. Runs of turns, and their mirror images")
    rng = random.Random(1232)
    ok = 0
    nonzero = 0
    for _ in range(2000):
        v = rng.choice(R.V)
        tot = [0, 0, 0.0]
        tot_m = [0, 0, 0.0]
        for _step in range(12):
            w = rng.choice(R.NEXT[v])
            t, l, _k = R.TURN[(v, w)]
            tm, lm, _km = R.TURN[(mirror(v), mirror(w))]
            tot[0] += t
            tot[1] += l
            tot[2] += R.end_twist_degrees(v, way_on(v, w))
            tot_m[0] += tm
            tot_m[1] += lm
            tot_m[2] += R.end_twist_degrees(mirror(v), way_on(mirror(v), mirror(w)))
            v = w
        ok += tot[0] == -tot_m[0] and tot[1] == -tot_m[1] and abs(tot[2] + tot_m[2]) < 1e-7
        nonzero += abs(tot[2]) > 1e-7
    check("M3", ok == 2000, f"{ok} of 2,000 runs reversed in all three counts ({nonzero} with a turning that is not nothing)")
    print()


NAMES = {(1, 1, 1): "three ups", (1, 1, -1): "up, up, down", (1, -1, -1): "up, down, down",
         (-1, -1, -1): "three downs"}


def part_4() -> None:
    print("4. Three coils that balance, a twist on each: how many quarks' coils add")
    print("   (a coil's hand and a twist's direction are both reversed by a mirror, so their product is kept;")
    print("    which product is called 'adds' is a convention, and the table reads the same either way up)")
    can = collections.defaultdict(set)
    adder = collections.defaultdict(set)
    kept = True
    for hands in ((1, 1, -1), (-1, -1, 1)):
        for t in itertools.product((1, -1), repeat=3):
            makeup = tuple(sorted(t, reverse=True))
            combo = tuple(h * x for h, x in zip(hands, t))
            mirrored = tuple((-h) * (-x) for h, x in zip(hands, t))
            kept = kept and combo == mirrored
            adds = combo.count(1)
            can[adds].add(makeup)
            if adds == 1:
                adder[makeup].add("an up" if t[combo.index(1)] == 1 else "a down")
    for adds in range(4):
        print(f"   {adds} adding: {', '.join(NAMES[m] for m in sorted(can[adds], reverse=True))}")
    print("   where exactly one adds, the one that adds is: "
          + "; ".join(f"{NAMES[m]}: {' or '.join(sorted(adder[m]))}" for m in sorted(adder, reverse=True)))
    two = {(1, 1, -1), (1, -1, -1)}
    ok = (kept and can[0] == two and can[3] == two and len(can[1]) == 4 and len(can[2]) == 4
          and adder[(1, 1, 1)] == {"an up"} and adder[(1, 1, -1)] == {"an up"}
          and adder[(1, -1, -1)] == {"a down"} and adder[(-1, -1, -1)] == {"a down"})
    check("M4", ok, "none or all three adding: up, up, down and up, down, down only; one or two adding: all four makeups")
    print()


def part_5() -> None:
    print("5. A turn of a third, and a loop that is one piece laid down three times (added for her second")
    print("   message; check M5 written before this run)")
    n = kept = 0
    for r in range(8):
        for (v, w), val in R.TURN.items():
            n += 1
            kept += R.TURN[(R.T[r][v], R.T[r][w])] == val
    print(f"   turns read, each turned a third about each corner line, each way: {n}; kind and hand kept: {kept}")
    print("   three matching stretches of one hand, a twist of one direction on each: all three add (3) or")
    print("   all three cancel (0); one adding and two cancelling cannot be made there")
    check("M5", kept == n, "a turn of a third keeps the kind and the hand of every turn")
    print()


def part_6() -> None:
    print("6. The hands of three coils fixed, the twists moved from coil to coil (check M6, before run 3)")
    table = {}
    for hands in ((-1, -1, 1), (1, 1, -1)):
        for makeup in ((1, 1, 1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)):
            counts = set()
            for t in set(itertools.permutations(makeup)):
                counts.add(sum(h * x == 1 for h, x in zip(hands, t)))
            table[(hands, makeup)] = sorted(counts)
    for hands in ((-1, -1, 1), (1, 1, -1)):
        name = "two coils of one hand, one of the other" if hands == (-1, -1, 1) else "the hands the other way round"
        print(f"   {name}:")
        for makeup in ((1, 1, 1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)):
            print(f"     {NAMES[makeup]:<15} how many can add: {' or '.join(str(c) for c in table[(hands, makeup)])}")
    by_two = all(b - a == 2 for v in table.values() for a, b in zip(v, v[1:]))
    uud = (table[((-1, -1, 1), (1, 1, -1))], table[((1, 1, -1), (1, 1, -1))])
    check("M6", by_two and uud == ([0, 2], [1, 3]),
          "moving twists among coils of fixed hands changes how many add by two; up, up, down: none or two one "
          "way round, one or three the other")
    print()


def part_7() -> None:
    print("7. Where the mirror stands, and the color of the points (check M7, before run 3)")
    box = [(x, y, z) for x in range(-3, 4) for y in range(-3, 4) for z in range(-3, 4)]
    on_points = all((-x + y + z) % 2 == (x + y + z) % 2 for x, y, z in box)
    between = all((1 - x + y + z) % 2 != (x + y + z) % 2 for x, y, z in box)
    steps = all(mirror(v) in R.V for v in R.V)       # the step is the same for both: a difference of points
    print(f"   a mirror on a plane of points (x to -x): every color kept: {on_points}")
    print(f"   a mirror halfway between two planes (x to 1 - x): every color swapped: {between}")
    print(f"   both send steps to steps: {steps}")
    check("M7", on_points and between and steps,
          "a mirror image lies on the same color or on the other, by where the mirror stands")
    print()


def part_8() -> None:
    print("8. What the sign of a charge can go by (a table, no check written first)")
    print("   t a twist's direction, h the hand of its coil, c the direction of its curl if that is a third thing.")
    print("   A: a mirror image keeps its charge.  B: every twist the other way and every coil of the other")
    print("   hand, the curl left alone, gives the opposite charge.  C: that change keeps which coils add.")
    print("     the sign of a charge goes by            a mirror reverses the curl   A     B     C")
    rows = [("the twist alone", ("t",), None),
            ("the twist against the coil", ("t", "h"), None),
            ("the twist against the curl", ("t", "c"), True),
            ("the twist against the curl", ("t", "c"), False)]
    for name, factors, curl_reversed in rows:
        mirror_flips = {"t": True, "h": True, "c": bool(curl_reversed)}
        anti_flips = {"t": True, "h": True, "c": False}
        a = sum(mirror_flips[f] for f in factors) % 2 == 0
        b = sum(anti_flips[f] for f in factors) % 2 == 1
        c = (anti_flips["t"] + anti_flips["h"]) % 2 == 0
        how = "-" if curl_reversed is None else ("yes" if curl_reversed else "no")
        print(f"     {name:<40} {how:<26} {'yes' if a else 'NO':<5} {'yes' if b else 'NO':<5} {'yes' if c else 'NO'}")
    print("   CORRECTED after the evening's audit (run 3 closed this part with \"only the twist against the curl")
    print("   ... passes all three\"; kept in out/mirror_twist_look_run3.txt). C is the same on every row and")
    print("   tests no candidate. \"The curl left alone\" in B is our assumption, not her word. Candidates were")
    print("   left out. Part 9 is the whole table.")
    print()


def part_9() -> None:
    print("9. The whole table (added after the evening's audit; check M8 written before this run)")
    print("   t a twist's direction, h the hand of its coil, c the direction of its curl as a third mark.")
    print("   A mirror reverses t and h (M2); so does her antiparticle (her \"yes\"). What each does to c is")
    print("   not in the record: four cases. A: a mirror image keeps its charge. B: an antiparticle has the")
    print("   opposite charge. Each cell: A then B.")
    marks = ("t", "h", "c")
    names = {("t",): "the twist alone", ("h",): "the coil's hand alone", ("c",): "the curl alone",
             ("t", "h"): "the twist against the coil's hand", ("t", "c"): "the twist against the curl",
             ("h", "c"): "the coil's hand against the curl", ("t", "h", "c"): "all three together"}
    cases = [(True, False, "mirror reverses c, antiparticle keeps it"),
             (True, True, "both reverse c"),
             (False, False, "both keep c"),
             (False, True, "mirror keeps c, antiparticle reverses it")]
    passing = collections.defaultdict(list)
    print("     the sign of a charge goes by          " + "".join(f"{i + 1:^11}" for i in range(4)))
    for size in (1, 2, 3):
        for factors in itertools.combinations(marks, size):
            cells = []
            for i, (m_c, a_c, _text) in enumerate(cases):
                mirror_flips = {"t": True, "h": True, "c": m_c}
                anti_flips = {"t": True, "h": True, "c": a_c}
                a = sum(mirror_flips[f] for f in factors) % 2 == 0
                b = sum(anti_flips[f] for f in factors) % 2 == 1
                if a and b:
                    passing[i].append(factors)
                cells.append(f"{'yes' if a else 'NO'} {'yes' if b else 'NO'}")
            print(f"     {names[factors]:<38}" + "".join(f"{c:^11}" for c in cells))
    for i, (_m, _a, text) in enumerate(cases):
        got = ", ".join(names[f] for f in passing[i]) or "none"
        print(f"   case {i + 1} ({text}): passes both: {got}")
    ok = (passing[0] == [("t", "c"), ("h", "c")] and not passing[1] and not passing[2]
          and passing[3] == [("c",), ("t", "h", "c")])
    check("M8", ok, "the mirror and the antiparticle alike on the curl: none passes; unlike: two pass, and "
                    "which two goes by which of them reverses the curl")
    print("   So the two facts force less than part 8 said. If her antiparticle is the whole mirror image")
    print("   (cases 2 and 3), A and B cannot both hold of it, whatever a charge goes by: then her mirror image")
    print("   is print's mirror and its exchange of matter for antimatter taken together, and print's plain")
    print("   mirror, which takes matter to matter, is a separate change her picture would owe. If both are")
    print("   to hold, a mirror and her antiparticle must differ on one more mark; the twist against the curl")
    print("   is one of four ways to carry it (cases 1 and 4). Which, if any, is hers to say.")
    print()


def main() -> None:
    print("A mirror, a tape's twist and a coil's hand. A look (30 December 2026, UTC; ours)")
    print()
    part_1()
    part_2()
    part_3()
    part_4()
    part_5()
    part_6()
    part_7()
    part_8()
    part_9()
    held = sum(ok for _n, ok in RESULTS)
    print(f"Checks written before the run: {held} of {len(RESULTS)} held"
          + ("" if held == len(RESULTS) else "; failed as written: " + ", ".join(n for n, ok in RESULTS if not ok)))


if __name__ == "__main__":
    main()
