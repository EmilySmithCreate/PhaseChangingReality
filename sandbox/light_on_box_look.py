"""A look (sandbox, rule 16), 23 December 2026: light on the box diagonals.

Her words (notebook, 23 December, later still), on our table's headings "Body diagonals (light's lane)" and
"Box diagonals (matter)": "my proposal is that light lane is box diagonals not body diagonals. as collapsing
always happens black to black white to white corners meeting and becoming a loop or getting closer to meeting
then flattening out as a wave moving at the speed of light."

A box diagonal is a step of the kind (1, 1, 2) in cube edges (length root 6); there are 24. A body diagonal is
(1, 1, 1) (root 3; 8 of them); a face diagonal (1, 1, 0) (root 2; 12).

The rule tried in X3 (ours, the simplest lossless one that steps only on box diagonals; 2 numbers a point): in
one tick, a shift of 1 along x by the sign of the list's x-part, then 1 along y by its y-part, then 2 along z by
its z-part; the next tick the long shift is along x, the next along y, and round again. With every shift 1 this
is the published kind of rule for the body diagonals (Bialynicki-Birula 1994; general knowledge, to verify).

EXPECTATIONS, written before computing:
  X1. All 24 box steps join like colors. From one black point they reach every black point of a wrap-around
      block of 6 x 6 x 6 points (108) and no white point.
  X2. The spiral. The steps (1,1,2), (2,1,1), (1,2,1) are carried one into the next by a third of a turn about
      the body diagonal (1,1,1), and together they make (4,4,4): four body diagonals, straight. So box steps taken
      in that order go round a body diagonal once in three steps, a third of a turn a step. Each step goes
      4 / root 3 = 2.3094 edges along the body diagonal and root(2/3) = 0.8165 across it.
  X3. The rule: (a) lossless (to 1e-12, 2,000 random waves, each tick alone and the three together); (b) each
      tick steps on 8 box diagonals and on nothing else, the three ticks on all 24; (c) long waves travel at one
      speed in every direction, 4/3 of a cube edge a tick (within 1e-3 at a wave number of 1e-4, 200 random
      directions), half of the list's two numbers each way.
  X4. Speeds, by arithmetic from X3: with one tick a hop, 1.3333 edges a tick against 1 for the published rule
      on the body diagonals and 0.8165 for the candidate rule on the face diagonals; with a hop's time in
      proportion to its length, 0.5443 of the link-crossing speed against 0.5774 and 0.5774. So THIS rule does
      not travel with the face candidate on either reading (ratios 1.633 and 0.943).
"""
import itertools
import sys
from pathlib import Path

import numpy as np

lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)


def shift(sig, ka):
    return np.cos(ka) * I2 - 1j * np.sin(ka) * sig


def tick(k, a):
    return shift(SX, k[0] * a[0]) @ shift(SY, k[1] * a[1]) @ shift(SZ, k[2] * a[2])


LONG = ((1, 1, 2), (2, 1, 1), (1, 2, 1))


def three(k):
    return tick(k, LONG[2]) @ tick(k, LONG[1]) @ tick(k, LONG[0])


