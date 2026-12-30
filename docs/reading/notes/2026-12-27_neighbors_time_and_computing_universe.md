# Reading the neighbors: time from matter's change, and a universe that processes its own information (27 December 2026)

CLAUDE.md rules 1, 2, 13, 15, 19 and 23. This is a **reading** note, not a search note: the outside review
of 27 December 2026 (`docs/handoffs/REVIEW_REPORT_2026-12-27.md`, its sections 2.10 and 2.11) named these
papers, and until today none had been opened by us. It follows `prior_work_template.md` where that fits.

**Why it was written.** Hers, 27 December 2026: *"Please read the nearest published, incorporating their
approach, math, models, and analogies where possible. if they do not align with what we are seeing,
explain where. I would like to lean on their definitions and work where possible and come back to our own
ideas afterward."*

**Date of the reading:** 27 December 2026 (UTC).

**Who read:** an assistant session (Claude). Every reading and inference of ours below is ours, unverified
by any physicist. Outside work is a target, not a confirmation, and a close number is not a result
(rule 13). No number of ours is matched to a number of theirs anywhere in this note.

**Labels.** **[read]** read in the paper's own text today, with the sections named; **[abstract]** an
abstract or a search summary only; **[general]** general knowledge, to verify; **[ours]** our inference.
Each place where a paper does not line up with our record is marked with its kind (rule 23): a
*convention*, a *measurement*, or a *theory's structure*.

**The look.** Their formulas were redone before anything was set beside them (rule 2):
`sandbox/neighbors_time_and_computing_look.py`, nine expectations written first, nine held; output
`sandbox/out/neighbors_time_and_computing_look_run1.txt`. A look; it can kill but not crown (rule 16).

## What was read

| Paper | Identifier | Read today, in its own text | How |
|---|---|---|---|
| Moreva, Brida, Gramegna, Giovannetti, Maccone, Genovese, "Time from quantum entanglement: an experimental illustration" | arXiv:1310.4691v1; Phys. Rev. A 89, 052122 (2014) (journal reference from the review, to verify) | All seven pages: text, equations (1) to (13), appendix | arXiv PDF, text taken out with pypdf |
| Rugh and Zinkernagel, "On the physical basis of cosmic time" | arXiv:0805.1947v1 (44 pages) | Abstract; sections 1, 2 (to 2.1), 2.2, 2.3; 3.2 from page 17; 4 (opening), 4.3, 4.4, 4.5; 5.2 (from page 30), 5.3, 5.4, 5.5; 6 (pages 39 and 40). Not read: 2.1 after its first page, 3.1, 4.1, 4.2, 5.1, the references | the same |
| Dolce and Perali, "On the Compton clock and the undulatory nature of particle mass in graphene systems" | arXiv:1403.7037v2; Eur. Phys. J. Plus (2015) (journal to verify) | Introduction, section 1, Table 1, section 2 (first page). Not read: section 3 on, the lattice spectra | the same |
| Peil and Ekstrom, "Analysis of atom-interferometer clocks" | arXiv:1402.6621v1 | All of it but the reference list's tail. **This is the paper the review calls "Purdy and collaborators"; no paper by a Purdy was found, and this one says what the review reports (see section 3)** | the same; found by a web search |
| Wolf, Blanchet, Bordé, Reynaud, Salomon, Cohen-Tannoudji, "Does an atom interferometer test the gravitational redshift at the Compton frequency?" | arXiv:1012.1194v3 | Abstract and section IV (conclusion) only | the same |
| Lan and others, "A clock directly linking time to a particle's mass", Science 339, 554 (2013) | DOI 10.1126/science.1230767 | **Not opened** (not on arXiv that we found). Known here only through Peil and Ekstrom's account of it and Dolce and Perali's citation | |
| Lloyd, "Computational capacity of the universe" | arXiv:quant-ph/0110141v1; Phys. Rev. Lett. 88, 237901 (2002) (journal from the review, to verify) | All fifteen pages of text; the entropy formula also in the arXiv TeX source | arXiv PDF and source |
| 't Hooft, "The Cellular Automaton Interpretation of Quantum Mechanics" | arXiv:1405.1548v3 (259 pages) | Contents; 1.3 (end); 1.4; 2.1, 2.1.1, 2.2, 2.2.1, 2.2.2; 3.6, 3.6.1, 3.6.2; 4.1 (opening); 5.1, 5.2; 5.7.2 to 5.7.5; 7.1, 7.2; 10.2, 10.3, 10.3.1 to 10.3.4. Part II not read. (3 November's note had read 1.1, 1.2, 2.1, 3.5, 3.6, 3.6.2, 4.1, 4.3, 6, 10.3, 10.3.1) | arXiv PDF |
| Boddy, Carroll, Pollack, "De Sitter space without dynamical quantum fluctuations" | arXiv:1405.0298v3 | Abstract; the passage on recurrences at the end of section 2; section 5 A. A skim, not a reading | arXiv PDF |
| Bousso, Harnik, Kribs, Perez, "Predicting the cosmological constant from the causal entropic principle" | arXiv:hep-th/0702115v3 | Abstract and the opening of the introduction only | arXiv PDF |

