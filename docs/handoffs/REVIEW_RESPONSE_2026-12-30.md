# The outside review of 28 to 30 December 2026: what was checked of it, what held, what it got wrong, what was done

Rule 12 of `CLAUDE.md`: a red-team pass is recorded with what it found and what it got wrong. The review as
received is `REVIEW_REPORT_2026-12-30.md` in this folder. The owner pasted it into the working session on 30
December 2026 (UTC) with no words of her own. It is the reply of a read-only session of another model family
to `REVIEW_HANDOFF_2026-12-30.md`. This page is the one home of the check; other pages link here.

**One limit, in the reviewer's own words:** "I received the earlier audit before discovering the review
specification. Consequently, this was an independent mathematical and computational review, but not a fully
blind one." It wrote its own enumeration code and did not import ours.

Who checked: the working session alone, the day it arrived. Each claim says how it was checked: **run** (made
again here with this repository's lattice code: `sandbox/review_recheck_look.py`, output kept as
`sandbox/out/review_recheck_look_run1.txt`), **by hand** (arithmetic, shown), **read** (the lines opened), or
**not checked** (taken as the reviewer's statement). Of the reviewer's published sources we had read two in
their own text before (Isgur's paper; Abele and Leeb's review). The others are "the reviewer's source, to
verify" (rule 1).

## 1. The answer first

**The closing rule stands, and nothing in the range passes the owner's bar.** The reviewer proved again, its
own way, that a loop closes as tape only with its two hands in balance, at every size and for any
whole-number part of a turn. It reproduced every count of ours it tried. It then found twelve errors it is
sure of and seven things it thinks overstated. We checked sixteen of the nineteen; all sixteen hold. We
found nothing in the report that is wrong (section 4).

Three findings change what to test next.

1. **The families of rings were counted with a restriction that matters** (its 1.1; run). A loop may hold a
   zigzag: a tight turn of one hand followed at once by a tight turn of the other, with no fold or wide
   bend between. Our searches by stretches leave such loops out, and the handoff said so and left open
   whether they occur in the families. They do, in all three: four folds at 12 tight turns; three folds and
   two wide bends at 8 and at 10; six folds at 8. All four of the reviewer's examples close, visit no point
   twice, have no steps crossing, are balanced, and close as tape. So "4, 8, 16, 20", "4, 10, 16, 22" and
   "18, 24, 30, 36" are the sizes of rings *without a zigzag*, and the 39 rings of a proton's kind are a
   restricted sample. Whether a particle's loop may hold a zigzag is the owner's to say. Her leanings of 30
   December point one way ("But yes I could see changing handedness at a fold"); she has not decided it.
2. **With point twists and the weight at the twists, the rule of 29 December cannot give the neutron's
   lead** (its 1.3; by hand and run). The two formulas were in two different looks and had not been put
   together. The proton's radius fixes the distance between its two alike twists at 1.4561 fm (root 3 times
   0.8407). The charge part of the neutron's lead by pairs depends on that distance alone: 0.330 MeV. The
   rule needs 1.201 MeV. The neutron would then be 2.165 MeV above the proton against 1.293 measured: 0.872
   MeV unexplained. No triangle changes this, since the third twist's place does not enter. Mixing the three
   versions on any one of the 39 rings gives at most 0.604 MeV. *Kind of objection: a measurement, after the
   arithmetic; what it stops is the combination of four assumptions (point twists; the weight at the three
   twists in equal parts; the same arrangement for proton and neutron; the charge part by pairs), not her
   picture.* Something has to give: the twists are spread, or the weight is not at them, or the rule lacks
   a part.
3. **The charges "spread along stretches" were not spread when their electric energy was summed** (its 1.2;
   run). `shape_numbers_look` takes squared distances along whole steps and 1/distance between the middles
   of steps. Done over whole steps the electric number changes by up to 14.6 percent, and the counts
   change:

   | Of 1,287 placements and versions | Middles of steps (the look) | Whole steps |
   |---|---|---|
   | within a tenth of the neutron's spread | 58 | 58 |
   | within a tenth of the needed charge part | 39 | 43 |
   | within a tenth of both | 3 | 7 |
   | reaching the needed charge part | 33 | 49 |
   | of those, under 22 tight turns | 0 | 3 |
   | inside the spread's measured error and within a tenth of the charge part | 0 | 2 |

   Our "none below 22 tight turns" was the approximation's doing. This is no result either way: 1,287
   placements against two numbers known beforehand. The reviewer also moved each target by 10 and 20
   percent either way and found as many near-hits or more at 18 of the 24 other pairs of targets (not
   checked by us).

