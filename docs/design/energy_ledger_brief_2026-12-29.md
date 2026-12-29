# The energy ledger: what each part of a loop weighs, what each pair does together, and how to tell a missing part from a combined effect from a wrong rule

**Design brief, 29 December 2026 (UTC).** A proposal: ours, unverified, nothing registered, no definition
changed. It answers her request of 29 December (notebook) and refines the handoff of 28 December
(`docs/handoffs/HANDOFF_2026-12-28_tape_picture.md`) after its audit (`docs/handoffs/AUDIT_2026-12-28.md`).
Every number below marked *look* is from `sandbox/energy_ledger_look.py` (four runs kept; `sandbox/LOG.md`,
29 December): exact arithmetic or exact enumeration, a first look, able to kill and not to crown (rule 16).
Measured masses are from memory of the Particle Data Group's tables, to verify, except where "read" is said.
Status words: **hers** (her words in the record), **page** (on her programme page as of 28 December, no words
of hers in this record), **ours**, **exact**, **measured**.

## Her request

> I will also ask you to help refine this and identify/design tests and simulation runs that can help us
> clearly define the energies associated with each component and their interactions, especially to determine if
> there is a factor at play we have not identified, an identified factor has an emergent or combinatorial
> effect, or we mis-described an effect

## The answer in short

**What checks out.**

