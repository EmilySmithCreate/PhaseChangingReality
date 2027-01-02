"""Sandbox look, 30 December 2026 (UTC): a recheck of finding 2 of the day's audit. Ours; unaudited.

The record of earlier in the day said "three alike stretches at exact thirds need nine corners". The search
behind it (`same_hand_stretches_look.py`, part E) took only rings that are one piece laid down three times, a
third of a turn apart. That symmetry is enough for equal thirds; it was never shown to be needed. The audit
(`docs/handoffs/AUDIT_2026-12-30.md`, finding 2) reported a ring of eight wide bends, with no such symmetry,
whose three equal stretches of one hand sit at the corners of an equal-sided triangle. This look counts rings
of six, seven and eight corners of any kind with the repository's own ring functions and reports every such
trio.

No check was written first: the audit's finding was known before the run. What is asked: for each ring that
closes as tape, is there a trio of stretches of coil of one hand, equal in length, whose middles are equally
far apart in space? And are they equally spaced along the tape as well?

Limits: six corners to 12 tight turns, seven to 6, eight to 6 (the caps are passed on the command line).
Rings are counted through the first step (2, 1, 1) and up to where they start, so one shape appears in each
of its turnings; the list of trios is cut down to one line for each shape.

Run:  python sandbox/eight_corner_look.py            (under a minute)
Kept output: sandbox/out/eight_corner_look_run1.txt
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


def rings(k1, k2, cap):
    """Every ring of k1 + k2 corners (folds or wide bends) with at most cap tight turns that closes as tape."""
    u = (2, 1, 1)
    second = collections.defaultdict(list)
    for w in R.V:
        for d, v, s_t, s_l, nf, par, used in S._chains(w, k2, cap):
            if v == u:
                second[(w, d, s_t, s_l)].append((nf, par, used))
    seen = set()
    for d, v, s_t, s_l, nf, par, used in S._chains(u, k1, cap):
        for nf2, par2, used2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t, -s_l), ()):
            if used + used2 > cap:
                continue
            full = par + par2
            steps = R._expand(u, [(a, b) for a, b, _ in full])
            if not R._simple(steps):
                continue
            n = len(steps)
            c = min(tuple(steps[i:] + steps[:i]) for i in range(n))
            if c in seen:
                continue
            seen.add(c)
            yield full, steps


def report(k1, k2, cap):
    total = 0
    with_trio = 0
    found = []
    for full, steps in rings(k1, k2, cap):
        total += 1
        sig = [a for a, _, _ in full]
        ring = S.Ring(full, list(steps))
        trios = H.same_hand_trios(ring, sig)
        if trios:
            with_trio += 1
        for trio, sides, gaps in trios:
            if len({abs(sig[i]) for i in trio}) == 1 and sides[0] == sides[2]:
                turned = R.fold_holonomy_turns(list(steps))
                kinds = "".join(kd for _, _, kd in full)
                found.append((ring.tight, len(steps), kinds, tuple(sig), trio, float(sides[0]) ** 0.5,
                              [float(g) for g in gaps], abs(((turned * 3 + 0.5) % 1) - 0.5) / 3))
    print(f"{k1 + k2} corners, up to {cap} tight turns: {total} rings close as tape; {with_trio} have three stretches "
          f"of coil of one hand; trios of equal stretches at the corners of an equal-sided triangle: {len(found)}")
    shown = set()
    for row in sorted(found):
        key = (row[0], row[1], row[2].count("f"), row[2].count("l"), tuple(sorted(row[3])), round(row[5], 3),
               tuple(row[6]))
        if key in shown:
            continue
        shown.add(key)
        equal_along = len(set(row[6])) == 1
        print(f"   {row[0]} tight turns, {row[1]} steps, {row[2].count('f')} folds and {row[2].count('l')} wide bends, "
              f"stretches {row[3]}: the three middles {row[5]:.3f} cube edges apart; along the tape "
              f"{row[6]} steps apart ({'equal' if equal_along else 'not equal'}); the sticky side comes back "
              f"within {row[7]:.0e} of a turn")
    return found


def main(argv) -> None:
    cap6 = int(argv[1]) if len(argv) > 1 else 12
    cap7 = int(argv[2]) if len(argv) > 2 else 6
    cap8 = int(argv[3]) if len(argv) > 3 else 6
    print("Three equal stretches of one hand at the corners of an equal-sided triangle, with no symmetry asked for")
    print("(30 December 2026, UTC; ours; a recheck of the audit's finding 2; no check written first)")
    print()
    report(3, 3, cap6)
    report(4, 3, cap7)
    report(4, 4, cap8)
    print()
    print("So nine corners is the smallest only among rings with the one-third-turn symmetry. A ring of eight wide")
    print("bends and no fold holds such a trio, equal in space and not along the tape. Not read: seven corners above")
    print(f"{cap7} tight turns, eight above {cap8}, six above {cap6}.")


if __name__ == "__main__":
    main(sys.argv)