Not reached: Page and Wootters 1983 itself (known through Moreva's statement of it); Penrose's own text
(known through Rugh and Zinkernagel's quotation of his 2006 paper, page 2761, and Peil and Ekstrom's
citation of *Cycles of Time*); Greenberger, Schleich and Rasel (Phys. Rev. A 86, 063622, 2012), which Peil
and Ekstrom cite for "the Compton frequency is not Doppler shifted".

## The answer first

**(a) Does any of these say a clock needs matter with mass?** Not in the form our headline had it. What
the bodies support, in three separate statements:

1. *Time is read off a clock, and a clock is a physical process* (Rugh and Zinkernagel's "time-clock
   relation"; Page and Wootters through Moreva). **Supported**, as a position argued in print, not as a
   measurement.
2. *A clock that gives a number of seconds needs something that sets a scale* (Rugh and Zinkernagel).
   Light alone, in the published theory of light, sets none; mass is the known thing that does. When every
   particle is without mass they write that what is lost is the **time scale**; an ordering of events may
   survive ("order clocks"). They do not write that time ends. **Supported in that narrower form.**
3. *The hand of a clock need not have mass* (Moreva). The clock in their experiment is the direction of
   polarization of one photon. **But** the hand turns only while the photon is inside a plate of quartz;
   in their words the photons are "decoupled from the 'flow of time'" while "traveling outside the plates".
   So the experiment has a hand without mass and a works made of matter. It does not show a clock in
   empty space.

And one thing our headline says that **none of them says**: Rugh and Zinkernagel's relation is met by a
clock that *could* be there. Empty space between galaxies today has, for them, a perfectly good time,
because the universe at this epoch holds matter from which a clock could be built; they say outright that
they do "not here question the space concept far away from us (or in the 'empty space' inside a spatially
extended material box)" (their footnote 14). Their limit is an **epoch** in which no scale-setting process
is possible anywhere, not a **place** with nothing in it. *Kind: a theory's structure* (theirs is one way
to tie time to clocks; hers, "there is no clock there", ties it to the place). No measurement separates
the two that we know of; her own condition, "we have to see what measurement says", stands.

Wording the headline could lean on, each clause theirs: **"Time is read off physical processes that could
serve as clocks. Where nothing that sets a scale could exist, there is no scale of time, though there may
still be an order of events."** That is narrower than "no clock runs in empty space" and it is published.
Whether to lean on it is hers.

**(b) When does a machine with fixed rules return to its start?** 't Hooft's published statement (section
2.2.2): a model with a **finite number of states** whose rule is a **permutation** of them (each state has
exactly one next state and exactly one previous state: deterministic and reversible) returns every state
to itself after a finite number of steps; the whole machine is "a set of simple periodic cogwheel models
with varying periodicities". Three conditions, then: finitely many states, no chance, nothing lost. Drop
"nothing lost" (his chapter 7) and the states off the loops are "only realised once if ever"; he calls the
ones with no past "gardens of Eden". Put chance in and the machine is outside his framework altogether:
his determinism is "physical laws that do not leave anything anywhere to chance" (section 10.3), and a
rule with a coin has no recurrence **time**, only at best a recurrence with probability one at a time
that is spread out. "The rules never change" is none of these conditions. The look shows all four cases
exactly (N4 to N7 below). This is the published form of the correction made in `HYPOTHESIS.md` on 27
December ("each kind of start comes round again").

**Is the toy a cellular automaton in his sense? No, as it is defined** (`TOY.md`, "rules": a move raising
the energy by ΔE "is taken with chance e^(−ΔE/g)"). Three reasons, in order of weight. (i) The rule has
chance in it: one arrangement has many possible next arrangements, so it is a table of chances and not a
permutation. (ii) His cells sit on a fixed grid and each reads its neighbors (section 5.1); the toy's
wiring is itself what changes (he allows that "the true automaton of the universe will be more complex
than an 'ordinary' cellular automaton", section 5.2, so this alone would not rule it out). (iii) The toy's
moves are a way of sampling arrangements at a coupling, not a claim about what happens next in time.
**[ours]** As a *program* with a fixed seed, the pair (wiring, state of the random-number generator) does
have exactly one next state, so the program is an automaton in the sense of his section 2.1; but two
different wirings can be sent to the same wiring by the same draw (a move taken from one, refused at the
other), so it is of the kind that loses information (his chapter 7), where what he would call real is the
class of states that end up the same. Not checked by a run. *Kind: a theory's structure.*

**(c) Lloyd's two numbers, redone** (N1 and N2 of the look). His formula for operations with his inputs
gives 2.3 × 10^119; his second form, (age ÷ Planck time)², gives 3.4 × 10^121; they differ by 150 because
the density he puts in (10⁻²⁷ kg/m³) is 150 times below the 1/(G t²) his second form assumes. His bits come
to 3.3 × 10^89 as (operations)^(3/4), and 5.7 × 10^89 with the factors he leaves out. So "10^120 operations
on 10^90 bits" **reproduces, to within about one and a half powers of ten**, which is all he claims (his
sign for "about" is defined as equal logarithms up to a number of order one). **What in the sheet's store
budget is a count of that kind:** the number of particles of old light (1.47 × 10^89 in the sheet look) is
a count of his *bits* kind: black-body light carries 3.60 units of entropy a particle, so that light is
7.6 × 10^89 bits (N3). The number of stores, each intact or snapped, is a count of bits too. Neither is a
count of his *operations* kind, and neither is an energy.

## 1. Moreva and others: a whole that stands still, a part that moves against a clock part

**[read]** all of it.

