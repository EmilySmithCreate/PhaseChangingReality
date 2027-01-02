"""31 December 2026 (UTC): rings, coil and hand on all 24 ways on; and what "straight back" does

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed): "Proceed .  back  exactly is one of the 24." This answers our
line of the same day: "Next on my side: Redo the box and ring counts on your 24, define coil and hand
there, and write the closing proof in full." This file is the first two; the proof is
`tape24_closing_proof_look.py`; the definitions both use are in `tape24.py`.

HOW THINGS ARE COUNTED. As in the handover (`rings_by_steps`): rings of n steps that pass along the step
(2, 1, 1), each counted once whatever step it starts on; a ring and the same ring run backward are counted
separately, and so are rings that differ by a turn or a mirror of the lattice. A ring is a closed run that
visits no point twice, so no ring of three or more steps holds a straight back. Whether two steps pass
through each other between lattice points is not tested (as in the handover's G-10).

LIMITS KEPT. Rings of up to 8 steps on the 24 (9 on the code's eight). No ring here holds more than 8
tight turns, so nothing touches the rings of 7 to 14 coils, which stay unread on her word.

CHECKS, written before the run
  R0  Reproduce first. With only the code's eight ways on, this file's search gives the handover's own
      counts of closing rings by makeup for 3 to 9 steps (`geometry.json`, small_ring_counts). (Could
      fail.)
  R1  A second count. For 3 to 6 steps on all 24, a plain search with no shortcut finds the same number
      of closed runs that visit no point twice as the search that meets in the middle. (Could fail.)
  R2  A third count, by other code and another closing test. From this file's rings, the number that fit
      in one 2 x 2 x 3 box and the number of those that close as tape are, for 3 to 8 steps, 16 / 16,
      44 / 44, 128 / 48, 384 / 256, 944 / 384 and 2,238 / 1,054: the counts `eight_cubes_look.py` run 2
      made with networkx and a closing test to 1e-9 of a turn. (Could fail.)
  R3  Every ring that turns only by the code's eight closes on the 24 exactly when it closed before
      (follows from the proof; checked on every such ring found). (Could fail.)
  R4  OUR GUESS: on the 24 the smallest closing ring that holds a tight turn has fewer than 8 steps (on
      the code's eight it takes 8). (Could fail.)
  R5  OUR GUESS: for each kind of way on with a hand, repeating it winds a spiral whose hand in space is
      the hand by the tape's end. (Could fail.)
  R6  Straight back, on her word that it is one of the 24. The cube's rotation that takes a step to its
      reverse is a half turn about one line across the step, and the same half turn takes it back. For a
      loop of two steps (out along a diagonal and back) with twists of t1 and t2 thirds on its two legs:
      (i) if both turn-backs are about one line fixed in the lattice it closes exactly when t1 + t2 is a
      whole number of turns; (ii) if the tape is folded flat over itself each time (about its own
      across-line, wherever that then lies) it closes exactly when t1 and t2 differ by a whole number of
      turns. Worked by hand before the run; checked with frames for five ways the tape may lie and every
      t1, t2 from -4 to 4. (Could fail.)
  ADDED AFTER RUN 1 (run 1 kept as it came; seven of seven held): in R6, (i) is also checked for two
  other lines across the step, used both times, since the record says "any one line" (worked by hand
  first: the two half turns about one line undo each other whatever the line). (Could fail.)
  Counts with no guess: rings by number of steps and how many close; their makeup; the kinds of spiral;
  what one 2 x 2 x 3 box's closing rings are made of.
"""
import collections
import itertools
import json
import math
import os
import sys
import time
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

HAND = os.path.join(os.path.dirname(HERE), "docs", "handoffs", "geometry_handover_2026-12-31")
sys.path.insert(0, HAND)
import tape_lattice as TL  # noqa: E402

MAXN = int(sys.argv[1]) if len(sys.argv) > 1 else 8
U = (2, 1, 1)
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


