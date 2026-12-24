"""A look (sandbox, rule 16), 23 December 2026: what sets the speed of a lossless hop rule's long waves, and
whether gravity's lane and light's lane must be of one length to travel together.

Her words (notebook, 23 December, later still): "I want you to review the work and see if we can clarify the
cohesive story so that gravity/face waves and box diagonal waves move at same rate. I wonder if we were to pivot
a side so that the face diagonals ... or is there a shape where the face diagonals come to the same root 6
length? do we need to match something like that to get the gravity and light waves to travel at c?"

By hand before the run (ours; two lines). A rule psi(t+1, x) = sum over steps h of A_h psi(t, x - h), with
U(q) = sum A_h exp(i q.h). Write B_i = sum h_i A_h and C_ij = sum h_i h_j A_h. If the rule is lossless (U(q)
unitary for every q) and leaves a wave of no wave number alone (U(0) = 1), then expanding U(q)^dagger U(q) = 1 to
second order in q gives B_i Hermitian and
        (B_i B_j + B_j B_i) / 2 = Hermitian part of C_ij.
Adding the three directions: B_x^2 + B_y^2 + B_z^2 = sum over steps of |h|^2 times the Hermitian part of A_h.
If every step has one length L the right side is L^2 (because the A_h add up to 1). If the long waves have one
speed v in every direction, the left side is 3 v^2. So v = L / root 3, whatever the rule, whatever the number
of numbers a point. (The published form: the Pavia group's "the rescaling factor in the general case is root d",
read in the body by the search of 23 December, `docs/reading/notes/2026-12-23_prior_work_face_diagonal_hop_rule.md`.)

EXPECTATIONS, written before computing:
  T1. The identity (B_i B_j + B_j B_i)/2 = Hermitian part of C_ij holds to 1e-9 for: the published kind of rule
      on the body diagonals (shifts 1, 1, 1); one tick of the box rule of `light_on_box_look.py` (shifts 1, 1,
      2); three ticks of it taken as one rule; and the candidate rule on the face diagonals (its saved matrices,
      if the file is on this machine).
  T2. Where every step has one length: B_x^2 + B_y^2 + B_z^2 = L^2 times the identity: 3 for the body rule, 6
      for one tick of the box rule (its speeds along the three directions are 1, 1, 2, and 1 + 1 + 4 = 6), 2 for
      the face candidate (speed root(2/3) = 0.8165 three times over).
  T3. Three ticks of the box rule as one rule: its steps are of several lengths, and the sum of |h|^2 times the
      Hermitian part of A_h is 48 times the identity, which is 3 times 4^2 (speed 4 for three ticks). A straight
      run of three box steps would give 54. So that rule is slower than root 2 a tick because its three steps
      wind round and do not run straight.
  T4. Arithmetic: one-speed rules whose steps all have one length travel, with one tick a hop, at 0.8165, 1 and
      1.4142 edges a tick on the face, body and box diagonals (in the proportion of the lengths); with a hop's
      time in proportion to its length all three travel at 1 / root 3 = 0.57735 of the link-crossing speed.
  T5. Whole numbers: no rectangle lying in a face plane of the web has a diagonal of root 6 (a^2 + b^2 = 6 has
      no solution); every step of length root 6 between points is a box diagonal (24 of them); each box diagonal
      is two face diagonals end to end with 60 degrees between them, in 2 ways.

OUTCOME (23 December; output speed_by_length_look_2026-12-23.txt): T1, T2, T3, T4 HELD (the identity to 5e-17,
1e-16, 4e-15 and 2.5e-13 on the four rules; the sums 3, 6, 48 and 2). T5 FAILED on one part: no flat rectangle
(held), 24 steps of length root 6, all box diagonals (held), 60 degrees (held), but each box diagonal is two face
diagonals end to end in ONE way, not two; I had counted the two orders of the same pair as two ways.
"""
import itertools
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).parent / "out"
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


