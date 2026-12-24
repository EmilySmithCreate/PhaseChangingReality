"""A look, 23 December 2026: a second try at a hand. An arrow across each link, gathered two ways at a point.

The structure of the afternoon keeps one number for each direction of a link, and its wave has no hand. The
first try at a hand (network_arrow_look.py) put an ARROW across each link (two numbers for each direction) and
let a point gather the arrows' plain sum. It failed for light: three traveling waves, one of them lengthwise,
and speeds that depend on direction.

This look tries the next plainest thing. A point gathers the arrows two ways:
    E = the sum of the arriving arrows                       (three numbers)
    B = the sum of (the link's direction) x (its arrow)      (three numbers; the arrows' "turning" about the point)
and sends out on the link of direction h the arrow
    (3/d) [ E across h  -  B x h ]  -  (the arrow that arrived from that link, straight back).
With a back-turn theta: cos(theta) times the first part, exp(i theta) times the second. Dropping B gives back
the afternoon's arrow rule. (WRONG AS FIRST WRITTEN, kept for the record: see "Why" under run 1's outcome. This
first rule is most likely not the published node; the second rule, run 2, is the candidate for it.) As first
written: On the SIX CUBE EDGES this rule with E and B is, entry for entry, a published one:
the "symmetrical condensed node" of the transmission-line-matrix method (P. B. Johns, IEEE Trans. Microwave
Theory Tech. 35, 370 (1987); from memory, to verify), built to carry Maxwell's light on a cubic grid, at half a
link a tick. The cube edges are used here ONLY to check the rule against that published one (reproduce before
extending); her web has only the diagonals (WITHDRAWN.md, section 5: "Only the diagonals count for anything").

By hand before the run (ours): with M(k) = (3/2d) sum of cos(k.h) (1 - h h / L^2) and s(k) = (3/d) sum of
sin(k.h) h / L, a wave of beat w has  2 (cos w - M) E = i B x s  and  2 (cos w + M) B = -i s x E. For long
waves:    w^2 E = [ 2 m - (1/4) (s^2 - s s) ] E,   m = (3/4d) sum of (k.h)^2 (1 - h h / L^2),   s = L k.
The m part is the afternoon's and depends on direction unless X = 3Y (X the sum of h_x^4, Y of h_x^2 h_y^2
over the steps): X - 3Y is -4 for the face steps, -16 body, -72 box, +2 cube edges; none is zero. The B part
only takes (L^2 / 4) k^2 off the crosswise waves, the same in every direction. So by hand B does not cure
the dependence on direction.

EXPECTATIONS (written before computing):
  G1. The rule is lossless (1e-13) on cube edges, face, body and box steps, at theta = 0 and 0.3; the two
      gatherings are separate (each a projector of rank 3, their product zero, 1e-13).
  G2. On the cube edges the rule's table is the published node's: every entry 0 or +-1/2, four entries in each
      row, none straight through and none straight back. Exact.
  G3. On the cube edges, long waves along a cube edge: two crosswise waves at 0.5 a tick, nothing lengthwise
      traveling (by hand and published agree here). OFF the cube edge my by-hand line and my memory of the
      published node DISAGREE: by hand, along a face diagonal one crosswise wave stands still and a lengthwise
      one travels at 0.5; from memory, the published node carries two crosswise waves at 0.5 in every
      direction. One of the two is wrong; the table decides, and the by-hand line is checked against the table
      to 1e-3 in every case below. I expect my by-hand line to be the one that fails.
  G4. Face, body and box steps: if the by-hand line holds, the speeds depend on direction in all three (no
      hand). If it fails, the table says what the long waves are: the hand needs TWO crosswise waves of the
      SAME speed in every direction and nothing lengthwise traveling.

What this cannot show. Two rules out of a larger family (any lossless rule with the cube's symmetry on these
places). Long waves only. Nothing here is run in place on a block.

OUTCOME, run 1 (seconds; out/network_hand_look_2026-12-23.txt):
  G1 HELD (1.3e-15). G2 HELD as written, but it was too weak a check: see below. G3 HELD as written (along a
  cube edge: two crosswise waves at 0.5, nothing lengthwise). Off the cube edge the table follows MY BY-HAND
  LINE (worst miss 5e-6 on the cube edges, under 5e-5 on every set), not my memory of the published node: along
  a face diagonal one crosswise wave at 0.5 and a LENGTHWISE one at 0.5; along a body diagonal two crosswise at
  0.2887 and a lengthwise at 0.5774. I expected the by-hand line to fail; it did not. G4: no hand on any of
  the three diagonal sets with this rule (face 0.5000 to 0.7071, body 0.5000 to 1.0000, box 0.8660 to 1.2247,
  a lengthwise wave traveling in each).

Why, as far as known (reasoned; run 2 tests it). The rule as I wrote it is most likely NOT the published node.
G2 only checked the pattern (entries of a half, four in a row, none straight through or straight back). Two
different lossless rules have that pattern on the cube edges. They differ in what is taken off after the
gathering: the arrow that arrived STRAIGHT BACK (run 1, with -B), or the arrow that arrived STRAIGHT THROUGH
(then losslessness needs +B):
        out on h:  (3/d) [ E across h  +  B x h ]  -  (the arrow that arrived along h, going straight on).
The two give opposite signs on the pair of entries that B joins. In the second the turning sent out has the
sign of the turning that came in, which is what a field shared at the point would do; I think the published
node is that one (from memory, to verify against Johns 1987 before anything is built on it).

RUN 2 (mode 'through'), EXPECTATIONS written before computing. By hand (ours): with the straight-through rule,
the arrow arriving along h is (3/d) (E across h + B x h) / (1 + exp(i (k.h - w))); to first order in k and w
that gives     w E = (L/2) B x k     and     w B = (L/2) k x E,
which is the form of Maxwell's two equations for light in empty space, with speed L/2 a tick. Only the sums
of h and of h h enter, and those are the same in every direction for any of these sets of steps; the
four-index sums that spoiled run 1 do not enter at this order.
  G5. Lossless (1e-13) on all four sets at theta = 0 and 0.3.
  G6. On the cube edges: entries 0 or +-1/2, four in a row, none straight through or straight back; leaving
      along +x with its arrow along y is  (1/2) [ (z, y) + (-z, y) - (+y, x) + (-y, x) ]: the opposite sign on
      the last pair from run 1.
  G7. Long waves at theta = 0, on the cube edges and on the face, body and box steps, along all four
      directions: exactly two traveling waves each way, both crosswise (lengthwise share under 1e-3), both at
      L/2 within 1e-3 (0.5, 0.7071, 0.8660, 1.2247 a tick). That is a hand: two crosswise waves of one speed
      can be added into a wave that turns to the right as it goes and one that turns to the left.
  G8. With a back-turn (theta = 0.3): six patterns beat at theta at rest (1e-9). For the mover's long waves I
      have NOT worked the answer out; the second order in k is needed there and the four-index sums come back
      at that order, so I expect the mover's speed to depend on direction on the face, body and box steps (a
      spread of (w^2 - theta^2) / k^2 across directions and waves of more than 1 %). Printed either way.

What run 2 cannot show. Long waves only, from the table; nothing run in place. Whether the straight-through
rule is the published node is from memory. The count of standing patterns is printed, not explained.

OUTCOME, run 2 (seconds; out/network_hand_look_2026-12-23_through.txt): G5 HELD (7e-16). G6 HELD. G7 HELD: on the
  cube edges and on the face, body and box steps, along all four directions, exactly two traveling waves each
  way, both crosswise (lengthwise share under 1e-10), at 0.50000, 0.70710, 0.86602 and 1.22472 a tick (L/2);
  2 patterns stand still exactly and the rest beat fast (6, 18, 10 and 42 of them). G8 passed by its letter and DID NOT TEST ITS
  TARGET (found by the second audit of the day, finding 1; treat it as not tested, not as held). Six patterns
  do beat at the back-turn at rest on every set. But the script kept only beats within 0.01 of the back-turn,
  and at wave number 0.02 the traveling waves sit at theta plus or minus (L/2) k, which is 0.014, 0.017 and
  0.024 away on the face, body and box steps: outside the window. What it measured, and what the "33 to
  100 %" is, is a tiny second-order shift of two patterns that do not travel. A scratch probe afterwards (not kept) gives, for the face
  and box steps along a cube edge and a body diagonal, beats of theta plus or minus (L/2) k for two waves each
  and theta itself for two more: the back-turn in this rule only shifts every beat, the waves stay as fast as
  light, and no mover comes of it (the second auditor reproduced this with its own code). So this rule, with
  the back-turn written this way, gives light a hand and does not hold matter; network_hand_mover_look.py
  writes the back-turn another way and a mover comes of it.
  Audited afterwards by a second fresh reader (docs/handoffs/AUDIT_2026-12-23.md, second part): G5 to G7
  rebuilt from this header's words with its own code and found sound, also at a second small wave number and
  along eleven directions; at larger wave numbers the two crosswise waves keep one beat exactly, but the speed
  comes to depend on direction (at wave number 0.8: 0.985 to 0.990 of L/2 on face, 0.969 to 0.989 on body,
  0.942 to 0.961 on box). The claim is for long waves only.
  The published node, after a prior-work search the same day
  (docs/reading/notes/2026-12-23_prior_work_arrow_node_on_diagonals.md): on the cube edges the rule of RUN 2 is
  Johns's symmetrical condensed node, the same 12 by 12 table after a relabeling of ports (the search agent's
  check against the table as reprinted in two theses and an encyclopedia page, run again by me; Johns's own
  paper seen as an abstract only). So my first belief (that run 1's rule was the node) was wrong and the
  second was right. The published work says the node's axes are free of dispersion and other directions are
  not, which is what the second auditor found.
"""
import itertools
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_hand_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def frames(H):
    """Two unit arrows across each step."""
    fr = []
    for h in H.astype(float):
        n = h / np.linalg.norm(h)
        t = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = t - n * (n @ t)
        e1 /= np.linalg.norm(e1)
        fr.append((e1, np.cross(n, e1)))
    return fr


