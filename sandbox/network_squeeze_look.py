"""Sandbox look, 23 December 2026 (branch numbers-on-the-links): a SQUEEZE across each link, as a try at a rule
for gravity's wave of the measured kind. Ours; no registration; one line in sandbox/LOG.md. It can kill, not crown.

Why. The arrow rule of network_hand_look.py (run 2) gives light two crosswise waves at half a link a tick in
every direction. Gravity's wave is measured to be of another kind: it stretches space one way across its
travel and squeezes it the other way, in two forms set an eighth of a turn apart ("plus" and "cross")
(general knowledge, to verify). And it is measured to go at light's speed. The brief (section 3, item 1 d)
names the open piece: a rule for gravity's wave with the arrows' speed and that kind. This is the first try,
built exactly as the arrow rule was, with a squeeze where the arrow was.

The rule. Each link carries, for each direction of travel, TWO numbers: the amounts of the two squeezes
across the link (stretch along one arrow across the link and squeeze along the other; and the same turned by
an eighth of a turn about the link). At a point two things are gathered from what arrives:
  the squeeze H = the sum of the arriving squeezes (a stretch-and-squeeze of space at the point: 5 numbers),
  the turned squeeze B = the sum of the arriving squeezes each turned an eighth of a turn about its own link.
The point sends out on each link the part of H and of B that lies across that link, and takes off what
arrived, going straight on: S = 2 (P_H + P_B) - 1, with P_H and P_B the projections onto the patterns that
H and B can make. (For the arrows the two projections were (3/2d) K^T K; here the cube's symmetry does not
make them that simple, so they are made with the inverse on the 5 numbers.)

EXPECTATIONS, written before the first run.
  S1 (algebra; expect HELD): on the face, body and box steps the rule is lossless (S^T S = 1 to 1e-12), the
     two projections do not overlap (P_H P_B = 0 to 1e-12), and "straight back" keeps H and turns B over.
  S2 (the one that matters; my guess is that it FAILS as a carrier): the stretch-and-squeeze long waves do
     NOT go at one speed in every direction. Reason: for the arrows only sums of TWO step directions entered,
     and those are the same in every direction on all these step sets; for squeezes sums of four and six step
     directions enter, and those are not. Line: if the fastest waves' speed differs between the directions
     tried by more than 1 % on a set, the rule fails for gravity's wave on that set. If it is within 0.1 % on a
     set, my guess was wrong and that set is a candidate.
  S3 (symmetry; expect HELD): along a body diagonal of the cube the two squeeze forms go at one speed (a
     third-of-a-turn symmetry joins them); along a cube edge they need not (a quarter turn takes "plus" to
     minus itself and "cross" to minus itself, and joins nothing).
  S4 (my guess): besides the stretch-and-squeeze waves there are slower traveling waves of another kind
     (one arrow along the travel, one across), which the measured wave does not have. In the smooth form of
     these equations they go at half the speed (general knowledge, to verify).
  No number is guessed for the speed. If one speed came out it would be compared with the arrows' half a link
  a tick.

RUN 2 (mode "run2"), expectation written after run 1 and before run 2. Run 1 showed the two squeeze forms at
  one speed in EVERY direction tried, not only along the body diagonal. My guess at why, and the same for the
  arrows (the second auditor found the arrows' two crosswise waves at one beat to 6e-15 in 40 directions):
  T1: turning every link's squeeze an eighth of a turn about its own link (every arrow a quarter turn) changes
     H into B and B into minus H and leaves the rule as it was: R S = S R to 1e-12 on the face, body and box
     steps, for the squeeze rule and for the arrows' light rule, with R R = -1. If so, every beat comes twice,
     at every wave number and in every direction, by the rule's own make. If R S differs from S R, my reason
     is wrong and the equal beats are not explained.

OUTCOME, run 1 (under a second; out/network_squeeze_look_2026-12-23.txt). First look, unaudited.
  S1 HELD on all three sets (lossless to 3e-15; no overlap; straight back keeps H and turns B over).
  S2: the rule FAILS as a carrier of gravity's wave on every set, as guessed. The stretch-and-squeeze long
     waves go at 0.632 to 0.690 of a link a tick on the face steps and on the box steps (spread 8.6 % over the
     eight directions tried) and at 0.577 to 0.729 on the body steps (22 %). Slowest along a cube edge,
     fastest along a body diagonal. The same figures at wave numbers 0.02 and 0.005, so it is the long-wave
     speed itself that depends on direction. None of these is the arrows' half a link a tick.
  S3 HELD, and more than I wrote: the two forms go at one speed along the body diagonal (0.689898 twice on
     face) and ALSO along the cube edge (0.632455 twice) and in every other direction tried. See run 2.
  S4 HELD: two slower traveling waves of the other kind (one arrow along the travel, one across) in every
     direction, at 0.29 to 0.40 of a link a tick on face and box and 0.23 to 0.50 on body: 0.42 to 0.87 of
     the fast ones, not the half of the smooth form, and also depending on direction. Two patterns stand still.
  So a squeeze across each link, gathered and sent on as the arrows were, does not carry gravity's wave on
  any one of her three kinds of diagonal. What it keeps: lossless, and the two forms together.
  Nearest published, from memory (general knowledge, to verify): the same trouble, sums of four step
  directions that are not the same in every direction on one cube-symmetric set of steps, is why the lattice
  gases of the 1980s could not use one such set in three dimensions and used several sets of steps with
  weights (Frisch, Hasslacher and Pomeau 1986; d'Humieres, Lallemand and Frisch 1986). Not read.
  Not tried: her three kinds of diagonal together with weights; any other way of gathering.

OUTCOME, run 2 (under a second; out/network_squeeze_look_2026-12-23_run2.txt). Unaudited.
  T1 HELD on all three sets, for both rules (R S - S R under 3e-15; R R = -1 exactly). The turn R also does
  not touch the hop from point to point (both numbers on a link hop together), so every beat of either rule
  comes twice, at every wave number, in every direction. For the arrows this is why a turning wave keeps its
  hand: the right-turning and the left-turning waves are the two kinds R sorts the arrows into, and the light
  rule never mixes them. The run also shows R F = -F R: "straight back" swaps the two kinds as counted along
  the link (ours, by reading the output: the arrow keeps turning the same way in space while its travel is
  reversed). So the arrows' MOVER rule, which sends a share straight back, does mix them; what that means for
  the mover's hands has not been run.

RUN 3 (mode "run3"), for her words of the evening of 23 December (in the notebook first): "could the projection
  of the face diagonals run in the body and average to the same speed per 12 blocks, where gravity moves
  4 steps x 3 and light 3 steps by 4?" MY READING, not checked with her: gravity's wave on the face diagonals
  takes 4 steps while light on the box diagonals takes 3, each face step taking 3 parts of time and each box
  step 4, so both use 12 parts; and the squeeze's uneven speed is to be taken on average over directions.
  EXPECTATIONS, written before the run:
  A1 (certain): no pair of whole numbers makes the two speeds equal in every direction, because the squeeze's
     speed depends on direction and the arrows' does not.
  A2 (arithmetic on run 1's figures): with 3 parts for a face step and 4 for a box step, light's speed
     (1.2247 / 4 = 0.3062 of a cube edge a part) lies INSIDE the squeeze's range (0.894 / 3 to 0.976 / 3 =
     0.298 to 0.325). So her two numbers do land in the range. With plain numbers for gravity instead
     (0.8165 / 3 = 0.2722) they do not: light is 12.5 % faster.
  A3 (my guess): the squeeze's speed averaged over all directions is NOT equal to the 0.9186 of a cube edge a
     step that 3 and 4 would need, to better than 1 %. If it is within 0.1 % that is a close number and not a
     result (rule 13), and the count of other small whole-number pairs that also land in the range is printed
     beside it.
  A4 (worked by hand before the run; the run checks my arithmetic): the sum over a set of steps of
     x^4 - 3 x^2 y^2, which is zero exactly when sums of FOUR step directions are the same in every direction,
     is -4 on the 12 face steps, -16 on the 8 body steps, -72 on the 24 box steps, and +2 on the 6 cube edges.
     All three kinds of diagonal have the same sign. So no mix of her three kinds of diagonal with positive
     weights makes it zero; the cube edges (or steps near them) are what would. The 12 face steps with the 6
     cube edges counted twice give 0: that set is the shadow in three directions of the 24 steps of a lattice
     in four (the lattice of the D4 paper read on 22 December).

OUTCOME, run 3 (a few seconds; out/network_squeeze_look_2026-12-23_run3.txt). Unaudited.
  A1 stands (run 1). A2 HELD: with 3 parts a face step and 4 a box step, light's speed is inside the squeeze's
  range. Over 4000 directions the squeeze goes 0.8944 to 0.9756 cube edges a face step (mean 0.9469); 3 and 4
  need 0.9186. In 14 % of directions gravity's wave would be the slower, in 86 % the faster: from 2.6 % under
  light to 6.2 % over. And 3 and 4 is the ONLY pair of whole numbers up to 6 without a common factor that puts
  light inside the range at all. With plain numbers for gravity, 3 and 4 leaves light 12.5 % faster.
  A3 HELD: the mean over directions is 1.031 of what 3 and 4 need (1.030 by travel time), 3 % off, not equal.
  Under time by length there is no overlap at all (squeeze 0.63 to 0.69 of a link a tick, light 0.50).
  A4 HELD: -4, -16, -72 for the face, body and box steps, +2 for the cube edges, 0 for the 12 face steps with
  each cube edge twice. So her three kinds of diagonal, mixed with any positive weights, cannot make sums of
  four step directions even; steps along or near the cube edges are what would. NOT shown: that an even sum of
  four is enough to make the squeeze rule's speed even (sums of six may enter too); no rule on a mixed set of
  steps has been built or run.
  A reading of mine is in this run (which steps take 3 and which 4, and what "average" means); she has been
  asked.
  CREDIT, found on reading our own note again after the run: A4's numbers are in print already. They are
  Table 1 of the second D4 preprint read on 23 December (Kulkarni, "The static limit of D4 is not the FCC
  Laplacian"; docs/reading/notes/kulkarni_d4_2026-12-23.md: in-slice bonds 8 and 4, the projected cross-slice
  bonds 4 and 0, together 12 and 4). And that note's corrections record another way to balance, from a fresh
  session's small run: like-colored straight steps of two cube edges at weight 1/8.

RUN 4 (mode "run4"), expectation written before the run. The straight step of two cube edges, (2,0,0), joins
  like-colored points (it is the long edge of her 1 x 1 x 2 box) and is not a cube-edge link. Its sum of
  x^4 - 3 x^2 y^2 is +32 a set, so the 12 face steps with these 6 at a weight of 1/8 give 0. Here the squeeze
  rule is built on the 18 steps together, the six long steps entering what is gathered with a weight w, one
  tick a step whatever its length (her listed "the diagonal's length does not matter"; time by length cannot
  be done in a one-tick table).
  W1 (my guess): the spread of the stretch-and-squeeze speed over directions falls from 8.6 % at w = 0 to a
     least value at some w and does NOT reach zero, because sums of six step directions enter as well: I
     guess the least spread is between 0.1 % and 3 %. If it is under 0.1 % at some w, I am wrong, and the set
     is a candidate for a one-speed rule of the measured kind (to be asked of her before anything is built
     on it). The w of the least spread is printed, not guessed.

OUTCOME, run 4 (about a minute; out/network_squeeze_look_2026-12-23_run4.txt). Unaudited.
  W1 FAILED, the good way: MY GUESS WAS WRONG. The spread falls from 8.6 % at w = 0 to 0.04 % at w = 0.575 on
  the grid (and rises again to 9.9 % at w = 1). Lossless at every w; two stretch-and-squeeze waves and two
  slower ones in every direction at every w.

RUN 5 (mode "run5"): a scratch probe made after run 4 (kept only as this run) searched for the weight of least
  spread over 304 directions and found 0.576616, with a spread of 8e-8 of the speed. Expectation for run 5,
  written after that probe, so run 5 is the probe given a home and NOT a fresh test: least spread under 1e-5 of
  the speed at a weight between 0.5765 and 0.5768, on a new set of 400 directions; the same weight at wave
  numbers 0.005 and 0.02; and the slower waves at half the fast speed to 1e-4.

OUTCOME, run 5 (a few minutes; out/network_squeeze_look_2026-12-23_run5.txt). Unaudited. HELD as the probe
  gave it: at w = 0.576616 the stretch-and-squeeze long waves go at 0.998566 of a cube edge a tick in all 400
  directions (spread 8e-8 of the speed at wave number 0.005, 4e-6 at 0.02), and the slower waves go at exactly
  half that (0.50000) in all 400. At w = 1 over root 3 (0.57735) the spread is 2e-4, so the weight is not that
  round number; I do not know what number it is.
  What this is and is not. It is ONE weight tuned to make ONE thing even (a knob not fixed in advance, rule 3),
  on a set of steps chosen after her three kinds of diagonal were shown unable to do it; long waves only; one
  tick a step whatever its length; nothing run in place; no source; the speed is not the arrows' light's on
  any of her diagonals. It is a candidate set of steps for a one-speed rule of the measured kind, no more.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from network_of_links_look import steps  # noqa: E402
from network_hand_look import frames  # noqa: E402

OUT = Path(__file__).resolve().parent / "out" / "network_squeeze_look_2026-12-23.txt"
LINES = []


def say(s=""):
    print(s)
    LINES.append(s)


def build(H, opp, wts=None):
    d = len(H)
    fr = frames(H)
    wts = np.ones(d) if wts is None else np.asarray(wts, dtype=float)
    KH = np.zeros((9, 2 * d))
    KB = np.zeros((9, 2 * d))
    T = []
    for i, h in enumerate(H.astype(float)):
        n = h / np.linalg.norm(h)
        e1, e2 = fr[i]
        plus = (np.outer(e1, e1) - np.outer(e2, e2)) / np.sqrt(2)
        cross = (np.outer(e1, e2) + np.outer(e2, e1)) / np.sqrt(2)
        nx = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
        T.append((plus, cross))
        for a, t in enumerate((plus, cross)):
            KH[:, 2 * i + a] = wts[i] * t.ravel()
            tt = nx @ t
            KB[:, 2 * i + a] = wts[i] * (0.5 * (tt + tt.T)).ravel()
    F = np.zeros((2 * d, 2 * d))
    for i in range(d):
        for a in range(2):
            for b in range(2):
                F[2 * opp[i] + b, 2 * i + a] = (T[opp[i]][b] * T[i][a]).sum()
    PH = KH.T @ np.linalg.pinv(KH @ KH.T, rcond=1e-10) @ KH
    PB = KB.T @ np.linalg.pinv(KB @ KB.T, rcond=1e-10) @ KB
    S = 2 * (PH + PB) - np.eye(2 * d)
    return S, PH, PB, KH, KB, F


def kinds(Hten, khat):
    """Shares of a gathered squeeze: across-across (the measured kind), along-across, along-along."""
    tot = (np.abs(Hten) ** 2).sum()
    if tot < 1e-24:
        return (float("nan"),) * 3
    Pi = np.eye(3) - np.outer(khat, khat)
    tt = Pi @ Hten @ Pi
    tt = tt - 0.5 * Pi * np.trace(tt)
    v = Pi @ Hten @ khat
    s2 = (np.abs(tt) ** 2).sum() / tot
    s1 = 2 * (np.abs(v) ** 2).sum() / tot
    return s2, s1, 1 - s2 - s1


def long_waves(H, S, KH, khat, kmag):
    d = len(H)
    k = kmag * khat
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    ev, vec = np.linalg.eig(ph[:, None] * S)
    L = np.linalg.norm(H[0])
    out = []
    for j in range(2 * d):
        w = -np.angle(ev[j])
        if 1e-7 < w < 3 * kmag * L:
            out.append((w / (kmag * L),) + kinds((KH @ vec[:, j]).reshape(3, 3), khat))
    out.sort()
    still = int((np.abs(ev - 1) < 1e-9).sum())
    return out, still


def main():
    if OUT.exists():
        raise SystemExit(f"refusing to overwrite {OUT}")
    rng = np.random.default_rng(20261223)
    dirs = [("cube edge (0,0,1)", np.array([0, 0, 1.0])),
            ("face diagonal (1,1,0)", np.array([1, 1, 0.0])),
            ("body diagonal (1,1,1)", np.array([1, 1, 1.0])),
            ("box diagonal (1,1,2)", np.array([1, 1, 2.0]))]
    for i in range(4):
        dirs.append((f"random {i + 1}", rng.normal(size=3)))
    dirs = [(nm, v / np.linalg.norm(v)) for nm, v in dirs]
    say("A squeeze across each link: S = 2 (P_H + P_B) - 1. Speeds are in LINKS a tick (the arrows' light: 0.5).")
    verdict = {}
    for kind in ("face", "body", "box"):
        H, opp = steps(kind)
        d = len(H)
        S, PH, PB, KH, KB, F = build(H, opp)
        say()
        say(f"=== {kind} steps: {d} directions, {2 * d} numbers at a point ===")
        rH = np.linalg.matrix_rank(KH, tol=1e-9)
        rB = np.linalg.matrix_rank(KB, tol=1e-9)
        say(f"numbers gathered: H {rH} of 5, B {rB} of 5")
        e_loss = np.abs(S.T @ S - np.eye(2 * d)).max()
        e_over = np.abs(PH @ PB).max()
        e_fh = np.abs(F @ PH - PH).max()
        e_fb = np.abs(F @ PB + PB).max()
        ok1 = max(e_loss, e_over, e_fh, e_fb) < 1e-12
        say(f"S1: lossless {e_loss:.1e}; overlap of the two projections {e_over:.1e}; "
            f"straight back keeps H {e_fh:.1e}, turns B over {e_fb:.1e}: {'HELD' if ok1 else 'FAILED'}")
        fastest = []
        for kmag in (0.02, 0.005):
            say(f"-- wave number {kmag} (in 1 over a cube edge) --")
            for nm, kh in dirs:
                out, still = long_waves(H, S, KH, kh, kmag)
                txt = "; ".join(f"{sp:.5f} [{a:.2f} {b:.2f} {c:.2f}]" for sp, a, b, c in out)
                say(f"  {nm:24s} still {still:2d}; traveling: {txt}")
                if kmag == 0.005:
                    sq = [sp for sp, a, b, c in out if a > 0.5]
                    fastest.append((nm, sq))
        say("  (each traveling wave: speed [share across-across, along-across, along-along])")
        allsp = [sp for nm, sq in fastest for sp in sq]
        if allsp:
            spread = (max(allsp) - min(allsp)) / np.mean(allsp)
            say(f"S2: stretch-and-squeeze waves (across-across share over half) at wave number 0.005: "
                f"speeds {min(allsp):.5f} to {max(allsp):.5f} links a tick, spread {100 * spread:.2f} %")
            if spread > 0.01:
                say("    more than 1 %: the rule FAILS as a carrier of gravity's wave on this set (as guessed)")
                verdict[kind] = "fails"
            elif spread < 0.001:
                say("    within 0.1 %: my guess was WRONG; one speed on this set")
                verdict[kind] = "one speed"
            else:
                say("    between 0.1 % and 1 %: not decided by the line as written")
                verdict[kind] = "undecided"
        else:
            say("S2: no stretch-and-squeeze traveling wave found")
            verdict[kind] = "none"
        for want in ("body diagonal (1,1,1)", "cube edge (0,0,1)"):
            sq = [s for nm, s in fastest if nm == want][0]
            if len(sq) >= 2:
                say(f"S3: along the {want}: the stretch-and-squeeze speeds are "
                    + ", ".join(f"{s:.6f}" for s in sq))
            else:
                say(f"S3: along the {want}: {len(sq)} stretch-and-squeeze wave(s) found")
    say()
    say("Summary of S2 by set: " + ", ".join(f"{k}: {v}" for k, v in verdict.items()))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


def run2():
    out = OUT.with_name("network_squeeze_look_2026-12-23_run2.txt")
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    from network_hand_look import build as build_arrows
    say("Run 2. T1: does turning every link's squeeze an eighth of a turn about its link (every arrow a quarter")
    say("turn) leave the rule as it was?  R S - S R, and R R + 1, largest entry:")
    ok = True
    for kind in ("face", "body", "box"):
        H, opp = steps(kind)
        d = len(H)
        R = np.kron(np.eye(d), np.array([[0.0, -1.0], [1.0, 0.0]]))
        S, PH, PB, KH, KB, F = build(H, opp)
        SA = build_arrows(H, opp, 0.0, True, through=True)[0].real
        e_sq = np.abs(R @ S - S @ R).max()
        e_ar = np.abs(R @ SA - SA @ R).max()
        e_hb = np.abs(R @ PH @ R.T - PB).max()
        e_rr = np.abs(R @ R + np.eye(2 * d)).max()
        e_f = np.abs(R @ F + F @ R).max()
        say(f"  {kind:5s} squeeze rule {e_sq:.1e}; arrows' light rule {e_ar:.1e}; R takes P_H to P_B {e_hb:.1e}; "
            f"R R + 1 {e_rr:.1e}; R and straight back: R F + F R {e_f:.1e}")
        ok = ok and max(e_sq, e_ar, e_rr) < 1e-12
    say(f"T1: {'HELD' if ok else 'FAILED'}")
    out.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


def run3():
    out = OUT.with_name("network_squeeze_look_2026-12-23_run3.txt")
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    import itertools
    H, opp = steps("face")
    S, PH, PB, KH, KB, F = build(H, opp)
    rng = np.random.default_rng(2026122303)
    sp = []
    for _ in range(4000):
        kh = rng.normal(size=3)
        kh /= np.linalg.norm(kh)
        waves, still = long_waves(H, S, KH, kh, 0.005)
        fast = [w for w, a, b_, c in waves if a > 0.5]
        sp.append(np.mean(fast) * np.sqrt(2.0))          # cube edges for each face step taken
    sp = np.array(sp)
    light = np.sqrt(6.0) / 2                               # the arrows' light on box: cube edges a box step
    say("Run 3. The squeeze on the face steps, 4000 random directions, long waves (wave number 0.005).")
    say(f"speed in cube edges for each face step: least {sp.min():.5f}, most {sp.max():.5f}, "
        f"mean {sp.mean():.5f}, mean by travel time {1 / np.mean(1 / sp):.5f}")
    say(f"the arrows' light on the box steps: {light:.5f} cube edges for each box step")
    need = light * 3 / 4
    say(f"A2/A3: 3 parts a face step and 4 a box step need the squeeze at {need:.5f}; "
        f"inside the range: {sp.min() < need < sp.max()}; "
        f"mean over directions is {sp.mean() / need:.4f} of it, mean by travel time {1 / np.mean(1 / sp) / need:.4f}")
    frac = float((sp < need).mean())
    say(f"       share of directions in which gravity's wave would be the slower: {frac:.3f}")
    say(f"       with plain numbers for gravity (0.81650 a step): light is {light / 4 / (np.sqrt(2 / 3) / 3):.4f} of gravity")
    hits = []
    for a in range(1, 7):
        for b in range(1, 7):
            if np.gcd(a, b) == 1 and sp.min() / a < light / b < sp.max() / a:
                hits.append((a, b))
    say(f"       whole-number pairs (parts a face step, parts a box step) up to 6, no common factor, that put "
        f"light inside the squeeze's range: {hits}")
    say("       time by length (her working rule): squeeze "
        f"{sp.min() / np.sqrt(2):.4f} to {sp.max() / np.sqrt(2):.4f} of a link a tick, light 0.5000: no overlap")
    say("A4: sum over the steps of x^4 - 3 x^2 y^2 (zero when sums of four step directions are even):")

    def aniso(V, w=1):
        V = np.array(V, dtype=float)
        return w * ((V[:, 0] ** 4).sum() - 3 * (V[:, 0] ** 2 * V[:, 1] ** 2).sum())

    edges = [v for v in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in v) == 1]
    vals = {}
    for kind in ("face", "body", "box"):
        Hk, _ = steps(kind)
        vals[kind] = aniso(Hk)
        say(f"    {kind:5s} {len(Hk):2d} steps: {vals[kind]:+.0f}")
    vals["edge"] = aniso(edges)
    say(f"    cube edges, 6 steps: {vals['edge']:+.0f}")
    d4 = [v for v in itertools.product((-1, 0, 1), repeat=4) if sum(abs(c) for c in v) == 2]
    shadow = [v[:3] for v in d4]
    say(f"    the 24 steps of the lattice in four directions, their shadow in three "
        f"(12 face steps and each cube edge twice): {aniso(shadow):+.0f}")
    ok4 = (vals["face"], vals["body"], vals["box"], vals["edge"]) == (-4.0, -16.0, -72.0, 2.0) and aniso(shadow) == 0
    say(f"A4: {'HELD' if ok4 else 'FAILED'} (all three kinds of diagonal have one sign; the cube edges the other)")
    out.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


def run4():
    out = OUT.with_name("network_squeeze_look_2026-12-23_run4.txt")
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    import itertools
    Hf, _ = steps("face")
    long_steps = [tuple(2 * c for c in v) for v in itertools.product((-1, 0, 1), repeat=3)
                  if sum(abs(c) for c in v) == 1]
    H = np.array([tuple(h) for h in Hf] + long_steps)
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    d = len(H)
    rng = np.random.default_rng(2026122304)
    dirs = [np.array(v, dtype=float) for v in ((0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 1, 2))]
    dirs += [rng.normal(size=3) for _ in range(60)]
    dirs = [v / np.linalg.norm(v) for v in dirs]

    def spread(w):
        wts = np.array([1.0] * 12 + [w] * 6)
        S, PH, PB, KH, KB, F = build(H, opp, wts)
        loss = np.abs(S.T @ S - np.eye(2 * d)).max()
        sp, n_fast, n_slow = [], [], []
        k0 = 0.005
        for kh in dirs:
            ph = np.repeat(np.exp(-1j * H.astype(float) @ (k0 * kh)), 2)
            ev, vec = np.linalg.eig(ph[:, None] * S)
            fast, slow = [], 0
            for j in range(2 * d):
                wj = -np.angle(ev[j])
                if 1e-7 < wj < 0.05:
                    kk = kinds((KH @ vec[:, j]).reshape(3, 3), kh)
                    if kk[0] > 0.5:
                        fast.append(wj / k0)
                    else:
                        slow += 1
            sp.extend(fast)
            n_fast.append(len(fast))
            n_slow.append(slow)
        sp = np.array(sp)
        return (sp.max() - sp.min()) / sp.mean(), sp.min(), sp.max(), loss, set(n_fast), set(n_slow)

    say("Run 4. The squeeze rule on the 12 face steps with the 6 straight steps of two cube edges at weight w,")
    say("one tick a step. Spread of the stretch-and-squeeze long-wave speed over 64 directions (cube edges a tick):")
    grid = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5, 2.0]
    res = {}
    for w in grid:
        res[w] = spread(w)
        r = res[w]
        say(f"  w = {w:5.3f}: spread {100 * r[0]:7.3f} %  (speeds {r[1]:.5f} to {r[2]:.5f}); lossless {r[3]:.0e}; "
            f"stretch-and-squeeze waves a direction {sorted(r[4])}, other slow traveling waves {sorted(r[5])}")
    wb = min(res, key=lambda w: res[w][0])
    lo, hi = max(0.0, wb - 0.15), wb + 0.15
    fine = np.linspace(lo, hi, 61)
    fr_ = {float(w): spread(float(w)) for w in fine}
    wbest = min(fr_, key=lambda w: fr_[w][0])
    r = fr_[wbest]
    say(f"least spread on a finer grid from {lo:.2f} to {hi:.2f}: {100 * r[0]:.4f} % at w = {wbest:.4f} "
        f"(speeds {r[1]:.5f} to {r[2]:.5f} cube edges a tick)")
    if r[0] < 0.001:
        say("W1: under 0.1 %: my guess was WRONG; one speed at that weight (a candidate, to be asked of her)")
    elif r[0] <= 0.03:
        say("W1: HELD (the spread falls and does not reach zero)")
    else:
        say("W1: FAILED the other way: the least spread is over 3 %")
    out.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


def run5():
    out = OUT.with_name("network_squeeze_look_2026-12-23_run5.txt")
    if out.exists():
        raise SystemExit(f"refusing to overwrite {out}")
    import itertools
    Hf, _ = steps("face")
    long_steps = [tuple(2 * c for c in v) for v in itertools.product((-1, 0, 1), repeat=3)
                  if sum(abs(c) for c in v) == 1]
    H = np.array([tuple(h) for h in Hf] + long_steps)
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    d = len(H)
    rng = np.random.default_rng(2026122305)
    dirs = [np.array(v, dtype=float) for v in ((0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 1, 2))]
    dirs += [rng.normal(size=3) for _ in range(396)]
    dirs = [v / np.linalg.norm(v) for v in dirs]

    def look(w, k0):
        S, PH, PB, KH, KB, F = build(H, opp, np.array([1.0] * 12 + [w] * 6))
        fast, slow = [], []
        for kh in dirs:
            ph = np.repeat(np.exp(-1j * H.astype(float) @ (k0 * kh)), 2)
            ev, vec = np.linalg.eig(ph[:, None] * S)
            for j in range(2 * d):
                wj = -np.angle(ev[j])
                if 1e-7 < wj < 10 * k0:
                    kk = kinds((KH @ vec[:, j]).reshape(3, 3), kh)
                    (fast if kk[0] > 0.5 else slow).append(wj / k0)
        fast, slow = np.array(fast), np.array(slow)
        return (fast.max() - fast.min()) / fast.mean(), fast.mean(), slow.min(), slow.max(), len(fast), len(slow)

    say("Run 5. Face steps with the straight steps of two cube edges at weight w; 400 directions.")
    lo, hi = 0.55, 0.60
    for _ in range(40):
        a = lo + (hi - lo) * 0.382
        b = lo + (hi - lo) * 0.618
        if look(a, 0.005)[0] < look(b, 0.005)[0]:
            hi = b
        else:
            lo = a
    w = 0.5 * (lo + hi)
    ok = 0.5765 < w < 0.5768
    for k0 in (0.005, 0.02):
        r = look(w, k0)
        say(f"w = {w:.6f} (w squared {w * w:.6f}), wave number {k0}: spread of the stretch-and-squeeze speed "
            f"{r[0]:.1e} of the speed; speed {r[1]:.6f} cube edges a tick; {r[4]} such waves in 400 directions; "
            f"slower waves {r[2]:.6f} to {r[3]:.6f} ({r[5]} of them), {r[2] / r[1]:.5f} to {r[3] / r[1]:.5f} of the fast")
        ok = ok and r[0] < 1e-5 and abs(r[2] / r[1] - 0.5) < 1e-4 and abs(r[3] / r[1] - 0.5) < 1e-4
    for wn, nm in ((1 / np.sqrt(3), "1 over root 3"), (0.5, "one half"), (1 / np.sqrt(8), "1 over root 8")):
        r = look(wn, 0.005)
        say(f"for comparison, w = {nm} ({wn:.5f}): spread {r[0]:.1e}")
    say(f"run 5 (the probe given a home, not a fresh test): {'HELD' if ok else 'FAILED'}")
    out.write_bytes(("\n".join(LINES) + "\n").encode("utf-8"))


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "run5":
        run5()
    elif len(sys.argv) > 1 and sys.argv[1] == "run4":
        run4()
    elif len(sys.argv) > 1 and sys.argv[1] == "run3":
        run3()
    elif len(sys.argv) > 1 and sys.argv[1] == "run2":
        run2()
    else:
        main()