def matrices(rule, n):
    """Read a rule's steps and matrices from the rule itself: sample it on a grid of waves, transform back.
    The rule is written with exp(-i k.h), so the step read is h."""
    grid = 2 * np.pi * np.fft.fftfreq(n)
    s = rule(np.zeros(3)).shape[0]
    W = np.zeros((n, n, n, s, s), complex)
    for i, j, l in itertools.product(range(n), repeat=3):
        W[i, j, l] = rule(np.array((grid[i], grid[j], grid[l])))
    A = np.fft.fftn(W, axes=(0, 1, 2)) / n ** 3
    H, M = [], []
    for i, j, l in itertools.product(range(n), repeat=3):
        if np.abs(A[i, j, l]).max() > 1e-12:
            H.append(tuple(((v + n // 2) % n) - n // 2 for v in (i, j, l)))
            M.append(A[i, j, l])
    return np.array(H, float), np.array(M)


def herm(X):
    return (X + X.conj().T) / 2


def moments(H, M):
    s = M.shape[1]
    B = [sum(h[i] * m for h, m in zip(H, M)) for i in range(3)]
    C = [[sum(h[i] * h[j] * m for h, m in zip(H, M)) for j in range(3)] for i in range(3)]
    S = sum((h @ h) * herm(m) for h, m in zip(H, M))
    return B, C, S, s


def main():
    say("A look, 23 December 2026: what sets the speed of a lossless hop rule's long waves")
    say()
    rules = [
        ("body rule (shifts 1, 1, 1)", *matrices(lambda k: tick(k, (1, 1, 1)), 4)),
        ("box rule, one tick (shifts 1, 1, 2)", *matrices(lambda k: tick(k, (1, 1, 2)), 8)),
        ("box rule, three ticks as one", *matrices(
            lambda k: tick(k, (1, 2, 1)) @ tick(k, (2, 1, 1)) @ tick(k, (1, 1, 2)), 16)),
    ]
    f = OUT / "face_rule_face_8.npy"
    if f.exists():
        FACE = [h for h in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in h) == 2]
        Af = np.load(f)
        rng = np.random.default_rng(1)
        w = 0.0
        for _ in range(200):
            q = rng.uniform(-np.pi, np.pi, 3)
            u = sum(a * np.exp(1j * (q @ np.array(h, float))) for a, h in zip(Af, FACE))
            w = max(w, np.abs(u.conj().T @ u - np.eye(Af.shape[1])).max())
        if w < 1e-9:
            rules.append(("face candidate (saved matrices, 8 numbers a point)", np.array(FACE, float), Af))
        else:
            say("(the saved face candidate is not lossless in the step order tried, %.1e: left out)" % w)
    else:
        say("(the face candidate's saved matrices are not on this machine: left out)")

    ok1 = ok2 = ok3 = True
    for name, H, M in rules:
        B, C, S, s = moments(H, M)
        one = np.eye(s)
        u0 = np.abs(M.sum(axis=0) - one).max()
        worst = max(np.abs((B[i] @ B[j] + B[j] @ B[i]) / 2 - herm(C[i][j])).max() for i in range(3) for j in range(3))
        hermB = max(np.abs(b - b.conj().T).max() for b in B)
        lens = sorted({round(float(h @ h), 6) for h in H})
        sumB2 = sum(b @ b for b in B)
        prop = np.abs(sumB2 - (np.trace(sumB2).real / s) * one).max()
        say("%s: %d steps, squared lengths %s, %d numbers a point" % (name, len(H), lens, s))
        say("    T1: the matrices add up to 1 within %.1e; B Hermitian within %.1e; the identity holds within %.1e"
            % (u0, hermB, worst))
        say("    B_x^2 + B_y^2 + B_z^2 = %.6f times the identity (within %.1e); B_i^2 for the three directions: %s"
            % (np.trace(sumB2).real / s, prop, ", ".join("%.4f" % (np.trace(b @ b).real / s) for b in B)))
        ok1 &= worst < 1e-9 and u0 < 1e-9 and hermB < 1e-9
        if len(lens) == 1:
            ok2 &= abs(np.trace(sumB2).real / s - lens[0]) < 1e-9 and prop < 1e-9
            say("    T2: every step has squared length %.0f, and the sum is %.6f" % (lens[0], np.trace(sumB2).real / s))
        else:
            sS = np.trace(S).real / s
            ok3 &= abs(sS - 48) < 1e-9 and np.abs(S - 48 * one).max() < 1e-9
            say("    T3: sum of |h|^2 times the Hermitian part of A_h = %.6f times the identity; 3 x 4^2 = 48; a"
                " straight run of three box steps would give 54" % sS)
    say("T1 %s   T2 %s   T3 %s" % tuple("HELD" if o else "FAILED" for o in (ok1, ok2, ok3)))
    say()

    L = {"face": np.sqrt(2), "body": np.sqrt(3), "box": np.sqrt(6)}
    say("T4. one-speed rules with steps of one length, v = L / root 3:")
    for k, v in L.items():
        say("    %-5s L = %.4f: one tick a hop %.4f edges a tick; a hop's time by its length %.5f of the"
            " link-crossing speed" % (k, v, v / np.sqrt(3), (v / np.sqrt(3)) / v))
    ok4 = all(abs((v / np.sqrt(3)) / v - 1 / np.sqrt(3)) < 1e-12 for v in L.values())
    say("T4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    flat = [(a, b) for a in range(0, 11) for b in range(a, 11) if a * a + b * b == 6]
    six = [h for h in itertools.product(range(-3, 4), repeat=3) if sum(x * x for x in h) == 6]
    box = [h for h in six if sorted(abs(x) for x in h) == [1, 1, 2]]
    face = [h for h in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in h) == 2]
    ways = {}
    for a, b in itertools.combinations(face, 2):
        tot = tuple(x + y for x, y in zip(a, b))
        if sum(x * x for x in tot) == 6:
            ways.setdefault(tot, []).append(np.degrees(np.arccos(np.dot(a, b) / 2.0)))
    say("T5. rectangles in a face plane with a diagonal of root 6 (whole-number sides up to 10): %d; steps of"
        " length root 6 between points: %d, of which box diagonals: %d" % (len(flat), len(six), len(box)))
    say("    box diagonals that are two face diagonals end to end: %d of %d, each in %s ways, the angle between"
        " the two %s degrees; a face diagonal would have to stretch by %.4f to be root 6 long"
        % (len(ways), len(box), sorted({len(v) for v in ways.values()}),
           sorted({round(float(x), 6) for v in ways.values() for x in v}), np.sqrt(3)))
    ok5 = len(flat) == 0 and len(six) == 24 and len(box) == 24 and len(ways) == 24 and \
        {len(v) for v in ways.values()} == {2} and {round(float(x), 6) for v in ways.values() for x in v} == {60.0}
    say("T5 %s" % ("HELD" if ok5 else "FAILED"))

    base = OUT / "speed_by_length_look_2026-12-23"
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