def build(H, opp, theta, with_b, through=False):
    d = len(H)
    fr = frames(H)
    KE = np.zeros((3, 2 * d))
    KB = np.zeros((3, 2 * d))
    F = np.zeros((2 * d, 2 * d))
    for i, h in enumerate(H.astype(float)):
        n = h / np.linalg.norm(h)
        for a in range(2):
            KE[:, 2 * i + a] = fr[i][a]
            KB[:, 2 * i + a] = np.cross(n, fr[i][a])
            for b in range(2):
                F[2 * opp[i] + b, 2 * i + a] = fr[opp[i]][b] @ fr[i][a]      # the same arrow, straight back
    PE = (3.0 / (2 * d)) * KE.T @ KE
    PB = (3.0 / (2 * d)) * KB.T @ KB
    if through:
        S = np.cos(theta) * (2 * PE + 2 * PB) - np.exp(1j * theta) * np.eye(2 * d)
        return S, PE, PB, KE, KB, F
    Q = 2 * PE - (2 * PB if with_b else 0)
    S = np.cos(theta) * Q - np.exp(1j * theta) * F
    return S, PE, PB, KE, KB, F


def cube_edges():
    H = np.array(sorted(set(itertools.permutations((1, 0, 0))) | set(itertools.permutations((-1, 0, 0)))))
    opp = np.array([int(np.where((H == -h).all(axis=1))[0][0]) for h in H])
    return H, opp


