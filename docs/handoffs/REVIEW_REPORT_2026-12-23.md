# Outside review of 22 and 23 December 2026, as received

Received 23 December 2026, pasted by the owner into the working session. Written by a fresh read-only session of
another model (the paste's footer names it as GPT-6.3 Astra High) from `REVIEW_HANDOFF_2026-12-23.md` in this
folder. Kept as received: the paste flattened its tables to tab-separated lines and dropped its links; nothing
else is changed. Its line numbers (N = `sandbox/NOTEBOOK.md`, H = `HYPOTHESIS.md`, W = `WITHDRAWN.md`) are for
the uncommitted working tree as it stood that morning. What was checked of it, what held and what it got wrong
is in `REVIEW_RESPONSE_2026-12-23.md`, not here.

---

Independent review — 22–23 December 2026
I reviewed the record, the listed scripts, their saved outputs and both reading notes. I reran 19 scripts, including both settings of the steady-release calculation, and independently checked the central D4 calculation.

No repository files were changed. No commits were made.

The most encouraging result is that the missing D4 table can be reproduced. The most serious problem is that several successful calculations have been interpreted as evidence for a mechanism that has not yet been built.

For brevity, N below means sandbox/NOTEBOOK.md, H means HYPOTHESIS.md, and W means WITHDRAWN.md. Script paths beginning with a filename are relative to sandbox/ or its gravity_looks_2026-12-22/ directory.
1. Errors I am sure of
1.1 The D4 table discrepancy is resolved
Files: d4_regge_static_look.py, lines 208–237, 270–296 and 459–475. docs/reading/notes/kulkarni_d4_2026-12-23.md, lines 45–48. N4745–4747.

I found Kulkarni's public calculation archive, including kspace_response.py.

The difference is where the calculation puts the mass.

The local script distributes its source according to the centers of the surrounding cells. Its alternative convention changes the location at which the answer is read, after solving the equations.

Kulkarni's script puts a phase on the source before solving the equations. This changes which lengths the mass asks the lattice to change.

I independently calculated the second variation using a different differentiation method and a separate solver, retaining the local construction of the lattice. I obtained the following results.
Direction	Local original coefficients	My calculation using Kulkarni's source	Paper
100	−.08333, +.04167	−.11111, +.09722	−.111, +.097
110	−.02778, +.00347	.00000, −.01042	.000, −.010
111	−.00926, +.00926	+.03704, −.02778	+.037, −.028
123	−.02778, +.01003	.00000, −.00386	.000, −.004
The largest discrepancy is 0.000417, comfortably inside the original tolerance of 0.002.

The previous failure was honestly reported. Its cause is now identifiable. There is no need to contact the author merely to find this convention.
A new problem with the paper's calculation
The author's source asks the lattice to do something its equations cannot fully accommodate.

At wave number 0.2, the fraction of the original equation left unsatisfied was approximately:
Source convention	Unmatched fraction
Local, mass assigned at cell centers	Below 0.000000000002
Author's complex source	5.95–6.20%
Real part of author's source, direction 111	0.199%
Both solvers remove directions in which the lattice can move without changing its curvature. Those directions are called gauge directions.

Removing them is legitimate. A source must also be compatible with that removal. Otherwise the solver silently discards part of what was requested.

The author's table is reproducible as a projected calculation. Its physical interpretation needs more investigation. The local source performs considerably better on this particular check.

This does not establish a failure of Regge calculus or of the D4 lattice.
What survives the independent check
The principal result survives. The long-wave limits of both numbers approach one.

I checked the following parts.
- The four-dimensional lattice construction gives the right 24 simplices per point and volume of two per point.
- The area and angle calculations agree with an independent calculation.
- The four displacement directions really are invisible to the second variation.
- The extra three cutting diagonals can be removed at this order.
- The twelve remaining lengths carry enough information to reconstruct the ten components of the four-dimensional metric.
- The local calculation's primary source produces the published long-wave behavior.
There is an important qualification. The gravitational coupling and the normalization of the mass are inputs. Doubling the input source doubles the calculated strength while leaving the ratio of space bending to clock slowing unchanged.

Kulkarni also normalizes his reported strength using an extrapolation along the first direction.

This is a successful recovery of Einstein's weak, static equations from a particular discretization of Einstein's action. It supplies no independent value of Newton's constant.

The reported agreement of nine parts in ten billion is the agreement of fitted intercepts with one. It is not an experimental accuracy or a general error bound.
Smaller D4 errors
Location	Finding
d4_regge_static_look.py 34–36, 323–327	The first failed finite-difference check divided by an essentially zero answer. Changing to a normal bond was reasonable. Only one such column is checked.
Same file 36, 402	The stated gauge tolerance and the implemented tolerance use different denominators.
Same file 450–455	The comparison cube lattice passes despite leaving approximately 0.0054% of one finite-wave equation unmatched. There is no rejection criterion for this.
Same file 573, 598–602, 629	The claim that all verdict thresholds were written in the docstring is too strong. Several numerical thresholds appear only in the implementation.
Kulkarni note 173	The saved spectrum does not agree to five decimal places in every entry. The actual acceptance tolerance is looser.
N4755–4758 and Kulkarni note 347–349	The fourth-power calculation establishes unevenness in one particular spatial rule. It does not establish that time links are the only remedy, or that a wave travelling on the face web must have unequal speeds.
N4761	The preprint does investigate pieces of the next order. It has no complete solution at that order. The reading note makes this distinction correctly.
1.2 The wave has different speeds at different scales
Files: steady_release_look.py 17–39, 57–95, 118–144. N4184–4206, 4420–4433, 4559–4561. H284–288.

The stated speed,
\[
c=2\sqrt{k},
\]
is correct for long, smooth waves, measured in cube edges per tick.

I derived the actual relation for this lattice. Writing \(q_x,q_y,q_z\) for the three components of a wave's spatial frequency,
\[
4\sin^2(\omega/2)=k\left[
12-4(\cos q_x\cos q_y+\cos q_y\cos q_z+\cos q_z\cos q_x)
\right].
\]
At small frequencies it gives the claimed speed. At larger frequencies it depends on direction and wavelength.

I reran the existing wave calculation with a one-tick rise in place of the twelve-tick rise, measuring the same halfway crossing.

Eight of nine locations missed the stated 0.2-tick tolerance.
Location approximately 24 edges away	Arrival later than expected
Along a face diagonal	0.498 ticks
Along a cube edge	0.628 ticks
Along a body diagonal	0.427 ticks
These are midpoint delays. The earliest detectable changes behave differently again.

The smooth calculation is a good demonstration of an approximate common speed. The sharper calculation rules out the stronger reading that every change travels at exactly that speed.
Stability at 0.25
The largest possible value of the expression in square brackets is 16. Consequently 0.25 puts the calculation exactly on its stability boundary.

One allowed pattern alternates from one tick to the next, with an amplitude that can grow linearly. I tested the corresponding recurrence for 10,000 ticks. The particular smooth forcing used here remained bounded for that pattern. A general disturbance need not.

The wrapped box also has a uniform component that grows indefinitely under continued injection.

The 100-tick result is genuine. It cannot establish indefinite stability or a permanent equilibrium in that box.
Additional problems
- Lines 127–130 use a one-tick tolerance for both settings. The promised 0.2-tick test is never implemented as a verdict. The smooth printed values nevertheless pass it.
- Lines 140–144 do not test the stated diffusion formula. They test much weaker inequalities.
- N4191–4201 extends the result to any wave rule. Many wave rules have different behavior.
- N4205–4206 and 4333–4334 claim that a steady source loses no energy. This script has no energy accounting.
- N4316–4320 identifies the quantity crossing a sphere with the gravitational force. Spreading supplies the inverse-square factor. A separate rule is needed to establish what produces a force.
- N4559–4561 proposes copying the scalar wave onto six separate lengths. That does not establish that the resulting pieces fit, that the correct two wave shapes propagate, or that their speeds agree exactly.
The strongest result is useful. A particular simple rule on the face web produces an approximate \(1/d\) level and a nearly common speed for smooth changes.
1.3 The light calculation assumes the answer it is credited with discovering
Files: light_on_kinks_look.py 17–31, 45–54, 99–112. H275–283. N4121–4130. STATE.md 145–149.

Case A assigns the same optical number everywhere. No difference between neighboring cells means no refraction. Zero bending follows automatically.

It does not test whether lengthening a physical link bends light.

Cases B and C are better tests. The code independently traces rays through many small discontinuities, and their accumulated turning approaches the expected smooth result. The convergence is useful evidence that this numerical method works.

The conversion between ring growth and the cell number deserves a qualified yes.

Suppose the optical number is
\[
n(r)=1+\frac{km}{r}.
\]
The radius inferred from the circumference is \(R=nr\), and one outward step has length \(d\ell=n\,dr\). Then
\[
1-\frac{dR}{d\ell}
=-\frac{rn'}{n}
=\frac{km}{r+km}.
\]
That agrees with the proposed shortage to first order. It depends on having chosen this particular way of representing distances and travel times.

The calculation does not establish that the owner's cube removal produces this optical number, or that it requires \(k=2\).

There is a separate attribution error. Decision 10 of the original handoff, lines 27–28, says “fewer new lines of space starting.” It contains no coefficient of \(m/d\). That coefficient belongs to the assistant's interpretation.

The measured solar target and the familiar doubling relative to the clock-only calculation are sound. See the light-deflection calculation and Cassini's measurement.
1.4 The collapse calculation cannot give the printed light-bending results
Files: collapse_rings_look.py 103–164, 182–206, 267–272. N4033–4045.

My rerun matched all 47 saved output lines.
Case	Apparent space coefficient	Apparent clock coefficient
Collapse around the mass	−5.374	+0.772
Splitting	−0.322	−0.227
Uniform collapse everywhere	−5.251	+0.724
The uniform control gives almost the same apparent space coefficient as the mass-centered collapse.

The notebook correctly notices the problem. The script still prints light-bending predictions from the discredited quantity.

There are four further issues.
1. Rejecting overlapping removals changes the requested distribution. Even the nominal uniform 15% removal actually removes about 11.7%.
2. The splitting operation is not an exact inverse of the collapse operation.
3. The relaxed link-length excess multiplied by distance rises from 0.530 to 0.988. That does not demonstrate a constant \(1/d\) law.
4. The script removes individual face diagonals and embeds the remaining network in flat three-dimensional space. The proposed color-matched cube removal is absent.
The defensible result is that this particular contraction procedure tends to lengthen nearby links when relaxed by springs. The sign and magnitude of physical gravity remain undetermined.

The assertion at line 17 that Earth's additional 1.5 mm is measured is also incorrect. That figure is a weak-field estimate using an assumed interior density distribution.
1.5 Other definite numerical and logical errors
File and line	Error
H247, GLOSSARY.md 31, N3872; glue.py 35–41	Quarter-turns are the only rotations that match the colors. Two reflections also match them.
N3876–3878; handoff_checks_look.py 213–226	The stated 0.15% directional agreement comes from four selected pairs. I checked the other available equal-distance comparisons. At squared distance 66, points (5,5,4) and (8,1,1) differ by 0.281% using the same calculation.
spread.py 5–18	Its printed continuum coefficient is wrong. Its implemented normalization gives approximately \(1/(4\pi)\). The notebook already identifies this. Its distance unit is also cube edges.
carrier_kind_look.py 22–23, 90	The description reverses the stretching and squeezing directions of the matrix actually used. The rank conclusions survive.
flat_space_flow_look.py 99–116, 136–138; N4064–4066	With removal proportional to \(1/r\), the allowed flow is \(C/2+K/r^2\). It has zero pull only when \(K=0\). It has no inverse-square pull for any choice, which is the defensible conclusion.
N4214–4216, 4531–4535	The mass parameter is a mixing angle. The probability of reversing an initially unidirectional state in one step is \(\sin^2\theta\). Calling mass the chance of turning around is inaccurate.
N4331–4332	A permitted move does not necessarily permit its reverse. The stated one-cube-to-two-loops count also disagrees with the recorded four-plus-four count.
face_rule_search_look.py 16, 104–116	The written acceptance threshold is \(10^{-10}\), while the code accepts \(10^{-9}\).
N3962–3963, 3986–3991	“Every number” reproduced is contradicted by the recorded search counts and the missing body-diagonal test.
regge_light_paths_2026-12-23.md 273–281	The ten metric components remaining after eliminating five extra variables still include four gauge directions. Subtracting those four separately leaves six, before the remaining physical constraints.
Same note 426–427	Dividing \(E-4V+10\) by the number of vertices gives 3 or 2 plus \(10/V\) under the stated counts.
net_removal_look.py 9–19, 68–77; N4657–4679	The calculated scalar curvature is identified with physical link removal without a derivation. Also, \(+2m/r^3\) describes curvature of a tangential plane in the surrounding space. The sphere's own intrinsic curvature is \(1/r^2\).
GLOSSARY.md 65–66	Electric charge can be carried by composite objects and can be the sum of smaller charges. A proton supplies a familiar example. See OpenStax on quarks.
1.6 The record is more certain than the owner's words
The initial handoff explicitly says that most of the original chat was unavailable. N3835–3837 confirms this.

Consequently the following added material lacks direct support from a verbatim message in the specified record.
Added lines	Material requiring qualification or confirmation
H195–199, 241–243, 578–580, 641–644; TOY.md 41	The original “only diagonals” quotation comes through a secondary handoff. The later face-diagonal answer supports the direction of the change.
H244–246	The complete cube operation, the four-plus-four count, the square's additional pair and the exact release count.
H249–259	The complete blending rule, flexibility, variation-only rule, energy versus loop count, lossless spreading, exact \(1/d\) interpretation and precise near/far allocation. Some individual phrases are quoted in the handoff.
H260–266	The original proportional timing rule, straight travel, quarter-turn hand, third-turn light rule and prior heavy particle. Later statements support light-speed travel and retention of the name.
H337–345	No ordinary-light spill, first-release interpretation, mover restrictions, registration sequence and the complete open-question list.
GLOSSARY.md 30–32; W117–121	The corresponding December 22 attributions inherit the same limitation.
H237–239 acknowledges that the unquoted wording needs confirmation. That is good. The qualification is lost in several later summaries.

The November additions at H59–68, 182–185, 460 onward and 569–572, and the distinction at GLOSSARY.md 28–29, have earlier support. N3528 explicitly distinguishes the two rules.
Questions and tentative statements promoted to decisions
- H280–283 and N4176. “Kinks of twice that seems to align and make seses” becomes an accepted numerical rule. The words establish a preference. The precise \(2m/d\) law was supplied by the assistant.
- H268–270 and N4042. “I don't think length has a cost except time moves slower?” remains correctly marked as a question in H. Some subsequent reasoning treats it as a settled clock law.
- N4104–4108, 4134–4136 and STATE.md 144. Saying that links lengthen does not explicitly reject simultaneous inward motion.
- H340. The incoming handoff says to use the published rule. The hypothesis says it is used. An instruction has become a claim about implementation.
- Kulkarni note 49–52, 317 and 332. “Alone,” a particular one-tick interpretation, and the precise doubling condition are stronger than the quoted owner statements.
- N4287 and STATE.md 184. “I can try” to obtain the papers is an offer, not a commitment.
Contradictions and stale wording
These are the most important pairs to preserve explicitly until settled.
Earlier wording	Later wording
H251 — “The links don't bend”	H293 — “bending the diagonal that it is riding”
H261 — “It goes straight ahead along a face diagonal”	H290 — “moves around the faces of the 1x1x4 space section”
STATE.md 123 — “moves along a single edge”	H341 — “Dark matter moves only on face diagonals”
H103 — “The release is the hot lump: light”	STATE.md 119 — “the release starts as dark matter and dark antimatter”
H142 — “cancel into two photons”	H246 — “2 dark photons are released”
H289 — “six at a point”	H642–643 — “What carries gravity on the face diagonals is not yet defined”
H278–279 — “set aside”	H346–348 — “stays a draft until she says the line comes back”
H298–300 — “length ... does not matter”	H344 and W120 still describe proportional travel time as current
Some could have straightforward resolutions. A fixed link and a moving disturbance can have different shapes. A straight overall direction can contain a winding path. The record has not yet made those distinctions.

The conflict between conservation and energy created by mass is already identified in H330–336. The body-versus-face correction and the earlier edge carrier are also explicitly acknowledged.
Withdrawals
Line	Judgment
W116	The scalar field was already withdrawn. Using it as a numerical control is legitimate. The sentence awaiting an answer is stale.
W117	Replacing the edge carrier has substantive support from the owner's diagonal statements.
W118	The assistant can withdraw its own scalar proposal. The calculation excludes the three tested scalar constructions. The stronger universal claim exceeds the calculation.
W119	The owner's later statement directly supersedes proportional timing. The exact speed comparison remains conditional on the proposed screw and reference speed.
W120	I cannot verify the December 21 withdrawal. Its replacement timing rule was subsequently superseded.
W121	These are principally withdrawals of assistant proposals. The record supplies insufficient evidence to describe all six as experimentally excluded.
One withdrawn mechanism does reappear. N4280 and 4331–4332 return to opposite disturbances undoing collapse. The owner raised that possibility herself and then tabled it. It should remain tabled.
2. Things that are probably wrong or overstated
2.1 What each calculation actually establishes
The following covers the remaining scripts and the strongest competing interpretations of their outputs.
Script	What survives review	What remains unsupported
handoff_checks_look.py	Arithmetic, closed triangles, flat angles and a useful approximate inverse-distance fit.	Physical minimum wavelengths, universal directional agreement and settling in a closed box. The calculation removes the two nondecaying modes.
glue.py	Same-handed screws give two vertices and four edge classes. Mixed hands behave differently.	The published quotient of a solid cube and the exterior left after removing a cube are different constructions. The count alone cannot identify particles.
diag.py	Graph cycle counts and triangle enumeration.	Several loop counts follow from the chosen identifications. Graph cycles have not been established as matter or antimatter. One 360° result is printed directly.
lean.py	Useful demonstration that the selected face contributions miss a required component without the additional brace.	The cancellation in the preliminary weighted example is built into the weights.
sq.py	An octahedron can be reconstructed with the selected internal diagonal, and rigid contraction gives a large defect.	The gravitational lengths were supplied. No mechanism generates them.
relax.py	The particular modified structure can fit in flat space without flipping the checked pieces. Some links remain about 35% longer.	Uniqueness, a zero physical cost, and the equilibrium selected by the owner's rules.
rule.py	The different imposed radial length profiles give distinguishable curvature patterns. The factor of two for squared lengths is correct.	Obtaining the successful profile from cube removal. The additional inverse-square profile also deserves to remain in the record.
spread.py	Approximately inverse-distance behavior with no loss and shorter reach with loss.	A measured force, lossless causal propagation or a permanent equilibrium under continued injection.
corks.py	The proposed paths' advances and second moments.	Equal second moments do not establish equal speed for every direction or frequency.
hop.py	A packet responds to an imposed variation in its mixing angle.	The origin of that variation in the proposed geometry.
face4c.py	The saved search found candidates under some restrictions and failed under stronger ones.	A general impossibility result. Its four-component candidate needs independent validation.
hop_formula_look.py	The near-rest response \(\theta/\tan\theta\) is well motivated and numerically supported, especially at 0.8.	The smallest-angle run is unsettled. There is no fixed quantitative acceptance criterion for convergence.
carrier_kind_look.py	The ranks 3, 4 and 6 are correct. Six face directions reconstruct a general small three-dimensional metric change.	Reconstruction is guaranteed once the matrix has full rank. It does not establish propagation or prove that every possible gravitational carrier needs six variables.
collapse_rings_look.py	The uniform control successfully exposes a faulty radius measurement.	Both physical light-bending ratios and the claim that this is the owner's actual move.
face_rule_search_look.py	A useful search within a restricted family of complex, lossless rules, with a successful body-diagonal control.	Six complex amplitudes are different from six real lengths. The search imposes further symmetry and normalization conditions and tests equal speed only to leading order.
flat_space_flow_look.py	The published spherical flow and the \(r^{-3/2}\) convergence rate check algebraically.	A failure of this particular flow model cannot reject a general rate-of-collapse explanation.
light_on_kinks_look.py	Independent numerical ray tracing approaches the chosen smooth optical model.	The source of the optical numbers and the division of physical work between clocks and links.
steady_release_look.py	A smooth scalar disturbance approximately meets both targets.	Exact common speed, indefinite stability, six-length dynamics and energy conservation.
half_curl_screw_look.py	The drawn path's axial advance is exactly one cube edge per tick under fixed hop timing. The alternative ratio is \(\sqrt{3/2}\) under the stated length timing.	The speed of an actual wave packet. Other paths can also advance one edge per tick, including alternating steps (1,0,1) and (−1,0,1).
moving_beat_look.py	The moving phase approximately follows the expected slowing in the small-angle limit. Its stated 0.1% criterion genuinely fails at speed 0.9.	Identification of that phase with a physical proton clock. Its second consistency test follows algebraically from the definitions.
net_removal_look.py	The curvature cancellation outside a spherical source is correct.	The predicted individual coefficient was wrong by a factor of two. The source density is assumed, and no links are removed.
D4 scripts	A substantial successful check of the static linear equations, including the independently recovered table.	A real-time gravity rule, a moving source, energy release, or a derivation of Einstein's action from the owner's move.
The numerical tolerances are generally reasonable for exploratory calculations. I found no evidence of manufactured numerical outputs. Several verdicts are stronger than their actual tests, and the available files cannot establish when every tolerance was chosen.
2.2 The clock explanation is being decided too early
N4531–4547, 4613–4634 and 4695–4729 contain several disconnected arguments that have been treated as a single explanation.

The observed facts are well supported.
- Clocks at different heights run at different rates, even across a millimeter. NIST experiment.
- Satellite navigation accounts for both gravitational and motion-related clock differences. Ashby's GPS review.
- Radar signals passing the Sun experience a delay. Cassini measurement.
The measurements do not count microscopic links, back-turns or ticks.

The numerical coincidence involving escape speed is real for the exterior of a static spherical body. The conclusion that gravity slows clocks through speed does not follow. Two stationary clocks can have different rates without moving relative to one another in the static description.

The hop experiment supplies a position-dependent mixing rule. That is precisely the missing physical explanation the experiment has been used to supply.
The vibration objection
N4710–4713 claims a measurement rules out added vibration.

The estimated 11.2 km/s speed is reasonable under the proposed special-relativistic explanation. A random velocity of that scale along the viewing direction would produce a very large Doppler effect.

The conclusion about every atom's spectral line is too broad. Internal motion, coherent vibration, random motion and an atomic clock's frequency precision are distinct things. A specific vibration model is required before applying that measurement.

The claim at N4727 that quark spin is ordinary movement is also misleading. Intrinsic quantum spin cannot be identified with a tiny object mechanically rotating. The quoted approximate one-third contribution is reasonable. Proton spin review.

Most proton mass arises from strong-interaction dynamics, but the exact 99% attribution is an oversimplification. A lattice QCD decomposition gives several distinct contributions, including roughly 9% from the quark scalar terms in that treatment.

The published phenomenon called Zitterbewegung provides an analogy. It does not establish an observed proton back-turn clock.
2.3 The black-hole answer needs substantial correction
N4346–4357, 4441–4453, 4564–4569 and 4606–4611.

Several measurements support the ordinary energy-accounting objections.
- The first detected black-hole merger involved inferred masses of approximately 36 and 29 solar masses, leaving approximately 62. About three solar masses of energy escaped as gravitational waves. Discovery paper.
- Binary pulsar orbital decay agrees closely with gravitational radiation predictions. The double-pulsar measurement provides a particularly strong check.
- Solar mass loss is consistent with radiation and solar wind at approximately the quoted scale. Solar mass estimates.
- Earth's day is lengthening by approximately the stated amount over historical averages. Historical eclipse measurements.
The waterfall explanation is reasonable. Continuous work requires a continuing supply of something that can fall.

The black-hole extrapolation is much weaker.

Penrose's singularity theorem does not establish that everything is compressed without limit. Its conclusion concerns paths through spacetime that cannot be continued under the theorem's assumptions. See the review of singularity theorems.

Poisson and Israel's mass inflation concerns an instability near an inner horizon in a particular black-hole model. It does not establish that energy can be accumulated as a usable store and subsequently released.

Large black-hole interiors are a legitimate subject of research. Interior-volume calculations do not establish a universal accounting rule in which unlimited positive energy is balanced by negative gravitational energy.

The statement that published physics already gives the owner what she needs is unsupported.

Her rubber-band question remains open under her proposed rules. The cited established results do not demonstrate the mechanism.
2.4 Which objections actually count?
Objection	Proper classification	Judgment
Using the name dark photon	Convention	Correctly classified.
Factor of two in the earlier length formula	Convention and arithmetic	Correctly withdrawn once squared lengths were identified.
Different masses fall differently in the hop rule	Measurement plus model comparison	Real concern. The MICROSCOPE experiment tests composite materials. Translating it into a microscopic hop-length ceiling needs another calculation.
Gravity requires stretch-and-squeeze waves	Measurement plus theory	Strong evidence. Detector polarization results favor tensor waves. The three scalar constructions tested cannot supply them.
A wave travelling 22% faster than light	Measurement plus assumed mapping	Serious if the screw's advance is the measured signal speed. GW170817 gives very tight speed constraints under astrophysical assumptions.
A scalar clock-and-ruler model bends no light	Theory compared with measurement	Correct for a conformal model of the Nordström kind. The owner's general lengthening proposal has not been reduced to that model.
A \(1/d\) removal rate fails	Theory's structure	Only established within the particular spherical flow calculation.
No successful face-diagonal search	Numerical search	Insufficient to stop any owner's proposal.
A crystal has direction-dependent wave speeds	Analogy and theory's structure	Reasonable warning. Cubic elasticity permits direction dependence. Elastic anisotropy discussion.
Fewer links contradict radar delay	Measurement plus assumed clock and distance rules	Conditional. The record treats the microscopic interpretation too strongly.
Mass steadily losing energy	Measurement plus energy accounting	A valid constraint on a particular release model. The present wave calculation cannot resolve it.
Energy creation in a black hole	Theory and extrapolation	No measurement cited establishes or excludes the proposed interior mechanism.
Vibration is ruled out	Measurement plus assumed vibration model	Premature rejection.
The face web requires time links	Theory's structure	True of the examined D4 construction. General necessity remains unproved.
The clear cases where a proposal is treated as stopped too early are the inward-flow interpretation, the general clock-length interpretation, the vibration explanation and some of the conclusions drawn from the scalar carrier.
2.5 Published models and glossary
The nearest-model identifications are mostly useful when kept narrow.
Proposed connection	Assessment
Regge calculus	Strong match for flat pieces and curvature concentrated around their joins. Regge and Williams review.
Williams, Ellis and Brewin	Relevant for following paths through piecewise-flat geometry. Regge geodesics. The Snell-law simulation has not been demonstrated equivalent to their complete construction.
Kleinert's world crystal	Relevant analogy for defects and curvature. World crystal model. It supplies no direct validation of this cube removal.
Poincaré's hypercubical manifold	Relevant and correctly identified for the particular solid-cube quotient. Hypercubical manifolds.
D'Ariano and Perinotti	Relevant for reversible lattice motion. Their derivation does address the twelve-neighbor alternative under restrictive assumptions. A two-component Weyl rule needs distinguishing from a Maxwell construction.
Stratified scalar gravity	A reasonable comparison for the earlier assistant-created scalar carrier. Published scalar models.
Nordström gravity	Relevant for a common conformal rescaling of clocks and rulers. Conformal scalar gravity.
River model	Good match for the flat spatial description of a static spherical mass. Hamilton and Lisle. The unrestricted claim about rotating masses needs qualification. Existing nonexistence results have assumptions.
Kulkarni's D4 calculation	Close geometric match for the face-centered slices plus time links. It remains an unreviewed static calculation.
Hamiltonian constraint	Correct comparison for the signed curvature sum at a time-symmetric moment. 3+1 relativity reference.
Graviton	A reasonable published comparison for a proposed elementary gravitational disturbance. Equality with the owner's object is unestablished.
Two further cautions about the Regge reading note matter.

First, curvature in three-dimensional Regge geometry sits on edges. In four-dimensional spacetime it sits on triangles.

Second, ordinary adjacent optical cells with different refractive indices need not agree on the physical lengths of their shared face. A genuine Regge construction must address that compatibility. The identification at lines 409–414 of the light-path note goes beyond the demonstration.

The convex octahedron assertion at N4264–4266 is reasonable under convexity and fixed triangular faces. The count of twelve parameters alone is insufficient proof. Cauchy rigidity supplies the relevant qualification.
The five starred words
Word	Published meaning in the glossary
Curl	Substantially correct as a plain-language description.
Dark matter	Broadly correct, although the observational evidence is more specific than unexplained extra pull.
Twist	Too loose. Geometric torsion is one specialized concept among several different meanings of twist.
Charge	Needs correction. Conservation and electromagnetic coupling are appropriate. The statement about having no smaller constituents is false.
Dark photon	Broadly correct as a proposed additional gauge particle. Several statements in the accompanying notebook need revision.
The dark-photon review supports the proposed new interaction and possible mixing. Mixing is model-dependent. It is too strong to call it the only experimental handle.

The dark-radiation halo paper constrains combinations of interaction strength and particle properties. It does not exclude dark electromagnetism of any strength.

The secluded dark matter paper is relevant to annihilation into intermediate particles. Its standard scenario does not directly supply a persistent radiation population of the owner's kind.

The Planck results constrain extra relativistic energy. Applying them to these proposed dark photons requires an abundance and energy calculation.

The X17 statement should retain “unconfirmed.” The PADME experiment reports a deviation of approximately two standard deviations globally, insufficient for discovery. Historical exclusions of the simple dark-photon explanation of the muon anomaly should remain qualified by the model considered.
3. Things I could not check
Missing evidence
I could not check the following.
- The original December 21 conversation or the complete December 22 chat. The incoming summary is the only evidence for several attributed decisions.
- The original drawing IMG_3433.jpg against the geometric interpretation. The owner's subsequent confirmation supports the reading.
- Whether every expectation was genuinely recorded before its first calculation. The scripts are uncommitted and the available history cannot establish that chronology.
- The complete original version of the first collapse script. Its saved output is available, and its overlapping calculations agree with the current version.
- The full historical JAX runs. The available Python lacks JAX. I inspected the source and saved outputs of face4c.py, face_rule_search_look.py and the D4 calculation. The independent D4 check used NumPy and a different differentiation method.
- The completed overnight face-rule search. The second-seed file contained only the successful body-diagonal control when I inspected it. I did not disturb the existing calculation.
- Every body of the older paywalled Regge and light-tracing papers, including the exact unpublished conventions attributed to them.
- Every version of Kulkarni's preprints. I could access the public preprint record and the author's calculation archive. The exact version correspondence remains uncertain.
- The author's complete qualifications and publication history. Self-reported professional background cannot establish the scientific reliability of the calculations.
- The precise historical Wheeler attribution for the discrete mass formula, the complete original Penrose paper and the full thermal experimental details attributed to Pound and Rebka. These remain general knowledge, to verify where the record relies on those particular historical claims.
The discrete curvature normalization also needs care. In the usual convention, integrated three-dimensional scalar curvature corresponds to twice the sum of edge length times angular deficit. Application to a particular mass requires the volume measure, boundary treatment and units to be specified.
Questions owed to the owner
I found responses to the questions about the published dark photon, six and eight numbers, units, the interpretation of \(1/d\), common direction, energy gained by falling, waterfalls, clocks, the preprint and its author, and quark motion.

Some answers need the corrections above.

The clearly outstanding questions are:
1. Can gravity wind up energy in a region with no escape until it releases? N4589–4592. Explicitly deferred. The proposed sources do not answer the full question.
2. What does “momentum is lost super close up” refer to? N4689–4690. The record identifies the ambiguity and asks for clarification.
3. Can opposite half curls recreate cubes? N4280. Explicitly tabled. Reversibility was asserted without demonstration.
4. Can the proposed proton clock actually be slowed by the cube changes? N4502–4507 and 4594–4596. The known physical behavior is explained, but the requested mechanism remains missing.
I found no reason to reopen the tabled questions during this review.
4. The three most important things the owner should know
1. Your face diagonals really can hold the right kind of geometry.
That is a solid result. Six appropriately oriented lengths contain enough information to describe a general small change of three-dimensional shape.

The D4 calculation goes further. A closely related lattice, given Einstein's existing gravitational rule and additional time connections, recovers the right weak gravitational behavior.

I also reproduced the eight previously missing numbers.

That gives you a valuable working comparison for your own model.
2. The important missing calculation is still the cube removal.
The successful calculations have supplied one or more of the following in advance:
- How lengths change around a mass.
- How clocks slow.
- How light turns.
- How a wave travels.
- How mass produces curvature.
Your proposed removal has not generated those effects together.

This is the largest gap between the current hypothesis and the successful numerical results.
3. The wave result is promising, but the claim of exactly light-speed travel is premature.
Smooth changes behave impressively well on the face web. Sharp changes expose differences that the original test concealed.

You have a concrete rule worth studying and a concrete problem to solve. Neither the failed searches nor the scalar calculation settle what your six actual lengths will do.
5. What I would run next
One cube removed, with the actual color-matching closure
This is the single cheapest calculation I would prioritize.

Build one small neighborhood of the real proposed move. Keep the outside boundary unchanged. Remove the central cube and apply each allowed color-matched closure.

Then read the result directly from the remaining face diagonals.
Check	What would count against the picture
Do the neighboring pieces still fit?	No allowed closure produces a valid local space without overlapping or disconnected pieces.
Can all shared lengths agree?	The same link requires incompatible lengths from neighboring pieces.
Does the removal leave a signed curvature defect?	Every allowed relaxed closure returns to a flat interior, or all produce the opposite sign under the specified relaxation rule.
Does the net defect stay near the removal?	The apparent mass comes from the outside boundary or from the method of measuring it.
Does the answer survive moving the boundary farther away?	Its magnitude or sign changes mainly with box size.
Use an unchanged neighborhood as the control. For every interior edge, calculate the missing angle from the actual pieces meeting there. Sum those angles weighted by their edge lengths, retaining their signs.

Do not supply a \(1/d\) length profile, a clock profile, the desired bending coefficient or a gravitational source term.

If rigid closure fails, record that separately from flexible closure. If flexibility permits many answers, the result identifies exactly where a physical rule selecting among them is missing.

This calculation can seriously challenge the proposed move using the owner's own objects. It also avoids the radius-measurement problem that spoiled the earlier collapse calculation.
6. What was unclear or steering in the review handoff
The handoff was unusually good at asking for hostile checks. Five parts need improvement.
1. It promises verbatim messages from both days. The original December 22 material is largely a secondary summary. This prevented a complete attribution audit.
2. It says two scripts need JAX. Three listed executable scripts depend on it, counting face4c.py.
3. It requests absolute separation between author statements and interpretations. Several block quotes contain an assistant's words followed by the owner's reply. A mechanical extraction cannot safely treat the entire block as hers. My initial filtering also exposed a small amount of surrounding assistant text before the intended reading stage.
4. It asks whether a model is the nearest published model. A comparison can establish relevance and identify closer alternatives. Demonstrating that nothing closer exists would require a much more exhaustive literature search.
5. It directs attention toward the D4, light and wave calculations. Those priorities were justified. I would give the unbuilt cube closure equal prominence in the next review, because it is the central original mechanism.
My overall judgment is that the record contains worthwhile mathematical work, several honest failures and a genuinely useful D4 reproduction. The principal weakness is the repeated transfer of results from an assistant-designed substitute to the owner's proposed physical mechanism.

The hypothesis remains open. The actual cube move is the next place to try to break it.
