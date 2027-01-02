"""The down right next to an up, on the rings of a proton's kind (30 December 2026, UTC; ours; a sandbox look).

Her words, of panels a and b of our drawing of the three-ups puzzle
(sandbox/drawings/three_ups_puzzle_2026-12-30.png): "I thought the down would be found right next to the up,
I thought that's how the usual arrangement is?" Her arrangements, earlier the same day: "3 equidistant,
opposite hands twist together with one hand on other side, etc".

What is read. The 39 rings of a proton's kind (three folds, two wide bends, stretches of one hand, to 34
tight turns; sandbox/coil_twist_combo_look.py, part C). On each, every way to set up, up, down on three
different stretches of coil. Two stretches are "next to" each other when one corner (a fold or a wide bend)
is all that lies between them along the loop. "Paired, one across" is our reading of her second arrangement:
the down's coil next to exactly one up's coil, and the other up on the stretch next to neither of them (on a
loop of five stretches there is one such stretch).

Her combination for one quark is the hand of its coil with the direction of its twist. Which product is
called "adds" is a convention, so the rows below name what does not depend on it: all three alike, the down
unlike the two ups, or the two ups unlike each other.

Where on its coil a twist sits is not in the record, and nothing here places it: "next to" is said of whole
stretches of coil. Nothing here is a weight.

Checks, written before the run:
  N1 (exact)       in panel a as drawn, the down's coil is next to both ups' coils, and in panel b next to
                   one, with the other up on the stretch across
  N2 (arithmetic)  an up and a down on coils of different hands are alike in her combination; on coils of
                   one hand they are unlike
  N3 (a guess)     wherever the down's coil is next to an up's coil, the two coils are of different hands
  N4 (a guess)     in "paired, one across", the paired down and up are the nearest two of the three in space
                   (middles of the coils)

Usage: python sandbox/down_next_to_up_look.py
"""
from __future__ import annotations

import collections
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import coil_twist_combo_look as C  # noqa: E402
import same_hand_stretches_look as H  # noqa: E402
import three_ups_puzzle_drawing as P  # noqa: E402

TWIST = {"up": 1, "down": -1}
RESULTS = []


def check(name: str, ok: bool, text: str) -> None:
    RESULTS.append((name, ok))
    print(f"   [{'held' if ok else 'FAILED'}] {name}: {text}")


def sign(a: int) -> int:
    return (a > 0) - (a < 0)


def pattern(sig, u1, u2, d) -> str:
    r1, r2, rd = sign(sig[u1]), sign(sig[u2]), -sign(sig[d])
    if r1 != r2:
        return "the two ups unlike"
    return "all three alike" if rd == r1 else "the down unlike the ups"


def next_to(i: int, j: int, n: int) -> bool:
    return (i - j) % n in (1, n - 1)


def corner_between(kinds, i: int, j: int, n: int) -> str:
    """The kind of the one corner between two neighboring stretches (the corner after the earlier one)."""
    return kinds[i] if (j - i) % n == 1 else kinds[j]


def placements(sig):
    coil = [i for i, a in enumerate(sig) if a != 0]
    for u1, u2 in itertools.combinations(coil, 2):
        for d in coil:
            if d not in (u1, u2):
                yield u1, u2, d


def describe(sig, kinds, rg, u1, u2, d) -> str:
    n = len(sig)
    near = [u for u in (u1, u2) if next_to(u, d, n)]
    m = {i: H.stretch_middle(rg, i) for i in (u1, u2, d)}
    return (f"down's coil next to {len(near)} of the ups' coils; {pattern(sig, u1, u2, d)}; squared distances "
            f"between middles: down to each up {float(H.d2(m[d], m[u1])):.2f} and {float(H.d2(m[d], m[u2])):.2f}, "
            f"up to up {float(H.d2(m[u1], m[u2])):.2f}")