def long_waves(H, opp, with_b, khat, kmag=0.02):
    d = len(H)
    S, PE, PB, KE, KB, F = build(H, opp, 0.0, with_b)
    k = kmag * khat
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    ev, vec = np.linalg.eig(ph[:, None] * S)
    L = np.linalg.norm(H[0])
    out = []
    for j in range(2 * d):
        w = -np.angle(ev[j])
        if 1e-7 < w < 3 * kmag * L:
            E = KE @ vec[:, j]
            ee = (np.abs(E) ** 2).sum()
            out.append((w / kmag, (np.abs(E @ khat) ** 2) / ee if ee > 1e-20 else float("nan")))
    out.sort()
    static = int((np.abs(ev - 1) < 1e-9).sum())
    # by hand
    Hf = H.astype(float)
    m = (3.0 / (4 * d)) * sum((k @ h) ** 2 * (np.eye(3) - np.outer(h, h) / L ** 2) for h in Hf)
    s = L * k
    A = 2 * m - ((0.25 * (s @ s * np.eye(3) - np.outer(s, s))) if with_b else 0)
    hand = np.sqrt(np.clip(np.linalg.eigvalsh(A), 0, None)) / kmag
    return out, static, sorted(hand)


def cube_table(H, opp, S, F):
    """The cube-edge table in the arrows' plain x, y, z parts."""
    d = len(H)
    fr = frames(H)
    T = np.zeros((2 * d, 2 * d))
    labels = []
    for i, h in enumerate(H):
        axes = [a for a in range(3) if h[a] == 0]
        for b_, ax in enumerate(axes):
            for a in range(2):
                T[2 * i + b_, 2 * i + a] = np.eye(3)[ax] @ fr[i][a]
            labels.append((tuple(int(x) for x in h), "xyz"[ax]))
    return (T @ S @ T.T).real, T @ F @ T.T, labels