**What we told the owner that this corrects.** On 30 December we answered her question about the heavier
up, up, down with "In print the only difference is which way the three spins point." That is too strong (its
1.11). The proton and the heavier particle hold the same three kinds of quark and differ in two things: the
total spin (a half against three halves) and the total isospin, the label that says how the state behaves
when up and down are exchanged (a half against three halves). The heavier one is not a proton with one arrow
turned over. The notebook has a correcting entry, and she is told in chat.

## 2. Errors it is sure of, one by one

| | Finding | Checked | Result | Done |
|---|---|---|---|---|
| 1.1 | Rings with a zigzag exist in all three families, at sizes already searched | run | **Holds.** Its four examples: 16, 13, 15 and 14 steps; 5, 2, 1 and 1 zigzags | Record scoped to "rings without a zigzag"; asked of her (section 5) |
| 1.2 | 1/distance by midpoints changes the counts | run, at 24 and at 72 points a step; shared ends by formula | **Holds**, to the reviewer's digits (its example: −0.167799; 0.698604 by midpoints; 0.735638 over whole steps) | Brief, handoff and the look's header corrected |
| 1.3 | Radius and charge part together fail | by hand; run | **Holds**: 1.45614 fm; 0.32963 MeV; needed 1.20117; 2.16487 against 1.29333; short 0.87154; largest ratio of fold distances 3.94277; bound 0.352493 against 0.701283 needed | Recorded as a restriction (brief, test 11; handoff, section 3) |
| 1.4 | The closing formula is written with the wrong sign | read | **Holds.** The header and the handoff have (net tight) × A + (net wide) × B; the code has minus that, rightly. The balance does not depend on the sign | Header, handoff and `HYPOTHESIS.md` corrected; the notebook's entry is left and the new entry says so |
| 1.5 | "A cube holds a quarter of a turn" is the spiral's advance, not what a cube holds | read; run | **Holds.** One turn moves the tape (4, 4, 4). Its three steps pass through six unit cubes, two each, and two of the six are on the line of travel. The look printed the first coordinate of the displacement as "cubes" | Reworded in the handoff, `HYPOTHESIS.md`, `STATE.md` and the look |
| 1.6 | "A right and a left stretch of the same length" was a different test | read | **Holds.** The look asks that *every* stretch have a partner of the other hand and the same length (72 of 176 and 20 of 884). Its counts for *at least one* such pair (156, 212, 416, 596 at 3 to 6 coils) were not rechecked. Equal length does not make two stretches mirror images | Reworded |
| 1.7 | Some rings "that do not cross themselves" do | read; run | **Holds.** `_simple` checks points, not steps. Of the 115 rings of one piece laid down three times, 2 have steps that pass through each other (9 steps, no coil; 24 steps, 12 tight turns): 113 without crossings, 112 of them with coil. The 39 rings of a proton's kind: none. Its "two among the 684" was not rechecked | Reworded; the look's printed words corrected |
| 1.8 | The neutrino faces three lines that cannot all hold | read | **Holds.** Four wide bends and no fold (the handoff of 28 December); two thirds of twist each way (hers); and our sentence "with no fold it holds no twist by her words", which read her "they are all involved in fold though, twists are" as a rule for every twist | Our sentence reworded as a reading; the conflict listed as open, hers |
| 1.9 | The muon's thirds are counted three ways | read; by hand | **Holds.** Six places, seven thirds in all, three net: six single thirds cannot net three (a sum of six odd numbers is even). The 15.17 coils is for an electron's three thirds on one curl, coils paying nothing; the seven laid as four and three give 15.17 to 15.18 | The three counts named in the handoff |
| 1.10 | A lower limit on the proton's life was written as a measurement of pinching | read | **Holds.** No proton has been seen to disappear; a proton that never pinches fits the limit. That a neutron's decay is a pinch is the hypothesis's reading | Reworded in the handoff, `HYPOTHESIS.md` and `STATE.md` |
| 1.11 | The answer on the heavier up, up, down | read | **Holds** (above). Its sources, the Particle Data Group's tables for spin and isospin, were not opened by us in this session | Notebook entry; told to her |
| 1.12 | "Unread" needs a qualifier | read | **Holds.** `energy_ledger_look families` (29 December, in commit `52611d9`) accepts a ring of a growing family at each size only if no two of its steps cross, up to 230 coils. That is a yes or no on chosen rings of 7 coils and more. The census, how often rings come close, is uncounted. Our handoff to the reviewer said "nobody has counted it", which was too strong, and named that mode as one to run. The reviewer did not rerun it | Recorded in the handoff and `STATE.md` |