def main() -> None:
    print("The down right next to an up (30 December 2026; ours; a look)")
    print()

    # ------------------------------------------------------------------ 1: the ring that was drawn
    print("1. The ring of panels a and b, as drawn")
    full_p, ring_p = P.proton_ring()
    sig, kinds = C.read(full_p, ring_p)
    n = len(sig)
    order = " ".join(f"{a:+d}" if a else "0" for a in sig)
    ks = " ".join("fold" if k == "f" else "wide" for k in kinds)
    print(f"   stretches in order round the loop (tight turns, signed by hand; 0 is a single step): [{order}]")
    print(f"   the corner after each: {ks}")
    minus = [i for i, a in enumerate(sig) if a < 0]
    plus = [i for i, a in enumerate(sig) if a > 0]
    a_place = (minus[0], minus[1], plus[0])
    b_place = (minus[0], plus[1], plus[0])
    print("   panel a:", describe(sig, kinds, ring_p, *a_place))
    print("   panel b:", describe(sig, kinds, ring_p, *b_place))
    a_near = [u for u in a_place[:2] if next_to(u, a_place[2], n)]
    b_near = [u for u in b_place[:2] if next_to(u, b_place[2], n)]
    b_far = [u for u in b_place[:2] if u not in b_near]
    across = bool(b_far) and not next_to(b_far[0], b_place[2], n) and not next_to(b_far[0], b_near[0], n)
    check("N1", len(a_near) == 2 and len(b_near) == 1 and across,
          f"panel a: next to {len(a_near)} ups; panel b: next to {len(b_near)}, the other up across: {across}")
    print()

    # ------------------------------------------------------------------ 2: the arithmetic
    print("2. An up and a down on two coils (arithmetic)")
    ok = True
    for hu, hd in itertools.product((1, -1), repeat=2):
        alike = hu * TWIST["up"] == hd * TWIST["down"]
        ok &= alike == (hu != hd)
        print(f"   up on a coil of hand {hu:+d}, down on a coil of hand {hd:+d}: "
              f"{'alike (both add or both cancel)' if alike else 'unlike (one adds, one cancels)'}")
    check("N2", ok, "different hands, alike; one hand, unlike")
    print()

    # ------------------------------------------------------------------ 3: the 39 rings
    print("3. The 39 rings of a proton's kind: every way to set up, up, down on three coils")
    got = [(f, r) for f, r in C.rings(5, 34) if len(r.folds) == 3 and len(r.wides) == 2]
    print(f"   rings: {len(got)}")
    table = collections.Counter()          # (ups next to the down, pattern) -> ways
    rings_with = collections.defaultdict(set)
    pair_hands = collections.Counter()     # (same hand?, kind of corner) over neighboring down-up pairs
    paired = collections.Counter()         # pattern, in "paired, one across"
    paired_rings = collections.defaultdict(set)
    nearest = total_paired = 0
    for ri, (full, rg) in enumerate(got):
        sig, kinds = C.read(full, rg)
        n = len(sig)
        for u1, u2, d in placements(sig):
            near = [u for u in (u1, u2) if next_to(u, d, n)]
            pat = pattern(sig, u1, u2, d)
            table[(len(near), pat)] += 1
            rings_with[(len(near), pat)].add(ri)
            for u in near:
                pair_hands[(sign(sig[u]) == sign(sig[d]), corner_between(kinds, u, d, n) if (d - u) % n == 1
                            else corner_between(kinds, d, u, n))] += 1
            if len(near) == 1:
                other = u2 if near[0] == u1 else u1
                if not next_to(other, d, n) and not next_to(other, near[0], n):
                    paired[pat] += 1
                    paired_rings[pat].add(ri)
                    total_paired += 1
                    m = {i: H.stretch_middle(rg, i) for i in (u1, u2, d)}
                    d_pair = H.d2(m[d], m[near[0]])
                    nearest += d_pair < min(H.d2(m[d], m[other]), H.d2(m[near[0]], m[other]))
    pats = ("all three alike", "the down unlike the ups", "the two ups unlike")
    print("   ways (and rings that allow one), by how many ups' coils the down's coil is next to:")
    print(f"     {'next to':<10} " + "".join(f"{p:>28}" for p in pats))
    for k in (0, 1, 2):
        cells = "".join(f"{str(table[(k, p)]) + ' (' + str(len(rings_with[(k, p)])) + ')':>28}" for p in pats)
        print(f"     {k:<10} {cells}")
    print("   a down's coil next to an up's coil: the hands of the two coils, and the corner between them:")
    for same in (False, True):
        f, w = pair_hands[(same, "f")], pair_hands[(same, "l")]
        what = "one hand (unlike)" if same else "different hands (alike)"
        print(f"     {what:<26} fold {f:>5}   wide bend {w:>5}")
    same_n = pair_hands[(True, "f")] + pair_hands[(True, "l")]
    check("N3", same_n == 0, f"{same_n} neighboring down-and-up pairs sit on coils of one hand")
    print("   \"paired, one across\" (the down next to one up, the other up next to neither):")
    for p in pats:
        print(f"     {p:<26} {paired[p]:>5} ways on {len(paired_rings[p]):>2} rings")
    any_ring = set().union(*paired_rings.values()) if paired_rings else set()
    print(f"     rings that allow it at all: {len(any_ring)} of {len(got)}")
    check("N4", total_paired > 0 and nearest == total_paired,
          f"the paired down and up are the nearest two in {nearest} of {total_paired} ways")
    print()

    held = sum(ok for _n, ok in RESULTS)
    print(f"{held} of {len(RESULTS)} checks held" + ("" if held == len(RESULTS) else
          "; FAILED: " + ", ".join(nm for nm, ok in RESULTS if not ok)))


if __name__ == "__main__":
    main()
