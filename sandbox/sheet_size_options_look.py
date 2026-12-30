"""Sandbox look (25 December 2026): which sizes of the sheet of stores give the ratios we know?

Her question (notebook first, 25 December): "we have a few ratios we know can we turn that into a set of
options for the size of the 2d Klein bottle and draw what that might look like."

Arithmetic only; nothing is simulated and nothing is random. A look: it can kill but not crown (rule 16).

THE PICTURE BEING COUNTED (the story version's, hers). A sheet of stores in rows. When the burp opens room
every store comes apart and its strips cancel into light, except one unmatched row, which is the surplus of
matter. Write D for the number of rows that turn to light for each unmatched row, and k for the number of
particles of light one store ends as, for each particle of matter one store's place in the unmatched row
ends as. Then (matter) / (light) = 1 / (D k).

INPUTS. Each is general knowledge, to verify, unless marked.
  eta      6.1e-10   particles of ordinary matter for each particle of old light (Planck satellite, 2018)
  n_gamma  4.11e8    particles of old light in a cubic meter today
  r_obs    4.40e26   meters, the radius of the part of the universe we can see (46.5 billion light years)
  lumps    1e-5      the strength of the early lumps (the story's number; "one part in a hundred thousand")
  m_sun    1.19e57   proton masses in one solar mass
  bh_max   1e11      solar masses, about the heaviest black hole reported
  bh_count 4e19      black holes of a star's mass in the part we can see (one published estimate, 2022);
                     her "say there are 100 trillion" is 1e14
  A store weighs about a proton: hers, 6 November 2026, a calibration and not a prediction (HYPOTHESIS.md).

EXPECTATIONS, written before the script was run (by hand):
  E1  The part of the universe we can see holds about 1e80 particles of matter and about 1.5e89 of light.
  E2  The round sheet of 5 November (edge row over area = eta) is about 3e9 stores in radius at k = 1 and
      its edge holds about 2e10 stores: the right share, and about 1e70 times too little matter.
  E3  Any shape with the right share and the right amount needs about 1.5e89 / k stores. At a proton's
      weight each that is about 1e21 / k times the heaviest black hole; the matter alone is about 1e12
      times it, whatever k is.
  E4  If the joins between zippers carry the surplus and the joins are 1e5 stores apart (her lumps number
      read as a spacing), the share comes out right only if k is about 3e4.
  E5  Her one-store universe (two curls, the bond 5e8 times the curls) holds about 1e9 units of energy
      against about 1e89 needed: about 80 powers of ten short, as she says ("seems like not enough").

Usage: python sandbox/sheet_size_options_look.py   (prints; writes sandbox/out/sheet_size_options_look_run1.txt)

CORRECTION, 27 December 2026 (the outside review of that date, 1.22 to 1.24;
docs/handoffs/REVIEW_RESPONSE_2026-12-27.md). Three things in E3 and E5 are wrong or say too much. The code
below is as run and its saved output stands as printed; read it with these.
  1. E3's "stores" is n_light / k, which counts only the stores that end as light. By this file's own
     picture (one store for each place in the unmatched row) the total is n_light / k + n_matter. At k = 1
     the difference is nothing; at k = 1e9, a row the script prints, the total is 61 % more than printed
     (8.95e79 beside 1.47e80; by hand).
  2. The last line of E3, "stores needed to fit inside the heaviest hole at a proton each: k at least
     1.2e21", is false under this file's own fixed weight of a proton a store: the unmatched row alone is
     7.5e11 times the heaviest hole whatever k is, as E1 prints and as the expectation E3 above already
     said. No k fits the budget.
  3. E5's "short by a factor 1.5e80 in energy" divides a COUNT of particles of light by an amount of energy
     in curl units. Nothing here turns one into the other: a count of light gives an energy only with the
     energy of each particle at a stated time. So "about 80 powers of ten short" stands for the matter (a
     count against a count, 4.5e79) and is not shown for the light. The round sheet (E2) and the zipper
     cells (E4) also leave the unmatched part out of their totals, and E4 solves for k after taking the
     cell width from the lumps number: a number solved for, not found.
The inputs from the sky were checked against sources by the reviewer (its 1.24; not opened by us, to
verify): all reasonable as rounded figures; 1e11 solar masses is a generous scale, not a measured record;
and the lumps number is a measured contrast of temperature, which cannot be read directly as a spacing of
seams. Checked here by reading the code and the saved output, and the 61 % by hand.
"""
import math
import sys
from pathlib import Path

