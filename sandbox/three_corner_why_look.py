"""Why three corners hold no coil, and what a fold without twist allows: a sandbox look (30 December 2026,
UTC; ours; nothing registered).

WHY. Her words of 30 December (notebook): "The same stretch of coil isn't doing both twists, they are on diff
coils. Why can't there be bend in the lengths in the coil? Or a larger loop with stretches of coil between
the tight angles? And folds without twist are allowed , they are all involved in fold though, twists are".

WHAT THIS DOES. Exact counting on the lattice of sandbox/tape_rings_look.py (24 steps, eight turns from each:
two tight, two flat, four loose). No weight, no ruler, nothing measured. Rings at 7 coils or more are not
touched (the largest ring built here has 16 tight turns, under three coils).

  A  Four facts about one step and its turns, each checked over all 24 steps.
  B  Three corners, with ANY run of tight turns between them (either hand, in any order, any length): which
     rings can close at all. Done exactly for every length at once: the steps of the three runs must add up
     to nothing, and the whole set of ways for nine kinds of step to add up to nothing is found.
  C  Four folds: the rings that close as tape with up to 16 tight turns, and their stretches.

CHECKS WRITTEN BEFORE THE FIRST RUN (A1 to A4 and B1 reasoned by hand first; C1 is the count of 28 December
coming back):
  A1  Every step has exactly one corner line (pole) it spirals about: one of the four, in one direction.
  A2  A tight turn of either hand keeps that line and direction; three tight turns of one hand bring the
      step back to itself, moved four units along the line. So a stretch of coil runs straight.
  A3  Every fold and every wide bend moves the tape onto a different one of the four lines (never the same
      line, in either direction).
  A4  The four lines add up to nothing, and no three of them lie in one plane.
  B1  For three corners the only steps that can add up to nothing are one single step in each run: the bare
      triangle. No run of two or more steps is possible, of either hand, at any length.
  C1  Four folds close as tape with 4, 8 and 16 tight turns and not with 12.

Usage: python sandbox/three_corner_why_look.py
"""
from __future__ import annotations

import itertools
import os
import sys

import sympy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shape_numbers_look as S  # noqa: E402
import tape_rings_look as R  # noqa: E402

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


def neg(p):
    return (-p[0], -p[1], -p[2])


def line_of(v):
    """The directed corner line a step spirals about: the pole it makes its smallest angle with."""
    out = []
    for p in R.POLES:
        d = R.dot(v, p)
        if abs(d) == 4:
            out.append(p if d > 0 else neg(p))
    return out


def axis(d):
    return d if d in R.POLES else neg(d)


def part_a():
    print("A. One step and its turns (all 24 steps)")
    lines = {v: line_of(v) for v in R.V}
    check("A1", all(len(x) == 1 for x in lines.values()), "one line and direction for each step")
    fam = {v: lines[v][0] for v in R.V}

    keep, back = True, True
    for (v, w), (ht, _hl, kd) in R.TURN.items():
        if kd == "t":
            keep &= fam[w] == fam[v]
    for v in R.V:
        for h in (1, -1):
            seq = [v]
            for _ in range(3):
                nxt = [w for w in R.NEXT[seq[-1]] if R.TURN[(seq[-1], w)][2] == "t" and R.TURN[(seq[-1], w)][0] == h]
                assert len(nxt) == 1
                seq.append(nxt[0])
            moved = R.add(R.add(seq[0], seq[1]), seq[2])
            back &= seq[3] == v and moved == tuple(4 * c for c in fam[v])
    check("A2", keep and back, "tight turns keep the line; three of one hand move the step 4 units along it")

    changes = all(axis(fam[w]) != axis(fam[v]) for (v, w), (_a, _b, kd) in R.TURN.items() if kd in "fl")
    check("A3", changes, "every fold and every wide bend changes the line")

    total = tuple(sum(p[i] for p in R.POLES) for i in range(3))
    dets = [abs(sympy.Matrix(t).det()) for t in itertools.combinations(R.POLES, 3)]
    check("A4", total == (0, 0, 0) and all(d != 0 for d in dets), f"sum {total}; the four determinants {dets}")
    print()
    return fam


def part_b(fam):
    print("B. Three corners, any tight turns between them")
    family = {}
    for v, d in fam.items():
        family.setdefault(d, []).append(v)
    directed = sorted(family)
    cases = closing = 0
    beyond = []
    for trio in itertools.combinations(directed, 3):
        if len({axis(d) for d in trio}) < 3:      # by A3 the three runs lie on three different lines
            continue
        cases += 1
        steps = [v for d in trio for v in family[d]]
        # every way for these nine kinds of step, each used a whole number of times, to add up to nothing:
        # the corner rays of that set have at most four kinds in use
        support = set()
        for k in (2, 3, 4):
            for idx in itertools.combinations(range(9), k):
                m = sympy.Matrix([[steps[i][r] for i in idx] for r in range(3)])
                ns = m.nullspace()
                if len(ns) != 1:
                    continue
                vec = list(ns[0])
                if all(x > 0 for x in vec) or all(x < 0 for x in vec):
                    support.update(idx)
        if not support:
            continue
        closing += 1
        per_run = [sorted(i for i in support if i // 3 == r) for r in range(3)]
        if any(len(p) != 1 for p in per_run):
            beyond.append((trio, [[steps[i] for i in p] for p in per_run]))
        else:
            tri = [steps[p[0]] for p in per_run]
            assert R.add(R.add(tri[0], tri[1]), tri[2]) == (0, 0, 0)
    print(f"   {cases} choices of three lines with directions; {closing} can close at all;")
    print(f"   in each of those, exactly one kind of step in each run can be used: {not beyond}")
    check("B1", closing > 0 and not beyond,
          "three corners close only with one step in each run (the bare triangle), at any length, for either hand")
    if beyond:
        for trio, runs in beyond[:6]:
            print("   more than one kind of step possible:", trio, runs)
    print()


def part_c():
    print("C. Four folds (rings closing as tape, up to 16 tight turns)")
    u = (2, 1, 1)
    found = {}
    for d, v, s_t, s_l, nf, par, used in S._chains(u, 4, 16):
        if d != (0, 0, 0) or v != u or s_t != 0 or s_l != 0 or nf != 4:
            continue
        steps = R._expand(u, [(a, b) for a, b, _ in par])
        if not R._simple(steps):
            continue
        pattern = tuple(a for a, _b, _k in par)
        rot = [pattern[i:] + pattern[:i] for i in range(4)]
        rot += [tuple(-a for a in r) for r in rot] + [r[::-1] for r in rot] + [tuple(-a for a in r[::-1]) for r in rot]
        found.setdefault(used, set()).add(min(rot))
    for used in sorted(found):
        pats = sorted(found[used])
        print(f"   {used:2d} tight turns: stretches (tight turns, sign is the hand) {pats}")
    sizes = sorted(found)
    check("C1", sizes == [4, 8, 16], f"sizes found {sizes}")
    all_coil = {used: [p for p in found[used] if all(a != 0 for a in p)] for used in found}
    print("   Rings in which all four stretches hold at least one tight turn:",
          {used: len(v) for used, v in sorted(all_coil.items())})
    print()


def main() -> None:
    print("Why three corners hold no coil, and four folds: a look (30 December 2026, UTC; ours; exact counting)")
    print()
    fam = part_a()
    part_b(fam)
    part_c()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held.")


if __name__ == "__main__":
    main()
