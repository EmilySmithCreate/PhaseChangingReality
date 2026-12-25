# Assumptions and observations

Entries made in this repository from 4 November 2026 on. Q1 to Q28 and O1 to O186 are in the archive's `ASSUMPTIONS.md` (O186 is reserved there for T101 Amendment 1). Numbering continues from Q29 and O187. Each assumption has a source or is marked Ours, with a status: Sourced / Calibrated / Ours / Unverified.

## O187. T113: on the web of face diagonals a steadily fed wave rule gives one over the distance and a fixed speed; a turning walk is too slow; a sent-out ripple's slope squared falls as one over the distance squared (25 December 2026)

**Home of the numbers:** `PREREGISTRATION.md`, T113 (registered 24 December 2026 before any run; its
readings and its closing reading of 25 December). 24 runs, every one read; results
`results/t113_*.csv` with their `.meta.json` (radii 16 to 48 on the laptop, 64 and 96 in the cloud).
Nothing in the rules is random, so there are no seeds.

**Measured** (the rules are exact arithmetic on the web's points inside a ball; the falloff and arrival are
the registered least-squares slopes). At the held-out radius 96, all eleven numbers written beforehand
landed inside their ranges and all six words read as written:
- the ordinary wave rule fed steadily at one point: falloff slope -0.991 (ONE OVER DISTANCE), arrival slope
  0.960 (AT A FIXED SPEED), d times the height 0.198 against 0.199 by hand;
- the same rule fed by a vibration, read for the square of its slope: -2.035 (LIKE A LAMP);
- a walk that forgets its heading every tick, and one that forgets it one tick in four: falloff -0.996 and
  -1.024 (ONE OVER DISTANCE), arrival slopes 1.617 and 1.654 (OTHER).

**Failed, ours:** the walks' arrival was written by hand as SPREADS SLOWLY (slope near 2) and read OTHER in
twelve runs of twelve. A sandbox look (`sandbox/walk_arrival_edge_look.py`) attributes most of the miss to
the ball's swallowing edge; that replacement is not promoted.

**Interpretation (ours, unverified).** Her stable field with a change that goes out at light's speed is
what a wave rule's height does on her web. The share of slowing from her swinging ropes cannot be the
square of a ripple that the mass itself sends out: that falls as one over the distance squared, and the
measured slowing falls as one over the distance.

**Not shown.** The wave rule is neither the toy's energy nor her rule. Nothing here says why a mass would
feed it, gives the six lengths at a point, or wires the web near a mass. Her prediction for this test was
*inferred* from her words before any run; she confirmed it as hers on 25 December 2026, after the readings
("Yes that should be registered hypothesis.").

**Status:** Measured (ours); interpretation Ours, unverified.
