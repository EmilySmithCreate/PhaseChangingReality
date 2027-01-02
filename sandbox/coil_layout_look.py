"""31 December 2026 (UTC): where the coil can go on a loop, a curl as one whole turn of one hand, and the rho

A LOOK, not a result (rule 16). Ours, unaudited. It can kill; it cannot crown.

HER WORDS (31 December 2026, UTC, as typed; three messages)
  1. "Coils set together and cancel." / "How much coil a partial holds has to do with can they stabilize
     the particle long enough to be created then observed, and what particles are free to combine from or
     break down. The rule is at least a curl for each quark, then a bunch of coils in diff handedness. We
     need to understand where the coils might go: are there some of each type with the quarks folding on
     one area and coil folds in the other, where there are same number of each hand of coil if it
     dissolves to just 2 photons"
  2. (quoting our line on the rho, the same pair as a pion with spin 1) "So with this rho, I think that the
     twist on it and anti twist are held on the opposite side of the particle. They each take half of a
     spin and there would have to be a lot more coils to support that"
  3. "The first thing to settle yes the version seem like a good current hypothesis." / "Whether a spiral
     of quarter turns counts as coil. If a turn weighs nothing, 4 turns can't weigh as much as a coil." /
     "For your question, that is two curls one for each I use the word coil to mean a curl without a twist"

HOW THEY ARE READ (ours, hers to correct). "partial" is read as "particle". Her third message answers our
question on the smallest quark-with-antiquark loop that holds coil (ten steps; one whole turn of tight
coil of one hand on the quark's half and one of the other hand on the antiquark's half): those are two
curls, one for each. So here a CURL is taken as one whole turn of tight coil of one hand (three tight
turns of one hand in a row), and a COIL as a curl that holds no twist (her word). A lone tight turn is
not yet anything in her words.

CHECKS, written before the run
  K1  Worked by hand first: a stretch of tight turns, in any order of hands, stays on one of the four
      corner-to-corner lines and every step moves the same distance along it (4 over root 3, 2.309). So
      right-handed and left-handed coil set one after the other run straight on; coil alone never turns
      back. And one whole turn of one hand followed by one of the other leaves the tape's end turned by
      nothing (exact). All 24 first steps, every order of hands up to six turns. (Could fail by a slip.)
  K2  "Out in one hand and back in the other": the half [U, a] and then k whole turns of tight coil along
      one corner line, then the same steps each run the other way, for k = 1 to 6. OUR GUESS: each is a
      ring (no point twice), closes as tape, and holds k whole turns of one hand on one half and k of the
      other hand on the other half. (Could fail.)
  K3  "Both hands on each half": the half [U, a] and then j whole turns of one hand each followed by one
      of the other hand, along one line, for j = 1 to 3. OUR GUESS: each is a ring and closes as tape.
      (Could fail.)
  K4  No guess, a count: on each loop of K2 and K3, the pairs of steps on which a quark and its own
      antiquark can sit so that the loop with its twists is its own mirror image (print: the neutral pion
      and the neutral rho are their own antiparticles; hers: an antiparticle is the mirror image). Read
      from all 48 symmetries of the cube and both directions of running.
  K5  A loop cannot hold one curl alone: the closing rule (proved, tape24_closing_proof_look.py) asks for
      as many tight turns of the other hand. OUR GUESS: by 10 steps there is a ring that closes as tape,
      holds one whole turn of one hand, and has its tight turns of the other hand NOT three in a row (so
      that the balance need not be a second curl). (Could fail.) Every ring of up to 10 steps through
      three tight turns of one hand in a row is searched; the earlier count (none up to 8 steps) is the
      cross-check.
  K6  No guess, arithmetic by her weights (one part 0.4332 MeV; a curl with no twist 16 parts, with a
      down's twist 9, with an up's 4): if every tight turn of a loop sits in a whole turn, the hands'
      balance makes the number of whole turns even. The weights that follow, beside the measured ones.
      Rule 13: a close number here is not a result.
  K7  No guess, measured numbers set side by side: the same pair of quarks with spin 1 and with spin 0.

LIMITS KEPT. No loop here is from the held-out census. No close-approach distance is computed (her
prediction for pinching is owed first). No loop here holds 42 tight turns or more (seven coils of six).

MEASURED VALUES. Particle Data Group, 2026 edition, read 31 December 2026 from its public service
(identifiers S008M, S009M, S010M, S016M, S032M, S041M, S085M, M009M0, M018M1, M061M, B033M).

NOTE ADDED AFTER THE RUNS (the same day; no code changed). "A curl" in K5 and in the reading above means
a whole turn of TIGHT COIL. The record's ring for an electron is the triangle of three folds, which holds
no tight turn, and her working assumption of 28 December is that three folds make one curl. So K5 says
nothing about an electron, and our first use of it (an electron's curl needs three balancing tight turns)
was wrong.
"""
import itertools
import math
import os
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tape24 as T  # noqa: E402

