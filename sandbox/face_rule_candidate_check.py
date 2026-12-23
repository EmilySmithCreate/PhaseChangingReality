"""A hand check of the candidate the overnight search found (sandbox, 23 December 2026).

The search (sandbox/face_rule_search_look.py, seed 2, lists of 8 numbers a point) ended with "FOUND": a hop rule
on the twelve face diagonals, lossless, one speed to first order, leftover 6.8e-13, speed 0.8165 cube edges a
tick. The expectation written before that run was that none would be found, so that expectation FAILED; and the
same text said a find "is a candidate to check by hand and not a result". This is that check. It uses numpy only
(the search used jax), reads the saved matrices (out/face_rule_face_8.npy) and recomputes everything from them.

A rule here is twelve 8 x 8 matrices A_h, one for each face-diagonal step h; a wave with wave vector q is
multiplied each tick by U(q) = sum_h A_h exp(i q.h). Lengths are in cube edges, so a step is root 2 long.

Expectations, written before the first run of this script:
C0 (the tool's check). The saved body-diagonal rule (2 numbers; the published one) is lossless to 1e-12 over 2,000
   random waves and its long waves (|q| = 0.001) travel at 1 in 200 random directions to 1e-4. If not, this
   script is at fault.
C1. The candidate is lossless: U(q) keeps every length to 1e-10 over 2,000 random waves from a fresh seed.
C2. Long waves (|q| = 0.001), 200 random directions: all eight speeds are +v or -v, four of each, the same v in
   every direction to 1e-4 of itself. Guess: v = root(2/3) = 0.816497 to 1e-6 (a step's length over root 3, as
   for the body-diagonal rule, where it is root 3 over root 3 = 1).
C3. The search's own conditions, recomputed here in numpy: every one below 1e-9.
C4 (a description). Does the rule split into smaller rules? The number of independent matrices that commute
   with all twelve A_h and their conjugate transposes: 1 means it does not split. No guess.
C5 (a description). Shorter waves: the spread of speed over 200 directions at |q| = 0.1, 0.5, 1.0, beside the
   same for the body-diagonal rule. Guess: both are uneven at short waves, as the one-number rule was.
C6 (a description). Handedness of the long-wave limit: how many of the eight numbers turn each way.
C7 (arithmetic). The candidate's speed beside light's in the body-diagonal rule under the two clock rules in
   the record: one tick a hop, and a hop's time in proportion to its length.
What would count against the candidate: C1, C2 or C3 failing.

RUN 1 (out/face_rule_candidate_check_2026-12-23.txt) and what was changed after it, said plainly. C1 held. C0
and C3 FAILED as written, and both failures were this script's: (a) the speed read at |q| = 0.001 differs by
direction by about 1e-4 for the published body-diagonal rule as well (1.9e-4) as for the candidate (9.7e-5),
because both rules' speeds have a correction of first order in |q| (the published rule's own formula has it), so
a tolerance of 1e-4 at that |q| was wrong; (b) C3 took v from that read, and the one-speed condition then
misses by 5.6e-6. C4 said the rule splits in two. Changes for run 2, made after seeing run 1: v is taken from
the rule itself (v^2 = trace of B_i^2 over 8), the long-wave speed is read at |q| = 1e-5 with tolerance 1e-5
for both rules, and two descriptions are added: C8, the two smaller rules it splits into (sizes, the weight
each puts on each of the twelve steps, hands), and C9, whether each smaller rule alone is lossless with one
speed. If C9 holds for a block of 4, a one-speed rule with 4 numbers exists, which earlier starts did not find;
the earlier searches forced equal weight on the twelve steps, so that would not contradict them.
"""
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "out"
LOG = OUT / "face_rule_candidate_check_2026-12-23.txt"
n = 2
while LOG.exists():
    LOG = OUT / ("face_rule_candidate_check_2026-12-23_run%d.txt" % n)
    n += 1
lines = []


def say(t):
    print(t, flush=True)
    lines.append(t)
    LOG.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


import itertools
BODY = [h for h in itertools.product((-1, 1), repeat=3)]
FACE = [h for h in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in h) == 2]


def U(A, H, q):
    return sum(a * np.exp(1j * (q @ h)) for a, h in zip(A, H))


def loss(A, H, rng, n=2000):
    s = A.shape[1]
    w = 0.0
    for _ in range(n):
        q = rng.uniform(-np.pi, np.pi, 3)
        u = U(A, H, q)
        w = max(w, abs(u.conj().T @ u - np.eye(s)).max())
    return w


def speeds(A, H, k, rng, ndir=200):
    out = []
    for _ in range(ndir):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        ph = np.angle(np.linalg.eigvals(U(A, H, k * d))) / k
        out.append(np.sort(ph))
    return np.array(out)


