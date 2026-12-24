# Numbers on the links: a structure for her web in three directions. A design brief for the owner's decision

**Why this exists.** The owner wrote on 23 December 2026: *"proceed with the runs and try to get closer to a toy
structure that can describe this and match rules."* Until that day every clock, ruler and fall in the record was on
a line. This page sets out one structure on her web in three directions, what in it matches which of her rules,
what does not, and what is hers to decide. Everything here is sandbox work (`sandbox/LOG.md`): it can kill but not
crown. Nothing is in `src/`, nothing is registered, and nothing enters `HYPOTHESIS.md` without her word.

Kinds are labeled: **exact** (follows from the rule, checked to rounding), **run** (a sandbox look, expectations
written first), **published**, **ours** (unverified by any physicist), **hers**.

**Audited the same day** by a fresh session of another model (rule 22): `docs/handoffs/AUDIT_2026-12-23.md`, as
received, with our response. This page was corrected in place for all 19 of its findings. What was added after
the audit (light passing the release; the second arrow rule, in place, and its mover; the chain's third run;
the ring with a back-turn) was read by a second fresh reader the same day (the same file, second part: ten
findings, corrected in place here). Only `network_hand_fall_look.py` and `network_squeeze_look.py` came after both and are unaudited.

**Words used on this page.** *Sub-tick*: the smallest step of time in a run. *Back-turn* (θ): how far a number is
turned each time it is sent back along its own link; none for a wave, some for matter. *Beat* (w): how fast a
pattern's numbers turn, for each tick; a thing at rest still beats, and that beat is its clock. *Wave number*
(k): how fast a wave's pattern changes from place to place; a long wave has a small wave number. *Traveling
pattern*: a pattern of the numbers at a point that moves on as a wave; the others stay where they are.
*Lossless*: the sum of the squared sizes of all the numbers never changes. *Scattering matrix*: the published
name for a point's rule, the table that turns the arriving numbers into the leaving ones. *Klein-Gordon
equation*: the published wave equation for a thing with a rest beat; for long waves the rule here becomes it.
*θ / tan θ*: a factor a little under 1 that a mover's fall carries (0.987 at θ = 0.2). *Spurious*: the
engineers' word for patterns the mesh allows and the thing modeled does not have. *By hand*: worked out by
algebra before the run, not read from the run. *Crosswise* and *lengthwise*: pointing across the wave's path,
or along it.

## Current definitions (rule 20: each changes only after its named test, or by her word)

| | Definition | Whose | Its test |
|---|---|---|---|
| D1 | A number sits on every link for each of the two directions of travel along it. | published (the scattering walk of Hillery, Bergou and Feldman 2003; the transmission-line mesh) | N5, run |
| D2 | At a point with d links the d numbers arriving, a, become the d leaving, b = S a, with S = cos θ (2/d) J − e^{iθ} F. J feeds every departure alike; F sends a number straight back along its own link. | published (de Toro Arias and Vanneste 1997, with their "node current" left out); we wrote it down from the line's rule of the same day and found the paper afterwards | N1, N2, run |
| D3 | A leaving number takes its link's own number of sub-ticks to cross. | hers, as a working rule for runs (23 December) | N5 b, run: lossless whatever the lengths (face web) |
| D4 | θ is the back-turn: 0 for a wave, more for matter. | hers in idea ("it needs to do some backturns"); the form is published | N4, run |
| D5 | A link has two numbers of its own: how long it is, and how slow it is to cross for its length. The time to cross is the one times the other. | ours; first written as a reading of her "both", which answered a different question (which of two causes makes a link longer): the audit of 24 December, finding 4, and the blind review, 1.9. Not taken by her: on 24 December she wrote "No single link holds it" (section 8) | Y4, Z4, run |
| D6 | Near a mass a mover's beat at rest falls as the square root of light's slowness there. Where a place is slow because its links take longer, that is a back-turn growing as the square root of the slowness (times the link's length, if the link is also longer). Where it is slow because of a number held at the point (the published way, used in the closing run), it is a back-turn falling as the square root of the slowness. | ours, **chosen so that light's lateness is twice the clock's slowness**; no reason behind it yet | K1 to K4 (line), Z2b, Z4, C2b, run |
| D7 | The level at a point is the running total of everything that has arrived there. A link's slowness follows the level. | ours, a candidate; the first half is run (R2), the second is not built | R2, R3, R4 run; the loop from level to slowness: not run |
| D8 | A mass adds the same amount to every number leaving its point, every tick. | hers in idea (the steady release); the form is ours | R2, run; "the amount is set by the mass": not built |
| D9 | For weak gravity, ten numbers at a point, in one stated labeling of the points (section 7), which can all be written on the links through it: the six face-diagonal lengths; the clock's share (what a link's crossing time has over its length's, averaged over the links through the point; a link's numbers are taken at its middle: section 7, "A link has two ends"); three one-way numbers (the part that differs between a link's two directions). All ten obey one wave rule at light's speed, each fed by its source; the source's energy and momentum are neither made nor lost (section 7). | published (Einstein's rule for weak gravity, 1916 and 1918), written in her objects by us; taken by her on 24 December ("I agree w 10 number math"). **What she agreed to is the proposal as it stood when she answered** (six lengths, a clock, three one-way numbers, one wave rule, a source that conserves). The corrections made after it (the sources' shares, the factor on a wave's length share, what is measured of the one-way numbers, the labeling, the middle-of-the-link reading) are ours, told to her in chat, and not hers until she says so (the blind review, 1.7) | the relations: `field_and_wave_math_look.py`, run (nine expectations, algebra only; four of them identities that could not fail); a rule on the web that carries the ten at one speed in every direction: not built |

## 1. What was found (all on 23 December 2026; numbers in `sandbox/LOG.md`)

**The structure exists on all three of her kinds of step, and is lossless whatever the links' lengths.** (exact,
run: N1, N5.) With 12 face steps, 8 body steps or 24 box steps at a point, nothing is lost, for any back-turn and
any whole-number crossing times. (Uneven crossing times were run on the face web only. Losslessness, the
link-difference identity R3 below, "same seed, same numbers", "no shorter ring" and a wave's zero beat at rest
all follow from the rule itself: those checks test the code and are not evidence about her picture.)

