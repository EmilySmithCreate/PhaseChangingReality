# Blind review of the first message alone: the first fresh reviewer's answer, as received

*How this file came to be (ours, 1 January 2027 UTC).* The owner pasted this into the working session on
1 January 2027 with the two words "review 1". It is a fresh reviewer's answer to
`REVIEW_PACKET_2026-12-31_blind_message_1.md`, sent alone: the reviewer had the definitions, her rules and the
eighteen questions, and no answers, counts or code of ours. The reviewer dates it 31 December 2026. **None of
it is the owner's, and none of it has been adopted.** Below the line the text is as pasted. Formulas are in
the reviewer's own typesetting marks. Tables came through as tab-separated lines. A few lines are interface
text from its window (chart labels, a live calculator, source chips such as "pdglive.lbl.gov+1", the names
of three downloads), and the paste ends with the first lines of our own message, cut off. Its three programs
(`lattice_review.cpp`, `lattice_hand_proof.py`, `lattice_coil_search.cpp`) were links in its window and were
not handed over. Which model or service wrote it is not stated in the paste. Our check of its exact claims
is `sandbox/blind_review_1_check_look.py`; our reply is `REVIEW_RESPONSE_2027-01-01_blind_1.md`.

---

Independent review — 31 December 2026
I have treated this packet as a new hypothesis, without assuming anything about the drafting session's calculations or conclusions. In particular, I distinguish the owner's rules from the drafting session's interpretations of them.

I will use the four evidence labels requested:
- Exact: a mathematical result I have independently calculated or proved.
- Published: a result from a source I opened during this review.
- General knowledge, to verify: established background that I have not independently checked against a publication.
- Your interpretation: my assessment of the rules, their implications, or what is missing.
I will also distinguish objections based on measurements, conventions and the structure of existing physical theories. A mathematical inconsistency is identified separately: it means that the specified rules cannot all be implemented as written, rather than that an existing physical theory must be preferred.
A. The geometry
1. The path's own turning
Exact — The tape can close only when its total signed twist is a whole number of turns. This follows from the geometry itself, provided the path has no straight-back turns, for which the transport rule is currently undefined.

This is an all-length result, not a pattern inferred from a search of short loops.
Proof
Every step vector \(v\) satisfies
\[
v\cdot v=2^2+1^2+1^2=6.
\]
For two successive steps \(v,w\), define
\[
d=v\cdot w,\qquad c=v\times w.
\]
A quaternion is a four-number representation of a rotation. The plain-fold rotation is represented by the following quaternion, before normalization:
\[
q=(6+d,c_x,c_y,c_z).
\]
All four entries are integers. This quaternion represents the required least rotation except when \(w=-v\), when all four entries vanish.

Multiplying these quaternions around a closed path gives another integer quaternion. Its corresponding rotation must leave the first step unchanged.

Consequently, for the first step \(v\), the resulting quaternion has the form
\[
Q=(a,bv_x,bv_y,bv_z)
\]
for integers \(a,b\). The resulting angle satisfies
\[
\cos\theta=\frac{a^2-6b^2}{a^2+6b^2}.
\]
This also describes the possible angles algebraically, although it does not establish that every integer pair \(a,b\) is attainable by a spatially closed path.

For the path's turning to be exactly one third or two thirds of a full turn,
\[
\cos\theta=-\frac12.
\]
Substituting gives
\[
2(a^2-6b^2)=-(a^2+6b^2),
\]
and therefore
\[
a^2=2b^2.
\]
There is no nonzero integer solution: the square root of two is irrational.

Thus the geometry cannot provide the missing third or two thirds of a turn.
The three path-turning angles that could be compensated by twists in whole thirds. Only the identity rotation, 0° modulo 360°, is possible.
Exact — Necessary and sufficient closing condition:
\[
\boxed{\theta=0\pmod{2\pi}}
\]
and
\[
\boxed{\sum_i t_i=0\pmod 3}
\]
where \(t_i\) is the signed integer number of thirds of twist on step \(i\).

Twists can be moved from one step to another without changing this closing condition. Each plain fold carries the previous step's rotation axis onto the next one. Therefore all the twists accumulate as rotations about the final common axis.

Their positions can affect the physical shape or any future weight rule, but they cannot affect the tape-closing calculation as currently defined.

Your interpretation: G1 and C1 together have produced a genuinely useful mathematical consequence: integer net charge for closed, non-reversing tape loops. It is not necessary to add integer charge as another independent rule for this class of paths.

This result does not yet cover G2's permission to go straight back.
2. Counts of closed rings
Exact — I independently wrote, compiled and ran a C++17 enumerator using integer arithmetic. It fixes the first step to \((2,1,1)\), visits no lattice point twice except for the final return, and includes the turn from the final step back to the first.

The counts are of ordered step sequences, not shapes identified under rotation or reflection.
Steps	All rings	Can close as tape	Can close using only tight turns, wide bends and folds
3	2	2	2
4	52	52	4
5	730	60	0
6	13,716	2,094	0
7	241,850	9,548	0
8	4,495,968	171,632	112
3
Rings that can close100%
0%25%50%75%100%345678
The main enumeration stopped at eight steps. I also ran a separate, narrower search for rings containing whole tight coils, discussed in question 3.

The exact closure test in my program is quaternion multiplication followed by checking whether all three vector components of the final quaternion are zero. No angle tolerance or floating-point approximation enters that decision.

The complete source code is available here:

Download the independent ring enumerator — C++

Your interpretation: Tape closing is a substantial constraint. A spatially closed ring is not necessarily a closed tape. At eight steps, fewer than four percent of the rings pass that additional test.
3. Hands and whole turns of tight coil
Exact — There must be precisely as many right-handed tight turns as left-handed tight turns in every non-reversing closed tape.

I found an algebraic proof of this constraint in addition to verifying it by enumeration.

This does not necessarily mean there must be as many whole right-handed coils as whole left-handed coils. That distinction matters for the weight calculation.
The proof of handedness balance
Give each of the 24 step directions its own reference frame, obtained by rotating the cube so that \((2,1,1)\) points along that direction.

Express each plain fold relative to the two reference frames. Its quaternion then represents a rotation around the reference step.

For convenience, write \(s=\sqrt{-6}\). These relative rotations can be represented, up to nonzero real factors, by numbers of the form \(a+bs\).

I independently computed all 24 × 24 transitions. Excluding straight back, the possible factors are:
Dot product	Relative rotation factor, up to sign
−5, −4, −2, 2, 3	\(s\)
−3, 6	\(1\)
−1, 4	\(3\pm s\)
1	\(6\pm s\)
5, right-handed	\(3-2s\)
5, left-handed	\(3+2s\)
There are no transitions with dot product zero.

The product of these factors around a path must be real for the tape to close.

Now observe:
\[
(3+2s)(3-2s)=33.
\]
A right-handed tight turn can therefore be paired with a left-handed tight turn, removing both factors without affecting whether the remaining product is real.

Suppose any tight turns remain unpaired. In arithmetic modulo 11, \(s\) can be replaced consistently with either \(4\) or \(-4\), because
\[
4^2\equiv-6\pmod {11}.
\]
For an unpaired tight-turn factor, one substitution gives zero modulo 11 and the other does not.

None of the non-tight factors is zero under either substitution. Thus the entire remaining product is zero under one substitution but not the other.

A real integer cannot have this property. This contradicts tape closing.

