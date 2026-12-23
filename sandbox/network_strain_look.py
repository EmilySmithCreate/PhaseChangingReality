"""A look, 23 December 2026: does the web's moving-in show to a wave in the structure? (network_of_links_look.py)

Hers, the same day: a link near a mass is longer for "both" reasons: the web has moved in to fill a gap, and
dark photons* stand on it. The first makes the links along the way out longer and those running round shorter
(which_links_longer_look.py). The second makes every link slower alike. This look asks what each does to the
wave's speed BY DIRECTION at a place, because light's speed at a place is measured to be the same in every
direction, very finely (general knowledge, to verify).

What is computed. The structure with theta = 0 on an even web that has been stretched: every point moved from
x to x + E x (E a small table of stretches), every link's crossing time equal to its new plain length (time by
length), wave numbers and speeds in real lengths. No run in place: for links whose times differ by direction
the traveling waves obey (ours, by hand, from the pair of equations for a step and its opposite)
        sum over the steps h of  ( cos(k.h) - cos(w n_h) ) / sin(w n_h)  =  0,
n_h the crossing time of step h. For long waves this gives
        w^2  =  [ sum of (k.h)^2 / n_h ]  /  [ sum of n_h ].
Y1 checks the first against the rule itself, written out as one table for whole-number times.

By hand before the run (ours), a stretch e along one cube edge with the other two shrinking by e/2 (the shape
the moving-in has, along the way out): the wave's real speed along the stretch changes by +0.875 e on the face
and box webs and +1.0 e on the body web; across it by -0.4375 e (face, box) and -0.5 e (body). A stretch alike
in every direction changes nothing. The reason is plain: the steps are diagonals, and stretching a diagonal
step's forward part by e lengthens the step itself by less (e/4 on the face web), so the zigzag gets straighter.

EXPECTATIONS (written before computing):
  Y1. The relation for unequal times against the rule: for the face web with whole-number times by direction
      (2, 3 or 4 sub-ticks, the same for a step and its opposite), the rule's one-sub-tick table at five
      random wave numbers has, among its beats, the roots of the relation, to 1e-9.
  Y2. The long-wave formula against the relation: at |k| = 0.01, 50 random directions, stretched webs: 1e-4.
  Y3. An even web, and a web stretched alike in every direction by 1 %: the real speed is 0.57735 of the
      link-crossing speed in every direction (spread under 1e-5), for face, body and box.
  Y4. The moving-in's stretch, e = 0.01 along x: real speed along x up by 0.875 e (face, box) and 1.0 e
      (body); along y down by 0.4375 e and 0.5 e; each within 3 % of itself. So the speed differs by direction
      by about 1.3 e (face, box) and 1.5 e (body).
  Y5. What would hide it (face web, arithmetic): for the speed to stay the same in every direction under the
      stretch of Y4, the crossing times of the two kinds of link would have to differ by 6 e, where their
      lengths differ by 0.75 e: eight times as much as time by length gives. Checked by putting those times in
      and finding the spread by direction under a twentieth of Y4's (what is left is of the second order in e).

What this cannot show. An even stretch only (the same everywhere); long waves only; nothing about a mover.

OUTCOME (one run, under a second; out/network_strain_look_2026-12-23.txt). All five held.
  Y1: the relation's root is among the rule's beats to 1.2e-15. Y2: within 8.1e-6. Y3: 0.57735 in every
  direction, even and stretched alike. Y4: along the stretch +0.8715 e (face), +0.9975 e (body), +0.8722 e
  (box); across -0.4388 e, -0.5025 e, -0.4396 e; by direction the speed differs by 1.310 e, 1.500 e, 1.312 e.
  Y5: lengths differ by 0.7528 e; with times differing by 6 e the spread falls to 0.0423 e. (The allowance
  in Y5 was changed from a hundredth to a twentieth before the first run, on seeing that what is left is of
  the second order; at a hundredth it would have failed.)
"""
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_strain_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def relation(w, kh, n, pairs):
    return sum((np.cos(kh[i]) - np.cos(w * n[i])) / np.sin(w * n[i]) for i in pairs)


def lowest_root(kh, n, pairs):
    """The traveling wave's beat: the lowest root of the relation, bracketed round the long-wave formula."""
    w0 = np.sqrt(sum(kh[i] ** 2 / n[i] for i in pairs) / sum(n[i] for i in pairs))
    return brentq(relation, 0.5 * w0, 1.5 * w0, args=(kh, n, pairs), xtol=1e-15, rtol=1e-14), w0


def sub_tick_table(H, opp, n, k):
    """The rule for whole-number times by direction, at wave number k, as one table: a number on step h sits in
    one of n_h places; each sub-tick it moves one place on; from the last place it arrives at the next point."""
    d = len(H)
    start = np.concatenate([[0], np.cumsum(n)[:-1]]).astype(int)
    size = int(n.sum())
    S = (2.0 / d) * np.ones((d, d))
    S[np.arange(d), opp] -= 1
    T = np.zeros((size, size), complex)
    for h in range(d):
        for s in range(n[h] - 1):
            T[start[h] + s + 1, start[h] + s] = 1
    last = start + n - 1
    for h2 in range(d):
        for h in range(d):
            # arriving along h (picking up the step's turn of the wave), leaving along h2 into its first place
            T[start[h2], last[h]] += S[h2, h] * np.exp(-1j * H[h] @ k)
    return T


