# The outside review of 24 to 27 December 2026: what was checked of it, what held, what it got wrong, what was done

Rule 12 of `CLAUDE.md`: a red-team pass is recorded with what it found and what it got wrong. The review as
received is `REVIEW_REPORT_2026-12-27.md` in this folder (pasted by the owner into the working session; a
fresh, read-only session of another model family, given `REVIEW_HANDOFF_2026-12-27.md` and never our
conclusions). This page is the one home of the check; other pages link here.

Who checked: the working session alone, 27 December 2026 (UTC), the day it arrived, with two helper
sessions of the same model for the code and for reading the looks. Each claim says how it was checked:
**run** (a calculation made here with our own code, expectations written first:
`sandbox/review_checks_dec27_look.py`, X1 to X10, output under `sandbox/out/`), **by hand** (arithmetic,
shown), **read** (the lines opened), or **not checked** (taken as the reviewer's statement). None of the
reviewer's published sources was opened by us; each is "the reviewer's source, to verify" (rule 1).

## 1. The answer first

**The registered numbers stand. Much of what we wrote around them does not.** The reviewer reran 28 of the
36 registered configs of T113, T115 and T116 and read the other 8; every registered word and every
held-out number came back. We reran ten of its own calculations: nine came back to the places it prints,
and the tenth (X4) came back in its numbers with one tick count different from what we had written down.
Of the claims we could check, we found none that is wrong in substance and three that need a qualifier
(section 4).

Three things matter most for the owner.

1. **A new, exact fact about the rule we have been trying for light** (its 1.1). Under our candidate arrow
   rule on her lane, a packet of light going along a cube's long diagonal, the axis her three-step winding
   goes round, slows as its wave gets shorter, stops at a wave of 7.008 cube edges, and runs backward
   below that. The winding's own length is 4 root 3 = 6.928. Along a cube edge and a face diagonal the
   packet still goes forward at 6.928 (at 0.62 and 0.56 cube edges a tick, against 1.22 for long waves).
   *Kind of objection: a theory's structure, and the theory is ours.* It says nothing against her lane or
   her winding; it says this candidate rule does not carry her shortest wave in the one direction that
   wave was built on. No measurement is touched unless light with a wave only a few links long exists.
   The two numbers being close (7.008 and 6.928) is not a result (rule 13). T116 could not have seen
   this: its wall cannot be set across that direction. A second fault sat beside it: the module picked
   the wrong wave below 7.2 in that direction. Mended, with tests.
2. **Three different questions about light had been run together** (its part 4). Can a crowd of tightly
   turning versions *make* a long wave (T115: no, for our one stand-in)? Can the web *carry* a long wave
   it is handed (T116: yes at 16 to 32 cube edges)? Does that match a real two-slit measurement with a
   real source and detector (not tested)? T116 answers the second and does not mend the first.
3. **Summaries had been turning her tentative words into decisions** (its 2.7 and 2.8). Three headlines in
   `HYPOTHESIS.md` said more than her words under them, and the handoff of 26 December lists 28
   "decisions" of which, by the reviewer's sort, three are in her words, seventeen say more than her
   words, and eight have no words of hers in this record. None of the 28 is in `HYPOTHESIS.md`, and none
   goes in until put to her in its exact wording.

Two conclusions of ours are withdrawn in the form we wrote them: that T113 shows the swinging-rope share
"cannot be the square of a ripple the mass sends out" as a statement about swinging links in general
(1.15), and that the sheet of stores is "short by about 80 powers of ten in the light" (1.23).

## 2. Its section 1, claim by claim

| | The review's claim | How checked | Verdict | What was done |
|---|---|---|---|---|
| 1.1 | On the box web along (1, 1, 1) the followed crosswise waves have packet speed 1.053, 0.788, 0.552, 0.313, -0.074, -0.868 at wave lengths 8, 7.2, 7.1, 7.05, 7, 4 root 3, zero at 7.008; `forward_pair` picks another wave from 7.1 down (-1.864, -1.630, -1.249, -2.183); `sheet_pattern` refuses an arrow at 4 root 3; `range(ticks)` can run zero ticks | run (X1): every number to 0.002, the zero at 7.0082, the three beats 1.020597, 1.081643, 1.101616, the pair followed over 1,717 steps never less than 0.9998 alike | **Held** | `arrow_web.py`: a followed pair, `forward_pair` checks its choice against it and refuses, `group_speed` refuses a speed that is not positive, `run_wall` refuses a run of no ticks; seven new tests. The registered settings give bit-for-bit the same speeds with and without the check. `PREREGISTRATION.md` T116, O189, `HYPOTHESIS.md`, `TOY.md` |
| 1.2 | 4 root 3 as "the shortest wave" is a geometric construction; the update neither demands those steps nor makes their advance a minimum; the stronger wording came back in `two_path.py`, both registrations and the handoff | read (`HYPOTHESIS.md` has the qualification; the module and handoff did not) | **Held** | `two_path.py` docstring; T115's and T116's corrections; `HYPOTHESIS.md` (the photon bullet); a note at the head of the handoff |
| 1.3 | "The pattern keeps its form wherever the screen stands" is wrong as a measurement: spacing on the screen is about wavelength × D / a; T115 moves the mean route alone, a real screen moves both | by hand (the small-angle route difference a y / D); the sources **not opened** | **Held** | T115's and T116's corrections; `RESULTS.md` |
| 1.4 | T115's algebra is right and its result is compulsory; the miss against the written 0.707 is 0.000106781, not 4 parts in 10¹³ | run (X7): 0.000106781; against the exact cosine 2.4 × 10⁻¹³. The five-term expansion **read, not rederived** | **Held** | T115's correction; `RESULTS.md`; O188 says the held-out size checks arithmetic, not size |
| 1.5 | The code spreads wave numbers evenly, not turn lengths | read (`two_path.py`, `wave_numbers`) | **Held** | Docstring, `TOY.md`, `RESULTS.md`, the crowd look's header |
| 1.6 | 40 rows have no reading at twice the spacing; the reader's WRONG SPACING is narrower than the written rule; the whole-cycle test does not check the half-sums | run (X7): 40. The reader **read**. The test's gap **not checked** | **Held** (first two) | T115's correction. The reader is left as it ran: the saved files hold only the strongest spacing, so the written rule cannot be reread from them |
| 1.7 | The crowd look does not show "no light anywhere": 0.405 at 0.25 pulses, 2.36 × 10⁻⁶ at 100.25, back to 1 at 1,023.5 for 2,048 versions; "two figures" is coded as 5 % | run (X5): 0.4049, 2.3605 × 10⁻⁶, 1.000000; the closed form to rounding. Code read by the helper | **Held** | The look's header; notebook correction; the "no light anywhere" wording was the notebook's and log's, not the look's |
| 1.8 | "At the spacing of whatever turns along the route, and at no other" is too strong (0.8 and 1 give 0.9) | by hand ((0.8 + 1)/2); the look's own header already says "at the mean of two versions' rates" | **Held** | The look's header, the log line, the notebook |
| 1.9 | T116's wall reflects: 2.65, 0.415, 0.473, 0.968 % sent back at 8, 16, 24, 32; "within about 1 %" for the both-open field is 4.45 % at 8 along the face diagonal | run (X8, our own narrow box): 2.75, 0.42, 0.49, 1.01 %. The 4.45 % read from the saved file (X6: 0.0445) | **Held** | Module docstring; T116's correction; `TOY.md` |
| 1.10 | Adding alone guarantees only -1 ≤ C ≤ 1 for a true sum; the saved files hold 1.0895 and -1.0325; the trouble at 8 survives when the two one-opening fields are added exactly and moves with the read tick | run (X6): 1.0895, -1.0325. The four-tick table **not checked** | **Held** (what was run) | T116's correction; `RESULTS.md` |
| 1.11 | The eight words agree; "a few percent" is nearly 8 % at 16; two directions scored at 24 only; "does not get worse" is true of the strength, not of the length; a float edge in the reader | run (X6: the table of 24 readings matches the review's); the reader read | **Held** | T116's correction; the reader's two inclusive edges given a tolerance of 10⁻⁹, no saved word changes |
| 1.12 | Long-wave speeds 0.5, 0.707, 0.866, 1.2247 on the four webs; on the box web the phase and packet speeds of its table; the other modes sit at -1, not gone | run (X2): all twelve packet speeds to 0.002; the body web added to the long-wave test and passes. Its ray approximation at 8 **not checked** | **Held** | O189 carries the speeds |
| 1.13 | The published node's table has 48 relabelings that leave it as it is, not 96; 768 with signs; the test would pass with every sign reversed; Johns's paper not obtained | run (X9): 48 and 768. Helper: our table equals the published one under a relabeling with signs free (768 of them) | **Held**, with a qualifier (section 4) | The reading note corrected; a new test pins the equality with signs checked entry by entry |
| 1.14 | T113's wave edge is a fixed-zero edge and reflects; radii 16 and 24 differ by 7.85 × 10⁻⁵ against 0.04672 at tick 28, visibly by tick 22 | run (X4): 7.850 × 10⁻⁵ and 0.04672; first above 10⁻⁹ at tick **24** | **Held**; the tick is ours to have got wrong (we wrote "by 22" with a mark of our own). 24 is still before the 31 ticks the long-wave speed allows | T113's correction; `RESULTS.md` |
| 1.15 | The squared-slope reading cannot tell a vibrating source from a steady one's transient: steady exponents -1.775, -1.974, -2.008, -2.041, -2.144, -2.088; field first -4.0632; the still field -4.0847 | run (X3): all six to four places; -4.0632; -4.0847 | **Held.** The most important correction to a conclusion of ours | T113's correction; O187; `RESULTS.md`; `STATE.md` |
| 1.16 | The 0.71 edge correction is a published approximation for a flat edge, not exact here; the word at small radii moves with it and with the fit range; the promised shell spread is not reported | read (the reader). Its refits **not checked** | **Held** as read | T113's correction. The refits and the spread are owed |
| 1.17 | Turn 0.25, radius 48: 1.6124 against 1.5577, over the 0.05; the second run of the edge look is a disclosed repair, its E4 evidence after the result; a rerun now reads twelve runs against a six-of-eight mark; the search floor 10⁻⁹ is above the true 1.76 × 10⁻¹¹ | read (both saved outputs: +0.0547); by hand (1.099 × 16 / 10¹²) | **Held** | The look's header; T113's correction; `STATE.md` |
| 1.18 | The registered words and the eleven held-out numbers reproduce; `walk_diffusion_constant(0)` divides by zero | read (its tables against ours: the same); run (a new test) | **Held** | The function returns infinity, as its docstring said |
| 1.19 | `HYPOTHESIS.md` and `STATE.md` cite B3 for "unbent"; B3 says the angles turn light away; A3 is the no-turn case with the cancellation put in; lengthening only the links at a point does change angles | read (the look: B3 "AWAY from the mass by 2 k / b"; A3 "1 + u - u = 1") | **Held**, with a qualifier (section 4) | Both pages corrected. The last point **not rerun** and marked so |
| 1.20 | The rope look's equal shares are its assumption handed back to leading order (1.09 at a slope of 0.4); light's lateness is (p + s)/(1 - s) by definition; no closed clock is built; Cassini bounds a parameter of a theory, not the rope | read by the helper (the look's own header says the first; lines 94 to 96; output 1.00085 and 1.09176) | **Held.** "Equal exactly" was `STATE.md`'s and the handoff's wording, not the look's | The look's header; `STATE.md`; notebook |
| 1.21 | The row-end look's number measures how nearly values across a line move together, not how much passes; "nothing is blocked" is not shown | read by the helper (lines 101 to 104; three of four readings below the by-hand value) | **Held** | The look's header. Her question about a wave or a particle meeting a row end is open again |
| 1.22 | Total stores leaves out the unmatched row (61 % more at k = 10⁹); the high-k claim fails under the look's own fixed proton mass | read; by hand (8.95 × 10⁷⁹ / 1.47 × 10⁸⁰ = 0.61) | **Held** | The look's header |
| 1.23 | "Short by 80 powers of ten ... in the light" divides a count of photons by an energy; 5,508 is 5,508 times each, not 2,750; a 2 by 2 by 3 block has 52 faces, not 36 | read; by hand (18 + 18 + 16 = 52) | **Held** | The look's header, the drawing, the notebook. The matter half (a count over a count) stands |
| 1.24 | The sky inputs are reasonable; several meanings have shifted (a temperature contrast is not a seam width) | arithmetic read from the saved output; the sources **not opened** | Taken as the reviewer's | Recorded here; the inputs keep "to verify" until we open them |
| 1.25 | An unchanging rule does not make every start recur (one coin flipped once and repeated for ever) | by hand (the counterexample is sound) | **Held** | `HYPOTHESIS.md`; notebook |
| 1.26 | Bell's result needs locality and the independence of the hidden values from the settings | general knowledge, to verify; the source **not opened** | **Held** as a matter of how widely we wrote | `HYPOTHESIS.md`; notebook |
| 1.27 | "Every galaxy's field crossed them long ago" and "a flaw blocks a gravitational wave" were called stopped by measurement; neither is | by hand (the logic); the source **not opened** | **Held** | `HYPOTHESIS.md`: both of hers are open, not stopped; our "where the field is weak" is marked as our replacement |
| 1.28 | Regge's calculus is a framework to try, not a derivation already had for this web | read | **Held** | `HYPOTHESIS.md` |
| 1.29 | The join lost nothing of substance; ten record errors (T112, the count of private addresses, stale "uncommitted" lines, no O entries for T115 and T116, and others) | read: four addresses in the handoff (yes); O188 and O189 missing (yes); the handoff's two statements about C1 (yes). The parent-by-parent diff **not redone** | **Held** where read | O188 and O189 written; `STATE.md`; a note at the head of the handoff |
| 1.30 | The timing decision is told three ways; the defensible status is a working rule for runs with the mechanism open | read (`WITHDRAWN.md`, section 5, has the careful form) | **Held** | The handoff's head note; `STATE.md` already carried the caution |
| 1.31 | L1, L2, L6, L9, L11 recounted: all reproduce but "Doubling: 10" (11 strips); the L3 grid has one hit in fifteen; the proton comes out heavier than the neutron by L3's own rule; L9's 15 % cannot be rebuilt | run (X10): strip 11; 17 and 9; one hit (a curl of 4 thirds, squared: 2.044 and 4.599). L1, L2, L9, L11 and the tube count **not checked** | **Held** where run | The handoff's head note |

## 3. Its section 2 and after

- *2.1, provenance.* Accepted. Two limits are ours to mend: a meta file records the commit, a dirty flag
  and the untracked names, not what a changed tracked file held, so a "dirty" run cannot be tied to
  exact code; and the eight cloud runs of T113 carry no commit at all. The reviewer's reruns are the
  better evidence. T113's question had been partly looked at before it was registered (the steady-release
  look of 23 December), which the registration does not say.
- *2.2, what the tests protect.* Accepted. Mended today: the signed match to the published node, the body
  web's long waves, the short-wave branch. Not mended: no reader checks that every setting, screen and
  control is present before it gives a word.
- *2.3, what T115 tests of hers.* Accepted in full, and it agrees with what the working session had seen
  and not told the reviewer: her words for the decision of 21 December are not in this record. The
  result belongs to our stand-in. Its nine other readings of "out of step" are in the report.
- *2.4, "Yes proceed".* Accepted. Leave to try a reading and run a test is not a prediction of its
  outcome, nor a choice of the rule.
- *2.5, T116's layout.* Accepted. Its ten choices of ours that can move the answer are in the report.
- *2.6, the other looks.* Taken as stated. Three statements about the brief's section 7 are noted and
  **not yet made in the brief**: the side condition's first rate of change must also start at zero;
  "shaken" is still loose for what sends a wave; the two opposite middles of a link differ by a whole
  link times the slope, not half. Owed.
- *2.7, her words.* Read against `HYPOTHESIS.md` for the eleven places corrected there. The rest of its
  table (the loop's link count, the split as "the published split", the daughters giving the published
  odds, the glossary's line on a changing stream) is accepted as caution and **not individually
  rechecked**. Five contradictions it lists stay open for her and are not ours to settle: longer against
  shorter links near a mass; dark light going straight against going round the faces of a column; "takes
  no energy away" against "is gravity's wave"; whole-world versions against the withdrawn line (a
  cross-reference is now in `WITHDRAWN.md`); "the first form of the burp's energy is not known" against
  "light first forms at the second stop".
- *2.8, the 28.* Four checked by us against her quoted words in the handoff, and they hold: decisions 5,
  6, 12, and the neutrino's spin. The sort of all 28 is taken as the reviewer's and is in `STATE.md` and
  at the head of the handoff. Her comment threads are not in this repository, so "no words of hers in the
  record" is not "she never said it".
- *2.9, questions and labels.* Four questions of hers are still unanswered in the record (listed in
  `STATE.md`). Its table of objection kinds is accepted; the ones that touch standing text are fixed in
  `HYPOTHESIS.md` (Bell, the flaws).
- *2.10, published work.* None opened by us today. Two things acted on from it: the time-from-matter
  note's verdict is narrowed (relational time is published; that the clock must have mass is not shown by
  it); and the notebook's "zero total energy of a closed universe" is to be treated as unsafe until
  defined. Everything else stays "to verify".
- *2.11, nearer published models.* Eight neighbors named (path amplitudes in optics; many interacting
  worlds; string-net light; lattice-Boltzmann electromagnetism on related velocity sets; a cellular
  automaton for Maxwell's waves; and three others). Good news by the owner's lights. None read by us
  yet; owed as reading notes on the template (rule 15). *Later the same day, at the owner's word: read,
  in the body, with each paper's arithmetic redone before leaning on it. The summary is
  `docs/reading/notes/2026-12-27_leaning_on_the_neighbors.md`; four notes and four looks stand behind
  it. The review's table holds up as a description of what each supplies. What the reading adds to its
  section 1.1: the stall is the ordinary cutoff of such rules (2.6 to 2.9 links, in all three directions
  on the box web), not a property of the winding's axis; the published node on cube edges, which is our
  cube-web rule to rounding in its printed dispersion relation, carries a packet forward at 4 root 3.
  Not reached: Feynman's Lectures, Johns 1987, Vanneste 2001, Lan and others.*
- *2.12, close numbers.* Accepted: its eight are all still exploratory. A ninth is ours from today,
  7.008 against 6.928.
- *2.13, the earlier reviews.* It finds the line the last response could not: `STATE.md`'s "a smooth
  change of length lets a mover through; a rough one does not" beside 17 % sent back. The earlier
  reviewer was right; corrected in `STATE.md`, 27 December.
- *Part 5, what to run next.* Its item 1 is done as tests. Item 2 is done as a look (X3) and not yet in
  T113's reader. Items 3 to 9 are owed, in its order.
- *Part 6, the handoff we wrote.* All ten points are fair. The plainest: we wrote "the owner's shortest
  wave" as a fact and "on four webs" where eight settings use three; and we said every sandbox rerun
  writes a new numbered file, which is false of several looks.

## 4. What the review got wrong, or could not know

1. *A tick (1.14).* "At tick 22 a difference was already apparent": with our mark of 10⁻⁹ the two balls
   first differ at tick 24. Its numbers at tick 28 are exact and its conclusion stands.
2. *"Cited for the opposite" (1.19).* B3 is the angles alone, and they do turn light away. But the
   sentence it faults ("light would then pass a mass unbent") is right as a net: the clock's share turns
   light toward the mass by the same amount. The fault was citing B3 alone for it. Corrected so.
3. *"Without additional sign changes" (1.13).* The printed table does map onto itself 48 ways, not 96.
   But whether our table reaches it with no sign flipped depends on how each port's arrow is signed: 48
   ways with arrows signed by the axes, none with the module's own frames, 768 either way with signs
   free. Our note was wrong on the count and loose on this; the review is right on the count and does
   not say this.
4. *What it could not see.* The owner's comment threads and the chat of 21 December; the scratch scripts
   of the chat-side looks; which code ran in the cloud.
5. *A name (2.10), found later the same day.* "Purdy and collaborators" on atom-interferometer clocks:
   the paper that says what the review reports is Peil and Ekstrom, arXiv:1402.6621 (read whole); we
   found no paper of Purdy's on it. The content is right.
6. *An emphasis (1.1 and its part 4), found later the same day.* "The wave traveling along the proposed
   corkscrew axis slows to a stop" is exact, and we repeated it as a fact about that axis. The rule also
   stops along a cube edge (6.466) and a face diagonal (6.702), a little under 4 root 3; the long
   diagonal is only where it comes first. The cause is the length of the box links. Ours as much as the
   review's: our own summary of this morning said "along the winding's own axis".

## 5. Owed after this

In `STATE.md`, 27 December, cheapest first. In short: the steady-source control in T113's reader; a
detector calculation for T115; T116 with its wall, read time and border varied and the fit's leftover
saved; the face-diagonal wave lengths 16 and 32, registered first; the walk's edge by the open-space
formula; a closed clock on a swinging link; a zero-signal test for the shared links; a store budget that
keeps counts and energies apart; three statements in the brief's section 7; the reviewer's sources and
its eight neighbors read by us; four unanswered questions of hers; and, before anything else touches
`HYPOTHESIS.md`, the 28 put to her one at a time.

The full suite after today's changes: 1,628 passed, 74 skipped, 1 expected failure.

*Later the same day: "the reviewer's sources and its eight neighbors read by us" is done for the eight
neighbors (above, 2.11) and for Puthoff, Will's sections 4.1 and 4.4, Lloyd and 't Hooft among the
sources of its 2.10; the rest of 2.10's sources are still unopened. The owner's word on the 28: she
would sooner test what lines up than confirm each (notebook, 27 December); they stay out of
`HYPOTHESIS.md` and are not queued for her.*
