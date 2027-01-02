# Geometry handover: the lattice, the tape, and what is known of each particle's loop (31 December 2026)

This answers your Document D, sections A to F. It is written by the AI session that has worked on the
geometry with the owner. It is a **partial** handover, as you allowed: everything that exists is here or
named here, and everything missing is said to be missing. Nothing was invented to fill a gap.

## 0. Read this first

**What is in the folder.**

| ID | File | What it is |
|---|---|---|
| CODE-1 | `tape_lattice.py` | One file, Python standard library only. Builds the lattice, carries the tape, checks the closing rule exactly, lists every small ring, and checks itself (23 checks, under a minute; 25 with `full`, several minutes). Its header defines G-1 to G-11. |
| DATA-1 | `geometry.json` | Written by CODE-1: the 24 steps, the 4 poles, the 8 turns as matrices, all 192 turns with kind, hand, colors and angles, the counts of small rings, and eight example rings (R-1 to R-8) with coordinates. |
| FIG-1 to FIG-8 | the drawings, PNG | Listed in section D.3 with what each shows and what in it has since been set aside. |

**Labels.** Your six labels, and the tags of the first packet message they correspond to.

| Your label | Written here as | Meaning here |
|---|---|---|
| My own established geometric rule | **[owner]** | her words, standing; quoted |
| My tentative idea | **[owner, leaning]** | her words, given as a question, a "maybe" or an "I think" |
| An AI interpretation | **[assistant]**, or **[agreed]** where she answered yes to an assistant's wording | not her words |
| A mathematically demonstrated consequence | **[exact]** | computed; the script is named |
| An experimentally tested result | **[measured]** | a measured number, with where it was read |
| An unresolved question | **[open]** | |

A seventh, which your list lacks and the record needs: **[set aside]**, tried and withdrawn, with the
reason. Rule numbers such as C1, P3, G4 are those of the first packet message.

**Three things to know before using any of it.**

1. **The closing rule, stated exactly.** The first packet message said a strip "must come back matching
   itself, up to a whole number of thirds of a turn". That was loose. The exact statement is G-9 below: the
   path itself must turn the tape by a whole number of thirds, that happens only when the path turns it by
   exactly nothing, and the twists on the loop must then add to a whole number of **turns**. Your Document
   B's g is therefore 0 for every loop that closes.
2. **A size limit kept on purpose.** No census of rings of 7 to 14 coils (42 to 84 tight turns) is in this
   handover, and CODE-1 refuses loops above 36 tight turns. The owner has a prediction about those sizes
   that she has not yet written down, and she has asked that they stay unread until she has. Please do not
   lift the cap, and do not report counts in that range back to her.
3. **Two things are both called "color".** A *point* is black or white (G-1). A *step* has one of three
   directions, x, y or z (G-2), and it is this that the owner's working page ties to a quark's color.
   They are different things. This document says "point color" and "step color".

## A. Fundamental geometry

All of section A is **[exact]** unless marked, and all of it is checked by CODE-1 (check numbers K1 to K25).
Her words for it, **[owner]**, 28 December 2026: "imagine a piece of tape arriving in a corner, sticky side
up. there are 8 different options of directions it can go on and still be on a box diagonal path,
including reversing and back where it came. each of those 8 paths, plus the rule that if it is to turn its
end in a twist, it must be in an increment of 2/3, with a direction." And, 30 December: "Tape closing and
twist in thirds are kept."

**G-1 Points.** The points of a cubic lattice with whole-number coordinates. A point is black if x + y + z
is even, white if odd. A link joins two points one unit apart, so it joins black to white.

**G-2 Steps.** A path moves along box diagonals: the long diagonal of a box 1 × 1 × 2, one of the 24
vectors (±2, ±1, ±1) and their rearrangements. Length √6. A step joins two points of one point color, so
**a loop lies wholly on points of one color** (K3, K17). A step's *step color* is the direction its box
points: the entry that is 2.

**G-3 Poles.** The cube's four corner lines: (1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1).

**G-4 Turns.** The next step is the last one turned a third of the way round (120°) one of the four poles,
either way. Eight next steps from each step, 192 turns in all. As matrices: for the pole s = (s₁, s₂, s₃)
the turn is S·C·S or S·C²·S, where S is the diagonal matrix of s and C sends (a, b, c) to (c, a, b). All
eight are in DATA-1 (`turn_matrices`). Straight on and straight back are not among the eight.