def support(a, n=8):
    """The steps a tick uses, read from the rule itself: sample it on a grid of waves and transform back."""
    grid = 2 * np.pi * np.fft.fftfreq(n)
    W = np.zeros((n, n, n, 2, 2), complex)
    for i, j, l in itertools.product(range(n), repeat=3):
        W[i, j, l] = tick((grid[i], grid[j], grid[l]), a)
    A = np.fft.fftn(W, axes=(0, 1, 2)) / n ** 3
    steps = set()
    for i, j, l in itertools.product(range(n), repeat=3):
        if np.abs(A[i, j, l]).max() > 1e-12:
            steps.add(tuple(((v + n // 2) % n) - n // 2 for v in (i, j, l)))
    return steps


def main():
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: light on the box diagonals")
    say()

    # X1
    box = set()
    for perm in set(itertools.permutations((1, 1, 2))):
        for sg in itertools.product((1, -1), repeat=3):
            box.add(tuple(a * b for a, b in zip(perm, sg)))
    like = all(sum(h) % 2 == 0 for h in box)
    n = 6
    seen, front = {(0, 0, 0)}, [(0, 0, 0)]
    while front:
        nxt = []
        for p in front:
            for h in box:
                q = tuple((a + b) % n for a, b in zip(p, h))
                if q not in seen:
                    seen.add(q)
                    nxt.append(q)
        front = nxt
    blacks = sum(1 for p in itertools.product(range(n), repeat=3) if sum(p) % 2 == 0)
    whites_reached = sum(1 for p in seen if sum(p) % 2 == 1)
    say("X1. box steps: %d; all join like colors: %s; from one black point they reach %d of the %d black points of"
        " a 6 x 6 x 6 block and %d white points" % (len(box), like, len(seen) - whites_reached, blacks, whites_reached))
    ok1 = len(box) == 24 and like and len(seen) == blacks and whites_reached == 0
    say("X1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # X2
    turn = lambda v: (v[2], v[0], v[1])                   # a third of a turn about (1, 1, 1)
    s1, s2, s3 = (1, 1, 2), (2, 1, 1), (1, 2, 1)
    total = tuple(a + b + c for a, b, c in zip(s1, s2, s3))
    axis = np.ones(3) / np.sqrt(3)
    along = float(np.dot(s1, axis))
    across = float(np.sqrt(6 - along ** 2))
    say("X2. a third of a turn about (1,1,1) carries (1,1,2) to %s and that to %s; the three together make %s;"
        % (turn(s1), turn(turn(s1)), total))
    say("    each step goes %.4f edges along the body diagonal and %.4f across it" % (along, across))
    ok2 = turn(s1) == s2 and turn(s2) == s3 and total == (4, 4, 4) and abs(along - 4 / np.sqrt(3)) < 1e-12 \
        and abs(across - np.sqrt(2 / 3)) < 1e-12
    say("X2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # X3
    worst = 0.0
    for _ in range(2000):
        k = rng.uniform(-np.pi, np.pi, 3)
        for a in LONG:
            W = tick(k, a)
            worst = max(worst, np.abs(W.conj().T @ W - I2).max())
        W = three(k)
        worst = max(worst, np.abs(W.conj().T @ W - I2).max())
    say("X3a. lossless: largest miss over 2,000 random waves, each tick and the three together: %.1e" % worst)
    used = [support(a) for a in LONG]
    all_used = set().union(*used)
    say("X3b. steps used by the three ticks: %d, %d, %d; all of them box steps: %s; together %d different, the"
        " whole set of 24: %s" % (len(used[0]), len(used[1]), len(used[2]), all(u <= box for u in used),
                                  len(all_used), all_used == box))
    kk = 1e-4
    speeds, split_ok = [], True
    for _ in range(200):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        ph = np.angle(np.linalg.eigvals(three(kk * d)))
        speeds.extend(np.abs(ph) / (3 * kk))
        split_ok &= (ph > 0).sum() == 1 and (ph < 0).sum() == 1
    speeds = np.array(speeds)
    say("X3c. long waves (wave number %.0e, 200 random directions): speed %.6f to %.6f edges a tick (4/3 ="
        " %.6f); one of the two numbers each way in every direction: %s" % (kk, speeds.min(), speeds.max(), 4 / 3, split_ok))
    sp = []
    for _ in range(200):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        ph = np.angle(np.linalg.eigvals(three(0.25 * d)))
        sp.extend(np.abs(ph) / (3 * 0.25) / (4 / 3))
    say("    described: at a wave number of 0.25 (a wavelength of about 25 edges) the speed is %.3f to %.3f of its"
        " long-wave value, by direction" % (min(sp), max(sp)))
    ok3 = worst < 1e-12 and all(len(u) == 8 and u <= box for u in used) and all_used == box and split_ok and \
        np.abs(speeds - 4 / 3).max() < 1e-3
    say("X3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # X4
    v_box, v_body, v_face = 4 / 3, 1.0, np.sqrt(2 / 3)
    r_box, r_body, r_face = v_box / np.sqrt(6), v_body / np.sqrt(3), v_face / np.sqrt(2)
    say("X4. one tick a hop: this rule %.4f edges a tick; the published body-diagonal rule %.4f; the face candidate"
        " %.4f; this rule over the face candidate %.3f" % (v_box, v_body, v_face, v_box / v_face))
    say("    a hop's time in proportion to its length (speeds as shares of the link-crossing speed): %.4f; %.4f;"
        " %.4f; this rule over the face candidate %.3f" % (r_box, r_body, r_face, r_box / r_face))
    ok4 = abs(v_box / v_face - 1.633) < 1e-3 and abs(r_box / r_face - 0.943) < 1e-3
    say("X4 %s" % ("HELD" if ok4 else "FAILED"))

    base = Path(__file__).parent / "out" / "light_on_box_look_2026-12-23"
    out_path = Path(str(base) + ".txt")
    k = 2
    while out_path.exists():                              # results are append-only: never overwrite an output
        out_path = Path(str(base) + "_run%d.txt" % k)
        k += 1
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out_path)


if __name__ == "__main__":
    sys.exit(main())
