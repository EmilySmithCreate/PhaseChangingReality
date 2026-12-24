"""A look, 23 December 2026: the arrow rule that gives light a hand, run in place on a block.

network_hand_look.py (run 2) found, from the step's table and for long waves only, that an arrow across each
link, gathered two ways at a point (sum E, turning B) with the arriving arrow taken off straight through,
carries exactly two crosswise waves at half a link a tick in every direction, on the face, body and box steps.
Nothing was run in place. This look runs it: a block of 48 cube edges a side (one color's points), a flat
sheet of the wave (the same all the way across, so it cannot fan out) moving along a cube edge, 4 wide along
its path, wave number 2 pi 4/48 = 0.524.

Three sheets on each web: one whose arrow turns to the right as it goes, one to the left, and one whose arrow
keeps to one direction (the sum of the two).
The hand of a sheet is read from the gathered arrow E at every point: -i (E* x E) . (the path) / |E|^2, which
is +1 for an arrow turning one way, -1 for the other, 0 for an arrow that keeps its direction; summed over
the points with weight |E|^2, in a window 12 either side of where the sheet should be.

By hand before the run (ours): the speed of a sheet is the slope of its beat in the wave number, read from the
step's own table at 0.524 (printed; for long waves it is L/2). The two turning waves have the same beat along a
cube edge (the web looks the same after a quarter turn about a cube edge), so each should keep its hand, and
their sum should keep its direction.

EXPECTATIONS (written before computing):
  P1. Total kept to 1e-12 on the face and box webs. (As first written this said "face, body and box". The
      first start stopped with an error at the body web, after printing the face web's lines and before
      writing any file: body steps join black to white, and this block holds one color's points only. My
      slip in the setup. The body web is left out; nothing else was changed before the run that counts.)
  P2. Each sheet's speed over the run within 1 % of the table's speed at its wave number.
  P3. The right-turning sheet's hand above +0.99 at the end, the left-turning below -0.99; the one-direction
      sheet's hand within 0.01 of 0, with more than 99 % of its |E|^2 still along its first direction.
  P4. The window holds more than 95 % of the weight at the end.

What this cannot show. One direction of travel (a cube edge), one wave number, flat sheets only (no packet, no
bending, no slowness). Along other directions the two crosswise waves need not have the same beat beyond the
long-wave limit, and then a turning wave would slowly change its hand; not looked at. No mover: a back-turn in
this rule does not make one.

OUTCOME (10 s; out/network_hand_block_look_2026-12-23.txt): P1 HELD (2e-14). P3 HELD: hand +1.00000 and -1.00000
  kept on both webs; the one-direction sheet's hand 0.00000 with all of its |E|^2 along its first direction;
  nothing lengthwise (1e-31). P4 HELD (99.7 % and 99.3 %). P2 FAILED for one of two: the face web's sheets
  moved at 0.9978 of the table's speed (0.69263 against 0.69415), the box web's at 0.9885 (1.13172 against
  1.14488), where I allowed 1 %. I wrote "not explained": my rough figure for the sheet's spread of wave numbers
  was 0.4 %, not enough. EXPLAINED by the second audit of the day (finding 4), by its own computation: it ran
  the sheet again with its own rule and got the same ratios (0.9978, 0.9885); the pair's speed averaged over
  the sheet's actual spread of wave numbers is 0.9984 and 0.9879 of the speed at the middle wave number. So it
  is the spread, my estimate was about three times too small, and 1 % was too tight for a sheet 4 wide.
  Nothing is wrong with the rule. The auditor also notes that P3 was close to guaranteed along a cube edge
  (the two waves have one beat there by the web's own symmetry, as this header says), and found by its own
  computation that the two crosswise waves keep one beat exactly along 40 other directions as well.
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402
from network_hand_look import build  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_hand_block_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def pair_at(H, S, KE, k):
    """The two forward crosswise patterns at wave number k (along x), and their beat."""
    d = len(H)
    L = np.linalg.norm(H[0])
    ph = np.repeat(np.exp(-1j * H.astype(float) @ k), 2)
    ev, vec = np.linalg.eig(ph[:, None] * S)
    w = -np.angle(ev)
    idx = np.argsort(np.abs(w - (L / 2) * np.linalg.norm(k)))[:2]
    return w[idx], vec[:, idx]


def main():
    start = time.time()
    say("A look, 23 December 2026: the arrow rule that gives light a hand, run in place")
    say()
    N, sigma, m = 48, 4.0, 4
    k = np.array([2 * np.pi * m / N, 0.0, 0.0])
    ok1 = ok2 = ok3 = ok4 = True
    for kind, T in (("face", 30), ("box", 18)):
        H, opp = steps(kind)
        d = len(H)
        L = np.linalg.norm(H[0])
        S, PE, PB, KE, KB, F = build(H, opp, 0.0, True, through=True)
        web = Web(N, H, opp)
        P = web.P
        x = web.pts[:, 0].astype(float) - N // 2
        w0, V = pair_at(H, S, KE, k)
        dk = 1e-4
        wp, _ = pair_at(H, S, KE, k + np.array([dk, 0, 0]))
        wm, _ = pair_at(H, S, KE, k - np.array([dk, 0, 0]))
        vg = (wp.mean() - wm.mean()) / (2 * dk)
        say("  %s web: the pair's beats at wave number %.4f: %.6f %.6f; table speed %.5f a tick (L/2 = %.5f)"
            % (kind, k[0], w0[0], w0[1], vg, L / 2))
        Ep = KE @ V                                           # 3 x 2: the gathered arrow of each pattern
        A = Ep[1:, :]                                         # its y and z parts
        want = {"right-turning": np.array([1.0, 1j]), "left-turning": np.array([1.0, -1j]),
                "one direction (y)": np.array([1.0, 0.0])}
        x0 = -12.0
        from_src = web.dest[:, opp]                           # the point p - h, for each h
        for name, tgt in want.items():
            c = np.linalg.solve(A, tgt)
            pat = V @ c
            env = np.exp(-(x - x0) ** 2 / (4 * sigma ** 2)) * np.exp(1j * (web.pts.astype(float) @ k))
            arr = env[:, None] * pat[None, :]
            arr /= np.sqrt((np.abs(arr) ** 2).sum())
            for t in range(T):
                leaving = (arr @ S.T).reshape(P, d, 2)
                arr = leaving[from_src, np.arange(d)[None, :], :].reshape(P, 2 * d)
            total = (np.abs(arr) ** 2).sum()
            wgt = (np.abs(arr) ** 2).sum(axis=1)
            xe = x0 + vg * T
            rel = (x - xe + N / 2) % N - N / 2
            win = np.abs(rel) < 12
            share = wgt[win].sum() / wgt.sum()
            moved = (xe + (wgt[win] * rel[win]).sum() / wgt[win].sum()) - x0
            E = arr[win] @ KE.T
            e2 = (np.abs(E) ** 2).sum(axis=1)
            hand = (-1j * (np.conj(E[:, 1]) * E[:, 2] - np.conj(E[:, 2]) * E[:, 1])).real.sum() / e2.sum()
            along_y = (np.abs(E[:, 1]) ** 2).sum() / e2.sum()
            lengthwise = (np.abs(E[:, 0]) ** 2).sum() / e2.sum()
            say("    %-18s moved %.4f in %d ticks (%.5f a tick; table %.5f; ratio %.4f); hand %+.5f; |E|^2 along y %.4f,"
                " lengthwise %.1e; window holds %.4f; total kept %.1e"
                % (name + ":", moved, T, moved / T, vg, moved / T / vg, hand, along_y, lengthwise, share,
                   abs(total - 1)))
            ok1 &= abs(total - 1) < 1e-12
            ok2 &= abs(moved / T / vg - 1) < 0.01
            ok4 &= share > 0.95
            if name.startswith("right"):
                ok3 &= hand > 0.99
            elif name.startswith("left"):
                ok3 &= hand < -0.99
            else:
                ok3 &= abs(hand) < 0.01 and along_y > 0.99
        say("    [%.0f s]" % (time.time() - start))
    say()
    say("P1 (total kept) %s" % ("HELD" if ok1 else "FAILED"))
    say("P2 (speed within 1 %% of the table's) %s" % ("HELD" if ok2 else "FAILED"))
    say("P3 (each sheet keeps its hand; the one-direction sheet keeps its direction) %s" % ("HELD" if ok3 else "FAILED"))
    say("P4 (the window holds over 95 %%) %s" % ("HELD" if ok4 else "FAILED"))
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