*[open], not yet asked of her:* her words include "reversing and back where it came", and the eight used
here leave those out. A fresh reader found a third reading, the eight steps that share the arriving
step's color, which include straight on and straight back. Every count in this handover uses the eight
thirds of a turn.

**G-5 Kinds of turn**, by the angle between the step and the pole. From every step there are two tight
turns, four wide bends and two folds (K1). Every turn changes the step color, four to each of the other
two (K3).

| Kind | step · pole | The path bends by | The tape's end turns by (G-7) |
|---|---|---|---|
| tight turn (the turns of a tight spiral) | ±4 | 33.56° | A = arccos(−5/11) = 117.036° |
| wide bend ("loose turn" in the scripts) | ±2 | 99.59° | B = arccos(1/5) = 78.463° |
| fold ("flat turn") | 0 | 120° | nothing |

A wide spiral is √7 = 2.646 times as wide as a tight one.

**G-6 Hand.** For a tight turn or a wide bend: the sign of (step · pole) times the sense of the turn;
+1 right-handed, −1 left-handed. A fold has no hand. The eight ways on from the step (2, 1, 1):

| Next step | Kind | Hand | Step color |
|---|---|---|---|
| (1, 2, 1) | tight | right | y |
| (1, 1, 2) | tight | left | z |
| (−1, −2, 1) | fold | none | y |
| (−1, 1, −2) | fold | none | z |
| (1, −2, −1) | wide | left | y |
| (−1, −1, 2) | wide | right | z |
| (−1, 2, −1) | wide | left | y |
| (1, −1, −2) | wide | right | z |

**G-7 The tape.** A flat strip carried along the steps. At a corner compare two ways of carrying it: the
*plain fold* (the least rotation that takes the old step to the new) and the *rigid carry* (the turn's
own rotation about its pole). They differ by a turn of the tape about its own length: nothing at a fold,
A at a tight turn, B at a wide bend, each with the sign of the hand, on all 192 turns (K5). The cosines
−5/11 and 1/5 are exact.

**G-8 Round a closed run of steps** the plain folds bring the tape back turned by

    −( (net tight turns) × A + (net wide bends) × B )

where "net" is right-handed less left-handed (K6: 3,000 random closed runs, to 10⁻¹⁵ of a turn). The
reason: the rigid carry brings the tape back unturned round every closed run, because no symmetry axis of
the cube lies along a step; and turns about the tape's own length add.

**G-9 Closing as tape.** The tape's end may also be turned about its own length in thirds of a turn: a
twist. The strip meets itself when G-8's turning and the twists together make a whole number of turns.
G-8's turning is a whole number of thirds only when both nets are zero. Proof in outline: A and B are the
angles of the unit numbers (−5 + 4s)/11 and (1 + 2s)/5 with s² = −6; a whole number of thirds would make
a product of their powers equal to 1; reading s as 7 and keeping remainders on division by 11 forces the
power of the first to be zero, and remainders on division by 5 then force the second (K7 to K9; K8 also
checks it by exact arithmetic for nets from −24 to 24). The same holds for any whole-number part of a
turn in place of thirds. So:

- **E-1** A loop closes as tape only if its right- and left-handed tight turns balance and its wide bends
  balance. The path then turns the tape by exactly nothing.
- **E-2** Its twists then add to a whole number of turns: 0, ±3, ±6, ±9 … thirds. A fresh reader's
  caution, which stands: once both nets are zero this is true by definition of closing; it is not by
  itself evidence about charge.
- **E-3** A loop with all its coil of one hand never closes as tape, however long. Such loops do close
  in space (K24: 236 with four corners and stretches to 6; example R-8).
- **E-4** A fold turns the tape's end by nothing, so the closing never asks a fold to hold a twist.

This geometry has had one outside review of its own (30 December), which proved E-1 again in its own way.
The four-step proof and the scripts behind it have had no other outside reader.

**G-10 Rings.** A ring is a closed run of steps that visits no point twice. *Not tested in any census:*
whether two steps pass through each other between lattice points. In one census of 115 symmetric rings
two did.

**G-11 Words on a ring.** A *stretch* of coil is a run of tight turns of one hand. A *corner* is a fold or
a wide bend. A *zigzag* is a tight turn of one hand followed at once by one of the other; it is flat and
no spiral.

