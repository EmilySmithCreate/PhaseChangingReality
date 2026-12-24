"""A look, 23 December 2026: a toy structure in three directions. Numbers on the links, one rule at every point.

Hers, the same day (notebook): "proceed with the runs and try to get closer to a toy structure that can describe
this and match rules." What it has to describe, from her decisions and the working rule: only the diagonals
count; a longer link takes longer to cross; gravity's wave on the face diagonals and light on the box diagonals
travel together; matter is slower than light "because it needs to do some backturns"; near a mass links are
longer to cross ("both"). Until now every clock, ruler and fall was on a line. This look asks whether the line's
rule has a version on her web.

THE STRUCTURE (ours):
  - A complex number sits on every link for each of the two directions of travel along it.
  - At a point with d links, the d numbers arriving, a, become the d numbers leaving, b = S a, with
        S = cos(theta) * (2/d) * J  -  exp(i theta) * F,
    J the all-ones table (every arrival feeds every departure alike) and F "straight back" (what arrived
    along a step leaves along the opposite step). theta is the BACK-TURN: theta = 0 is the wave; theta > 0 is
    a mover; theta = a quarter turn is a number that only bounces up and down its own link.
  - A leaving number takes n sub-ticks to cross its link, n the link's own (a longer link takes longer).
  On a line (d = 2) this is the line's rule of today: J - F is "straight on", and the back-turn is the same.

By hand before the run (ours). With every link n = 1: put a wave of wave number k in; the numbers obey
(z_h a_h + exp(i theta) a_-h = cos(theta) (2/d) * sum of a), z_h = exp(-i w) exp(i k.h); solving the pair h, -h
and summing gives
        cos(w) = cos(theta) * C(k),      C(k) = the mean of cos(k.h) over the d steps h,
for two traveling branches, and d - 2 patterns that do not travel at all (the arrivals at each point sum to
zero), beating at -theta and at half a turn minus theta, d/2 - 1 of each. On a line C = cos k: the line's
relation. For long waves C = 1 - k^2 L^2 / 6 in three directions for any of her three kinds of step (L the
step's length), so the wave's speed is L / sqrt(3) a link-crossing in every direction, and a mover has
w^2 = theta^2 + k^2 L^2 / 3 for small theta: one top speed for matter and wave, and a rest beat of theta.

EXPECTATIONS (written before computing):
  N1. Lossless: S times its own conjugate-transpose is the identity to 1e-13, for d = 8, 12, 24 and theta = 0,
      0.2, 0.4, 0.8 and a quarter turn.
  N2. The relation, by taking the one-tick step apart at a given k (a d by d table), for the face (12), body
      (8) and box (24) steps, theta = 0, 0.3, 0.8, five random k each: exactly two traveling branches, with
      cos(w) = cos(theta) C(k) to 1e-11; the other d - 2 at exp(i theta) and -exp(i theta), d/2 - 1 of each,
      whatever k.
  N3. One speed in every direction for long waves (theta = 0, |k| = 0.01, the three axes, the cube's long
      diagonal and 200 random directions): L / sqrt(3) a tick within 1e-4 (face 0.81650, body 1.00000, box
      1.41421), so 0.57735 of the link-crossing speed for all three under time by length. At |k| = 0.25 the
      speed differs by direction by under 1 % (by hand, between an axis and the cube's long diagonal: face
      0.09 %, body 0.35 %, box 0.26 %; found within a fifth of those).
  N4. The mover: at k = 0 it beats at theta exactly; for theta = 0.4 and |k| = 0.02 the beat is
      theta + k^2 L^2 / (6 tan theta) within 1e-3 of the added part; for theta = 0.05 and |k| up to 0.1,
      w^2 = theta^2 + k^2 L^2 / 3 within 0.5 %.
  N5. The rule run in place, sub-tick by sub-tick, on the face web (a 12^3 block, 864 points, wrapped round):
      a. every link 3 sub-ticks, a traveling pattern from N2 put in (theta 0.3): after 60 link-crossings every
         number is the starting one turned by 60 w, to 1e-11.
      b. links of 1 to 5 sub-ticks at random and a back-turn at random at every point: the total is kept to
         1e-11 over 2,000 sub-ticks. (Lossless whatever the lengths.)
      c. the same seed gives the same numbers.

What this cannot show. The numbers are plain numbers: there is no hand, curl or twist in them. Nothing here
makes a link longer near a mass, and nothing is released. Whether the still patterns are a fault or a feature
is not asked here.

OUTCOME (one run, 1 s; out/network_of_links_look_2026-12-23.txt):
  N1 HELD (8.9e-16). N2 HELD: two traveling branches and d/2 - 1 still patterns at each of the two beats, for
  all three kinds of step; the relation to 1e-15. N3 HELD: long waves 0.81650, 1.00000, 1.41421 a tick in every
  direction, 0.57735 of the link-crossing speed for all three; at wave number 0.25 the spread by direction is
  0.087 %, 0.349 %, 0.263 % (by hand 0.09, 0.35, 0.26). N4 FAILED as written for one of three: the part added
  by a wave number of 0.02 is 0.9996 (face), 0.9994 (body) and 0.9988 (box) of the by-hand value, and I had
  allowed 1e-3; the box step is the longest and the next term of the by-hand sum, which I left out, is
  larger for it. The beat at rest is theta to ten places, and w^2 = theta^2 + k^2 L^2 / 3 holds within 0.09,
  0.13 and 0.20 %. N5 HELD: the pattern after 60 link-crossings to 9e-15; with links of 1 to 5 sub-ticks at
  random and a back-turn at random the total is kept to 4e-16; the same seed gives the same numbers.
"""
import itertools
import time
from pathlib import Path