rng = np.random.default_rng(20261223)
Hb = np.array(BODY, float)
Hf = np.array(FACE, float)
Ab = np.load(OUT / "face_rule_body_2.npy")
Af = np.load(OUT / "face_rule_face_8.npy")
say("candidate file: face_rule_face_8.npy, shape %s; body-diagonal rule: shape %s" % (Af.shape, Ab.shape))

# the search listed its steps in its own order; recover it by asking which order makes the rule lossless
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))


def find_order(A, cands):
    """The search's step order is itertools order of its own list; try the natural ones and keep the lossless one."""
    best = None
    for name, H in cands:
        w = loss(A, np.array(H, float), np.random.default_rng(1), 50)
        if best is None or w < best[0]:
            best = (w, name, np.array(H, float))
    return best


cand_f = [("product order", FACE),
          ("sorted", sorted(FACE)),
          ("pairs of axes", [tuple(v) for v in ([(a, b, 0) for a in (1, -1) for b in (1, -1)] + [(a, 0, b) for a in (1, -1) for b in (1, -1)] + [(0, a, b) for a in (1, -1) for b in (1, -1)])])]
cand_b = [("product order", BODY), ("reversed", BODY[::-1]),
          ("signs 1,-1", [h for h in itertools.product((1, -1), repeat=3)])]
wb, nb_, Hb = find_order(Ab, cand_b)
wf, nf_, Hf = find_order(Af, cand_f)
say("step order that makes each rule lossless: body '%s' (loss %.1e), face '%s' (loss %.1e)" % (nb_, wb, nf_, wf))

# C0
lb = loss(Ab, Hb, rng)
sb = speeds(Ab, Hb, 1e-5, rng)
c0 = lb < 1e-12 and abs(np.abs(sb) - 1).max() < 1e-5
say("C0 body-diagonal rule: worst loss %.1e over 2,000 waves; long-wave speeds within %.1e of 1 in 200 directions" % (lb, abs(np.abs(sb) - 1).max()))
say("C0 " + ("HELD" if c0 else "FAILED"))

# C1
lf = loss(Af, Hf, rng)
say("C1 candidate: worst loss %.1e over 2,000 random waves" % lf)
say("C1 " + ("HELD" if lf < 1e-10 else "FAILED"))

# C2
sf = speeds(Af, Hf, 1e-5, rng)
B = np.einsum("hj,hab->jab", Hf, Af)
v = float(np.sqrt(np.mean([np.trace(B[i] @ B[i]).real / 8 for i in range(3)])))
spread = abs(np.abs(sf) / v - 1).max()
four = bool(((sf > 0).sum(1) == 4).all())
say("C2 candidate, long waves: mean speed %.7f; root(2/3) = %.7f; largest relative spread over 200 directions and 8 numbers %.1e; four each way in every direction: %s"
    % (v, np.sqrt(2 / 3), spread, four))
c2 = spread < 1e-5 and four
say("C2 " + ("HELD" if c2 else "FAILED") + "; the guess v = root(2/3) " + ("held" if abs(v - np.sqrt(2 / 3)) < 1e-9 else "FAILED (difference %.2e)" % (v - np.sqrt(2 / 3))))

# C3: the search's conditions, in numpy
s = 8
E = np.eye(s)
worst = 0.0
diffs = {}
for i, h in enumerate(Hf):
    for j, g in enumerate(Hf):
        key = tuple((h - g).astype(int))
        diffs[key] = diffs.get(key, 0) + Af[i].conj().T @ Af[j]
for key, M in diffs.items():
    worst = max(worst, abs(M - (E if not any(key) else 0)).max())
r_unit = worst
r_sum = abs(Af.sum(0) - E).max()
B = np.einsum("hj,hab->jab", Hf, Af)
r_herm = max(abs(B[i] - B[i].conj().T).max() for i in range(3))
r_cliff = max(abs(B[i] @ B[j] + B[j] @ B[i] - 2 * v * v * (i == j) * E).max() for i in range(3) for j in range(3))
wts = np.array([np.linalg.norm(a) ** 2 for a in Af])
say("C3 conditions recomputed: lossless %.1e; sum of the twelve is the identity %.1e; first moments Hermitian %.1e; one-speed (Clifford) %.1e; weight on each step %.6f to %.6f (8/12 = %.6f)"
    % (r_unit, r_sum, r_herm, r_cliff, wts.min(), wts.max(), 8 / 12))
say("C3 " + ("HELD" if max(r_unit, r_sum, r_herm, r_cliff) < 1e-9 else "FAILED"))

# C4: does it split?
def commutant_dim(mats, tol=1e-8):
    rows = []
    I8 = np.eye(mats[0].shape[0])
    for a in mats:
        rows.append(np.kron(I8, a) - np.kron(a.T, I8))
    sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return int((sv < tol * sv.max()).sum()), sv[-4:]