## B. Curls, coils and twists

**B-1 A stretch of coil** **[exact]** runs straight along one pole: three tight turns of one hand are one
turn of the spiral and move the tape four cubes along the pole's line, for example (2,1,1) + (1,2,1) +
(1,1,2) = (4,4,4). Every fold and every wide bend moves the tape onto a different pole (after a fold the
new pole is 109.5° from the old).

**B-2 A coil** is counted as six tight turns **[assistant; the count of six goes back to her yes of 28
December to "a right-handed stretch of tight spiral with its left-handed mirror stretch": "i think so"]**.
**[exact]**, found by a fresh reader the same day: in no ring read is every stretch a whole number of
turns, and few have right and left stretches of matching lengths; only the totals balance. So "a coil"
is a unit of count, six tight turns, not a shape that can be pointed to on a ring. **[owner]**: "I think
if the coil is the same diameter and the tighter one that is a simpler picture."

**B-3 The hand of a coil.** **[owner]** 30 December: "I accept multiple kinds/ curl handedness".
**[owner, leaning]**: "I could see changing handedness at a fold". **[set aside by her the same day]**:
"all matter coil is the same handedness" (E-3 stops it). **[exact]**: a mirror reverses the hand of every
tight turn and wide bend and keeps every point color; a shift by one link swaps every point color and
keeps every hand (K10, K11). So the hand of a coil is not the point color. **[assistant]**: the record
gives a twist's sign, and so curl against anti-curl, by the point color; then the two hands of a coil are
not a curl and an anti-curl. **[open, hers]**: whether the two hands differ in anything.

**B-4 A change of hand** **[exact]**. In the families of section C a stretch is one hand from corner to
corner, so there the hand changes only at a corner. With no corner between, it is a zigzag (G-11). Of
96,866 rings of up to 12 steps that hold a tight turn, 18,404 hold a zigzag (K25). Rings with a zigzag
exist in each of the three families of section C (found by the outside reviewer of the geometry and made
again here: four folds at 12 tight turns; three folds and two wide bends at 8 and at 10; six folds at 8).
**[open, hers]**: whether a particle's loop may hold a zigzag.

**B-5 A wide bend.** **[agreed; her answer was "Yes, proceed"]**: a wide bend is made only where opposite
twists pull a loop back on itself, so an electron has none. Her words behind it: "It seems like it could
be fixed and defined by certain arrangements of the twist. In a neutrino, both twists want to be close
together, but as they move along vibrating paths, they will be moved closer and farther apart." Not yet
run as a count.

**B-6 A fold.** **[owner]** 30 December: "Yes a loop can have folds w/o twist." and "folds without twist
are allowed, they are all involved in fold though, twists are". This replaced her line of 28 December
that no corner goes without twist **[set aside by her]**. **[owner]**: "3 folds are related to the 3
colors. where possible, the fold will occur on the twisted coil segment."

**B-7 A twist** **[owner]** is the tape's own end turning about its length, in thirds, with a direction:
"the step it's better to think of as 2/3. 1/3 is a 2/3 going the wrong direction." **[owner]**: "I mean
the size of the bend is an increment of 1/3." **[exact]**: a mirror reverses a twist as it reverses a
coil's hand, at every one of the 192 turns, so a twist that turns against its coil's hand still does so
in the mirror. That is her own correction of us: "the coil also reverses, so a canceling would stay
canceled, and add would stay add". **[open, hers]**: where on a loop a twist sits (at a fold, on a
stretch of coil, on which stretch).

**B-8 A curl** has **no geometric definition on this lattice**. In the record it is a loop's unit of
circulating energy; it comes as curl and anti-curl; a full curl is worth four thirds of twist (W1).
**[owner, working assumption, 28 December]**: three folds make one curl, so a ring of six folds holds two.
**[owner]** 29 December: "a curl for each quark -> but not in an electron." A **half curl** (her photon,
P6) has no geometry either. *Missing, and needed by your layer 1:* what on the tape a curl is.

