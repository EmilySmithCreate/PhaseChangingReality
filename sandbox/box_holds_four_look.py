"""A look (sandbox; not registered; ours, unaudited): her lines of 2 January 2027 on what one box
holds, on growth two points at a time, and on the electron's curl and twist.

Her words (notebook, "antimatter is made where space opens; her picks for the count"):

    "a whole particle always has matter and antimatter components, the curl and uncurl that are made
    in equal proprtions as space expands. even an electron, the twist cancels part of the coil, so we
    know the coil is positive handed, which corresponds to the negative charge. -1/3,-1/3,-1/3 + 4/3
    curl = 1/3 positive curl, spin 1/2, spread on a wider area because no turnbacks, high charge per
    mass so a natural vessal for crystal magnetism."

    "one curl perhaps takes the space of one box. so all the other handed curl needs to become twist,
    so a single box can hold 4 diagonals instead of 2."

    "a box is the minimum growth area: 2 points are always added at a time, a black and a white,
    which forms its part of a new box."

Checks written before the first run (all exact):
  H1  a box of two cubes has four long diagonals, two joining points of one color and two joining
      points of the other
  H2  a box has twelve points, six of each color, and they split into six linked pairs of one black
      and one white; every link joins the two colors
  H3  her arithmetic: four thirds of curl less three thirds of twist leaves one third, which is one
      part on her ladder; an electron and its mirror image add to no curl and no twist
  H4  her inference, "the twist cancels part of the coil, so ... the coil is positive", applied to
      each curl in turn (ours, by her rule): a twist and the curl it cancels against have opposite
      signs. A hydrogen atom then holds two curls of each sign and twists that add to nothing; a
      proton alone holds two of one sign and one of the other
  H5  the record's electron, the triangle of three folds: no turn back, no tight turn, and no hand
      at any of its three ways on (so "positive handed" has no home on the triangle)
  H6  on her ladder a bare whole turn weighs sixteen parts (6.93 MeV, 13.6 times an electron's weight;
      corrected 2 January 2027 on the audit, this said "sixteen electrons"); holding four thirds of
      twist it weighs nothing

Added for run 2, on two later notes of hers the same day (run 1 kept, H1 to H6, all held):

    "The light's travel becomes loops, and that opens the box. ... a photon is half curl full spin
    ... (1/2 curl on the box diagonal) ... add/adjust rules. see if this sharpens or clarifies
    anything"

    "no loop of three steps fits in one cube the steps are compacted by the energy that cannot
    escape ther box."

  H7  a half curl on each of a box's four long diagonals is one whole curl on each color, a curl and
      an anti-curl; a half curl on two of them, one of each color, is half a curl of each
  H8  the electron's triangle spans two cubes along every axis; with every step at half its length it
      spans exactly one cube

Not checked here: spin, the spread of an electron, magnets. No diagonal is counted toward the ratio
of dark to ordinary; that is `dark_ordinary_count_look.py`.

Run: python -B sandbox/box_holds_four_look.py
"""
import itertools
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tape24 as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


def color(p):
    return sum(p) % 2


pts = list(itertools.product(range(3), range(2), range(2)))
long_diags = {frozenset((p, q)) for p in pts for q in pts
              if sorted(abs(a - b) for a, b in zip(p, q)) == [1, 1, 2]}
cols = sorted(color(next(iter(d))) for d in long_diags)
check("H1", len(long_diags) == 4 and cols == [0, 0, 1, 1] and all(len({color(p) for p in d}) == 1 for d in long_diags),
      f"{len(long_diags)} long diagonals; colors of their ends {cols}")