import numpy as np

BASE = Path(__file__).parent / "out" / "network_of_links_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def steps(kind):
    base = {"face": (1, 1, 0), "body": (1, 1, 1), "box": (1, 1, 2)}[kind]
    out = set()
    for perm in set(itertools.permutations(base)):
        for sg in itertools.product((1, -1), repeat=3):
            out.add(tuple(int(p * s) for p, s in zip(perm, sg)))
    H = np.array(sorted(out))
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    return H, opp


def node(d, opp, theta):
    F = np.zeros((d, d))
    F[np.arange(d), opp] = 1
    return np.cos(theta) * (2.0 / d) * np.ones((d, d)) - np.exp(1j * theta) * F


def bloch(H, opp, theta, k):
    return np.exp(-1j * H @ k)[:, None] * node(len(H), opp, theta)


def travelling_w(H, opp, theta, k):
    """The traveling branch's w (the positive one), read from the step's own table, not from the relation."""
    ev = np.linalg.eigvals(bloch(H, opp, theta, k))
    e = np.exp(1j * theta)
    keep = [v for v in ev if min(abs(v - e), abs(v + e)) > 1e-7]
    w = sorted(-np.angle(v) for v in keep)
    return w, len(keep)


class Web:
    """The rule in place. Points of one color of a cubic block N^3 (even sum of coordinates), wrapped round."""

    def __init__(self, N, H, opp):
        self.N, self.H, self.opp, self.d = N, H, opp, len(H)
        g = np.array([p for p in itertools.product(range(N), repeat=3) if sum(p) % 2 == 0])
        self.pts = g
        index = -np.ones((N, N, N), int)
        index[g[:, 0], g[:, 1], g[:, 2]] = np.arange(len(g))
        self.P = len(g)
        q = (g[:, None, :] + H[None, :, :]) % N
        self.dest = index[q[..., 0], q[..., 1], q[..., 2]]            # [p, h] -> point p + h
        assert (self.dest >= 0).all()
        # the link that ARRIVES at q along h leaves from q - h: its id is (q - h) * d + h
        self.src = self.dest[:, opp] * self.d + np.arange(self.d)[None, :]

    def set_delays(self, delay):
        self.delay = delay.astype(int)                                 # [p, h], the same both ways
        assert (self.delay == self.delay[self.dest, self.opp[None, :]]).all()
        flat = self.delay.ravel()
        self.start = np.concatenate([[0], np.cumsum(flat)[:-1]])
        self.flat = flat
        self.cells = np.zeros(flat.sum(), complex)

    def step(self, t, alpha, beta):
        idx = self.start + (t % self.flat)
        arriving = self.cells[idx][self.src]                           # [q, h]
        leaving = alpha[:, None] * arriving.sum(axis=1, keepdims=True) - beta[:, None] * arriving[:, self.opp]
        self.cells[idx] = leaving.ravel()


