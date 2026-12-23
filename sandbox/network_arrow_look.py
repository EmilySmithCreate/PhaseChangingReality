"""A look, 23 December 2026: the simplest way to give the structure's numbers a hand. An arrow across each link.

The structure of network_of_links_look.py carries plain numbers: no hand, no curl. Light is measured to point
across its path in two ways (general knowledge, to verify), and a number that turns one way or the other as it
goes is a pair of such arrows. So: put on every link, for each direction of travel, an ARROW across the link
(two numbers) in place of one number, and build the point's rule the way the plain one is built.

THE RULE (ours, the plain rule's twin): at a point add all the arriving arrows into one arrow V in space. Each
leaving link takes the part of V that lies across it, times 3/d, less the arrow that arrived along it, sent
straight back:   b = cos(theta) (3/d) (K' K) a - exp(i theta) F a,   K the table that adds the arrows up.
By hand: K K' = sum over the steps of (1 - h h'/L^2) = (2d/3) * 1 for any of her three kinds of step, and with
that the rule is lossless, for the same reason the plain one is.

By hand before the run (ours). The same working as for the plain rule gives
        cos(w) V = cos(theta) * M(k) V,     M(k) = (3 / 2d) * sum over the steps of cos(k.h) (1 - h h'/L^2),
a 3 by 3 table: THREE traveling branches (each as w and as -w, six of the 2d places), and 2d - 6 patterns
that do not travel. For long waves
        M = 1 - (3/4d) [ (d L^2 / 3) k^2 - (1/L^2) sum of (k.h)^2 h h' ],
and the last sum is not the same in every direction: it is ruled by the two sums X = sum of h_x^4 and
Y = sum of h_x^2 h_y^2, and is the same in every direction only if X = 3 Y. Face steps: X, Y = 8, 4. Body: 8, 8.
Box: 144, 72. So X - 3Y = -4, -16, -72: all three of her kinds miss it, and all on the same side, so no mix of
them with positive weights can meet it (cube edges, which she has ruled out, have 2, 0: the other side).

EXPECTATIONS (written before computing):
  A1. Lossless: the point's table times its conjugate-transpose is the identity to 1e-13 (d = 12, 8, 24; five
      back-turns), and K K' = (2d/3) * 1 to 1e-13.
  A2. Taken apart at five random wave numbers and theta = 0, 0.3: exactly 3 traveling branches (6 places),
      with cos(w) = cos(theta) times the three values of M(k), to 1e-8; 2d - 6 patterns at exp(i theta) or
      -exp(i theta) whatever k.
  A3. Long waves (|k| = 0.01, theta 0), speeds a tick:
        face: along a cube edge two crosswise waves at 0.8660 and one lengthwise at 0.7071; along the cube's
              long diagonal two at 0.9129 and one at 0.5774. Crosswise speed differs by direction by 5.3 %.
        body: along an edge all three at 1.0000; along the long diagonal two at 1.1547, one at 0.5774 (14 %).
        box:  along an edge two at 1.5000, one at 1.2247.
      each within 1e-3.
  A4. So this rule FAILS as a rule for light on any of her three webs, on two counts that no choice of
      back-turn changes: a third wave that points along its path, and a crosswise speed that depends on
      direction even for the longest waves. (For the plain numbers the long waves had one speed in every
      direction: that needs only the sums of h_x^2, which all three kinds have alike.)
  A5. The sums: X - 3Y = -4 (face), -16 (body), -72 (box), +2 (cube edges), from the steps themselves.

What this cannot show. One rule for arrows, the plainest. Other lossless rules for arrows with the web's
symmetry exist (the published 12-number node for a cubic mesh is one, to verify); none was tried here.

OUTCOME (one run, under a second; out/network_arrow_look_2026-12-23.txt). All five held.
  A1 1.3e-15. A2: 6 traveling places and 2d - 6 still ones on all three webs; the beats to 1e-15. (The count of
  still patterns was first written 2d - 3, the branches counted once; corrected to 2d - 6 before the run.)
  A3: every by-hand speed met to four places; box along the long diagonal 1.5811, 1.5811 and 1.0000. Over 202
  directions the crosswise speed runs 0.8660 to 0.9354 (face, 7.7 %), 1.0000 to 1.2246 (body, 20.3 %),
  1.5000 to 1.6200 (box, 7.7 %): wider than the edge-against-long-diagonal figures of the header (5.3 %, 14 %),
  the fastest direction being neither. A4: so the plainest arrow rule fails for light on all three webs.
  A5: X - 3Y = -4, -16, -72, and +2 for cube edges.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_arrow_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def across(h):
    """Two unit arrows across the step h; the same two for h and for -h."""
    h = np.array(h, float)
    if tuple(h) < tuple(-h):
        h = -h
    a = np.array([1.0, 0, 0]) if abs(h[0]) < 0.9 * np.linalg.norm(h) else np.array([0, 1.0, 0])
    u = np.cross(h, a)
    u /= np.linalg.norm(u)
    v = np.cross(h, u)
    v /= np.linalg.norm(v)
    return u, v


def build(H, opp, theta):
    d = len(H)
    K = np.zeros((3, 2 * d))
    for i, h in enumerate(H):
        u, v = across(h)
        K[:, 2 * i], K[:, 2 * i + 1] = u, v
    F = np.zeros((2 * d, 2 * d))
    for i in range(d):
        F[2 * i, 2 * opp[i]] = F[2 * i + 1, 2 * opp[i] + 1] = 1
    S = np.cos(theta) * (3.0 / d) * (K.T @ K) - np.exp(1j * theta) * F
    return S, K


def branches(H, opp, theta, k):
    S, _ = build(H, opp, theta)
    U = np.repeat(np.exp(-1j * H @ k), 2)[:, None] * S
    ev = np.linalg.eigvals(U)
    e = np.exp(1j * theta)
    still = int((np.minimum(abs(ev - e), abs(ev + e)) < 1e-7).sum())
    trav = sorted(abs(np.angle(v)) for v in ev if min(abs(v - e), abs(v + e)) >= 1e-7)
    return still, np.array(trav), ev


def M_of(H, k):
    d = len(H)
    L2 = float(H[0] @ H[0])
    return (3.0 / (2 * d)) * sum(np.cos(h @ k) * (np.eye(3) - np.outer(h, h) / L2) for h in H)


def main():
    start = time.time()
    rng = np.random.default_rng(20261223)
    say("A look, 23 December 2026: an arrow across each link, the plain rule's twin")
    say()
    fam = {k: steps(k) for k in ("face", "body", "box")}

    # ---- A1
    worst, worstK = 0.0, 0.0
    for kind, (H, opp) in fam.items():
        d = len(H)
        for th in (0.0, 0.2, 0.4, 0.8, np.pi / 2):
            S, K = build(H, opp, th)
            worst = max(worst, np.abs(S @ S.conj().T - np.eye(2 * d)).max())
            worstK = max(worstK, np.abs(K @ K.T - (2 * d / 3) * np.eye(3)).max())
    say("A1. Lossless at a point: %.1e; the arrows add up evenly (K K' = 2d/3): %.1e" % (worst, worstK))
    ok1 = worst < 1e-13 and worstK < 1e-13
    say("A1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- A2
    ok2 = True
    say("A2. The one-tick step taken apart")
    for kind, (H, opp) in fam.items():
        d = len(H)
        counts, worst = set(), 0.0
        for th in (0.0, 0.3):
            for _ in range(5):
                k = rng.uniform(-1.0, 1.0, 3)
                still, trav, ev = branches(H, opp, th, k)
                counts.add((still, len(trav)))
                m = np.linalg.eigvalsh(M_of(H, k))
                want = sorted(np.arccos(np.clip(np.cos(th) * m, -1, 1)))
                if len(trav) == 6:
                    worst = max(worst, np.abs(np.sort(trav)[::2] - np.array(want)).max(),
                                np.abs(np.sort(trav)[1::2] - np.array(want)).max())
                else:
                    worst = max(worst, 1.0)
        say("    %s (2d = %d): (still, traveling counted with both signs) %s; beats against cos(theta) M(k): %.1e"
            % (kind, 2 * d, sorted(counts), worst))
        ok2 &= counts == {(2 * d - 6, 6)} and worst < 1e-8
    say("A2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # ---- A3
    say("A3. Long waves (|k| = 0.01), speeds a tick")
    edge, diag = np.array([1.0, 0, 0]), np.ones(3) / np.sqrt(3)
    hand = {("face", "edge"): (0.7071, 0.8660, 0.8660), ("face", "diag"): (0.5774, 0.9129, 0.9129),
            ("body", "edge"): (1.0, 1.0, 1.0), ("body", "diag"): (0.5774, 1.1547, 1.1547),
            ("box", "edge"): (1.2247, 1.5, 1.5)}
    ok3 = True
    spread = {}
    for kind, (H, opp) in fam.items():
        got = {}
        for name, u in (("edge", edge), ("diag", diag)):
            _, trav, _ = branches(H, opp, 0.0, 0.01 * u)
            got[name] = np.sort(trav / 0.01)[::2]
            say("    %s, along the %s: %s%s" % (kind, "cube edge" if name == "edge" else "long diagonal",
                                               " ".join("%.4f" % x for x in got[name]),
                                               ("  (by hand %s)" % " ".join("%.4f" % x for x in hand[kind, name]))
                                               if (kind, name) in hand else ""))
            if (kind, name) in hand:
                ok3 &= np.abs(got[name] - np.array(hand[kind, name])).max() < 1e-3
        # which are crosswise: read from the eigen-arrows of M
        r = rng.normal(size=(200, 3))
        cross_speeds = []
        for u in list(r / np.linalg.norm(r, axis=1)[:, None]) + [edge, diag]:
            m, vec = np.linalg.eigh(M_of(H, 0.01 * u))
            along = np.abs(vec.T @ u)
            for j in range(3):
                if along[j] < 0.5:
                    cross_speeds.append(np.arccos(m[j]) / 0.01)
        cross_speeds = np.array(cross_speeds)
        spread[kind] = 100 * (cross_speeds.max() - cross_speeds.min()) / cross_speeds.mean()
        say("        crosswise waves over 202 directions: %.4f to %.4f, spread %.1f %%"
            % (cross_speeds.min(), cross_speeds.max(), spread[kind]))
    say("A3 %s" % ("HELD" if ok3 else "FAILED"))
    say()

    # ---- A4
    ok4 = all(v > 1.0 for v in spread.values())
    say("A4. A third, lengthwise wave on all three webs, and crosswise speed by direction: face %.1f %%, body %.1f %%, box %.1f %%"
        % (spread["face"], spread["body"], spread["box"]))
    say("A4 (the rule fails for light) %s" % ("HELD" if ok4 else "FAILED"))
    say()

    # ---- A5
    say("A5. The sums X = sum of h_x^4, Y = sum of h_x^2 h_y^2")
    ok5 = True
    want5 = {"face": -4, "body": -16, "box": -72}
    for kind, (H, opp) in fam.items():
        X, Y = int((H[:, 0] ** 4).sum()), int((H[:, 0] ** 2 * H[:, 1] ** 2).sum())
        say("    %s: X %d, Y %d, X - 3Y = %d" % (kind, X, Y, X - 3 * Y))
        ok5 &= X - 3 * Y == want5[kind]
    E = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
    Xe, Ye = int((E[:, 0] ** 4).sum()), int((E[:, 0] ** 2 * E[:, 1] ** 2).sum())
    say("    cube edges: X %d, Y %d, X - 3Y = %d" % (Xe, Ye, Xe - 3 * Ye))
    ok5 &= Xe - 3 * Ye == 2
    say("A5 %s" % ("HELD" if ok5 else "FAILED"))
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
