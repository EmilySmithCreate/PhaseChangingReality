"""If three thirds of twist cancel a curl, and not four: what changes, and why. A look (sandbox).

Her words of 2 January 2027 (as typed):
  "if a 3/3  twist cancels a curl, how does that change things? and why?"
  "(instead of the 4/3 we have been working with)"

Ours, unaudited, exploratory. It can stop an idea; it cannot crown one (rule 16). Whole numbers and
fractions; the lattice is read from `tape24.py`, her 24 ways on.

Her ladder as it stands (`HYPOTHESIS.md`): a full curl is four thirds of twist; a curl holding t
thirds weighs (4 - t) squared parts: 16, 9, 4, 1, 0 for a bare coil, a down, an up, an electron, a
neutrino; one part is the electron's leftover curl, 0.4332 MeV if 18 in 100 of an electron's weight
is its charge (that split is ours). Earlier the same day (`fourth_third_look.py`): if a curl is three
thirds of turn and a fourth third of holding energy on the curl's side, that ladder comes back rung
for rung. This look takes the third reading: a curl is worth three thirds and there is no fourth
anywhere, the rule of weight (the square of what is left) kept as it is.

Published numbers used
  electron: weight 0.51099895 MeV, spin one half
  up and down quarks (Particle Data Group, light quarks, 2024 edition, seen in summary 2 January
      2027): up over down 0.462 give or take 0.020; up 2.16 and down 4.70 MeV, each give or take
      0.07, at the usual convention (a scale of 2 GeV). The two weights depend on that convention;
      their ratio does not. They are fitted inside print's theory, not weighed directly.
  neutron less proton: 1.2933 MeV

Settings run, all reported (rule 3): a curl worth 3, 4 or 5 thirds; weight as the first, second or
third power of what is left; one part as 0.4332 MeV and as the electron's whole weight.

Checks, written before the run
  H1  the ladder with a curl worth three thirds: 9, 4, 1, 0 for a bare coil, a down, an up, an
      electron; a curl holding four thirds has more twist than curl, so the neutrino has no rung
  H2  what does not use the number: the charges (thirds of twist) of a proton, a neutron and an
      electron are +1, 0, -1 whichever a curl is worth; closing as tape is the lattice's and takes
      no worth of a curl
  H3  the electron: three thirds leave nothing of a curl of three, so no weight by the ladder and
      nothing left over for its spin by her line "1/3 remains for spin"; both are measured; and one
      part, the ladder's unit, is the electron's leftover curl, which would be nothing
  H4  a neutrino: no charge needs as many thirds one way as the other; no such pair adds to three;
      one each way leaves one third, the up's rung; two each way is four on a curl of three
  H5  down over up: 9/4 on four thirds, 4 on three thirds; print's is 2.07 to 2.26; of the nine
      neighbors (worth 3, 4, 5; power 1, 2, 3) count how many fall inside, and say which
  H6  in parts: a proton's three curls 17 against 6, a neutron's 22 against 9, neutron less proton
      5 against 3; in MeV only the four-thirds ladder has a unit, and both settings of it are given
  H7  exact, on the lattice: three tight turns along a corner line are one whole turn, and three
      thirds of twist are one whole turn; four thirds are a whole turn and a third over

usage: python -B sandbox/three_thirds_look.py
"""
from __future__ import annotations

import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

M_E = 0.51099895
PART = 6.9315 / 16           # MeV, the page's part
UP_OVER_DOWN = (0.462, 0.020)
UP, DOWN = (2.16, 0.07), (4.70, 0.07)
N_LESS_P = 1.2933
THIRDS = {"bare coil": 0, "down": 1, "up": 2, "electron": 3}

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}  {text}")


def rung(worth, t, power=2):
    return abs(worth - t) ** power


# H1
three = {k: rung(3, t) for k, t in THIRDS.items()}
four = {k: rung(4, t) for k, t in THIRDS.items()}
check("H1", list(three.values()) == [9, 4, 1, 0] and list(four.values()) == [16, 9, 4, 1],
      f"three thirds: {three}; four thirds: {four} and a neutrino 0; on three, four thirds of twist is"
      + " one more than the curl holds")