Therefore:
\[
\boxed{N_{\rm right}=N_{\rm left}}.
\]
Download the Python program that independently generated the transition factors

Exact — Consequences:
- A closed tape cannot contain just three tight turns of one hand and no other tight turns.
- Every whole right-handed coil requires at least three left-handed tight turns somewhere else in the loop.
- Those compensating turns do not have to be consecutive.
Smallest ring containing a whole tight coil
Exact — Ten steps.

By cube symmetry, a ring containing three consecutive tight turns of one hand can be rotated, reflected and cyclically reordered so that its first four step directions are
\[
(2,1,1),\ (1,2,1),\ (1,1,2),\ (2,1,1).
\]
I ran another exhaustive enumeration with that prefix fixed.
Ring length	Spatially closed	Can close as tape
5–7	0	0
8	1	0
9	244	0
10	10,163	26
11	329,727	74
12	8,869,690	3,126
One ten-step example is:
 2,  1,  1
 1,  2,  1
 1,  1,  2
 2,  1,  1
-2, -1,  1
-2, -1, -1
-1, -2, -1
-1, -1, -2
-2, -1, -1
 2,  1, -1
Its successive dot products, including the closing turn, are
5, 5, 5, -4, 4, 5, 5, 5, -4, 4
It has three tight turns of each hand, two whole coils, and four other turns. It has neither folds nor wide bends.
An important counterexample for the weight rules
This different ten-step ring also closes:
 2,  1,  1
 1,  2,  1
 1,  1,  2
 2,  1,  1
-1, -2, -1
-1, -2, -1
-1, -1, -2
-2, -1, -1
-2, -1, -1
 1,  2,  1
It contains exactly one whole three-turn coil when whole coils are counted as disjoint groups of three consecutive tight turns. The opposite-handed tight turns are interrupted.

Your interpretation: Handedness balance is proved. Balance in the number of whole coils is not. To obtain the second result, the owner would have to require every tight turn to belong to a whole coil. The current rules do not say that.

Download the extended coil search — C++
Where tight turns go in space
Exact: A tight turn preserves the signs of all three coordinates and moves the entry of magnitude two to another coordinate.

For example, the three directions available in the positive octant are
\[
(2,1,1),\ (1,2,1),\ (1,1,2).
\]
Schematic of repeated same-handed tight turns. The direction cycles between three step colors while the path advances along its corner line.
The sum of those three directions is \((4,4,4)\). Thus a whole turn advances along the corner line by a distance \(4\sqrt3\) lattice units.

Changing hand reverses the order in which the three directions are visited, not the direction of advance along that corner line. A path containing nothing but tight turns cannot form a closed spatial loop, regardless of the mix of hands.
4. Crossing
Exact — A ring with no repeated lattice points can nevertheless cross itself.

Two straight segments can intersect between lattice points.

I used exact integer segment-intersection tests in the main enumerator.
Steps	Closing rings	Closing rings with crossings	Percentage
3	2	0	0%
4	52	0	0%
5	60	0	0%
6	2,094	352	16.81%
7	9,548	1,190	12.46%
8	171,632	26,548	15.47%
For instance, this six-step ring closes as tape:
 2,  1,  1
-2, -1,  1
-1, -1, -2
 2,  1,  1
-2, -1,  1
 1,  1, -2
Its third and sixth segments meet at their midpoints:
\[
(-1/2,-1/2,1).
\]
I also enumerated the possible segment intersections independently, using rational fractions and all relative placements of segments whose starting points have the same point color.

For the first step \((2,1,1)\) starting at the origin, the possible interior crossing locations are
\[
\begin{aligned}
&(2/3,1/3,1/3),\\
&(1,1/2,1/2),\\
&(4/3,2/3,2/3).
\end{aligned}
\]
All other cases are translations or cube symmetries of these. They occur at one third, one half or two thirds of a step.

Your interpretation — Convention: A non-self-crossing physical tape requires an additional exclusion rule. The point-visit rule alone does not provide it. A tape of finite width would require still more information about its dimensions and clearance.
5. Straight back
Exact: There is no unique least rotation that takes \(v\) to \(-v\).

Every 180° rotation about an axis perpendicular to \(v\) does it.

Consider two turn-backs. If their rotation axes make an oriented angle \(\alpha\), their composition rotates the tape about its original step by \(2\alpha\), up to the sign convention for measuring that angle.

This gives the following possibilities:
Turn-back axes	Net path rotation	Allowed sum of twists
Same axis	0°	Whole turns
Perpendicular axes	180°	No pair in whole thirds
60° apart	120°	−1/3 modulo one turn
−60° apart	−120°	+1/3 modulo one turn
Arbitrary axes	Arbitrary angle	Only if the angle is a multiple of 120°
The last three possibilities show why the all-length theorem in question 1 cannot be extended automatically to G2's straight-back paths.

For example, the pair \(+2/3,-2/3\) closes if the net path rotation is zero. The pair \(+2/3,-1/3\) closes if the net path rotation is −120°.

Your interpretation — Convention: One natural choice is folding around the tape's transverse direction, like bending a strip back onto itself. Another is rotating about the normal to the strip's face, like turning an arrow around within its plane. These choices can carry the face differently at a reversal.

The rule must specify whether the chosen axis belongs to the lattice, the incoming tape, or a physical bending plane. If it belongs to the incoming tape, twists can influence the choice of axis itself.

No direct measurement of this hypothetical tape chooses between these conventions. The resulting predicted particle properties would have to do that.

Exact: A ring of at least three steps cannot contain a straight-back turn. Such a turn revisits the point occupied immediately before the previous step. A closed run that permits repeated points can contain one.
6. Loops that are their own image through their middle point
Exact: Every path of the form
\[
v_1,\ldots,v_m,-v_1,\ldots,-v_m
\]
can close as tape, provided none of its transitions is a straight back.

Let the product of the first half's rotations, including the transition to \(-v_1\), be \(A\).

It takes \(v_1\) to \(-v_1\). Therefore it is a 180° rotation about a perpendicular axis.

Reversing both arguments of a plain fold leaves its rotation unchanged:
\[
R(-v,-w)=R(v,w).
\]
The second half consequently has the same product \(A\).

The complete product is \(A^2\), which is the identity rotation.

Exact — Twists: The two opposite positions are exchanged by reflection through the loop's center. A signed twist reverses under this reflection. Thus the decorated centerline is invariant when
\[
t_{i+m}=-t_i.
\]
With just two opposite twists, their signed sum is zero and the tape closes.

Your interpretation: This establishes symmetry of the path and its twist assignments, not automatically of the full material ribbon. The actual transverse orientation, the twist profile along a step, and the treatment of the tape's two faces must also be specified to test full ribbon symmetry.

Also, reflection through a point is central inversion. It is not identical to reflection through an arbitrary plane.
7. Third-turn rotations about corner lines
Exact: Let \(p\) be one of the four corner-line vectors, and let \(w\) be obtained by rotating \(v\) through 120° about that line. The dot product is
\[
v\cdot w=\frac{(v\cdot p)^2}{2}-3.
\]
The three step directions sum to
\[
v+w+x=(v\cdot p)p.
\]
For every one of the 24 steps, the four corner lines fall into these categories:
Number of corner lines	Magnitude of \(v\cdot p\)	Successive dot product	Type of turn	Three-step displacement length
1	4	5	Tight	\(4\sqrt3\)
2	2	−1	Wide	\(2\sqrt3\)
1	0	−3	Fold	0
This exhausts all 96 combinations of step and corner line. Either direction of the 120° rotation gives the same table.