# ----------------------------------------------------------------------------- the search
def half_walks(first, m, nxt):
    """Every run of m steps that starts with `first`, turns only as nxt allows, and visits no point twice."""
    out = []
    pts = [(0, 0, 0)]
    seen = {(0, 0, 0)}
    seq = [first]

    def rec(p):
        if len(seq) == m:
            out.append((tuple(seq), p, tuple(pts)))
            return
        seen.add(p)
        pts.append(p)
        for w in nxt[seq[-1]]:
            q = T.add(p, w)
            if q not in seen:
                seq.append(w)
                rec(q)
                seq.pop()
        seen.discard(p)
        pts.pop()

    rec(first)
    return out


def closed_runs(n, nxt, pair_ok):
    """Every closed run of n steps that starts with U and visits no point twice: yields (steps, points)."""
    h = n // 2
    m = n - h
    second = collections.defaultdict(list)
    for w in T.V:
        for seq, d, pts in half_walks(w, m, nxt):
            second[d].append((seq, pts))
    for seq1, d, pts1 in half_walks(U, h, nxt):
        s1 = set(pts1)
        for seq2, pts2 in second.get(T.neg(d), ()):
            if not pair_ok(seq1[-1], seq2[0]) or not pair_ok(seq2[-1], U):
                continue
            shifted = []
            for p in pts2:
                q = (d[0] + p[0], d[1] + p[1], d[2] + p[2])
                if q in s1:
                    break
                shifted.append(q)
            else:
                yield seq1 + seq2, pts1 + tuple(shifted)


def closed_runs_plain(n, nxt, pair_ok):
    """The same by a plain search with no shortcut: the number only."""
    count = 0
    seq = [U]
    seen = {(0, 0, 0)}

    def rec(p):
        nonlocal count
        if len(seq) == n:
            if p == (0, 0, 0) and pair_ok(seq[-1], U):
                count += 1
            return
        if p in seen:
            return
        seen.add(p)
        for w in nxt[seq[-1]]:
            seq.append(w)
            rec(T.add(p, w))
            seq.pop()
        seen.discard(p)

    rec(U)
    return count


ANY = lambda a, b: b != T.neg(a)  # noqa: E731
CODE = lambda a, b: (a, b) in TL.TURN  # noqa: E731

# for speed: (v, w) -> (slot of the kind, a, b, c, half, code's eight?, hand if tight)
SLOT = {d: i for i, d in enumerate(T.KINDS)}
TAB = {}
for (v, w), (d, size, hand) in T.WAY.items():
    TAB[(v, w)] = (SLOT[d], hand if size == "A" else 0, hand if size == "B" else 0, hand if size == "C" else 0,
                   1 if size == "half" else 0, d in T.CODE_KINDS, hand if d == 5 else 0)


def longest_run(hs):
    """The longest run of tight turns of one hand round the ring (hs: +1, -1 or 0 for each turn)."""
    n = len(hs)
    if all(h == hs[0] for h in hs):
        return n if hs[0] else 0
    start = next(i for i in range(n) if hs[i] != hs[i - 1])
    best = run = 0
    prev = 0
    for j in range(n):
        h = hs[(start + j) % n]
        run = run + 1 if (h and h == prev) else (1 if h else 0)
        prev = h
        best = max(best, run)
    return best


