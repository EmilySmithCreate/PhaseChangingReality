"""A look, 23 December 2026: a mover in the arrow rule. Light partly sent straight back.

network_hand_look.py found an arrow rule that gives light a hand on the face, body and box steps:
    out = (2 P - 1) in,     P = the two gatherings (sum E, turning B) sent back out on every link,
and found that the back-turn put in as before, cos(theta) 2P - exp(i theta) 1, makes no mover: every beat is
only shifted. So that rule holds light and not matter.

The plain rule of the afternoon, written the same way, is  cos(theta) (2P - F) - i sin(theta) F:  the wave's
rule times cos(theta), and a share sin(theta) of every arriving number sent STRAIGHT BACK with a quarter turn.
This look tries the same thing on the arrows:
        S = cos(theta) (2P - 1)  -  i sin(theta) F,
F sending each arriving arrow straight back along its own link, unchanged. In her words it is the nearest
thing I can write to "matter is light that has to do some back-turns": at theta = 0 it IS the light rule.

By hand before the run (ours). The places at a point split four ways: the E patterns and the B patterns (3
each), and the rest, which F leaves alone (d - 3) or flips (d - 3). The rule above turns these four by
exp(-i theta), exp(+i theta), -exp(+i theta), -exp(-i theta). Moving one link on joins E to B and to the
flipped rest, and B to E and the unflipped rest. E and the flipped rest are exactly half a turn apart, and so
are B and the unflipped rest; to second order in the wave number two things half a turn apart do not push
each other's beat (this is why the light rule has one speed in every direction, and why the first rule of
network_hand_look.py, where they sit at the same beat, does not). That leaves E and B, 2 theta apart, joined
as in the light rule. By the same working as the plain rule's cos(w) = cos(theta) C(k):
        w^2 = theta^2 + (theta / tan theta) (L/2)^2 k^2      for the two crosswise waves,
in every direction, and the lengthwise E pattern, which light's rule joins to nothing, beats at theta and does
not travel. I have not done the second-order sum in full; the constant (theta / tan theta) is by likeness to
the plain rule.

EXPECTATIONS (written before computing):
  M1. Lossless (1e-13) on the cube edges and the face, body and box steps, for theta = 0.2 and 0.4; at theta = 0
      the table is the light rule's exactly.
  M2. At rest: three patterns beat at +theta and three at -theta (1e-12).
  M3. Long waves near +theta, wave number 0.02, along a cube edge, a face diagonal, a body diagonal and an odd
      direction: exactly three, two crosswise (lengthwise share under 1e-3) and one lengthwise. For the two
      crosswise, (w^2 - theta^2) / k^2 is the same in all four directions within 1e-3 of itself, and within
      1 % of (theta / tan theta) (L/2)^2. For the lengthwise one it is under 1 % of that (it does not travel).
  M4. So the mover's top speed for a small back-turn is light's own, half a link a tick: at theta = 0.05 the
      crosswise value over (L/2)^2 is within 0.2 % of 1.

What this cannot show. Long waves from the table only; nothing run in place; no fall, no slowness. Whether a
standing lengthwise beat is a fault or a thing in her picture is not judged here. The published arrow node is
still unread, and this back-turn in it has not been searched for.

OUTCOME (seconds; out/network_hand_mover_look_2026-12-23.txt): M1, M2, M3 and M4 all HELD. Lossless to 9e-16 and
  the light rule exactly at theta = 0. At rest three patterns beat at +theta and three at -theta; all the
  others beat at pi - theta or theta - pi. Near +theta there are exactly three long waves in every
  direction on every set: two crosswise with (w^2 - theta^2) / k^2 = (theta / tan theta) (L/2)^2 to five
  places (0.99996 to 0.99999 of it; spread over the four directions 6e-6 to 2e-5), and one lengthwise that
  beats at theta and does not travel (0.00000). At theta = 0.05 the crosswise value is 0.9991 of (L/2)^2.
  The guess of the constant by likeness to the plain rule was right. M4 is not a separate check: it follows
  from M3 by algebra (theta / tan theta = 0.99917 at theta = 0.05); the top speed is light's only for a small
  back-turn (0.973 of it at theta = 0.4).
  Audited afterwards by a second fresh reader (docs/handoffs/AUDIT_2026-12-23.md, second part): rebuilt with its
  own code; all four found sound.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import steps  # noqa: E402
from network_hand_look import build, cube_edges  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_hand_mover_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def rule(H, opp, theta):
    d = len(H)
    S0, PE, PB, KE, KB, F = build(H, opp, 0.0, True, through=True)        # the light rule 2P - 1
    return np.cos(theta) * S0.real - 1j * np.sin(theta) * F, S0.real, KE


def main():
    say("A look, 23 December 2026: a mover in the arrow rule: light partly sent straight back")
    say()
    sets = [("cube edges (not her web; for comparison)", cube_edges())]
    for kind in ("face", "body", "box"):
        sets.append((kind, steps(kind)))
    dirs = [("a cube edge", np.array([1.0, 0, 0])),
            ("a face diagonal", np.array([1.0, 1, 0]) / np.sqrt(2)),
            ("a body diagonal", np.array([1.0, 1, 1]) / np.sqrt(3)),
            ("an odd direction", np.array([0.36, 0.48, 0.8]))]
    kmag = 0.02
    w1 = w1b = w2 = 0.0
    ok3, ok4 = True, True
    for name, (H, opp) in sets:
        d = len(H)
        L = np.linalg.norm(H[0])
        S, S0, KE = rule(H, opp, 0.0)
        w1b = max(w1b, np.abs(S - S0).max())
        for th in (0.2, 0.4, 0.05):
            S, S0, KE = rule(H, opp, th)
            w1 = max(w1, np.abs(S @ S.conj().T - np.eye(2 * d)).max())
            rest = -np.angle(np.linalg.eigvals(S))
            n_plus, n_minus = int((np.abs(rest - th) < 1e-9).sum()), int((np.abs(rest + th) < 1e-9).sum())
            if n_plus != 3 or n_minus != 3:
                w2 = 1.0
            others = sorted(set(np.round(rest[(np.abs(rest - th) > 1e-9) & (np.abs(rest + th) > 1e-9)], 6)))
            want = (th / np.tan(th)) * (L / 2) ** 2
            say("  %s, back-turn %.2f: at rest %d patterns at +theta, %d at -theta; the rest beat at %s"
                % (name, th, n_plus, n_minus, others))
            cross_all = []
            for dn, kh in dirs:
                ph = np.repeat(np.exp(-1j * H.astype(float) @ (kmag * kh)), 2)
                ev, vec = np.linalg.eig(ph[:, None] * S)
                w = -np.angle(ev)
                near = np.where(np.abs(w - th) < 0.02)[0]
                rows = []
                for j in near:
                    E = KE @ vec[:, j]
                    ee = (np.abs(E) ** 2).sum()
                    rows.append(((w[j] ** 2 - th ** 2) / kmag ** 2,
                                 (np.abs(E @ kh) ** 2) / ee if ee > 1e-20 else float("nan")))
                rows.sort()
                say("    along %s: %d waves near +theta; (w^2 - theta^2)/k^2 and lengthwise share: %s"
                    % (dn, len(rows), "; ".join("%.5f (%.1e)" % r for r in rows)))
                cross = [r[0] for r in rows if r[1] < 1e-3]
                lng = [r[0] for r in rows if r[1] > 0.999]
                good = len(rows) == 3 and len(cross) == 2 and len(lng) == 1 and abs(lng[0]) < 0.01 * want
                if th != 0.05:
                    ok3 &= good
                cross_all += cross
            if cross_all:
                spread = (max(cross_all) - min(cross_all)) / np.mean(cross_all)
                ratio = np.mean(cross_all) / want
                say("    crosswise: spread over directions %.1e; mean over (theta/tan theta)(L/2)^2: %.5f; over (L/2)^2: %.5f"
                    % (spread, ratio, np.mean(cross_all) / (L / 2) ** 2))
                if th != 0.05:
                    ok3 &= spread < 1e-3 and abs(ratio - 1) < 0.01
                else:
                    ok4 &= abs(np.mean(cross_all) / (L / 2) ** 2 - 1) < 0.002
            else:
                ok3 = False
        say()
    say("M1. Lossless: worst miss %.1e; at theta = 0 against the light rule: %.1e" % (w1, w1b))
    say("M1 %s" % ("HELD" if w1 < 1e-13 and w1b < 1e-13 else "FAILED"))
    say("M2 (three patterns at +theta and three at -theta, every set, every back-turn) %s" % ("HELD" if w2 == 0 else "FAILED"))
    say("M3 (two crosswise waves, one speed in every direction, at the by-hand value; the lengthwise one does not travel) %s"
        % ("HELD" if ok3 else "FAILED"))
    say("M4 (at a back-turn of 0.05 the mover's top speed is light's within 0.2 %%) %s" % ("HELD" if ok4 else "FAILED"))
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