def main():
    t_start = time.time()
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: does the web's moving-in show to a wave in the structure?")
    say()
    fam = {k: steps(k) for k in ("face", "body", "box")}

    def pairs_of(opp):
        return [h for h in range(len(opp)) if h < opp[h]]

    # ---- Y1
    H, opp = fam["face"]
    pr = pairs_of(opp)
    n = np.zeros(len(H), int)
    for i in pr:
        n[i] = n[opp[i]] = rng.integers(2, 5)
    worst = 0.0
    for _ in range(5):
        k = rng.uniform(-0.3, 0.3, 3)
        ev = np.linalg.eigvals(sub_tick_table(H, opp, n, k))
        ws = -np.angle(ev[abs(abs(ev) - 1) < 1e-9])
        w, _ = lowest_root(H @ k, n.astype(float), pr)
        worst = max(worst, np.abs(ws - w).min())
    say("Y1. The relation for unequal times against the rule (face web, times %s by pair of steps):" % [int(n[i]) for i in pr])
    say("    the relation's root is among the rule's beats to %.1e" % worst)
    ok1 = worst < 1e-9
    say("Y1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    def speeds(H, opp, E, dirs, kmag, times=None):
        """Real speed by real direction on the web stretched by E, time by length unless times are given."""
        pr = pairs_of(opp)
        Hr = H @ (np.eye(3) + E).T
        nn = np.linalg.norm(Hr, axis=1) if times is None else times
        L0 = np.linalg.norm(H[0])
        out, formula = [], []
        for u in dirs:
            w, w0 = lowest_root(Hr @ (kmag * u), nn, pr)
            out.append(w / kmag)
            formula.append(w0 / kmag)
        return np.array(out), np.array(formula)

    r = rng.normal(size=(50, 3))
    rand_dirs = [v / np.linalg.norm(v) for v in r]
    ex, ey = np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
    e = 0.01
    E_in = np.diag([e, -e / 2, -e / 2])

    # ---- Y2
    worst2 = 0.0
    for kind, (H, opp) in fam.items():
        v, f = speeds(H, opp, E_in, rand_dirs, 0.01)
        worst2 = max(worst2, np.abs(v / f - 1).max())
    say("Y2. The long-wave formula against the relation, stretched webs, |k| = 0.01: within %.1e" % worst2)
    ok2 = worst2 < 1e-4
    say("Y2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- Y3
    say("Y3. An even web, and one stretched alike in every direction by 1 %: real speed by direction")
    ok3 = True
    for kind, (H, opp) in fam.items():
        for name, E in (("even", np.zeros((3, 3))), ("alike 1 %", 0.01 * np.eye(3))):
            v, _ = speeds(H, opp, E, rand_dirs + [ex, ey], 0.01)
            say("    %s, %s: %.6f to %.6f of the link-crossing speed" % (kind, name, v.min(), v.max()))
            ok3 &= abs(v.mean() - 1 / np.sqrt(3)) < 1e-5 and (v.max() - v.min()) < 1e-5
    say("Y3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- Y4
    say("Y4. The moving-in's stretch: %.2f along x, the other two shrinking by half that; time by length" % e)
    hand = {"face": (0.875, -0.4375), "body": (1.0, -0.5), "box": (0.875, -0.4375)}
    ok4 = True
    spread_face = None
    for kind, (H, opp) in fam.items():
        v, _ = speeds(H, opp, E_in, [ex, ey] + rand_dirs, 0.01)
        v0 = 1 / np.sqrt(3)
        cx, cy = (v[0] / v0 - 1) / e, (v[1] / v0 - 1) / e
        spread = (v.max() - v.min()) / v0 / e
        if kind == "face":
            spread_face = spread
        say("    %s: along the stretch %+.4f e (by hand %+.4f); across %+.4f e (by hand %+.4f); by direction the speed differs by %.3f e"
            % (kind, cx, hand[kind][0], cy, hand[kind][1], spread))
        ok4 &= abs(cx / hand[kind][0] - 1) < 0.03 and abs(cy / hand[kind][1] - 1) < 0.03
    say("Y4 %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- Y5
    H, opp = fam["face"]
    Hr = H @ (np.eye(3) + E_in).T
    lens = np.linalg.norm(Hr, axis=1)
    L0 = np.sqrt(2)
    in_yz = (H[:, 0] == 0)
    len_diff = (lens[~in_yz].mean() - lens[in_yz].mean()) / L0
    # times that would hide it: the links with a part along x slower by nu1, those in the plane across by nu2,
    # nu1 - nu2 = 6 e, and the sum of the times kept (8 nu1 + 4 nu2 = 0)
    nu1, nu2 = 2 * e, -4 * e
    times = L0 * np.where(in_yz, 1 + nu2, 1 + nu1)
    v, _ = speeds(H, opp, E_in, [ex, ey] + rand_dirs, 0.01, times=times)
    spread_hidden = (v.max() - v.min()) * np.sqrt(3) / e
    say("Y5. What would hide it (face web): the two kinds of link differ in length by %.4f e; with times differing by %.1f e"
        % (len_diff / e, (nu1 - nu2) / e))
    say("    the speed differs by direction by %.4f e (with time by length: %.3f e)" % (spread_hidden, spread_face))
    ok5 = abs(len_diff / e - 0.75) < 0.02 and spread_hidden < 0.05 * spread_face
    say("Y5 %s" % ("HELD" if ok5 else "FAILED"))
    say()
    say("seconds: %.1f" % (time.time() - t_start))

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
