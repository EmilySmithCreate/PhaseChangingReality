"""A look (sandbox, rule 16), 22 December 2026: is there a lossless hop rule on the face diagonals with one speed in
every direction, with 4, 6 or 8 numbers a point?  (The handoff's test G4, as a look.)

Her decision 11 (22 December): the dark photon is "massless and as fast as light", hopping along face diagonals.
Light's own rule on the body diagonals is published with 2 numbers a point (Bialynicki-Birula 1993; D'Ariano and
Perinotti 2013). On the 12 face diagonals the published proof rules out 2 numbers; the chat's `face4c.py` found a
lossless rule with 4 but none with 4 and one speed in every direction, in about 38 starts from one fixed list.

The search is the chat's (`sandbox/gravity_looks_2026-12-22/face4c.py`), kept term for term: unknown matrices A_h,
one for each step h; lossless (the sum over pairs of steps with the same difference of A_h^dagger A_h' is the
identity for difference zero and nothing otherwise); and for one speed v: the A_h sum to the identity, the first
moments B_i = sum h_i A_h are Hermitian and B_i B_j + B_j B_i = 2 v^2 delta_ij. Solved by least squares from random
starts. What is new here: a check that the tool finds the published rule (stage 0), a different seed (so these
starts are not the chat's), and 6 and 8 numbers a point.

WHAT THIS LOOK CAN AND CANNOT DO, written before running. Finding a rule is exact (it can be checked to fifteen
figures) and would mean decision 11 has a rule to stand on. Finding none in N starts proves nothing: it is not a
kill. Only a proof kills, and none is attempted here.

EXPECTATIONS, written before running:
  E0. Stage 0 (the 8 body diagonals, 2 numbers, one speed): found within the first few starts. If it is not, the
      tool is at fault and stages 1 to 3 say nothing.
  E1 to E3. Face diagonals with 4, 6, 8 numbers and one speed: no expectation; ours is a guess that 4 fails again.

Run with a Python that has jax (the laptop's has not): the session's scratch environment.
Usage: python face_rule_search_look.py [seed] [budget_seconds_4] [budget_6] [budget_8]

ADDED 23 December 2026 (her "kick off a calc"): an overnight run with seed 2 and budgets of 5400, 10800 and
10800 seconds, because the run of 22 December gave 6 and 8 numbers a point only 2 starts and 1.
EXPECTATION, written before it started: stage 0 finds the published body-diagonal rule again; on the face
diagonals no one-speed rule is found with 4, 6 or 8 numbers a point (every leftover stays above 0.01).
If one IS found (leftover under 1e-10), it is a candidate to check by hand and not a result.
"""
import itertools
import sys
import time
from pathlib import Path

import jax
import jax.numpy as jnp
import numpy as np
from scipy.optimize import least_squares

jax.config.update("jax_enable_x64", True)
OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)
# seed 1 was the run of 22 December; any other seed writes its own file, so no output is overwritten
LOGFILE = OUT / ("face_rule_search_look_2026-12-22.txt" if (len(sys.argv) < 2 or sys.argv[1] == "1")
                 else "face_rule_search_look_2026-12-23_seed%s.txt" % sys.argv[1])
lines = []


