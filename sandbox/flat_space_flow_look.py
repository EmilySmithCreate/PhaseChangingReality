"""A look (sandbox, rule 16), 22 December 2026: the nearest published picture in which space stays flat and
gravity is all in space being taken away near the mass. What rate of removal does it need, and is it her 1/d?

Her words (notebook, 22 December): "The links don't bend, they join at a different angle"; the share of collapse
at a distance follows 1/d; "Further out the effect is fewer new lines of space starting"; "I don't think length
has a cost except time moves slower?"

The published picture (general knowledge, to verify: Gullstrand 1922 and Painleve 1921 for the form of the metric;
Hamilton and Lisle, "The river model of black holes", 2004/2008, for the reading): around a mass, space at one
moment is exactly flat, and space itself flows inward at speed v(r); everything in it is carried along. In symbols
(c = 1, G = 1)   ds^2 = -dt^2 + (dr + v dt)^2 + r^2 (d theta^2 + sin^2 theta d phi^2).
The flow has to be fed: the share of space taken away each moment at a place is the flow's net inflow there,
s(r) = (1 / r^2) d(r^2 v) / dr.

EXPECTATIONS, written before computing:
  E1. With v = sqrt(2 M / r), every part of Einstein's equation for empty space holds exactly (all ten numbers of
      the Ricci tensor are zero), while the space at one moment is flat by the form of the metric. So "nothing
      bends" in space can be exactly true and every measured number of Einstein's (light's bending included)
      still comes out.
  E2. The share of space taken away each moment is then s = (3/2) sqrt(2 M) / r^(3/2): it falls as 1/d^1.5, not
      as 1/d. What does fall as 1/d is the clock's slowing, v^2 / 2 = M / r.
  E3. With her 1/d read as the share taken away each moment, s = C / r, the steady flow is v = C/2 + K / r^2, and
      empty space's equation fails for every C and K except C = K = 0 (no flow, no gravity). The pull on a body
      at rest, d(v^2 / 2) / dr, then has no inverse-square part: it is zero for K = 0.
  E4. Among shares of the form s = A / r^p only p = 3/2 gives empty space's equation.

Kinds: E1 to E4 are exact algebra on the published form. That the form describes her web is NOT tested here; it
is the nearest published model, ours to name, hers to take or leave.
"""
import sys
from pathlib import Path

import sympy as sp

OUT = Path(__file__).parent / "out" / "flat_space_flow_look_2026-12-22.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


t, r, th, ph = sp.symbols("t r theta phi", positive=True)
M, C, K, A, p = sp.symbols("M C K A p", positive=True)
X = [t, r, th, ph]


def ricci(v):
    g = sp.Matrix([[-(1 - v**2), v, 0, 0],
                   [v, 1, 0, 0],
                   [0, 0, r**2, 0],
                   [0, 0, 0, r**2 * sp.sin(th)**2]])
    gi = g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
               for d in range(4)) / 2 for c in range(4)] for b in range(4)] for a in range(4)]
    R = sp.zeros(4, 4)
    for b in range(4):
        for c in range(4):
            e = 0
            for a in range(4):
                e += sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
                for d in range(4):
                    e += G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a]
            R[b, c] = sp.simplify(e)
    return R


def share(v):
    return sp.simplify(sp.diff(r**2 * v, r) / r**2)


say("A look, 22 December 2026: flat space flowing into a mass (the published river picture) against her 1/d")
say()

# E1
v1 = sp.sqrt(2 * M / r)
R1 = ricci(v1)
z1 = all(sp.simplify(R1[i, j]) == 0 for i in range(4) for j in range(4))
say("E1. v = sqrt(2M/r): all ten numbers of the Ricci tensor are zero: %s" % z1)
say("    the space at one moment (dt = 0) is dr^2 + r^2 (...): flat, by the form")
say("    E1 %s" % ("HELD" if z1 else "FAILED"))
say()

