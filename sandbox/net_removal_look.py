"""A look (sandbox, rule 16), 23 December 2026: where is the NET of the collapse, in Einstein's space round a mass?

Her words (notebook, 23 December, later), answering "Does the collapse take links from around the mass, leaving the
way in unchanged?": "it takes links in a distribution thruogh the mass that nets to what we see in macro/wave
reality".

What is computed. Einstein's space at a moment of rest, round any ball-shaped spread of mass (general knowledge, to
verify): dl^2 = dr^2 / (1 - 2 m(r) / r) + r^2 (d theta^2 + sin^2 theta d phi^2), where m(r) is the mass inside
radius r (as a length, G M / c^2). Its curvature number R at a place is the net missing angle there, all directions
added (in Regge's blocks: the missing angles round the links at that place, each weighted by its link's length).
Positive R = space taken away on balance; zero = as much added one way as taken another.

EXPECTATIONS, written before computing:
  E1. R = 4 m'(r) / r^2 exactly: the net at a place is set by the mass AT that place and nothing else.
      With m' = 4 pi r^2 x density this is R = 16 pi x density.
  E2. Outside the mass (m constant) R = 0 exactly, although space there is not flat: its three separate curvatures
      are -2m/r^3 (in the two planes holding the way in) and... to be read from the run; they must add to zero.
  E3. So in Einstein's theory the net removal is distributed through the mass, in proportion to how much mass is
      at each place, and outside the kinks are a pattern that nets to nothing at every point.
"""
from pathlib import Path

import sympy as sp

OUT = Path(__file__).parent / "out" / "net_removal_look_2026-12-23.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


r, th, ph, M = sp.symbols("r theta phi M", positive=True)
m = sp.Function("m")(r)
X = [r, th, ph]


def curvature(g):
    gi = g.inv()
    n = 3
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            e = 0
            for a in range(n):
                e += sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
                for d in range(n):
                    e += G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a]
            Ric[b, c] = sp.simplify(e)
    R = sp.simplify(sum(gi[i, j] * Ric[i, j] for i in range(n) for j in range(n)))
    # curvature of each plane (in 3 dimensions): K(plane across direction i) = R/2 - Ric(i,i)/g(i,i)
    K = [sp.simplify(R / 2 - Ric[i, i] / g[i, i]) for i in range(n)]
    return R, K


say("A look, 23 December 2026: where the net of the collapse sits, in Einstein's space at a moment of rest")
g = sp.diag(1 / (1 - 2 * m / r), r**2, r**2 * sp.sin(th)**2)
R, K = curvature(g)
say("E1. net missing angle at a place, R = %s" % R)
e1 = sp.simplify(R - 4 * sp.diff(m, r) / r**2) == 0
say("    against 4 m'(r) / r^2: %s" % ("HELD" if e1 else "FAILED"))
say()
g0 = g.subs(m, M)
R0, K0 = curvature(g0)
say("E2. outside the mass (m constant = M): R = %s" % R0)
say("    the plane across the way in (the sphere's own surface):  %s" % K0[0])
say("    each of the two planes that hold the way in:              %s, %s" % (K0[1], K0[2]))
say("    their sum: %s" % sp.simplify(sum(K0)))
e2 = R0 == 0 and sp.simplify(sum(K0)) == 0 and K0[0] != 0
say("    %s (not flat, and nets to zero at every point)" % ("HELD" if e2 else "FAILED"))
say()
rho = sp.symbols("rho", positive=True)
Rin = sp.simplify(R.subs(sp.Derivative(m, r), 4 * sp.pi * r**2 * rho).doit())
say("E3. inside, with m' = 4 pi r^2 x density: R = %s" % Rin)

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