class Tally:
    def __init__(self):
        self.raw = 0
        self.rings = collections.Counter()  # (closes, k) -> closed runs
        self.makeup = collections.Counter()  # (makeup, closes, k)
        self.code = collections.Counter()  # ((folds, wide, tight), closes, k), rings on the code's eight only
        self.spans = collections.Counter()  # (sorted spans, closes) -> closed runs
        self.runs = collections.Counter()  # (longest run of one hand of tight turns, closes, k)
        self.onecolor = collections.Counter()  # (closes, k)
        self.example = {}

    def add(self, steps, pts):
        n = len(steps)
        a = b = c = half = 0
        mk = [0] * 12
        code = True
        hs = []
        for i in range(n):
            slot, da, db, dc, dh, cd, th = TAB[(steps[i - 1], steps[i])]
            mk[slot] += 1
            a += da
            b += db
            c += dc
            half += dh
            code = code and cd
            hs.append(th)
        closes = a == 0 and b == 0 and c == 0 and half % 2 == 0
        k = steps.count(U)
        self.raw += 1
        self.rings[(closes, k)] += 1
        mk = tuple(mk)
        self.makeup[(mk, closes, k)] += 1
        if code:
            self.code[((mk[SLOT[-3]], mk[SLOT[-1]], mk[SLOT[5]]), closes, k)] += 1
        xs, ys, zs = zip(*pts)
        sp = tuple(sorted((max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))))
        self.spans[(sp, closes)] += 1
        run = longest_run(hs) if mk[SLOT[5]] else 0
        self.runs[(run, closes, k)] += 1
        if len({T.color(v) for v in steps}) == 1:
            self.onecolor[(closes, k)] += 1
        if closes:
            for tag, want in (("tight", mk[SLOT[5]] >= 1), ("run2", run >= 2), ("run3", run >= 3),
                              ("beyond", not code)):
                if want and tag not in self.example:
                    self.example[tag] = (steps, pts, sp)


def whole(counter, pick):
    """Rings counted once each: closed runs found once for each of their k steps equal to U."""
    tot = F(0)
    for key, cnt in counter.items():
        if pick(key):
            tot += F(cnt, key[-1])
    assert tot.denominator == 1, tot
    return int(tot)


def box_fit(spans_counter, n, closing_only):
    """How many of the rings sit in one 2 x 2 x 3 box, each ring counted once, either way round as one."""
    tot = 0
    for (sp, closes), cnt in spans_counter.items():
        if closing_only and not closes:
            continue
        for a, b, c in itertools.permutations(sp):
            if a <= 2 and b <= 2 and c <= 3:
                tot += cnt * (3 - a) * (3 - b) * (4 - c)
    assert (4 * tot) % (2 * n) == 0
    return 4 * tot // (2 * n)


# ----------------------------------------------------------------------------- R0: reproduce first
print("R0  the code's eight alone: the handover's counts of closing rings, by (folds, wide bends, tight turns)")
with open(os.path.join(HAND, "geometry.json"), encoding="utf-8") as fh:
    handed = json.load(fh)["small_ring_counts"]
ok0 = True
code_tally = {}
for n in range(3, 10):
    t = Tally()
    for steps, pts in closed_runs(n, TL.NEXT, CODE):
        t.add(steps, pts)
    code_tally[n] = t
    mine = collections.Counter()
    for (mk, closes, k), cnt in t.code.items():
        if closes:
            mine[str(mk)] += F(cnt, k)
    mine = {key: int(val) for key, val in mine.items()}
    same = mine == handed[str(n)]
    ok0 &= same
    print(f"  {n} steps: {dict(sorted(mine.items()))}  {'as handed over' if same else 'DIFFERS: ' + str(handed[str(n)])}")
held("R0", ok0)

# ----------------------------------------------------------------------------- the census on all 24
print(f"the census on all 24 ways on, 3 to {MAXN} steps")
tally = {}
for n in range(3, MAXN + 1):
    t0 = time.time()
    t = Tally()
    for steps, pts in closed_runs(n, T.NEXT24, ANY):
        t.add(steps, pts)
    tally[n] = t
    print(f"  {n} steps: {t.raw} closed runs from the first step, {time.time() - t0:.0f} s", flush=True)

print("R1  a second count: a plain search with no shortcut, 3 to 6 steps")
ok1 = True
for n in range(3, min(MAXN, 6) + 1):
    plain = closed_runs_plain(n, T.NEXT24, ANY)
    ok1 &= plain == tally[n].raw
    print(f"  {n} steps: plain search {plain}, meeting in the middle {tally[n].raw}")
held("R1", ok1)

print("R2  a third count: the rings that fit in one 2 x 2 x 3 box, against the networkx counts of eight_cubes_look run 2")
BOX = {3: (16, 16), 4: (44, 44), 5: (128, 48), 6: (384, 256), 7: (944, 384), 8: (2238, 1054)}
ok2 = True
for n in range(3, MAXN + 1):
    got = (box_fit(tally[n].spans, n, False), box_fit(tally[n].spans, n, True))
    ok2 &= got == BOX[n]
    print(f"  {n} steps: in the box {got[0]}, closing {got[1]}; there {BOX[n][0]} and {BOX[n][1]}")
