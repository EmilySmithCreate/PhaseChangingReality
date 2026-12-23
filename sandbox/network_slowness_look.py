"""A look, 23 December 2026: slower links in the structure of network_of_links_look.py (the face web).

The structure (ours; see that file): numbers on the links, at every point b = S a with a back-turn theta, each
link crossed in its own number of sub-ticks. Here the links are made slower to cross in part of the web, and
three things her picture needs are read: light late, and a mover falling, with the back-turn set three ways:
  A. the same at every point;
  B. growing as the square root of the slowness at the point (chosen this afternoon on a line so that light's
     lateness is twice the clock's slowness);
  C. growing as the slowness itself (on a line: no slow clock, no fall; how a mover must read a link that is
     longer because it IS longer).

How it is run. The slowness depends on one direction only (x, along a cube edge), and everything starts the same
across the other two. Then every point of a layer does the same thing, and one point for each layer is enough:
of its 12 face steps, 4 go to the next layer, 4 to the one before, 4 stay in the layer (those links leave the
layer's point and come back to it). Z0 checks that this is the same as the full web.

By hand before the run (ours). Long waves on the face web move at 0.8165 layers a link-crossing along x (for a
packet of wave number kappa a layer: cos w = (1 + 2 cos kappa) / 3 and its speed is (2/3) sin kappa / sin w).
Through M layers whose links take n1 sub-ticks instead of n0 the wave is late by M (n1 - n0) over that speed.
A mover at rest where the slowness changes slowly: its beat is theta / n, and it falls at
    (theta / tan theta) * (L^2 / 3) * (d ln n / dx - d ln theta / dx)    layers a link-crossing squared,
L^2 / 3 = 2/3 on the face web (1 on a line, where today's F1 and K3 found it).

EXPECTATIONS (written before computing):
  Z0. One point a layer against the full web (12 x 12 x 12 block, links of 2 to 4 sub-ticks by layer, back-turn
      by layer, a start that is the same across each layer, 400 sub-ticks): the same numbers to 1e-12.
  Z1. Light late: links of 100 sub-ticks, 300 layers of 102 in the way, a packet of wave number 0.05 a layer:
      at a far layer the wave arrives late by 300 * 2 / speed = 735.1 sub-ticks within 0.5 %; under 0.1 % of it
      is thrown back by the slower stretch.
  Z2. The fall on the face web, links of about 400 sub-ticks, slower to the right by 2e-5 of themselves a
      layer, 1,600 link-crossings: A falls toward the slower links at 1.00 of the by-hand rate (theta 0.4)
      within 3 %; B at 0.50 of A's by-hand rate (theta 0.2 and 0.4) within 0.015; C does not fall (under 0.03).
  Z3. Total kept to 1e-9 in every run.

What this cannot show. One direction of change only. Nothing makes the links slower; they are set by hand.

A SECOND RUN (mode 'two'), EXPECTATIONS written before it and before run 1 had finished:
her "both" read as two numbers on a link, its length and its slowness, the crossing time being the one times
the other, and the back-turn growing as the length times the square root of the slowness. Take a place where
the links get LONGER to the right by 2e-5 of themselves a layer and LESS slow to the right by the same share,
so that every link takes the same 400 sub-ticks. Then the back-turn grows to the right by half that share.
By hand: only the slowness's slope counts, at half weight, so the mover falls to the LEFT, toward the slower
side, although no link takes longer to cross than any other.
  Z4. The fall is -0.50 of A's by-hand rate (theta 0.4), within 0.015; total kept to 1e-9.

OUTCOME, run 1 (1521 s; out/network_slowness_look_2026-12-23.txt):
  Z0 HELD (6.1e-15). Z1 HELD: late by 734.9 sub-ticks (by hand 734.9; ratio 1.0000); thrown back 1e-7.
  Z2 FAILED: A 0.8866 of the by-hand rate (first half 0.9516, second half 0.7954); B 0.4888 (theta 0.2) and
  0.4762 (theta 0.4); C -0.0003. Z3 HELD (2.5e-13).
OUTCOME, run 'two' (378 s; ..._two.txt): Z4 HELD: -0.5000 (halves -0.5000, -0.5006); total kept to 6.4e-15.

Why Z2 failed, as far as known. The fault looks like mine, in how the links' times were set, and run 'fall2'
below tests that. Each link was given the nearest whole number of sub-ticks to the smooth slope at its own
place. With a slope of 2e-5 a layer on 400 sub-ticks, that is a STAIRCASE: one jump of a sub-tick every 125
layers and no slope at all in between. The mover (60 layers wide) starts on a flat stair between two jumps.
The line's look of today did it differently (the joints' places were rounded, so that links of 400 and 401
are mixed finely and their running total follows the slope), and found 0.9996 to 1.0014. Two things already
in hand agree with this reading: C, where the two slopes cancel link by link, gave no fall on the same
staircase; and Z4, which has no change of time at all, is exact.

RUN 'fall2', EXPECTATIONS written before it: the same four falls with the links' times mixed finely (for the
links between one layer and the next, and for the links within a layer, whole numbers whose running total
along x follows the smooth slope to the nearest sub-tick), and the back-turn following the smooth slope.
  Z2b. A falls at 1.00 of the by-hand rate within 3 % (theta 0.4); B at 0.50 of A's by-hand rate within
       0.015 (theta 0.2 and 0.4); C under 0.03; the two halves of each run within 5 % of each other for A
       and B; total kept to 1e-9.

OUTCOME, run 'fall2' (four cases side by side, about 600 s each; out/..._fall2_A.txt, _B02, _B04, _C):
  Z2b HELD in all four. A 1.0001 of the by-hand rate (halves 1.0008, 0.9997). B 0.4996 (theta 0.2; halves
  0.5005, 0.5000) and 0.5008 (theta 0.4; halves 0.5010, 0.5011). C 0.0010. Totals kept to 2.4e-13 or
  better. So run 1's miss was the staircase, and the by-hand fall, the line's rate times L^2 / 3, holds on
  the face web.
"""
import itertools
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_slowness_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


