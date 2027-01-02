"""A sandbox look (rule 16): no registration, no labels, it can kill and not crown. Ours, unaudited.

2 January 2027 (UTC). Her words of this day (chat on the laptop; spelling fixed):

  "the gaps between particles of one makeup are not whole coils. -> explain this in more detail"

  "I think that the coil reorganizes / the twist moves through the coil so that the twist/curl dynamic
   balances the particle. lengths of right hand left hand, separated by bend, fold, twist."

  and "confirmed", to our reading: a quark's curl is one whole turn of tight coil of one hand.

PART A. The gaps, laid out one by one (her question), and one new reading that her "confirmed" brings.
  If a curl is one whole turn of one hand and a coil is a curl without a twist, and every tight turn of a
  loop sits in a whole turn, then the hands balance only with an even number of whole turns in all (the
  record, 31 December and 1 January). Two particles of one makeup hold the same number of curls, so their
  coils differ by an even number. The gaps would then be whole multiples of TWO coils.

  Written before the run:
  A0 (the record's numbers must come back first; rule 2 and the handover's warning 5): a coil paying
      nothing is 6.9315 MeV; of the eleven gaps of sandbox/curl_each_look.py none is within a tenth of a
      whole number of coils; of the sixteen, one; sigma(1385)+ less sigma+ is 27.911 coils.
  A1 (arithmetic; it cannot fail once A0 holds, since 28 is even and no other gap is near any whole
      number): of the fourteen gaps that are not leptons, one is within a tenth of a coil of an even
      number of coils, where chance gives 1.4. The two lepton gaps are shown and not counted: an
      electron's ring holds no tight turn and a muon's ring is not chosen, so the even count does not
      reach them.

PART B. What sits between a stretch of coil of one hand and the next stretch (her "separated by bend,
  fold, twist"), on the smallest rings that hold one whole turn of tight coil: ten and eleven steps, her
  24 ways on. A twist is a turning of the tape's end and not a way on, so in a list of ways on "separated
  by a twist" can only show as the two hands meeting with nothing between.

  Written before the run:
  B0 (the record's counts must come back first): 26 closing rings at ten steps, 24 with the other hand's
      three tight turns in a row and 2 without; 74 at eleven steps, 32 and 42
      (sandbox/out/coil_layout_look_run2.txt).
  B1 (a known ring coming back, not a guess): at ten steps at least one closing ring has the two hands
      meeting with nothing between (the example kept in that output).
  B2 (OUR GUESS, it can fail): in fewer than a quarter of these 100 rings is any stretch of coil ended by
      a fold or by a wide bend; at this size the turn-arounds are half turns and quarter turns.

Nothing here reads a ring of the held-out census (7 to 14 coils as counted on 29 December): the rings are
of ten and eleven steps, at most 8 tight turns.
"""
from __future__ import annotations

import collections
import contextlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):  # the older looks print when imported; keep this output clean
    import curl_each_look as CE  # noqa: E402
    import review_packet_recheck_look as P  # noqa: E402
    import review_second_reply_look as RS  # noqa: E402

results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


# ----------------------------------------------------------------------------- part A
print("PART A. Same makeup, two weights: each gap in coils")
UNIT = 16 * P.U
print(f"  one part {P.U:.5f} MeV; a coil, 16 parts, {UNIT:.4f} MeV; two coils {2 * UNIT:.4f} MeV")
eleven = [(p[0], p[1], p[2], p[3]) for p in CE.PAIRS]
five = [(g[0], g[1], g[2], "three quarks, one strange or two; spin 3/2 less spin 1/2") for g in RS.GAPS]
LEPTONS = {"muon - electron", "tau - muon"}


def off_whole(c):
    return c - round(c)


def off_even(c):
    return c - 2 * round(c / 2)


print(f"    {'gap':24s} {'MeV':>9s} {'+-':>6s} {'coils':>8s} {'nearest whole':>14s} {'off':>7s} {'nearest even':>13s} {'off':>7s}   what the pair is")
rows = []
for name, d, s, note in eleven + five:
    c = d / UNIT
    rows.append((name, d, s, c))
    print(f"    {name:24s} {d:9.3f} {s:6.3f} {c:8.3f} {round(c):14d} {off_whole(c):+7.3f} {2 * round(c / 2):13d} {off_even(c):+7.3f}   {note}")
n11 = sum(1 for n, d, s, c in rows[:11] if abs(off_whole(c)) < 0.1)
n16 = sum(1 for n, d, s, c in rows if abs(off_whole(c)) < 0.1)
sig = next(c for n, d, s, c in rows if n == "sigma(1385)+ - sigma+")
held("A0 the record's numbers come back (6.9315; 0 of eleven; 1 of sixteen; 27.911)",
     abs(UNIT - 6.9315) < 5e-5 and n11 == 0 and n16 == 1 and abs(sig - 27.911) < 5e-4)
quarks = [r for r in rows if r[0] not in LEPTONS]
n_even = [r[0] for r in quarks if abs(off_even(r[3])) < 0.1]
print(f"  gaps that are not leptons: {len(quarks)}; within a tenth of a coil of an even number: {len(n_even)} {n_even};")
print(f"      chance gives {0.1 * len(quarks):.1f} (a window of 0.2 of a coil in every 2)")
held("A1 one of the fourteen is within a tenth of a coil of an even number of coils", len(quarks) == 14 and len(n_even) == 1)
coarse = [r[0] for r in rows if r[2] / UNIT > 0.06]
print(f"  known no better than 0.06 of a coil, so a tenth is a loose test for them: {coarse}")
offs = sorted(abs(off_whole(r[3])) for r in rows)
print(f"  distance from the nearest whole number, all sixteen, sorted: {', '.join(f'{o:.2f}' for o in offs)}")
print("      (numbers that had nothing to do with coils would spread evenly from 0.00 to 0.50)")