**B-9 An anti-curl against an opposite-handed curl** (your first question of section 2). An older
standing line of hers gives the sign of a twist, and matter against antimatter, by the point color of the
diagonal it sits on. By B-3 the hand of a coil is not that. Later **[agreed]**: an antiparticle is the
mirror image of its particle, every twist turned the other way and every coil of the other hand (M2); and
**[owner, leaning]**: the sign of a charge may be "the twist direction in relation to the curl direction"
(C3). These have not been reconciled **[open, hers]**. One exact fact bears on it: a mirror standing on a
plane of points keeps every point color and one standing halfway between swaps them, so "mirror image"
and "the other point color" do not contradict each other.

**B-10 Four things all called "cancel"**, to be kept apart (your request in section B):

| What cancels | Against what | What it decides | Status |
|---|---|---|---|
| a twist | a twist of the other direction on the same loop | the charge (net twist, C1) | **[owner]** |
| the tape's turning at tight turns of one hand | the turning at tight turns of the other hand | whether the loop closes (E-1) | **[exact]** |
| a twist | thirds of the curl it sits on | the weight (W1: the square of the thirds left) | **[owner; wording agreed]** |
| a spin | another spin | the particle's spin (S2, S3, and the rule of the second message's item 9) | **[owner]** S2; the rest **[agreed]** |

**[open, hers, asked 31 December]**: whether a twist cancels thirds of its curl whichever way it turns,
or only when it turns against the hand of the coil it sits on (her leaning S5 speaks of a combination
"where coil direction adds to twist direction rather than cancels"). The neutrino's weight turns on it.

## C. Placement and exclusion rules

**C.1 Forced by the geometry** **[exact]**. Counts are of rings through one first step, each ring listed
once whatever step it starts on; rings that differ by a rotation or mirror of the lattice, or by
direction, are listed separately.

| ID | Statement | Where checked |
|---|---|---|
| E-5 | Rings that close as tape: at 3 steps only the triangle of three folds; at 4 steps only four wide bends of alternating hand; none at 5, 6 or 7 steps; many from 8 steps on. | K12 to K16; DATA-1 `small_ring_counts` |
| E-6 | Three corners hold no coil, at any length and for either hand: a stretch lies along one pole, every corner moves the tape to a different pole, and no three of the four poles lie in one plane. A loop with coil needs four corners or more. | K18; proved for every length in the project's script `three_corner_why_look.py` |
| E-7 | Four folds joined by stretches: 4, 8, 16, 20 … tight turns, the multiples of four that are not multiples of twelve (to 116). At every size to 36 it has two stretches of each hand. | K19 |
| E-8 | Five folds: none (stretches to 14). Five corners of any kind: always exactly three folds and two wide bends of opposite hand, at 4, 10, 16 … tight turns, one for every whole number of coils with four tight turns over. | K20 |
| E-9 | Six folds joined by stretches: every multiple of six tight turns from 18 up. | K21 |
| E-10 | On a loop with three-way symmetry the three matching stretches are of one hand. The smallest ring that is one piece laid down three times and holds coil has nine corners. With no symmetry asked for, the smallest ring with three equal stretches of one hand at equal distances has eight wide bends and no fold. | the project's scripts `same_hand_stretches_look.py`, `eight_corner_look.py`; not in CODE-1 |
| E-11 | In a ring of three folds and two wide bends the coil is four stretches (two of each hand) or five (three and two): on fifteen and on twenty-four of the 39 such rings to 34 tight turns. None holds exactly three. | the project's script `coil_twist_combo_look.py`; not in CODE-1 |

E-7 to E-11 are about rings **without a zigzag**. With zigzags allowed there are more rings at other
sizes (B-4), so "the sizes of a family" always carries that limit.

**C.2 What the geometry does not give** **[exact, as an absence]**.

- **No count of coils.** Each family closes at every whole number of coils (E-8, E-9; six folds checked from 3
  to 230 coils). Closing picks no size. *Coil counts have not been calculated from geometry
  anywhere in the record:* every count of coils quoted (about 134 for a proton, 13 for a muon) was chosen
  to match the measured weight.
- **No stop to spreading.** Nothing geometric limits twist to three curls. By the weight rule W1 five
  single thirds on five curls weigh less than up-up-down beside two bare coils (45 parts against 49).
- **No three colors from three folds.** E-8 says a five-cornered ring always has exactly three folds, and
  K3 says every turn changes the step color. Neither has been shown to give a three-valued label that
  each quark carries differently, or what a swap of two quarks does to a loop. Her line (B-6) is where
  that would attach **[open]**.