d1, tail1 = commutant_dim(list(Af) + [a.conj().T for a in Af])
d2, tail2 = commutant_dim(list(Af))
db, _ = commutant_dim(list(Ab) + [a.conj().T for a in Ab])
say("C4 independent matrices commuting with all twelve and their conjugate transposes: %d (smallest singular values %s); with the twelve alone: %d; body-diagonal rule: %d"
    % (d1, np.array2string(tail1, precision=2), d2, db))
say("C4 reading: " + ("it does not split into smaller rules" if d1 == 1 else "it splits (the count is the sum of squares of how many times each smaller rule appears)"))

# C5: shorter waves
for k in (0.1, 0.5, 1.0):
    a = np.abs(speeds(Af, Hf, k, rng))
    b = np.abs(speeds(Ab, Hb, k, rng))
    say("C5 |q| = %.1f: candidate speeds %.4f to %.4f of its long-wave speed; body-diagonal rule %.4f to %.4f of its own"
        % (k, a.min() / v, a.max() / v, b.min(), b.max()))

# C6: handedness
chir = np.linalg.eigvals(1j * B[0] @ B[1] @ B[2] / v ** 3)
say("C6 handedness of the long-wave limit (eigenvalues of i B1 B2 B3 / v^3): %d of one hand, %d of the other (values %s)"
    % (int((chir.real > 0).sum()), int((chir.real < 0).sum()), np.array2string(np.sort(chir.real), precision=4)))
chb = np.linalg.eigvals(1j * np.einsum("hj,hab->jab", Hb, Ab)[0] @ np.einsum("hj,hab->jab", Hb, Ab)[1] @ np.einsum("hj,hab->jab", Hb, Ab)[2])
say("   body-diagonal rule: %s" % np.array2string(np.sort(chb.real), precision=4))

# C7: beside light
say("C7 with one tick a hop: candidate %.4f cube edges a tick, light (body diagonals) 1.0000: the candidate is %.4f of light's speed"
    % (v, v))
say("   with a hop's time in proportion to its length (face hop root 2, body hop root 3): candidate %.6f, light %.6f cube edges a unit of time: ratio %.6f"
    % (v / np.sqrt(2), 1 / np.sqrt(3), (v / np.sqrt(2)) / (1 / np.sqrt(3))))
# C8, C9: the smaller rules
mats = list(Af) + [a.conj().T for a in Af]
rows = [np.kron(E, a) - np.kron(a.T, E) for a in mats]
_, sv, Vh = np.linalg.svd(np.vstack(rows))
null = Vh[-2:].conj()
X = sum(c * z.reshape(8, 8, order="F") for c, z in zip((0.37, 0.81), null))
X = X + X.conj().T
assert max(abs(X @ a - a @ X).max() for a in mats) < 1e-9
ev, vec = np.linalg.eigh(X)
groups = []
for i, e in enumerate(ev):
    for g in groups:
        if abs(ev[g[0]] - e) < 1e-6:
            g.append(i)
            break
    else:
        groups.append([i])
say("C8 it splits into %d smaller rules of sizes %s" % (len(groups), [len(g) for g in groups]))
for gi, g in enumerate(groups):
    P = vec[:, g]
    Ag = np.array([P.conj().T @ a @ P for a in Af])
    w = np.array([np.linalg.norm(a) ** 2 for a in Ag])
    lg_ = loss(Ag, Hf, rng, 500)
    Bg = np.einsum("hj,hab->jab", Hf, Ag)
    vg = float(np.sqrt(np.mean([np.trace(Bg[i] @ Bg[i]).real / len(g) for i in range(3)])))
    cl = max(abs(Bg[i] @ Bg[j] + Bg[j] @ Bg[i] - 2 * vg * vg * (i == j) * np.eye(len(g))).max() for i in range(3) for j in range(3))
    ch = np.linalg.eigvals(1j * Bg[0] @ Bg[1] @ Bg[2] / vg ** 3).real
    say("   rule %d: %d numbers a point; weight on the twelve steps %s (equal would be %.4f); loss alone %.1e; speed %.7f; one-speed condition %.1e; hands %d and %d"
        % (gi + 1, len(g), np.array2string(w, precision=4), len(g) / 12, lg_, vg, cl, int((ch > 0).sum()), int((ch < 0).sum())))
    say("C9 rule %d alone: lossless %s, one speed %s" % (gi + 1, "yes" if lg_ < 1e-10 else "NO", "yes" if cl < 1e-9 else "NO"))
    np.save(OUT / ("face_rule_face_8_block%d_%d.npy" % (gi + 1, len(g))), Ag) if not (OUT / ("face_rule_face_8_block%d_%d.npy" % (gi + 1, len(g)))).exists() else None
say("written " + LOG.name)
