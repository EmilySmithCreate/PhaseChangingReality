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

*Corrected 27 December 2026 (the outside review of that date, 1.14 to 1.17; `RESULTS.md`, "Readings
corrected after scoring"; `docs/handoffs/REVIEW_RESPONSE_2026-12-27.md`).* The interpretation's second
sentence is narrower than written. The same reading of the **steady** wave's saved files also falls as one
over the distance squared (-1.97 to -2.14 from radius 24 up), because the ripples left by switching the
source on are still passing; the still field's slope, squared, falls as one over the distance to the
fourth. So the registered reading shows what a freely spreading ripple's slope does, and does not tell a
vibrating source from a steady one. It counts against one proposal (the slowing as the square of a ripple
the mass sends out) and not against swinging links in general. Also: the wave's edge holds the field at
zero and sends a little back; the walk's edge correction is an approximation taken from a continuous
problem.

## O188. T115: adding the arrows of versions whose wave numbers differ a little does not make a long wave that interferes (26 December 2026; entry written 27 December 2026)

Registered 26 December 2026 before any run (`PREREGISTRATION.md`, T115, the one home of the numbers).
Four configs, every one read; `results/t115_two_path_m*.csv`. Nothing random. This entry was owed under
rule 17 and was written after the outside review of 27 December pointed out that it was missing.

**Exact** (sums over whole cycles; the algebra is in the review, 1.4, and was checked there by hand). For
two versions with wave numbers 1 and 1 - 2/m, every term that comes from the two routes together has a
fine spacing; the slow term is each route's own pulses, added. The reading at the slow pulse's spacing is
cos(4 pi s) at an offset of s slow pulses: 1, 0.7071, 0, -0.7071, -1 at the five offsets, at m = 10, 20,
40 and the held-out 80. Word: DEPENDS ON DISTANCE. The held-out size was settled by the same algebra, so
it checks the arithmetic and not a claim about size.

**Ours, a stand-in:** how the versions are out of step (wave numbers evenly spaced from 1 - 2/m to 1).
No words of hers for this were found in the record. Her "Yes it will" (26 December) answered whether her
arrow rule will reproduce red light's stripes, not this stand-in.

**Interpretation (ours, unverified).** A still crowd of versions that differ only in a fixed rate of
turning along the route gives no slow stripes between two routes. Not tested: versions that differ in
route, in the direction of their arrows, in time (a packet), or that act on each other (the review, 2.3,
lists nine readings).

**Status:** Exact for the stand-in (ours); interpretation Ours, unverified.

## O189. T116: the second arrow rule carries a long wave through two openings on the box web; near the shortest wave it does not (26 December 2026; entry written 27 December 2026)

Registered 26 December 2026 before any registered run (`PREREGISTRATION.md`, T116, the one home of the
numbers; what was looked at beforehand is listed there). Eight configs, every one read;
`results/t116_slits_*.csv`. Nothing random. Entry owed under rule 17, written after the review.

**Measured** (exact arithmetic on a slab two layers thin; the readings are fitted numbers). STANDARD AT THE
WAVE'S OWN LENGTH at the control (the published node on the cube edges, a wave of 24) and at the four
scored settings on the box web (16, 24, 32 along a cube edge; 24 along a face diagonal); the nearest
screen at 16 reads 0.920. At 8: MIXED along a cube edge, DEPENDS ON DISTANCE along a face diagonal.

**Exact, added 27 December 2026** (the review, 1.1 and 1.12; rerun, `sandbox/review_checks_dec27_look.py`,
X1 and X2). The rule's two crosswise waves, followed from long waves down: along a cube edge and a face
diagonal a packet's speed falls from 1.22 cube edges a tick to 0.95 and 1.03 at a wave of 8 and to 0.62
and 0.56 at 4 root 3. Along a cube's long diagonal it falls to zero at 7.008 cube edges and is negative
below (-0.87 at 4 root 3). A wall with no opening sends back 0.4 to 2.8 % of the sheet.

**A look of the same day, later, after the published rules were read** (not a result; rule 16;
`sandbox/neighbors_discrete_light_look.py`, `docs/reading/notes/2026-12-27_neighbors_discrete_light_rules.md`).
The stall is not special to the long diagonal. On the box web the packet's speed reaches zero at waves of
6.466, 6.702 and 7.008 cube edges along a cube edge, a face diagonal and the long diagonal, which is 2.64,
2.74 and 2.86 box links. The published node on cube edges, whose printed dispersion relation (Trenkić 1995,
eq. 7.22) our cube-web tick reproduces to rounding (now a test), stalls at 2.31 links in its worst
direction. So the stall is the ordinary cutoff of a rule of this kind, and it sits near 7 cube edges
because a box link is 2.449 cube edges long. At 4 root 3 the published node carries a packet forward at
96 to 100 % of its long-wave speed in all three directions; so does our rule on the face and
long-diagonal webs (84 to 96 %); only the box web fails there. *Theory's structure.*

**Ours:** the rule (a candidate; on the cube edges the published symmetrical condensed node), the wall,
the border, the slab, the openings, the screens, the reader. Her prediction was *inferred* and rests on
an answer to an earlier question; hers to confirm.

**Interpretation (ours, unverified).** Supplied with a long wave, the candidate rule on her lane behaves
as light does at two openings. It does not make the long wave, and along the one direction her
three-step winding goes round it cannot carry a forward packet at the length that winding gives.

**Status:** Measured and Exact as marked (ours); interpretation Ours, unverified.