# H2
twist = {"up": 2, "down": -1, "electron": -3}
charges = {"proton": F(2 * twist["up"] + twist["down"], 3), "neutron": F(twist["up"] + 2 * twist["down"], 3),
           "electron": F(twist["electron"], 3)}
check("H2", charges == {"proton": 1, "neutron": 0, "electron": -1},
      f"charges from thirds of twist alone: {', '.join(f'{k} {v}' for k, v in charges.items())}")

# H3
check("H3", three["electron"] == 0 and four["electron"] == 1 and M_E > 0,
      f"an electron's leftover curl: {3 - 3} of three (weight {three['electron']} parts) against {4 - 3}"
      + f" of four ({four['electron']} part); measured weight {M_E} MeV and a half spin")

# H4
pairs_three = [(p, m) for p in range(4) for m in range(4) if p == m and p + m == 3]
pairs_four = [(p, m) for p in range(5) for m in range(5) if p == m and p + m == 4]
check("H4", pairs_three == [] and pairs_four == [(2, 2)] and rung(3, 2) == three["up"],
      f"equal thirds each way adding to three: {pairs_three or 'none'}; to four: {pairs_four}; one each"
      + f" way on a curl of three leaves {3 - 2} third, weight {rung(3, 2)} part, the up's rung")

# H5
lo, hi = 1 / (UP_OVER_DOWN[0] + UP_OVER_DOWN[1]), 1 / (UP_OVER_DOWN[0] - UP_OVER_DOWN[1])
table = {(w, p): F(rung(w, 1, p), rung(w, 2, p)) for w in (3, 4, 5) for p in (1, 2, 3)}
inside = [k for k, v in table.items() if lo <= v <= hi]
check("H5", table[(4, 2)] == F(9, 4) and table[(3, 2)] == 4 and inside == [(4, 2)],
      f"print's down over up: {1 / UP_OVER_DOWN[0]:.3f}, range {lo:.3f} to {hi:.3f}; the nine neighbors "
      + "(worth, power): " + ", ".join(f"({w},{p}) {float(v):.3f}" for (w, p), v in table.items())
      + f"; inside: {inside}")

# H6
def curls(ladder, names):
    return sum(ladder[n] for n in names)


p4, n4 = curls(four, ["up", "up", "down"]), curls(four, ["up", "down", "down"])
p3, n3 = curls(three, ["up", "up", "down"]), curls(three, ["up", "down", "down"])
lines = []
for label, part in (("0.4332 MeV", PART), ("the electron's whole weight", M_E)):
    lines.append(f"one part {label}: up {4 * part:.2f}, down {9 * part:.2f} MeV (print {UP[0]} and {DOWN[0]},"
                 + f" each give or take {UP[1]}, at its usual convention); neutron less proton by curls"
                 + f" {5 * part:.2f} MeV (measured {N_LESS_P}, which also holds the cost of the charge)")
check("H6", (p4, n4, n4 - p4) == (17, 22, 5) and (p3, n3, n3 - p3) == (6, 9, 3),
      f"four thirds: proton {p4}, neutron {n4}, difference {n4 - p4} parts ({F(p4, 16)} of a bare coil);"
      + f" three thirds: proton {p3}, neutron {n3}, difference {n3 - p3} parts ({F(p3, 9)} of a bare coil). "
      + " ".join(lines) + " On three thirds no unit is left to turn parts into MeV.")

# H7
coil = [(2, 1, 1), (1, 2, 1), (1, 1, 2)]
turn = ((0, 0, 1), (1, 0, 0), (0, 1, 0))            # a third of a turn about the corner line (1, 1, 1)
cube = T.matmul(turn, T.matmul(turn, turn))
ok7 = (all(v in T.V for v in coil) and all(T.apply(turn, coil[i]) == coil[(i + 1) % 3] for i in range(3))
       and all(T.dot(coil[i], coil[(i + 1) % 3]) == 5 for i in range(3)) and cube == T.IDENT
       and turn in T.ROTS and 3 * F(1, 3) == 1 and 4 * F(1, 3) - 1 == F(1, 3))
check("H7", ok7, "the three steps (2,1,1), (1,2,1), (1,1,2) go one to the next by a third of a turn about"
      + " the corner line, each a tight turn, and three bring the cube back; three thirds of twist are one"
      + " whole turn, four are one and a third")

print(f"\n{sum(held)} of {len(held)} checks held")