# E2
s1 = share(v1)
say("E2. share of space taken away each moment, (1/r^2) d(r^2 v)/dr = %s" % s1)
ratio = sp.simplify(s1 / (sp.Rational(3, 2) * sp.sqrt(2 * M) / r**sp.Rational(3, 2)))
say("    against (3/2) sqrt(2M) / r^(3/2): ratio %s" % ratio)
say("    clock's slowing v^2/2 = %s" % sp.simplify(v1**2 / 2))
say("    pull on a body at rest d(v^2/2)/dr = %s (size M / r^2: Newton's)" % sp.simplify(sp.diff(v1**2 / 2, r)))
say("    E2 %s" % ("HELD" if ratio == 1 else "FAILED"))
say()

# E3
f = sp.Function("f")
sol = sp.dsolve(sp.Eq(sp.diff(r**2 * f(r), r) / r**2, C / r), f(r))
say("E3. share C / r each moment: the steady flow is %s" % sol)
v3 = C / 2 + K / r**2
say("    check: share of v = C/2 + K/r^2 is %s" % share(v3))
R3 = ricci(v3)
nz = {(i, j): sp.factor(sp.simplify(R3[i, j])) for i in range(4) for j in range(i, 4) if sp.simplify(R3[i, j]) != 0}
for k_, e in nz.items():
    say("    Ricci %s = %s" % (k_, e))
both = sp.solve([sp.numer(sp.together(e)) for e in nz.values()], [C, K], dict=True)
say("    values of C and K at which all vanish for every r: checking coefficient by coefficient")
coeffs = []
for e in nz.values():
    num = sp.expand(sp.numer(sp.together(e)))
    coeffs += [c_ for c_ in sp.Poly(num, r).coeffs()]
sols = sp.solve(coeffs, [C, K], dict=True)
say("    solutions (C and K taken as any real numbers): %s" % sp.solve([c_.subs({C: sp.Symbol('c'), K: sp.Symbol('k')}) for c_ in coeffs], [sp.Symbol('c'), sp.Symbol('k')], dict=True))
pull3 = sp.simplify(sp.diff(v3**2 / 2, r))
say("    pull on a body at rest: %s ; with K = 0: %s" % (sp.factor(pull3), pull3.subs(K, 0)))
say("    its parts fall as 1/r^3 and 1/r^5: no inverse-square part")
e3 = len(nz) > 0 and pull3.subs(K, 0) == 0
say("    E3 %s" % ("HELD" if e3 else "FAILED"))
say()

# E4
q = sp.symbols("q", real=True)
v4 = A * r**q           # share = A (q + 2) r^(q - 1); a power-law share A' / r^p has q = 1 - p
say("E4. flows v = A r^q (share falls as 1/r^(1-q)):")
held4 = True
for qq in [sp.Rational(-1, 2), 0, sp.Rational(-1, 4), sp.Rational(-3, 4), -1, sp.Rational(-3, 2)]:
    R4 = ricci(A * r**qq)
    zero = all(sp.simplify(R4[i, j]) == 0 for i in range(4) for j in range(4))
    say("    q = %5s  share falls as 1/r^%s : empty space's equation holds: %s" % (qq, 1 - qq, zero))
    if zero != (qq == sp.Rational(-1, 2)):
        held4 = False
Rq = ricci(v4)
e_tt = sp.simplify(Rq[1, 1])
say("    general q: Ricci (r, r) = %s ; zero for q in %s" % (sp.factor(e_tt), sp.solve(sp.numer(sp.together(e_tt)), q)))
say("    E4 %s" % ("HELD" if held4 else "FAILED"))
say()
say("Reading. In the published flat-space picture the share of space taken away each moment falls as 1/d^1.5; the")
say("clock's slowing and the flow's speed squared fall as 1/d. Her 1/d is right as the second and gives no pull")
say("as the first.")

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