def say(text):
    print(text, flush=True)
    lines.append(text)
    LOGFILE.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def build(dirs, s, one_speed):
    H = np.array(dirs, float)
    n = len(H)
    N = n * s * s
    E = np.eye(s)
    D = (H[:, None] - H[None]).astype(int).reshape(-1, 3)
    keys, inv = np.unique(D, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    zero = [i for i, k in enumerate(keys) if not k.any()][0]
    K = len(keys)
    T = np.zeros((K, s, s))
    T[zero] = E

    def res(x):
        A = (x[:N] + 1j * x[N:2 * N]).reshape(n, s, s)
        v = x[-1]
        P = jnp.einsum("aji,bjk->abik", A.conj(), A).reshape(n * n, s, s)
        M = jax.ops.segment_sum(P, inv, K) - T
        out = [M.real.ravel(), M.imag.ravel(), 3 * (jnp.einsum("hij,hij->h", A.conj(), A).real - s / n)]
        if one_speed:
            U0 = A.sum(0) - E
            out += [U0.real.ravel(), U0.imag.ravel()]
            B = jnp.einsum("hj,hab->jab", H, A)
            X = B - jnp.swapaxes(B.conj(), 1, 2)
            C = jnp.einsum("iab,jbc->ijac", B, B)
            C = C + jnp.swapaxes(C, 0, 1) - 2 * v * v * jnp.einsum("ij,ab->ijab", jnp.eye(3), E)
            out += [X.real.ravel(), X.imag.ravel(), C.real.ravel(), C.imag.ravel()]
        return jnp.concatenate(out)

    return H, n, N, jax.jit(res), jax.jit(jax.jacfwd(res))


def search(name, dirs, s, budget, seed):
    H, n, N, f, J = build(dirs, s, True)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    best = (9.0, None)
    starts = still = 0
    leftovers = []
    while time.time() - t0 < budget:
        starts += 1
        x0 = np.append(rng.normal(size=2 * N) / np.sqrt(n * s), 0.6)
        r = least_squares(lambda x: np.asarray(f(x)), x0, jac=lambda x: np.asarray(J(x)), max_nfev=150,
                          xtol=1e-15, ftol=1e-15, gtol=1e-15)
        c = float(np.sqrt((r.fun**2).sum()))
        if c < 1e-9 and abs(r.x[-1]) < 1e-3:
            still += 1
            c = 8.0
        leftovers.append(c)
        if c < best[0]:
            best = (c, r.x)
        if best[0] < 1e-9:
            break
    lo = np.sort(leftovers)
    say(f"{name}: {s} numbers a point, one speed: best leftover {best[0]:.1e} in {starts} starts "
        f"({time.time() - t0:.0f} s; seed {seed}); standing-still solutions {still}; "
        f"three smallest leftovers {[float(f'{v:.2e}') for v in lo[:3]]}")
    if best[0] < 1e-9:
        x = best[1]
        A = (x[:N] + 1j * x[N:2 * N]).reshape(n, s, s)
        v = abs(x[-1])
        rng2 = np.random.default_rng(1)
        worst = 0.0
        for _ in range(200):
            q = rng2.uniform(-np.pi, np.pi, 3)
            U = sum(a * np.exp(1j * q @ h) for a, h in zip(A, H))
            worst = max(worst, abs(U.conj().T @ U - np.eye(s)).max())
        say(f"    FOUND. worst loss over 200 random waves {worst:.1e}; speed {v:.4f} (in units where a step is "
            f"{np.linalg.norm(H[0]):.3f} long)")
        for kd in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 2, 3), (3, -1, 2)):
            kd = np.array(kd) / np.linalg.norm(kd)
            ph = np.sort(np.angle(np.linalg.eigvals(sum(a * np.exp(1j * 0.01 * kd @ h) for a, h in zip(A, H)))) / 0.01)
            say(f"    wave along {kd.round(2)}: speeds {ph.round(3)}")
        np.save(OUT / f"face_rule_{name}_{s}.npy", A)
    return best[0]


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    budgets = [float(a) for a in sys.argv[2:5]] or [360.0, 480.0, 240.0]
    body = list(itertools.product((-1, 1), repeat=3))
    face = [d for d in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, d)) == 2]
    say("stage 0, the tool's check (published: a rule exists)")
    c0 = search("body", body, 2, 90.0, seed)
    say("E0 " + ("HELD" if c0 < 1e-9 else "FAILED: the tool did not find the published rule; the rest says nothing"))
    for s, b in zip((4, 6, 8), budgets):
        search("face", face, s, b, seed)
    say("done")
