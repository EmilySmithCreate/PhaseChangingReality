"""A look, 23 December 2026: light passing the release, in three directions (the face web).

The afternoon's chain (network_loop_look.py) ended with a mover falling. This look sends LIGHT past the same
release and asks two things: does light in the structure turn toward the middle as much as the slowness says it
should, and is that turn twice what the mover's fall would give a thing crossing at light's speed.

"Twice" is the measured thing here (general knowledge, to verify: starlight passing the sun turns 1.75 seconds of
arc, twice the turn of a falling body at light's speed, Eddington 1919 and every measurement since). In this
structure the twice is CHOSEN, not predicted: the back-turn was set as one over the square root of the slowness
(D6) so that a clock's slowness is half of light's. What the look can show is narrower: that light in the
three-directional web follows the slowness the way rays worked out by hand do, the same along a cube edge and
along a face diagonal, and that the two halves (light's turn, the mover's fall) join with the factor the choice
was made for.

The structure, as in network_loop_look.py: the face web, every link one tick, a held number at each point with
weight nu (the published "node current"), nu^2 = d g level, g = 2 pi / (9 q), so K^2 - 1 = 2 / r by the by-hand
level. Light is the wave with no back-turn (theta = 0). The level is the block's own, from a steady release for
72 ticks, averaged over the last 10, then frozen; the web is emptied before the light is put in.

The light: a round packet 6 wide, wave number 0.5 along its path, built from the step's own traveling pattern
at that wave number (zeroth order in the packet's slope, so a little is left behind or sent backward; the
measure is taken in a window 18 either side of where the packet should be, and what the window holds is
printed). It starts 40 before the middle's nearest point and passes at a distance b to the side. 100 ticks.

By hand before the run (ours): the relation with a held number is cos(w) = (d C(k) + nu^2) / (d + nu^2), C the
mean of cos(k . h). A packet's wave number changes by minus the slope of w in place, and it moves at the slope
of w in wave number:
        slope of w in place      = - d (1 - C) (slope of nu^2) / ((d + nu^2)^2 sin w)
        slope of w in wave number = - (d / (d + nu^2)) (slope of C in k) / sin w
both summed over the packet's weight in the window, tick by tick, from where the packet actually is. For long
waves this is the ray rule "turn = slope of ln K across the path".
The mover's fall, in the small-back-turn form, is (L^2 / 3) / K^2 * (half the slope of ln K). A thing crossing
at light's speed and falling like that gains sideways speed at that rate; its turn is that speed over light's
speed. Light's turn over this should be 2, less a little for the wave number not being small.

EXPECTATIONS (written before computing):
  B0. No slowness, along a cube edge at b = 24: the packet goes straight (sideways under 1e-6 of a unit after
      100 ticks), at 0.8077 a tick within 1 %; the window holds more than 97 % of the weight at the end.
  B1. With the slowness, along a cube edge at b = 24: the packet turns TOWARD the middle; its sideways move after
      100 ticks within 5 % of the by-hand rays; its direction over the last 10 ticks within 5 % of by hand.
  B2. The same at b = 32, within 5 %; and the sideways move at 24 over that at 32 within 5 % of by hand.
  B3. Along a face diagonal (wave number 0.5 along (1,1,0)), passing 24 to the side along the third edge: the
      same within 5 %.
  B4. Twice: in each of the three, light's measured turn at the end over the turn of the thing falling like the
      mover: between 1.9 and 2.1.
  B5. Total (links and held numbers) kept to 1e-10 in each run.

What this cannot show. Twice is chosen (above). The level is frozen; nothing here releases or acts back. One
strength of slowness (K = 1.04 at 24), one wave number, one packet width. The bend is read inside the block,
while the packet is still in the slowness, not far away on both sides as for starlight. The link lengths
themselves do not change here (a held number does the slowing), so this says nothing about her "the links
stretch to fill the gap".

OUTCOME, run 1 (266 s; out/network_bending_look_2026-12-23.txt): B5 HELD (1e-14). B0, B1, B2, B3 and B4 FAILED.
  B0: with NO slowness the packet's measured place moved 0.36 to the side and it went at 0.786 a tick, not
  0.8077; the window held 96 %. With the slowness the light does turn toward the middle in all three, and the
  sideways move is within 2 % of by hand at 24 on both paths (0.983, 0.986), but the direction over the last
  10 ticks is 7 and 11 % off, the run at 32 is 22 % off in its sideways move and 50 % in its direction, and "twice" reads 2.11, 2.87 and 2.17.

Why (shown in part: a scratch probe on a block of 64 with no slowness gave the same sideways creep, growing
faster and faster, with the pattern at the start mirror-true to 4e-16). The packet was too narrow for its
path. A packet 6 wide at wave number 0.5 fans out by about a sixth of its path (1 / (2 * 6 * 0.5)), so after
80 it is some 14 wide: as wide as its distance from the middle, and wide enough that its edge goes out of one
side of the block and comes in at the other, where my measure counted it 128 away. That is the sideways move
with no slowness (a fault of the measure, not of the web), the larger miss at 32 (nearer the block's side),
and the slow speed (a fanned-out packet's parts do not all go straight ahead: 0.8077 less 3 %). Nothing in run
1 says the web bends light wrongly; it says my packet and my measure were not fit for the question.

RUN 2 (mode 'run2'), EXPECTATIONS written before it. The same block, level and slowness. Changes: the packet
is 8 wide across its path and 5 along it; the wave number is 2 pi 16/128 = 0.785 along the cube edge and
2 pi 11/128 on each of two edges (0.764) along the face diagonal, so that the start is smooth where the block
joins itself; fanning is then about 1 in 12.5. Places are measured from the by-hand place the short way round
the block, in a window 20 either side along the path and 40 either side across it.
By hand, one more line (ours): along a cube edge the turn of a ray for each unit of path is
(1 + cos k)(1 - C) * 3 / (2 sin^2 k) = 1 times the slope of ln K across, at ANY wave number, to first order in
the slowness; so "twice" should not suffer from the wave number being 0.79.
  B0b. No slowness, cube edge, 24 to the side: sideways under 1e-6; speed within 1.5 % of the by-hand speed
       of the wave number (0.794); the window holds more than 90 %.
  B1b. Slowness, cube edge, 24: toward the middle; sideways move within 5 % of by hand; direction over the last
       10 ticks within 5 %.
  B2b. The same at 32 within 5 %; the sideways move at 24 over at 32 within 5 % of by hand.
  B3b. Face diagonal, 24 along the third edge: within 5 %.
  B4b. Twice: light's measured turn over the falling thing's turn between 1.9 and 2.1 in all three.
  B5.  Total kept to 1e-10.

OUTCOME, run 2 (292 s; out/network_bending_look_2026-12-23_run2.txt): B1b, B2b, B3b and B5 HELD; B0b and B4b
FAILED as written.
  B1b: sideways move 2.76592 toward the middle (by hand 2.75985; 1.0022); direction 0.073034 (by hand 0.072924;
  1.0015). B2b: 2.62954 (2.60972; 1.0076); direction 1.0047; at 24 over at 32: 1.0519 (by hand 1.0575).
  B3b, the face diagonal: 2.74501 (2.75709; 0.9956); direction 0.9777. Light in the web follows the by-hand
  rays to under 1 % in its sideways move in all three, and to 2.3 % or better in its direction.
  B0b FAILED as written: with no slowness the sideways move is 1.1e-4 of a unit, not under 1e-6 (speed 0.7879
  against 0.7941, 0.8 % under; the window holds 99.2 %). Reasoned, not shown: the packet's far edge, 0.3 % of
  its height where the block joins itself, is cut on one side only. It is 4e-5 of the bend being measured.
  B4b FAILED: "twice" reads 1.887, 1.839 and 1.838, not 1.9 to 2.1. Why, in two parts. Shown by arithmetic:
  I let the falling thing fall at the rate for the longest waves' speed (0.8165) but cross at the packet's own
  speed (0.7941 at this wave number), which makes the ratio 2 * (0.7941 / 0.8165)^2 = 1.892, not 2. Reasoned,
  not shown: light's direction is read over the last 10 ticks (so about 5 ticks before the end) and the
  falling thing's at the end, while the turn is still growing, most at 32 and on the diagonal.

RUN 3 (mode 'run3'), written AFTER run 2's miss was understood, so it is a corrected reading and not a fresh
test: the falling thing's turn is summed for each unit of PATH as (its fall) / (the longest waves' speed
squared there), which is what "a thing crossing at light's speed" means where the packet's own speed is not
the long-wave speed, and it is read over the same last 10 ticks as light's. The three slowness runs only.
  B4c. Light's measured turn over the falling thing's turn: between 1.95 and 2.05 on the two cube-edge paths
       (by hand exactly 2 there, to first order in the slowness); between 1.9 and 2.1 on the face diagonal
       (the by-hand line "1 times the slope of ln K" was worked out for a cube edge only).

OUTCOME, run 3 (225 s; out/network_bending_look_2026-12-23_run3.txt): B4c HELD: 2.0259 and 2.0323 on the two
  cube-edge paths, 2.0416 on the face diagonal. Twice is the chosen back-turn (D6) showing up, not a
  prediction; and this run is a corrected reading, not a fresh test.
  Said plainly after the second audit of the day (its findings 2 and 3): THE 2 IS PUT IN ENTIRELY BY
  CONSTRUCTION. No falling thing is run here. Its turn is a formula with the half written into it; summed for
  each unit of path it is exactly half the slope of ln K added up along the path, and the ray rule's turn is
  exactly 1 times that slope (the auditor confirmed 1.00000 at four wave numbers). So B4c is 2 times (light's
  measured turn over the ray rule's turn). Its only measured content is the 1.3 to 2.1 % by which light's turn
  is over the rays', which B1b to B3b had already given; the light in run 3 is the same light as in run 2.
  And "falls as the mover does" holds only in the small-back-turn form: the mover as run in
  network_loop_look.py (back-turn 0.4 over root K) falls at 0.948 of that form, against which light's turn
  would read about 2.14 (the auditor's arithmetic).
"""
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402
from network_loop_look import table_with_held  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_bending_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def main():
    start = time.time()
    say("A look, 23 December 2026: light passing the release, in three directions")
    say()
    H, opp = steps("face")
    Hf = H.astype(float)
    d = len(H)
    L2 = 2.0

    # ---- the release and its level (as in network_loop_look.py)
    N, T, ramp, q = 128, 72, 10, 1.0
    web = Web(N, H, opp)
    P = web.P
    c = N // 2
    src, dest = web.src, web.dest
    pts = web.pts.astype(float) - c
    r = np.linalg.norm(pts, axis=1)
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    p0 = index[(c, c, c)]
    cells = np.zeros(P * d)
    level = np.zeros(P)
    level_avg = np.zeros(P)
    for t in range(T):
        arriving = cells[src]
        s = arriving.sum(axis=1)
        level += s
        if t >= T - 10:
            level_avg += level / 10
        leaving = (2.0 / d) * s[:, None] - arriving[:, opp]
        x = min(1.0, (t + 1) / ramp)
        leaving[p0] += q * x * x * (3 - 2 * x)
        cells = leaving.ravel()
    del cells, arriving, leaving, level
    g = 2 * np.pi / (9 * q)
    nu2_field = np.clip(d * g * level_avg, 0.0, None)
    nu2_field[r < 3] = nu2_field[index[(c + 4, c, c)]]
    say("    the level times the distance at 24 and 32 along the edge: %.4f %.4f (9/pi = %.4f)   [%.0f s]"
        % (level_avg[index[(c + 24, c, c)]] * 24, level_avg[index[(c + 32, c, c)]] * 32, 9 / np.pi,
           time.time() - start))
    say("    slowness K at 24, 32, 46: %s"
        % " ".join("%.4f" % np.sqrt(1 + nu2_field[index[(c + a, c, c)]] / d) for a in (24, 32, 46)))
    say()

    k0, sigma, Tm, half = 0.5, 6.0, 100, 18.0

    def run(name, nvec, svec, centre, nu2, v2=None):
        """nvec: unit vector of travel; svec: unit vector to the side (away from the middle); centre: start."""
        nu = np.sqrt(nu2)
        lam = 2.0 / (d + nu2)
        grad_nu2 = (3.0 / (d * L2)) * np.einsum("ph,hx->px", nu2[dest], Hf)
        K2 = 1 + nu2 / d
        a_newton = ((L2 / 3.0) / K2 / (4 * d * K2))[:, None] * grad_nu2     # the mover's fall, small back-turn
        kvec = k0 * nvec if v2 is None else v2
        nu2_c = float(nu2[index[tuple((centre + c).astype(int))]])
        U, _ = table_with_held(H, opp, 0.0, nu2_c, kvec)
        ev, vec = np.linalg.eig(U)
        ang = -np.angle(ev)
        j = int(np.argmin(np.abs(ang - np.arccos((d * np.cos(Hf @ kvec).mean() + nu2_c) / (d + nu2_c)))))
        pat = vec[:, j]
        if v2 is None:
            env = np.exp(-((pts - centre) ** 2).sum(axis=1) / (4 * sigma ** 2)) * np.exp(1j * (pts @ kvec))
        else:
            al = (pts - centre) @ nvec
            perp2 = ((pts - centre) ** 2).sum(axis=1) - al ** 2
            env = np.exp(-al ** 2 / (4 * 5.0 ** 2) - perp2 / (4 * 8.0 ** 2)) * np.exp(1j * (pts @ kvec))
            del al, perp2
        arr = env[:, None] * pat[None, :d]
        held = env * pat[d]
        nrm = np.sqrt((np.abs(arr) ** 2).sum() + (np.abs(held) ** 2).sum())
        arr /= nrm
        held /= nrm
        u = pts @ nvec
        sd = pts @ svec
        kh = kvec.copy()                      # by hand: wave number, place, and the falling thing's sideways speed
        Xh = centre.copy()
        Vn = np.zeros(3)
        Tn, tns = 0.0, []
        us, ss, hs, hold = [], [], [], 1.0
        for t in range(Tm + 1):
            wgt = (np.abs(arr) ** 2).sum(axis=1) + np.abs(held) ** 2
            if v2 is None:
                m = np.abs(u - Xh @ nvec) < half
                um, sm = u[m], sd[m]
            else:                                   # places from the by-hand place, the short way round the block
                rel = (pts - Xh + N / 2) % N - N / 2
                ru, rs = rel @ nvec, rel @ svec
                m = (np.abs(ru) < 20) & (np.abs(rs) < 40)
                um, sm = Xh @ nvec + ru[m], Xh @ svec + rs[m]
                del rel, ru, rs
            wm = wgt[m]
            tot = wm.sum()
            us.append((wm * um).sum() / tot)
            ss.append((wm * sm).sum() / tot)
            hs.append(Xh.copy())
            tns.append(Tn)
            hold = tot / wgt.sum()
            if t == Tm:
                kept = abs(wgt.sum() - 1)
                break
            # by hand, from where the weight is
            n2 = nu2[m]
            Ck = np.cos(Hf @ kh).mean()
            w_ = np.arccos((d * Ck + n2) / (d + n2))
            gw = -(d * (1 - Ck) / ((d + n2) ** 2 * np.sin(w_)))[:, None] * grad_nu2[m]
            Fk = -(wm[:, None] * gw).sum(axis=0) / tot
            km = kh + Fk / 2
            Cm = np.cos(Hf @ km).mean()
            dC = -(np.sin(Hf @ km)[:, None] * Hf).mean(axis=0)
            wm_ = np.arccos((d * Cm + n2) / (d + n2))
            vel = -((d / (d + n2)) / np.sin(wm_))[:, None] * dC[None, :]
            dX = (wm[:, None] * vel).sum(axis=0) / tot
            Xh = Xh + dX
            kh = kh + Fk
            Vn = Vn + (wm[:, None] * a_newton[m]).sum(axis=0) / tot
            Tn += ((wm * (a_newton[m] @ svec) / ((L2 / 3.0) / K2[m])).sum() / tot) * (dX @ nvec)
            # the step
            sig = arr.sum(axis=1) + nu * held
            leaving = (lam * sig)[:, None] - arr[:, opp]
            held = lam * nu * sig - held
            arr = leaving.ravel()[src]
        us, ss, hs = np.array(us), np.array(ss), np.array(hs)
        speed = (us[-1] - us[0]) / Tm
        side = ss[-1] - ss[0]                                   # negative = toward the middle
        side_hand = (hs[-1] - hs[0]) @ svec
        turn = np.polyfit(us[-11:], ss[-11:], 1)[0]
        hu, hsd = hs @ nvec, hs @ svec
        turn_hand = np.polyfit(hu[-11:], hsd[-11:], 1)[0]
        turn_newton = (Vn @ svec) / ((hu[-1] - hu[-11]) / 10)
        say("  %s" % name)
        say("    went %.3f along its path in %d ticks (%.4f a tick); the window holds %.4f of the weight at the end"
            % (us[-1] - us[0], Tm, speed, hold))
        say("    sideways move %+.5f (by hand %+.5f; ratio %.4f); negative is toward the middle"
            % (side, side_hand, side / side_hand if side_hand else float("nan")))
        say("    direction over the last 10 ticks %+.6f (by hand %+.6f; ratio %.4f)"
            % (turn, turn_hand, turn / turn_hand if turn_hand else float("nan")))
        say("    the thing falling like the mover would have turned %+.6f; light's turn over that: %.4f"
            % (turn_newton, turn / turn_newton if turn_newton else float("nan")))
        say("    total kept: %.1e   [%.0f s]" % (kept, time.time() - start))
        return dict(speed=speed, hold=hold, side=side, side_hand=side_hand, turn=turn, turn_hand=turn_hand,
                    turn_newton=turn_newton, kept=kept, turn_newton3=float(np.mean(tns[-11:])))

    ex, ey, ez = np.eye(3)
    nd = np.array([1.0, 1.0, 0.0]) / np.sqrt(2)
    if len(sys.argv) > 1 and sys.argv[1] == "run3":
        say("run 3: the falling thing's turn summed for each unit of path, read over the same last 10 ticks")
        say()
        ke = np.array([2 * np.pi * 16 / N, 0.0, 0.0])
        kd = np.array([2 * np.pi * 11 / N, 2 * np.pi * 11 / N, 0.0])
        rs_ = [run("cube edge, 24 to the side", ex, ey, np.array([-40.0, 24.0, 0.0]), nu2_field, ke),
               run("cube edge, 32 to the side", ex, ey, np.array([-40.0, 32.0, 0.0]), nu2_field, ke),
               run("face diagonal, 24 to the side along the third edge", nd, ez, np.array([-28.0, -28.0, 24.0]),
                   nu2_field, kd)]
        tw = [x["turn"] / x["turn_newton3"] for x in rs_]
        say()
        say("B4c. Light's measured turn over the falling thing's turn (for each unit of path, same ticks): %s"
            % " ".join("%.4f" % v for v in tw))
        say("     (the falling thing's turns: %s)" % " ".join("%+.6f" % x["turn_newton3"] for x in rs_))
        ok = all(1.95 < v < 2.05 for v in tw[:2]) and 1.9 < tw[2] < 2.1
        say("B4c %s (twice is chosen, not predicted; this run is a corrected reading, not a fresh test)"
            % ("HELD" if ok else "FAILED"))
        say()
        say("seconds: %.0f" % (time.time() - start))
        out = Path(str(BASE) + "_run3.txt")
        kk = 4
        while out.exists():
            out = Path(str(BASE) + "_run%d.txt" % kk)
            kk += 1
        out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        print("written:", out)
        return
    if len(sys.argv) > 1 and sys.argv[1] == "run2":
        say("run 2: packet 8 across and 5 along; wave numbers 2 pi 16/128 (edge) and 2 pi 11/128 twice (diagonal)")
        ke = np.array([2 * np.pi * 16 / N, 0.0, 0.0])
        kd = np.array([2 * np.pi * 11 / N, 2 * np.pi * 11 / N, 0.0])
        Ce = np.cos(Hf @ ke).mean()
        vg = np.linalg.norm((np.sin(Hf @ ke)[:, None] * Hf).mean(axis=0)) / np.sin(np.arccos(Ce))
        say("    by-hand speed of the edge wave number: %.4f a tick" % vg)
        say()
        r0 = run("B0b. no slowness, along a cube edge, 24 to the side", ex, ey, np.array([-40.0, 24.0, 0.0]),
                 np.zeros(P), ke)
        ok0 = abs(r0["side"]) < 1e-6 and abs(r0["speed"] / vg - 1) < 0.015 and r0["hold"] > 0.90
        say("B0b %s" % ("HELD" if ok0 else "FAILED"))
        say()
        r1 = run("B1b. the slowness, along a cube edge, 24 to the side", ex, ey, np.array([-40.0, 24.0, 0.0]),
                 nu2_field, ke)
        ok1 = (r1["side"] < 0 and abs(r1["side"] / r1["side_hand"] - 1) < 0.05
               and abs(r1["turn"] / r1["turn_hand"] - 1) < 0.05)
        say("B1b %s" % ("HELD" if ok1 else "FAILED"))
        say()
        r2 = run("B2b. the slowness, along a cube edge, 32 to the side", ex, ey, np.array([-40.0, 32.0, 0.0]),
                 nu2_field, ke)
        ratio, ratio_hand = r1["side"] / r2["side"], r1["side_hand"] / r2["side_hand"]
        say("    sideways move at 24 over at 32: %.4f (by hand %.4f)" % (ratio, ratio_hand))
        ok2 = (r2["side"] < 0 and abs(r2["side"] / r2["side_hand"] - 1) < 0.05
               and abs(r2["turn"] / r2["turn_hand"] - 1) < 0.05 and abs(ratio / ratio_hand - 1) < 0.05)
        say("B2b %s" % ("HELD" if ok2 else "FAILED"))
        say()
        r3 = run("B3b. the slowness, along a face diagonal, 24 to the side along the third edge", nd, ez,
                 np.array([-28.0, -28.0, 24.0]), nu2_field, kd)
        ok3 = (r3["side"] < 0 and abs(r3["side"] / r3["side_hand"] - 1) < 0.05
               and abs(r3["turn"] / r3["turn_hand"] - 1) < 0.05)
        say("B3b %s" % ("HELD" if ok3 else "FAILED"))
        say()
        tw = [x["turn"] / x["turn_newton"] for x in (r1, r2, r3)]
        say("B4b. Light's turn over the falling thing's turn: %s (twice is chosen, not predicted)"
            % " ".join("%.4f" % v for v in tw))
        say("B4b %s" % ("HELD" if all(1.9 < v < 2.1 for v in tw) else "FAILED"))
        worst = max(x["kept"] for x in (r0, r1, r2, r3))
        say("B5. Total kept: worst change %.1e" % worst)
        say("B5 %s" % ("HELD" if worst < 1e-10 else "FAILED"))
        say()
        say("seconds: %.0f" % (time.time() - start))
        out = Path(str(BASE) + "_run2.txt")
        kk = 3
        while out.exists():
            out = Path(str(BASE) + "_run%d.txt" % kk)
            kk += 1
        out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        print("written:", out)
        return
    r0 = run("B0. no slowness, along a cube edge, 24 to the side", ex, ey, np.array([-40.0, 24.0, 0.0]),
             np.zeros(P))
    ok0 = abs(r0["side"]) < 1e-6 and abs(r0["speed"] / 0.8077 - 1) < 0.01 and r0["hold"] > 0.97
    say("B0 %s" % ("HELD" if ok0 else "FAILED"))
    say()
    r1 = run("B1. the slowness, along a cube edge, 24 to the side", ex, ey, np.array([-40.0, 24.0, 0.0]), nu2_field)
    ok1 = r1["side"] < 0 and abs(r1["side"] / r1["side_hand"] - 1) < 0.05 and abs(r1["turn"] / r1["turn_hand"] - 1) < 0.05
    say("B1 %s" % ("HELD" if ok1 else "FAILED"))
    say()
    r2 = run("B2. the slowness, along a cube edge, 32 to the side", ex, ey, np.array([-40.0, 32.0, 0.0]), nu2_field)
    ratio, ratio_hand = r1["side"] / r2["side"], r1["side_hand"] / r2["side_hand"]
    say("    sideways move at 24 over at 32: %.4f (by hand %.4f)" % (ratio, ratio_hand))
    ok2 = (r2["side"] < 0 and abs(r2["side"] / r2["side_hand"] - 1) < 0.05
           and abs(r2["turn"] / r2["turn_hand"] - 1) < 0.05 and abs(ratio / ratio_hand - 1) < 0.05)
    say("B2 %s" % ("HELD" if ok2 else "FAILED"))
    say()
    r3 = run("B3. the slowness, along a face diagonal, 24 to the side along the third edge", nd, ez,
             np.array([-28.0, -28.0, 24.0]), nu2_field)
    ok3 = r3["side"] < 0 and abs(r3["side"] / r3["side_hand"] - 1) < 0.05 and abs(r3["turn"] / r3["turn_hand"] - 1) < 0.05
    say("B3 %s" % ("HELD" if ok3 else "FAILED"))
    say()
    tw = [x["turn"] / x["turn_newton"] for x in (r1, r2, r3)]
    say("B4. Light's turn over the falling thing's turn: %s (twice is chosen, not predicted)"
        % " ".join("%.4f" % v for v in tw))
    ok4 = all(1.9 < v < 2.1 for v in tw)
    say("B4 %s" % ("HELD" if ok4 else "FAILED"))
    worst = max(x["kept"] for x in (r0, r1, r2, r3))
    say("B5. Total kept: worst change %.1e" % worst)
    say("B5 %s" % ("HELD" if worst < 1e-10 else "FAILED"))
    say()
    say("seconds: %.0f" % (time.time() - start))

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
