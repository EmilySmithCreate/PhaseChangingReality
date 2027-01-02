"""31 December 2026 (UTC): a loop in one 2 x 2 x 3 box; three colors (hers)

A LOOK, not a result (rule 16): exact counts of the rings that fit in one box. It can kill, not crown.

HER WORDS (31 December 2026, UTC, typing fixed; as typed in the notebook), said after our line that on
the tape the sign of a charge is not the color of the points: "I think the color is more about which box
in the hypothetical 2x2x3 the quark lives in. the structure requires 3 colors. maybe that means each loop
takes up only cells in a single 2x2x3 at a time, maybe they can be more spread out when they have a bunch
of coils, but i think we should first test with the 2x2x3 box, where vibration shifts position to a
different box in the locality, based on how wide spread the particle and its charge is in observation".

HOW IT IS READ (ours, hers to correct). Two things are called "color" in this record: a point is black or
white (two), and a step has one of three directions, the way its two-cube box points (three). Her line is
about the three: standing from 26 December, "a quark's color is the direction its two-cube box points",
and six two-cube boxes fill a 2 x 2 x 3 box. New this day: a loop takes up one 2 x 2 x 3 box at a time;
with a lot of coil it may spread further; vibration shifts it to another box nearby, and how widely a
particle and its charge are seen spread is the width of that shifting.

WHAT IT USES
  The handover's lattice and its code, unchanged (`docs/handoffs/geometry_handover_2026-12-31/
  tape_lattice.py`): the 24 steps, the eight turns on from each, tight turns, wide bends and folds, the
  closing rule (both nets zero), and its eight example rings.
  The record's counts of 25 and 26 December (`docs/handoffs/HANDOFF_2026-12-26_tracks_in_one_place.md`,
  L1 and L2): triangles of box diagonals in a 2 x 2 x 2 block, 8, and in a 2 x 2 x 3 block, 16; three
  steps close only with one of each direction.
  A box of a by b by c cubes holds (a+1)(b+1)(c+1) points; a ring here is a closed run of steps that
  stays on those points, visits none twice, and turns only by the eight allowed turns. A ring and the
  same ring run backward count once. Not counted: anything toward the share of dark to ordinary matter
  (parked by her, 26 December).

CHECKS, written before the run
  B0  Reproduce first: the three-step rings number 8 in a 2 x 2 x 2 box and 16 in a 2 x 2 x 3 box (the
      record's L1). (Could fail: this count also asks for allowed turns, which L1 did not.)
  B1  "The structure requires 3 colors": every three-step ring holds one step of each color (the
      record's L2). And a count with no guess: of the longer rings in the box, how many hold all three
      step colors and how many only two.
  B2  The triangle (R-1) and the record's ring for a neutrino (R-2) fit in one 2 x 2 x 3 box; the
      smallest six-fold ring of a proton's kind in the handover (R-5, 24 steps) does not. (Could fail
      for R-1 and R-2; R-5 cannot fit: a ring lies on points of one color and the box has 18 of each.)
  B3  No ring in one box has more than 18 steps, so none holds more than 18 tight turns, three coils;
      the fit for a proton is about 134 coils. (The bound is arithmetic.) A count with no guess: the
      most tight turns a ring in the box reaches at all, and the most on a ring that closes as tape.
  B4  A count with no guess: every ring that fits in the box, by its number of steps, whether it
      closes as tape, and its folds, wide bends and tight turns; and how many different shapes those
      are when turning and mirroring the lattice is allowed.

ADDED AFTER RUN 1 (run 1 kept as it came: B2 failed as written, the record's ring for a neutrino does
not fit; and the box turned out to hold the triangle and nothing else)
  B5  Counts with no guess: the rings, to twelve steps, in the boxes next in size (1 x 3 x 3, 2 x 3 x 3,
      3 x 3 x 3, 2 x 2 x 6, 3 x 3 x 4), and the smallest box each example ring needs.
  B6  A second count by another method (networkx: every closed run of steps on the box's points, then
      the eight turns asked of each): 8 in a 2 x 2 x 2 box and 16 in a 2 x 2 x 3 box with allowed turns,
      and no other. (Could fail.) It also counts the closed runs that need a turn outside the eight.
"""
import collections
import itertools
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def rings_in_box(a, b, c, maxlen=None):
    """Every ring on the points of a box of a x b x c cubes, each once (either way round)."""
    dims = (a, b, c)

    def inside(p):
        return all(0 <= p[i] <= dims[i] for i in range(3))

    found = {}
    pts_all = list(itertools.product(range(a + 1), range(b + 1), range(c + 1)))
    for p0 in pts_all:
        for v0 in TL.V:
            p1 = TL.add(p0, v0)
            if not inside(p1) or p1 < p0:
                continue
            stack = [(p1, [v0], [p0, p1])]
            while stack:
                p, steps, pts = stack.pop()
                for w in TL.NEXT[steps[-1]]:
                    q = TL.add(p, w)
                    if q == p0:
                        ring = steps + [w]
                        if len(ring) >= 3 and (w, v0) in TL.TURN:
                            fwd = tuple(pts)
                            back = (pts[0],) + tuple(pts[:0:-1])
                            key = min(fwd, back)
                            if key not in found:
                                found[key] = tuple(ring)
                        continue
                    if not inside(q) or q < p0 or q in pts:
                        continue
                    if maxlen is not None and len(steps) + 1 >= maxlen:
                        continue
                    stack.append((q, steps + [w], pts + [q]))
    return found