Exact: Three folds of this particular kind produce a closed, planar triangle. Three tight turns produce an advancing coil. Three wide bends advance a shorter distance along their corner line.

The same cyclic operation gives three distinct geometric objects. They are not interchangeable.
8. Mirrors and colors
Exact: Reflection through the lattice plane \(x=0\), and reflection through the half-lattice plane \(x=1/2\), give the following:
Property	\(x\mapsto-x\)	\(x\mapsto1-x\)
Black/white point color	Preserved	Exchanged
Step color x, y or z	Preserved	Preserved
Tight-turn hand	Reversed	Reversed
Signed geometric twist	Reversed	Reversed
Dot products and step lengths	Preserved	Preserved
The reversal of hand follows because the cross product changes its handedness under reflection. The reversal of signed twist follows from its definition as an oriented rotation about the tape.

Exact — Every triangle has one step of each step color.

Modulo two, the three possible step types are
\[
x:(0,1,1),\quad
y:(1,0,1),\quad
z:(1,1,0).
\]
Three such vectors can sum to zero modulo two only if one of each type appears.

Moreover, three equal-length vectors summing to zero have pairwise dot products −3. Therefore every triangle consists of three folds.

Your interpretation — Convention: Nothing intrinsic to an isolated triangle identifies which color is supposed to be red, green or blue. Permuting the coordinate axes permutes these labels. An external reference or an additional physical structure would be required to make a particular label meaningful.
B. The particle bookkeeping
Rule-by-rule audit
Your interpretation: These are the statuses of the rules as supplied, not of possible future versions. A rule that holds so far is not necessarily experimentally established.

The numerical measurements and arithmetic supporting the objections follow in questions 9–16.
Geometry
Rule	Original tag	Status	Finding
G1	Owner	Holds so far	Exact closure condition obtained.
G2	Owner	Undefined	Straight-back transport is missing.
G3	Owner	Holds so far	Both hands and untwisted loops exist geometrically.
G4	Owner, leaning / ours	Undefined	Three labels exist, but color neutrality and transformations do not follow.
G5	Owner	Undefined	No placement algorithm or meaning for “where possible.”
G6	Owner, leaning	Undefined	Box occupancy, overlap and tape dimensions are missing.
Charge and mirrors
Rule	Original tag	Status	Finding
C1	Owner	Holds so far	Net twist is well-defined if signed turns are retained. No dynamics yet connects it to electric force.
C2	Owner	Undefined	−1/3 and +2/3 have the same endpoint orientation but different winding and charge.
C3	Agreed	Convention	Twist sign can be defined independently of coil hand and point color.
M1	Owner	Holds so far	Geometric reflection reverses both signs.
M2	Agreed / ours	Undefined	Internal mirror as antiparticle is possible as a labeling rule. Identifying it with physical spatial reflection fails experimentally.
M3	Owner	Undefined	No creation, cancellation, photon-production or energy-conservation calculation.
Weight
Rule	Original tag	Status	Finding
W1	Owner, agreed	Undefined	Local cancellation rule missing. As a complete mass formula, it fails the numerical tests below.
W2	Owner	Undefined	Three folds and three tight turns are distinct objects.
W3	Owner	Fails	\(16(0.4332)=6.9312\), not 6.9315 MeV. Fixed-coil mass predictions also miss measured masses.
W4	Owner / ours	Undefined	Does cancellation remove turns, mass, energy, or only net hand?
W5	Owner	Undefined	No stability calculation or coil-count selection rule.
W6	Agreed	Holds so far	Correctly acknowledged as a fit. The 67 and 134 counts disagree.
W7	Owner	Undefined	The cost of incomplete tight coils and overlapping coil assignments is missing.
W8	Owner, hypothesis	Undefined	No quantum amplitudes or rule identifying which configurations are physically equivalent.
Particles and spin
Rule	Original tag	Status	Finding
P1	Owner	Holds so far	The three-fold triangle closes with charge −1. Its spin and mass are assigned.
P2	Owner	Fails	If complete cancellation means zero neutrino rest mass, oscillation measurements contradict it.
P3	Owner / agreed	Holds so far	Proton and neutron charges are correct. Their mass predictions are not.
P4	Owner	Holds so far	Quark–antiquark assignments pass the charge test. Coil count is fitted.
P5	Owner, leaning	Undefined	Opposite twist positions do not determine spin 1.
P6	Not defined	Undefined	No distinction between several measured particle species.
S1	Owner	Undefined	No definition of physical angular momentum or of half a curl.
S2	Agreed	Undefined	No spin-vector addition or quantum-state rule.
S3	Agreed	Undefined	The proposed color geometry does not derive the spin restriction.
S4	Owner	Fails	Heavier spin-1/2 particles exist. A restricted meaning remains possible.
K1	Owner, leaning	Undefined	Under the literal particle-loop interpretation, measured decays contradict conserved loop count.
F1	Agreed	Undefined	A constant-energy coil does not by itself determine a force law.
9. Contradictions and overloaded words
Exact — The following tensions are already present without consulting particle physics.
Curl is being used for two different objects
W2 contains:
Three folds make one curl.

It also says that a loop with a whole turn of tight coil on each half contains:
Two curls, one for each.

Three folds have dot product −3 and can form a planar triangle. Three same-handed tight turns have dot product 5 and advance along a corner line.

They are not the same geometric object.

It is logically possible to define a curl as a broader class containing both objects, but no rule defines that class.

Your interpretation — Convention: Choosing the word is free. Leaving the object undefined prevents calculating mass or spin.
Cancel can mean at least four things
M3 cancels opposite twists. W1 cancels a curl's residual weight using twist. W4 cancels coils of opposite hand. S2 cancels spin.

These operations have different mathematical consequences. Cancellation of signed twist does not imply cancellation of mass, just as zero total electric charge does not imply zero particle mass.
W3 has a numerical inconsistency
Exact:
\[
16\times0.4332=6.9312\ {\rm MeV}.
\]
The supplied value is 6.9315 MeV.

The difference is 0.0003 MeV, or 300 eV, per coil. At 134 coils it accumulates to 0.0402 MeV.

This could be rounding rather than a substantive disagreement, but a calculation advertised as exact must use one value consistently.
The two proton counts
Exact:
\[
134\times6.9315=928.821\ {\rm MeV},
\]
\[
67\times6.9315=464.4105\ {\rm MeV}.
\]
Sixty-seven pairs would contain 134 coils. Sixty-seven individual coils would not. The packet does not authorize interpreting the second count as pairs.
Zero-cost bends versus costly curls
Your interpretation: W7 makes the individual fold cost zero. W2 can assign a nonzero cost to a configuration of three folds.

That is not necessarily contradictory. A configuration can possess energy not assigned to its individual parts. However, a non-additive configuration-energy rule must then identify exactly which combinations acquire that energy.

The same problem applies to tight turns that overlap between candidate whole coils.
C2 confuses orientation with winding
Exact:
\[
+2/3-(-1/3)=1.
\]
Rotating a tape by +240° gives the same final transverse orientation as rotating it by −120°. But the two rotations differ by a complete turn.

If the tape records only its orientation at the ends of a step, these are indistinguishable. If the tape records its continuous winding along the step, they can be different.