links = {frozenset((p, q)) for p in pts for q in pts if sum(abs(a - b) for a, b in zip(p, q)) == 1}
pairs = [frozenset(((x, 0, z), (x, 1, z))) for x in range(3) for z in range(2)]
covered = sorted(p for pr in pairs for p in pr)
check("H2", len(pts) == 12 and sum(color(p) == 0 for p in pts) == 6
      and all(len({color(p) for p in ln}) == 2 for ln in links)
      and all(pr in links for pr in pairs) and covered == sorted(pts),
      f"{len(pts)} points, {sum(color(p) == 0 for p in pts)} and {sum(color(p) == 1 for p in pts)}; "
      f"{len(links)} links, each joining the two colors; {len(pairs)} linked pairs cover every point once")

curl = F(4, 3)
twist_e = 3 * F(-1, 3)
left = curl + twist_e
parts = lambda t: (4 - t) ** 2  # noqa: E731  her ladder: a curl holding t thirds
mirror = (-curl) + (-twist_e)
check("H3", left == F(1, 3) and parts(3) == 1 and left + mirror == 0,
      f"4/3 + (-1/3 -1/3 -1/3) = {left}; (4 - 3) squared = {parts(3)} part; with the mirror image, {left + mirror}")

# her inference applied to each curl: the curl's sign is opposite to the sign of the twist it holds
twists = {"up": F(2, 3), "down": F(-1, 3), "electron": F(-1)}
curl_sign = {k: (-1 if v > 0 else 1) for k, v in twists.items()}
hydrogen = ["up", "up", "down", "electron"]
proton = ["up", "up", "down"]
h_signs = sorted(curl_sign[k] for k in hydrogen)
p_signs = sorted(curl_sign[k] for k in proton)
check("H4", h_signs == [-1, -1, 1, 1] and sum(twists[k] for k in hydrogen) == 0 and p_signs == [-1, -1, 1],
      f"curl signs in hydrogen {h_signs}, twists add to {sum(twists[k] for k in hydrogen)}; "
      f"in a proton alone {p_signs}, twists add to {sum(twists[k] for k in proton)}")

TRI = [(2, 1, 1), (-1, -2, 1), (-1, 1, -2)]
ways = [T.WAY[(TRI[i], TRI[(i + 1) % 3])] for i in range(3)]
dots = sorted({w[0] for w in ways})
hands = sorted({w[2] for w in ways})
tight_dots = sorted({T.WAY[(v, w)][0] for v in T.V for w in T.V if T.WAY[(v, w)][2] != 0})
check("H5", dots == [-3] and hands == [0] and -6 not in dots and -3 not in tight_dots,
      f"the triangle's three ways on: dots {dots} (a turn back is -6), hands {hands}; "
      f"the ways on that have a hand are at dots {tight_dots}")

PART_MEV = 0.4332
check("H6", parts(0) == 16 and parts(4) == 0 and parts(3) == 1,
      f"a bare whole turn {parts(0)} parts ({parts(0) * PART_MEV:.2f} MeV), an electron {parts(3)} part, "
      f"a curl holding four thirds {parts(4)} parts")

half = F(1, 2)
per_color = {c: sum(half for d in long_diags if color(next(iter(d))) == c) for c in (0, 1)}
two = {0: half, 1: half}
check("H7", per_color == {0: F(1), 1: F(1)} and two[0] + two[1] == 1,
      f"a half curl on each of the four: {per_color[0]} curl on one color and {per_color[1]} on the other; "
      f"on two, one of each color: {two[0]} and {two[1]}")


def span(points):
    return tuple(max(p[i] for p in points) - min(p[i] for p in points) for i in range(3))


corners = [(F(0), F(0), F(0))]
for s in TRI[:2]:
    corners.append(tuple(a + b for a, b in zip(corners[-1], s)))
halved = [tuple(c / 2 for c in p) for p in corners]
check("H8", span(corners) == (2, 2, 2) and span(halved) == (1, 1, 1),
      f"the triangle spans {tuple(int(x) for x in span(corners))}; at half length {tuple(int(x) for x in span(halved))}")

print(f"\n{sum(held)} of {len(held)} checks held")