# ----------------------------------------------------------------------------- part B
print("\nPART B. What sits between stretches of coil, on the smallest rings through one whole turn of tight coil")
B1_, B2_, B3_ = (-2, -1, -1), (-1, -2, -1), (-1, -1, -2)
PREFIX = (B1_, B2_, B3_, B1_)
H0 = T.WAY[(B1_, B2_)][2]


def is_ring(loop):
    pts, end = T.points_of(list(loop))
    return end == (0, 0, 0) and len(set(pts)) == len(pts)


def search(n):
    out = []
    seq = list(PREFIX)
    pts, pos = T.points_of(seq)
    seen = set(pts)

    def rec(pos, left):
        if left == 0:
            if pos == (0, 0, 0) and seq[-1] != T.neg(seq[0]):
                out.append(tuple(seq))
            return
        seen.add(pos)
        for w in T.NEXT24[seq[-1]]:
            q = T.add(pos, w)
            if left == 1:
                if q != (0, 0, 0):
                    continue
            elif q in seen or T.dot(q, q) > 6 * (left - 1) * (left - 1):
                continue
            seq.append(w)
            rec(q, left - 1)
            seq.pop()
        seen.discard(pos)

    rec(pos, n - len(PREFIX))
    return out


def longest_run(hs, h):
    n = len(hs)
    best = 0
    for i in range(n):
        if hs[i] == h and hs[i - 1] != h:
            run = 1
            while hs[(i + run) % n] == h:
                run += 1
            best = max(best, run)
    return best


def short(kind):
    name = T.KIND_NAME[kind]
    if name.startswith("half turn"):
        return "half turn"
    if name.startswith("quarter turn"):
        return "quarter turn"
    return name


def between(loop):
    """Round the ring: the ways on between one stretch of tight turns and the next, as a list of tuples of
    kind names; and the hands of the two stretches each lies between. A stretch is a run of tight turns
    of one hand. Two stretches of different hand with nothing between give an empty tuple."""
    turns = T.turns_of(list(loop))
    n = len(turns)
    tight = [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in turns]
    start = next(i for i in range(n) if tight[i] != 0 and tight[i - 1] != tight[i])
    order = [(start + k) % n for k in range(n)]
    gaps = []
    cur = []
    last_hand = None
    for idx in order:
        h = tight[idx]
        if h != 0:
            if last_hand is not None and (cur or h != last_hand):
                gaps.append((tuple(cur), last_hand, h))
            cur = []
            last_hand = h
        else:
            cur.append(short(T.WAY[turns[idx]][0]))
    first_hand = tight[start]
    if cur or first_hand != last_hand:
        gaps.append((tuple(cur), last_hand, first_hand))
    return gaps


found = {}
tally = collections.Counter()
rings_with = collections.Counter()
n_rings = 0
for n in (10, 11):
    rings = [r for r in search(n) if is_ring(r)]
    closing = [r for r in rings if T.closes_as_tape(r)]
    in_row = 0
    for r in closing:
        hs = [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(list(r))]
        if longest_run(hs, -H0) >= 3:
            in_row += 1
        gaps = between(r)
        kinds_here = set()
        for seq, h1, h2 in gaps:
            tally[(seq, "hand changes" if h1 != h2 else "hand kept")] += 1
            if not seq:
                kinds_here.add("nothing between (the two hands meet)")
            if seq in (("fold",), ("wide bend",)):
                kinds_here.add("a stretch ended by one fold or one wide bend alone")
            if "fold" in seq or "wide bend" in seq:
                kinds_here.add("a fold or a wide bend somewhere between two stretches")
            for k in set(seq):
                kinds_here.add("holds: " + k)
        for k in kinds_here:
            rings_with[(n, k)] += 1
        n_rings += 1
    found[n] = (len(closing), in_row, len(closing) - in_row)
    print(f"  {n} steps: {len(rings)} rings through the whole turn, {len(closing)} close as tape; the other hand's three in a row {in_row}, not in a row {len(closing) - in_row}")
held("B0 the record's counts come back (26: 24 and 2; 74: 32 and 42)", found[10] == (26, 24, 2) and found[11] == (74, 32, 42))

print("  of the closing rings, how many have ...              at 10 steps   at 11 steps")
keys = sorted({k for (_, k) in rings_with})
for k in keys:
    print(f"    {k:52s} {rings_with[(10, k)]:6d} of 26   {rings_with[(11, k)]:6d} of 74")
held("B1 at ten steps some closing ring has the two hands meeting with nothing between",
     rings_with[(10, "nothing between (the two hands meet)")] >= 1)
fw = rings_with[(10, "a fold or a wide bend somewhere between two stretches")] + rings_with[(11, "a fold or a wide bend somewhere between two stretches")]
print(f"  rings in which a fold or a wide bend is among what ends a stretch: {fw} of {n_rings}")
held("B2 (our guess) fewer than a quarter of the 100 rings have a stretch ended by a fold or a wide bend", fw < n_rings / 4)

print("  what lies between one stretch and the next, every such place on the 100 rings, commonest first:")
for (seq, how), c in tally.most_common(14):
    label = "; ".join(seq) if seq else "nothing"
    print(f"    {c:5d}   {label:60s} {how}")
print(f"    ({len(tally)} different sequences in all)")

print("\nSUMMARY")
for name, ok in results:
    print(f"  {'held  ' if ok else 'FAILED'}  {name}")
print(f"  {sum(ok for _, ok in results)} of {len(results)} held")