MAX_STEPS = int(sys.argv[1]) if len(sys.argv) > 1 else 10
U = (2, 1, 1)
A = (-2, -1, 1)
B1, B2, B3 = (-2, -1, -1), (-1, -2, -1), (-1, -1, -2)
results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


def hand_letter(h):
    return "R" if h > 0 else ("L" if h < 0 else "-")


def tight_hands(loop):
    """For each turn of the closed run: +1 or -1 if it is a tight turn of that hand, else 0."""
    return [T.WAY[t][2] if T.WAY[t][0] == 5 else 0 for t in T.turns_of(list(loop))]


def longest_run(hs, h):
    n = len(hs)
    if all(x == h for x in hs):
        return n
    best = 0
    for i in range(n):
        if hs[i] == h and hs[i - 1] != h:
            run = 1
            while hs[(i + run) % n] == h:
                run += 1
            best = max(best, run)
    return best


def is_ring(loop):
    pts, end = T.points_of(list(loop))
    return end == (0, 0, 0) and len(set(pts)) == len(pts)


def steps_cross(loop):
    """Do two steps of the loop meet away from a point? Exact, by whole numbers."""
    pts, _ = T.points_of(list(loop))
    n = len(loop)
    for i in range(n):
        for j in range(i + 1, n):
            v, w = loop[i], loop[j]
            k = T.cross(v, w)
            kk = T.dot(k, k)
            if kk == 0:
                continue
            d = tuple(pts[j][c] - pts[i][c] for c in range(3))
            if T.dot(d, k) != 0:
                continue
            t = F(T.dot(T.cross(d, w), k), kk)
            u = F(T.dot(T.cross(d, v), k), kk)
            if 0 < t < 1 and 0 < u < 1:
                return True
    return False


def all_symmetries():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = [[0] * 3 for _ in range(3)]
            for i in range(3):
                m[i][perm[i]] = signs[i]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            out.append((tuple(tuple(r) for r in m), det))
    return out


SYMS = all_symmetries()


def mirror_maps(loop):
    """Every way a mirror (a symmetry of the cube that reverses hands) lays the ring on itself, as a map of
    step places. Running the ring the other way round is allowed."""
    n = len(loop)
    loop = list(loop)
    maps = []
    for m, det in SYMS:
        if det != -1:
            continue
        img = [T.apply(m, v) for v in loop]
        for r in range(n):
            if all(img[i] == loop[(i + r) % n] for i in range(n)):
                maps.append(tuple((i + r) % n for i in range(n)))
            if all(img[i] == T.neg(loop[(n - 1 - i - r) % n]) for i in range(n)):
                maps.append(tuple((n - 1 - i - r) % n for i in range(n)))
    return sorted(set(maps))


def own_mirror_pairs(loop):
    """Pairs of step places (i, j) that some mirror swaps: a twist on i with the opposite twist on j is then
    its own mirror image."""
    pairs = set()
    for mp in mirror_maps(loop):
        for i, j in enumerate(mp):
            if i < j and mp[j] == i:
                pairs.add((i, j))
    return sorted(pairs)


def describe(loop):
    return "; ".join(T.KIND_NAME[T.WAY[t][0]] + ("" if not T.WAY[t][2] else " " + hand_letter(T.WAY[t][2]))
                     for t in T.turns_of(list(loop)))


# ----------------------------------------------------------------------------- K1
print("K1  a stretch of tight coil, in any order of hands, runs on along one corner line")
ok1 = True
runs_checked = 0
for v in T.V:
    pole = next(p for p in T.POLES + [T.neg(p) for p in T.POLES] if T.dot(v, p) == 4)
    tight = {h: [w for w in T.V if T.WAY[(v, w)][0] == 5 and T.WAY[(v, w)][2] == h] for h in (1, -1)}
    ok1 &= len(tight[1]) == 1 and len(tight[-1]) == 1
    for length in range(1, 7):
        for hands in itertools.product((1, -1), repeat=length):
            s = [v]
            for h in hands:
                s.append(next(w for w in T.V if T.WAY[(s[-1], w)][0] == 5 and T.WAY[(s[-1], w)][2] == h))
            runs_checked += 1
            ok1 &= all(T.dot(x, pole) == 4 for x in s)
    for h in (1, -1):  # three of one hand: the step direction is back where it began
        s = [v]
        for _ in range(3):
            s.append(next(w for w in T.V if T.WAY[(s[-1], w)][0] == 5 and T.WAY[(s[-1], w)][2] == h))
        ok1 &= s[3] == v and len({s[0], s[1], s[2]}) == 3
