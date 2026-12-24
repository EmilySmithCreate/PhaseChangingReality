"""A look (sandbox, rule 16), 23 December 2026: is "rulers shrinking near a mass" the same thing as "diagonals
lengthening"? Counting on a flat sheet of squares, for the picture only.

Her words (notebook, 23 December, later still), on our sentence that clocks slowing and rulers shrinking by the
same share near a mass is the standard form of Einstein's space: "is ruler shrinking like diagonal lengthening.
so" (the message ends there).

By hand before the run (ours). Under the working rule (a longer link takes longer to cross) a mover's own size is
a number of links, so a ruler made of matter is a number of links. A link that is longer to cross slows the
clock there; it does not change how many links lie between two places, so it is not what "rulers shrink" says.
"Rulers shrink near a mass" says that more rulers fit along a line toward the mass than the distance round the
mass allows for. In links: more links along the way in than the count of links round would give in a flat web.
A sheet shows it: take a quarter wedge out of a sheet of squares and join the cut (three squares meet at the
middle point instead of four); the way in is unchanged and the way round is shorter.

EXPECTATIONS, written before computing:
  R1. Flat sheet: the points at r links from a chosen point number 4r. With a quarter wedge taken out and the
      cut joined: 3r. With a quarter wedge put in (five squares at the middle): 5r. Every link still joins the
      two colors in all three.
  R2. So counted in links, the way round at r links out is 4r, 3r, 5r, where the way in is r in all three: with
      the wedge out there is a third more way in than the way round allows for (4/3), with the wedge in a fifth
      less (4/5).

NOTE, 24 December, after the blind outside review (its 1.16): R1 counts the points at r links out. They
are all one color, so no link joins one to the next. "The way round" in R2 is that count taken as a
length, a convention; no path round was walked. Going round by links takes two hops between neighbors
on the ring, or another stated rule.
"""
import sys
from pathlib import Path

lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def rings(sectors, rmax):
    """A sheet of squares made of `sectors` quarter-planes round one middle point. A point is (sector, a, b) with
    a >= 1 along the sector's first edge and b >= 0 across it; (k, a, 0) lies on the edge shared with sector
    k - 1. Returns the number of points at each link-distance from the middle, and whether every link joins two
    different colors."""
    def norm(k, a, b):
        if a == 0 and b == 0:
            return ("mid",)
        if a == 0:                                        # on the far edge of sector k = first edge of sector k + 1
            return ((k + 1) % sectors, b, 0)
        return (k % sectors, a, b)

    def nbrs(p):
        if p == ("mid",):
            return [(k, 1, 0) for k in range(sectors)]
        k, a, b = p
        out = [norm(k, a + 1, b), norm(k, a - 1, b), norm(k, a, b + 1)]
        if b > 0:
            out.append(norm(k, a, b - 1))
        else:                                             # on the shared edge: the fourth neighbor is in sector k - 1
            out.append(((k - 1) % sectors, 1, a))
        return out

    dist = {("mid",): 0}
    front = [("mid",)]
    two_colored = True
    while front:
        nxt = []
        for p in front:
            for q in nbrs(p):
                if q not in dist:
                    if dist[p] < rmax:
                        dist[q] = dist[p] + 1
                        nxt.append(q)
                elif (dist[q] - dist[p]) % 2 == 0:
                    two_colored = False
        front = nxt
    counts = [sum(1 for v in dist.values() if v == r) for r in range(1, rmax)]
    degs = {len(set(nbrs(p))) for p, v in dist.items() if 0 < v < rmax - 1}
    return counts, two_colored, degs


def main():
    say("A look, 23 December 2026: rulers and links, on a sheet of squares (counting only)")
    say()
    rmax = 14
    ok = True
    res = {}
    for sectors, name in ((4, "flat sheet (four squares at the middle)"),
                          (3, "a quarter wedge taken out (three squares)"),
                          (5, "a quarter wedge put in (five squares)")):
        counts, colored, degs = rings(sectors, rmax)
        per = sorted({c / r for r, c in enumerate(counts, start=1)})
        res[sectors] = per
        say("R1. %-42s points at r links from the middle, r = 1..6: %s; that is %s times r at every r up to %d;"
            " links a point elsewhere: %s; every link joins the two colors: %s"
            % (name + ":", counts[:6], per, rmax - 1, sorted(degs), colored))
        ok &= per == [float(sectors)] and colored and degs == {4}
    say("R1 %s" % ("HELD" if ok else "FAILED"))
    say()
    say("R2. the way in is r links in all three; the way round at r links out is 4r, 3r, 5r. Way in over what the"
        " way round allows for: flat 1; wedge out %.4f; wedge in %.4f" % (4 / 3, 4 / 5))
    say("R2 %s" % ("HELD" if ok else "FAILED"))

    base = Path(__file__).parent / "out" / "rulers_and_links_look_2026-12-23"
    out_path = Path(str(base) + ".txt")
    k = 2
    while out_path.exists():                              # results are append-only: never overwrite an output
        out_path = Path(str(base) + "_run%d.txt" % k)
        k += 1
    out_path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out_path)


if __name__ == "__main__":
    sys.exit(main())