**One relation for wave and matter** (exact; run: N2 to 1e-15): cos(w) = cos(θ) · C(k), with C(k) the mean of
cos(k·h) over the steps at a point. On a line it is the line's relation of the same day. For long waves in three
directions it reads w² = θ² + k² L² / 3 (L the step's length): a rest beat of θ, and one top speed. *(The blind review of 24 December, 1.14: "top speed" here and below is the square root of the coefficient of k squared in this long-wave form, the speed fast waves would approach if the form held for them. Near rest a wave hardly travels at all.)*

**That top speed is the same for all three kinds of step under time by length**: 0.57735 (1 over root 3) of the
link-crossing speed, in every direction, for long waves (run: N3). At a wavelength of about 25 cube edges the speed
differs by direction by 0.09 % (face), 0.35 % (body) and 0.26 % (box). So under time by length a wave of this
rule on the face diagonals and one on the box diagonals travel together. That answers her question of the
afternoon only in a weak sense: for this rule the long-wave speed is L over root 3 a crossing for ANY set of
steps of one length, cube edges included, so the equal speed is put in by the working rule and is not a test
of her picture (audit, finding 8). And with the arrow rule for light found later the same day the two speeds
are not equal (section 3, item 1).

**Slower links make light late, by the amount worked out by hand** (run: Z1), **and make a mover fall** (run: Z2):
a wave crossing 300 layers of links 2 % slower arrives late by 734.9 sub-ticks, the run's own by-hand figure
to four places (the header's expectation, written beforehand with rounded figures, said 735.1; both are inside
the 0.5 % allowed), with one part in ten million thrown back. A mover at rest where the links get slower to one side falls
toward the slower links at 1.0001 of the by-hand rate with the same back-turn everywhere, at 0.4996 and 0.5008
with the back-turn of D6, and not at all (0.0010) with a back-turn growing as the slowness itself. The by-hand
rate is the line's rate times L² / 3 (two thirds on the face web). The first run of the fall failed as written
(0.887, 0.489, 0.476): the links' times had been set as a staircase, one jump every 125 layers. With the times
mixed finely it holds. Both runs are in the LOG.

**Length and slowness together** (run: Z4). Where links get longer to the right and less slow to the right by the
same share, so that every link takes the same time to cross, a mover with the back-turn of D6 still falls, to the
slower side, at −0.5000 of the plain by-hand rate. Only the slowness's slope counts. This figure is D6 put
through the by-hand formula: in that run every link takes the same 400 sub-ticks and the rule never sees a
length, only the back-turn's slope (audit, finding 9). It shows that the code and the formula agree. It does
not test anything about lengths.

**The whole chain, once, in three directions** (run: C0 to C4, second run). A steady release at one point; its
standing level; slower crossing where the level is; the beat of D6; then a mover put at rest 18, 24 and 32 away.
It falls straight toward the release, by 0.983, 0.963 and 0.963 of the by-hand distance. The falls from 18 and
from 32 stand as 2.64 to 1 (by hand 2.59; plain 1 over the distance squared would be 3.16). Why the by-hand
figure is so far from 3.16 was questioned by the audit (finding 10) and then run (third run, slowness five
times weaker, movers at 16, 20 and 26, away from the release's front): each fall is again 0.96 to 0.99 of by
hand, but the fall from 16 over the fall from 26 is 2.34 (by hand 2.26) where plain 1 over the distance
squared gives 2.64. That failed what I had written before it. The likely cause, by arithmetic and not shown
by a run: the packet is as wide as a third of its distance, and a round thing that reaches toward the source
is pulled less than a point would be (the shell rule; general knowledge, to verify), which gives 2.2 to 2.5
here. That covers the by-hand 2.26, not the gap between by hand and the run (2.34), which comes from the
shortfall growing with distance and is not explained. So the fall has NOT been shown to go as 1 over the
distance squared directly. What is shown: the
level's slope does (the level times the distance is steady to 0.1 %), and the mover falls at the by-hand rate
for the slowness where its weight is. The second and third runs' by-hand figure is worked out from that run's own packet, tick by tick, so it is not
independent of the run. For this run a place was
made slow in the published way, by a number held at each point, because whole sub-ticks cannot vary smoothly
from place to place. Held that way, slowness slows light and leaves a clock alone (exact: C0), which is why D6
is written as it is. The level was frozen before the mover went in: the mover releases nothing and the slowness
does not act back. The first run failed as written (0.76 to 1.06 of by hand): the packet was too small and
spread across the whole field in the time of the run. The fall is 2 to 4 % short of by hand in the second run,
inside what was allowed and not explained.

**Light passing the same release turns toward it as the by-hand rays say** (run later the same day, after the
audit: `network_bending_look.py`, B1b to B4c, three runs; read by a second fresh reader the same day). A packet of the wave (no back-turn) is
sent past the release, 24 and 32 to the side along a cube edge and 24 to the side along a face diagonal. After
100 ticks it has moved sideways toward the release by 1.002, 1.008 and 0.996 of the by-hand figure, and its
direction is within 2.3 % of by hand. That is the whole of what was measured: light follows the by-hand rays.
Read against the turn a thing would have that crosses at light's speed and falls as a mover with a small
back-turn does, light's turn is 2.03, 2.03 and 2.04. **That 2 is put in entirely by construction** (second
audit, findings 2 and 3): no falling thing is run; its turn is a formula with D6's half written into it, and
the figure is light's measured turn over that formula's turn. *(Corrected after the blind review, 1.15: this said the figure "is 2 times (light's measured turn over the rays' turn)". Twice that ratio is 2.003, 2.009 and 1.955 in the same output, not 2.03, 2.03 and 2.04; the two use different denominators.)* Against the mover as run in the chain
(back-turn 0.4, which falls at 0.948 of the small-back-turn form) it would read about 2.14.
The first run failed in every part but the total: the packet was too narrow for its path, fanned out to the
width of the block, and my measure counted its far edge on the wrong side. The second run failed on "twice" as
I had written it (1.89, 1.84, 1.84): I had let the falling thing cross at the packet's own speed but fall at
the long waves' rate, which by arithmetic gives 1.89, not 2. The third run is that reading corrected after
the miss was understood, so it is not a fresh test. As in the chain: the slowness is a number held at each
point, the level is frozen, and the by-hand rays are worked out from the run's own packet. Starlight is
measured far from the mass on both sides; here the bend is read inside the block.

**A steady release leaves a standing level of 1 over the distance, and it is not on the links** (run: R2, R3,
R4). With D8, the running total at a point stands at (9/π) q / r within 0.7 % along a cube edge, a face diagonal
and the long diagonal, and a change reaches a far point at the wave's speed (half-value within half a tick of the
by-hand tick). On every link the two opposite-going numbers differ by exactly a sixth of the difference of level
between its ends (exact: it follows from the rule; checked to 6e-17). So the links carry the level's slope and its rate of change; the level itself
has to be kept somewhere, which is D7.

**The web's moving-in shows to a wave** (run: Y4). On a web stretched by a share e along one cube edge and
shrunk by e/2 along the other two (the shape the moving-in has along the way out from a mass), with time by
length, the wave's real speed along the stretch is up by 0.87 e (face, box) or 1.00 e (body) and across it down
by 0.44 e or 0.50 e. A stretch alike in every direction changes nothing. To hide the stretch the links' times
would have to change eight times as much as their lengths do (Y5). These figures are in plain lengths, for a
ruler that does not stretch with the web. For a ruler that counts links, as the line's mover does, the same
stretch changes the speed by −0.125 e along and +0.0625 e across on the face and box webs, and not at all on
the body web (the auditor's computation, rerun by us): a spread of 0.19 e against 1.31 e. So the size of the
effect, and the "eight times", depend on which ruler matter reads the moving-in with. Her "both" needs the
plain one.

**The patterns that do not travel are rings** (exact; run: L1 to L5). At every point only 2 of the d patterns
travel. The other d − 2 are flows round closed rings of links (the smallest, on the face web, a triangle of three
face steps of one color), or sign-alternating patterns on rings of even length. They do not move. For a wave
(no back-turn) they do not change when the links are made slower, and they send nothing out. **With a
back-turn that is false on links of unequal time** (found by the audit, finding 1; now
`network_ring_backturn_look.py`): a triangle with links of 1, 1 and 2 sub-ticks and a back-turn of 0.3 had lost
1.32 of its 8.0 after 300 sub-ticks. On equal links it holds with a back-turn. On the box web the smallest ring is three box
steps, each the one before turned a third of a turn about a cube's long diagonal (read from the positions: L7).
Her matter twist lives on the box diagonals "in thirds" and her proton is a closed ring; that is a likeness and
not a result (rule 13): nothing here says a ring is matter, a ring here cannot move, and matter has a
back-turn, with which a ring on links of unequal time does not even keep itself.

## 2. Her rules against the structure

| Her rule (date) | In the structure | Status |
|---|---|---|
| Only the diagonals count (22 December) | the links are face, box or body diagonals | holds on all three |
| A longer link takes longer to cross (working rule, 23 December) | D3 | exact; lossless for any lengths |
| Gravity's wave on the face diagonals and light on the box diagonals at one speed (23 December) | one relation, one top speed | holds for long waves of the plain rule, but it is put in by the working rule and is not a test; **fails** if light is the arrow rule of section 3, item 1 (0.866 of gravity's speed) |
| The carrier is the face diagonals' own six lengths at a point (22 and 23 December: "yes exactly") | two numbers on every face link, one for each direction of travel; her six lengths appear only as a possible home for the level | **departs** from her decision |
| "The diagonal's length does not matter or change anything. It moves at the speed of light." (23 December; still listed as her decision) | D3: a longer link takes longer | **departs**; D3 is her working rule for runs, not a decision |
| Matter is slower than light "because it needs to do some backturns" (23 December) | θ | holds; rest beat θ |
| The collapse is a steady release; a change travels at light's speed (23 December) | D8 | level stands at 1 over the distance; changes travel at the wave's speed |
| A link near a mass is longer for "both" reasons (23 December) | D5 | the slowness half works; the moving-in half shows, see section 3 |
| "No individual dots touch": the wiring stays (23 December) | the wiring is never changed | holds by construction |
| "As you zoom in closely you lose the wave function" (23 December) | a wave needs many links to a wavelength | holds for a wave on a web; whether that is what she means by "wave function" has not been asked (section 5) |
| Light late and bent by twice the clock's share (a measurement, to verify) | D6 | comes out only because D6 was chosen to give it |
| Light has a hand (her half curl; the photon's turning) | not in the plain rule. A second arrow rule, found later the same day, carries two crosswise waves of one speed on all three kinds of diagonal | a candidate (long waves from the rule's table; flat sheets run in place); rebuilt by a second fresh reader with its own code and found sound for long waves; see section 3, item 1 |
| Curl and anti-curl, twist, the two colors of twist, charge | nothing | **not in the structure**, see section 3 |