Your interpretation — Convention: Either representation can be defined, but only the second retains enough information for C1 to assign different electric charges.
Other words requiring separation
Word	Meanings currently in use
Curl	Three folds; whole tight coil; object carrying twist; half-curl for photons
Coil	A geometric advancing path; an untwisted curl; unit of mass
Hand	Direction of geometric winding; direction of twist; possibly spin direction
Loop	Any closed run; a non-repeating ring; a particle; possibly a constituent
Color	Point parity; direction of a two-cube box; physical quark color
Versions	Geometric alternatives; quantum superposition
The bookkeeping needs these to become distinct data types, even if the owner ultimately decides that some are physically related.
10. Charge
Exact: Write \(u=+2/3\), \(d=-1/3\), and let an antiquark carry the opposite charge.

All quarks in this restricted inventory have a signed number of thirds congruent to −1 modulo 3. All antiquarks have a number congruent to +1 modulo 3.

For \(N_q\) quarks and \(N_{\bar q}\) antiquarks, the non-reversing tape condition becomes
\[
\boxed{N_q-N_{\bar q}\equiv0\pmod3}.
\]
This condition is often called a triality condition in particle physics: the difference between the numbers of quarks and antiquarks must be divisible by three.
Contents	Possible net charges, in units of \(e\)	Passes twist-closing condition?
One quark	−1/3, +2/3	No
Two quarks	−2/3, +1/3, +4/3	No
Three quarks	−1, 0, +1, +2	Yes
Quark and antiquark	−1, 0, +1	Yes
Four quarks	−4/3, −1/3, +2/3, +5/3, +8/3	No
Two quarks, two antiquarks	−2, −1, 0, +1, +2	Yes
Four quarks, one antiquark	−2, −1, 0, +1, +2, +3	Yes
These are allowable net charges, not a claim that every listed arrangement has a geometrically realized and stable particle.

Exact — Proton and neutron:
\[
Q_p=\frac23+\frac23-\frac13=+1,
\]
\[
Q_n=\frac23-\frac13-\frac13=0.
\]
Comparison with experiment
General knowledge, to verify: Observed ordinary mesons have quark–antiquark compositions, ordinary baryons have three valence quarks, and tetraquark and pentaquark candidates or states have also been observed. No confirmed freely propagating isolated quark with fractional electric charge is known.

The tape arithmetic is consistent with those facts at the level of the listed quark contents.

Your interpretation — Theory's structure: This resembles the triality restriction from the standard theory of quark color. It does not yet reproduce that theory.

In particular, it does not demonstrate that the color of a permissible loop is neutral, nor explain the force that prevents individual quarks escaping. It also does not predict which allowed combinations form measurable particles.

What was put in by hand:
- Quark charges and opposite antiquark charges.
- The identification of twist with electric charge.
- The requirement that particles be closed tapes.
- The three quark composition of the proton and neutron.
- The assumption that a quark cannot acquire extra twists that neutralize its fractional charge without changing its identity.
Your interpretation: Integer charge is a derived restriction of the non-reversing geometry. Its agreement with the observed charge inventory is one of the stronger results in this packet. But a permitted turn-back convention could weaken or eliminate it.
11. One mirror: matter, antimatter and experiment
This is an important distinction. There are three operations that need separate names.

General knowledge, to verify:
- P, parity: reverse the spatial coordinates. A mirror reflection is equivalent to parity followed by an appropriate rotation.
- C, charge conjugation: exchange particles and antiparticles.
- CP: apply both operations.
The proposed tape reverses charge whenever it is reflected. It therefore identifies its internal geometric reflection with something different from ordinary physical parity.
Measurements the rule must face
Published: I opened the 2026 Particle Data Group tables on CP violation, proton and antiproton properties, and charged-pion properties. I also opened CERN's account of the LHCb baryon CP-violation measurement.
Measurement	Observed value	Meaning for the hypothesis
Proton–antiproton relative mass difference	Below \(7\times10^{-10}\)	Equal mirror masses are consistent
Antiproton/proton charge-to-mass magnitude ratio	1.000000000003 ± 0.000000000016	Opposite charges with equal mass are consistent
Relative proton–antiproton magnetic moment sum	\((2\pm4)\times10^{-9}\)	Opposite magnetic moments are consistent, but not yet derived
Charged-pion relative mass difference	\((2\pm5)\times10^{-4}\)	Consistent with equal masses
Charged-pion relative lifetime difference	\((6\pm7)\times10^{-4}\)	Consistent with equal lifetimes
pdglive.lbl.gov+1
Those measurements do not stop the mirror construction.