whole_r = T.power(T.Z_A, 3)
whole_l = T.power(T.conj(T.Z_A), 3)
ok1 &= T.mul(whole_r, whole_l) == T.ONE
print(f"    {runs_checked} stretches checked; each step moves 4 over root 3 = {4 / math.sqrt(3):.3f} along its line")
print(f"    one whole turn of one hand turns the tape's end by {T.degrees(whole_r):+.3f} degrees past whole turns;"
      f" one of each hand, by nothing (exact)")
held("K1", ok1)

# ----------------------------------------------------------------------------- K2
print("K2  out in one hand and back in the other (k whole turns of tight coil on each half)")
ok2 = True
family_a = {}
print("    k   steps   ring   closes   tight turns R, L   on the first half   on the second half   two steps cross")
for k in range(1, 7):
    half = [U, A] + [B1, B2, B3] * k
    loop = tuple(half + [T.neg(v) for v in half])
    hs = tight_hands(loop)
    m = len(half)
    first, second = hs[:m], hs[m:]
    ring = is_ring(loop)
    closes = T.closes_as_tape(loop) and T.back_by_nothing_exact(loop)
    one_hand = (len({h for h in first if h}) == 1 and len({h for h in second if h}) == 1
                and sum(1 for h in first if h) == 3 * k and sum(1 for h in second if h) == 3 * k
                and {h for h in first if h} != {h for h in second if h})
    assert sum(1 for h in hs if h) < 42
    ok2 &= ring and closes and one_hand
    family_a[k] = loop
    print(f"    {k}   {len(loop):5d}   {str(ring):5s}  {str(closes):6s}   {hs.count(1):3d}, {hs.count(-1):3d}"
          f"           {''.join(hand_letter(h) for h in first):22s} {''.join(hand_letter(h) for h in second):22s}"
          f" {steps_cross(loop)}")
print("    the turns of the smallest (k = 1): " + describe(family_a[1]))
print("    its step colors: " + "".join(T.color(v) for v in family_a[1]))
held("K2", ok2)

# ----------------------------------------------------------------------------- K3
print("K3  both hands on each half (the hand changes along one line)")
ok3 = True
family_b = {}
print("    j   steps   ring   closes   tight turns R, L   on the first half            two steps cross")
for j in range(1, 4):
    half = [U, A] + [B1, B2, B3, B1, B3, B2] * j
    loop = tuple(half + [T.neg(v) for v in half])
    hs = tight_hands(loop)
    m = len(half)
    ring = is_ring(loop)
    closes = T.closes_as_tape(loop) and T.back_by_nothing_exact(loop)
    assert sum(1 for h in hs if h) < 42
    balanced_half = hs[:m].count(1) == hs[:m].count(-1) == 3 * j
    ok3 &= ring and closes and balanced_half
    family_b[j] = loop
    print(f"    {j}   {len(loop):5d}   {str(ring):5s}  {str(closes):6s}   {hs.count(1):3d}, {hs.count(-1):3d}"
          f"           {''.join(hand_letter(h) for h in hs[:m]):26s} {steps_cross(loop)}")
held("K3", ok3)