## 3. Things it thinks wrong or overstated

| | Finding | Checked | Result | Done |
|---|---|---|---|---|
| 2.1 | The "middle" of a stretch decides the equidistance result | not checked | Taken as stated: eight corners, six tight turns, three equal stretches of one hand at the corners of an equal-sided triangle: 1 shape by the average of the points (ours), 7 by the point halfway along, 0 by the middle of the tape's own weight | Listed as open, hers: where on a stretch a twist sits |
| 2.2 | "The measured sign puts the twists..." is still too sure | read | **Holds.** The table beside it shows exceptions and more than one fold allowed | The handoff's paragraph reworded |
| 2.3 | "Shuffled" differences were not shuffled | read | **Holds.** Each difference has a random 0 to 12 MeV added. It tests how the score stands up to such changes, not how likely a unit is by chance | Label corrected in `curl_each_look.py` |
| 2.4 | The spin look's error leaves out that its three parts come from the same draws | read | **Holds.** The coefficient, a quarter, is algebra and is not in doubt; its printed error is | Owed: the whole number formed batch by batch |
| 2.5 | A push that is not electricity is not yet a force a measurement can exclude | read | **Holds as a caution.** "Must have that strength" is true only inside the rest of the assumed mechanics. Its source for a published short-range push between nucleons was not opened | The handoff's section 7 reworded |
| 2.6 | Six places disagree with the current definitions | read | **Holds**, all six | Four corrected; two lines of `HYPOTHESIS.md`, Part 2, marked (section 5) |
| 2.7 | The neutrino's bound is out of date | by hand | 0.45 eV in place of 0.8 (the KATRIN measurement: the reviewer's source, to verify) moves our bound on a wide bend from 4.6 to 2.6 × 10⁻⁷ parts | Noted in the brief |

**Its answers to the handoff's Parts A and B.** Every count of ours it made again came back: the eight
turns and their cosines; 96,866 loops to 12 steps and 18,404 with a zigzag; 17, 86 and 684 one-handed
rings; 39 rings of a proton's kind, with 28 tied, 30, 27, 35 and 4; the table of signs (30, 0, 3 against 6,
27, 11); 115 rings of one piece laid down three times; the two charge radii and what they fix; the six
readings of the spin relation. It adds three things we take.

- *Gravity on a matter wave.* The review's table (Abele and Leeb, read by us on 30 December) has ten rows
  and our look used seven. The three left out are a second reading of the 1997 runs over a restricted
  range: 50.18, 99.02 and 221.85 against 50.97, 100.57 and 223.80, which is 1.5, 1.5 and 0.9 percent under.
  Checked against our copy of the table: they are there. Rule 3 asks for every row; the record now says
  seven of ten and gives the three.
- *The spin relation.* None of the twelve numbers in our table falls inside the measured range (we wrote
  "Not a match"; the handoff now says "none inside"). The table is worked with a force that acts only on
  touching, after the look had tested a range of 0.5; the look says so two lines above the table and not in
  it. A second published relation links the same things (Buchmann and others: the neutron's spread is minus
  a core radius squared times the gap over the nucleon's weight; the reviewer's source, to verify).
- *Three corners hold no coil*: a second proof, which also covers zigzags inside the three-corner case.

**Her words.** It compared all sixteen rows of the handoff's table with the notebook and found every
quotation matching. Two readings change.