Other measurements are more difficult for it:
Measurement	Observed asymmetry
Neutral-kaon semileptonic decay charge asymmetry	0.332 ± 0.006%
Direct CP violation in neutral kaons, \(\mathrm{Re}(\epsilon'/\epsilon)\)	\((1.68\pm0.20)\times10^{-3}\)
Charm-meson CP asymmetry difference	−0.154 ± 0.029%
Neutral B-meson decay to charged kaon and pion	−8.31 ± 0.31%
Charged B-meson decay to neutral rho and charged kaon	+16.0 ± 2.1%
Beauty-baryon CP asymmetry	+2.45 ± 0.46 ± 0.10%
pdglive.lbl.gov+1
These asymmetries compare rates of physical processes. They are not simply differences in the appearance of particles.

Exact — Measurement objection: If the proposed mirror operation requires identical probabilities for every mirrored decay, its prediction for every one of these asymmetries is zero.

For the B-meson asymmetry alone:
\[
\frac{8.31}{0.31}\approx26.8.
\]
Zero is approximately 26.8 standard deviations away from that measurement.

However, M2 defines an image relationship. It does not explicitly define a symmetry of the laws governing the images. Therefore CP-violation measurements refute mirror-symmetric dynamics, but do not by themselves refute an internal mirror representation of antiparticles.
The more direct problem: a spatial mirror need not change charge
General knowledge, to verify: The Qweak experiment's published abstract, which I retrieved but could not fully reopen, reports a parity-violating asymmetry in polarized electron–proton scattering of
\[
A=-226.5\pm9.3
\]
parts per billion. Nature


The experiment compares opposite electron helicities. Helicity is the direction of spin relative to the direction of motion. Reversing helicity does not turn an electron into a positron.

Your interpretation — Measurement objection: If M2 literally identifies an ordinary spatial reflection of a charged particle with exchanging it for its antiparticle, that reading fails. The distinction between spatial reflection and exchanging electric charge is experimentally meaningful.

If M2 refers only to an internal geometric representation, it remains possible, but the relationship between internal and external space is missing.
Which neutral particles are their own antiparticles?
General knowledge, to verify:
Particle	Physical status	Result from this hypothesis
Photon	Its own antiparticle	Undefined geometry
Neutral pion	Its own antiparticle	Possible through opposite twists and geometric symmetry
Neutral rho	Its own antiparticle	Possible by the same construction
Neutron	Distinct antineutron	Zero charge alone cannot distinguish them
Neutral kaon	Distinct flavor antiparticle	Strange-quark geometry missing
Neutrino	Whether fundamentally identical to its antiparticle remains unresolved	Could be either, depending on geometry
The 2026 PDG neutron table separately lists neutron and antineutron mass measurements. The neutral pion table lists its two-photon decay. pdglive.lbl.gov+1


Your interpretation: A loop is not automatically its own antiparticle merely because its twists sum to zero. The complete configuration must coincide with its mirror under an allowed equivalence.

For the neutron, its inventory of twists,
\[
(+2/3,-1/3,-1/3),
\]
is different from the antineutron inventory,
\[
(-2/3,+1/3,+1/3).
\]
Thus the bookkeeping can distinguish these particles if individual twist assignments are preserved.

For the neutrino, the two twists \(+2/3,-2/3\) could be arranged in the centrally symmetric construction of question 6. But P2 does not require that arrangement.

No unique conclusion about neutrino–antineutrino identity follows.
12. What is one curl?
Your interpretation: There are several candidate readings of W2. None presently gives a single complete implementation satisfying all the specified particle layouts.
Candidate definition	Electron	Proton	Pion	Problem
Three consecutive folds	Gives the specified triangle one curl	Three possible assignments, not constructed	Does not identify tight coils as curls	Conflicts with the later use of curl
Three consecutive tight turns of one hand	Triangle contains zero	Three twisted curls possible if other tight turns compensate	Two possible	Conflicts with the electron triangle
Any three 120° direction rotations about a corner line	Includes the triangle	Can include tight coils	Can include tight coils	Also includes wide-bend triples
One full winding around a chosen axis	Depends on definition of winding	Potentially possible	Potentially possible	Axis and boundaries must be specified
A region assigned one group of twists	One group by definition	Three groups by definition	Two groups by definition	Restates particle bookkeeping rather than deriving it
The third candidate follows directly from the geometry in question 7. Three folds and three tight turns are both cycles of step directions under the same cube rotation. But they have different bending angles and displacements.

If this is the intended common feature, the status of the intermediate wide-bend cycle must be decided as well.

There is also a boundary problem. A run of four consecutive same-handed tight turns contains two overlapping sequences of three. Does it contain one coil or two? A run of six contains four overlapping sequences or two disjoint groups.

Exact: Counting all overlapping triples and partitioning a run into disjoint triples are different algorithms.

Your interpretation — Convention: There is no reason to reject either solely as a definition. But until one is chosen, the calculated weight is not unique.
13. Weight
I tested the conditional assumption requested: every curl and every coil is one whole turn of tight coil.

This is not an endorsement of that definition. It is a test of its consequences.
Allowed coil counts
Exact: Let \(K\) be the number of twisted curls and \(N\) the number of additional untwisted coils.

There are two readings.

Reading A — Every tight turn must be allocated to a whole coil or curl.

Question 3 proved that the numbers of right- and left-handed tight turns are equal. With three turns per curl or coil:
\[
K+N=2j
\]
for some integer \(j\).

Therefore:
Particle	Twisted curls \(K\)	Permitted parity of additional coils \(N\)
Charged pion	2	Even
Neutral pion	2	Even
Proton	3	Odd
Neutron	3	Odd
These are necessary parity restrictions. They do not establish geometrical realizability or stability for every count of that parity.

Reading B — Incomplete tight-coil turns are permitted and need not belong to a curl.

The ten-step counterexample in question 3 proves that whole-coil parity need not hold under this reading.

The balance condition still applies to individual tight turns, but it no longer forces \(K+N\) to be even.

The owner must decide between these readings. The packet explicitly leaves incomplete-turn weight open, so Reading A cannot silently be imposed.
The mass formula
Exact: I used the stated ladder of W1:
\[
m_u=4(0.4332)=1.7328\ {\rm MeV},
\]
\[
m_d=9(0.4332)=3.8988\ {\rm MeV}.
\]
I used W3's stated coil value of 6.9315 MeV for the following calculation, despite its small disagreement with W1.

For the constituent curls:
Contents	Parts	Mass before additional coils
Charged pion, \(u\bar d\)	13	5.6316 MeV
Neutral pion, \(u\bar u\)	8	3.4656 MeV
Neutral pion, \(d\bar d\)	18	7.7976 MeV
Proton, \(uud\)	17	7.3644 MeV
Neutron, \(udd\)	22	9.5304 MeV
The two neutral-pion components are tested separately because the packet provides no mathematical rule for combining them into one quantum state or assigning that state's mass.
Measured masses
Published: I opened the relevant 2026 PDG particle listings and read their mass entries.
Particle	Mass in MeV
Charged pion	139.57039 ± 0.00017
Neutral pion	134.9768 ± 0.0005
Proton	938.27208943 ± 0.00000029
Neutron	939.5654219 ± 0.0000005
pdglive.lbl.gov+3
Reading A: whole coils with the parity constraint
Exact — Measurement objection: I calculated the nearest integer coil counts of the permitted parity using
\[
M=M_{\rm twisted}+6.9315N.
\]
Particle	Nearest additional coil count	Calculated mass (MeV)	Error (MeV)
Charged pion	20	144.2616	+4.6912
Neutral pion, \(u\bar u\)	18	128.2326	−6.7442
Neutral pion, \(d\bar d\)	18	132.5646	−2.4122
Proton	135	943.1169	+4.8448
Neutron	135	945.2829	+5.7175
Reading B: allowing unmatched groups of tight turns
Exact — Measurement objection: Removing the whole-coil parity constraint gives these closest numerical possibilities.
Particle	Nearest additional coil count	Calculated mass (MeV)	Error (MeV)
Charged pion	19	137.3301	−2.2403
Neutral pion, \(u\bar u\)	19	135.1641	+0.1873
Neutral pion, \(d\bar d\)	18	132.5646	−2.4122
Proton	134	936.1854	−2.0867
Neutron	134	938.3514	−1.2140
Even without the parity restriction, none matches the corresponding measured mass.
Test the stated mass formula
Change the particle, parity condition or coil count. The two energy units remain fixed.Particleneutron[x] Require all tight turns to belong to whole coils
Additional coils135
Reset
Calculated mass945.2829
MeV
Measured mass939.5654
MeV
Calculation\[
22(0.4332)+135(6.9315)
\]
Difference
+5.7175 MeV
The calculated errors are not simply a consequence of using too few coils or choosing the wrong nearest integer.

The neutron, for instance, is electrically neutral. Its residual discrepancy cannot be removed by a cost based solely on net electric charge.

The packet excludes the separate charge-cost formula from review and does not supply its application to composite particles. The charged-particle values above therefore test the stated curl-and-coil contribution, not an unknown complete formula containing additional charge costs.
A cleaner measurement: neutron minus proton mass
Published: The PDG reports
\[
m_n-m_p=1.2933325\pm0.0000004\ {\rm MeV}.
\]
pdglive.lbl.gov
Exact: The stated curl ladder gives, for the same number of untwisted coils,
\[
m_n-m_p=(22-17)(0.4332)
=2.1660\ {\rm MeV}.
\]
The discrepancy is
\[
2.1660-1.2933325
=0.8726675\ {\rm MeV}.
\]
Allowing different integer coil counts gives
\[
m_n-m_p=2.1660+6.9315(N_n-N_p).
\]
No integer value of \(N_n-N_p\) produces the measured difference. With the strict parity constraint, the difference in coil counts must additionally be even.

This rejects the additive mass formula without further energy contributions.
The other cancellation reading
If W1 allows only twist against the curl's hand to cancel mass, there are still two missing definitions:
- Does twist in the same direction increase the residual curl or simply leave it unchanged?
- Are the signs of the local curl constrained by the particle layout?
Exact: If same-directed twist adds, an up-quark curl could weigh either \((4-2)^2=4\) parts or \((4+2)^2=36\) parts. A down-quark curl could weigh 9 or 25 parts.

These are different mass ladders.

Under this reading the stated W1 ladder requires each twisted curl to be oriented in the particular hand that permits cancellation. That condition must be imposed before counting geometrical configurations.

For the neutrino, putting \(+2/3\) and \(-2/3\) on the same curl illustrates the problem. Their net signed twist is zero. A rule that subtracts signed twist leaves all 16 parts. A rule that subtracts their absolute magnitudes leaves zero.
What was fitted, rather than predicted?
Your interpretation: The following quantities entered the calculation as inputs:
1. Four thirds as the cancellation capacity of a curl.
2. The square-law weight formula.
3. The charges assigned to each quark.
4. The number of twisted curls assigned to each particle.
5. The 0.4332 MeV conversion factor derived from the electron.
6. The 6.9315 MeV coil value.
7. The measured target mass used to select each additional coil count.
8. The assumption of additive mass and the omission of unspecified energy terms.
The coil counts near the measured masses are outputs of fitting, not independently predicted counts.

The conditional mass formula does not reproduce even the fitted masses exactly.
Neutrino mass
General knowledge, to verify: Neutrino-oscillation measurements establish that the different neutrino mass states do not all have zero mass. The solar mass-squared difference is approximately \(7.5\times10^{-5}\ {\rm eV}^2\), and the atmospheric difference is approximately \(2.5\times10^{-3}\ {\rm eV}^2\).

I retrieved the JUNO 2026 research abstract, which reports a solar difference of \((7.50\pm0.12)\times10^{-5}\ {\rm eV}^2\), although I did not open its full text. Nature


Exact — Measurement objection: If every neutrino has zero mass, the predicted difference is
\[
0^2-0^2=0.
\]
The quoted solar measurement alone differs from zero by approximately 62.5 standard deviations.

A massless individual neutrino state is still possible. But P2 and W1 cannot explain all the neutrino masses by assigning them all zero residual weight.
14. Spin 1 against spin 0
A vector meson is a meson of spin 1. A pseudoscalar meson is a meson of spin 0 and negative parity. Comparing corresponding particles with the same constituent flavors tests the energy difference associated with their different spin arrangements.

Published: I opened the 2026 PDG entries for the rho, pion, charged kaon, K-star, charged D, charged B and Delta baryon.

For the broad resonances, I selected representative resonance masses rather than pole masses. These are not precisely interchangeable definitions of mass.

General knowledge, to verify: I could not independently retrieve the D-star and B-star mass entries in this session. I use approximate familiar values for these two entries and mark them with an asterisk.

Exact: The differences and equivalent coil counts are:
Particle pair	Higher mass (MeV)	Lower mass (MeV)	Difference (MeV)	Difference / 6.9315
Charged rho – pion	775.11	139.57039	635.54	91.69
Charged K-star – K	891.88	493.677	398.20	57.45
Charged D-star – D	2010.26*	1869.55	140.71	20.30
B-star – charged B	5324.7*	5279.41	45.29	6.53
Delta – proton	≈1232	938.27209	293.73	42.38
pdglive.lbl.gov+6
0 MeV200 MeV400 MeV600 MeV800 MeVρ − πK* − KD* − DB* − BΔ − p
The first four comparisons show a decreasing mass difference as the heavier constituent quark changes from a light flavor to strange, charm and bottom.Your interpretation — Measurement: P5's expectation of additional coils for the rho is qualitatively consistent with its greater mass. It gives no reason for approximately 92 additional coils for a rho, compared with approximately 6.5 for the B-star.

The measured differences are also not generally exact integer multiples of the proposed coil energy.
The nearest established formula
General knowledge, to verify: The constituent-quark model uses a hyperfine interaction. This is a spin-dependent energy correction. In simplified form:
\[
M_{\rm meson}=m_1+m_2+
\frac{A}{m_1m_2}\mathbf S_1\cdot\mathbf S_2.
\]
Here \(m_i\) are effective constituent masses, not the directly quoted fundamental quark mass parameters.

For two spin-1/2 constituents, the spin product has values \(+1/4\) for combined spin 1 and \(-3/4\) for combined spin 0.

Exact: Subtracting gives
\[
M_{1}-M_{0}=\frac{A}{m_1m_2}.
\]
It predicts a decreasing splitting when one constituent becomes heavier.

For baryons, the analogous spin-energy term sums over the three constituent pairs. This can account qualitatively for the Delta–proton difference.

The relevant classic publication is De Rújula, Georgi and Glashow, Hadron Masses in a Gauge Theory (1975). I retrieved its abstract, but full reopening failed, so I do not claim to have checked its complete derivation in this session. APS Journals


A simpler approximate empirical relationship for the four meson pairs is that their squared-mass differences are of comparable magnitude:
\[
M_V^2-M_P^2\approx \text{constant}.
\]
Exact: From the table they are approximately 0.581, 0.552, 0.546 and 0.480 GeV² respectively.

That uses fewer fitted numbers but is not an exact universal formula. Nor does it alone explain the Delta.

I cannot establish which published model reproduces all five splittings with the absolute fewest independent inputs without a more extensive comparison of models and their fitting procedures.
Can P5 distinguish the rho from the neutral pion?
Exact: The central-symmetry construction in question 6 allows a neutral loop with equal and opposite twists halfway around from one another.

Both a proposed spin-0 neutral pion and a proposed spin-1 neutral rho can satisfy that geometry.

Your interpretation: P5 does not derive spin from opposite placement of twists. It assigns spin to a configuration that could also be used for the neutral pion.

A separate rule would have to distinguish how the two half-spin contributions combine.
15. Color and spin
Exact: The geometry supplies three distinguishable step directions by identifying which coordinate has magnitude two.

It also supplies one occurrence of each color in a triangle and in a three-step tight-coil cycle.

It does not follow that three arbitrary twist-bearing steps on a longer loop must have distinct colors.

For example, on the four-step closing ring
\[
v,w,-v,-w,
\]
the first and third steps have the same color. Nothing in the tape-closing condition prevents twists being placed on them.
Required color property	Given by the geometry?
Three possible labels	Yes
One of each color in a triangle	Yes
One of each color in a three-step tight-coil cycle	Yes
One of each color among three arbitrary quarks	No
A corresponding anticolor for every color	No
A neutral color combination for a quark and antiquark	Not defined
A change of sign when any two constituents are exchanged	No
S3's rule about spin cancellation	No
The antisymmetry issue
General knowledge, to verify — Theory's structure: In the standard model, a color-neutral three-quark state's color component is antisymmetric. This means exchanging two constituents' color entries reverses the mathematical sign of the color-state amplitude.

The colorless state has the schematic form
\[
\begin{aligned}
|C\rangle=\frac1{\sqrt6}(&|rgb\rangle+|gbr\rangle
+|brg\rangle\\
&-|rbg\rangle-|grb\rangle-|bgr\rangle).
\end{aligned}
\]
This is not merely a collection with one red, one green and one blue object. The plus and minus signs are essential parts of the quantum state.

The tape has coordinate labels but no state amplitudes with those signs.

Your interpretation: A replacement theory need not use this mathematical expression. It does, however, need to reproduce the observed allowed particle states and their spin properties.

Merely demonstrating that the lattice has three directions does not establish that it has physical quark color.
S3 and S4
General knowledge, to verify: Identical-quark spin restrictions arise in the standard theory from the combined behavior of color, spatial, flavor and spin states under constituent exchange.

S3 resembles one consequence of that structure in particular low-energy baryons, but the current tape geometry does not imply it.

Published: The PDG gives both the proton and neutron spin 1/2, with the neutron being heavier by 1.2933325 MeV. pdglive.lbl.gov+1


If S4 literally means greater mass requires spin 3/2, it already fails this comparison. If “heavy” instead means a specific spin-excited partner with the same flavor composition, it is a restricted rule requiring that definition.

The existence of much heavier spin-1/2 baryons also prevents extending it to a universal mass–spin relationship.
16. Nearest published models and mathematics
There is published work remarkably close to several individual pieces of this picture. It is important to separate mathematical tools that are already established from speculative particle models.
A strip carried around a closed path
General knowledge, to verify: The established terms are parallel transport, holonomy and rotation-minimizing frames (also called Bishop frames).

Holonomy is the change in orientation accumulated when an object is transported around a closed path.

On a sphere, the Gauss–Bonnet theorem relates this accumulated rotation to the enclosed spherical area.

In this lattice picture, each normalized step direction is a point on the unit sphere. Each plain fold follows the shortest spherical arc between two such directions.
Spherical holonomy

The path of the step directions on the sphere determines the accumulated tape rotation, even though the actual lattice path lies in three-dimensional space.
The relevant computational paper is Wang, Jüttler, Zheng and Liu, Computation of Rotation Minimizing Frames, ACM Transactions on Graphics (2008), DOI 10.1145/1330511.1330513. I retrieved its abstract and bibliographic record. Microsoft


Your interpretation: This is the closest established mathematical framework for Part 1. It is useful independently of whether the proposed particles work. The lattice-specific restrictions on thirds and tight-turn handedness are additional results proved in this review.
Fractional charge represented by twisted ribbons
Published: Sundance O. Bilson-Thompson, A Topological Model of Composite Preons (2005).

I opened the original paper, including its introduction and discussion of the Harari–Shupe model. arXiv


I also opened Topological Preons from Algebraic Spinors, European Physical Journal C 81, 506 (2021), particularly its section describing the ribbon model. Springer Nature Link


These models associate ribbon twists with electric charges and use arrangements of three ribbons to represent particle properties, including quark color.

The original paper explicitly discusses difficulties encountered by earlier preon models, including the absence of satisfactory dynamics and explaining very light composite particles.

Your interpretation: This is the nearest published particle model I found to the owner's twist-and-charge idea.

It does not establish the owner's particular lattice or mass formula. Its ribbon arrangements and twist units differ, and it is not an experimentally established replacement for the standard model.
Antiparticles as mirror images
Published: Bilson-Thompson's ribbon construction provides a relevant precedent for associating opposite charges and particle–antiparticle relationships with changes in ribbon topology. arXiv


General knowledge, to verify: The separate mathematical treatment of spatial reflection, charge conjugation and their combination in particle physics provides the appropriate framework for testing M2.

Your interpretation: The internal mirror relationship is a potentially useful representation. Its interpretation as the only physical mirror operation is the part that encounters experimental difficulties.
Particles represented by lattice paths
Published: I opened Lam, Special Relativity at the Quantum Scale (2014), specifically the Methods section discussing Feynman's checkerboard model. PubMed Central (PMC)


The checkerboard model represents particle propagation using weighted paths in discretized space and time.

General knowledge, to verify: Other relevant established approaches are Wilson's lattice gauge theory and the worldline formulation of quantum field theory.

The distinction is that these approaches specify mathematical weights or amplitudes for paths and derive physical quantities from them. They are not simply inventories of geometrical pieces whose masses are added together.

Your interpretation: The closest useful comparison for F1 is the approximately linear confinement potential in quantum chromodynamics, the standard theory of quark interactions.

A constant cost for each increment in separation would give a constant force if the number of added coils grows proportionally to separation:
\[
E(r)=E_0+\sigma r,
\qquad
|F|=\frac{dE}{dr}=\sigma.
\]
But F1 has not defined the relationship between coil count and distance. Consequently it has not yet calculated the force.

The established confinement picture also involves short-distance behavior and the breaking of the confining connection through particle creation. A permanently constant force at all distances would be an additional claim.
Versions and quantum superposition
General knowledge, to verify: The nearest established mathematics is Feynman's sum over histories, also called the path integral, and quantum superposition in a vector space of states.

A superposition is not merely a collection of alternative configurations. It assigns a complex amplitude to each alternative:
\[
|\psi\rangle=\sum_i a_i|i\rangle.
\]
Those amplitudes determine the probabilities and interference effects.

Your interpretation: W8 gives a possible inventory of states. It does not yet define their amplitudes, their evolution or which physical quantities remain identical across the versions.

Two configurations having the same net twist and coil count does not establish that they are the same particle.

I searched specifically for ribbon preon models, topological charge, rotation-minimizing frames, spherical holonomy, lattice paths and constituent-quark mass models. This was a targeted literature review, not an exhaustive novelty search.
Additional experimental tests of the rule table
K1: Is loop count conserved?
Published: The 2026 PDG neutral-pion table reports the decay
\[
\pi^0\rightarrow\gamma+\gamma
\]
with a branching fraction of \(98.823\pm0.034\%\). The branching fraction is the proportion of decays proceeding through that channel. pdglive.lbl.gov


Exact — Measurement objection: If every particle is one loop, and photons are also loops, this observed process changes the loop count from one to two.
\[
\Delta N_{\rm loops}=2-1=1.
\]
That contradicts literal conservation of particle-loop count.

Your interpretation: K1 could refer to a different quantity, or photons might not count as loops. But neither exception is defined. The conservation claim therefore fails under its literal reading and remains undefined under alternatives.
M3 and S1: Photons
Your interpretation: There is a further issue between the statement that opposite twists cancel and their curl leaves as photons, and the statement that spin requires twist to be present.

If cancellation removes all twists from the emitted objects, S1 would apparently forbid their spin. Yet S1 assigns photons spin 1.

It is also unclear how a half-curl fits the W1 mass ladder. The rules provide no photon energy, propagation speed, polarization or mass calculation.

General knowledge, to verify — Measurement: Photons possess two observed helicity states and are consistent with zero rest mass. Their energy can vary continuously with frequency.

A fixed weight for each emitted half-curl does not by itself reproduce these properties.
The three most important findings
1
The geometry produces real constraints.

Integer net twist and equal numbers of right- and left-handed tight turns are exact results for non-reversing closed tapes. They hold at every length, not merely in the millions of rings examined.
2
The current weight formula does not reproduce the measurements.

The neutron and proton mass tests already expose this. Selecting more coils, or removing the whole-coil parity restriction, does not make the stated additive formula exact.
3
A curl is not yet a defined computational object.

Until the definition of a curl, the treatment of incomplete coils, and the cancellation operation are fixed, the same lattice path can receive different particle masses and spin assignments.
Your interpretation: The geometry merits separate study. The particle model has not yet reached the standard of numerical predictive success specified in the review request.
17. What to do next
The cheapest exact calculation capable of rejecting a rule
Your interpretation: Do not enumerate larger proton-shaped rings yet.

First, run the neutron mass test.

The neutron is preferable because it has zero net electric charge. Subject to the stated additive mass ladder, its possible masses are
\[
M_n=22(0.4332)+N(6.9315).
\]
Exact: Solving for the coil count using the measured neutron mass gives
\[
N=
\frac{939.5654219-9.5304}{6.9315}
\approx134.1751.
\]
It is not an integer.

This rejects the stated formula as a complete neutron mass formula if all additional energy comes in whole-coil units. It takes no geometrical enumeration.

Even a hypothetical charge-energy contribution to the proton cannot remove this neutral-neutron discrepancy if that contribution depends only on net charge.
The shortest path to an independent prediction
Your interpretation: Specify a deterministic function mapping a valid decorated ring to its physical properties.

For a software engineer, the minimal interface might look like this:
def classify_ring(steps, twists):
    # Definitions must be fixed before implementation.
    curls = identify_curls(steps)
    coils = identify_untwisted_coils(steps, twists)
    remaining_turns = identify_remaining_turns(steps)

    return {
        "charge": net_twist(twists),
        "mass": calculate_mass(curls, coils,
                               remaining_turns, twists),
        "spin": calculate_spin(curls, twists),
    }
This is proposed pseudocode, not a program implementing the missing physical rules.

The functions must not receive a particle's measured mass or use it indirectly to select the desired count.

The first decisions required are:
- What exactly constitutes a curl, including its boundaries?
- Are incomplete tight turns permitted, and what do they weigh?
- Does cancellation depend on signed or absolute twist?
- Are opposite-handed coils still present and massive after their hands cancel?
- What selects a stable particle from all the permitted rings?
The last question is indispensable. Enumeration can find possibilities. It does not explain why nature selects a particular possibility.
Small changes that would remove individual failures
Your interpretation — Proposed changes, not existing rules:
Failure	Possible change	Test
Undefined straight-back rotation	Require a fixed transport convention for reversals, or exclude reversals from particles	Repeat the integer-charge proof for the resulting path class
M2 identifies all reflection with antiparticles	Distinguish internal ribbon reflection from physical spatial reflection	Derive charge and helicity behavior under both operations
K1 contradicts one-to-two decay	Abandon literal particle-loop-count conservation	Represent pion decay while conserving charge and energy
W1 makes all neutrinos massless	Allow a nonzero residual energy not determined solely by net twist	Predict the two independent measured neutrino mass-squared differences
Ambiguous coil parity	Explicitly define which tight turns belong to whole coils	Check the ten-step odd-coil counterexample
I would not recommend merely adjusting the MeV conversion factor until the neutron fits. That exchanges one fitted number for another.

A successful revision must fix its inputs using one set of data and then reproduce another measured quantity without using that quantity in the fit.
18. What was unclear or seemed to steer the review?
Your interpretation: The packet is unusually explicit about which rules are the owner's and which are interpretations from the drafting session. That distinction is useful. Nevertheless, several parts risk steering the calculation.

First, the word “whole” suggests something stronger than the geometry provides. Three same-handed tight turns return the step direction to its initial direction. They do not return the tape's transverse direction automatically. Those are different rotations.

Second, question 13 can encourage an unjustified parity conclusion. Equal numbers of right- and left-handed tight turns do not imply equal numbers of whole coils unless all tight turns are partitioned into coils. The ten-step counterexample is important precisely because the packet leaves that partition open.

Third, M2 encourages conflating an internal mirror representation with physical parity and with CP symmetry. A geometric representation of an antiparticle does not automatically impose equal decay rates. Those must be tested separately.

Fourth, “only a measurement can stop a rule” is too restrictive for mathematical definitions. A self-contradictory definition or impossible geometry can be rejected without an experiment. Measurements decide whether a consistent mathematical structure describes nature.

Fifth, W6 acknowledges fitting but W5 risks making the fit unfalsifiable. If the number of coils can always be explained afterward by an undefined requirement of stability, there is no independent way to test that explanation.

Sixth, excluding the charge-cost formula limits the mass review. I can test the explicitly given curl-and-coil contribution, and I can test neutral particles under specified assumptions. I cannot establish the full charged-particle mass prediction when another energy term exists but its rule is not supplied.
Completeness and limitations of this review
Exact — Scope of computation: I ran the full ring enumeration through eight steps and the restricted whole-coil search through twelve steps. The handedness and integer-twist proofs are independent of those length limits.

For completeness, there is also an exact way to specify the entire set of attainable path-turning angles for closed runs that permit repeated points but exclude reversals.

Construct a graph whose 24 vertices are the step directions, with edges between all non-opposite directions. Assign each edge the relative rotation factor calculated in question 3. Choose a spanning tree, meaning a connected set of edges without cycles.

Every closed direction sequence is generated by the cycles formed by adding each remaining edge to that tree. The attainable rotation angles are exactly the integer sums, modulo a full turn, of the angles of these generator cycles.

To see that spatial closure imposes no further restriction on this set for general closed runs, insert excursions through missing directions and retrace each excursion in the direction graph. These contribute identity rotations. Then repeat individual directions as necessary to give each opposite pair equal multiplicities. Repeating a direction adds no rotation and the resulting spatial displacement is zero.

This is a finite-generator characterization of all the angles, although I did not reduce it to a smallest set of independent generators. It does not give the complete attainable-angle set for rings that forbid repeated spatial points.

Published-source limitations: I opened the relevant PDG entries for the principal mass tests and several discrete-symmetry measurements. I could not verify two of the heavy-vector meson masses directly, nor fully reopen some original research papers. Those entries have been marked accordingly. The Qweak measurement was subsequently verified in its indexed published abstract. PubMed


The symmetry measurements listed are a targeted selection, not an exhaustive inventory of every experiment ever performed. No claim of mathematical or physical novelty is made.

Review assumptions: I interpreted a whole coil as a disjoint group of three consecutive tight turns when testing coil counts, included segment crossings unless the question explicitly concerned them, and used the supplied 6.9315 MeV coil value rather than silently correcting it.
Final assessment
Area	Independent assessment
Lattice geometry	Mathematically testable
Tape closing	Exact all-length restriction established
Tight-turn handedness	Exact all-length balance established
Integer electric charge	Derived conditionally from the geometry
Quark color	Incomplete representation
Antiparticles	Possible internal representation; physical interpretation unresolved
Curl definition	Incomplete and inconsistent in its current uses
Mass	Stated additive formula fails numerical tests
Spin	Assigned, not dynamically derived
Particle stability	Undefined
Quantum superposition	Undefined
Independent physical predictions	Not yet established
The mathematical tape and the proposed particle theory should be treated as two separate pieces of work.

The first has yielded exact theorems and reproducible computational results. The second currently contains unresolved definitions, fitted parameters and experimentally unsuccessful mass calculations.

The geometry survives this review. The particle bookkeeping, as presently specified, does not yet pass it.
lattice_review.cpplattice_hand_proof.pylattice_coil_search.cpp


High

   REVIEW PACKET 2026 12 31 blind message 1
 
Review request: a tape on a lattice, and particles as its closed loops (31 December 2026, evening)
You are a fresh reviewer. You have not seen the work behind this, and you have no access to its files:
everything you need is in this message. Your job is to find what is wrong, inconsistent, undefined or
overstated. You are given definitions, rules and questions, not answers. Give no credit for effort.
After you have answered you will be sent what the session that drafted this concluded, with its code, so
that the two can be set side by side. Do not guess at it.

Background. The owner of this hypothesis is a software engineer, not a physicist. The picture is hers.
Some rules are in her own words and some are an AI assistant's wording that she agreed to; each rule says
which. She wants errors found fast and said plainly. "This is already published" is good news to her: she
wants published mathematics she can apply to her picture. Her bar, in her words: "for us is right on the
money or no success."

Scope. Two things. (A) A piece of exact geometry: a strip carried along paths on a lattice, and which