def main():
    start = time.time()
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: numbers on the links, one rule at every point")
    say()

    fam = {k: steps(k) for k in ("face", "body", "box")}
    L = {"face": np.sqrt(2), "body": np.sqrt(3), "box": np.sqrt(6)}

    # ---- N1
    worst = 0.0
    for kind, (H, opp) in fam.items():
        for th in (0.0, 0.2, 0.4, 0.8, np.pi / 2):
            S = node(len(H), opp, th)
            worst = max(worst, np.abs(S @ S.conj().T - np.eye(len(H))).max())
    say("N1. Lossless at a point: largest departure of S S+ from the identity %.1e (d = 12, 8, 24; five back-turns)" % worst)
    ok1 = worst < 1e-13
    say("N1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- N2
    say("N2. The one-tick step taken apart at a given wave number")
    ok2 = True
    for kind, (H, opp) in fam.items():
        d = len(H)
        worst_rel, counts = 0.0, set()
        for th in (0.0, 0.3, 0.8):
            for _ in range(5):
                k = rng.uniform(-1.2, 1.2, 3)
                ev = np.linalg.eigvals(bloch(H, opp, th, k))
                e = np.exp(1j * th)
                n_plus = int((abs(ev - e) < 1e-7).sum())
                n_minus = int((abs(ev + e) < 1e-7).sum())
                rest = [v for v in ev if min(abs(v - e), abs(v + e)) >= 1e-7]
                counts.add((n_plus, n_minus, len(rest)))
                C = np.cos(H @ k).mean()
                for v in rest:
                    worst_rel = max(worst_rel, abs(np.cos(np.angle(v)) - np.cos(th) * C), abs(abs(v) - 1))
        say("    %s (d = %d): still patterns at exp(i theta), at -exp(i theta), traveling: %s; cos(w) against cos(theta) C(k): %.1e"
            % (kind, d, sorted(counts), worst_rel))
        ok2 &= counts == {(d // 2 - 1, d // 2 - 1, 2)} and worst_rel < 1e-11
    say("N2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- N3
    say("N3. The wave's speed by direction (theta 0)")
    dirs = [np.array(v, float) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 1, 0))]
    r = rng.normal(size=(200, 3))
    dirs += list(r)
    dirs = [v / np.linalg.norm(v) for v in dirs]
    hand = {"face": 0.09, "body": 0.35, "box": 0.26}
    ok3 = True
    for kind, (H, opp) in fam.items():
        v_small = np.array([travelling_w(H, opp, 0.0, 0.01 * u)[0][-1] / 0.01 for u in dirs])
        v_mid = np.array([travelling_w(H, opp, 0.0, 0.25 * u)[0][-1] / 0.25 for u in dirs])
        want = L[kind] / np.sqrt(3)
        spread = 100 * (v_mid.max() - v_mid.min()) / v_mid.mean()
        ax_diag = 100 * abs(v_mid[0] - v_mid[3]) / v_mid.mean()
        say("    %s: long waves %.5f to %.5f a tick (L/sqrt 3 = %.5f); over the link's length %.5f;"
            % (kind, v_small.min(), v_small.max(), want, v_small.mean() / L[kind]))
        say("        at wave number 0.25: %.5f to %.5f, spread %.3f %%; axis against long diagonal %.3f %% (by hand %.2f %%)"
            % (v_mid.min(), v_mid.max(), spread, ax_diag, hand[kind]))
        ok3 &= abs(v_small / want - 1).max() < 1e-4 and spread < 1.0 and abs(ax_diag / hand[kind] - 1) < 0.2
    say("N3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- N4
    say("N4. The mover")
    ok4 = True
    for kind, (H, opp) in fam.items():
        w0 = travelling_w(H, opp, 0.4, np.zeros(3) + 1e-12)[0][-1]
        u = dirs[7]
        w = travelling_w(H, opp, 0.4, 0.02 * u)[0][-1]
        added, want = w - 0.4, 0.02 ** 2 * L[kind] ** 2 / (6 * np.tan(0.4))
        worst_l = 0.0
        for kk in (0.02, 0.05, 0.1):
            wl = travelling_w(H, opp, 0.05, kk * u)[0][-1]
            worst_l = max(worst_l, abs(wl ** 2 / (0.05 ** 2 + kk ** 2 * L[kind] ** 2 / 3) - 1))
        say("    %s: beat at rest %.10f (theta 0.4); added by a wave number of 0.02: %.6e (by hand %.6e);"
            " w^2 against theta^2 + k^2 L^2 / 3 at theta 0.05: within %.2f %%"
            % (kind, w0, added, want, 100 * worst_l))
        ok4 &= abs(w0 - 0.4) < 1e-9 and abs(added / want - 1) < 1e-3 and worst_l < 0.005
    say("N4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- N5
    say("N5. The rule run in place on the face web, 12^3 block wrapped round")
    H, opp = fam["face"]
    web = Web(12, H, opp)
    d, P = web.d, web.P
    say("    points %d, links at a point %d" % (P, d))
    # a
    n, th = 3, 0.3
    k = 2 * np.pi * np.array([1, 2, 0]) / 12
    U = bloch(H, opp, th, k)
    ev, vec = np.linalg.eig(U)
    w = np.arccos(np.cos(th) * np.cos(H @ k).mean())
    j = int(np.argmin(abs(ev - np.exp(-1j * w))))
    a = vec[:, j]
    b = node(d, opp, th) @ a                                            # leaving numbers of the pattern
    web.set_delays(np.full((P, d), n))
    phase = np.exp(1j * web.pts @ k)
    cells0 = np.zeros_like(web.cells)
    for s in range(n):
        cells0[web.start + s] = (phase[:, None] * b[None, :]).ravel() * np.exp(-1j * w * (s - n) / n)
    web.cells = cells0.copy()
    alpha, beta = np.full(P, np.cos(th) * 2 / d), np.full(P, np.exp(1j * th))
    T = 60 * n
    for t in range(T):
        web.step(t, alpha, beta)
    err_a = np.abs(web.cells - cells0 * np.exp(-1j * w * 60)).max() / np.abs(cells0).max()
    say("    a. traveling pattern, links of 3 sub-ticks, 60 link-crossings: largest departure %.1e (w = %.6f)" % (err_a, w))

    # b, c
    def uneven(seed):
        r2 = np.random.default_rng(seed)
        delay = np.zeros((P, d), int)
        for p in range(P):
            for h in range(d):
                q = web.dest[p, h]
                if delay[p, h] == 0:
                    delay[p, h] = delay[q, opp[h]] = r2.integers(1, 6)
        web.set_delays(delay)
        web.cells = r2.normal(size=web.cells.size) + 1j * r2.normal(size=web.cells.size)
        web.cells /= np.linalg.norm(web.cells)
        ths = r2.uniform(0, 1, P)
        al, be = np.cos(ths) * 2 / d, np.exp(1j * ths)
        worst_n = 0.0
        for t in range(2000):
            web.step(t, al, be)
            if t % 100 == 99:
                worst_n = max(worst_n, abs(np.linalg.norm(web.cells) ** 2 - 1))
        return worst_n, web.cells.copy(), delay

    wn, c1, delay = uneven(7)
    _, c2, _ = uneven(7)
    say("    b. links of 1 to 5 sub-ticks at random (%d numbers in transit), back-turn at random: total kept to %.1e over 2,000 sub-ticks"
        % (c1.size, wn))
    say("    c. same seed again: largest difference %.1e" % np.abs(c1 - c2).max())
    ok5 = err_a < 1e-11 and wn < 1e-11 and np.abs(c1 - c2).max() == 0
    say("N5 %s" % ("HELD" if ok5 else "FAILED"))
    say()
    say("seconds: %.1f" % (time.time() - start))

    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


if __name__ == "__main__":
    main()
