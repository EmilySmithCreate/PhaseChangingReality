"""A look, 23 December 2026: does a ring of flow hold when the links differ in time AND there is a back-turn.

Found by the fresh reader's audit of the day (docs/handoffs/AUDIT_2026-12-23.md, finding 1), not by me. The
afternoon's look (network_still_patterns_look.py, L4) put a steady flow round a triangle of three face steps
with one link taking two sub-ticks, and nothing left the ring. I then wrote that the rings "do not change when
the links are made slower, and send nothing out". L4 was run only with no back-turn. The auditor ran the same
ring with a back-turn of 0.3 and 1.32 of the total 8.0 had left the ring after 300 sub-ticks. This look is that
computation, kept in the sandbox so that the figure has a home; the numbers were known to me before I ran it.

Why, by hand (the auditor's reasoning, which I follow): with a back-turn every crossing also turns the number
by exp(i theta). A link of two sub-ticks is turned half as often as a link of one. The flows arriving at a
point from the two links then drift apart in their turning, their sum is no longer zero, and the point sends
the sum out on all its links.

EXPECTATIONS (the auditor's figures, known beforehand):
  Q1. No back-turn, links of 1, 1 and 2 sub-ticks: nothing leaves the ring in 300 sub-ticks (1e-12).
  Q2. Back-turn 0.3, the same links: about 1.32 of the total 8.0 is off the ring after 300 sub-ticks.
  Q3. Back-turn 0.3, all three links 1 sub-tick: nothing leaves (1e-12). (Mine; a ring on EQUAL links should
      hold with a back-turn, each number only turning in step with the others.)

What this cannot show: one ring, one back-turn, one pair of link times; nothing about what the leaked part
does afterwards.

OUTCOME (out/network_ring_backturn_look_2026-12-23.txt): see the LOG line of the same day.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from network_of_links_look import Web, steps  # noqa: E402

BASE = Path(__file__).parent / "out" / "network_ring_backturn_look_2026-12-23"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def run(th, long_link):
    H, opp = steps("face")
    d = len(H)
    N = 12
    web = Web(N, H, opp)
    P = web.P
    index = {tuple(p): i for i, p in enumerate(web.pts)}
    hid = {tuple(int(x) for x in h): i for i, h in enumerate(H)}
    tri = [(1, 1, 0), (-1, 0, 1), (0, -1, -1)]
    p = np.array((6, 6, 6))
    links = []
    for st in tri:
        q = p + np.array(st)
        links.append((index[tuple(p % N)], hid[st], index[tuple(q % N)], hid[tuple(-np.array(st))]))
        p = q
    delay = np.ones((P, d), int)
    a, h, b, hb = links[2]
    delay[a, h] = delay[b, hb] = long_link
    web.set_delays(delay)
    on = np.zeros(web.cells.size, bool)
    for (a, h, b, hb) in links:
        for (pp, hh, val) in ((a, h, 1.0), (b, hb, -1.0)):
            i0 = web.start[pp * d + hh]
            web.cells[i0:i0 + web.flat[pp * d + hh]] = val
            on[i0:i0 + web.flat[pp * d + hh]] = True
    total = (np.abs(web.cells) ** 2).sum()
    al = np.full(P, np.cos(th) * 2 / d)
    be = np.full(P, np.exp(1j * th))
    for t in range(300):
        web.step(t, al, be)
    return (np.abs(web.cells[~on]) ** 2).sum(), total, (np.abs(web.cells) ** 2).sum()


def main():
    say("A look, 23 December 2026: a ring of flow, links of unequal time, with and without a back-turn")
    say()
    off1, tot1, end1 = run(0.0, 2)
    say("Q1. no back-turn, links 1, 1, 2: off the ring after 300 sub-ticks %.3e of %.1f" % (off1, tot1))
    say("Q1 %s" % ("HELD" if off1 < 1e-12 else "FAILED"))
    off2, tot2, end2 = run(0.3, 2)
    say("Q2. back-turn 0.3, links 1, 1, 2: off the ring %.4f of %.1f (total at the end %.6f)" % (off2, tot2, end2))
    say("Q2 %s" % ("HELD" if abs(off2 - 1.32) < 0.01 else "FAILED"))
    off3, tot3, end3 = run(0.3, 1)
    say("Q3. back-turn 0.3, links 1, 1, 1: off the ring %.3e of %.1f" % (off3, tot3))
    say("Q3 %s" % ("HELD" if off3 < 1e-12 else "FAILED"))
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