**Their definitions, in their terms.** The "problem of time": the equation for the whole universe in
canonical quantum gravity (Wheeler and DeWitt's) says the whole is static. Page and Wootters' way out: cut
the whole into a clock C and the rest R that do not interact, H = H_c + H_r; require the whole state to be
unchanged by H, H|Ψ⟩ = 0; then the state of the rest *given that the clock reads t* is

    |ψ(t)⟩_r = ⟨φ(t)|_c |Ψ⟩ = e^(−i H_r t/ħ) |ψ(0)⟩_r        (their equation 1)

which is ordinary motion of the rest. "Thus, time would be an emergent property of subsystems of the
universe deriving from their entangled nature." They name two published objections: whether quantum
mechanics can describe the whole universe with its observers, and that probabilities for "first this,
then that" are hard to get; the second is mended by Gambini and others by averaging over the outside time
that nobody inside can see (their equations 4 and 5).

**Their experiment.** Two photons in the state (|H⟩|V⟩ − |V⟩|H⟩)/√2. Both pass through the same plates of
quartz, which turn the direction of polarization at a steady rate ω. The thickness of the plates plays the
part of the outside time. *Observer mode:* read the lower photon as a clock with two marks, H ("time t₁")
or V ("time t₂"), and look at the upper photon given that reading; it is seen to turn, whatever the
plates' thickness. *Super-observer mode:* erase the clock reading and measure the pair as a whole; the
whole state is the same for every thickness (fidelity near one). With a known extra delay τ on the clock
photon the readings follow p = (1 + 2 cos² ωτ)/4 (their equations 12 and 13).

**Redone (N8).** (H_c + H_r)|Ψ⟩ = 0 exactly; equation 1 holds to rounding at thirteen times; equations 12
and 13 come back to 1 part in 10^16. The reading swings between 1/4 and 3/4, not 0 and 1: a clock with
two marks blurs what it times, which they say is "a well known effect". One slip in the paper, as its
text comes out of the PDF: the average in their equation 11, of sin²(φ + ωτ) cos² φ, is (1 + 2 sin² ωτ)/8
by hand, where a cosine is printed; equations 12 and 13, which the look checks, are right.

**In her objects.** The whole network, taken all at once, has no time of its own; a daughter has time
because one part of it can be read against another part. This is the record's "no clock runs across
universes" (`HYPOTHESIS.md`; `GLOSSARY.md`, a daughter: "with its own clock") in published form. It is also a second published reading
of "the versions not yet told apart are added": their super-observer has to *erase* the record of the
clock reading before the whole is seen to stand still, which is the published rule that things add only
when nothing has told them apart.

**What we can lean on.** The definition of time as a conditional reading (their equation 1); the two
modes as the difference between inside a daughter and the network; the price of a coarse clock.

**Where it does not line up.**
- *The clock need not have mass* (a theory's structure, and here also a measurement, since it was built):
  the hand is a photon's polarization. Our note of 24 December leaned on Page and Wootters for "time needs
  something with mass"; the body does not support that, as the review said (its 2.10).
- *But the works are matter* (ours, from their text): the hand moves only inside the quartz. The paper
  makes nothing of this; it is a remark of ours and proves nothing about empty space.
- *It is an illustration, not a test*: "it cannot discriminate between these and other proposed solutions
  for the problem of time" (their words).
- *It needs quantum states and amplitudes put in.* The mechanism is entanglement between clock and rest.
  Her picture has the amplitudes as "put in" (`HYPOTHESIS.md`, the versions), so nothing of hers derives
  this; it would be leaned on, not explained.

## 2. Rugh and Zinkernagel: what a clock needs, and where it runs out

**[read]** the sections listed above.

**Their definitions, in their terms.**
- **The time-clock relation** (section 2): "There is a logical (or conceptually necessary) relation
  between 'time' and 'a physical process which can function as a clock (or a core of a clock)' in the
  sense that we cannot – in a well-defined way – use either of these concepts without referring to (or
  presupposing) the other." Neither is more basic than the other; they reject defining time *as* what a
  clock reads.
- **The core of a clock**: the process inside it (the pendulum, not the dial). A core for cosmology must
  "1) have a well-defined duration which is sufficiently fine-grained to 'time' the epoch in question; and
  2) be a process which could conceivably take place among the material constituents available in the
  universe at this epoch."
- **Counterfactual clocks count** (footnotes 16 and 22): no clock has to be there, and no observer; "it is
  sufficient if some physical process could possibly (consistent with the available physics) have taken
  place."
- **Order and scale**: a clock may only put events in order, or may also say how much time lies between
  them. Epochs may exist "where it is only possible to speak of 'scale free' clocks, which can order
  events but not determine how much time there is in between them."
- **Einstein's light clock**: light going back and forth along a rod. It needs the rod: a length.

**Their argument, step by step.** Atoms melt; no atomic clocks before atoms (4.5). Earlier than about 10⁻⁵
seconds after the start "there are roughly no bound systems left". A particle's Compton length ħ/(mc) is a
length that needs no bound system, though they doubt it gives a process with a definite duration (5.2).
Earlier than about 10⁻¹¹ seconds the particles of the standard theory have no mass; then the theory is unchanged
by stretching every length and time by the same factor (their equation 10: t → λt, x → λx, E → E/λ), and

> "Observation #4: There is no physical basis for the time scale if only conformally invariant material is
> available."

Light cannot mend it: "The fact that electromagnetic light is not able, by itself, to set a length scale
can also be expressed by the observation ... that the massless standard model ... is scale invariant"
(4.3); counting the swings of light gives a number of swings and no number of seconds (their footnote 44,
the pendulum whose g/ℓ is unknown). Nor can expansion: if all there is stretches with the universe,
"'expansion' appears to be a physically empty concept" (5.4). They quote Penrose (2006, page 2761): "the
universe has no way of 'building a clock'. So it loses track of the scaling which determines the full
space-time metric, while retaining its conformal geometry", and note that he "appears to assume the
necessary link between time and clocks without providing further argumentation".

They name three ways a scale could come back: the slow drift of the strengths of the forces with energy
(they find it needs a scale put in first), gravity (G with ħ and c makes the Planck scale, of which they
are "suspicious ... if these cannot be associated with possible or actual physical processes at the
time"), and new physics, in which case "the time scale ... is in this sense as speculative as the new
(speculative) physics on which it is based" (Observation #5).

**In her objects.** A daughter with only light in it, in the *published* theory of light, could order its
events and could not say how long anything took or how big it was. Her "if everything is flat and empty
and still and infinitely expanding, what can be the clock?" is their question, asked of the far future
where they ask it of the first instants; Penrose joins the two ends.

**What we can lean on.** The time-clock relation as the definition; "core of a clock"; the split between
order and scale; the three requirements above as a checklist for any clock we propose (her vibrating
matter on the links included): does it have a definite duration, is it fine enough, could it exist there.

**Where it does not line up.**
- *"No clock runs in empty space" as a statement about a place* (a theory's structure): see the answer to
  (a). For them time between the galaxies today is well defined.
- *"Its time ends there"* (`HYPOTHESIS.md`, the same bullet: "If nothing with mass is ever left in a
  daughter, its time ends there; Penrose is the published relative"). Their wording, and Penrose's as they
  quote it, is that the **scale** is lost and the shape (which events can reach which) is kept. *A theory's
  structure*; the review's 2.10 said the same, and the body bears it out.
- *The toy's web is not scale-free* **[ours, unverified]**. Their Observation #4 rests on the published
  theory of light having no built-in length. A web of links has one: the link. Under our candidate arrow
  rule a packet's speed depends on its wave length (exact, the review check of 27 December, X2: 1.2156 at
  a wave of 32 cube edges, 0.618 at 4 root 3, along a cube edge), so two packets of different wave length
  sent together drift apart by an amount that counts links: light alone could then set a scale, and by
  their own Observation #5 that is a clock "as speculative as" the web. So on the toy, with that rule,
  their argument does **not** carry over, and "no clock without mass" would have to come from somewhere
  else in her picture. *Kind: a theory's structure*, with a measurement standing next to it: the speed of
  light in empty space has been looked at for any dependence on wave length and none has been found to
  very fine limits **[general, to verify; no source opened]**. Not looked at further here.
- *A relation, not a mechanism.* Nothing in the paper says matter's vibration *makes* time; they say the
  two ideas cannot be used apart. Her "time is what vibrating matter makes" says more.

## 3. Dolce and Perali, and the dispute over the Compton clock

**[read]** Dolce and Perali's introduction, section 1 and Table 1; Peil and Ekstrom, whole; Wolf and
others, abstract and conclusion. Lan and others **not opened**.

**The idea, in their terms** (Dolce and Perali). "In undulatory mechanics the rest mass of a particle is
associated to a rest periodicity known as Compton periodicity", T_C = h/(m c²): "the de Broglie internal
clock or Compton clock", and for a particle obeying Dirac's equation "this corresponds to the
zitterbewegung". In a carbon nanotube (a sheet of graphene rolled into a tube) the same relation is built
by geometry. On the flat sheet the carriers behave as particles without mass that all move at one speed,
v_F. Roll the sheet up: a carrier that goes round the tube and not along it is, seen from along the tube,
at rest, and it has a period

    T_C = C_h / v_F,      and so a mass      m = h / (C_h v_F) = h / (T_C v_F²)      (their equation 4)

with C_h the distance round the tube. Moving along the tube it obeys E² = m² v_F⁴ + p² v_F² (their equation
6), the published law for a particle with mass, with v_F in the place of light's speed. For two sheets a
distance d apart the same holds with d in the place of the circumference. They state this reproduces the
known measured properties of nanotubes ("the results presented here are not novel").

**Redone (N9).** A tube 10⁻⁹ m round at v_F = 10⁶ m/s: T_C = 10⁻¹⁵ s and m = 0.73 of an electron's mass;
the free electron's T_C is 8.1 × 10⁻²¹ s (they write "about 10⁻²¹"). Both as they say.

**In her objects.** This is the nearest published arithmetic to "a particle is curl closed into a loop"
(the wording of our note of 24 December): **something that has no mass, moving at the one speed, shut
into a closed path of length C, behaves from outside as a thing at rest with mass h/(C c)**. It is
measured, in tubes. **[ours, unverified]** If her particle is light going round a closed path of n links,
this relation is what the published mathematics would say its mass is, with one consequence to face
before leaning on it: **mass goes as one over the length of the loop**. The loop for an electron's mass
would be 2.43 × 10⁻¹² m round and for a proton's 1.32 × 10⁻¹⁵ m: the heavier particle is the *smaller*
loop, 1,836 times smaller. Whether her winding (one turn in three box steps) and her store sit that way
round is a question for her picture, not answered here. No number of ours is compared with these.
*Kind, if her picture has heavier as larger: a measurement* (the masses), *met through a theory's
structure* (this relation).

**The dispute, and who the review meant.** Lan and others (2013) locked an oscillator to an atom
interferometer and called it a clock tied to the atom's Compton frequency, 3 × 10²⁵ swings a second for
cesium (from Peil and Ekstrom's account). **Peil and Ekstrom** (United States Naval Observatory, 2014) are
the paper the review reports under the name "Purdy": the abstract says the system's performance "belies
the premise that an atom-interferometer clock is referenced to a divided-down Compton oscillation, and we
suggest that this implies there is no physical oscillation at the Compton frequency." Their reasons, read:
(i) at everyday speeds the Compton frequency enters only as a phase common to both paths, "which cancels";
what is left is the energy of motion, m v²/(2ħ), about 200 kHz in that experiment; (ii) a clock divided
down from a faster one keeps the faster one's steadiness, and this one is steadier by nothing like 10²⁰;
(iii) "the overall phase of a quantum state ... is widely accepted to be unobservable, while it is the
relative phase between two states that corresponds to a physical oscillation". **Wolf and others** (2011),
on the earlier claim that such an interferometer measures the slowing of clocks by gravity at the Compton
frequency: "incorrect"; "the Compton frequency being irrelevant" in the ordinary theories.

So our line of 24 December, "That a particle's mass sets a rate of ticking: FOUND (Lan and others)",
should read: **the rate m c²/h is the published rate at which a particle's phase turns; whether anything
physical swings at that rate is disputed in print, and the one clock claimed to be built on it has been
argued, from its own performance, not to be.** What is not disputed is the nanotube case: there the period
is the time to go round a real loop.

**Where it does not line up.**
- *A phase is not a tick* (a theory's structure, with Peil and Ekstrom's measurement argument behind it).
  A clock that moves runs slow; the rate at which a moving particle's phase turns, E/h, goes *up*. Dolce
  and Perali's own formula has it: the period T(p) = h/√(m² v⁴ + p² v²) gets *shorter* with motion. So "mass
  sets a ticking rate" cannot be carried straight into "moving clocks run slow" or "clocks near a mass
  run slow"; the published route from one to the other is through *differences* of phase between two
  states, and that is where real clocks get their rate.
- *Dolce and Perali's wider programme* (every particle as a real cycle, quantum mechanics from the cycle)
  is their proposal, cited by them to Dolce's own papers; not opened and not leaned on. The paper is in a
  general-physics section of arXiv; the nanotube arithmetic in it is standard, by its own statement.

## 4. Lloyd: counting what a universe can compute

**[read]** all of it.

**His definitions, in his terms.** Two counts and one rate.
- **Operations.** A system with average energy E above its lowest state takes at least Δt = πħ/(2E) to
  move to a state that can be told from the one it was in (Margolus and Levitin). So
  operations per second ≤ 2E/(πħ), and the count is the **energy multiplied by the time, in units of ħ**.
  Splitting the energy among many gates does not change the total.
- **Bits.** The logarithm, base two, of the number of states open to the system: I = S/(k_B ln 2), with S
  its entropy. For light at a temperature, S = 4E/(3T).
- **The link between them.** For the universe: operations ≈ ρ c⁵ t⁴/ħ (his equation 1) ≈ (t/t_P)² at the
  critical density (equation 2); bits ≈ (operations)^(3/4) (equation 3), about 10^90, and (t/t_P)² ≈ 10^120
  if gravity's own degrees of freedom are counted by the area of the horizon.
- **Three readings** of the numbers, his: an upper bound on what the matter can have computed; a lower
  bound on what a quantum computer would need to simulate it; or, "more controversial", the count of what
  the universe *has* done, taking one operation as any piece of it turning by a quarter turn of phase.

**Redone (N1, N2).** Above, under (c). One misprint: the entropy formula in the arXiv version ends in
V^(1/4) (it is so in the TeX source); it must be V to the first power to be a pure number, and with V it
gives his equation 3 exactly (the ratio is 1.000000000000 in the look). The printed journal version was not
checked. If all his matter became light it would be at 18.6 K.

**How his bookkeeping keeps counts and energies apart.** Bits come from entropy; operations come from
energy *times time*; energy alone is neither. A count of bits turns into an energy only through a
temperature (E = (3/4) T S for light), which is to say only at a stated time. That is the review's
objection 1.23 to our "80 powers of ten short in the light" in his terms: we had divided a count of
particles (a bits kind of number) by an energy. **Done his way (N3), with the sheet look's own inputs:**
the old light in the part of the universe we can see is 1.47 × 10^89 particles, 7.6 × 10^89 bits, and
*today* its energy is 9.9 × 10^76 proton rest energies, 1.1 × 10⁻³ of the rest energy of the 8.9 × 10^79
particles of matter (the published ratio of light to ordinary matter today, **[general, to verify]**). At
an earlier time the same count of particles carried more energy, in proportion to how much smaller the
universe was. So a store budget has three columns, not one: how many (bits), how much (energy, at a named
time), and how much times how long (operations). The matter half of the old comparison (a count against a
count) was already of one kind and stands, as the response of 27 December says.

**In her objects.** A store that is intact or snapped is one bit. A daughter's whole life has a count of
operations, its energy times its age over ħ. His third reading is her "a universe that runs itself".

**What we can lean on.** The two formulas as the standard ceilings; the rule that an energy is never read
off a count without a temperature and a time; his own caution ("the author encourages the reader not to
follow in Dirac's footsteps and take such numerology too seriously", of the large-number coincidences he
shows fall out of his formulas, which is rule 13 in his words).

**Where it does not line up.**
- *His numbers are ceilings for a horizon's worth of our universe, reckoned with quantum mechanics put in*
  (a theory's structure). They say nothing about a sheet of stores inside a black hole, and a sheet whose
  count came out above the holographic count for its own area (area ÷ Planck length squared, his section 2)
  would be at odds with a published bound. Not computed here: it needs the sheet's area in meters, which
  the record does not fix.
- *A second paper is the one read on 3 November* (arXiv:quant-ph/0501135, the universe as a quantum
  computation whose histories are spacetimes). That note stands; today's paper is the earlier counting one.

## 5. 't Hooft: a machine with one real state, and quantum mechanics as its bookkeeping

**[read]** the sections listed above.

**His definitions, in his terms.**
- **Ontological state** (2.1): "a state our deterministic system can be in". They "do not form a Hilbert
  space, since in a deterministic theory we have no superpositions", but he *declares* them an orthonormal
  basis, ⟨A|B⟩ = δ_AB, and builds the space on them.
- **Template** (2.1): a combination Σ λ_A |A⟩ "describing a situation where the probability to find our
  system to be in the ontological state |A⟩ is |λ_A|²"; "the template states are not ontological". The
  phase of λ_A "plays no role whatsoever".
- **The rule**: a permutation of the ontological states, written as a matrix of zeros and ones; "it should
  be invertible". Because a permutation matrix is unitary it can always be written U = e^(−iH δt): "there
  is always a Hamiltonian", and templates obey the same Schrödinger equation as the real states.
- **The cogwheel** (2.2, 2.2.1): N states in a ring, each stepping to the next. Its matrix has eigenvalues
  e^(−2πik/N); its energy levels are 2πk/(N δt), evenly spaced, "the spectrum of an atom ... in a weak
  magnetic field"; it "returns to itself after the period T = N δt". This "can be regarded as the universal
  description of any system that is periodic with a period of N steps in time."
- **Beables, changeables, superimposables** (2.1.1): quantities that are properties of the real state;
  operations that carry one real state to another; operations that carry a real state to a mixture.
- **Cellular automaton** (5.1): the data sit in cells of a fixed grid, each cell holding a limited amount;
  the next value of a cell depends on its neighbors' last values (locality); reversible if the past can be
  got back by a rule of the same kind, for which he gives the form Q(x, t+1) = Q(x, t−1) + F(neighbors at t).
- **What "superposition" means** (5.2, 5.7.4): "The universe is in a single ontological state, never in a
  superposition of such states, but, whenever we use our templates ... we use superpositions just because
  they are mathematically convenient." "Superpositions are man-made." The hydrogen atom, every known
  particle and even empty space (5.7.5: "the vacuum is not an ontological state") are templates.
- **Information loss** (7.1): if two states can step to the same state the matrix is not unitary. He then
  takes as real not the states but the **classes of states that end up the same**; the classes are
  permuted, so quantum mechanics is kept. States with no past are "gardens of Eden". His example is
  Conway's game of life.

**Redone (N4 to N7).** The ring of N: eigenvalues, his closed formula for H (equation 2.26), evenly spaced
levels, and e^(−iH) = U, all to rounding for N = 3, 5, 12, 60; his printed 3 × 3 matrix (2.18) to 4 × 10⁻¹⁶;
the first power of U that is the identity is the N-th. A shuffled permutation of 12 states returns each
state after its cycle's length and the whole after the least common multiple (the seeded shuffle happened
to be one cycle of 12; not re-drawn). His five-state model with loss: our matrix equals his printed (7.2);
it is not unitary; states 4 and 5 are visited once in a thousand steps; three classes, {1}, {2,4}, {3,5},
going round in three. A coin flipped once and repeated for ever: the start is never seen again and each
history shows one face only. A ring that steps with chance one half and waits otherwise: its eigenvalues
lie inside the unit circle (largest after 1 is 0.966), so there is no Hamiltonian of his kind; a full turn
takes 24 steps on average with a spread of 4.9, and no single number of steps has a chance above 0.084.

**How he handles Bell, by section.**
- *What he gives up* (3.6): "The real extra assumption made by Bell, and more or less tacitly by many of
  his followers, is that both Alice and Bob should have the 'free will' to modify their settings at any
  moment, without having to consult the settings at the system S that produces an unstable atom." Their
  choices "have their roots in the distant past, going back all the way to the Big Bang." This is the
  second of the two conditions as `HYPOTHESIS.md` now words them (the hidden values "do not depend on
  which measurement is chosen"): he drops that one.
- *What he keeps*: local equations for the real states ("even in a deterministic theory obeying local
  equations, configurations of template states may have non-trivial space-like correlations", 3.6.2).
- *What he also rejects* (5.7.2, 10.2): "counterfactual definiteness", the idea that a measurement not
  made still had a result. "We should emphasise categorically that no such assumption is made in the
  Cellular Automaton Interpretation."
- *The mechanism he offers* (3.6.2, 5.7.3, 10.3.3): an "ontology conservation law": "an ontological state
  evolves into an ontological state; superpositions evolve into superpositions"; so the source already
  holds "non-local information about the future" in a form that cannot be used. He names it:
  "superdeterminism". He works one example, a three-way correlation W = |sin(4c − 2a − 2b)|/(2π²) that
  gives the quantum answer (3.6.1).
- *What he concedes*: "there is a problematic element in this argument" (3.6.2); "these features still
  carry a sense of mystery" (10.3.3); "We cannot exclude the possibility that the apparent non-locality in
  the ontic – template mapping" remains (10.3.1); and "an ontological basis for the Standard Model has not
  yet been found" (4.1, read on 3 November).

**In her objects.** Her rule table, if it sends each allowed arrangement of curl and twist to exactly one
next arrangement and nothing is lost, is his cogwheel, and "each kind of start comes round again" would
then be *exact*, with a period, for every start that is on a loop. If two arrangements can lead to the
same one (**[ours]** a burp that keeps no record of what fell in would be such a step), only the starts
on the loops come round; the others happen once. If a coin is anywhere in the rule, there is no period, and recurrence has
to be argued start by start, as the corrected line in `HYPOTHESIS.md` says. Which of the three her rules
are is not decided anywhere in the record (step 2 of the note of 3 November asked it and it is still
open).

**What we can lean on.** The vocabulary (ontological state, template, beable, garden of Eden,
info-equivalence class); the cogwheel as the exact statement of recurrence; the construction of a
Hamiltonian from a permutation, which is a ready-made way to give the toy's exact small state spaces
energy levels if a deterministic rule is ever written for them; and his way of stating Bell's two
conditions, which matches ours as corrected.

**Where it does not line up.**
- *One real state against "reality is the set of versions"* (a theory's structure). He rejects many real
  versions; his superposition is ignorance of the one real state. Hers of 24 December is the set, with
  amplitudes. The note of 3 November has this fork and it is unchanged. (Nothing here asks for
  `WITHDRAWN.md` section 7's "superposition as the set of undetectably different versions of the whole
  world" back; his reading is a different one, and a positive count over real states is, as that file's
  next line records, classical unless something like his dropped condition is added.)
- *Amplitudes.* In his scheme only |λ|² means anything and the phases are a tool. Her "the arrows of
  versions not yet told apart are added" needs the arrows themselves. *A theory's structure.*
- *Chance.* His framework has none; the toy's rule has it (answer (b)). *A theory's structure.*
- *The measured violations of Bell's inequality* are met in his scheme only by superdeterminism, which
  most of the field does not accept **[general]**; that is his cost, stated by him. *A measurement met
  through a theory's structure.*
- *Our sentence of 24 December, "'t Hooft (2014): quantum mechanics rebuilt on such a grid of cells"*,
  reads as done. In his own words it is "the search for such a basis"; no such basis for the known
  particles exists. The review said so (2.10) and the body bears it out. Better: "'t Hooft (2014) proposes
  that quantum mechanics is the bookkeeping of a machine with one definite state, and shows it for small
  models."

## 6. Two more the review named, skimmed

**Boddy, Carroll and Pollack** **[read: abstract, one passage of section 2, section 5 A]**. Their claim
turns on one thing we can state exactly: whether the space of states is finite. "For finite d_E, Hilbert
space is bounded, and one can derive a quantum version of the Poincaré recurrence theorem; for infinite
d_E, the recurrence time" goes to infinity. So: endlessly many states, the empty universe settles and
throws up nothing; finitely many, "there will be Poincaré recurrences and dynamical Boltzmann fluctuations
into lower-entropy states". **This cuts against using both of two things at once** **[ours]**: her "maybe
there are only so many ... ways the seed can open" (finitely many kinds, which is what makes starts come
round again) is, in their analysis, the very case in which observers thrown up by chance are *not*
escaped. *A theory's structure.* Our story's "at least in some cases" is right, and the case is the
infinite one.

**Bousso, Harnik, Kribs and Perez** **[abstract and opening only]**. The causal entropic principle weights
a universe by "the total entropy production within a causally connected region" (the causal diamond), in
place of counting observers. `WITHDRAWN.md` section 6 records that our measure moved to a "causal-diamond
weight"; this is the published proposal of that family, and the weight in it is an entropy produced, a
count of Lloyd's bits kind. Whether ours is the same weight was not checked. The body was not read.

## What this changes in our earlier notes (proposed here; no other file was edited)

| Where | As it stands | What the bodies support |
|---|---|---|
| `2026-12-24_prior_work_time_from_matter.md`, verdict, first line (as narrowed 27 December) | Time is read off a clock part: FOUND (Page and Wootters, summary only). The clock must have mass: NOT shown; Penrose alone | **Confirmed from the text**, with two additions: the built clock's hand is a photon and its works are quartz (Moreva); what is lost without mass is the scale of time, order may remain, and a clock that could exist is enough (Rugh and Zinkernagel, Observation #4, footnotes 14, 16, 22) |
| the same, second line | A particle's mass sets a rate of ticking: FOUND (Lan and others) | **Narrow it**: the rate is the published rate of the phase; that anything swings at it is disputed (Peil and Ekstrom; Wolf and others); the undisputed case is a carrier going round a nanotube (Dolce and Perali) |
| `2026-12-24_prior_work_self_running_universe.md`, 't Hooft row | "quantum mechanics rebuilt on such a grid of cells" | A proposal, shown for small models; no such basis found for the known particles |
| the same, Boddy and others | "at least in some cases" | The case is an endless space of states; with finitely many the recurrences return |
| `HYPOTHESIS.md`, "No clock runs in empty space, subject to what measurement says" | Penrose as the relative; "its time ends there" | Published wording available (answer (a)); "the scale of its time is lost" is what the sources say. **Hers to decide; not edited** |
| `HYPOTHESIS.md`, "each kind of start comes round again" | corrected 27 December with the coin | The published conditions are finitely many states, no chance, nothing lost ('t Hooft 2.2.2, 7.1); the look has each case |
| the response of 27 December, 2.10 | "Purdy and collaborators" taken as the reviewer's | The paper is Peil and Ekstrom, arXiv:1402.6621; a slip of the name in the review, its content right |

## Verdict

Not a search, so no NOT FOUND or FOUND is given. Of the review's two rows: **"Time from matter's change:
relational clocks, limits on operational time and mass-associated periodicity"** is an accurate account
of what Moreva, Rugh and Zinkernagel, and Dolce and Perali supply, and none of the three supplies "a clock
needs mass" or "matter's vibration makes time". **"Universe processing its own information: physical
computation and a proposed underlying deterministic system"** is accurate for Lloyd and 't Hooft.

What would change this: Page and Wootters and Penrose in their own text; Lan and others with the replies
in the same journal; Greenberger, Schleich and Rasel on why the Compton frequency is not shifted by
motion; Rugh and Zinkernagel's sections 4.1 and 4.2 (the scale factor and temperature as clocks) and their
follow-up on quantum constituents; 't Hooft's part II (chapter 21, the reversible automaton, and 22, on
locality); the journal version of Lloyd for the misprint; a source for the limits on light's speed
depending on wave length; Boddy and others and Bousso and others read whole.

## Proposed `REFERENCES.bib` entries (not edited into the file)

```bibtex
@article{Moreva14,
  author = {Moreva, Ekaterina and Brida, Giorgio and Gramegna, Marco and Giovannetti, Vittorio and Maccone, Lorenzo and Genovese, Marco},
  title  = {Time from quantum entanglement: an experimental illustration},
  eprint = {1310.4691}, archivePrefix = {arXiv}, year = {2013},
  note   = {Journal reference Phys. Rev. A 89, 052122 (2014) from the outside review, to verify. Read whole 2026-12-27 (arXiv v1). Page and Wootters' mechanism with a photon's polarization as the clock; the hand turns only inside quartz plates.}
}
@misc{RughZinkernagel08,
  author = {Rugh, S. E. and Zinkernagel, H.},
  title  = {On the physical basis of cosmic time},
  eprint = {0805.1947}, archivePrefix = {arXiv}, year = {2008},
  note   = {Journal reference to verify. Read in part 2026-12-27 (sections in docs/reading/notes/2026-12-27_neighbors_time_and_computing_universe.md). The time-clock relation; no physical basis for the time scale if only conformally invariant material is available (Observation 4).}
}
@article{DolcePerali15,
  author = {Dolce, Donatello and Perali, Andrea},
  title  = {On the Compton clock and the undulatory nature of particle mass in graphene systems},
  eprint = {1403.7037}, archivePrefix = {arXiv}, year = {2015},
  note   = {Journal (Eur. Phys. J. Plus) to verify. Read in part 2026-12-27. m = h/(C_h v_F) for a carrier going round a nanotube.}
}
@article{PeilEkstrom14,
  author = {Peil, Steven and Ekstrom, Christopher R.},
  title  = {Analysis of atom-interferometer clocks},
  eprint = {1402.6621}, archivePrefix = {arXiv}, year = {2014},
  note   = {Journal reference to verify. Read whole 2026-12-27. Argues there is no physical oscillation at the Compton frequency. The outside review of 2026-12-27 cites it as "Purdy and collaborators".}
}
@article{Wolf11,
  author = {Wolf, Peter and Blanchet, Luc and Bord{\'e}, Christian J. and Reynaud, Serge and Salomon, Christophe and Cohen-Tannoudji, Claude},
  title  = {Does an atom interferometer test the gravitational redshift at the Compton frequency?},
  eprint = {1012.1194}, archivePrefix = {arXiv}, year = {2011},
  note   = {Journal reference to verify. Abstract and conclusion read 2026-12-27.}
}
@article{Lloyd02,
  author = {Lloyd, Seth},
  title  = {Computational capacity of the universe},
  eprint = {quant-ph/0110141}, archivePrefix = {arXiv}, year = {2001},
  note   = {Phys. Rev. Lett. 88, 237901 (2002) from the outside review, to verify. Read whole 2026-12-27 (arXiv v1). ops ~ rho c^5 t^4/hbar ~ 1e120; bits ~ ops^(3/4) ~ 1e90. The arXiv entropy formula prints V^(1/4) where V is needed.}
}
```

For `tHooft14`: add to its note *Read further 2026-12-27: 2.2.1, 2.2.2, 5.1, 5.2, 5.7.2 to 5.7.5, 7.1, 7.2,
10.2, 10.3.2 to 10.3.4. Recurrence needs finitely many states and a permutation (2.2.2); with information
loss the classes are what is real (7.1).*