ETA = 6.1e-10
N_GAMMA = 4.11e8
R_OBS = 4.40e26
LUMPS = 1e-5
M_SUN = 1.19e57
BH_MAX = 1e11
BH_COUNT = 4e19

out = []


def say(s=""):
    out.append(s)
    print(s)


vol = 4.0 / 3.0 * math.pi * R_OBS ** 3
n_light = N_GAMMA * vol
n_matter = ETA * n_light
say("E1  the part we can see: volume %.2e m^3, light %.2e particles, matter %.2e particles" % (vol, n_light, n_matter))
say("    matter alone, at a proton each: %.2e solar masses = %.1e times the heaviest black hole" % (
    n_matter / M_SUN, n_matter / M_SUN / BH_MAX))
say("    D x k = 1 / eta = %.3e" % (1 / ETA))
say()

say("E2  the round sheet (edge row / area = 2 / (R k) = eta):")
for k in (1.0, 1e3, 3.3e4):
    R = 2.0 / (ETA * k)
    edge = 2 * math.pi * R
    area = math.pi * R * R
    say("    k = %-8.3g radius %.2e stores, edge %.2e, sheet %.2e stores; matter short by a factor %.1e" % (
        k, R, edge, area, n_matter / edge))
say()

say("E3  any shape with the right share AND the right amount (matter = %.1e units):" % n_matter)
for k in (1.0, 1e3, 3.3e4, 1e9):
    stores = n_light / k
    D = 1.0 / (ETA * k)
    say("    k = %-8.3g rows deep D = %.2e; stores %.2e; at a proton each %.2e solar masses = %.1e x heaviest hole; "
        "ribbon: %.1e long x %.1e deep (long/deep = %.0e)" % (
            k, D, stores, stores / M_SUN, stores / M_SUN / BH_MAX, n_matter, D, n_matter / D))
say("    stores needed to fit inside the heaviest hole at a proton each: k at least %.1e" % (n_light / (BH_MAX * M_SUN)))
say()

say("E4  a sheet tiled by zipper cells s stores across, each join one unmatched row (2 s of row to a cell of s^2):")
say("    share = 2 / (s k).  With s = 1 / lumps = %.0e: k = %.3e" % (1 / LUMPS, 2 * LUMPS / ETA))
s = 1 / LUMPS
kk = 2 * LUMPS / ETA
cells = n_matter / (2 * s)
say("    cells %.2e, stores %.2e, light %.2e (check against %.2e)" % (cells, cells * s * s, cells * s * s * kk, n_light))
say("    with k = 1 instead: cells are s = %.2e across" % (2 / ETA))
say()

say("E5  her one-store universe: 2 curls + a bond of 5e8 x the curls = %.1e units; needed %.1e of light and %.1e of matter"
    % (2 + 2 * 5e8, n_light, n_matter))
say("    short by a factor %.1e in energy and %.1e in matter" % (n_light / (2 + 2 * 5e8), n_matter / 2))
say("    one universe like the part we see from EVERY black hole: %.0e holes (published estimate) or 1e14 (hers)" % BH_COUNT)
say()

say("Beside: 12 cubes of flat space, counted per cube as in HYPOTHESIS.md (3 edges, 6 face diagonals, 4 body")
say("    diagonals, 12 box diagonals a cube, shared faces counted once): %d edges, %d face diagonals, %d body," % (36, 72, 48))
say("    %d box diagonals. Her '72 side diagonals' is the face diagonals of 12 cubes." % 144)

dest = Path(__file__).resolve().parent / "out" / "sheet_size_options_look_run1.txt"
if dest.exists():
    sys.exit("refusing to overwrite " + str(dest))
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(("\n".join(out) + "\n").encode("utf-8"))