- **No limit on what one cube holds.** One turn of a spiral passes through six unit cubes, two of them on
  its pole's line; no bound follows.

**C.3 Introduced to match a measurement, or chosen** (not forced).

| Choice | Status |
|---|---|
| A proton's or neutron's loop is a ring of three folds and two wide bends | **[assistant]**; which of the 39 rings, if any, is not known |
| An electron is the triangle; a neutrino is the ring of four wide bends | **[assistant]**, from her decisions of 28 December; see D.1 |
| A muon is a ring of six folds | **[agreed; her answers were "Sounds right", "Muon sounds right"]** |
| The count of coils in any particle | fitted to its measured weight; of the coil's weight she says "Agreed it is a fit" |
| A curl's weight is the *square* of the thirds left | **[owner; wording agreed]**; the square is the one choice in it |
| What a charge costs (W2) | borrowed from a published estimate of a charge's self-energy; the cost of showing a color was set after seeing the numbers |
| Three curls for three quarks, one for an electron | **[owner]** (P3) |

**C.4 Arrangements that fail, and why** **[exact unless marked]**.

- All coil of one hand: the tape cannot close (E-3).
- Coil on a loop of three corners: impossible (E-6).
- Six folds with six equal stretches of alternating hand: none closes, at one to four tight turns a
  stretch (a guess of ours that failed).
- Three ups on the ring of four folds: it has two stretches of each hand, so three alike twists do not
  sit alike, and in our drawing they were 6.4, 6.4 and 9.0 cube edges apart. **[set aside on her
  objection]**.
- Document B's worksheet rows for the neutrino (−4 thirds), the muon (−7) and the charged pion (−1): by
  E-2 they do not close as tape.

## D. Particle arrangements

"Developed" below means a ring has been named and read from the lattice. Nothing is invented for the rest.

### D.1 What exists for each particle

| Particle | Loop | Twists | Status and gaps |
|---|---|---|---|
| Electron | R-1, the triangle: three folds, no coil possible (E-6) | three thirds of one direction, "sharing one curl" (P1); earlier, a third at each fold | ring **[assistant]**, thirds **[owner]**. Whether the three thirds sit at the three folds is **[open]**. |
| Positron | the mirror image of the electron's (M2) | the three thirds turned the other way | **[agreed]**; see B-9 |
| Neutrino | R-2, four wide bends of alternating hand on two step colors; three ways to lay it | "2/3 each way" (P2): net zero, closes by E-2 | ring **[assistant]**. How its curl is "cancelled completely" when the two twists turn opposite ways is **[open]** (B-10). |
| Antineutrino | not developed | | under M2, the mirror image; R-2's own mirror image has not been compared with it |
| Photon | none | "full spin on half a curl" (P6) | no geometry; a moving state is not treated |
| Muon | a ring of six folds (R-5 is the smallest with coil, 18 tight turns) | seven thirds: "4 of the 7 the neutrinos canceling pairs", three for its charge (P5) | ring **[agreed]**. By E-2 seven thirds of one direction do not close; four of them as two each way do (net −3). By the spin rule S3 it must hold an odd number of curls with twist. Thirteen coils is a fit. |
| Tau | six folds, near 222 coils | not laid | **[assistant]**, proposed only; rings of six folds close at every whole number of coils checked (3 to 230) |
| Up, down | a quark is one step on a box diagonal: up +2/3, down −1/3 (C2) | | **[owner]**. A quark's color is "the direction its two-cube box points", from her working page with no words of hers on record. |
| Strange | not defined (P8) | | |
| Proton, neutron | the 39 rings of three folds and two wide bends to 34 tight turns, all under six coils (R-3 and R-4 are two of the smallest) | 2, 2, −1 and 2, −1, −1 thirds, a curl each (P3, P4) | ring **[assistant]**. Which ring, which stretches hold the quarks, and where the twists sit are **[open]**. **[owner]**: a proton "is not 3 way symmetrical because it doesn't have 3 of same"; "a loop is like a proton, it has 67 coils w no twist and wide bends/folds between". Her 67 and the fitted 134 are not reconciled. |
| Delta + and 0 (the heavier up-up-down and up-down-down) | no ring of their own | the same thirds as the proton and neutron | what differs between the light and the heavy one in her picture is **[open]**. **[owner]**: "Heavy means no cancel 3/2 spin". **[owner, leaning]** (S5): the coil's direction adding to the twist's in the heavier one. |
| Delta ++ and − (three alike) | not found | 2, 2, 2 or −1, −1, −1 | **[owner]**: "3 equidistant"; "A coil holds each quark. Then they spread to balanced distances". By E-10 three alike twists on a three-way symmetric loop all add or all cancel. No ring is chosen; the puzzle is drawn in FIG-7 and FIG-8. |
| Lambda, sigma, xi, omega | not developed | | need the strange quark |
| Pions, kaons, rho | not developed | | whether a pion is no loop, one, or a loop with an anti-loop is **[open]**; the count of loops (K1) balances the measured decays only with a pion counted as none |
| W, Z, heavier quarks | not developed (P8) | | |