## 3. What it does not have, or gets wrong (as prominent as the above)

1. **No hand in the plain rule.** The numbers are plain numbers. Nothing in them curls or twists, and the rule
   cannot tell the two colors apart (the numbers on the face and box webs do live on one color's points each:
   item 9). Her half curl, the
   photon's turning, matter and antimatter as the two colors of twist: none are here. Light is measured to have
   two ways of pointing across its path (general knowledge, to verify); a published mesh for light on a cubic web
   is said to use 12 numbers at a point for that reason (the search note; the source was not read; to verify).
   This is the largest gap. **The plainest way to add a hand was tried and fails** (run: A1 to A5): an arrow
   across each link in place of a number, with the point's rule built as the plain one is. It is lossless, but
   it has a third wave that points along its path, and the speed of its crosswise waves depends on direction
   even for the longest waves: by 7.7 % on the face and box webs and 20 % on the body web. The cause is exact.
   One pair of sums over the steps would have to balance (X = 3Y, X the sum of h_x⁴, Y of h_x² h_y²); X − 3Y is
   −4, −16 and −72 for her three kinds of diagonal, all on one side, so no mix of them balances; cube edges
   are on the other side (+2). The edges were set aside by her on 22 December (`WITHDRAWN.md`, section 5:
   "Gravity carried on the cube's edges ...": *"Only the diagonals count for anything"*). Said once, as a
   question: is that line open for a rule of light that would need them, or does the search stay on the
   diagonals with a cleverer rule? (The second rule below is such a rule for light, so the edges are not needed
   for that; the question stays as asked.)
   **A second rule for arrows does carry light with a hand, on the diagonals alone** (run later the same day,
   after the audit: `network_hand_look.py`, G5 to G7; read by a second fresh reader the same day; G8 did not test its target and is not counted). A point gathers the arriving arrows two ways:
   their sum, E, and their turning about the point, B (the sum of each link's direction crossed with its
   arrow). It sends out on each link (3/d) (E across the link + B × the link's direction), and takes off the
   arrow that arrived along that link, going straight on. It is lossless on the face, body and box steps. Its
   long waves are exactly two, both crosswise, at ONE speed in every direction tried: half a link a tick
   (0.7071, 0.8660, 1.2247 cube edges a tick), and nothing lengthwise travels. By hand its long waves obey two
   equations of the form of Maxwell's for light (w E = (L/2) B × k and w B = (L/2) k × E); only sums that are
   the same in every direction enter, which is why the X = 3Y trouble above does not arise. Two crosswise waves
   of one speed can be added into one that turns to the right as it goes and one that turns to the left: a
   hand. (Found later, `network_squeeze_look.py` run 2, unaudited: the light rule is unchanged when every
   arrow is turned a quarter turn about its own link, so the two hands never mix, at any wavelength, in any
   direction.) **On the cube edges this rule is published**: it is the engineers' "symmetrical condensed
   node" for light (Johns 1987), the same 12 by 12 table after the ports are relabeled, with the same speed of
   half a link a tick (a search agent's check against the table as reprinted in two sources, run again by me;
   Johns's own paper was seen as an abstract only). It was built there from conservation of charge and of flux
   and continuity of the fields. A near relative on the twelve face diagonals is in print too, with one arrow
   direction a step where ours has two, and the same speed (Mendoza and Muñoz 2010, a lattice Boltzmann model).
   Published lossless rules for light on the eight body diagonals go at 0.577 of a link a tick, not half
   (Bisio, D'Ariano and Perinotti; Brun and Mlodinow). Within the search recorded in
   `docs/reading/notes/2026-12-23_prior_work_arrow_node_on_diagonals.md` we did not find the two-arrow node on
   the 12, 8 or 24 diagonal steps, nor a share sent straight back on such a node; Vanneste's "A wave automaton
   for Maxwell's equations" (2001), the likeliest place for it, was not read. The published work states
   weaknesses that this rule inherits: of the 2d numbers at a point only 6 are field, and the rest make
   patterns that are not light (18 of 24 on the face steps, 42 of 48 on the box steps); short waves go
   unevenly by direction; and every published node with links of unequal length makes the travel times equal
   with numbers that wait at the point ("stubs"), which bears on "a longer link takes longer to cross".
   **And a mover comes of it when a share of every arriving arrow is sent straight back** (run:
   `network_hand_mover_look.py`, M1 to M4; read by a second fresh reader the same day): the rule is cos θ times the light rule, less i sin θ
   times "straight back". At θ = 0 it is the light rule. With θ it is lossless on the face, body and box
   steps; at rest three patterns beat at θ; its long waves are two crosswise ones with
   w² = θ² + (θ / tan θ) (L/2)² k² in every direction (to five places, the by-hand value), and one lengthwise
   pattern that beats at θ and does not travel. So in this rule matter is light that is partly sent straight
   back (our reading, not a result), its top speed for a small back-turn is light's own (0.973 of it at a
   back-turn of 0.4; *corrected after the blind review, 1.14:* these come from the coefficient near rest, where a wave hardly travels, and are not a speed that was reached; whether the long-wave form holds up to waves fast enough to approach it was not examined at a back-turn of 0.4), and it has two crosswise waves as light does (its hands were not run). This is the
   plain rule's own form: the plain rule is cos θ times its wave rule, less i sin θ times "straight back".
   What it does not do, as prominent: (a) the back-turn written the first way (every arriving arrow turned by
   e^{iθ} and sent on) makes no mover; it only shifts every beat and the waves stay as fast as light (G8 and
   a scratch probe, not kept). The mover's lengthwise pattern that does not travel is not understood. Of the
   chain, only one piece has been run with arrows: a flat sheet of the arrows' mover, at rest where its
   back-turn rises along a cube edge, falls toward the smaller back-turn at 0.999 (face web) and 0.996 (box
   web) of the by-hand rate, −(L²/4) (slope of θ) / tan θ, keeping its arrow's direction
   (`network_hand_fall_look.py`, F1 to F4, all held; unaudited). No slowness of light, no "twice", no
   release and no level has been run with arrows. (b) In place on a block it has been run only as flat sheets along a cube edge, on the
   face and box webs (`network_hand_block_look.py`): the right-turning and the left-turning sheet each keep
   their hand exactly (+1.00000 and −1.00000) and nothing is lost, the speed is 0.998 of the table's on the
   face web and 0.989 on the box web (the second outside the 1 % I allowed; explained by the second auditor's
   computation as the sheet's spread of wave numbers, 0.9984 and 0.9879 expected); no packet, no
   other direction, no slowness. (c) It is light's kind of wave (arrows), not
   the stretch-and-squeeze kind measured for gravity's wave. (d) **Its speed is not the plain rule's.** Half a
   link a tick against 0.577 of a link a tick: with light on the box diagonals by this rule and gravity's wave
   on the face diagonals by the plain rule, time by length (her working rule for runs, not a decision) gives
   light 0.866 of gravity's speed. The two are
   measured equal to about one part in a thousand million million (the neutron-star merger seen in 2017;
   general knowledge, to verify). Kind: a measurement, and it stops this pairing as it stands. Arithmetic
   only, one combination among several, and not a result (rule 13): box links crossed in 3 sub-ticks and face
   links in 2 would make the two speeds exactly equal (1 over root 6 of a cube edge a sub-tick), but 3 to 2 is
   not the ratio of their lengths (root 3 to 1). The mismatch is between the two RULES, not the two lanes
   (arithmetic on the tables already printed, no new run): with one kind of rule on both lanes, time by
   length gives one speed exactly (arrows on both: half; plain numbers on both: 0.577), and that equality is
   put in by the working rule, as before. So the open piece is a rule for gravity's wave that has the arrows'
   speed and the measured stretch-and-squeeze kind. **The first try fails** (`network_squeeze_look.py`, a first
   look, unaudited): a squeeze across each link in place of the arrow, gathered and sent on the same way, is
   lossless and keeps its two forms together, but its stretch-and-squeeze waves go at 0.632 to 0.690 of a link a
   tick depending on direction on the face steps and the box steps (8.6 %), 0.577 to 0.729 on the body steps
   (22 %), with slower waves of an unmeasured kind beside them. Kind: a measurement (gravity's wave has one
   speed). **Her "gravity moves 4 steps x 3 and light 3 steps by 4"** (the evening of 23 December; run 3 of the
   same look, on my reading of it): with 3 parts of time for a face step and 4 for a box step, the arrows' light
   lands inside the squeeze's range of speeds, from 2.6 % slower than gravity's wave to 6.2 % faster by
   direction, 3 % off on average; it is the only pair of whole numbers up to 6 that lands inside at all. Not
   equal, and still uneven by direction, so the measurement still stops it as it stands. **Why it is uneven,
   by arithmetic:** the sum over the steps of x⁴ − 3x²y² must be zero for sums of four step directions to be
   the same in every direction. It is −4 on the face steps, −16 on the body steps and −72 on the box steps: one
   sign for all three kinds of diagonal, so no mix of them with positive weights can make it zero. The cube
   edges give +2 each set; the 12 face steps with each cube edge counted twice give exactly 0. Cube edges as
   carriers are withdrawn ("Only the diagonals count for anything", 22 December; `WITHDRAWN.md`, the line
   "Gravity carried on the cube's edges"); the question about that line was asked once already, higher in this
   item, for light, and is not asked again; it now bears on gravity's wave too. Nothing was built on it.
   (These sums are in print: Table 1 of the second D4 preprint read on 23 December has the same numbers.)
   **A set of like-colored steps that does even it out** (runs 4 and 5 of the same look; unaudited; my guess
   beforehand was that it would not): the 12 face steps together with the 6 straight steps of two cube edges
   (the long edge of her 1 × 1 × 2 box, which joins black to black and is not a cube-edge link), the long steps
   entering what is gathered at a weight of 0.5766. There the squeeze rule's stretch-and-squeeze waves go at
   one speed, 0.9986 of a cube edge a tick, in 400 directions to one part in ten million, and the slower
   waves at exactly half of it. What it is not: the weight is one knob tuned after the fact (rule 3) and is
   not a number I recognize; one tick a step whatever its length; long waves only; nothing run in place; the
   slower waves of an unmeasured kind are still there; and its speed is not the arrows' light's on any of her
   diagonals (0.707, 0.866, 1.225 cube edges a tick). Whether the two-cube-edge step is a link of her web is
   hers to say (section 5, item 7). Not
   shown: that an even sum of four is enough for the squeeze rule. Not tried: any other way of gathering.
   The first try of that day (G1 to G4: the arriving arrow taken off straight back) fails for light just as the
   afternoon's arrow rule did. I had taken it for the published node from memory and expected my by-hand line
   to be wrong; the by-hand line was right, and my check against the published pattern (G2) was too weak to
   tell the two rules apart.
2. **D6 is chosen.** The factor of two between light's lateness and a clock's slowness is put in by the
   square root. The structure does not predict it.
3. **The moving-in shows.** Light's speed at a place is measured to be the same in every direction, very finely
   (general knowledge, to verify). So either the moving-in near a mass is far smaller than the slowness, or links
   do not take time by their plain length for that part. Kind: a measurement; the number is owed. (In plain
   lengths. For a ruler that counts links the effect is seven times smaller, and nothing on the body web:
   section 1.)
4. **The level needs a home.** Nothing on the links holds it. Either each point keeps one more number, or the
   links' own lengths are the store (her "the carrier is the face diagonals' own six lengths", 22 December). The
   loop from level to slowness and back to the wave has not been run. A number kept at a point is close to a
   line of `WITHDRAWN.md`, section 5: *"One number on each point of one color's web as gravity's carrier ...
   set aside: it holds none of the measured stretch-and-squeeze kind of wave ...; in its place, by her decision
   of 23 December 2026 ("yes exactly"), the face diagonals' own six lengths at a point"*. D7's level, the held
   number of the closing runs, and gravity's wave as a plain number on one color's web all lean on that
   set-aside idea, and item 7 below is the very reason it was set aside (audit, finding 3). Said once, as a
   question: is that line open again for holding the level, or must the level live in the six lengths?
5. **Most patterns do not travel** (d − 2 of d at every point). Whether the rings are a fault or a thing in her
   picture is hers to say; engineers who use this mesh call them spurious (the search note). With a back-turn
   a ring on links of unequal time leaks (section 1).
6. **The passing numbers ring on after a release is turned on** (run: R1 failed twice): 2 to 11 % of their
   largest value after 70 ticks, beating near the top of the traveling branch (a scratch probe, not kept: 1.76 to 1.88 a
   tick against 1.91). The running total stands all the same.
7. **Gravity's wave here is a plain number.** Measured gravity waves stretch space across their path in two
   ways (general knowledge, to verify). The structure's wave has no such shape.
8. **Movers fall alike only for small back-turns.** The fall carries a factor θ / tan θ: 0.987 at 0.2, 0.946 at
   0.4. All things are measured to fall alike very finely (general knowledge, to verify), so θ must be tiny for
   real matter, or the factor must be shown to cancel.
9. **The two colors are two separate webs.** Face steps and box steps join like colors, so the black points and
   the white points each have their own web and nothing in the structure joins them.
10. **Nothing ties the release to the mover.** D8's amount "set by the mass" is not built: a mover with a
    back-turn does not yet release anything.

## 4. Published work (the search note is the one home)

`docs/reading/notes/2026-12-23_prior_work_network_of_delay_lines.md`, written by a search agent the same day.
The structure is a published construction; that is good news, since its mathematics can be used. The node of D2 is
printed in de Toro Arias and Vanneste (J. Phys. I France 7, 1071, 1997; arXiv:cond-mat/9808099), with the
Klein-Gordon equation as its limit and μ = e^{iθ} (their equation for the scattering matrix and the section
"Discussion of the wave equation": read by the agent, and those two passages by us in the arXiv source). Their
node also has a "node current", a number held at the point, whose stated role "is to slow down the wave": a
published way to make a place slow without longer links, and a candidate home for D7; the closing run uses it.
Not found in that search:
this node on the 24 box steps, or a network with links longer near a mass that gives the factor of two.

## 5. For her decision (asked here once)

1. **Numbers on the links, or at the points?** The hop rules of 22 and 23 December keep a short list at each
   point. This structure keeps one number for each direction of each link. Time by length is natural in the
   second. In the first it has not been built: a point acts on what arrives together, and numbers from links
   of different lengths arrive at different ticks.
2. **What are the rings?** Flows round closed rings of like-colored diagonals that never move.
3. **Where is the level kept?** One more number at a point (close to a withdrawn line: section 3, item 4), or
   the links' own lengths.
4. **The hand.** What on a link turns: one number that turns as it goes, or an arrow across the link? An arrow
   rule that works for light now exists (section 3, item 1). Whether an arrow across a link is her half curl
   is hers to say.
5. **"As you zoom in closely you lose the wave function."** Is that the wave of this page (which needs many
   links to a wavelength), or something else?
6. **Plain numbers, arrows, or both?** The plain rule's top speed is 0.577 of a link a tick; the arrow rule's
   (light with a hand, and its mover) is half a link a tick. Kept side by side, a plain wave outruns the
   arrows' light. One way out is that everything that travels is an arrow (light, matter, and gravity's wave
   on the face diagonals); then the steady release and its level, which were run with plain numbers, have to
   be built again with arrows. Another is that the plain numbers are not a traveling thing at all in her
   picture. Which is nearer to what she sees?
7. **The long edge of the 1 × 1 × 2 box.** It runs straight for two cube edges and joins black to black. Is it
   one of the web's like-colored links, beside the face and box diagonals? (Section 3, item 1: with it, a rule
   for gravity's wave of the measured kind has one speed in every direction; without it, none found so far.)

## 6. Next exact tests (cheapest first)

- The loop live: the slowness following the level while the release runs, and the mover itself releasing. (The
  chain has been run once with the level frozen: C0 to C4.)
- The fall against 1 over the distance squared with a mover small against its distance: not possible on a
  block of 128 (a small packet spreads), so it needs a larger block or a mover that holds its size. Light
  passing the release has been run (section 1).
- The arrow rule of section 3, item 1: (checked against the published node as reprinted: the same table; Johns's
  own paper and Vanneste 2001 are still to read);
  run it in place as a packet and along other directions (flat sheets along a cube edge are done); then the
  arrows' mover as a packet, a way to make the arrows' light slow at a place, the fall and light's bend
  there, and a steady release made of arrows.
- A second reading of the 1997 paper's body by a fresh reader, and its sequel on spin.

## 7. The field and the wave: the math in her objects (24 December 2026; written by us as a proposal, taken by her the same day: "I agree w 10 number math")

**Why this section.** Hers, 24 December: what stands round a mass is a *field*; a *wave* is the change that
travels when the mass changes, "a different stretching, traveling at light speed"; and "can you use this
information to define the math for the cohesive story that fits?" What follows is **Einstein's rule for weak
gravity (published, 1916 and 1918), written in her objects**. It is not derived from her collapse. It is the
one published rule that gives every item on her list at once. The relations marked "run" below were
checked by number the same day (`sandbox/field_and_wave_math_look.py`: eight expectations, and a ninth in
run 2; all held; only our algebra was at risk, and G1 to G3 and the ninth are identities that could not
have failed). The others are published and were not run here; each says where it was read, or "general
knowledge, to verify" (the years 1916 and 1918 are that too). Units with G = c = 1 unless written out.
*(Corrected 24 December after the day's audit: this first said "each relation below was checked by
number" and "nine expectations". The audit's list is in `STATE.md`, 24 December.)*

**A convention, stated (added after the audit).** The ten numbers are written in one choice of how the
points are labeled: the published "Lorentz" or "harmonic" choice, and for a still mass the "isotropic"
form (read: arXiv:1403.7377, its box of the metric, g_00 = -1 + 2U and g_ij = (1 + 2 gamma U) delta_ij,
with gamma = 1 in Einstein's theory). Labeling the points another way has four free choices. They can change all ten of the numbers (run, R1
of `sandbox/shared_link_look.py`: all ten in each of 1,000 trials, along four combinations) and nothing
that can be measured (run, W4: the tidal table is unchanged). *(Corrected again the same day, after an
outside reviewer's check, `docs/handoffs/REVIEW_OF_AUDIT_2026-12-24.md`: this said "changes four of the
ten".)* In another common labeling
(Schwarzschild's) a link at an angle a to the line from the mass is longer by u times cos^2(a): fully for one that points at the mass, not at all for one running round it *(corrected after the blind review, 1.10, by hand: this said "only the links that point at the mass are longer")*. What does not depend on the labeling: a clock nearer a mass runs slow against a far one by u; there
is more length along the way in than the way round allows for; passing light is late and bent by twice
what the clocks alone would give. "Longer and slower by the same share" is how those three facts read in
this labeling. *(The blind review, 1.10: each of the three needs its fine print. The clocks compared are ones held still; "more length along the way in" is on the slice of space those still clocks share; and splitting light's bending into a clock half and a space half is a way of telling it from those still clocks. Only the total is measured.)* The math does not say which labeling the points of her web follow; a rule on the web would.

**The numbers at a point: ten.**

| What | How many | In her objects | Fed by |
|---|---|---|---|
| lengths | 6 | the share by which each of the six face diagonals through the point is longer (hers, 23 December: "six at a point") | the amount of energy feeds all six alike (the swell); the pushes and pulls inside matter feed the differences between them (the shape), and their sum changes the swell too (the second correction below) |
| clock | 1 | the share by which every clock at the point is slow | the amount of energy, with the pushes inside matter added |
| one-way | 3 | how much quicker a link is to cross one way than the other | a flow of energy (a moving mass) |

*Corrected after the audit:* the table first had the six lengths fed by the pushes and pulls alone and the
clock by the amount of energy alone, against item 1 below. In the published rule, with E the energy, p the sum of the three pushes and K = 16 pi G / c^4: the clock's share is fed by K (E + p) / 4; each length's share by K (E - p) / 4, the same for all six, plus K / 2 times the push along its own direction; each one-way number by K times the flow of energy along it. *(Corrected again after the blind review, 1.2: the sentence here gave the clock "the energy plus the sum of the three pushes" and each length "half of the energy less that sum ... plus the push", which are not on one scale; for matter with no pushes they made the clock's source twice a length's, against item 1 below. Run: V2 of `sandbox/review_checks_look.py`, 1,000 random sources, to rounding. So equal pushes in every direction change the common stretch as well as the clock. Published: Carroll's lecture notes on general relativity, chapter 6, named by the reviewer; not opened by us, to verify.)*

- *Exact (G1, G2):* six face-diagonal lengths are exactly one "stretch table" (a symmetric table of 3 by 3,
  six entries; the published strain or metric). Cube edges can hold only 3 of the six, body diagonals 4; the
  12 box diagonals hold six with six to spare. The share by which a link along direction n is longer is half
  of h_ij n_i n_j.
- *Exact (G3):* the six split into **one and five**. The one is their sum: every direction longer alike (the
  *swell*). The five are differences: longer one way, shorter another, no change in sum (the *shape*).
- A link's crossing time, by the same published rule: longer by its own length share, plus the clock share,
  plus or minus the one-way number along it. This is the "two numbers on a link" of section 1 (how long; how
  slow), with the one-way part added.

**The rule.** Each of the ten obeys the same wave rule at light's speed, fed by its source:
`(second rate of change in time) - (the sum of second rates of change in space) = 16 pi G / c^4 times the source`
(for the "trace-turned" numbers; the published linearized Einstein equation in the Lorenz gauge; general
knowledge, to verify: the review arXiv:0903.0338 names the gauge and gives the wave far from a source, not
this equation). And one condition: **the source's energy and momentum are neither made nor lost.** (That
this condition on the source is what the side condition on the numbers stands for: general knowledge, to
verify.) *(Corrected after the blind review, 1.3: the two are not one statement. A source that conserves makes the side condition's miss obey the free wave rule; the miss stays zero only if it starts zero and none comes in from outside. So the math takes the source's conservation AND the side condition holding at the start.)*

**What follows (all published; the ones marked run were checked by number today).**

1. *The field of a still mass.* The clock is slow by the share u = G M / (c^2 d), and all six lengths are
   longer by the same u: the swell alone, no shape, falling as 1 over the distance (in the labeling
   stated above; read for the form: arXiv:1403.7377, its box of the metric). Asked of her as question 9
   below; her answer, "yes if this matches observations". *(Corrected after the audit: this first said
   "This is her 'both'"; her "both" of 23 December answered another question, why a link is longer.)*
   The stretch is largest next to the mass and fades outward, which is the math's answer to her question
   of 23 December, "which could get longer? the ones further away from the center of mass?": all of
   them, the nearest most. Her "it squeezes there and stretches outward in all directions" we read as:
   the squeeze is the collapse inside the mass, which this weak-gravity math does not describe, and the
   stretch is this field outside it. That reading is ours; hers to confirm.
2. *The pull.* A thing falls at c^2 times the slope of u: G M / d^2, 1 over the distance squared (the
   review's U is Newton's potential; that a slow thing falls along the slope of the clock's share:
   general knowledge, to verify).
3. *Light's bending.* Half from the clock share and half from the length share: twice the clock's part
   alone, the measured amount (the record's "kinks of twice", 23 December). Read after the audit:
   arXiv:1403.7377, its section on the deflection of light: the derivations from the clock alone "yield
   only the '1/2' part", and "space curvature around the Sun" gives the rest.
4. *A change travels at light's speed*, because every one of the ten obeys the one wave rule (hers,
   23 December: "that travels at the speed of light").
5. *The wave.* Far from a source whose arrangement changes, the stretch table carries 2 G / (c^4 d) times
   the second rate of change of the source's mass moment (read 24 December: arXiv:0903.0338, its equation
   `hjk`), of which only the part across the direction of travel, with its sum taken out, can be read. A
   link's length share is half of the table's entry along it: G / (c^4 d) times. *(Corrected after the
   audit: this first gave the six lengths the factor 2.)*
   **Run (W1):** of everything that travels, what a free-floating thing can read is exactly two patterns,
   both of the shape kind and both across the direction of travel: the published "plus" and "cross". On the
   six diagonals, for a wave along z: plus reads 0, 0, +1/4, +1/4, -1/4, -1/4; cross reads +1/2, -1/2, 0, 0,
   0, 0. No swell can be read, though the swell numbers travel too.
6. *Why no all-directions wave: conservation.* **Run (W1, W3):** the readable swell cancels when the
   wave's numbers keep the published side condition (W1) *(the blind review, 1.3: this said "cancels exactly when", which reads as "if and only if"; the next sentence has a wave that breaks the condition and shows no swell)*. A wave that breaks it can show a swell (W3 is
   one) and need not (R2 of `sandbox/shared_link_look.py` breaks it with no swell across the travel, and
   shows a stretch along the travel in its place). *(Corrected after the outside reviewer's check: this
   said the swell "does not cancel when they break it".)* The look has
   no source in it; that the side condition goes with a source that conserves energy and momentum is
   published (general knowledge, to verify), not run. *What this means for her line "when the mass changes
   that forms the wave"* (corrected after the audit; this item first said our objection of the morning "is
   not a difficulty for her picture", which said too much): in this math the amount of mass in a place
   changes only by energy going somewhere, and a change of amount alone, like a round swelling (item 7),
   gives no wave that can be read (the published theorem is Birkhoff's; general knowledge, to verify).
   What gives the readable wave is narrower than "the mass moves" *(corrected after the outside
   reviewer's check; this first said "a change in how the mass is arranged or moves")*: at leading order
   it is set by the second rate of change of the source's mass moment, the part across the line of sight
   with its sum taken out (item 5), and there is a wave only while that itself changes. A mass moving
   steadily in a straight line carries its field along and sends no wave; nor does a round body
   spinning steadily about its axis (both general knowledge, to verify). Two masses swinging round each
   other do. Her sentence holds for masses that are shaken or swing round each other; not for "the
   amount changes", and not for every motion. *(The blind review, 2.3: "shaken" is still wider than the math. The exact condition is the changing mass moment of three sentences back; a round body pulsing in and out is shaken and sends nothing.)* A theory's
   structure, with a measurement behind it (the pattern of GW170814, below).
7. *A round mass that only swells or shrinks gives off nothing readable.* **Run (W2).**
8. *A still mass loses nothing.* The energy a wave carries goes as the square of the rate of change of its
   numbers (read 24 December: the same review, its equation `flux`); a standing field has no rate of change.

**In her words, as we read them (ours; not hers until she says so).** The *field* is items 1 to 3: numbers that stand. *Dark light* standing round a mass is
those numbers. *The dark photon\*, gravity's wave*, is the two readable patterns of item 5 (the published
graviton also has two, general knowledge, to verify; hers, 23 December: "I think these may be the same
thing").

**What the plain rule gets wrong, with the arithmetic (run, P1; ours, by hand).** One and the same number on every link through a point can
only swell *(corrected after the blind review, 1.4: this said "One number on a link can only swell". Six links with a number each hold the plus and cross patterns, as item 5 itself shows; it is one number SHARED by all the links at a point, the plain rule's level, that can only swell. The objection stands against the plain rule and against nothing wider)*. If that alone traveled, fed by the amount of mass, two equal masses in a round orbit would send
an all-directions wave of sin^2(i) / (1 + cos^2(i)) of the published plus wave in size (i the orbit's tilt to
the line of sight): none seen face-on, a third at 45 degrees, equal seen edge-on. Against a measurement:
GW170814 favors all-shape over all-swell by more than 1000 (read 24 December; all of one against all of the
other, so a mixture of this size is not ruled out by that sentence; the arithmetic for mixtures is not done). The ratio takes the plain rule's number to be Newton's standing
level u arriving late by the travel time, with length share u, compared with the plus wave's length share
(stated after the audit).

**What this section does not give (as prominent as the above).**
- *No rule on the web.* These are the numbers a rule must carry and the relations it must keep. No lossless
  rule is known to us that carries the six lengths at one speed in every direction on her diagonals. The
  squeeze candidate of section 3 (face steps with the long edge of the box at weight 0.5766) carries the
  five shape numbers; it is one knob tuned after the fact and unaudited. *(Since, the blind review, 1.6: the weight is no longer only a fitted number. It is the positive root of (3 root 2 + 4t)^2 (5 + 2t) = 32 (9/2 + 3t), t the weight squared: 0.5766172371. Rerun by us on 200 directions not used before: V3 of `sandbox/review_checks_look.py`. That explains the number inside this rule. Why the web would have those steps at that weight, the slower waves the rule also has, and its speed against light's stay open.)*
- *No derivation from the collapse.* Nothing here says why a cube's worth of space collapsing would feed the
  ten numbers this way. The math is adopted, not earned.
- *The steady release.* In this rule nothing flows out of a still mass; the field stands. Her release gives
  the same standing numbers in the plain rule (`network_release_look.py`): a theory's structure, either way.
- *Whether her cube move gives the math's sign.* The math says which way the length goes near a mass: more
  length along the way in than the way round allows for (item 1). The cube move as built leaves the
  opposite mark (the state page's item 24). The math is taken over that conflict and does not resolve it.
  *(Corrected after the audit: this first said "which way the net length goes near a mass is untouched",
  against item 1.)*
- *Weak gravity only.* Near a black hole the published rule is no longer this simple one.

**For her decision (asked here once; numbered on from section 5).**

8. *The source.* Is what feeds the field everything that has energy (hers already: "Any kind of energy does
   this, in proportion to how much there is"), and with it the flow of energy and the pushes and pulls inside
   matter? The math needs all three; the last two are what make a wave of the shape kind.
9. *The same share.* Near a still mass, is a link longer and a clock slower by one and the same share? (Her
   "both" of 23 December, read by us as yes; *wrongly: "both" answered which of two causes makes a link longer. Her own answer to this question is below.*) The measured bending of light needs it.
10. *One way and the other.* Near a moving mass, may a link be quicker to cross one way than the other? The
    math has three such numbers; nothing in her picture has asked for them yet.

**Her answers (24 December 2026, the same afternoon), and what observations say.**

- *Question 8.* Hers: "if that is what makes sense with the other constraints. i think it is the matter's
  vibration that feeds / maintains the standing field." Ours: the first half is a yes on a condition, and the
  condition holds inside this rule (items 5 and 6 need all three sources). The second half is an idea of
  hers and it has a home here: in the structure of section 1 a thing at rest still beats, its beat is its
  clock, and its energy at rest is that beat; so "the matter's vibration feeds the field" reads as "a thing
  feeds the field in proportion to its beat". Published and in step with it (general knowledge, to verify):
  every kind of energy gravitates, and most of the mass of ordinary matter is the energy of motion inside
  its protons and neutrons, not the rest mass of their parts. *(The blind review, its section 3: "energy of motion" is too simple. The published split of the proton's mass has four parts, the quarks' energy, the gluon field's energy, the quarks' masses and a fourth part: Yang and others, arXiv:1710.09011, named by the reviewer, not opened by us, to verify. And none of it shows that vibration keeps a field up.)* Not in step (a theory's structure): in the
  published rule a standing field needs no upkeep; nothing "maintains" it.
- *Question 9.* Hers: "yes if this matches observations." It does, in the labeling stated at the head of
  this section (the measured fact is the factor of twice): light's delay past the Sun, timed with
  the Cassini spacecraft, agrees with the equal-shares value to a thousandth of a percent (read 24 December:
  C. M. Will, "The Confrontation between General Relativity and Experiment", arXiv:1403.7377, the caption
  of its figure of the measurements of (1 + gamma)/2). In `HYPOTHESIS.md` as hers.
- *Question 10.* Hers: "i don't know what do observations say". *(Corrected after the audit; our first
  answer, "They say yes ... So the three one-way numbers are measured", said too much.)* What is
  measured is not a crossing time one way against the other. Near the *spinning* Earth a gyroscope
  slowly turns: Gravity Probe B, four gyroscopes in orbit, found it "in agreement with general
  relativity, with a precision of ... 20 percent for the frame-dragging effect" (the same review, read
  24 December). In the math that turning comes from how the three one-way numbers swirl round the spin
  axis, not from the numbers themselves. For *moving* masses the review says the same numbers play "a
  role in a variety of measured relativistic effects involving moving material sources, such as the
  Earth-Moon system and binary pulsar systems" (its section on gravitomagnetism, read after the audit).
  For a mass moving steadily in a straight line they are the still mass's field as seen by someone going
  past, and a relabeling removes them (general knowledge, to verify). That a link has been timed one way
  against the other we have not read. So: the math's one-way numbers have measured consequences, to 20
  percent in the one direct test; a one-way difference in crossing time is the math's reading of them,
  not a measurement. Whether her picture takes them is hers to say; nothing in it forbids them.

**Taken by her, 24 December 2026:** "I agree w 10 number math". Definition D9 at the head of this page;
`HYPOTHESIS.md` has the line. **Run the same hour (L1), a bookkeeping identity that could not have
failed:** the ten can be written as numbers on the links through a point. Each face diagonal has a length
share and two crossing-time shares, one each way, 18 link numbers in all; from them the six lengths, the
clock's share (the same on all six links) and the three one-way numbers all come back, to rounding.
*(Corrected after the audit: this first concluded that the line of `WITHDRAWN.md`, section 5, "is not
touched". The check cannot show that.)* The clock's share is one number for a place, written six times,
and a thing falls toward where it is larger (item 2). `WITHDRAWN.md`, section 5, has: "A quantity on the
points of space as the carrier of a pull ... superseded ... do not propose a point field". For a still
mass the clock's share equals the common share of her six lengths, so nothing beyond her six is needed
there; in general it is a number of its own. Whether her agreement takes it is asked of her once,
24 December (chat).

**A link has two ends (added the same day after an outside reviewer's check, `docs/handoffs/REVIEW_OF_AUDIT_2026-12-24.md`;
`sandbox/shared_link_look.py`, expectations first, six of six held; LOG).** We had written that a rule on
the web must "keep the six copies" of the clock's share "equal". That cannot be asked exactly. A link is
shared by the two points at its ends. If its length and crossing times are one set of numbers, and each
end reads its clock's share from them exactly, the two ends have the same share, and so has the whole
web: no slope, no pull (S1: on a torus of 256 points the only clock fields left are the constants).
What does work, as arithmetic (ours): a link's three numbers are the published rule's values at the
link's *middle*. Then a point's ten, read from its twelve links, are the published ten to a share that
shrinks as the square of the link's length over the distance to the mass (lengths 0.77 % at 8 cube edges
and a quarter of that at 16; the clock to 0.001 %), and the pull read from the links alone, as the
difference of the clock's number on opposite links, is the published one to 0.2 % at 8 cube edges (S2,
S3). So the six copies differ, by the slope times half a link, and that difference is the pull. The count
(S4): a point has six links of its own and three numbers a link, 18 against the math's 10. Her six
lengths are six links for six numbers, which is a count of places and no more (the limits below). The crossing times are twelve for four, eight to spare, and
nothing here says what a rule does with the spare eight. In this form the clock's number is a number on
each link (definition D5's "how slow it is to cross for its length", ours), not on a point, though all
the links through a point carry nearly the same value. Whether that keeps the line of `WITHDRAWN.md` is
still hers to say. Not shown: any rule that moves these numbers.

**Limits of the middle-of-the-link reading (added the same day on the reviewer's follow-up, the second
part of the same file; run 2 of the same look, expectations first, three of three held; LOG).** The
reading is provisional, and it is not the published mathematics in another dress.

1. *A relabeling leaks.* In the published rule a pure relabeling of flat space is nothing: its tidal table
   is zero. Put on the links at their middles and read back at a point, it shows a small false tidal
   signal, because each direction's pair of links averages to the point's value times a factor that
   differs from direction to direction. Size, against a real wave of the same size: 1.6 % at a
   wavelength of 16 cube edges, 0.40 % at 32, 0.10 % at 64, smaller by four per doubling (T1). So the
   reading agrees with the published rule only for fields that vary slowly against a link, to (link over
   wavelength) squared, and it does not keep the rule's indifference to relabeling. T1 is our own
   construction of the reviewer's statement. *(Later the same day the blind review was saved, `docs/handoffs/REVIEW_REPORT_2026-12-24.md`. Its own example, a wave along x with h_xy = 1 and h_0y = -1, comes back from our reading with the false tidal entry (k^2 / 4)(cos(k/2) - 1), to all the places it prints: V1 of `sandbox/review_checks_look.py`.)*
2. *Six for six is a count, not a fit.* Of the 1,536 patterns of link lengths on the torus of S1, 192
   read as nothing at every point (those that alternate along a line of links: T2), so the reading is
   not one to one. Nothing here shows that the six lengths at a point can be chosen freely, or that
   every pattern of link lengths is a geometry the math describes. *(Corrected: we first wrote "six for
   six, none to spare" here and told her that her six lengths "fit the links exactly".)*
3. *The reviewer's relabeling that changes nine of the ten, for the record* (T0, reproduced exactly): for
   k = (1, 2, 2), w = 3 and the relabeling (1; 3, 5, 7), the clock's share changes by -3, the one-way
   numbers by -8, -13, -19, the six length shares by 12, 1, 15, 2, 24, 0, and the tidal table by
   exactly zero.

**What follows for two of her earlier lines (ours; hers to confirm).** Seen from far away, a longer link
takes longer to cross: by its length's share, and again by the clock's. Her working rule of 23 December
(time in proportion to length) gives the first, which is half the measured delay of light past the Sun
(the state page, 23 December); the clock's share is the other half. *(Corrected after the audit: this
first called the sum "her working rule".)* Measured on the spot, with the rulers and clocks that are
there, light's speed comes out the same everywhere: her "the only true speed is light speed and light goes
that speed everywhere". In this math both hold; they are the same fact read from two places. Her decision
of 23 December, "the diagonal's length does not matter or change anything. it moves at the speed of
light", is not marked as changed by any of this; whether it reads as "on the spot" is hers to say. *(Later the same day she let that decision go: section 8.)*

## 8. Her answers of the evening of 24 December: the clock is a length change, the bending an angle

**Hers** (notebook first, verbatim): *"what slows clocks? vibration/quarks moving back and forward and
around the box diagonals. vibration is slower on tighter links. vibration is the clock. near mass = tighter
links"*; *"passing light is bent by the angles formed from the box diagonals shrinking. what slows clocks is
the length change. it's one directional. light bending is 2 directional, the angle."*; on where the second
effect lives, of the options we set out: *"No single link holds it. this is true. it takes at least 2 box
diagonals to form an angle."*; and on her line of 23 December: *"the diagonal's length does not matter or
change anything -> we can let this idea go."*

**A look the same evening** (`sandbox/clock_and_angle_look.py`; expectations first; six of six held, two of
them identities that could not fail; LOG). Sums, and a small web of triangles in a plane through the mass.
No rule on her web, no collapse.

- *Her split is the published one* (read 24 December: Will, arXiv:1403.7377, on light's deflection: one
  half follows from the clocks alone, the other from the curving of space). Told from clocks that stand
  still, light's turn past a mass has two equal parts. One needs no angle: ticks are slower nearer the mass,
  the near side of a beam falls behind, the beam turns (run, A1: 2 k / b, half the measured turn). The other
  is all angle.
- *The angle half, counted* (run, B1): in a web whose links are each longer by the share u at their middle,
  the six corners round a point no longer add to a full turn. Those missing angles, summed over the web on
  the far side of the light's path, come to -4.6888e-05 for a path 41 links from the mass, against
  -4.6886e-05 from the published curving of space over the same piece (1.0000), which is 2 k / b for a web
  that goes on for ever. Half the measured turn, from angles alone.
- *No single link holds an angle* (run, B2, an identity): with every link at a point longer by one and the
  same share, whatever the share, the missing angle is zero. Only a difference between the lengths round a
  point makes one. Her sentence is exact.
- *The correction to her sentence.* "Light bending is the angle" gives half the measured turn. The clock's
  slope gives the other half. Both come from the one share u, so one cause can still do both: by hand, if a
  link near the mass is shorter by u as seen from far away, a tick there longer by u, and light crosses one
  link a local tick, light's far-away speed is (1 - u)/(1 + u) = 1 - 2u, late by twice the clock's share
  (run, A2: 4 k / b, the measured turn).
- *Which way the lengths go is fixed by a measurement* (run, B3; A3 is its arithmetic): with the links
  SHORTER near the mass at the same count as far away, every angle changes sign and turns light away from
  the mass, cancelling the clock's half: no bending, against what is seen. What fits is more room along the
  way in than the way round allows for. That can be told two ways which no measurement tells apart: the
  same links, each longer; or links that shrink, with more of them along the way in (the published telling
  with shrinking rulers; general knowledge, to verify). **Asked of her once (24 December, chat):** by
  "tighter", does she mean more, shorter links along a stretch near a mass, or the same links pulled taut?
  **Her answer, the same evening: more, shorter links along a stretch near a mass.** That is the telling with
  the measured sign. What it leaves open, as prominent: her collapse takes cubes of space away near a mass
  and her remaining links "stretch to fill the gap", which is fewer and longer; nothing built says where
  more links near a mass would come from.
  **Her answer, later the same evening (24 December): no extra links.** *"no extra, more compact by
  contraction with the change in mass. more mass, contraction releases a wave of change, gravitational wave
  traveling at the speed of light along the face diagonals, then an updated set flow of dark light, a field
  of stable strength."* It replaces the reading just above, which we took from her quoting our question
  back. Run B3 still fixes the sign: "more compact" cannot be each link shorter at the same count. With no
  links made, two readings pass: (a) the contraction is the mass's own and the links around it are pulled
  toward it and are longer (her "mass collapses some space cubes" and "they stretch to fill the gap";
  Regge's route, a fixed wiring with lengths that change); (b) the web is drawn in from farther out, so
  more of the same links lie along the way in and none is made (the shrinking-rulers telling; the wiring
  round a mass is then not the regular one). A by-hand point of ours, unverified and not a finding: if
  matter is a fixed count of links, a link is the yardstick on the spot, so in a regular wiring rulers
  made of links find space flat and light bends by the clock's half alone; (a) therefore needs matter that
  does not stretch with its links, and (b) does not. Asked of her once which she means.
  **Her answer, the same night: (a).** The links around a mass are pulled toward it and are longer, and
  *"the bend is the angle formed between lengths that add up to the bent path light follows near mass"*. Run B1 agrees:
  with longer links the angles turn light toward the mass. What is left of the by-hand point above, now
  with a run under it: if the longer link is the whole cause of the slow clock (her vibration round a loop
  of a fixed count of links), light crossing that link is late by the same one share, which is run A1,
  2 k / b, half the measured turn. Twice the clock's share needs light to lose a share the clock does not:
  a loop that covers fewer links where the links are longer, or reading (b). Asked of her once: the same
  number of links in a proton's loop near a mass, or fewer? Her account of what feeds the field (turn-backs
  of the quarks on their box-diagonal paths, each releasing dark light) is in the notebook and
  `HYPOTHESIS.md`.
  **What the other half takes (ours, by hand, the same night, after her "so is the challenge explain the
  other half of the arc?").** Let a link near the mass be longer by a shares, a crossing slower for its
  length by b shares, and a proton's loop run over fewer links by c shares. The clock, slow by one share:
  a + b - c = 1. Light, late by two: a + b = 2. So c = 1 for every a and b. With a regular wiring the
  loop has to run over fewer links by one share near a mass; nothing else in these three numbers can
  supply the half. Reading (b) puts the same share in the count of links instead.
  **Her swinging ropes (hers, last that night): reading (b) with a mechanism.** A link near a mass bows
  like a swung rope: its ends sit closer and the rope keeps its length; what runs on it goes more slowly.
  By hand (ours): two shares, a pace and a step. A clock, going round a closed loop, loses the pace only.
  Light, which has to get somewhere, loses both: (1 - u) / (1 + u) told from far away, the ray of run A2,
  4 k / b. On the spot light still crosses one link a local tick. What a rule owes: the two shares equal
  (measured to about 2 parts in 100,000; to verify); and a wiring round the mass that is not the regular
  one, since counted in links the way in is longer than the circles allow by k ln(r2 / r1). Not shown by
  anything built.

**What this changes in the definitions.** D5's second number, "how slow a link is to cross for its
length", is not taken by her; it stays ours, a stand-in for runs. In her picture as she now gives it a link
has one number, its length or tightness; the vibration on it, the clock, follows that number; and the rest
of light's lateness is in how links of different length meet. Nearest published (general knowledge, to
verify, except Regge, read 23 December, `docs/reading/notes/regge_light_paths_2026-12-23.md`): Regge's
calculus, where space's curving is exactly the angle missing where pieces of given lengths meet; and the
"shrinking rulers and slowing clocks" telling of weak gravity (Dicke 1957; Puthoff's "polarizable vacuum"),
one number doing both. And in the flat blocks built for a still mass the clock is itself a length: the edge that
points along time is shorter nearer the mass, and that is the whole of how slow clocks enter (the same
Regge note, its answer 5; read in Brewin 1993). That edge joins one moment to the next; hers is a link in space.

**Not shown.** That her collapse makes links tighter near a mass by the share u; that a vibration on a
tighter link is slower by the same share; any of this on the box diagonals in three directions (the web
here is triangles in a plane). The state page's item 24 stands: the cube move as built leaves less room
near a mass, the opposite sign.