# ----------------------------------------------------------------------------- K4
print("K4  where a quark and its own antiquark can sit for the loop to be its own mirror image")
print("    loop                    steps   mirrors that lay it on itself   pairs of steps a mirror swaps   all half-way round from each other")
for name, loop in ([(f"out and back, k = {k}", family_a[k]) for k in (1, 2, 3)]
                   + [(f"both hands, j = {j}", family_b[j]) for j in (1, 2)]):
    n = len(loop)
    maps = mirror_maps(loop)
    pairs = own_mirror_pairs(loop)
    opposite = all(j - i == n // 2 for i, j in pairs)
    print(f"    {name:22s} {n:6d}   {len(maps):29d}   {len(pairs):29d}   {opposite}")
side_by_side = any(j - i == 1 or j - i == len(lp) - 1
                   for lp in [family_a[1], family_a[2], family_a[3], family_b[1], family_b[2]]
                   for i, j in own_mirror_pairs(lp))
print("    a quark on one step with its antiquark on the very next step: a mirror swaps them in "
      + ("some" if side_by_side else "none") + " of these loops")

# ----------------------------------------------------------------------------- K5
print(f"K5  a curl cannot sit alone on a loop; rings of up to {MAX_STEPS} steps through one whole turn of tight coil")
PREFIX = (B1, B2, B3, B1)
H0 = T.WAY[(B1, B2)][2]
found = {}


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


print("    steps   rings found   close as tape   of those: the other hand's tight turns three in a row   not three in a row")
example = None
ok_cross = True
for n in range(5, MAX_STEPS + 1):
    rings = [r for r in search(n) if is_ring(r)]
    closing = [r for r in rings if T.closes_as_tape(r)]
    in_row = apart = 0
    for r in closing:
        hs = tight_hands(r)
        assert hs.count(H0) == hs.count(-H0) and hs.count(H0) + hs.count(-H0) < 42
        if longest_run(hs, -H0) >= 3:
            in_row += 1
        else:
            apart += 1
            if example is None:
                example = r
    found[n] = (len(rings), len(closing), in_row, apart)
    if n <= 8:
        ok_cross &= len(closing) == 0
    print(f"    {n:5d}   {len(rings):11d}   {len(closing):13d}   {in_row:52d}   {apart:17d}")
print(f"    cross-check with the earlier count (no closing ring of 8 steps or fewer holds three tight turns of one"
      f" hand in a row): {'agrees' if ok_cross else 'DISAGREES'}")
if example is not None:
    hs = tight_hands(example)
    print(f"    the first found with the other hand not three in a row: {len(example)} steps")
    print(f"      steps  {example}")
    print("      turns  " + describe(example))
    print(f"      tight turns of each hand: {hs.count(1)} R, {hs.count(-1)} L; two steps cross: {steps_cross(example)}")
held("K5", ok_cross and example is not None)

# ----------------------------------------------------------------------------- K6
print("K6  weights by her ladder if every tight turn sits in a whole turn (then the whole turns are even in number)")
PART, COIL = 0.4332, 6.9315  # the same two numbers as meson_loop_look.py
print(f"    one part {PART} MeV; a coil (a curl with no twist) 16 parts = {COIL:.4f} MeV")
ROWS = [
    ("charged pion: up with anti-down", 139.57039, 4 + 9, 2),
    ("neutral pion as up with anti-up", 134.9768, 4 + 4, 2),
    ("neutral pion as down with anti-down", 134.9768, 9 + 9, 2),
    ("rho, as up with anti-up (neutral, measured)", 775.26, 4 + 4, 2),
    ("proton: up, up, down", 938.27209, 4 + 4 + 9, 3),
]
print("    particle                                      measured MeV   its curls   coils asked for   nearest allowed counts and their weights")
for name, weight, parts, curls in ROWS:
    asked = (weight - parts * PART) / COIL
    lo = math.floor(asked)
    if (lo + curls) % 2:
        lo -= 1
    hi = lo + 2
    print(f"    {name:44s} {weight:12.5f}   {parts:2d} parts   {asked:15.2f}   "
          f"{lo} -> {parts * PART + lo * COIL:8.2f};  {hi} -> {parts * PART + hi * COIL:8.2f}")
print("    (the rho's weight is not sharp: it lasts so short a time that its weight is spread over about 150 MeV;")
print("     general knowledge, to verify. Nothing is to be made of how near any of these comes.)")

# ----------------------------------------------------------------------------- K7
print("K7  measured: the same pair with spin 1 and with spin 0 (and the heavy against the light up, up, down)")
PAIRS = [
    ("rho and pion (up, down)", 775.26, 139.57039),
    ("K* and K (one strange)", 891.88, 493.677),
    ("D* and D (one charm)", 2006.86, 1864.84),
    ("B* and B (one bottom)", 5324.75, 5279.41),
    ("delta and proton (three quarks)", 1232.0, 938.27209),
]
print("    pair                              heavier MeV   lighter MeV   difference MeV   in coils   difference of the squares, GeV squared")
for name, hi_w, lo_w in PAIRS:
    print(f"    {name:32s} {hi_w:11.2f}   {lo_w:11.2f}   {hi_w - lo_w:14.2f}   {(hi_w - lo_w) / COIL:8.1f}   "
          f"{(hi_w * hi_w - lo_w * lo_w) / 1e6:10.3f}")

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held. A look: it can kill, not crown.")
