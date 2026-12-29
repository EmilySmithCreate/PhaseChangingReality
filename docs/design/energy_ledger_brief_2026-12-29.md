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
  neutron 1.47 MeV above the proton (measured 1.293), a muon with thirteen coils 105.1 MeV (measured 105.66).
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
   curl for each quark (page) gives +1.47. *Look, A4.* Kind: a measurement (1.293 above). The same assumption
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
| Curl | a full curl is worth four thirds of twist | (4 × curls − thirds) squared, in parts; all the thirds count, whichever way they turn | hers in outline ("twist cancels curl", 25 December); the form is the page's | 7, 8 |
| A third of twist | the tape's own end turned; in steps of two thirds; a third is two thirds the wrong way | none of its own: it cancels curl. Its *net* is the charge | hers | 4 |
| Fold | a flat turn, 120°, the tape's end not turned | none | the handoff's word; that thirds sit at folds is ours, open | 4 |
| Coil | **as counted:** six tight steps of a ring's total, three of each hand. **Hers:** "light caught on a loop"; a right-handed stretch with its mirror ("i think so") | 16 parts, a full curl with nothing cancelled: 6.93 MeV before costs | page (the 16); the count is ours and fitted | 3, 10 |
| Wide bend | a loose turn; made only where opposite twists pull together | none; under 4.6 × 10⁻⁷ parts each by the neutrino's measured bound | hers (where); the bound is ours | 4 |
| Charge | the net thirds | a share of the weight, (3α ÷ 2π) × ln(Planck mass ÷ weight) × charge squared; the loop's size taken as the Planck length | borrowed from Weisskopf 1939; ours | 8 |
| Color | the direction a step's box points | on a quark, one whole charge's share | page: "an assumption and not a result" | 8 |
| Spin | the swing | none ("the swing adds no weight") | page, marked hers there | 7 |
| Size | how far the ring reaches | appears only inside the charge's logarithm | nobody's yet | 9 |
| Count of loops | kept in every change | none | hers ("I think") | 6 |

**The score so far** (rule 13). Put in: the unit; the Planck length inside the logarithm; the color cost;
one count of coils for each of the muon, tau, proton and neutron; which leftover the muon's ring has; whether
folds share a curl. Could have failed, and did not: up over down 0.467 against about 0.47 measured (the two
masses themselves are quoted at a conventional scale and only their ratio is a number of nature: general
knowledge, to verify); the neutron's lead in sign and rough size (1.47 against 1.293, which is thirteen percent
off, far outside the measurement); the muon within 0.07 of a whole coil. Failed: the tau (0.63 of a coil from
either neighbor). So about six things in and three out. Every test below is built to add things out without
adding things in.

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
| Curl with curl on one ring | pooled before squaring in the muon, (8 − 7)²; squared apart in the proton, 4 + 4 + 9 | **in conflict** (finding 4) | 7 |
| Coil with coil | they add, 16 each | assumed none; pooled like the fold curls they would give 3.37 and 14.67 coils for the muon and tau (*look, A8*) | 10 |
| Coil with the ring's thirds | none: "nothing cancelled" | assumed none | 10 |
| Charge with coil | a muon's coils pay the charge's share; a proton's pay nothing | **in conflict** (finding 3) | 8 |
| Charge with charge inside a proton | each quark pays by its own charge squared, and the whole pays again as a charged ball | may count one energy twice | 8 |
| Opposite thirds on one loop | they pull together and make the wide bends (hers, 28 December) | defined in words, not yet as a count | 4 |
| Color with color | none | assumed none | 7 |
| Spin with spin | none | **against a measurement** (294 MeV) | 7 |
| A quark with the kind of its neighbors | none | **against measurements** if the strange quark is a heavier step (ours) | 7 |
| Stretch with stretch across the ring | sets how often a ring pinches (hers) | defined in words; a first count at 3 to 6 coils | 6 |
| The ring with its own size | none | open | 9 |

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
  charges; hers gives 1.47, 4.99 over two swaps, 1.47, 3.52, 3.52, short by 1.5 and then 3.3 MeV a swap with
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
| The page's: quarks by charge squared, the proton as a charged ball | electron, proton's radius | 1.47 | nothing for coils; if extended to coils, −39 to −123 |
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

## 7. Sources, and what is owed (rule 19)

- V. F. Weisskopf, Phys. Rev. 56, 72 (1939). As used on the page; to verify here.
- S. Borsanyi and others, "Ab initio calculation of the neutron-proton mass difference", Science 347, 1452
  (2015), arXiv:1406.4088. Search excerpt read 29 December: the lead comes from "a competition between
  electromagnetic effects and the up-down quark mass difference", computed to 0.3 MeV. The split (−1.00 and
  +2.52; xi +1.14 and +5.53) is from memory: to verify in the paper.
- S. Coleman and S. L. Glashow, Phys. Rev. Lett. 6, 423 (1961); J. L. Rosner, arXiv:hep-ph/9707473; E. Jenkins
  and R. F. Lebed, arXiv:hep-ph/0005038. Search excerpts read 29 December.
- Particle Data Group: sigma-zero 1192.642 ± 0.024 and sigma-minus less sigma-zero 4.807 ± 0.035 read in a
  search excerpt of the 2025 table; the other masses, the neutrino's bound (0.8 eV; a newer bound is lower),
  the radii and the lifetimes from memory, to verify.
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

Drafted with Claude (Anthropic) in conversation with the owner.