held("R2", ok2)

print("R3  rings that turn only by the code's eight close exactly as before")
ok3 = True
for n in range(3, MAXN + 1):
    ok3 &= tally[n].code == code_tally[n].code
held("R3", ok3)

print("rings on all 24 ways on, through the first step, each once")
print("  steps      rings   close as tape   of those: code's eight only   hold a tight turn   keep one color   "
      "no turn with a hand")
NOHAND = [SLOT[d] for d in (6, 3, 2, -2, -3, -4, -5)]
print("      2          1   see R6 (out and straight back along one diagonal)")
for n in range(3, MAXN + 1):
    t = tally[n]
    rings = whole(t.rings, lambda k: True)
    closing = whole(t.rings, lambda k: k[0])
    code_cl = whole(t.code, lambda k: k[1])
    tight = whole(t.makeup, lambda k: k[1] and k[0][SLOT[5]] > 0)
    onecol = whole(t.onecolor, lambda k: k[0])
    nohand = whole(t.makeup, lambda k: k[1] and sum(k[0][s] for s in NOHAND) == sum(k[0]))
    print(f"  {n:5d}  {rings:9d}   {closing:13d}   {code_cl:27d}   {tight:17d}   {onecol:14d}   {nohand:19d}")

print("the makeup of the closing rings of 3, 4 and 5 steps (kinds as named in tape24.py)")
for n in range(3, min(MAXN, 5) + 1):
    t = tally[n]
    rows = collections.Counter()
    for (mk, closes, k), cnt in t.makeup.items():
        if closes:
            rows[mk] += F(cnt, k)
    print(f"  {n} steps, {len(rows)} makeups:")
    for mk, cnt in sorted(rows.items(), key=lambda r: (-r[1], r[0])):
        words = ", ".join(f"{c} x {T.KIND_NAME[d]}" for d, c in zip(T.KINDS, mk) if c)
        print(f"    {int(cnt):6d}  {words}")

print("the longest run of tight turns of one hand in a closing ring")
print("  steps   none    1    2    3    4    5+")
for n in range(3, MAXN + 1):
    t = tally[n]
    row = [whole(t.runs, lambda k, r=r: k[1] and k[0] == r) for r in range(5)]
    row.append(whole(t.runs, lambda k: k[1] and k[0] >= 5))
    print(f"  {n:5d}  " + "  ".join(f"{x:5d}" for x in row))

print("R4  our guess: the smallest closing ring that holds a tight turn has fewer than 8 steps")
first = {}
for tag in ("tight", "run2", "run3", "beyond"):
    for n in range(3, MAXN + 1):
        if tag in tally[n].example:
            first[tag] = (n,) + tally[n].example[tag]
            break
NAMES = {"tight": "holds a tight turn", "run2": "holds two tight turns of one hand in a row",
         "run3": "holds three tight turns of one hand in a row (one turn of the spiral)",
         "beyond": "uses a way on outside the code's eight"}
for tag in ("beyond", "tight", "run2", "run3"):
    if tag not in first:
        print(f"  the smallest closing ring that {NAMES[tag]}: none up to {MAXN} steps")
        continue
    n, steps, pts, sp = first[tag]
    print(f"  the smallest closing ring that {NAMES[tag]}: {n} steps, in a box {sp[0]} x {sp[1]} x {sp[2]}")
    print(f"    points {list(pts)}")
    print("    turns  " + "; ".join(T.KIND_NAME[T.WAY[t][0]] + ("" if not T.WAY[t][2] else (" R" if T.WAY[t][2] > 0 else " L"))
                                   for t in T.turns_of(list(steps))))
held("R4", "tight" in first and first["tight"][0] < 8)