### D.2 Alternatives tried and set aside

| What | Why |
|---|---|
| A coil as a mirror pair of whole turns | no ring read is made of whole turns (B-2) |
| No corner without twist | replaced by her: a fold may go bare (B-6) |
| All matter coil of one hand | E-3 |
| A flat step carrying each third of twist | replaced by her the same day: twist is the tape's own end turning (B-7) |
| Three ups on the ring of four folds | C.4 |
| "Three alike need nine corners" | wrong: the symmetry is enough and was never shown to be needed (E-10) |
| The neutrino as two half-twist loops of opposite hand | replaced by her, 27 December: two thirds of twist each way |
| "Twist types want to be close to opposite" as the source of the 294 MeV between the two up-up-downs | our reading, and wrong; her line itself is back as an open leaning |

### D.3 The drawings

Every shape in FIG-2 to FIG-8 is read from the lattice; where quarks or twists are shown they are placed
for the drawing only. None is a result.

| ID | File | Shows | Superseded in it |
|---|---|---|---|
| FIG-1 | `tape_corner_rules_2026-12-28.png` | the eight ways on from a corner; what each does to the tape; a twist in steps of two thirds; a spiral and its mirror image | panel b's title, "a tight turn carries almost a third of twist": by G-9 the 117° is not a third and never adds up to one. Panel d's caption "the anti": the two hands are not curl and anti-curl (B-3). |
| FIG-2 | `three_up_question_2026-12-30.png` | the bare triangle beside a five-cornered ring of 10 tight turns, one scale | |
| FIG-3 | `three_up_four_folds_2026-12-30.png` | the five-cornered ring with each quark on its own stretch; the triangle; the ring of four folds with three ups | panel c, set aside (C.4) |
| FIG-4 | `three_up_equal_thirds_2026-12-30.png` | the four-fold ring with the hand of each stretch; the smallest ring of nine folds that is one piece laid down three times; the smallest of three folds and six wide bends | |
| FIG-5 | `coil_hand_2026-12-30.png` | a coil of each hand; a change of hand at a fold; a zigzag | the coils are sketches, smoothed and widened |
| FIG-6 | `up_up_down_two_weights_2026-12-30.png` | the proton beside the heavier up-up-down as they stand in the standard theory | not her picture; no count of ours |
| FIG-7 | `three_ups_puzzle_2026-12-30.png` | a five-cornered ring with up, up, down all cancelling; the same with one twist moved so that it adds; three ups on a three-way symmetric loop | |
| FIG-8 | `three_ups_puzzle_v2_2026-12-30.png` | FIG-7 with each twist as one colored step of its coil, the down beside an up across a fold | |

Of her own drawings the record holds two photographs of 5 November (a roll of tape as a cone; a
whiteboard coil), from before the tape picture. They are not included.

## E. Mathematical resources

### E.1 Equations