class Column:
    """One point for each layer along x; the face web's 12 steps, of which 4 stay in the layer."""

    def __init__(self, Nx, H, opp):
        self.Nx, self.H, self.opp, self.d = Nx, H, opp, len(H)
        self.dx = H[:, 0]
        x = np.arange(Nx)
        self.dest = (x[:, None] + self.dx[None, :]) % Nx
        self.src = self.dest[:, opp] * self.d + np.arange(self.d)[None, :]

    def set_slowness(self, n_layer):
        """A link's sub-ticks: the mean of its two ends' numbers, to the nearest whole number."""
        nl = np.asarray(n_layer, float)
        self.delay = np.rint((nl[:, None] + nl[self.dest]) / 2).astype(int)
        assert (self.delay == self.delay[self.dest, self.opp[None, :]]).all()
        self.flat = self.delay.ravel()
        self.start = np.concatenate([[0], np.cumsum(self.flat)[:-1]])
        self.cells = np.zeros(self.flat.sum(), complex)
        self.mean_delay = self.delay.mean(axis=1)

    def step(self, t, alpha, beta):
        idx = self.start + (t % self.flat)
        arriving = self.cells[idx][self.src]
        leaving = alpha[:, None] * arriving.sum(axis=1, keepdims=True) - beta[:, None] * arriving[:, self.opp]
        self.cells[idx] = leaving.ravel()
        return arriving

    def fill(self, leaving_of, w_of):
        """Put a pattern in: on the link leaving layer x along h, the number written s sub-ticks before the
        link's end is leaving_of[x, h] turned by its own beat."""
        for s in range(self.flat.max()):
            m = s < self.flat
            age = (s - self.flat[m]) / self.flat[m]
            self.cells[(self.start + s)[m]] = leaving_of.ravel()[m] * np.exp(-1j * np.repeat(w_of, self.d)[m] * age)

    def weight_by_layer(self):
        """The weight in transit, booked to the layer each link left from, plus half its step along x."""
        p = np.add.reduceat(np.abs(self.cells) ** 2, self.start).reshape(self.Nx, self.d)
        return p

    def mean_x(self, center):
        p = self.weight_by_layer()
        x = (np.arange(self.Nx)[:, None] - center) + 0.5 * self.dx[None, :]
        return (p * x).sum() / p.sum(), p.sum()


