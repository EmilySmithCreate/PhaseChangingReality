# The outside review of the packet (31 December 2026): what was checked of it, what held, what it got wrong, what was done

Rule 12 of `CLAUDE.md`: a red-team pass is recorded with what it found and what it got wrong. The review as
received is `REVIEW_REPORT_2026-12-31_A.md` (its audit of the packet's rules) and
`REVIEW_REPORT_2026-12-31_B.md` (a rulebook it proposes) in this folder. The owner handed both to the working
session on 31 December 2026 (UTC) with no words of her own. They are the reply of a fresh outside session to
`REVIEW_PACKET_2026-12-31_message_1.md`. This page is the one home of the check; other pages link here.

**How blind it was.** Document A names the packet's first message as its only basis. That message holds the
rules and thirteen questions and none of our conclusions; her ideas of 31 December on spin were left in it
to be tested, and the rule she adopted that day was kept out. Nothing in either document shows that the
reviewer saw the second message, which holds our twenty conclusions. Whether the owner has sent the second
message since is not known here.

**Who checked.** The working session alone, the day it arrived. Each claim says how it was checked: **run**
(made again in `sandbox/review_packet_recheck_look.py`; outputs kept as
`sandbox/out/review_packet_recheck_look_run1.txt` and `_run2.txt`; 21 of 22 checks held on the first run
and 22 of 23 on the second, which added one check; the one that fails is a rounding of ours, section 2),
**read** (the source opened in its own text this day), or **not checked**
(the reviewer's statement or source, to verify). Everything marked "ours" below is this session's reasoning,
unverified, with no outside check of its own.

## 1. The answer first

**The reviewer reached, without being shown them, fifteen of our twenty conclusions outright and two more
in part, and it disagrees with none of the ten on spin that the owner accepted on 31 December before any
outside check.** It gives the published home of the rule she adopted, and that source is now opened and
says what the reviewer says it does (section 2). Its arithmetic came back in every place we made it again.

Three things in it are new to the record and worth acting on (section 4). Two things in Document A we read
another way (section 5). Document B is an honest proposal, by its own last lines "a coherent bookkeeping
starting point, not a completed particle theory"; most of it is the standard theory's bookkeeping carried
over, and its one new physical step, making a charge a label apart from the twist's direction, is needed by
two of its own eight worked particles and fails the record's exact closing rule in both (section 6).

**Nothing of the owner's is changed by this page.** Document B is not adopted. Two questions come out of it
that are hers to answer (section 8).

## 2. Its arithmetic and its sources, checked

| What the reviewer wrote | How checked | Result |
| --- | --- | --- |
| Neutron less proton by the packet's costs: 4.67 − 2.18 − 0.80 = 1.69 MeV against 1.2933325; miss 0.3967, 31 in 100 | run (V1) | holds |
| The electron's share 0.1795; a part is 0.4332 MeV only if the share is a markup on the base (0.4193 if a share of the final weight) | run (V2) | holds; the record's look does use the markup |
| W2's two costs do not follow uniquely from its wording: with the share taken at the quark's own weight an up's curl is 2.167 and a down's 4.642 MeV | run (V3) | **holds, and it found a slip of ours.** The record's look puts the electron's share (0.1795) on every curl, which the packet's words ("the particle's mass") do not say. Read literally: 2.170 and 4.643, and the neutron's lead 1.677 in place of 1.698. Also ours: the down's 4.677 was written 4.67 in the record and the packet; it rounds to 4.68. This is the one check of 22 that failed |
| 12, 17, 22, 27 parts are 5.196, 7.361, 9.526, 11.691 MeV; 99 in 100 of each weight is left to coil | run (V4) | holds |
| Counts of coils fitted to the two weights 133.9743 and 133.9171; the delta's lead over the proton is 42.385 coils, over the neutron 42.199; the xi's 31.30 | run (V5) | holds |
| Spreading: 33 parts against 27, and 49 against 45 | run (V6) | holds (the numbers were in our question 7) |
| The charged ball: edge 1.084 fm, 0.797 MeV | run (V7) | holds |
| The published pull 0.927 GeV a fm from a coefficient of (1 / 2.34 per GeV) squared; 134 coils as tape under it are 1.00 fm, 0.0075 fm a coil; as a circle, radius 0.159 fm | run (V8) for the arithmetic; the coefficient is its source 6, **not checked** | arithmetic holds |
| A pull times the size plus a push over the size rests where the two are equal, so the push carries half the weight | run (V9) | holds |
| Its table of magnetic moments by three readings; "odd one left" has the wrong sign for the proton, neutron, sigma + and xi 0; "one alike left" makes proton = sigma + and xi 0 = xi −, measured apart by 0.335 and 0.5993; the third reading's worst miss is +0.229 at sigma + | run (V10, V11) | holds |
| In a proton of half spin the pair of alike quarks is lined up, and the shares of the spin are 2/3, 2/3, −1/3; "No literal pair has vanished" | run (V12), exact | holds |
| Its table of thirds left on a curl, squared: 0, 1, 4, 9, 16, 25, 36, 49, 64 | run (V13) | holds |
| One number for the cost of lined-up spins, set by the delta: 195.819 MeV; it then says 294 MeV for the sigma and xi gaps, measured near 190 and 215, so it "fails as a universal flavor-independent splitting" | run (V14, V15) | holds, and it said so itself |
| Published: "The color part of the baryon wave function is an SU(3) singlet, a completely antisymmetric state of the three colors", and with the quarks fermions the rest must be symmetric (its reference 5, section 15.5) | **read**: Particle Data Group, *Review of Particle Physics*, "15. Quark Model", revised August 2025 by C. Amsler, V. Crede and T. DeGrand, section 15.5, equation 15.25 | holds, in those words |
| Published: the moment of a particle of two alike and one odd is 4/3 of the alike quark's less 1/3 of the odd one's (its reference 5, section 15.6, equations 15.35 to 15.41, Table 15.8) | **read**, the same review: equations 15.38 and 15.39 and Table 15.8 | holds. The measured values in Table 15.8 are the ones we read from the same group's API, but for the lambda (−0.6138 ± 0.0047 there, −0.613 ± 0.004 from the API) |
| A delta of half spin at about 1,620 MeV (its reference 2) | **read**: Particle Data Group, 2026 tables, delta baryons: "∆(1620) 1/2−", Breit-Wigner mass 1590 to 1630; "∆(1232) 3/2+", 1230 to 1234; N π 99.4 in 100 | holds |
| The neutron's lead 1.2933325 MeV; the proton's charge radius 0.8407 fm; a proton ending as a positron and a pion not seen in 2.4 × 10³⁴ years, a neutron as three neutrinos not in 5 × 10²⁶; the electron and the muon of half spin; the positron's weight and charge equal and opposite to the electron's; a muon ending as an electron and two neutrinos (its references 1 and 3) | **read**: Particle Data Group, 2026 tables, N baryons and leptons | holds |
| Its references 4 (the group's index pages), 6 (the pull and the breaking of the string), 7 and 8 (ribbon models; abstracts only, by its own account) | **not checked** | the reviewer's sources, to verify |

Two lines of the review the same source also bears out, and which matter for the rule the owner adopted.
The review says of the ground state that the particles of half spin and of spin 3/2 "together make up the
'ground-state' 56-plet, in which the orbital angular momenta between the quark pairs are zero", which is the
"lightest particles" limit of the rule. And it says that "using instead the antisymmetric SU(6)
wavefunctions would lead to µn/µp = −2", against a measured −0.685: that is the count without color of
`sandbox/same_kind_rule_look.py` (the two alike cancelled), stopped by the two magnets.

## 3. Our twenty conclusions beside its first answer

The twenty are in `REVIEW_PACKET_2026-12-31_message_2.md`. The reviewer was not shown them.

| Item of ours | What the reviewer wrote, unprompted | |
| --- | --- | --- |
| 1. "A half spin needs surplus twist" fails | S4 "Fails; M": the neutrino and neutron have half spin and no net twist | reached |
| 2. Up, up, down adds to 3/3, not 1/3 | "uud net is 3 thirds, not 1" | reached |
| 3. S3 allows the measured spins and selects none; a muon needs an odd count | "Compatible, not selective"; a muon is half spin "if one spin site"; two sites "would give integer spin" | reached |
| 4. "A pair cancels when its twists add to 4/3" gets 2 of 8 | Not tested in that reading; it tested the thirds left on a curl | not tested |
| 5. "Heavy means no cancel" holds, 7 of 7 makeups | Its table shows the 3/2 heavier in every makeup; it reads "heavy" across makeups and finds "No mass-only threshold" | same data, read another way (section 5) |
| 6. Not "far apart": three of the same kind | "Three identical flavors then require J=3/2"; down, down, strange is in its table at both spins | reached |
| 7. "One third left" is not the mark | Thirds left: 1, 0, and 7 or 8 for three curls; "No single '1/3' follows" | reached |
| 8. "The two ups cancel" is stopped by the magnets | Its reading A fails on four signs and on sigma + against sigma − | reached |
| 9. Two of the same kind never cancel; the moments within 0.22 | "Identical-flavor pairs are spin 1; unlike pairs can be spin 0 or 1"; its moments within 0.229 with one number fewer fitted | reached, with the source |
| 10. From the exclusion rule with color | "color singlet is antisymmetric under exchange ... spin × flavor must be symmetric" | reached, with the source |
| 11. Three downs: 27 parts, about 1 in 100 of the weight | 11.691 MeV; 99.05 in 100 left to coil | reached |
| 12. Neutron less proton 1.70 against 1.2933; one energy may be counted twice | 1.69; "Local and whole charge terms may double count" | reached |
| 13. Spreading does not stop at three | "No rule caps occupied sites or keeps charge packets intact" | reached (the numbers were ours) |
| 14. A muon wants about 15.2 coils | "Muon N=15 gives 104.353 ... choosing 15 because 105.658 is known is fitting" | in part |
| 15. Same makeup, different weights: not whole coils | 42.385, 42.199, 31.30, 27.94 coils: "checks, not exact exclusion" | in part |
| 16. The count of loops | It counts every loop as one and finds the seen decays fail, 1 to 3 | differs (section 5) |
| 17. A neutrino opening into a neutron changes two kept counts | "K2 ν→n alone changes B 0→1 and L 1→0 and needs energy" | reached |
| 18. Mirror image and antiparticle | M2 "Fails; M"; its fix is two separate operations | reached, on one branch of the record's fork (section 5) |
| 19. The tape is short | 1.00 fm of tape; 0.159 fm as a circle; "No direct equality is justified" | reached |
| 20. A push that holds something open has weight | "both terms equal at minimum (50/50). A push cannot be free energy" | reached |

## 4. What it found that we had not

1. **The packet's W2 can be read two ways, and our two quark costs follow from neither as worded**
   (section 2, V3). A convention, ours to fix: say which weight goes in the share. The neutron's lead
   moves by 0.02 MeV between the two readings, so nothing turns on it yet.
2. **A proton's half spin is shared 2/3, 2/3, −1/3, and no pair has vanished** (run, exact). The record
   says "the two ups are lined up and the down is turned against them". Lined up is exact: the pair is at
   spin 1 in every version. "Against" is true in two versions of three; in the third the down points with
   the whole and the pair lies across. The rule that stands is not changed; the gloss is sharpened. *A
   coincidence to leave alone (rule 13):* the shares 2/3, 2/3, −1/3 are a proton's charges. In a neutron
   the two downs get 2/3 each and the up −1/3, which are not its charges, so the match is the proton's
   alone.
3. **"Heavy means no cancel" has a source for its limit.** A delta of half spin is measured near 1,620 MeV
   (read). So the rule is of the lightest particles only, which the record had as "general knowledge, to
   verify".
4. **Half a curl by the ladder.** If W1's square of the thirds left is applied to a photon's half curl it
   gives 4 parts, 1.73 MeV, and a photon has no weight at rest. The record gives a photon's energy by its
   wavelength and never applied the ladder to it; the reviewer's point is that no rule says why not. A
   missing definition (a theory's structure), with a measurement waiting behind it.
5. **A pull that is the same at any distance is not what is published** (its source 6, not checked): at
   short range the pull is not steady, and with quarks free to be made the string breaks and new
   particles are made (at a little over a femtometer, by our memory, to verify). F2 says "the same
   strength at any distance". The owner asked on 29 December "Are we accounting for the idea that there is no lone quark?";
   this is the same matter from the other side. To verify, then to put to her.
6. **Nearest published models not yet in the record** (its sources 7 and 8 and one from memory, none
   checked by us): Bilson-Thompson's braided ribbons (arXiv:hep-ph/0503213; three ribbons braided, a
   twist of a ribbon standing for a third of a charge, by the reviewer's summary and our memory, to
   verify); Gresnigt's algebraic version (Eur. Phys. J. C, 2021); Harari and Shupe's rishons (1979). The
   reviewer adds that none has a derived weight. Each owes a note under rule 15 before it is leaned on.
7. **Words to keep apart.** "Cancel" is used for four things: charges adding to nothing, twists adding to
   nothing, a twist using up thirds of a curl, and two spins pairing off. A whole turn is three thirds; a
   full curl is four. The record had the first three as a caution; the reviewer's list is cleaner.
8. **On the packet itself** (its answer 13): "Only a measurement can stop a rule" can keep two definitions
   that contradict each other; a contradiction has to be settled before anything is built on it. That is
   rule 23 of `CLAUDE.md`, the owner's. It is noted for the monthly review of the rules and not acted on.

## 5. What it got wrong, or read another way

1. **K1, the count of loops: "Fails; M ... observed neutron and muon decay 1→3".** It counted every loop
   as one. K1's own words are "if a coil is added to the net then we need an anticurl loop": an
   antiparticle's loop counts as one less. Counted that way the neutron's decay is 1 = 1 + 1 − 1 and the
   muon's is 1 = 1 − 1 + 1, and both balance. What is wrong with the count is our item 16: it balances
   the seen decays only if a pion counts as nothing, and it then allows two that are not seen. The
   reviewer's own columns say why: a loop count with antiparticles at minus one is the standard theory's
   two kept counts added together, so it cannot tell a three-quark particle from an electron's kin.
   *Kind:* K1 is too weak, a theory's structure with measurements behind it; it is not stopped by the
   neutron's decay.
2. **M2, an antiparticle as the mirror image: "Fails; M".** Our question 9 handed it "a mirror image of a
   particle has the same charge" as a fact, and it took it as one. The record keeps a fork here
   (`HYPOTHESIS.md`, "Her words of 30 December 2026"): either a mirror and her antiparticle differ in one
   more mark, which is the reviewer's fix, or "her mirror image is then print's mirror and its exchange of
   matter for antimatter taken together". The reviewer answered only the first branch. On the second
   nothing measured is against M2 that we know of (ours, unverified): no experiment mirrors the inside of
   a particle; what is measured is that an apparatus built as a mirror image out of ordinary matter does
   not behave as the mirror image in the weak decays, and that one built of antimatter very nearly does
   (general knowledge, to verify). One measured fact speaks for the second branch: neutrinos are seen
   spinning one way round their motion and antineutrinos the other, so the mirror image of a neutrino is
   an antineutrino and not a second kind of neutrino (general knowledge, to verify). What the second
   branch owes is in the record already: why a mirror-built arrangement of ordinary matter behaves the
   same in everything but the weak decays, and, at a much finer level, the small measured failure of the
   combined mirror. *Kind:* a theory's structure. Our item 18 was too short on this and is corrected in
   the second message.
3. **"Heavy means no cancel": "No mass-only threshold".** True, and not what the line says as the record
   reads it: of the two measured weights of one makeup, among the lightest particles, the heavier is the
   one with no pair cancelled. The reviewer's own table has that in all seven makeups.
4. **Its worked neutrino, muon and pion do not close as tape** (Document B; run, V16 and V17). Not an
   error of its making: it was told the geometry was not its to redo, and it wrote "The table does not
   assert any of those g values occurs in the lattice". The record has the answer exactly
   (`sandbox/tape_closing_proof_look.py`, proved again its own way by the outside review of 30 December;
   `AUDIT_2026-12-28.md`, finding 14): round every loop that closes as tape the path turns the tape by
   nothing, so the twists must add to a whole number of turns. Its neutrino's twists add to four thirds,
   its muon's to seven and its pion's to one. The pion closes once written with charge as the twist's
   direction (section 6); the neutrino and the muon cannot be.
5. **Integer charge as "an empirical restriction ... not a universal geometry theorem"** (Document B, R6).
   True of its own rulebook, where a charge is a label apart from the twist. In the owner's picture, with
   charge the net twist, it is the closing rule: a loop closes as tape exactly when its charge is whole,
   and exactly when its quarks less its antiquarks are a multiple of three (run, V21, every grouping to
   five pieces). So a lone quark, two quarks and four quarks do not close, and three quarks, a quark with
   an antiquark, two with two, and four with one do; the last two are the four- and five-quark groupings
   for which the review of the quark model reports candidates and evidence (read, sections 15.4.1 and
   15.5). Given the quarks'
   charges this could not have come out otherwise; it is not a prediction. It is what Document B gives up.

## 6. Document B, rule by rule

"Hers" means a line of the owner's it would change; nothing here changes one.

| Its rule | What it is | Our reading |
| --- | --- | --- |
| R1 objects; "Coil count N is geometric, not a mass fit" | A discipline | Agrees with her bar and with "Agreed it is a fit" |
| R2 a twist packet carries a charge label and, apart from it, a geometric direction | **New physics; would replace C1 (hers)** | Not needed by six of its eight worked rows, which keep their parts and close with charge = the twist's direction (V18, V19). Needed by its neutrino and muon, and there the twists do not close (V17). Its other ground, the mirror, is one branch of an open fork (5.2). And it gives up 5.5 |
| R3 capacity: no more than four thirds on one curl; half a curl kept for the photon | A definition | Fits the ladder; new as a stated limit |
| R4 a twist only on a curl segment at a fold | Makes G3 and G4 strict | Hers say "where possible" |
| R5 path and tape must both close | The record's closing rule | The turning it leaves open is exactly zero (5.4) |
| R6 whole charge as a separate gate | Needed only because of R2 | 5.5 |
| R7 the thirds left are the curl's hand times four plus the signed twist, squared | Her ladder, plus rows where a twist adds (25 to 64 parts) | Takes her S5 and M1 as a rule: a twist cancels only against its coil's hand. **Hers to say** (section 8) |
| R8 three senses of "cancel" kept apart | A discipline | Agrees with the record |
| R9 a quark's two thirds stay together; leptons are one bound group | Stops spreading "by assumption" (its words) | Our item 13 stands: nothing derived stops it |
| R10 pairs made and unmade with everything conserved | The standard theory's | No change |
| R11 the lattice's two colors and the quarks' three kept apart; "No color charge surcharge by default" | A discipline, and it drops W2's color cost | The color cost was ours, set after seeing the numbers; dropping it is ours to do and moves the two quark weights |
| R12 a mirror keeps charge; a second operation swaps it | The standard theory's two operations | One branch of the fork (5.2); hers to say |
| R13, R14 spin a label of its own; the table of allowed spins | The rule she adopted, with mesons added | The table is `same_kind_rule_look.py`'s: one way and one, none and one, two and one |
| R15 a weight in five terms, three of them not yet defined | An outline | Honest that it predicts nothing yet |
| R16 one rule for electric energy, not a local cost and a ball on top | A correction | Agrees with our item 12 |
| The test with one number for lined-up spins | Fails, in its words | Ours, the published form (from memory, to verify; the review's section 15.7 has the term and a heavier strange quark): one number for a pair of up and down, 195.8 MeV, and a smaller one for a pair with a strange, 127.4. Those two then give sigma 0 less lambda as 68.4 against 76.96 measured, and the xi gap as 191.2 against 216.9 and 213.3 (run, V22). So "heavy means no cancel" has a published size, and her picture owes it: what lining two spins up costs, and why less beside a strange |
| R17 charge, energy and the standard theory's two counts in place of the loop count | The standard theory's | 5.1: the loop count is those two counts added |
| R18, R19 when a piece may pinch off; five grades from "reject" to "observed match" | A discipline | "Do not equate a positive mass with existence" is rule 13 in other words |
| The plan: list every legal loop and its counts before any weight is looked at; keep measured weights where the generator cannot read them | A discipline | The strongest advice in either document, and her bar. The lattice code can already list rings; the loops with a zigzag are still owed (`REVIEW_RESPONSE_2026-12-30.md`) |

**The neutrino is where R2 and R7 meet her own lines** (run, V20; ours). Her neutrino is "2/3 each way".
Four ways to count it:

- A twist cancels whichever way it turns (the ladder as W1 words it): 0 parts, and the twists add to
  nothing, so it closes. Then no twist ever "adds", and her S5 has nothing to stand on.
- A twist cancels only against its coil's hand (her S5 and M1 taken as a rule; Document B's R7), with both
  twists on coil of one hand: one cancels and one adds, 16 parts, a bare coil's 6.93 MeV. The measured
  limit on a neutrino's weight is under a millionth of that (0.8 eV, the record's figure, to verify). A
  measurement.
- Document B's way, both twists turning one way and the charges a label apart: 0 parts, and the tape
  does not close.
- Each two thirds on half a curl of its own hand: 0 parts, and it closes. Ours, and close to a line the
  owner replaced (`WITHDRAWN.md`, section 4: "The neutrino as two half-twist loops of opposite hand, on
  the face diagonals (31 October) → two thirds of twist each way on the box diagonals — hers, 27 December
  2026"). It keeps her two thirds each way on the box diagonals and adds only where each sits; her "i
  think so" of 28 December, to one coil being a right-handed stretch with its left-handed mirror stretch,
  is the standing line nearest to it. **It does not carry to an electron** (run 2, V23): three like
  thirds on a curl that is half of each hand cancel two against one half and add one to the other, 9
  parts where her ladder has 1. So it is not a rule for every curl. It is raised with her once, as a
  question (section 8), and assumed nowhere.

*What the four come to (ours):* the first is the only one that gives her ladder for the electron and for
the neutrino and closes. It asks for nothing new: a charge is the twists added with their directions, and
the thirds of curl cancelled are the twists counted without them. That is two sums over the same twists,
which is all of the reviewer's "three ledgers" that the worked particles need.

## 7. What was done, what was not, what is owed

**Done.** The two documents kept as received. The look and its output. One line in `sandbox/LOG.md`; the
notebook; `STATE.md`; the handoff for her chat session. In `HYPOTHESIS.md`, under "Her decision of 31
December 2026", the status of the rule she adopted is moved from Unverified to Sourced with the passages
read, and two lines there are brought in step; none of her words and no definition is changed. In the
packet's second message: item 18 corrected (5.2) and item 12 given its second reading (4.1), each marked
as changed after the reviewer's first answer. A follow-up of four questions for the reviewer, to go before
the second message, on the things this page claims that have had no outside check: the closing rule
against its worked particles, the neutrino, the count of loops with an antiparticle's loop at minus one,
and whether "a mirror image keeps its charge" is a measurement
(`REVIEW_PACKET_2026-12-31_followup_questions.md`). It gives the reviewer the one fact of geometry and
none of our answers.

**Not done.** Document B is not adopted, in whole or in part. No rule of the owner's is changed. The record's
"4.67" is left as written where it is quoted and corrected here. `CLAUDE.md` is not touched. Nothing is
committed or pushed.

**Owed.** The reviewer's answers to the follow-up and to the second message. Its sources 4, 6, 7 and 8
opened. A note under
rule 15 on the ribbon models. The breaking of the string put to the owner once verified. W2 reworded.
A fresh reader for this page and its look (none has seen them).

## 8. Two questions that are the owner's

Asked in chat the same day, in her objects; her answers go in the notebook.

1. Does a twist cancel thirds of its curl whichever way it turns, or only when it turns against the coil
   it sits on? Her ladder is worded the first way; her "a combo where coil direction adds to twist
   direction rather than cancels" and "a canceling would stay canceled, and add would stay add" lean to
   the second.
2. If the second: in her neutrino, two thirds each way, one of the two would add where the other cancels,
   and the neutrino would weigh as much as a bare coil. Does each two thirds sit on coil of its own hand,
   so that both cancel? And what then lets an electron's three like thirds all cancel on one curl?