- "turn acks" (row 2) was read by us as "turns act". The reviewer points to her own word of 28 December,
  "vibration and turn backs", and of 24 December, "turnbacks". "Turn backs at different paces" fits her
  sentence better than our reading. Both were given, and she was asked. *Answered by her the same day:*
  "turn backs". Our reading is dropped.
- Three headings of ours in `HYPOTHESIS.md` stood over leanings as if they were decisions ("The count of
  loops is kept", "One size of coil", "Wide bends come from the twist"). Each now says it is a leaning.

Its sorting of the 28 December handoff's seventeen decisions (seven backed by her words, ten backed in part
or more narrowly, the count of thirteen coils by none) was not rechecked row by row.

## 4. What it got wrong

**Nothing found, of what was checked.** Sixteen of its nineteen findings were checked and all hold; the
figures we made again match to the digits it prints. Three were taken as stated (2.1; the counts in 1.6 and
1.7 marked above). Its remark that the misses of the earlier audits say nothing about one model family is an
opinion we cannot test from one review. Its method, a second implementation and a deliberate change in how
a physical assumption is put into numbers, found the three things in section 1; the three fresh readers of
our own family had not.

**What it could not check**, by its own list: the programme page; whether the notebook left out
qualifications she made in conversation; the order in which checks and runs were written; the drawings; the
original papers behind the spring model's coefficient.

## 5. What was done, and what is owed

Done on 30 December 2026 (UTC), nothing committed:

- The record brought in step: the handoff of 30 December (sections 0, 1, 2.3, 2.7, 3, 7, 8, Sources);
  `HYPOTHESIS.md` ("Her words of 30 December 2026", three headings of 28 December, two marks in Part 2);
  `STATE.md`; the brief (tests 5 and 11); `sandbox/LOG.md`; the notebook (a new entry; older entries left
  as written).
- Words corrected in five looks, with no change to what they compute: `tape_closing_proof_look.py` (the
  sign), `shape_numbers_look.py` (which rings; "under four coils"; the midpoints), `same_hand_stretches_look.py`
  (cubes; crossing), `arrangement_by_makeup_look.py` (27 of 30), `curl_each_look.py` ("shuffled"). Their
  kept outputs are as they were.
- A recheck kept as a look: `sandbox/review_recheck_look.py`.

Asked of the owner, in her objects (the notebook's entry has them):

1. May a coil change hand with no fold or wide bend between (a zigzag), or only at a corner?
2. Is "turn acks" "turn backs"? *Answered by her the same day: "turn backs".*
3. What differs, in her picture, between the lighter and the heavier up, up, down (asked before; restated).
   *She asked to be shown the quark details first ("show me the quark details?"); shown the same day, a
   drawing and a table of what is in print (the notebook has both). Her answer is awaited.*

Owed:

- The three families and the 39 rings made again with zigzags allowed, once she has answered 1 (the
  reviewer's priority 3). Until then every count by stretches says "without a zigzag".
- The neutrino: four wide bends, two thirds each way, and "twists are all involved in fold" (hers to
  settle; the reviewer's priority 2).
- Where on a stretch a twist sits, before "equidistant" is used to pick a ring (2.1).
- The spin look's error formed batch by batch (2.4). The reviewer's counts we did not make again (1.6,
  1.7, 2.1, and its test of moved targets).
- `HYPOTHESIS.md`, Part 2: "one curl of energy per loop" and "the coil: the loop's writhe ... not a mass"
  are marked against her newer statements and not rewritten. The word "color" is used for three things
  (black or white points; the direction a step's box points; the sign of a twist): separate names are owed.
- The reviewer's sources we have not opened: the Particle Data Group's tables for the delta and the
  nucleon; the KATRIN bound; Buchmann and others; the lattice calculation of the force between nucleons;
  the helon ribbon model; the helical string model.
- For the next outside review, its four requests: send the handoff before any audit; define the middle of
  a stretch; tell apart a point visited twice, steps that cross, a close approach and a pinch; say for each
  count whether zigzags are in it. And its pick for the unreviewed commits of 27 December: whether the
  current particle definitions agree with the revised daughter, neutrino and curl bookkeeping.
- A fresh reader for the changes made in answer to this review.