def fall2(case):
    start = time.time()
    name, power, t0 = {"A": ("A", 0.0, 0.4), "B02": ("B", 0.5, 0.2), "B04": ("B", 0.5, 0.4), "C": ("C", 1.0, 0.4)}[case]
    say("A look, 23 December 2026, run 'fall2', case %s: the fall with the links' times mixed finely" % case)
    H, opp = steps("face")
    d = len(H)
    n0, eps, layers, Tl = 400, 2e-5, 1000, 1600
    Nx = layers + 2
    jj = np.arange(Nx) - Nx // 2
    col = Column(Nx, H, opp)
    between = np.diff(np.concatenate([[0], np.rint(np.cumsum(n0 * (1 + eps * (jj + 0.5))))])).astype(int)
    within = np.diff(np.concatenate([[0], np.rint(np.cumsum(n0 * (1 + eps * jj)))])).astype(int)
    x = np.arange(Nx)
    delay = np.where(col.dx[None, :] == 1, between[x][:, None],
                     np.where(col.dx[None, :] == -1, between[(x - 1) % Nx][:, None], within[x][:, None]))
    col.delay = delay
    assert (col.delay == col.delay[col.dest, col.opp[None, :]]).all()
    col.flat = col.delay.ravel()
    col.start = np.concatenate([[0], np.cumsum(col.flat)[:-1]])
    col.cells = np.zeros(col.flat.sum(), complex)
    say("    links' times: between layers %d to %d, within a layer %d to %d sub-ticks"
        % (between[1:-1].min(), between[1:-1].max(), within[1:-1].min(), within[1:-1].max()))
    th = t0 * (1 + eps * jj) ** power
    env = np.exp(-(x - Nx // 2) ** 2 / (4 * 60.0 ** 2))
    col.fill((env * np.exp(-1j * th))[:, None] * np.ones((1, d)), th)
    col.cells /= np.linalg.norm(col.cells)
    al, be = np.cos(th) * 2 / d, np.exp(1j * th)
    T = Tl * n0
    every = T // 80
    ts, xm = [], []
    for t in range(T):
        col.step(t, al, be)
        if (t + 1) % every == 0:
            ts.append(t + 1)
            xm.append(col.mean_x(Nx // 2)[0])
    worst = abs(np.linalg.norm(col.cells) ** 2 - 1)
    ts, xm = np.array(ts, float), np.array(xm)
    full = t0 / np.tan(t0) * (2.0 / 3.0) * eps
    acc = 2 * np.polyfit(ts, xm, 2)[0] * n0 ** 2
    hh = len(ts) // 2
    a1 = 2 * np.polyfit(ts[:hh], xm[:hh], 2)[0] * n0 ** 2
    a2 = 2 * np.polyfit(ts[hh:], xm[hh:], 2)[0] * n0 ** 2
    say("    %s, theta %.1f: moved %+.3f layers; fall over A's by-hand rate %.4f (first half %.4f, second half %.4f); total kept to %.1e"
        % (name, t0, xm[-1] - xm[0], acc / full, a1 / full, a2 / full, worst))
    want = {"A": 1.0, "B": 0.5, "C": 0.0}[name]
    tol = {"A": 0.03, "B": 0.015, "C": 0.03}[name]
    ok = abs(acc / full - want) < tol and worst < 1e-9 and (name == "C" or abs(a1 / a2 - 1) < 0.05)
    say("Z2b, case %s: %s" % (case, "HELD" if ok else "FAILED"))
    say("seconds: %.0f" % (time.time() - start))
    out = Path(str(BASE) + "_fall2_%s.txt" % case)
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_fall2_%s_run%d.txt" % (case, kk))
        kk += 1
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def two():
    start = time.time()
    say("A look, 23 December 2026, run 'two': longer to the right, less slow to the right, every link 400 sub-ticks")
    say()
    H, opp = steps("face")
    d = len(H)
    n0, eps, layers, Tl, t0 = 400, 2e-5, 1000, 1600, 0.4
    Nx = layers + 2
    jj = np.arange(Nx) - Nx // 2
    col = Column(Nx, H, opp)
    col.set_slowness(np.full(Nx, float(n0)))
    th = t0 * (1 + eps * jj) * (1 - eps * jj) ** 0.5          # length times the square root of the slowness
    x = np.arange(Nx)
    env = np.exp(-(x - Nx // 2) ** 2 / (4 * 60.0 ** 2))
    col.fill((env * np.exp(-1j * th))[:, None] * np.ones((1, d)), th)
    col.cells /= np.linalg.norm(col.cells)
    al, be = np.cos(th) * 2 / d, np.exp(1j * th)
    T = Tl * n0
    every = T // 80
    ts, xm = [], []
    for t in range(T):
        col.step(t, al, be)
        if (t + 1) % every == 0:
            ts.append(t + 1)
            xm.append(col.mean_x(Nx // 2)[0])
    worst = abs(np.linalg.norm(col.cells) ** 2 - 1)
    ts, xm = np.array(ts, float), np.array(xm)
    full = t0 / np.tan(t0) * (2.0 / 3.0) * eps
    acc = 2 * np.polyfit(ts, xm, 2)[0] * n0 ** 2
    hh = len(ts) // 2
    a1 = 2 * np.polyfit(ts[:hh], xm[:hh], 2)[0] * n0 ** 2
    a2 = 2 * np.polyfit(ts[hh:], xm[hh:], 2)[0] * n0 ** 2
    say("Z4. theta 0.4: moved %+.3f layers; fall over A's by-hand rate %.4f (first half %.4f, second half %.4f); total kept to %.1e"
        % (xm[-1] - xm[0], acc / full, a1 / full, a2 / full, worst))
    ok = abs(acc / full + 0.5) < 0.015 and worst < 1e-9
    say("Z4 %s" % ("HELD" if ok else "FAILED"))
    say()
    say("seconds: %.0f" % (time.time() - start))
    out = Path(str(BASE) + "_two.txt")
    kk = 2
    while out.exists():
        out = Path(str(BASE) + "_two_run%d.txt" % kk)
        kk += 1
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out)


def main():
    start = time.time()
    say("A look, 23 December 2026: slower links in the structure (the face web)")
    say()
    H, opp = steps("face")
    d = len(H)
    worst = 0.0

    # ---- Z0
    N = 12
    rng = np.random.default_rng(5)
    n_layer = rng.integers(2, 5, N).astype(float)
    th_layer = rng.uniform(0, 1, N)
    col = Column(N, H, opp)
    col.set_slowness(n_layer)
    web = Web(N, H, opp)
    xs = web.pts[:, 0]
    web.set_delays(np.rint((n_layer[xs][:, None] + n_layer[web.pts[web.dest][..., 0]]) / 2).astype(int))
    assert (web.delay == col.delay[xs]).all()
    col.cells = rng.normal(size=col.cells.size) + 1j * rng.normal(size=col.cells.size)
    # the same start across each layer: copy the column's numbers to every point of the layer
    for p in range(web.P):
        for h in range(d):
            n = web.delay[p, h]
            web.cells[web.start[p * d + h]: web.start[p * d + h] + n] = \
                col.cells[col.start[xs[p] * d + h]: col.start[xs[p] * d + h] + n]
    al_c, be_c = np.cos(th_layer) * 2 / d, np.exp(1j * th_layer)
    for t in range(400):
        col.step(t, al_c, be_c)
        web.step(t, al_c[xs], be_c[xs])
    diff = 0.0
    for p in range(web.P):
        for h in range(d):
            n = web.delay[p, h]
            diff = max(diff, np.abs(web.cells[web.start[p * d + h]: web.start[p * d + h] + n]
                                    - col.cells[col.start[xs[p] * d + h]: col.start[xs[p] * d + h] + n]).max())
    say("Z0. One point a layer against the full web, 400 sub-ticks: largest difference %.1e" % diff)
    ok0 = diff < 1e-12
    say("Z0 %s" % ("HELD" if ok0 else "FAILED"))
    say()

    # ---- Z1
    n0, n1, M, kappa = 100, 102, 300, 0.05
    Nx = 2400
    w = np.arccos((1 + 2 * np.cos(kappa)) / 3)
    vg = (2 / 3) * np.sin(kappa) / np.sin(w)
    # start at 600; slower stretch 900 to 1200; read at 1400; stop when the late packet is 250 layers past
    # that. By then what the stretch's near face threw back is near layer 150 and its far face's near 750:
    # both are behind layer 880, and nothing has gone round the block.
    x0, slab0, far, behind = 600, 900, 1400, 880
    say("Z1. Light late: links of %d sub-ticks, %d layers of %d in the way; packet of wave number %.2f a layer"
        % (n0, M, n1, kappa))
    say("    by hand: speed %.5f layers a link-crossing; late by %.1f sub-ticks" % (vg, M * (n1 - n0) / vg))
    k = np.array([kappa, 0, 0])
    S0 = (2.0 / d) * np.ones((d, d))
    S0[np.arange(d), opp] -= 1
    U = np.exp(-1j * H @ k)[:, None] * S0
    ev, vec = np.linalg.eig(U)
    a = vec[:, int(np.argmin(abs(ev - np.exp(-1j * w))))]
    b = S0 @ a
    T = int((far + 250 - x0) * n0 / vg + M * (n1 - n0) / vg)
    recs, backs = {}, {}
    for name, in_way in (("free", False), ("slower stretch", True)):
        col = Column(Nx, H, opp)
        nl = np.full(Nx, float(n0))
        if in_way:
            nl[slab0: slab0 + M] = n1
        col.set_slowness(nl)
        x = np.arange(Nx)
        env = np.exp(-(x - x0) ** 2 / (4 * 60.0 ** 2)) * np.exp(1j * kappa * x)
        col.fill(env[:, None] * b[None, :], np.full(Nx, w))
        col.cells /= np.linalg.norm(col.cells)
        al, be = np.full(Nx, 2.0 / d), np.ones(Nx, complex)
        rec = np.zeros(T)
        for t in range(T):
            arr = col.step(t, al, be)
            rec[t] = abs(arr[far].sum()) ** 2
        worst = max(worst, abs(np.linalg.norm(col.cells) ** 2 - 1))
        p = col.weight_by_layer().sum(axis=1)
        recs[name] = (np.arange(T) * rec).sum() / rec.sum()
        backs[name] = p[:behind].sum()
        say("    %s: arrives at layer %d at sub-tick %.1f; weight behind layer %d at the end: %.3e"
            % (name, far, recs[name], behind, backs[name]))
    late = recs["slower stretch"] - recs["free"]
    want = M * (n1 - n0) / vg
    thrown = backs["slower stretch"] - backs["free"]
    say("    late by %.1f sub-ticks (by hand %.1f; ratio %.4f); thrown back by the slower stretch %.4f %%"
        % (late, want, late / want, 100 * thrown))
    ok1 = abs(late / want - 1) < 0.005 and abs(thrown) < 1e-3
    say("Z1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    # ---- Z2
    n0, eps, layers, Tl = 400, 2e-5, 1000, 1600
    Nx = layers + 2
    jj = np.arange(Nx) - Nx // 2
    nl = n0 * (1 + eps * jj)
    say("Z2. The fall: links of about %d sub-ticks, slower to the right by %.0e of themselves a layer; %d link-crossings"
        % (n0, eps, Tl))
    res = {}
    for name, power, thetas in (("A", 0.0, (0.4,)), ("B", 0.5, (0.2, 0.4)), ("C", 1.0, (0.4,))):
        for t0 in thetas:
            col = Column(Nx, H, opp)
            col.set_slowness(nl)
            th = t0 * (col.mean_delay / n0) ** power
            x = np.arange(Nx)
            env = np.exp(-(x - Nx // 2) ** 2 / (4 * 60.0 ** 2))
            col.fill((env * np.exp(-1j * th))[:, None] * np.ones((1, d)), th)
            col.cells /= np.linalg.norm(col.cells)
            al, be = np.cos(th) * 2 / d, np.exp(1j * th)
            T = Tl * n0
            every = T // 80
            ts, xm = [], []
            for t in range(T):
                col.step(t, al, be)
                if (t + 1) % every == 0:
                    m, tot = col.mean_x(Nx // 2)
                    ts.append(t + 1)
                    xm.append(m)
            worst = max(worst, abs(np.linalg.norm(col.cells) ** 2 - 1))
            ts, xm = np.array(ts, float), np.array(xm)
            acc = 2 * np.polyfit(ts, xm, 2)[0] * n0 ** 2          # layers a link-crossing squared
            hh = len(ts) // 2
            a1 = 2 * np.polyfit(ts[:hh], xm[:hh], 2)[0] * n0 ** 2
            a2 = 2 * np.polyfit(ts[hh:], xm[hh:], 2)[0] * n0 ** 2
            full = t0 / np.tan(t0) * (2.0 / 3.0) * eps
            res[name, t0] = acc / full
            say("    %s, theta %.1f: moved %+.3f layers; fall over A's by-hand rate %.4f (first half %.4f, second half %.4f)  [%.0f s]"
                % (name, t0, xm[-1] - xm[0], acc / full, a1 / full, a2 / full, time.time() - start))
    ok2 = abs(res["A", 0.4] - 1) < 0.03 and all(abs(res["B", t0] - 0.5) < 0.015 for t0 in (0.2, 0.4)) \
        and abs(res["C", 0.4]) < 0.03
    say("Z2 %s" % ("HELD" if ok2 else "FAILED"))
    say()
    say("Z3. Total kept: worst change %.1e" % worst)
    ok3 = worst < 1e-9
    say("Z3 %s" % ("HELD" if ok3 else "FAILED"))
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
    if len(sys.argv) > 1 and sys.argv[1] == "two":
        two()
    elif len(sys.argv) > 2 and sys.argv[1] == "fall2":
        fall2(sys.argv[2])
    else:
        main()