def signed_perms():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            out.append((perm, signs))
    return out


OPS = signed_perms()


def shape_key(steps):
    """The same for two rings that differ by a shift, a turn or a mirror of the lattice, a different
    starting step, or the way round."""
    n = len(steps)
    best = None
    back = [tuple(-x for x in v) for v in reversed(steps)]
    for perm, signs in OPS:
        for seq in (steps, back):
            g = [tuple(signs[i] * v[perm[i]] for i in range(3)) for v in seq]
            for k in range(n):
                cand = tuple(g[k:] + g[:k])
                if best is None or cand < best:
                    best = cand
    return best


def tight_hands(steps):
    n = len(steps)
    hs = [TL.TURN[(steps[i], steps[(i + 1) % n])][0] for i in range(n)]
    return sum(1 for h in hs if h > 0), sum(1 for h in hs if h < 0)


print("B0  three-step rings in a box (the record's L1)")
r222 = rings_in_box(2, 2, 2)
r223 = rings_in_box(2, 2, 3)
n3_222 = sum(1 for s in r222.values() if len(s) == 3)
n3_223 = sum(1 for s in r223.values() if len(s) == 3)
print(f"  2 x 2 x 2: {n3_222} (the record: 8)    2 x 2 x 3: {n3_223} (the record: 16)")
held("B0", n3_222 == 8 and n3_223 == 16)

print("B1  step colors")
three = [s for s in r223.values() if len(s) == 3]
ok1 = all(sorted(TL.color(v) for v in s) == ["x", "y", "z"] for s in three)
print(f"  every one of the {len(three)} three-step rings holds one step of each color: {ok1}")
longer = [s for s in r223.values() if len(s) > 3]
by_colors = collections.Counter(len({TL.color(v) for v in s}) for s in longer)
print(f"  of the {len(longer)} longer rings in the box: {by_colors.get(3, 0)} hold all three step colors, "
      f"{by_colors.get(2, 0)} hold two, {by_colors.get(1, 0)} hold one")
held("B1", ok1)

print("B2  the handover's example rings and one 2 x 2 x 3 box")
geo = json.loads(open(os.path.join(HAND, "geometry.json"), "rb").read().decode("utf-8"))
fits = {}
for ring in geo["example_rings"]:
    steps = [tuple(v) for v in ring["steps"]]
    pts, _ = TL.points_of(steps)
    spans = sorted(max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3))
    fits[ring["id"]] = all(s <= lim for s, lim in zip(spans, (2, 2, 3)))
    print(f"  {ring['id']:4s} {len(steps):3d} steps  spans {spans}  fits: {'yes' if fits[ring['id']] else 'no '}"
          f"  ({ring['note'][:62]})")
held("B2", fits["R-1"] and fits["R-2"] and not fits["R-5"])

print("B3, B4  every ring in one 2 x 2 x 3 box")
print("  steps  placed  close as tape  (folds, wide bends, tight turns): how many")
by_n = collections.defaultdict(list)
for s in r223.values():
    by_n[len(s)].append(s)
most_any = most_tape = 0
for n in sorted(by_n):
    rs = by_n[n]
    tape = [s for s in rs if TL.closes_as_tape(list(s))]
    mk = collections.Counter(TL.makeup(list(s)) for s in rs)
    mk_tape = collections.Counter(TL.makeup(list(s)) for s in tape)
    most_any = max([most_any] + [m[2] for m in mk])
    most_tape = max([most_tape] + [m[2] for m in mk_tape])
    print(f"  {n:5d}  {len(rs):6d}  {len(tape):13d}  all: {dict(sorted(mk.items()))}")
    if tape:
        print(f"  {'':5s}  {'':6s}  {'':13s}  tape: {dict(sorted(mk_tape.items()))}")