# ----------------------------------------------------------------------------- spirals
print("R5  the same way on repeated: spirals, zigzags and the triangle")
AXES = [(1, 0, 0), (0, 1, 0), (0, 0, 1)] + T.POLES + [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)]
ok5 = True
print("    kind                              rotation repeated      steps a turn   advance a step   radius   "
      "hand in space   hand by the tape's end   colors  shape")
for d in T.KINDS:
    if d in (6, -6):
        continue
    seen_rows = set()
    for w in T.V:
        if T.dot(U, w) != d:
            continue
        g = T.CARRY[(U, w)]
        order = T.rot_order(g)
        axis = next(a for a in AXES if T.apply(g, a) == a)
        # orient the axis so that g is a counter-clockwise turn about it (half turns have no sense)
        x = T.cross(axis, (3, 5, -7))
        sense = 0
        if order > 2:
            sense = 1 if T.dot(T.cross(x, T.apply(g, x)), axis) > 0 else -1
        along = T.dot(U, axis) / math.sqrt(T.dot(axis, axis))
        across = math.sqrt(max(0.0, 6 - along * along))
        radius = across / (2 * math.sin(math.pi / order))
        space_hand = 0 if sense == 0 or along == 0 else (1 if along * sense > 0 else -1)
        tape_hand = T.WAY[(U, w)][2]
        if tape_hand != 0 or space_hand != 0:
            ok5 &= tape_hand == space_hand
        run, cur = [U], U
        for _ in range(order - 1):
            cur = T.apply(g, cur)
            run.append(cur)
        cols = "".join(T.color(s) for s in run)
        closes_in_space = tuple(sum(s[i] for s in run) for i in range(3)) == (0, 0, 0)
        shape = ("closes: the triangle" if closes_in_space else
                 ("a zigzag" if order == 2 else "a spiral"))
        hs = {1: "right", -1: "left", 0: "none"}
        row = (T.KIND_NAME[d], f"{360 // order} deg about {axis}"[:22], order, round(abs(along), 3), round(radius, 3),
               hs[space_hand], hs[tape_hand], cols, shape)
        key = row[:1] + row[2:5] + row[5:7]
        if key in seen_rows:
            continue
        seen_rows.add(key)
        print(f"    {row[0]:32s}  {360 // order:3d} deg ({'pole' if order == 3 else 'axis'})          {row[2]:6d}       "
              f"{row[3]:8.3f}      {row[4]:6.3f}   {row[5]:13s}   {row[6]:20s}   {row[7]:6s}  {row[8]}")
held("R5", ok5)

# ----------------------------------------------------------------------------- straight back
print("R6  straight back: the loop of two steps, out along a diagonal and back")


def unit(a):
    n = math.sqrt(T.dot(a, a))
    return (a[0] / n, a[1] / n, a[2] / n)


def rot(axis, ang, x):
    k = unit(axis)
    c, s = math.cos(ang), math.sin(ang)
    kx = T.cross(k, x)
    kd = T.dot(k, x)
    return tuple(x[i] * c + kx[i] * s + k[i] * kd * (1 - c) for i in range(3))


ok6 = True
lines = {}
for v in T.V:
    g = T.CARRY[(v, T.neg(v))]
    axis = [a for a in AXES if T.apply(g, a) == a]
    ok6 &= T.rot_order(g) == 2 and len(axis) == 1 and T.dot(axis[0], v) == 0
    ok6 &= T.CARRY[(T.neg(v), v)] == g
    lines[v] = axis[0]