- The rule on the page is reproducible: one part of leftover curl is 0.4332 MeV, the electron's charge is
  18 % of its weight, a coil is 6.93 MeV before costs, the up and down quarks come out 2.18 and 4.68 MeV, the
  neutron 1.47 MeV above the proton (measured 1.293; 1.70 once the ball's edge is corrected, section 9), a muon with thirteen coils 105.1 MeV (measured 105.66).
  *Look, A1.*
- The lattice facts of 28 December come back (fifteen of fifteen, and by the auditor's own code), and they
  go on at size: rings grown by whole turns close as tape at every whole number of coils from 3 to 230, and
  five-cornered rings at 4 + 6k tight steps for every k to 120. *Look, part C; exact.*
- Her three ways of being wrong are the right three. Each has a published case where it was found by exactly
  the kind of test she is asking for (section 3).

**What does not, with the published fact beside it.**

1. **A coil's weight is not yet tested by anything.** The count of coils is chosen for each heavy particle to
   match its weight. Closing picks no count (above). Of sixteen ways of doing the sum (two leftovers, four ways
   of charging for the charge, two leptons) one lands within a tenth of a whole number, the page's muon at
   13.07; chance gives three. The tau wants 222.63. *Look, A2, A5.* Kind: rule 13, a close number is not a
   result.
2. **A "coil" is not an object on the ring.** No six-fold ring counted (1,894 of them at 3 to 6 coils; the
   auditor's 3,444 at 13) has every stretch a whole number of turns; only the total of tight steps divides by
   six. Thirteen coils is 78 tight steps, 39 of each hand. *Look, C5; exact.* Kind: our description, to mend.
3. **The cost of a charge is applied four ways.** A share of everything, coils included (muon); a share of a
   quark's own curl by its charge squared (quarks); about 1 MeV for the proton as a charged ball; a color cost
   set equal to one share after seeing the numbers. If a proton's coils paid as a muon's do, the neutron would
   be 39 to 123 MeV *below* the proton. *Look, A3.* Published: the charge's part of the neutron's lead is
   about −1.0 MeV out of 939, a tenth of a percent (Borsanyi and others 2015; the figure from memory, to
   verify). Kind: a measurement.
4. **One curl for a proton's three folds** (her working assumption of 28 December, "I think so") puts the
   neutron 0.43 MeV below the proton, 1.46 with the proton's charge, and no whole number of coils mends it; a
   curl for each quark (page) gives +1.47 (+1.70 with the ball's edge corrected, section 9). *Look, A4.* Kind: a measurement (1.293 above). The same assumption
   is what gives the muon's ring its single leftover part, so the two uses pull opposite ways.
5. **Two measured effects have no line in the ledger.** How the quarks' spins line up: the delta-plus has the
   proton's thirds, colors and charge and is 294 MeV heavier, 42 coils' worth (the page: "the swing adds no
   weight"). And company: swapping an up for a down costs 1.3 MeV in a nucleon, 3.3 and 4.8 beside one strange
   quark, 6.9 beside two. *Look, A6, A7; the strange baryons and the delta are our extension, not yet in her
   picture.* Kind: measurements.
6. **Close approaches do not rise with the coils** at 3 to 6 coils (0.55, 0.55, 0.41, 0.38 a ring), where the
   handoff's task B6 needs a rate that climbs 7.6 million times between the muon and the tau. *Look, part B; a
   first look at small sizes.* Published: that factor is the fifth power of the weight (the number of ways the
   three pieces can share the energy let go), and the chance per opportunity is the same for the muon and the
   tau to a fraction of a percent (general knowledge, to verify). Kind: a measurement, against B6 as written,
   not against her pinch rule.

**The nearest published models, each with its numbers already worked out.**

- **The elastic ribbon** (Călugăreanu, White, Fuller; the mechanics of twisted rods and of supercoiled DNA):
  twist plus coiling of a closed band is a whole number; twist spreads evenly and costs the square of the
  total over the length; a ring twisted too far buckles into a figure of eight. Hers already in one form: "the
  DNA and the Möbius band are exactly analogous" (5 November). It gives a form for "the square of what is
  left over" and says the length should divide it.
- **The quark model's and the bag model's mass formulas** (De Rújula, Georgi and Glashow 1975; DeGrand, Jaffe,
  Johnson and Kiskis 1975; the bag model is already read and reproduced here, `sandbox/bag_look.py` and the
  brief `docs/design/bag_in_the_toy_2026-11-20.md`): a weight for each quark,
  plus a term for each *pair* that depends on the two quarks and on how their spins line up, plus a term for
  the volume. This is a ledger of exactly her kind, already fitted to every hadron.
- **The liquid-drop formula for nuclei** (Weizsäcker 1935, Bethe): five terms found one at a time by plotting
  what the last formula missed against proton and neutron numbers. It is the worked example of her method.
- **The Coleman and Glashow relation** (1961), re-examined by Rosner in 1997 as a way of telling one-quark
  effects from two-quark effects (from a search summary of 29 December; the paper is not read): the published
  test for "a listed part behaves differently in company", and it holds to 0.06 ± 0.2 MeV on today's masses
  (*look, A6*).
- **Sargent's rule and the muon's lifetime** (the rate goes as the fifth power of the energy let go; formula
  checked in a search excerpt 29 December): the published account of why a tau lasts so much less long.
- **Bilson-Thompson's ribbons** (2005: charge as thirds of twist on braided ribbons) and **Williamson and van
  der Mark** (1997: an electron as light caught on a loop): the published neighbors of "a third is a twist"
  and "a coil is caught light". General knowledge, to verify; neither gives masses.

## Current definitions (rule 20)

A line here changes only after its named test (section 4) has run, or by her withdrawal. "Weight" is rest
energy. The tape words (step, turn, fold, wide bend, stretch) are as in the handoff, section 3.

| Part | What it is, as it stands | Weight, as it stands | Whose | Test |
|---|---|---|---|---|
| One part | the unit: the electron's leftover curl | 0.4332 MeV: 0.511 less the charge's share | page; the split is ours | 8 |
| Curl | a full curl is worth four thirds of twist. **A proton has a curl for each quark; an electron's three thirds share one curl** (hers, 29 December) | (4 × curls − thirds) squared, in parts, curl by curl; all the thirds count, whichever way they turn. One curl holding 0, 1, 2, 3, 4 thirds: 16, 9, 4, 1, 0 (bare coil, down, up, electron, neutrino) | hers in outline ("twist cancels curl", 25 December; "a curl for each quark -> but not in an electron", 29 December); the form is the page's; the ladder's wording is her chat assistant's, confirmed | 7, 8, 11 |
| A third of twist | the tape's own end turned; in steps of two thirds; a third is two thirds the wrong way. Where it sits: her leaning of 29 December, spread out and "hopping between different diagonals" | none of its own: it cancels curl. Its *net* is the charge | hers | 4, 11 |
| Fold | a flat turn, 120°, the tape's end not turned. "3 folds are related to the 3 colors. where possible, the fold will occur on the twisted coil segment" (hers, 29 December) | none | the handoff's word; that thirds sit at folds is ours, open | 4, 14 |
| Coil | **as counted:** six tight steps of a ring's total, three of each hand. **Hers:** "light caught on a loop"; a right-handed stretch with its mirror ("i think so") | 16 parts, the ladder's top row (a curl with no twist on it): 6.93 MeV, and **it pays nothing for charge** (confirmed 29 December) | page (the 16); the count is ours and fitted ("Agreed it is a fit, and agreed thirteen is not mine", 29 December) | 3, 10, 13 |
| Wide bend | a loose turn; made only where opposite twists pull together | none; under 4.6 × 10⁻⁷ parts each by the neutrino's measured bound | hers (where); the bound is ours | 4 |
| Charge | the net thirds | **one rule (confirmed 29 December): each quark pays on its own curl, and coils pay nothing.** The share is (3α ÷ 2π) × ln(Planck mass ÷ weight) × charge squared, the loop's size taken as the Planck length. A proton's whole charge as an even ball: edge 1.085 fm, 0.80 MeV (corrected 29 December from 1.03) | borrowed from Weisskopf 1939; ours; the one rule and the ball's edge are her chat assistant's, confirmed by her | 8, 11 |
| Color | the direction a step's box points | on a quark, one whole charge's share | page: "an assumption and not a result" | 8 |
| Spin; the swing | the loop's vibration; its going-round is the spin (page). **The swing holds a proton open against the pull of the coils and sets its size** (her "yes", 29 December) | none ("the swing adds no weight", page). In conflict with holding anything open (section 9) | page, marked hers there; hers, 29 December | 7, 12 |
| Size | set by the swing against the pull (hers, 29 December). The measured radius is an average over versions ("Make sure we are counting versions") | appears only inside the charge's logarithm | hers, 29 December | 9, 11, 12 |
| The pull | moving two quarks apart means more coil between them; every coil costs the same, so the pull is the same at any distance (her "I agree w this approach", 29 December) | 6.93 MeV for each coil's length. **How much distance one coil takes up is open** (hers) | hers | 12 |
| Count of loops | kept in every change | none | hers ("I think") | 6 |

**The score so far** (rule 13). Put in: the unit; the Planck length inside the logarithm; the color cost;
one count of coils for each of the muon, tau, proton and neutron; which leftover the muon's ring has; whether
folds share a curl. Could have failed, and did not: up over down 0.467 against about 0.47 measured (the two
masses themselves are quoted at a conventional scale and only their ratio is a number of nature: general
knowledge, to verify); the neutron's lead in sign and rough size (1.47 against 1.293, which is thirteen percent
off, far outside the measurement); the muon within 0.07 of a whole coil. Failed: the tau (0.63 of a coil from
either neighbor). So about six things in and three out. Every test below is built to add things out without
adding things in.

*29 December, later (section 9).* Two of the three "out" have gone: with the ball's edge corrected the lead is
1.70, not 1.47, and with one charge rule (coils pay nothing) the muon needs 15.17 coils. What stands is up
over down, and its 0.47 leans on the color cost, which was set after seeing the numbers (0.444 without it).

## 1. What fixes each number, and what does not

- **Fixed by one measurement and nothing else:** the unit (the electron). Until a second particle's weight
  follows from it with no new choice, the unit is a name for the electron's mass.
- **Fitted once for each particle:** the count of coils. This is where nearly all of every heavy particle's
  weight sits (99 % of a proton's), so at present the ledger's largest line is its remainder.
- **Bounded by a measurement:** the wide bend (near zero), by the neutrino.
- **Given no weight by assumption:** folds, thirds themselves, spin, size, the vibration, the versions.
- **Given different rules in different particles:** the charge's cost; whether curls pool before squaring.

## 2. The pairs

"Defined" means the rule says what the two do together; "assumed none" means the rule adds them as if alone.

| Pair | As it stands | State | Test |
|---|---|---|---|
| Third with third on one curl | they cancel curl together and the leftover is squared, so two thirds cost less than twice one | defined (page) | 7 |
| Curl with curl on one ring | pooled before squaring in the muon, (8 − 7)²; squared apart in the proton, 4 + 4 + 9 | **in conflict** (finding 4). *29 December, hers:* apart in a proton, one curl in an electron; "the muon is the test case" | 7, 14 |
| Coil with coil | they add, 16 each | assumed none; pooled like the fold curls they would give 3.37 and 14.67 coils for the muon and tau (*look, A8*) | 10 |
| Coil with the ring's thirds | none: "nothing cancelled" | assumed none | 10 |
| Charge with coil | a muon's coils pay the charge's share; a proton's pay nothing | **in conflict** (finding 3). *29 December, confirmed by her:* each quark pays on its own curl, and coils pay nothing. Read as covering a muon's coils too (ours), a muon needs 15.17 coils | 8 |
| Charge with charge inside a proton | each quark pays by its own charge squared, and the whole pays again as a charged ball | may count one energy twice. By pairs alone the charge part of the lead is 0.30 to 0.48 MeV; the rule needs 1.20 (section 9) | 8, 11 |
| Opposite thirds on one loop | they pull together and make the wide bends (hers, 28 December) | defined in words, not yet as a count | 4 |
| Color with color | none | assumed none | 7 |
| Spin with spin | none | **against a measurement** (294 MeV), and against eleven more: no same-quark difference is a whole number of coils (section 9) | 7, 13 |
| A quark with the kind of its neighbors | none | **against measurements** if the strange quark is a heavier step (ours) | 7 |
| Stretch with stretch across the ring | sets how often a ring pinches (hers) | defined in words; a first count at 3 to 6 coils | 6 |
| The ring with its own size | the swing against the pull (hers, 29 December) | defined in words; needs the swing to have an energy (section 9) | 9, 12 |

## 3. Her three ways of being wrong, and what each looks like in numbers

| Her words | What it looks like | The kind of test | A published case |
|---|---|---|---|
| "a factor at play we have not identified" | What the rule misses is not scattered: it lines up against something that is not in the list. Or a measured particle has no ring; or a ring has no particle. | Plot the misses against everything not in the ledger (size, spin, number of corners, number of ways to decay). List both kinds of orphan. | Nuclei: the misses of a three-term formula lined up against "even or odd", which became the pairing term. |
| "an identified factor has an emergent or combinatorial effect" | The rule is right for a part alone and wrong by an amount that grows with what the part sits beside. The same swap costs different amounts in different company. Many arrangements share one makeup. | Take differences between particles that differ in one part, in several companies: a pair term shows as a difference that changes with the company. Then check the sums in which every single-part and every pair term cancels: what is left measures effects of three at once. Count arrangements at fixed makeup. | Coleman and Glashow: neutron less proton, plus xi-minus less xi-zero, equals sigma-minus less sigma-plus. True if weights come from parts and pairs, false if triples matter. Holds. |
| "we mis-described an effect" | The same part is given two rules in two particles. Or a second form of the rule, set from the same measurements, does better on numbers neither was set from. | Write the rival forms down first, set each from the same inputs, score all on held-out numbers. | The neutron's lead: "the proton's charge makes it heavier" alone gives the wrong sign; charge (−1.0) plus the quarks' own difference (+2.5) gives it. |

One rule keeps the three apart: **a new part is the last resort.** A miss is first tested as a wrong form of
a listed part (cheapest: arithmetic), then as a pair term between listed parts (differences and sums), and
only if a pattern survives both is it a new part.

## 4. The tests, cheapest first

Each says what it settles, what would count as failing, and where it stands. "Laptop" means seconds to
minutes in the sandbox. None is registered; a registered form needs her prediction in her words first and,
for anything about size, a held-out size (rule 14).

**Test 1. The ledger as arithmetic.** *Done (look, part A; ten expectations, written first, all held).* Keeps
the page's numbers reproducible and is the place every rival form below is scored. Fails if a later edit of
the rule changes a number without saying so.

**Test 2. Does closing pick the count?** *Done (look, part C).* No: every whole number of coils closes for
six folds from 3 to 230, and for five corners with four tight steps over. This replaces the handoff's B4 and
B5, which asked whether rings close at about a hundred coils and at 222 or 223: all three do, so neither
could have told anything about the proton or the tau. What is still worth a proof: the closed form (which
stretches can take a whole turn together is a pair of conditions, pitches cancelling and hands balancing).

**Test 3. What a coil is on the ring.** *Done at 3 to 6 coils; 7 to 14 held out.* Three readings of one
coil: (a) any six tight steps, three of each hand (what the counts use); (b) a whole turn each way (the
handoff's definition); (c) a right-handed stretch with a left-handed stretch of the same length (her "i think
so"). Exact: no ring satisfies (b); (c) holds in 72 of 176 rings at 3 coils and 20 of 884 at 6. Settles
whether weight goes by tight steps or by something rarer. Hers to say which she means; if (c), the rings
allowed are a small share of those counted, and every count of the handoff's ladder has to be redone on them.

**Test 4. Where the thirds sit, and the wide-bend rule as a count** (the handoff's B3, refined). Her yes was
to "the tight turn carries it"; the handoff put the thirds at the folds. Exact: tight steps balance in every
ring that closes, so they carry no net twist; the thirds are beyond that. Three placements to count, each a
few minutes on the laptop: thirds at folds; thirds spread evenly along the tape (the ribbon's answer); thirds
free to sit on any step. For each, apply her rule "a wide bend only where opposite twists pull together"
written as a lattice rule (proposal: a loose turn may sit only between two neighboring thirds of opposite
hand) and count the rings left for each makeup. **Fails** if a proton's makeup keeps no ring that holds coil.
(The electron's half of B3 cannot fail, as the audit found, and is dropped as a test.) What it adds to the
ledger: the number of arrangements for one makeup, which is the raw material for any combined effect.

**Test 5. Orphans, both ways** (the handoff's B8, widened). A table, laptop.

- *Rings with no particle:* four folds with coil (4, 8, 16, 20 … tight steps, which the ladder left out and
  whose four thirds can add up to one whole charge); rings with no fold that carry coil; six corners with wide
  bends; the larger three-fold rings. Beside each: the rule of hers that removes it, or "none does".
- *Particles with no ring:* by her rule of 28 December a wide bend needs opposite twists, and exactly, three
  corners hold no coil. So three quarks of one kind (three ups, the delta-plus-plus; three downs; three
  strange), with a fold for each quark as in the proton's ring, can have only the bare triangle, with no coil,
  yet all three are measured and heavy (1,232 MeV and up). Three downs also have the electron's makeup, three
  thirds one way. **Fails** (for the rule as written) unless something lets like thirds hold coil. This is the
  sharpest coverage test the picture has, and it needs no run.

**Test 6. Pinching, with a number** (the handoff's B6 and B7, refined). Two rival readings, written before
the held-out sizes are read:

- (i) *The pinch count sets the rate* (B6 as written). Then close approaches must rise about as the 5.6th
  power of the coils: 7.6 million between 13.07 and 222.6.
- (ii) *The pinch chance is the same for every ring and the ways out set the rate.* Then close approaches a
  ring must stay level from ring to ring, to within what "the same coupling for the muon and the tau" allows
  (a fraction of a percent, measured; to verify), and the fifth power comes from counting the ways the pieces
  share the energy let go, which is published arithmetic.

At 3 to 6 coils the count per ring falls by a third (0.545 to 0.380) and the count over all rings rises as
about the 1.8th power: neither reading yet. The census at 7 to 14 coils is unread and is the held-out size.
**Her prediction is wanted before it is read:** does a ring with more coil pinch more often, less often, or
the same? Then B7: list the pinches of the smallest six-fold rings and see whether any gives a triangle plus
closed loops whose thirds and colors close. **Fails** for (i) if the rise is under a fourth power at held-out
sizes; for (ii) if the count per ring keeps drifting; for the decay picture if no pinch gives a triangle.
Laptop to about 9 coils; compiled code or the cloud beyond.

**Test 7. Pairs: the swap ladder, the cancelling sums, the spins.** Arithmetic on measured masses, once the
objects exist in her picture (a strange quark; a ring for three like quarks; a ring for a quark with an
antiquark).

- *The swap ladder.* The measured cost of one up-for-down swap in different company: 1.293 (nucleon), 3.272
  and 4.807 (sigma), 6.850 (xi). A ledger with no pair term gives the same cost everywhere apart from the
  charges; hers gives 1.47, 4.99 over two swaps, 1.47, 3.52, 3.52 (each 1.47 is 1.70 with the ball's edge corrected,
  section 9), short by 1.5 and then 3.3 MeV a swap with
  one and two strange quarks beside it (*look, A6*).
- *The cancelling sum.* Neutron less proton, plus xi-minus less xi-zero, less (sigma-minus less sigma-plus):
  every single-part term and every pair term cancels (by hand: with a weight for each quark and a term for
  each pair of kinds, the two sides are the same sum), and what is left measures triples. Measured: +0.06 MeV,
  with ±0.2 from the xi. So the ledger needs parts and pairs and, to that accuracy, nothing in threes. This is
  the model for every "is it emergent?" check: find the sum in which the listed terms cancel.
- *Spins.* Delta less nucleon, 294 MeV; the same for the pair of mesons the record already has under "spin
  alignment" (`WITHDRAWN.md`, section 4, the rho and the pion). **Fails** for "the swing adds no weight"
  unless lining the spins up changes the count of coils, in which case the test becomes: what does the tape
  picture say differs between a proton's ring and a delta-plus's?

**Test 8. The charge's cost: four forms, one calibration, held-out numbers.** Laptop arithmetic; partly done.

| Form | Set from | Neutron's lead | What else it predicts |
|---|---|---|---|
| The page's: quarks by charge squared, the proton as a charged ball | electron, proton's radius | 1.47 (1.70 with the ball's edge corrected) | nothing for coils; if extended to coils, −39 to −123 |
| By pairs of thirds: the product of two charges over their distance, one strength for all | electron, proton's radius | 1.92 | sigma and xi differences, each 1.9 MeV short with the strength set from the neutron instead (*look, A9*) |
| Weisskopf's share with the loop's real size inside the logarithm | electron, ring size from the census | moves the muon's count by 0.09 coils and the tau's by 1.6 for each tenfold in size (*look, A2*) | a size for every loop, which test 9 checks |
| The ribbon's: the square of the net twist over the length | electron | to work out | a charge cost that falls as a ring grows |

Held-out numbers to score on, none used to set anything: the charged pion's 4.59 MeV lead over the neutral
one (nearly all of it charge: the cleanest measured cost of a charge on a made-up particle); the published
split of the neutron's lead into −1.0 (charge) and +2.5 (quarks); the same split for the xi (+1.1 and +5.5).
All from memory, to verify. **Fails**, for any form, if it cannot give the sign of the pion's lead and of the
charge part of the neutron's.

**Test 9. Size.** The census gives each ring a size in cube edges: 5.9, 6.9, 8.9, 10.0 at 3 to 6 coils,
growing as about the three-quarters power of the coils (*look, part B; four points, a first look*). Against
it: the page's "weight times width comes out the same for every loop" (ours, there), which shrinks a loop as
it gains weight; and measurements, which give the proton 0.84 fm, the pion and kaon about 0.66 and 0.56 fm
(their weights differ sevenfold), and the electron and muon no size at all down to a thousandth of that or
less (general knowledge, to verify). Three rules for size, three different answers. **Run:** ring size at the
held-out counts, 7 to 14 coils, with a number written first (by the fit: 17 to 19 cube edges at 13 coils);
then the same for five-cornered rings. **Fails** for "one cube edge is one length for every loop" if a
muon's ring comes out more than a hundredth of a proton's.

**Test 10. The remainders.** Only after test 8 has fixed how coils are charged for, because that choice
alone moves the proton's count by 17.6 coils and the tau's by up to 39 (*look, A2, A8*). Then: every particle
with a ring gets its count from its weight; six-fold rings must land on whole numbers and five-cornered rings
on a whole number and two thirds (the four tight steps over). With n particles, chance puts each within a
tenth of its mark one time in five. **Fails** if the hits are no more than chance. This is the only test of
the coil's 16 parts that the picture can run at present, and with four particles it cannot yet pass.

**Not proposed yet: anything in the toy.** Nothing in the toy is a tape (the handoff's B10 stands as written).
The Monte Carlo runs that would measure an energy, as against count shapes, need an energy function on the
tape lattice first; the cheapest candidate is the published elastic ribbon (bend, twist, and a hard core),
run as a null model: if rings with her makeups come out with weights in her order from the ribbon alone, the
ledger has a derivation; if not, the misses say which term is missing. That is one design brief further on,
after tests 3 and 4 fix what a coil and a third are on the lattice.

## 5. The handoff's tasks, refined

| Task | Stands? | Change |
|---|---|---|
| B0 record | done 29 December | audit recorded; "thirteen (hers)", "mirror pairs of full turns", "a fold is where twist sits (hers)" and the 6.9 MeV rung corrected in the record; the handoff kept as received |
| B1 kernel under `src/` | stands | add to its tests: steps passing through each other between lattice points (none found in 1,894 six-fold rings, *look, C6*, but the check that rings are "clear of themselves" looks at points only); the growth by whole turns as a regression |
| B2 her eight | stands | the audit found a third reading: exactly eight steps share the arriving step's color, and they include straight on and straight back; that set has no three-step ring |
| B3 wide-bend rule | refined | test 4; the electron half dropped |
| B4, B5 rings at size | answered | test 2; replace with the closed form |
| B6 what picks thirteen | refined | test 6, with a number and a rival reading; "thirteen" is fitted, so the question is what picks *any* count |
| B7 decay as moves | stands | inside test 6 |
| B8 rings with no particle | widened | test 5, both ways |
| B9 the neutrino's twist | stands | joins test 4 (where thirds sit on a ring with no fold) |
| B10 the toy | stands | after tests 3 and 4 |

## 6. Hers to say (none of these holds up the tests marked done or laptop)

1. **Where do the thirds sit on the tape:** at the flat corners, along the tight spiral, or free to move
   along it? (Her yes of 28 December was to the tight turn carrying the twist.)
2. **In a proton, is there one curl for the three quarks together, or a curl for each quark?** The neutron
   being heavier than the proton sides with a curl for each.
3. **Which ring is three up quarks?** It is measured (the delta-plus-plus, 1,232 MeV), and by the wide-bend
   rule it could hold no coil.
4. **Her prediction for test 6:** does a ring with more coil pinch more often, less often, or the same?

**Her answers, 29 December** (notebook; `HYPOTHESIS.md`, "Her decisions of 29 December 2026"). 1: a leaning,
not a decision ("maybe spread out ... vibrating and hopping between different diagonals"). 2: a curl for each
quark in a proton, and one curl for an electron's three thirds. 3: open (her chat assistant's guess, the
proton's kind of ring with the spins lined up, is "not mine"). 4: "no prediction from me yet. Keep rings 7 to
14 unread."

## 7. Sources, and what is owed (rule 19)

- V. F. Weisskopf, Phys. Rev. 56, 72 (1939). As used on the page; to verify here.
- S. Borsanyi and others, "Ab initio calculation of the neutron-proton mass difference", Science 347, 1452
  (2015), arXiv:1406.4088. **Table read in the body, 29 December:** neutron less proton 1.51(16)(23), of which
  2.52(17)(24) from the quarks' masses and −1.00(07)(14) from the charge; sigma 8.09(16)(11), all from the
  quarks; xi 6.66(11)(09), of which 5.53(17)(17) and 1.14. Her figures (1.51(28), 2.52(30), 1.00(16)) are these
  with the two errors combined.
- Other published values of the charge part (given by her 29 December; each read in a search excerpt the same
  day): 0.58 ± 0.16, J. Gasser, H. Leutwyler and A. Rusetsky, arXiv:2003.13612; 1.30 ± 0.03 ± 0.47, A.
  Walker-Loud, C. E. Carlson and G. A. Miller, Phys. Rev. Lett. 108, 232301 (2012), arXiv:1203.0254, which
  updated 0.76 ± 0.30 (Gasser and Leutwyler, 1975); 1.04 ± 0.11, A. W. Thomas, X. G. Wang and R. D. Young,
  arXiv:1406.4579; the list is reviewed in O. Tomalak, arXiv:1810.02502.
- S. Coleman and S. L. Glashow, Phys. Rev. Lett. 6, 423 (1961); J. L. Rosner, arXiv:hep-ph/9707473; E. Jenkins
  and R. F. Lebed, arXiv:hep-ph/0005038. Search excerpts read 29 December.
- Particle Data Group: sigma-zero 1192.642 ± 0.024 and sigma-minus less sigma-zero 4.807 ± 0.035 read in a
  search excerpt of the 2025 table. **Read 29 December from the Group's public service (pdgapi.lbl.gov, 2026
  edition):** the masses of the electron, muon, tau (1776.93 ± 0.09), proton, neutron, lambda, the three
  sigmas, both xis, the omega-minus, the pions, kaons, K*, D, D*, D_s, D_s*, B, B*, omega, eta_c, J/psi,
  eta_b and Upsilon; the proton's charge radius 0.8407 ± 0.0006 fm; the neutron's mean-square charge radius
  −0.1155 ± 0.0017 fm² and magnetic moment −1.9130. Still from memory, to verify: the sigma(1385) and
  xi(1530), the rho, the pion's and kaon's radii, the neutrino's bound (0.8 eV; a newer bound is lower), the
  lifetimes, and up over down.
- The string tension (the measured steady pull between a heavy quark and antiquark): search excerpt read
  29 December gives its square root as 445(3)(6) MeV from one lattice paper (which paper: to verify) and 394 MeV
  from a charmonium fit; 0.18 GeV² is the textbook figure (from memory, to verify). That is 0.8 to 1.0 GeV for
  each fm. The string breaks near 1.25 fm with heavier-than-real quarks and nearer 1 fm with real ones: the
  same excerpt; which papers, to verify.
- Foldy's term for the neutron's charge spread, −0.126 fm² from the magnetic moment alone: search excerpt
  read 29 December (arXiv:hep-ph/0305120 and others); recomputed here as −0.1266.
- A. De Rújula, H. Georgi and S. L. Glashow, Phys. Rev. D 12, 147 (1975); T. DeGrand, R. L. Jaffe, K. Johnson
  and J. Kiskis, Phys. Rev. D 12, 2060 (1975). General knowledge, to verify.
- C. F. von Weizsäcker, Z. Phys. 96, 431 (1935). General knowledge, to verify.
- The muon's rate, G² m⁵ ÷ 192π³: formula read in search excerpts 29 December. The tau's lifetime and "the
  same coupling to a fraction of a percent": from memory, to verify.
- Călugăreanu, White, Fuller; Michell's instability of a twisted ring; S. Bilson-Thompson, arXiv:hep-ph/0503213;
  J. G. Williamson and M. B. van der Mark, Ann. Fond. Louis de Broglie 22, 133 (1997). General knowledge, to
  verify.
- No prior-work search has been written for the tape lattice itself (rule 15); none of the above is a claim
  that it is new or not new.

## 8. What this brief cannot show

That any ring is a particle. What any part weighs: every weight here is the page's rule, repeated. Anything at
7 coils or more except that rings close. Anything about strange quarks, the delta or mesons in her picture:
those rows are our extension of her rule, made to see where it would strain, and she has not defined them.
Anything in the toy. And the looks were written and read by the same session; the audit covered the handoff,
not this brief.

## 9. Her answers of 29 December, read back as one set; the second look; four more tests

Added later on 29 December, after her answers (notebook, verbatim). Sections 1 to 8 are as they were written
that morning except the definitions box, the pairs table, section 6 and the sources, which carry today's
changes in place.

**Read back as one set (rule 20).** *Decided by her:* a proton has a curl for each quark, and an electron's
three thirds share one curl; her rate stands (four thirds of twist is one anti-curl); the swing holds a proton
open against the pull of the coils and sets its size; the push between twists is ordinary electricity; the
pull is steady, because every coil costs the same; three folds go with the three colors, and where possible a
fold sits on the twisted stretch of coil; her bar is "right on the money or no success", and a known gap means
a missing line to find. *Confirmed by her, in her chat assistant's wording:* one charge rule (each quark pays
on its own curl, coils pay nothing); three targets from one layout (0.841 fm, about −0.115 fm², 1.293 MeV);
the ladder 16, 9, 4, 1, 0; a neutron born with one curl and four thirds; the ball's edge at 1.08 fm.
*Leanings:* the thirds spread and hop between diagonals; twist moves to its best spots and spreads onto coils
where there are coils. *Open by her word:* which ring is three up quarks; her prediction for pinching; the
distance one coil takes up; whether "three folds always make one curl" survives (she lists it as open as well
as answering it); lines for spin alignment, for company and for magnetic energy. *Reopened by her:* "always
matter because the feed is matter" (whether daughters alternate); it is not part of this ledger.

**The second look** (`sandbox/curl_each_look.py`, three runs kept; a sandbox look, which can kill and cannot
crown). Twelve expectations were written first, most of them arithmetic already done by hand in the session,
so the score (eleven held, K9 failed as written) checks that arithmetic and is not a set of predictions; K7's
test in the code allowed up to four hits where its words say chance, which did not matter at none. Parts 6
and 7 were added after runs, part 7 in answer to the fresh reader's audit of the day
(`docs/handoffs/AUDIT_2026-12-29.md`), and have no expectations. This section carries that audit's
corrections.

| | What was asked | What came back | Kind |
|---|---|---|---|
| K1 | the ladder and the two sums | 16, 9, 4, 1, 0; proton 17 parts, neutron 22 | exact |
| K2 | lightest layouts on exactly three curls | five thirds sit 2, 2, 1 and four sit 2, 1, 1: up-up-down and up-down-down. Not a result: any rule that curves upward puts the most even split lowest, and the three places and the totals of five and four were put in | exact |
| K3 | the same rule with coils free to take twist | it goes on spreading: 1, 1, 1, 1, 1 (45 parts) beats 2, 2, 1 with two empty coils (49); an electron's thirds beside two coils weigh 33 together and 27 spread | exact |
| K4 | a neutron born with one curl and four thirds | 0 parts, the neutrino's row; 32 with two coils caught; 22 once spread, so spreading runs downhill by 4.33 MeV | exact |
| K5 | the ball with its edge corrected | edge 1.085 fm, 0.796 MeV; the lead 1.70, not 1.47 (a shell gives 1.64, the measured shape 1.57); measured 1.2933 | arithmetic on a measurement |
| K6 | the charge part by pairs | the proton's three pairs cancel; the neutron's give −1/3; for two example layouts (the like pair opposite each other, or a third of the way round, at the distances the two radii give) 0.30 to 0.48 MeV, the upper figure with a spread over versions. Not a bound: the radii fix how far out the like pair sits, not how far apart. Needed 1.20, which is a like pair 0.40 fm apart; published 0.58, 1.00, 1.30 | arithmetic on measurements |
| K7 | are differences between particles of the same makeup whole coils? | nine between particles of the same quarks (about seven independent: two D pairs and two K* pairs are near-copies) and two between the charged leptons: 0 of 11 within a tenth of a whole number at 6.93 MeV; chance gives 2.2 | measurements |
| K8 | does any one weight from 4 to 12 MeV fit them? | no better than shuffled numbers: best 7.53 MeV, score 0.69, matched by shuffles one time in four (one in twelve with the near-copies dropped, nearly one in two for the seven quark pairs alone). Some weights put 7 of the 11 within a tenth (4.53 MeV); shuffled numbers manage that nine times in ten (part 7) | measurements |
| K9 | the tape at the published pull | if one strand of the ring carries the whole published pull: a coil takes up 0.0069 to 0.0088 fm; 134 coils make 0.93 to 1.18 fm; such a ring holds nothing beyond 0.23 to 0.29 fm; measured 0.84. Short by 2.9 to 3.6 times (**the expectation said three or more: failed as written**). If the ring's two strands share the pull: 0.46 to 0.59 fm, short by 1.4 to 1.8 (part 7) | a measured radius; a published pull read in excerpts; three assumptions of ours |
| K10 | weight times width | proton 4.00, pion 0.47, kaon 1.40 (in units of ħc): not one number | measurements (two radii from memory) |
| K11 | the neutron's magnetic moment alone | a charge spread of −0.1266 fm², more than the whole measured −0.1155 | published arithmetic (Foldy) |
| K12 | the muon with coils paying nothing | laid as an electron's three thirds: 15.17 coils; 14.40 or 14.25 as 2 and 1; 13.52 or 13.22 as one on each of three curls. Her own muon of 28 December (seven thirds, four the neutrino's and three more) gives the same 15.17. Over all eleven ways of laying seven thirds the count runs from 10.6 to 15.2, with 3 or 0 near a whole number by how the base is charged (chance 2.2); over the nine ways of laying six, 1 or 3 (chance 1.8), one of them 14.99 (part 7). The count cannot pick a layout | arithmetic on a measurement |

**What checks out.** The ladder is one rule, so a coil's 16 parts are not a separate choice: a quark is a coil
with twist on it (her table; the wording her chat assistant's). Her "twist moves towards its optimal spots"
agrees with the two nucleons' makeups once there are exactly three places (K2), which is the square at work
and not a test. The steady pull
is the published picture of what holds quarks: a string of fixed tension, measured from heavy quark pairs and
computed on lattices, which is also why no quark comes out alone. And the rule's quark part of the lead, 2.50
MeV, sits on the published 2.52 ± 0.30; under rule 13 that is a close number and not yet a result, because
the color cost that sets it was chosen after seeing the numbers.

**What does not, each with its kind.**

1. *The lead* (a measurement; her bar). 1.70 with the ball; 2.50 with no ball, which is the one charge rule
   to the letter; 2.0 to 2.2 by pairs for two example layouts; against 1.2933. The rule needs a charge part of
   1.20 MeV. The ball stacked on each quark's own cost may count one energy twice; the example pairs leave
   0.7 to 0.9 MeV to find, and reading the neutron's spread from positions alone is itself in doubt (K11). Candidates in the order of section 3, cheapest first: the same part
   given two rules (ball or pairs: decide once); a pair term not yet listed, of which she names one, the
   magnetic energy between the stretches (the published charge parts include a magnetic share: general
   knowledge, to verify); and only then anything new.
2. *One charge rule, and the muon* (a measurement, after the arithmetic; that the rule covers a muon's coils
   is our reading, her confirmed line names quarks). The rule removes the conflict between a muon's coils and
   a proton's, and with it the muon's near-whole count: 15.17 for her muon, and the count picks out no layout
   of its thirds (K12). The color cost and the ball are still lines of their own, so the ways of charging are
   fewer and not yet one.
3. *Spreading does not stop at three* (her rule against itself; exact). What stops a proton's thirds at three
   places, and keeps an electron's on one when a muon has coils beside them, is not the weight. Three like
   thirds spread over three curls are the thirds of three down quarks; whether such curls show a color the
   picture has not said, and a muon is measured not to feel the force that holds quarks (general knowledge,
   to verify). Her line on three folds and three colors is the
   candidate, and it needs to say when a curl with a third on it shows a color.
4. *The tape's length* (a measured radius and a published pull read in excerpts; three assumptions of ours:
   the charge sits on the ring, all the weight past the quarks is coil at rest, and the pull measured between
   heavy quarks is the pull of her strands). At the published pull the proton's tape is about 1 fm if one
   strand carries it and about 2 fm if two share it, and cannot reach 0.84 fm from its own middle either way
   (short 2.9 to 3.6 times, or 1.4 to 1.8). Three ways
   out, each a test: the pull in her picture is a third of the published one (then the spacing of heavy quark
   pairs has to come out of the same coils); the charge is spread wider than the ring by the swing (then
   weight times width has to work across particles, and K10 says it does not as it stands); or most of a
   proton's weight is not coil.
5. *A swing that holds something open has weight* (a theory's structure). A push comes from an energy that
   falls as the size grows. Against a steady pull, an energy that goes as one over the size carries half the
   weight at rest (exact); in the published bag, where the pull goes as the volume, it carries three quarters
   (already reproduced here, `sandbox/bag_look.py`). So "the swing holds the proton open" and "the swing adds
   no weight" cannot both stand; and if the swing's energy goes as one over the size a proton has about 67
   coils, not 134 (about 89 if it goes as one over the size squared). The record of 20 November has the same
   arithmetic from the other side (the hold is a half, a third or a quarter of the total as it follows
   length, surface or volume), and her words of that day, "the ring itself ... cannot be everything", sit
   against today's pull of the coils doing all the holding. Asked of her once (`HYPOTHESIS.md`).
6. *Same makeup, different weights* (measurements). If nothing else differs, the differences are not whole
   coils at 6.93 MeV, and no one weight fits them better than chance (K7, K8). So they are not coils alone;
   coils together with a spin line are not ruled out. For the two differences between leptons, spin alignment
   cannot be the line. For the nine between particles of the same quarks the published account is spin
   alignment: an energy between each pair of quarks that falls as the product of their
   weights (De Rújula, Georgi and Glashow; general knowledge, to verify). She lists the line as missing.

**Four more tests** (numbered on from section 4; none needs a decision of hers to start except where said).

**Test 11. Three targets, one layout, and two of them need no ruler.** The distance one coil takes up is
open, so compare shapes first. For a ring of the proton's kind with its three twists placed by a stated rule,
two numbers are pure shape: (a) the neutron's charge spread over the square of the proton's radius, measured
−0.1155 ÷ 0.8407² = −0.163 ± 0.002; (b) the charge part of the lead times the proton's radius, in units of
α ħc, which the rule needs to be 0.70 (1.20 MeV; the published central values put it at 0.34 to 0.76, and
their errors widen that to 0.25 to 1.03). Read plainly, (a) with the proton's radius puts the like pair
0.81 fm out and the odd quark 0.69, and (b) then wants the like pair 0.40 fm
from each other: close together and far out. **Run:** over the five-cornered rings at their four smallest
sizes, place the thirds three ways (at the folds; on the tight stretches; free to hop, her leaning), average
over the versions she asks for, and read (a) and (b). The radius itself then fixes the distance one coil takes
up, which test 12 checks. **Fails** if no placement gives (a) within its range; fails for the rule's quark
part if none gives (b). Owed before it is run as more than a look: the neutron's magnetic moment as a fourth
target, because Foldy's term says the spread cannot be read from where the charges sit alone (K11). Laptop.

**Test 12. The pull, with a ruler.** Once test 11 gives a ring's reach in coils: one coil's length is 0.8407
fm over that reach, and her pull is 6.93 MeV over that length. Target: 0.8 to 1.0 GeV for each fm. Today's
bound says it comes out at 0.28 or less if the charge sits on the ring and all the weight is coil. **Fails**
as in item 4 above unless one of the three ways out is taken, and each of those is itself a number: the
spacing of the levels of charm with anti-charm (the J/psi, measured to two parts in a million, and its
neighbors) is where the published pull is read from, so her pull has to give that spacing.

**What tests 11 and 12 do not test.** Her decision of 29 December is that the swing, against the pull, sets
the size. Both tests take the size from where the thirds sit on the ring's layout and from one coil's length;
the swing is in neither. If the swing sets the size, the radius needs two things: the distance a coil takes
up (which sets the pull) and how hard the swing pushes. Her "one number the radius still needs" holds only if
the swing's strength is a pure number, as the page's "weight times width comes out the same for every loop"
would make it, and K10 says that does not hold as it stands. A test of the swing itself needs the swing as an
object on the tape (what moves, and how wide): hers to say. Then the test is the size at which the pull times
the size equals the swing's energy, against 0.8407 fm.

**Test 13. What the spin line has to be.** The eleven differences of K7, plus the delta's, are the data. In
her picture the candidates are the count of coils (out: K7, K8) and the swing, which she has now given a job.
The published form says each difference goes as one over the product of the two weights: D* less D over B*
less B is 142.0 ÷ 45.2 = 3.1, and the bottom quark is about 3.3 times the charm. **Blocked on objects:** she
has not said what a strange, charm or bottom quark is; with those, the test is whether her swing gives the
same ratios. Until then it is the same question as test 7.

**Test 14. The muon, her test case.** Two measured facts to meet at once: its weight (to a few parts in a
hundred million) and that it shows no color. Today: her muon of 28 December (a six-cornered ring; seven
thirds, four of them the neutrino's) needs 15.17 coils with coils paying nothing; the count of coils cannot
pick among the layouts of its thirds (K12); and the weight rule alone would spread its thirds onto its coils
(K3). **Asked of her, once:** in a muon, do the three thirds that are not the neutrino's stay together on one
curl, as in an electron, or spread onto the coils, as a proton's do? If they spread, something must say why
those curls show no color.

**What this section cannot show.** Everything in section 8 still holds. The second look's parts 3 to 5 treat
strange, charm and bottom quarks, mesons and the delta as "the same quarks with more coil", which is our
extension and not hers. The tape bound reads the charge as on the ring and the weight as even along it. No
size above 6 coils has been read. The ledger adds quarks and coils in one unit of parts, and `WITHDRAWN.md`,
section 4, has "mass as one additive unit → killed; mass has parts in separate units"; the page's rule of
27 December is the later one, and whether it meets what killed the earlier one has not been checked (owed).

Drafted with Claude (Anthropic) in conversation with the owner.