longest = max(by_n) if by_n else 0
print(f"  rings in the box: {len(r223)}; the longest has {longest} steps; the most tight turns on any ring "
      f"{most_any}, on a ring that closes as tape {most_tape}")
held("B3", longest <= 18)

shapes = collections.defaultdict(list)
for s in r223.values():
    shapes[shape_key(list(s))].append(s)
tape_shapes = {k: v for k, v in shapes.items() if TL.closes_as_tape(list(v[0]))}
print(f"  different shapes (turning and mirroring allowed): {len(shapes)}; of them {len(tape_shapes)} close as tape")
for k, v in sorted(tape_shapes.items(), key=lambda kv: (len(kv[0]), kv[0])):
    s = list(v[0])
    r, l = tight_hands(s)
    cols = collections.Counter(TL.color(x) for x in s)
    print(f"    {len(s):2d} steps  folds {TL.makeup(s)[0]}, wide bends {TL.makeup(s)[1]}, tight turns {TL.makeup(s)[2]} "
          f"({r} right, {l} left)  stretches {TL.stretches(s)}  colors {dict(sorted(cols.items()))}  placed {len(v)}")

print("B5  the boxes next in size (rings to twelve steps; added after run 1)")
for dims in ((1, 3, 3), (2, 3, 3), (3, 3, 3), (2, 2, 6), (3, 3, 4)):
    rr = rings_in_box(*dims, maxlen=12)
    cnt = collections.Counter()
    for st in rr.values():
        cnt[(len(st),) + TL.makeup(list(st)) + (TL.closes_as_tape(list(st)),)] += 1
    line = "; ".join(f"{k[0]} steps (folds {k[1]}, wide {k[2]}, tight {k[3]}{'' if k[4] else ', does not close as tape'}): {v}"
                     for k, v in sorted(cnt.items()))
    print(f"  {dims[0]} x {dims[1]} x {dims[2]}: {line}")
print("  the smallest box each example ring needs: " + ", ".join(
    f"{ring['id']} {'x'.join(str(x) for x in sorted(max(p[i] for p in TL.points_of([tuple(v) for v in ring['steps']])[0]) - min(p[i] for p in TL.points_of([tuple(v) for v in ring['steps']])[0]) for i in range(3)))}"
    for ring in geo["example_rings"]))

print("B6  a second count with networkx (added after run 1)")
import networkx as nx  # noqa: E402


def brute(a, b, c):
    pts = list(itertools.product(range(a + 1), range(b + 1), range(c + 1)))
    inside = set(pts)
    g = nx.Graph()
    g.add_nodes_from(pts)
    for pt in pts:
        for v in TL.V:
            q = TL.add(pt, v)
            if q in inside:
                g.add_edge(pt, q)
    closed = collections.Counter()
    allowed = collections.Counter()
    for cy in nx.simple_cycles(g):
        n = len(cy)
        if n < 3:
            continue
        closed[n] += 1
        st = [tuple(cy[(i + 1) % n][k] - cy[i][k] for k in range(3)) for i in range(n)]
        if all((st[i], st[(i + 1) % n]) in TL.TURN for i in range(n)):
            allowed[n] += 1
    return closed, allowed


c222, a222 = brute(2, 2, 2)
c223, a223 = brute(2, 2, 3)
print(f"  2 x 2 x 2: {sum(c222.values())} closed runs of 3 to {max(c222)} steps; with the eight turns {dict(a222)}")
print(f"  2 x 2 x 3: {sum(c223.values())} closed runs of 3 to {max(c223)} steps; with the eight turns {dict(a223)}")
held("B6", dict(a222) == {3: 8} and dict(a223) == {3: 16} and len(r223) == 16 and len(r222) == 8)

print()
print("Arithmetic beside her line on vibration (not a test). If a cube's side were the Planck length")
print("(1.616e-35 m; general knowledge, to verify), a 2 x 2 x 3 box is 4.8e-35 m long, and a proton's")
print(f"measured radius, 0.8407e-15 m, is {0.8407e-15 / (3 * 1.616e-35):.2e} such boxes.")
print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held; the rest are counts. A look: it can kill, not crown.")