def run_through():
    global BASE
    BASE = Path(str(BASE) + "_through")
    say("A look, 23 December 2026, run 2: the arrows gathered two ways, the arriving arrow taken off STRAIGHT THROUGH")
    say()
    sets = [("cube edges (to check against the published node only)", cube_edges())]
    for kind in ("face", "body", "box"):
        sets.append((kind, steps(kind)))
    worst = 0.0
    for name, (H, opp) in sets:
        for th in (0.0, 0.3):
            S = build(H, opp, th, True, through=True)[0]
            worst = max(worst, np.abs(S @ S.conj().T - np.eye(2 * len(H))).max())
    say("G5. Lossless: worst miss %.1e" % worst)
    say("G5 %s" % ("HELD" if worst < 1e-13 else "FAILED"))
    say()

    H, opp = cube_edges()
    d = len(H)
    S, PE, PB, KE, KB, F = build(H, opp, 0.0, True, through=True)
    Sc, Fc, labels = cube_table(H, opp, S, F)
    vals = sorted(set(float(v) for v in np.round(Sc, 12).ravel()))
    per_row = (np.abs(Sc) > 1e-12).sum(axis=1)
    through_or_back = max(np.abs(np.diag(Sc)).max(), np.abs((Sc * Fc).sum(axis=1)).max())
    i0 = labels.index(((1, 0, 0), "y"))
    row = {labels[j]: float(np.round(Sc[i0, j], 12)) for j in range(2 * d) if abs(Sc[i0, j]) > 1e-12}
    want = {((0, 0, 1), "y"): 0.5, ((0, 0, -1), "y"): 0.5, ((0, 1, 0), "x"): -0.5, ((0, -1, 0), "x"): 0.5}
    say("G6. Cube edges: the entries are %s; entries in each row: %s; straight through or straight back: %.1e"
        % (vals, sorted(set(int(x) for x in per_row)), through_or_back))
    say("    leaving along +x, arrow along y, is made of: %s" % sorted(row.items()))
    ok6 = set(abs(v) for v in vals) <= {0.0, 0.5} and set(per_row) == {4} and through_or_back < 1e-12 and row == want
    say("G6 %s" % ("HELD" if ok6 else "FAILED"))
    say()

    dirs = [("a cube edge (1,0,0)", np.array([1.0, 0, 0])),
            ("a face diagonal (1,1,0)", np.array([1.0, 1, 0]) / np.sqrt(2)),
            ("a body diagonal (1,1,1)", np.array([1.0, 1, 1]) / np.sqrt(3)),
            ("an odd direction (0.36,0.48,0.8)", np.array([0.36, 0.48, 0.8]))]
    kmag = 0.02
    ok7 = True
    for name, (H, opp) in sets:
        d = len(H)
        L = np.linalg.norm(H[0])
        S, PE, PB, KE, KB, F = build(H, opp, 0.0, True, through=True)
        say("  %s (L/2 = %.4f)" % (name, L / 2))
        for dn, kh in dirs:
            ph = np.repeat(np.exp(-1j * H.astype(float) @ (kmag * kh)), 2)
            ev, vec = np.linalg.eig(ph[:, None] * S)
            out = []
            for j in range(2 * d):
                w = -np.angle(ev[j])
                if 1e-7 < w < 3 * kmag * L:
                    E = KE @ vec[:, j]
                    out.append((w / kmag, (np.abs(E @ kh) ** 2) / (np.abs(E) ** 2).sum()))
            out.sort()
            back = int(((-np.angle(ev) < -1e-7) & (-np.angle(ev) > -3 * kmag * L)).sum())
            static = int((np.abs(ev - 1) < 1e-9).sum())
            other = 2 * d - len(out) - back - static
            say("    along %s: traveling: %s; the other way: %d; standing still: %d; beating fast (not near 0): %d"
                % (dn, ", ".join("%.5f (lengthwise share %.1e)" % o for o in out) or "none", back, static, other))
            ok7 &= len(out) == 2 and back == 2 and all(abs(o[0] / (L / 2) - 1) < 1e-3 and o[1] < 1e-3 for o in out)
    say("G7. Two crosswise waves at L/2 in every direction, nothing lengthwise traveling, on all four sets: %s"
        % ("yes" if ok7 else "NO"))
    say("G7 %s" % ("HELD" if ok7 else "FAILED"))
    say()

    th = 0.3
    ok8a, spreads = True, {}
    for name, (H, opp) in sets:
        d = len(H)
        S = build(H, opp, th, True, through=True)[0]
        ev0 = np.linalg.eigvals(S)
        at_rest = int((np.abs(-np.angle(ev0) - th) < 1e-9).sum())
        ok8a &= at_rest == 6
        say("  %s, back-turn %.1f: patterns beating at the back-turn at rest: %d" % (name, th, at_rest))
        allv = []
        for dn, kh in dirs:
            ph = np.repeat(np.exp(-1j * H.astype(float) @ (kmag * kh)), 2)
            ev = np.linalg.eigvals(ph[:, None] * S)
            w = -np.angle(ev)
            near = np.sort(w[np.abs(w - th) < 0.01])
            c2 = (near ** 2 - th ** 2) / kmag ** 2
            allv.append(c2)
            say("    along %s: (w^2 - theta^2) / k^2 for the %d waves near the back-turn: %s"
                % (dn, len(near), " ".join("%.4f" % x for x in c2)))
        flat = np.concatenate(allv)
        spreads[name] = (flat.max() - flat.min()) / max(abs(flat).max(), 1e-12)
        say("    spread across directions and waves: %.1f %%" % (100 * spreads[name]))
    say("G8. Six patterns beat at the back-turn at rest on every set: %s. The mover's speed depends on direction"
        " (spread over 1 %%) on face, body, box: %s"
        % ("yes" if ok8a else "NO", " ".join("%s" % ("yes" if spreads[n] > 0.01 else "NO") for n in ("face", "body", "box"))))
    say("G8 %s" % ("HELD" if ok8a and all(spreads[n] > 0.01 for n in ("face", "body", "box")) else "FAILED"))
    say()
    out = Path(str(BASE) + ".txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_run%d.txt" % kk)
        kk += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "through":
        return run_through()
    say("A look, 23 December 2026: an arrow across each link, gathered two ways at a point")
    say()
    sets = [("cube edges (to check against the published node only)", cube_edges())]
    for kind in ("face", "body", "box"):
        sets.append((kind, steps(kind)))

    worst = 0.0
    for name, (H, opp) in sets:
        d = len(H)
        for th in (0.0, 0.3):
            for wb in (False, True):
                S, PE, PB, KE, KB, F = build(H, opp, th, wb)
                worst = max(worst, np.abs(S @ S.conj().T - np.eye(2 * d)).max())
        worst = max(worst, np.abs(PE @ PE - PE).max(), np.abs(PB @ PB - PB).max(), np.abs(PE @ PB).max(),
                    abs(np.trace(PE) - 3), abs(np.trace(PB) - 3))
    say("G1. Lossless, and the two gatherings separate projectors of rank 3: worst miss %.1e" % worst)
    say("G1 %s" % ("HELD" if worst < 1e-13 else "FAILED"))
    say()

    # G2: the cube-edge table in the arrows' own x, y, z parts
    H, opp = cube_edges()
    d = len(H)
    S, PE, PB, KE, KB, F = build(H, opp, 0.0, True)
    fr = frames(H)
    # change places to (link, cartesian part across it): arrows along the two axes across the link
    T = np.zeros((2 * d, 2 * d))
    labels = []
    for i, h in enumerate(H):
        axes = [a for a in range(3) if h[a] == 0]
        for b_, ax in enumerate(axes):
            unit = np.eye(3)[ax]
            for a in range(2):
                T[2 * i + b_, 2 * i + a] = unit @ fr[i][a]
            labels.append((tuple(int(x) for x in h), "xyz"[ax]))
    Sc = T @ S @ T.T
    vals = np.unique(np.round(Sc, 12))
    per_row = (np.abs(Sc) > 1e-12).sum(axis=1)
    self_or_through = max(np.abs(np.diag(Sc)).max(), np.abs(np.diag(Sc @ (T @ F @ T.T))).max())
    say("G2. Cube edges, the table in plain parts: the entries are %s; entries in each row: %s; straight"
        " through or straight back: %.1e" % (list(vals), sorted(set(int(x) for x in per_row)), self_or_through))
    i0 = labels.index(((1, 0, 0), "y"))
    row = [(labels[j], float(np.round(Sc[i0, j], 12))) for j in range(2 * d) if abs(Sc[i0, j]) > 1e-12]
    say("    leaving along +x, arrow along y, is made of: %s" % row)
    ok2 = set(np.round(np.abs(vals), 12)) <= {0.0, 0.5} and set(per_row) == {4} and self_or_through < 1e-12
    say("G2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    dirs = [("a cube edge (1,0,0)", np.array([1.0, 0, 0])),
            ("a face diagonal (1,1,0)", np.array([1.0, 1, 0]) / np.sqrt(2)),
            ("a body diagonal (1,1,1)", np.array([1.0, 1, 1]) / np.sqrt(3)),
            ("an odd direction (0.36,0.48,0.8)", np.array([0.36, 0.48, 0.8]))]
    hand_miss = {}
    table = {}
    for name, (H, opp) in sets:
        for wb in (True, False):
            tag = "%s, %s" % (name, "E and B" if wb else "E only (the afternoon's rule)")
            say("  %s" % tag)
            miss = 0.0
            for dn, kh in dirs:
                out, static, hand = long_waves(H, opp, wb, kh)
                sp = [o[0] for o in out]
                say("    along %s: traveling long waves: %s; standing still exactly: %d of %d; by hand: %s"
                    % (dn, ", ".join("%.4f (lengthwise share %.2f)" % o for o in out) or "none", static,
                       2 * len(H), " ".join("%.4f" % x for x in hand)))
                hh = [x for x in hand if x > 1e-4]
                miss = max(miss, max(abs(a - b) for a, b in zip(sp, hh)) if len(sp) == len(hh) else 9.9)
                table[(name, wb, dn)] = out
            hand_miss[(name, wb)] = miss
            say("    by-hand line against the table: worst miss %.1e%s" % (miss, " (9.9 = a different count of waves)" if miss > 9 else ""))
            say()

    cube_name = sets[0][0]
    ax = table[(cube_name, True, dirs[0][0])]
    ok3a = len(ax) == 2 and all(abs(o[0] - 0.5) < 1e-3 and o[1] < 1e-6 for o in ax)
    say("G3. Cube edges, E and B, along a cube edge: two crosswise waves at 0.5 and nothing lengthwise: %s"
        % ("yes" if ok3a else "NO"))
    off = [table[(cube_name, True, dn)] for dn, _ in dirs[1:]]
    published_like = all(len(o) == 2 and all(abs(x[0] - 0.5) < 2e-3 and x[1] < 1e-3 for x in o) for o in off)
    say("    off the cube edge: two crosswise waves at 0.5 in every direction tried (my memory of the published"
        " node): %s; my by-hand line holds for this case: %s"
        % ("yes" if published_like else "NO", "yes" if hand_miss[(cube_name, True)] < 1e-3 else "NO"))
    say("G3 %s" % ("HELD" if ok3a else "FAILED"))
    say()
    say("G4. The hand (two crosswise waves of one speed in every direction, nothing lengthwise traveling):")
    for name, (H, opp) in sets[1:]:
        outs = [table[(name, True, dn)] for dn, _ in dirs]
        clean = all(len(o) == 2 and o[0][1] < 1e-3 and o[1][1] < 1e-3 and abs(o[0][0] - o[1][0]) < 1e-3 for o in outs)
        speeds = [x[0] for o in outs for x in o]
        one_speed = max(speeds) - min(speeds) < 2e-3 * max(speeds)
        say("    %s steps, E and B: %s (speeds from %.4f to %.4f; by-hand line %s)"
            % (name, "YES" if clean and one_speed else "no", min(speeds), max(speeds),
               "holds" if hand_miss[(name, True)] < 1e-3 else "FAILS"))
    say()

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
