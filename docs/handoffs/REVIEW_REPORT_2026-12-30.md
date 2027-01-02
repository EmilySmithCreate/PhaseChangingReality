# Outside review of 28 to 30 December 2026, as received

*How this file came to be (ours, 30 December 2026 UTC).* The owner pasted this report into the working
session. It is the reply of a read-only session of another model family to `REVIEW_HANDOFF_2026-12-30.md`
(the paste's last line named the model as "GPT-6.3 Astra High"). The paste had lost its markup: headings,
tables, one code mark and one block quote were put back by us, by script, and three lines of interface text
at its end were dropped. No word or number of the reviewer's was changed; its formulas are left in the
notation received, and its links are as it wrote them (from the repository's top folder). Our check of it
is `REVIEW_RESPONSE_2026-12-30.md`.

---

# Independent review — 30 December 2026

Verdict: The tape-closing theorem survives independent review. The proposed particle-energy calculation does not yet reproduce the measured numbers. I found additional errors and two results that materially change the next tests.

I reviewed the working copy through 9368d38, including the uncommitted work requested in [the outside-review specification](docs/handoffs/REVIEW_HANDOFF_2026-12-30.md).

I changed no repository files, made no commits or pushes, and left the reserved 7–14 coil pinch census untouched.

One limitation matters. I received the earlier audit before discovering the review specification. Consequently, this was an independent mathematical and computational review, but not a fully blind one. I wrote separate enumeration and calculation code without importing the repository's search implementations.

## 1. Errors I am confident about

### 1.1 The ring searches exclude valid rings that change the reported size sequences

Severity: High

The most important new geometric finding concerns zigzags, meaning consecutive tight turns of opposite hands.

The [handoff, lines 247–253 (line 247)](docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md#L247) correctly acknowledges that the searches organized by stretches exclude zigzags. It leaves open whether they occur in the particle families at larger sizes.

I found examples in all three families.

| Family | Previously reported sequence of tight turns | Additional example |
|---|---|---|
| Four folds | 4, 8, 16, 20… | 12 |
| Three folds and two wide bends | 4, 10, 16, 22… | 8 |
| Six folds | 18, 24, 30, 36… | 8 |

Each example returns to its starting point, returns to its starting direction, visits no lattice point twice, has balanced tight and wide turns, and has no intersection between interiors of steps.

Here are reproducible examples. Start with (2,1,1). Number the eight rotations from 0 through 7 in precisely the order used in tape_rings_look.py, lines 41–64. Each digit specifies the rotation following the current step.

| Folds | Wide bends | Tight turns | Rotation sequence |
|---|---|---|---|
| 4 | 0 | 12 | 0014233754407673 |
| 3 | 2 | 8 | 0060675230552 |
| 3 | 2 | 10 | 000363375536673 |
| 6 | 0 | 8 | 00156237533042 |

The ten-turn example is particularly important. It shows that the restriction also leaves out shapes at sizes already searched.

The statement at [shape_numbers_look.py (line 155)](sandbox/shape_numbers_look.py#L155), “Every five-cornered ring closing as tape,” is therefore too broad. The same applies to the [energy brief, lines 511–516 (line 511)](docs/design/energy_ledger_brief_2026-12-29.md#L511).

Consequence: The 39 rings used to investigate proton charge arrangements are a legitimate restricted sample. Their findings cannot yet be extended to every five-cornered ring allowed by the tape's closing rule.

Whether zigzags belong in a physical particle is still the owner's decision.

### 1.2 The charge calculation changes when charges are actually spread along the tape

Severity: High

[shape_numbers_look.py (line 17)](sandbox/shape_numbers_look.py#L17) describes charges as spread evenly along stretches.

Lines 264–272 calculate their squared distances using the continuous straight segments, but calculate their electric interaction using the distance between step midpoints.

The brief acknowledges midpoint sampling at line 579. It does not establish how much that approximation changes the answer.

I independently reconstructed the 39 shapes and all 1,287 charge placements. I then calculated the average inverse distance between the continuous segments, treating the common endpoint of adjacent segments analytically.

The results stabilized as I increased numerical resolution from 64 to 256 to 1,024 subdivisions.

| Result | Repository's midpoint calculation | Continuous calculation |
|---|---|---|
| Placements examined | 1,287 | 1,287 |
| Within 10% of the neutron spread target | 58 | 58 |
| Within 10% of the electric-energy target | 39 | 43 |
| Within 10% of both | 3 | 7 |
| Reaching the required electric contribution | 33 | 49 |
| Reaching it before 22 tight turns | 0 | 3 |
| Within the measured spread uncertainty and 10% of electric target | 0 | 2 |

The [brief, line 569 (line 569)](docs/design/energy_ledger_brief_2026-12-29.md#L569) says “none below 22 tight turns.” That is specific to the approximation used.

For example, one placement at 16 tight turns gives the following dimensionless values.

- Neutron spread ratio of −0.167799.
- Electric contribution of 0.698604 using midpoints.
- Electric contribution of 0.735638 using continuous integration.
- Required electric contribution of 0.701283.

This changes when the threshold is first crossed.

It does not establish a successful prediction. There are still many adjustable placements, and the two charge targets were already known.

### 1.3 There is a stronger failure of the equal-weight, point-charge interpretation

Severity: High — new calculation

The arrangement look and the shape-number look contain two formulas that ought to be tested together.

Let \(a\) be the separation of the two like charges. Let \(R_p\) be the proton's charge radius.

With equal weight at the three point charges, arrangement_by_makeup_look.py correctly gives

\[
R_p^2=\frac{a^2}{3}.
\]

The pair-energy rule in shape_numbers_look.py gives

\[
E_{\mathrm{electric}}=\frac{\alpha\hbar c}{3a}.
\]

Combining them removes the freedom to choose the arrangement.

\[
E_{\mathrm{electric}}
=\frac{\alpha\hbar c}{3\sqrt3R_p}.
\]

Using the measured radius of \(0.8407\pm0.0006\) fm gives the following.

| Quantity | Independent calculation |
|---|---|
| Separation of the like charges | 1.45614 fm |
| Electric contribution | 0.32963 MeV |
| Electric contribution required by the ledger | 1.20117 MeV |
| Resulting neutron–proton mass difference | 2.16487 MeV |
| Measured difference | 1.29333 MeV |
| Unexplained difference | 0.87154 MeV |

This is an exact consequence of the specified assumptions, followed by arithmetic on measured inputs.

No choice of a single triangle fixes this discrepancy. Moving the third charge can adjust the neutron radius, but it cannot change the electric contribution once the proton radius is fixed.

I also checked whether averaging different placements on one of the 39 rings could repair the discrepancy.

For arbitrary probabilities of the three placements, the dimensionless electric contribution becomes

\[
B=\frac{\sqrt{\langle a^2\rangle}\langle1/a\rangle}{3\sqrt3}.
\]

For a fixed ring, the largest possible value can be bounded by mixing its shortest and longest fold separations. This follows from the convexity of \(1/\sqrt{x}\) with \(x=a^2\).

The largest separation ratio among the 39 rings is 3.94277. Maximizing over the probabilities gives

\[
B\leq0.352493.
\]

The ledger requires \(B=0.701283\).

Even the most favorable weighting gives at most 0.604 MeV, about half the required contribution.

This result applies to the common geometry, point charges, equal weights at the three twists, and the stated electric pair rule. Different charge distributions, different proton and neutron arrangements, additional interactions, or different weight distributions remain open.

That is a concrete restriction on the model worth recording.

### 1.4 The written closing formula has the wrong sign

[Handoff:217–219 (line 217)](docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md#L217) and [tape_closing_proof_look.py (line 23)](sandbox/tape_closing_proof_look.py#L23) give the returning angle as

\[
tA+lB.
\]

The implemented calculation at line 172 uses

```
want = -(tt * a_t + ll * a_l)
```

The negative sign is correct under the repository's orientation convention.

The earlier tape_rings_look.py also uses the negative sign.

The measured quantity in the elementary-turn calculation is the rigid rotation relative to the plain fold. Recovering the plain fold relative to the rigid rotation reverses that sign.

The notebook repeats the incorrect positive expression around lines 10089–10093.

The conclusion about balancing the two hands remains correct. Reversing an angle preserves whether it is a whole number of thirds.

### 1.5 Four cubes of forward travel do not establish a cube's storage capacity

[Handoff:260–262 (line 260)](docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md#L260) says a cube holds a quarter of a turn.

The calculation in same_hand_stretches_look.py, lines 152–173, establishes that three steps advance the spiral by (4,4,4) and that its vertices lie about 0.4714 cube edges from its axis.

A whole turn is therefore four body-diagonal cube lengths of axial advance.

But the actual step (2,1,1) passes through the interiors of two unit cubes. The three successive steps pass through six cube interiors. The code assigns cubes = moved[0], which measures displacement along one coordinate.

These are different quantities.

The calculation establishes the spiral's pitch. It does not establish a maximum occupancy, an exclusion rule or an energy capacity for a unit cube.

This also affects HYPOTHESIS.md:1276 and STATE.md:188–189.

### 1.6 “A right and a left stretch of the same length” is a different test from the one run

[Handoff:112–113 (line 112)](docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md#L112) reports 72 of 176 and 20 of 884.

The actual test at energy_ledger_look.py:441 compares the complete sorted lists of positive and negative stretch lengths. It requires every stretch to have a matching partner.

My independent counts give the distinction.

| Coils | Rings in the repository's counting convention | At least one matching pair | All stretches paired |
|---|---|---|---|
| 3 | 176 | 156 | 72 |
| 4 | 308 | 212 | 20 |
| 5 | 526 | 416 | 212 |
| 6 | 884 | 596 | 20 |

Even complete matching of lengths does not establish that the two stretches are geometrical mirror images.

The distinction matters for the owner's provisional mirror-pair interpretation.

### 1.7 Some rings described as not crossing themselves do cross

same_hand_stretches_look.py:331 describes its 115 rings as rings that do not cross themselves.

The underlying _simple() function in tape_rings_look.py:196–205 checks repeated vertices. It does not check intersections between interiors of steps.

My independent segment-intersection calculation found two intersecting shapes among those 115, including one with coil.

For the latter, two of the segments are

\[
(3,1,2)+t(-2,1,-1)
\]

and

\[
(2,1,1)+u(1,1,2).
\]

They intersect at \(t=u=1/3\).

The count of 115 is correct under the review specification's no-repeated-vertex definition. Under an additional prohibition on interior crossings, it becomes 113, including 112 with coil.

I also found two such crossings among the 684 six-cornered one-hand shapes.

All of these checks stayed below the reserved sizes.

### 1.8 The neutrino currently faces contradictory requirements

The following statements cannot all describe the same object.

- The [28 December handoff, line 113 (line 113)](docs/handoffs/HANDOFF_2026-12-28_tape_picture.md#L113) assigns the neutrino four wide bends and no folds.
- HYPOTHESIS.md:1700 assigns it two thirds of twist each way.
- HYPOTHESIS.md:1288 says a loop with no fold holds no twist.
- The [energy brief, line 324 (line 324)](docs/design/energy_ledger_brief_2026-12-29.md#L324) still asks where the neutrino's thirds sit on a ring with no fold.

The newer fold requirement therefore threatens the existing neutrino construction directly.

This deserves the same prominence that the three-up problem received.

The statement that its four wide bends are individually bounded by its measured mass also assumes those bends have nonnegative additive costs and that the four-bend construction survives.

### 1.9 The muon's twist bookkeeping is still inconsistent

The 30 December handoff refers to the muon's three thirds at lines 143 and 477. The 28 December handoff records six thirds. The amended curl_each_look.py:369–373 describes seven thirds.

There are three separate quantities here.

1. The number of places carrying twist.
2. The total absolute amount of twist.
3. The signed sum of twist.

Six contributions of exactly one third each cannot add to three thirds with either sign. The sum of six quantities each equal to \(+1\) or \(-1\) is even.

Six occupied places can give the desired charge if some carry two thirds. The earlier script actually enumerates these cases.

The owner's “Sounds right” does not establish that the muon carries seven absolute thirds. Her later question about four of seven is relevant evidence, but it is still a question.

The figure of 15.17 coils must identify the particular layout and charging assumption from which it follows.

### 1.10 A lower limit on proton lifetime has become a measurement of pinching

[Handoff:298–300 (line 298)](docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md#L298) says a proton is measured not to pinch for over \(6\times10^{60}\) ticks and concludes that timing makes a pinch rare and not never.

The PDG proton listing, mean-life table gives a 90% confidence lower limit for invisible disappearance of a bound proton.

It does not measure a pinch, establish that pinching is possible, or establish a nonzero proton decay rate.

A stable proton remains consistent with that limit.

Similarly, the neutron has a measured lifetime. Identifying its decay with a geometric pinch belongs to the hypothesis.

### 1.11 The most recent answer about the heavier up-up-down particle contains a physics error

The final notebook entry, added after the third audit, says at [NOTEBOOK.md (line 10660)](sandbox/NOTEBOOK.md#L10660):

> In print the only difference is which way the three spins point.

That is too strong.

Published physics: The proton and the Delta-plus have the same valence flavors, but different total spin and different total isospin. Isospin describes how the state behaves under transformations that exchange up and down flavors. Their quantum states have different symmetry.

The PDG Delta table gives the Delta spin and isospin as \(3/2\). The PDG nucleon table gives the nucleon values as \(1/2\).

The earlier answer separating up and down flavor from handedness is substantially correct.

The owner should additionally be told that the heavier state is not simply a proton with one classical arrow flipped.

### 1.12 The claim that the large-ring holdout was completely unread needs qualification

The reserved census appears to remain unread.

However, energy_ledger_look.py:540–575 calls crossings() while testing the growing families, including sizes above 36 tight turns.

The earlier code therefore already tested selected large rings for crossings as a condition of accepting their construction.

This does not reveal the reserved frequency of pinching. It does mean the record should distinguish an untouched census from selected large-ring crossing checks.

I did not repeat those checks.

## 2. Things that are probably wrong or overstated

### 2.1 The definition of the middle of a stretch changes the equidistance result

same_hand_stretches_look.py:125–129 uses the arithmetic mean of the vertices of a stretch.

Other reasonable definitions include the point halfway along its length and the center of a uniform distribution along its steps.

For eight corners and six tight turns, I independently searched the restricted stretch family under all three definitions.

| Definition of middle | Shapes with three equally long, same-hand stretches forming an equilateral triangle |
|---|---|
| Average of vertices, as in the repository | 1 |
| Halfway along the stretch | 7 |
| Center of uniformly distributed tape | 0 |

The repository's single shape has eight wide bends and no folds, as reported.

The halfway-along definition also gives a nonintersecting example with four folds and four wide bends. Its rotation sequence is 02601615203563.

This changes the question presented to the owner. The physical location of a twist on a stretch must be specified before equidistance can select or exclude a ring.

### 2.2 “Where the weight sits” is still expressed too deterministically

The corrected table in the handoff is accurate. The following paragraph, lines 346–351, again says the measured sign puts the twists in particular positions.

The table itself gives exceptions and multiple allowed positions.

The accurate conclusion is statistical. Among these 30 rings, the allowed placements depend strongly on the assumed center of weight. The sign does not uniquely identify a placement.

### 2.3 The supposed chance tests need more careful descriptions

curl_each_look.py:269–281 calls its comparison numbers “shuffled.”

It actually adds an independent uniform random amount from 0 to 12 MeV to each observed difference. Reordering the measured differences would leave the score exactly unchanged.

The calculation is a sensitivity test against random perturbations. Its reported frequencies cannot establish a general probability that a mass unit is accidental.

The 2,000-trial runs are still useful evidence against claiming a discovered spacing.

### 2.4 The spin calculation's quoted numerical error omits correlations

spin_line_look.py:180–181 combines three uncertainties as if their estimates were independent. Each estimate comes from the same random positions.

The appropriate check would form the complete coefficient independently in every batch, then calculate its uncertainty across batches.

This does not challenge the algebraic coefficient of \(1/4\). It challenges the reported precision of its numerical verification.

### 2.5 A non-electric repulsion is not yet a measured force

The comparison with a pull of approximately 0.8–1.0 GeV/fm is reasonable as a scale comparison.

The statement in section 7 that this new push must have that strength is conditional on the rest of the assumed mechanics. Its behavior between protons would also depend on its range, coupling and whether the proposed source survives outside a particle.

The published nuclear interaction already has a short-distance repulsive component. See the lattice nuclear-force calculation.

The new force needs a quantitative definition before a measurement can exclude it.

### 2.6 The current-definition pages still disagree

Several older statements remain in the section explicitly labeled current.

| Location | Problem |
|---|---|
| HYPOTHESIS.md:1663 | One curl per loop conflicts with the proton's three quark curls unless those are separately defined objects. |
| HYPOTHESIS.md:1677 | The coil remains defined as writhe, with no mass, despite the later definition of caught light carrying mass. |
| GLOSSARY.md:35 | The newer coil definition is present here, unlike the current particle definitions. |
| docs/design/energy_ledger_brief_2026-12-29.md:101 | The wide-bend rule is still attributed directly to the owner. The original wording was an assistant's question. |
| arrangement_by_makeup_look.py:56–57 | Says the flanking folds are the farthest two. The later calculation gives 27 of 30. |
| shape_numbers_look.py:487–489 | Says all the rings read have under four coils. The final run reaches 34 tight turns. |

There is a further problem with the term “color.” It is used for point parity, the direction of a two-cube box and the sign assigned to a twist. Those assignments need separate names and explicit relationships.

### 2.7 The neutrino mass input is outdated

The original energy look uses 0.8 eV, and the brief acknowledges a newer limit.

The KATRIN measurement using 259 days of data gives an effective electron-antineutrino mass below 0.45 eV at 90% confidence.

Under the same four-equal-nonnegative-cost assumption, that would put the bend contribution below approximately \(2.60\times10^{-7}\) ledger parts.

The physical interpretation remains conditional.

## 3. What I could not verify

I could not independently establish the following.

- The programme page, its version, its quotations or the numbered items discussed in section 4. That page is absent from the repository and the review instructions prohibit fetching it.
- Whether the original conversations contained qualifications omitted during transcription into the notebook.
- Whether expectations were written before individual runs. The kept runs show how the calculations developed. Their common uncommitted source cannot establish the precise ordering of edits.
- Every numerical statement in the older audits, intermediate output files or four drawings. I did not perform a complete visual review of the drawings.
- Every assertion about the remote repository. The local head is 9368d38.
- The original journal derivation of the specific spring-model spin coefficient. I verified the relevant Isgur paper and related published calculations.
- The unrestricted smallest ring with three equally spaced stretches at every possible length.
- Which of the proposed diagrams is a physical particle.
- The owner's intended meaning of “turn acks.” Her earlier messages also contain “turn backs,” which is another plausible reading besides “turns act.”

Consequently, I would not certify that every earlier audit finding has been fully resolved. The corrections I checked include substantial improvements, but several classes of error remain.

## 4. Independent answers to the review questions

### Part A — The lattice

The calculations below are independent. Several expected answers were already visible in the supplied audit.

#### A1–A4. Turns and closing

Exact. All 24 starting steps have the same distribution.

| Turn | Number of choices | Hands | Cosine of relative rotation | Magnitude |
|---|---|---|---|---|
| Tight | 2 | One of each | −5/11 | 117.035692° |
| Wide | 4 | Two of each | 1/5 | 78.463041° |
| Fold | 2 | Neither | 1 | 0° |

The rigid rotations are proper cube symmetries. No nonidentity proper cube symmetry fixes a directed vector of type (2,1,1). A closed direction sequence therefore returns the rigid frame unchanged.

The plain-fold return angle is

\[
\theta=-t\arccos(-5/11)-l\arccos(1/5)
\pmod {2\pi}.
\]

Here \(t\) and \(l\) are signed counts of tight and wide turns.

The all-size proof is sound after correcting the sign.

Write \(s^2=-6\), \(z_A=(-5+4s)/11\) and \(z_B=(1+2s)/5\).

A rational fraction of a full turn requires some positive integer \(q\) such that

\[
z_A^{qt}z_B^{ql}=1.
\]

Conjugate the equation if necessary so that the first exponent is positive. Clear denominators and reduce modulo 11 with \(s=7\). The numerator belonging to \(z_A\) becomes 1. The possible numerators belonging to \(z_B\) become 4 and 9. None vanishes, whereas the denominator side does.

Therefore \(t=0\). The corresponding reduction modulo 5 forces \(l=0\).

The conjugation step should be explicit in the written proof for negative exponents.

This proves the result for thirds, quarters, fifths and every other rational subdivision of a turn. A loop containing tight turns exclusively of one hand cannot close under these assumptions.

#### A5–A14. Independent enumeration

I generated the permitted rotations, joined independently enumerated partial paths using their endpoint and balance conditions, and compared shapes under circular changes of starting position, reversal and cube symmetries.

For the short-loop count I retained the repository's fixed first step and circular-start convention.

| Question | Independent result | Assessment |
|---|---|---|
| A5. One-handed rings closing in space | 17, 86, 684 at four, five, six corners, respective tight-turn caps 18, 18, 12 | Agrees |
| A6. Three corners holding coil | Impossible at every length | Agrees |
| A7. Spiral | Three steps, displacement (4,4,4) up to symmetry | Agrees on pitch, capacity unsupported |
| A8. Zigzag and fold | Alternating two directions in a plane. Fold changes the directed spiral axis by 109.471° | Agrees |
| A9. Short rings containing tight turns | 96,866 through 12 steps, including 18,404 with zigzags | Agrees |
| A10. Four folds, restricted stretches | 4, 8, 16, 20, 28, 32 tight turns through 36 | Agrees within restriction |
| A11. Three folds and two wide bends | 39 restricted shapes through 34 | Agrees within restriction |
| A12. Six folds | 8, 15, 24, 37 distinct restricted shapes at 18, 24, 30, 36 | Agrees |
| A13. Threefold symmetry | 115 shapes under the vertex rule, 113 with coil | Agrees with qualification |
| A14. Point parity and hand | Reflection through a coordinate plane preserves parity and reverses hand. Unit translation reverses parity and preserves hand. | Agrees |

The independent short-ring counts break down as follows.

| Steps | Rings with tight turns | With zigzags |
|---|---|---|
| 8 | 58 | 0 |
| 9 | 96 | 24 |
| 10 | 2,902 | 586 |
| 11 | 3,778 | 706 |
| 12 | 90,032 | 17,088 |
| Total | 96,866 | 18,404 |

The shorter rings also reproduce the two triangles at three steps, four rings at four steps, none at five through seven, and the reported 68 and 838 three-fold rings without tight turns at nine and eleven steps.

#### An independent reason three corners cannot hold coil

All steps in a consecutive run of tight turns have the same coordinate-sign pattern. Every allowed corner changes that pattern to a different member of the same set of four tetrahedral directions.

With three corners, the three runs occupy three distinct directions of that set. Consider the remaining fourth direction.

Every step in the three runs has a nonpositive projection on that direction. Closure requires the projection of every individual step to vanish.

That leaves exactly one permitted step direction for each run. A tight turn would change it. Consequently every run consists of a single step.

This reasoning also excludes zigzags within the three-corner case.

#### The five-corner geometry

| Tight turns | Distinct restricted rings |
|---|---|
| 4 | 1 |
| 10 | 4 |
| 16 | 3 |
| 22 | 10 |
| 28 | 5 |
| 34 | 16 |
| Total | 39 |

I independently reproduced all of the following.

- 28 triangles with two exactly equal shortest sides.
- 11 triangles with three different sides.
- 30 rings with consecutive wide bends in corner order.
- 27 of those 30 with the flanking folds farthest apart.
- 35 rings whose closest two corners are a fold and a wide bend.
- Four whose closest corners are two folds.

The statement that a fold and a wide bend are a single step apart also needs a range. At 16 tight turns, two of the three shapes have no single-step stretch at all.

The arrangement look's Part E checks out.

| Odd-twist position among the 30 rings | Equal weight at twists | Uniform tape weight |
|---|---|---|
| Across from wide bends | 30 | 6 |
| Nearer neighboring fold along tape | 0 | 27 |
| Other neighboring fold | 3 | 11 |

Across all 39 rings, 15 have some placement giving the negative sign under both weight rules. With tape weight, 29 rings allow at least one closest pair to carry the like twists, and 12 allow every tied choice of closest pair.

#### The equally spaced stretches

I reproduced the reported distances of 6.377, 6.377 and 9.006 cube edges in the four-fold construction.

For the nine-fold symmetric ring, the two hands give equilateral triangles of side 5.312 and 6.182.

For six folds through 36 tight turns, I found no equilateral triple under the repository's vertex-average definition. The 24-turn example has the reported equal tape spacing and spatial separations of 13.703, 14.000 and 14.000.

For the threefold symmetric search, I reproduced the 115 geometrical shapes over the stated caps.

There is also a route to a stronger six-corner exclusion in the symmetric family. Balance forces the two stretches in each repeated piece to have equal tight-turn counts of opposite hand. Their directions repeat modulo three. Enumerating those three residue classes gives axial projections proportional to \(4+8k\), \(8+8k\), or \(-8-8k\) for nonnegative \(k\). None vanishes.

That argument applies to the symmetric, constant-hand stretch construction. It does not settle unrestricted rings.

### Part B — Measurements and arithmetic

#### B1. The two charge radii

Exact under the stated model assumptions.

For equal weights, let \(a\) join the two like charges and \(b,c\) join the unlike charges.

\[
R_p^2=\frac{a^2}{3},
\qquad
R_n^2=\frac{b^2+c^2-2a^2}{9}.
\]

The special cases in the handoff are correct.

| Arrangement | Proton squared radius | Neutron squared radius |
|---|---|---|
| Equal sides | \(a^2/3\) | 0 |
| One unlike pair coincident | \(a^2/3\) | \(-a^2/9\) |
| Like pair coincident | 0 | Positive |

The relevant measured inputs are the PDG proton radius and PDG neutron mean-square charge radius.

| Quantity | Independent result |
|---|---|
| Proton radius | 0.8407 ± 0.0006 fm |
| Neutron mean-square charge radius | −0.1155 ± 0.0017 fm² |
| Ratio | −0.16342 ± 0.00242 |
| Like-pair separation | 1.4561 ± 0.0010 fm |
| Unlike-pair root-mean-square separation | 1.2651 ± 0.0033 fm |
| Like quarks' root-mean-square distance from center | 0.8056 fm |
| Odd quark's distance from center | 0.6898 fm |
| Difference of mean squares | 0.17325 ± 0.00255 fm² |

These measurements leave the two unlike separations individually undetermined.

Changing the center of weight changes both charge moments. The negative neutron moment is particularly sensitive because the neutron has zero net charge but can have a nonzero charge dipole relative to a proposed arrangement.

#### B2. Published interpretation of the neutron radius

Published. Isgur's 1998 paper, introduction and concluding section supports the statements that a symmetric constituent-quark model gives zero neutron charge radius, that spin-dependent interactions separate the flavors, and that the leading Foldy contribution cancels in the model studied.

It also explicitly leaves room for contributions from pion-containing states. The 0.27 fm² contribution appears in note 15.

The three-dimensional placement interpretation remains model-dependent. The electromagnetic form factor does not uniquely determine three stationary point-charge positions.

The literature on diquark correlations also supports a more careful statement than assigning a permanent close pair. A published calculation of nucleon and Delta amplitudes uses both scalar and axial-vector correlations in the nucleon and an axial-vector component in the Delta. A 1993 analysis found little need for scalar clustering in the lattice results it examined. The later review reports substantial evidence for diquark correlations.

None of these establishes a particular static triangle in the proposed lattice.

#### B3. Electric force, strong interaction and gravity

Using the 2022 CODATA constants, two charges of \(2/3\) separated by 1 fm repel with force

\[
F=\frac49\frac{\alpha\hbar c}{r^2}
=0.0006400\ \mathrm{GeV/fm}.
\]

A published static string tension is approximately 0.89 GeV/fm.

That is about 1,391 times larger. The handoff's different distances give its reported range of roughly 880–1,800.

Gravity between two proton masses at that separation has an energy-per-distance scale approximately \(10^{38}\) times below the strong-interaction scale. Assigning gravity specifically to two twists requires their masses to be defined.

#### B4. The energy of whatever holds the ring open

Exact, conditional on the assumed energy function.

For

\[
E(R)=TR+\frac{K}{R^p},
\]

minimization gives

\[
TR=pK/R^p.
\]

| Falling energy | Steady-pull share | Opposing share |
|---|---|---|
| \(K/R\) | ½ | ½ |
| \(K/R^2\) | ⅔ | ⅓ |

The original arithmetic is correct.

A particular energy dependence must be established before applying one of those fractions to the proton.

#### B5. Weight and width

| Quantity | Independent result |
|---|---|
| Proton reduced Compton wavelength | 0.210309 fm |
| Proton ordinary Compton wavelength | 1.3214 fm |
| Mass corresponding to 0.8407 fm using \(\hbar\) | 234.717 MeV |
| Same using \(h\) | 1,474.77 MeV |
| Four reduced proton wavelengths | 0.841236 fm |

Using the PDG pion and kaon masses and charge radii:

| Particle | \(Rm/(\hbar c)\) |
|---|---|
| Proton | 3.99745 |
| Charged pion | 0.46611 |
| Charged kaon | 1.40102 |

The proton's proximity to four is genuine. The extension to those other particles fails.

The choice of four needs a derivation independent of the measured proton radius, followed by a prediction on another particle.

#### B6. Gravity acting on matter waves

Exact within the nonrelativistic apparatus approximation.

At fixed energy, increasing the height by \(H\) reduces the neutron momentum by approximately \(mgH/v\). Integrating the corresponding wave-number difference along a path of length \(L\) gives

\[
|\Delta\phi|
=\frac{mgHL}{\hbar v}
=2\pi\lambda g A\left(\frac{m}{h}\right)^2.
\]

For the 1975 row, using wavelength 1.445 Å, enclosed area 10.52 cm² and \(g=9.80\) m/s², I get 59.8094 radians. The published table gives 59.8 theoretically and 54.3 ± 2.0 experimentally.

Abele and Leeb, Table 2 and surrounding discussion support the seven values reproduced in the script.

The table also contains three restricted-angle measurements omitted from the script.

| Theory | Additional measured value |
|---|---|
| 50.97 | 50.18 ± 0.05 |
| 100.57 | 99.02 ± 0.10 |
| 223.80 | 221.85 ± 0.30 |

The review discusses apparatus bending, Earth's rotation and diffraction corrections. The discrepancies are not evidence for a new ticking mechanism.

The interpretation involving the particle's Compton-frequency clock is disputed in print. See Wolf and colleagues and the published opposing argument.

The three equivalent numerical expressions in the script are algebraic rearrangements of the same shift.

#### B7. Particle lifetimes expressed as ticks

Using \(mc^2/h\) and the PDG muon, neutron and proton listings:

| Particle | Lifetime input | Equivalent ticks |
|---|---|---|
| Muon | 2.1969811 μs | \(5.613\times10^{16}\) |
| Free neutron | 878.3 s | \(1.995\times10^{26}\) |
| Bound proton, invisible disappearance limit | \(>9.6\times10^{29}\) years | \(>6.87\times10^{60}\) |

The script's slightly smaller proton bound follows from using a conservative rounded input.

#### B8. One to a box

The proton radius is approximately \(5.20\times10^{19}\) Planck lengths.

The script's packing arithmetic is reasonable under its assumptions.

Published physics: The Pauli exclusion principle concerns identical fermions occupying the same complete quantum state. It does not impose one particle per spatial cube of fixed physical size. Two electrons can occupy the same spatial orbital with different spin states.

There is direct evidence of Pauli blocking in fermionic atoms and of many helium-4 atoms sharing a condensate.

The proposed coil occupancy rule therefore needs its own definition and observational consequence.

#### B9. Spin, neutron radius and the Delta

I reproduced the six numerical readings from the specified spring-model formula.

| Spacing, MeV | Without additional spread, fm² | Subtracting 0.27 fm², fm² |
|---|---|---|
| 576 | −0.0899 | −0.0556 |
| 591 | −0.0876 | −0.0541 |
| 501 | −0.1033 | −0.0639 |
| 431 | −0.1201 | −0.0742 |
| 381 | −0.1360 | −0.0841 |
| 251 | −0.2067 | −0.1277 |

Measured value: −0.1155 ± 0.0017 fm².

None of the twelve central calculations falls inside the quoted measurement interval.

The script also silently returns to zero interaction range for this table after testing a nonzero range of 0.5 in the numerical averages. That distinction should be explicit.

There is an additional published comparison worth including. Buchmann and collaborators, equation 3 give, in a model with two-body currents,

\[
R_n^2=-b^2\frac{M_\Delta-M_N}{M_N}.
\]

Using current central measurements gives a quark-core radius of approximately 0.61 fm.

That model supplies another mechanism linking the same observables. The specific coefficient in the repository's spring model remains a separate derivation requiring verification.

## 5. Faithfulness to the owner's words and the earlier audits

### The 30 December quotations

I compared every quotation in rows 1–16 against the notebook after normalizing whitespace and removing the marked leading omissions.

All matched, including both quotations in row 10.

The important remaining problems concern interpretation.

| Rows | Assessment |
|---|---|
| 1–3 | Faithful. The uncertain readings of “plank” and “turn acks” are marked. |
| 4–5 | The electricity reversal is supported. The vibration-width statement remains a leaning. |
| 6–8 | The individual-coil interpretation is reasonable in its three-up context. Twist placement remains open. |
| 9–10 | The earlier objection does not establish that twist sign and coil hand must agree. |
| 11–15 | Direct decisions are preserved. Universal twist occupancy remains an inference from the question asked. |
| 16 | The qualification that the proton interpretation belongs to the assistant is important and correctly present. |

The four withdrawals are broadly justified, with one important distinction. The owner replaced the proposed mechanism holding a proton open. She did not settle whether vibration contributes any energy to that mechanism.

The handoff mostly preserves that distinction.

### The 28 December decisions

Using the numbering of the earlier handoff:

| Assessment | Decisions |
|---|---|
| Directly supported, including assent to the recorded question | 1, 2, 4, 5, 6, 9, 13 |
| Supported with qualifications or narrower scope | 3, 7, 8, 10, 11, 12, 14, 15, 16, 17 |
| No independent owner wording for the fitted count | Thirteen coils within decision 10 |

The headings “The count of loops is kept,” “One size of coil,” and “Wide bends come from the twist” still present tentative statements too categorically in HYPOTHESIS.md:940–961.

The two CLAUDE.md changes have recorded authorization. Their added mathematical conclusions and physical interpretations should continue to be distinguished from the owner's assent to the edits.

The most recent question about up and down is answered in the notebook but absent from the handoff being reviewed. Its answer should be corrected as discussed in section 1.11.

### Did the earlier audits do their job?

They caught several substantive problems, particularly:

- The overstatement about nine corners.
- The earlier hand rule.
- The dependence of the neutron sign on the center of weight.
- The exact ties among the folds.
- The difference between arithmetic checks and predictions.
- The correction from 1.47 to 1.70 MeV.
- The fitted status of thirteen coils.

The main remaining weaknesses are the physical interpretation of computed objects, the difference between restricted and unrestricted searches, and the accuracy of numerical approximations.

I would not characterize these as limitations of a particular model family from one review. The review method should include an independent implementation and deliberate attempts to change the numerical representation of the physical assumptions.

### Did any close number pass the owner's standard?

No.

| Apparent agreement | Assessment |
|---|---|
| 105.1 against 105.66 MeV | Coil count fitted. |
| 1.47 against 1.293 MeV | Superseded by the corrected 1.70 calculation. |
| 0.841236 against 0.8407 fm | One of several weight fractions explored. Other particles fail. |
| −0.1266 against −0.1155 fm² | Known magnetic-moment contribution with a disputed interpretation. |
| Spin-model values near −0.1155 | Multiple level assignments and spread choices. None inside the measurement interval. |
| Three placements near both charge targets | Sensitive to midpoint approximation and choice of target. |
| Three of 78 near the arrangement target | Two repeat the same triangle. One involves a tied geometry. |
| 0.037° closing miss | Exact proof excludes closure. |
| 6.93 MeV coil spacing | The measured differences fail the proposed universal spacing test. |

For the charge-placement calculation, I also varied each target independently through 80%, 90%, 100%, 110% and 120% of its stated value.

Across the resulting 25 target pairs, the midpoint calculation produced between one and ten joint near-hits. Eighteen of the other 24 target pairs produced at least as many near-hits as the intended targets.

That further weakens any interpretation of the three reported near-hits as a discovery.

## 6. The picture against published physics

These comparisons are published analogues or measurements that could constrain the proposal. They do not establish equivalence with it.

| Proposed element | Published comparison | Additional test worth facing |
|---|---|---|
| Closed ribbon and twist | Călugăreanu's ribbon theorem | Derive the ordinary linking and twist numbers of an actual allowed tape. |
| Fractional charge carried by twist | Helon ribbon model, section 2 | Account for the limits on free fractional charge. |
| Helical coil | Quantized helical QCD string model | Predict a measured particle correlation or excitation spacing. |
| Fold and hand reversal | Goriely and Tabor's helix reversal | Derive the energy and stability of reversal from the proposed tape mechanics. |
| Quark and electron curl assignments | Standard Model lectures, chiral fields | Account for the electron magnetic moment and measured weak-interaction asymmetry. |
| Steady pull | Static three-quark potential | Determine when the force changes or the string breaks. |
| Non-electric repulsion | Short-range nuclear repulsion | Reproduce scattering measurements without adding an unobserved long-range force. |
| One coil per box | Experimental Pauli blocking | Specify the quantum state being excluded and why caught light obeys that restriction. |
| Arrangement by quark type | Diquark correlations review | Predict the proton-to-Delta transition or proton form factors beyond the radius. |

The three-quark field discussion is more balanced than earlier versions. The Takahashi calculation supports a minimal flux-tube length description. Alexandrou, de Forcrand and Jahn found a pairwise description at short distances and behavior approaching a Y-shaped description at larger distances.

These are calculations of static potentials between color sources. They do not directly measure the path of a particle's proposed tape.

## 7. The three most important things the owner should know

1. The two-handed closing rule is mathematically substantial. It holds at every size for the specified transport rule. This is the strongest result I independently verified. It still depends on the choice of permitted steps and transport.
2. The geometry remains more permissive than the particle tables suggest. Zigzags produce additional valid rings, even at sizes already used to test the proton. The owner needs to decide whether a zigzag counts as coil, has a separate energy, or is physically forbidden.
3. The equal-weight point-charge interpretation fails a combined radius and energy test. Once the proton radius is fixed, the available electric contribution is too small. Even arbitrary weighting of the three placements on the 39 existing rings cannot supply the required amount. This gives the programme a concrete missing-energy problem to investigate.

## 8. What I would run next, cheapest first

| Priority | Calculation | What would count against the proposal |
|---|---|---|
| 1 | Combine the charge-radius and electric-energy equations | Already done above. Equal-weight point charges on a fixed triangle fail. |
| 2 | Resolve the neutrino's twist and fold requirements | No allowed four-bend construction can carry the required twist under the stated rule. |
| 3 | Enumerate unrestricted short rings with and without zigzags | Proposed particle families cease to have their reported size-selection properties. |
| 4 | Repeat charge placement with continuous integration | Reported special placements disappear or multiply under improved accuracy. My independent calculation already finds material changes. |
| 5 | Solve for all admissible weights of the versions | No nonnegative weighting can reproduce the three targets simultaneously. |
| 6 | Establish one spin-interaction rule | It must reproduce both the neutron charge moment and the nucleon–Delta mass gap using independently determined parameters. |
| 7 | Predict one additional measured quantity | Choose the quantity and tolerance before fitting any further free parameter. |

I would keep the 7–14 coil pinch census reserved until the owner supplies her prediction.

### What has the energy investigation actually established?

The owner's original question distinguished three possibilities.

| Possibility | Current evidence |
|---|---|
| An unidentified contribution | The combined charge and mass calculation leaves an unexplained contribution under the specified assumptions. Its physical origin remains unknown. |
| An emergent or combinatorial effect | The balance theorem, restricted ring families and dependence on version weights establish real combinatorial effects. Their energy consequences remain unproved. |
| A misdescribed effect | Several have been identified, including the charge-ball radius, midpoint approximation, meaning of mirror pairing and interpretation of cube occupancy. |

The shortest route to a genuine particle prediction is to derive the energy of one explicitly defined ring, including its interaction terms, without using that particle's measured mass to choose its coil count.

## 9. What the outside-review specification should clarify

The specification is unusually useful in its separation of definitions, computation, interpretation and measurements. I would change four things for the next review.

- Supply the outside-review specification before supplying any audit containing answers.
- Define a stretch's middle mathematically.
- Distinguish repeated vertices, step intersections, close approaches and physical pinching.
- State whether rings containing zigzags are included in each enumeration.

For the earlier commits of 27 December, the most important outstanding review is the consistency of the current particle definitions with the revised daughter, neutrino and curl bookkeeping.

Final assessment: The geometric work has produced a valid all-size closing theorem and several reproducible finite calculations. The energy model has also produced useful failures. The most useful new one is the incompatibility between the measured proton radius and the required electric contribution under equal point-charge weighting.

The programme has made progress toward a prediction. It has not yet produced a new independently determined particle mass or radius that meets the owner's stated standard.