print(f"  the cube's rotation that reverses the step {U}: half a turn about the line {lines[U]}, which lies across the step;")
print("  the same half turn takes the reversed step back. So for every one of the 24 steps.")
g = T.CARRY[(U, T.neg(U))]
a0 = unit(lines[U])
b0 = unit(T.cross(U, lines[U]))
third = 2 * math.pi / 3
agree_line = agree_flat = agree_any = cases = 0
for deg in (0.0, 17.0, 45.0, 73.2, 120.0):
    th = math.radians(deg)
    f0 = tuple(math.cos(th) * a0[i] + math.sin(th) * b0[i] for i in range(3))
    for t1 in range(-4, 5):
        for t2 in range(-4, 5):
            cases += 1
            # (i) both turn-backs by the lattice's half turn about its own line
            f = rot(U, t1 * third, f0)
            f = T.apply(g, f)
            f = rot(T.neg(U), t2 * third, f)
            f = T.apply(g, f)
            shut = math.dist(f, f0) < 1e-9
            agree_line += shut == ((t1 + t2) % 3 == 0)
            # (i, added after run 1) both turn-backs about some other one line across the step
            for psi in (30.0, 77.0):
                ps = math.radians(psi)
                line = tuple(math.cos(ps) * a0[i] + math.sin(ps) * b0[i] for i in range(3))
                f = rot(U, t1 * third, f0)
                f = rot(line, math.pi, f)
                f = rot(T.neg(U), t2 * third, f)
                f = rot(line, math.pi, f)
                agree_any += (math.dist(f, f0) < 1e-9) == ((t1 + t2) % 3 == 0)
            # (ii) folded flat over itself each time: half a turn about its own across-line, which it keeps
            f = rot(U, t1 * third, f0)
            f = rot(T.neg(U), t2 * third, f)
            shut = math.dist(f, f0) < 1e-9
            agree_flat += shut == ((t1 - t2) % 3 == 0)
print(f"  {cases} cases (five ways the tape may lie, t1 and t2 from -4 to 4 thirds):")
print(f"    (i)  both turn-backs about the lattice's line: closes exactly when t1 + t2 is a whole number of turns: {agree_line} of {cases}")
print(f"         the same with two other lines across the step, each used both times: {agree_any} of {2 * cases}")
print(f"    (ii) folded flat over itself each time: closes exactly when t1 - t2 is a whole number of turns: {agree_flat} of {cases}")
held("R6", ok6 and agree_line == cases and agree_flat == cases and agree_any == 2 * cases)
print("  what each way of going back lets a loop of two steps hold (twists in thirds: up +2, down -1, their")
print("  antiquarks -2 and +1; charge is the sum over three):")
QUARK = {"up": 2, "down": -1, "anti-up": -2, "anti-down": 1}
print("    pair                      twists   charge   (i) one line   (ii) folded flat")
for x, y in (("up", "anti-down"), ("up", "anti-up"), ("down", "anti-down"), ("down", "anti-up"), ("up", "up"),
             ("up", "down"), ("down", "down"), ("anti-up", "anti-up"), ("anti-up", "anti-down"),
             ("anti-down", "anti-down")):
    t1, t2 = QUARK[x], QUARK[y]
    print(f"    {x + ' with ' + y:24s}  {t1:+d}, {t2:+d}   {F(t1 + t2, 3)!s:>6s}   "
          f"{'closes' if (t1 + t2) % 3 == 0 else 'open':12s}   {'closes' if (t1 - t2) % 3 == 0 else 'open'}")

# ----------------------------------------------------------------------------- the box's closing rings
print("one 2 x 2 x 3 box: what its closing rings are made of (rings of 3 to 18 steps, any way on)")
box = collections.Counter()
kinds_used = collections.Counter()
total = 0
for st in T.box_cycles(2, 2, 3):
    if not T.closes_as_tape(st):
        continue
    total += 1
    mk = dict(zip(T.KINDS, T.makeup(st)))
    hands = sum(mk[d] for d in (5, 4, 1, -1))
    box["hold a tight turn"] += mk[5] > 0
    box["hold no turn with a hand at all"] += hands == 0
    box["turn only by the code's eight"] += all(mk[d] == 0 for d in T.KINDS if d not in T.CODE_KINDS)
    box["hold a half turn"] += any(mk[d] for d in (3, 2, -2, -4, -5))
    box["keep one color"] += len({T.color(v) for v in st}) == 1
    for d in T.KINDS:
        kinds_used[d] += mk[d] > 0
print(f"  closing rings in all: {total}")
for key, val in box.items():
    print(f"    {val:6d}  {key}")
print("  how many of them use each kind of way on at least once:")
for d in T.KINDS:
    if d != -6:
        print(f"    {kinds_used[d]:6d}  {T.KIND_NAME[d]}")

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held. A look: it can kill, not crown.")