| ID | Equation | Derived, assumed or fitted |
|---|---|---|
| EQ-1 | cos A = −5/11, cos B = 1/5 | derived (G-7) |
| EQ-2 | plain-fold turning round a closed run = −(t·A + w·B), t and w the nets | derived (G-8) |
| EQ-3 | closes as tape ⇔ t = 0 and w = 0; then twists add to a multiple of three thirds | derived (G-9) |
| EQ-4 | charge = net twist, in thirds (C1) | **[owner]**; with EQ-3 a closed loop has whole charge |
| EQ-5 | parts of one curl = (4 − k)², k the thirds of twist that cancel on it: 16, 9, 4, 1, 0 (W1) | assumed: the square. In your notation Σ(4h + T)² adds a sign for the hand, which is your R7 and is **[open]** here (B-10) |
| EQ-6 | one part u = mₑ / (1 + sₑ) = 0.4332 MeV, with s = (3α/2π) ln(Planck mass / m) × charge² (W2) | calibrated on the electron; the form of s is borrowed |
| EQ-7 | a coil = 16 u = 6.93 MeV, every coil the same (W5) | assumed |
| EQ-8 | N coils = (measured weight − parts) / 6.93 | **fitted**: this is how every count of coils was got |
| EQ-9 | spins: a half spin for each curl that holds twist; spins may cancel in pairs (S3) | **[assistant]** from S1 and S2 |

### E.2 Code and data

CODE-1 and DATA-1 are complete in themselves. The project's own exploratory scripts are longer, were
written as the questions came, and are not all included; by name, with what each established:
`tape_rings_look.py` (the lattice, the eight turns, every ring to 12 steps, the families, the closing
formula; CODE-1 is cut from it and gives the same counts); `tape_closing_proof_look.py` (G-9's proof,
step by step); `three_corner_why_look.py` (E-6); `same_hand_stretches_look.py` and `eight_corner_look.py`
(E-10); `coil_hand_look.py` (B-3, B-4); `mirror_twist_look.py` (B-7, B-9); `coil_twist_combo_look.py` and
`down_next_to_up_look.py` (E-11, and where up, up, down can sit on the 39 rings); `shape_numbers_look.py`
and `arrangement_by_makeup_look.py` (radii and charge spread on the 39 rings, read through assumptions
about where weight and charge sit). Any of them can be sent as is.

**How a ring is generated and checked.** Walk the eight turns from the step (2, 1, 1), meet in the middle,
keep runs that return to the start and visit no point twice (G-10), keep those whose nets are zero (G-9).
For larger rings: corners joined by stretches of tight turns of one hand, the same tests. CODE-1 checks
its fast search against a plain one at 3 to 7 steps (K15).

**Coordinates of the 39 rings** of three folds and two wide bends are not in DATA-1 (it holds R-3 and
R-4). They can be written out on request.

### E.3 What has been tested against a measurement, and how it came out

All of this is in the two packet messages and your Documents A and C; nothing geometric has yet produced
a number that was not put in. For the geometry specifically: on the 39 rings the charge radius comes out
at 0.12 to 0.16 of the tape's length, and with the published pull between quarks a proton's tape is about
1 fm, so the radius is short of the measured 0.84 fm by a factor of at least 2.5 (item 19 of the second
message, with its assumptions in our reply to your Document C).

## F. Your seven questions of section 2, answered from the record

| Your question | Answer | Label |
|---|---|---|
| What distinguishes an anti-curl from an opposite-handed curl? | In the record, the point color distinguishes curl from anti-curl; the hand of a coil is not the point color. Whether the two hands differ in anything is not decided. | B-9: **[exact]** for the separation; **[open, hers]** for the rest |
| Can opposite twists remain present while cancelling electrically? | Yes in her picture: "spin needs twist present, not net twist, so the neutrino spins" (S1). What they then weigh is not settled. | **[owner]**; weight **[open]** |
| What prevents unrestricted twist spreading? | Nothing found. | C.2 |
| Do three folds imply three colors? | Not established. A five-cornered ring always has exactly three folds. | E-8 **[exact]**; the link **[owner]**, untested |
| Can geometry explain the spin combinations of identical and different quarks? | Not yet. It would have to say what a swap of two quarks does to a loop. One exact fact: on a three-way symmetric loop the three matching stretches are of one hand. | **[open]**; E-10 |
| Do bends and folds contribute to tape closure? | A fold: nothing. A wide bend: B, with the sign of its hand. A tight turn: A. Both must balance. | G-7 to G-9 **[exact]** |
| Can equilibrium and geometry determine coil counts without measured masses? | Not so far. Closing allows every whole number of coils in each family. Sizes of 7 to 14 coils are unread on purpose (section 0). | C.2 |

**What we would ask of you.** Check G-9's proof and CODE-1 first; everything else stands on them. Then
say which of the gaps above your four layers cannot do without. Do not fill them.
