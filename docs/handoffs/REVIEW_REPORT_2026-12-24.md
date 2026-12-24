# Blind outside review — 23–24 December 2026

**The review is complete.** A fresh Codex session conducted the review without access to this conversation, my earlier findings, or the drafting sessions' conversations. It followed the [outside review handoff](REVIEW_HANDOFF_2026-12-24.md), examining the previous audits after its independent investigation.

The review covered all seven commits from `ab73ea2` through `3c785ba`. Additional corrections appeared in the working copy during the review. Those were examined separately.

I independently verified the reviewer's two most consequential new calculations and ran the full test suite on a clean export of `3c785ba`.

| Verification | Result |
|---|---:|
| Full test suite | 1,537 passed |
| Skipped | 74 |
| Expected failures | 1 |
| Unexpected failures | 0 |
| Diagonal tests | 14 passed |
| Earlier audit findings examined | 52 |
| Repository changes made by this review | None |

**The most encouraging discovery is that the fitted squeeze weight of approximately 0.5766 has an independent mathematical explanation. The most important newly discovered problem is that the corrected shared-link representation can generate an apparent gravitational signal from a change of coordinates alone.**

The report follows the six sections requested in the handoff.

---

# 1. Errors established by the review

Throughout this report, **Exact** means independently calculated, including numerical calculations at the stated precision. **Published** means checked against an opened source. **Interpretation** identifies the reviewer's judgment.

“Brief” refers to [numbers_on_links_brief_2026-12-23.md](../design/numbers_on_links_brief_2026-12-23.md). “Notebook” refers to [sandbox/NOTEBOOK.md](../../sandbox/NOTEBOOK.md). Line numbers refer to the working copy examined during the review unless a commit is specified.

## 1.1 The corrected shared-link representation fails a new test

**Severity — high. Theory structure. Exact.**

References

- `HYPOTHESIS.md:441–446`
- Brief, lines 565–582
- `sandbox/shared_link_look.py:99–115,220–237`

The new midpoint calculation addresses the original problem of requiring two ends of a shared link to have identical clock readings.

It correctly demonstrates that a smooth, prescribed gravitational field can be approximated by sampling the middle of each link and averaging the opposite links at each point.

There is a further test it needs to pass.

A change in how spacetime coordinates are labeled can change the ten mathematical entries without producing any physical gravitational effect. The reconstructed field should respect that property.

The reviewer constructed a wave traveling along the x-axis with

$$
h_{xy}=1,\qquad h_{0y}=-1
$$

and all other entries zero, with an arbitrarily small common amplitude understood.

This represents a change of coordinates. Its physical tidal effect is exactly zero.

Under the midpoint reconstruction, set $C=\cos(k/2)$. The reconstructed entries become

$$
h_{xy}=C,\qquad h_{0y}=-\frac{1+C}{2}.
$$

The tidal calculation then produces

$$
R_{0x0y}=\frac{k^2}{4}(C-1).
$$

I independently ran this through the actual `read_point()` implementation, substituting the coordinate wave for its prescribed static field.

| Wavelength in cube edges | Correct tidal signal | Reconstructed signal per unit amplitude |
|---:|---:|---:|
| 8 | 0 | −0.01173873 |
| 16 | 0 | −0.00074079 |
| 32 | 0 | −0.00004641 |
| 64 | 0 | −0.00000290 |

The error decreases rapidly as the wavelength increases.

**What this establishes:** the present combination of midpoint reconstruction and the continuous tidal formula is not exactly equivalent to weak-field general relativity at finite lattice spacing.

A controlled long-wavelength approximation remains viable. A consistent discrete tidal calculation might also resolve the problem.

This result does not reject the underlying hypothesis.

## 1.2 The corrected source coefficients remain inconsistent

**Severity — high. Theory structure. Exact and published.**

Brief, lines 399–425.

The corrected passage says the clock is fed by the energy plus the sum of the three pushes, while each length is fed by half the energy less that sum, plus the push in its own direction.

Those expressions do not have the same normalization.

Use the following definitions.

- $E=T_{00}$ is energy density.
- $p=T_{11}+T_{22}+T_{33}$ is the sum of the three stresses.
- $u=h_{00}/2$ is the clock slowdown.
- $s_n=h_{ij}n_i n_j/2$ is the fractional length change in direction $n$.
- $b_i=h_{0i}$ is the directional crossing contribution.
- $K=16\pi G/c^4$.
- $D=c^{-2}\partial_t^2-\nabla^2$.

With the metric signs $(-+++)$, the correct equations are

$$
\boxed{Du=K\frac{E+p}{4}}
$$

$$
\boxed{Ds_n=K\left(\frac{E-p}{4}+\frac{T_{nn}}{2}\right)}
$$

$$
\boxed{Db_i=KT_{0i}}
$$

These follow directly by undoing the trace reversal in the linearized Einstein equations.

For matter with negligible internal stresses, the clock and length sources are both $KE/4$, as required.

The existing correction also understates the effect of equal pressure in all directions. Equal pressure changes the common stretch as well as the clock.

**Published source:** [Carroll, General Relativity, chapter 6, equations 6.13–6.22](https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll6.html).

## 1.3 Conservation and the wave condition are still treated as equivalent

**Severity — high. Theory structure. Exact.**

References

- `sandbox/field_and_wave_math_look.py:19–21`
- Brief, lines 423–425 and 457–463

The script states that the Lorenz condition “holds exactly when the source conserves.”

Taking the divergence of the wave equation gives

$$
D(\partial^\mu A_{\mu\nu})=K\partial^\mu T_{\mu\nu}.
$$

A conserving source makes the right-hand side zero. The remaining equation is a free-wave equation for the divergence.

Additional initial or boundary conditions are required to establish that this divergence remains zero.

The original W1 and W3 calculations contain no source. They impose or remove a mathematical condition on a free traveling wave.

The working-copy correction acknowledges the previously identified counterexample, but the words “cancels exactly when” still suggest an equivalence that the calculations do not establish.

The tidal-table formula itself is correct.

## 1.4 One number per link does not force an all-directions wave

**Severity — high. Theory structure. Exact.**

Brief, lines 486–487.

> One number on a link can only swell.

The six-direction inversion in the repository already supplies a counterexample.

Assign the six links these six individual numbers.

$$
0,\quad0,\quad\frac14,\quad\frac14,\quad-\frac14,\quad-\frac14.
$$

They represent a plus-polarized gravitational wave traveling along the z-axis.

The other polarization is represented by

$$
\frac12,\quad-\frac12,\quad0,\quad0,\quad0,\quad0.
$$

Each link still carries one number.

A common scalar applied equally to every direction produces an all-directions stretch. Six independently varying link values can represent much more.

This distinction is important because the objection was used to dismiss a class of possible mechanisms.

The P1 amplitude ratio is correct under its stated assumptions. Those assumptions specify a particular scalar response and do not establish how every link-based rule would respond.

## 1.5 The universal speed bound is overstated

**Severity — high. Theory structure. Exact.**

References

- `WITHDRAWN.md:119`
- `STATE.md:423–429`
- Brief, lines 61–62
- `sandbox/speed_by_length_look.py:9–18`

The record says a lossless rule's long waves travel at most at the step length divided by $\sqrt3$, on any lane.

A simple counterexample is a lossless translation

$$
U(k)=e^{iLk_x}.
$$

It travels along the x-axis at speed $L$.

The stronger result does hold under additional assumptions.

For a spatially uniform, finite, lossless one-tick update using steps of length $L$, the first-order propagation matrices satisfy

$$
\sum_i B_i^2=L^2I.
$$

When every relevant branch has the same speed magnitude in every direction, projection onto a common zero-wave-number frequency gives

$$
3v^2\le L^2.
$$

Equality follows under the additional common-phase condition discussed in the script.

Those qualifications matter. Two different upper bounds do not establish that two lanes of different lengths cannot propagate at the same speed.

The reviewer also constructed a lossless six-state counter rule using box steps that matches the face candidate's speed of $\sqrt{2/3}$ by choosing an internal rotation angle.

That construction is a mathematical counterexample to the unrestricted claim. It supplies no physical reason for choosing the angle.

**Consequence:** the record has prematurely excluded some one-tick alternatives.

## 1.6 The squeeze weight has an independent mathematical explanation

**Severity — important constructive finding. Exact.**

References

- `sandbox/network_squeeze_look.py:174–199,330–505`
- Brief, section 3

The weight near 0.576616 was originally obtained through a numerical search.

The outside reviewer derived it independently from the propagation operator.

Let $t=w^2$.

The normalization of the diagonal and off-diagonal stretch components gives

$$
g_D=\frac92+3t,\qquad g_O=5+2t.
$$

The two propagation strengths are

$$
a=\frac{3\sqrt2+4t}{\sqrt{g_Dg_O}},
\qquad
b=\frac{2\sqrt2}{g_O}.
$$

The condition $a=2b$ produces the direction-independent first-order rotation structure for the five-component stretch table.

Therefore,

$$
\boxed{(3\sqrt2+4t)^2(5+2t)=32(9/2+3t)}
$$

The positive solution is

$$
\boxed{w=0.5766172371439903}
$$

with fast and slow speeds of approximately

$$
v_{\mathrm{fast}}=0.9985665202,
\qquad
v_{\mathrm{slow}}=0.4992832601.
$$

I independently checked this using the repository's actual `build()` function and 137 additional directions.

| Calculation | Result |
|---|---:|
| Algebraically determined weight | 0.5766172371 |
| Original numerical optimum | approximately 0.576616 |
| Maximum directional spread of first-order eigenvalues | $2.66\times10^{-15}$ |
| Relative fast-speed spread at wave number 0.02 | $4.25\times10^{-6}$ |
| Relative fast-speed spread at wave number 0.2 | $4.26\times10^{-4}$ |

This establishes a mathematical reason for the optimal weight in the long-wave limit of this specific operator.

Four questions remain open.

- Why the web includes the additional straight, two-edge steps.
- Why it selects this weight.
- Whether the slower modes are excited by physical sources.
- Whether the light and gravity rules have the same limiting propagation speed.

The result is stronger than an unexplained numerical match. It remains an exploratory mathematical result.

## 1.7 The published mathematics was corrected after the owner's agreement

**Severity — high. Attribution.**

References

- `HYPOTHESIS.md:420–439`
- Brief D9, line 43
- Notebook, lines 6696–6736, 6745–6806 and 6810–6829
- Brief as recorded at `8b39164`

The owner's exact agreement was

> I agree w 10 number math

The preceding recorded proposal included six lengths, a clock, three directional numbers, a common wave equation and conservation.

It also included several statements that were subsequently corrected.

- Incorrect source descriptions.
- Twice the correct multiplier for a link's gravitational-wave length change.
- The claim that the three directional numbers had been measured.
- The mistaken interpretation of “both.”
- An unstated coordinate convention.
- An unresolved conflict with the withdrawn point quantity.

The original link bookkeeping calculation followed the agreement. The new midpoint prescription came later still.

**Interpretation:** the recorded agreement supports adoption of the broad mathematical proposal. It does not independently establish acceptance of every subsequent correction, the midpoint representation, or the reopening of a withdrawn mechanism.

The present D9 attributes the revised proposal to the owner while other passages leave acceptance of the clock and directional numbers open.

These should be distinguished by date and authorship.

## 1.8 Two further interpretations were promoted to decisions

**Attribution.**

`HYPOTHESIS.md:411` states

> What feeds the standing field is the matter's vibration

The owner's words at Notebook 6747–6748 include “i think” and a condition about the other constraints. The headline removes that uncertainty.

The recorded decision to change light's lane to the box diagonals is supported. The specific three-step winding around a body diagonal was a construction by the drafting assistant.

References include `HYPOTHESIS.md:274–275,711–712`, `WITHDRAWN.md:178` and `src/graphity/box_diagonals.py:3–4`.

The three-step path is geometrically possible. The propagation rules do not establish that light must follow it.

There is also a distance inconsistency at `STATE.md:146–147`.

| Quantity | Length in cube edges |
|---|---:|
| Three box-diagonal steps | $3\sqrt6=7.3485$ |
| Their advance along the body diagonal | $4\sqrt3=6.9282$ |
| Four face-diagonal steps | $4\sqrt2=5.6569$ |

The record compares the axial advance of the first path with the traveled length of the second. Both should use the same distance convention.

## 1.9 The incorrect interpretation of “both” survives

**Attribution.**

Brief, lines 516–517, and `sandbox/field_and_wave_math_look.py:6–8`.

The owner's “both” answered a question about two proposed causes of a link becoming longer.

The separate answer about equal clock and length shares was

> yes if this matches observations.

The drafting assistant judged that condition satisfied.

The corrected brief acknowledges the earlier mistake elsewhere, but the original interpretation remains in the question and script header.

## 1.10 The coordinate convention still needs qualification

**Convention. Exact.**

Brief, lines 389–393.

The passage states that in Schwarzschild coordinates only links pointing at the mass are longer.

For an oblique link at angle $\alpha$ to the radial direction, the first-order fractional change on a conventional static Schwarzschild slice is

$$
s=u\cos^2\alpha.
$$

Every link with a radial component is affected. Purely tangential links are unchanged at this order.

The interpretation of clock differences requires specified observers. Comparing radial distance with circumference requires a specified spatial slice. Dividing light's bending into a clock half and a spatial half also depends on the chosen mathematical description.

The revised statement about four coordinate freedoms affecting all ten entries is correct.

## 1.11 Preserving area does not exclude a lasting change in length

**Theory structure. Exact and published.**

Notebook, lines 6578–6583.

A stretch in one direction accompanied by an equal first-order contraction in another preserves area. It can leave the two individual lengths permanently changed.

Gravitational-wave memory is a published example of a lasting displacement following a passing wave.

Sources include [Sathyaprakash and Schutz, pp. 10–11](https://arxiv.org/pdf/0903.0338#page=10) and [Favata, The gravitational-wave memory effect](https://arxiv.org/abs/1003.3486).

The reasoning used to conclude that a wave leaves no length behind is therefore insufficient.

## 1.12 Three-face contraction count is wrong for both colors together

**Exact.**

Notebook, lines 5297–5299, and `sandbox/faces_at_once_look.py:97–118`.

The script tests the black corners alone.

Of the twenty choices of three faces, four fail for black and four different choices fail for white.

| Requirement | Passing combinations |
|---|---:|
| Black considered individually | 16 of 20 |
| White considered individually | 16 of 20 |
| Both colors simultaneously | **12 of 20** |

All combinations of four or five faces work for both colors under the tested contraction convention.

## 1.13 Integer inputs silently produce incorrect box lengths

**Code defect. Exact.**

References

- `src/graphity/box_diagonals.py:58–64`
- `src/graphity/diagonals.py:27`

Both functions allocate output arrays by inheriting their input data type.

I independently confirmed that

```python
bd.box_lengths(np.zeros((3, 6, 6, 6), dtype=int))
```

returns a flat box-diagonal length of **2**.

The correct length is

$$
\sqrt6=2.4494897428\ldots
$$

The integer arrays truncate the calculated values.

All 14 diagonal tests pass because they use floating-point inputs for these calculations.

This is a genuine implementation bug. Both functions should explicitly use floating-point output or reject integer input.

## 1.14 A near-rest coefficient is being called a top speed

**Exact.**

References include Brief, lines 53–58 and 222–225, `network_hand_mover_look.py:36–51`, and `STATE.md:516–517`.

For the plain network, expansion near zero wave number gives

$$
\omega^2=\theta^2+
\frac{\theta}{\tan\theta}\frac{L^2}{3}k^2+O(k^4).
$$

The arrow version uses $L^2/4$ in the corresponding term.

The coefficient describes how frequency changes near rest. The actual packet speed $d\omega/dk$ approaches zero there.

A maximum propagation speed requires examining the complete frequency relation.

The recorded 0.973 is a square root of a curvature ratio. It has been given a stronger physical meaning than the calculation establishes.

## 1.15 The bending correction contains an incorrect equality

**Exact.**

`network_bending_look.py:115–117` and Brief, line 114.

The record says B4c equals twice the measured light turn divided by the ray turn.

The saved output gives different values.

| Direction | Twice the ray comparison | B4c |
|---|---:|---:|
| First | 2.0030 | 2.0259 |
| Second | 2.0094 | 2.0323 |
| Third | 1.9554 | 2.0416 |

The calculations use different denominators. One uses a fitted direction and the other an accumulated gradient.

The factor of two is already assumed in the comparison. No independently falling object was included in this calculation.

## 1.16 Shell populations were mistaken for path lengths

**Exact.**

`sandbox/rulers_and_links_look.py:17–22,72–96`.

The stated counts of vertices at radius $r$ are correct.

However, all vertices in that shell have the same color on the two-color graph. Ordinary links do not directly join them to one another.

A path around the shell requires either two ordinary hops between successive shell points or another specified connection rule.

The relative comparison may survive after the convention is defined. The stated circumference was not measured by the calculation.

## 1.17 The release coefficient is derivable, with important limitations

**Exact and published.**

`network_release_look.py:40–96,153–222,275–307`.

The outside reviewer independently eliminated the directed link variables.

Let $C$ denote averaging over the twelve neighbors, $q_t$ the amount added per outgoing source link, and $s_t$ the sum arriving at a point.

The resulting recurrence is

$$
s_{t+1}=2Cs_t-s_{t-1}+12(Cq_t-q_{t-1}).
$$

The small-wave-number expansion gives

$$
1-C\simeq k^2/3.
$$

Accounting for the volume per point on one color gives the leading standing field

$$
\boxed{\frac{9q}{\pi r}}.
$$

The original sign was wrong. The positive coefficient can be derived independently of the measured output.

The reviewer extended the calculation without periodic returns to tick 175.

| Tick | Radius | Range of radius × standing level |
|---:|---:|---:|
| 72 | 10 | 2.86549–2.88100 |
| 72 | 50 | 2.96999–2.98332 |
| 175 | 10 | 2.86138–2.86381 |
| 175 | 50 | 2.86308–2.90464 |
| 175 | 80 | 2.86614–2.87439 |

The predicted leading coefficient is $9/\pi\approx2.86479$.

Replacing the point source with two half-strength sources at $x=\pm4$ produced a range of 3.05310–3.40126 at radius 10 and tick 175.

**The point-source approximation is supported.** Exact isotropy at every distance and independence from source shape are unsupported.

An additional limitation is that a finite periodic network receiving a nonzero total every tick cannot settle indefinitely. Its uniform component continues growing.

The third run's expectations have different meanings.

- C1 follows from the conservation of signed amplitudes by construction.
- C2 checks whether storage inside the box is changing appreciably during the selected window.
- C3 checks the remaining error and transients on seven radial links.

Conservation of the signed amplitudes does not independently establish conservation of physical energy.

The published scattering construction is closely related to [De Toro Arias and Vanneste, equations 29–31 and 36–38](https://arxiv.org/pdf/cond-mat/9808099#page=16), subject to the ordering of incoming ports and normalization. The published paper does not supply the complete gravity mechanism developed here.

## 1.18 The reason for the failed box-delay prediction is identifiable

**Exact.**

`sandbox/box_lane_delay_look.py:12–31,62–91`.

The reviewer independently reconstructed the relaxed field and the competing shortest routes.

| Offset | Mean x-edge change on body path | Mean x-edge change on box path | Delay ratio |
|---:|---:|---:|---:|
| 0 | 0.0238564 | 0.0506261 | 4.245 |
| 1 | 0.00830514 | 0.0148968 | 3.584 |
| 2 | 0.00126711 | 0.00388211 | 6.123 |

The body-diagonal route can move two transverse steps away before returning. The comparable two-step box route can move only one away.

The box route therefore samples a stronger field while already having twice the first-order sensitivity to x-direction stretching.

At the last offset, two contributions to the body route are even negative. That makes its total delay small and the ratio particularly large.

The failed guess of a factor between one and three has a geometric explanation. No additional gravitational interaction is needed to explain that particular discrepancy.

## 1.19 Additional contradictions and overstatements

The review identified the following remaining conflicts.

| Reference | Problem |
|---|---|
| `HYPOTHESIS.md:313–315,388`, Brief 478–479 | A dark photon is identified with gravity's wave, while the release is described as taking no energy away. Specify whether the latter applies only to the steady field. |
| `HYPOTHESIS.md:316,373–374,451–456,737,792–793` | One tick per link, time proportional to length, and the added clock contribution coexist without a complete definition of whose clock measures each tick. |
| `HYPOTHESIS.md:778–779` | “The rule those lengths follow is not yet defined” needs to distinguish the adopted continuum equations from the missing lattice update. |
| `STATE.md:376` | The rough-change example still transmits approximately 83%, despite language suggesting the mover cannot get through. |
| Notebook 5784 | The 594-tick comparison is described as measured. It comes from an assumed arithmetic target. |
| Notebook 5883–5891 | Absence of contact is taken to establish fixed wiring. Fixed adjacency remains an additional assumption. |
| Notebook 6219 | The claim that no arrow fall has been run conflicts with the preceding arrow-fall calculation. |
| Notebook 5420–5423 | Rough mixtures were dismissed using absence of measured reflection without a quantitative observational limit. |
| Notebook 5514–5521,5538–5540 | Geometric counts were extended into statements about particle creation and rejection of larger blocks. Those physical processes were not modeled. |

The review found no evidence that an opposite kind was removed from the definitions of curl, anti-curl, twist or the two colors.

---

# 2. Things probably wrong or less established than the record suggests

## 2.1 Review of every requested calculation

The following table summarizes the independent code and saved-output review. Each script is under `sandbox/` unless otherwise indicated.

| Calculation | What the evidence supports | Important limitation |
|---|---|---|
| `block_contents_look.py` | Block counts and tested rotations | Some expectations followed scratch counts. Particle production is outside the calculation. |
| `faces_at_once_look.py` | The tested contraction operations | The three-face simultaneous count needs correction. The second contraction was imposed. |
| `light_on_box_look.py` | Reachability, a possible winding and the tested periodic wave speed | The winding is one available path. Its selection by a photon is untested. |
| `rulers_and_links_look.py` | Shell populations | No operational circumference, ruler or clock was built. |
| `compact_no_touch_look.py` | The chosen back-turn affects beat and fall | The square-root dependence was selected to produce the desired factor of two. |
| `which_links_longer_look.py` | The displacement example gives radial and tangential changes of opposite signs | Cancellation is first order. The $1/r$ contribution is inserted. |
| `longer_segment_look.py` | The reported smooth and fine-line behavior in the tested settings | Packet definition, ramp, duration and references changed between runs. Several failed expectations remain relevant. |
| `speed_by_length_look.py` | The restricted matrix identities | The universal speed statement requires additional assumptions. |
| `time_by_length_checks_look.py` | The counter rule exposes the missing equality assumption | Some delay comparisons are direct arithmetic consequences. |
| `network_of_links_look.py` | Frequency relation and isotropic long-wave behavior on the symmetric step sets | N4 missed its box tolerance. Only faces were simulated with unequal times. |
| `network_release_look.py` | The leading $9/(\pi r)$ coefficient and radial spreading | The sign was corrected, earlier decay tests failed, and finite-time and source-shape effects matter. |
| `network_slowness_look.py` | Layer reduction and selected delay experiments | Angle gradients and timing assumptions were prescribed. The staircase failure matters. |
| `network_strain_look.py` | Directional differences under the tested strain | The physical ruler remains undefined. Y5's tolerance was widened. |
| `network_still_patterns_look.py` | Explicit examples of stationary flows | Special seeded patterns do not establish stability for every ring. |
| `network_ring_backturn_look.py` | Leakage with unequal delays and a back-turn | The reported unequal-delay case is specific, and its numerical result was known beforehand. |
| `network_loop_look.py` | A mover falls toward the imposed slow region | Frozen scalar field, selected coupling, clipped core and reused packet information limit independence. |
| `network_bending_look.py` | Bending toward the source approximately follows the numerical rays | The last comparison changes its denominator. The comparison mover is absent. |
| `network_arrow_look.py` | Directional dependence of the tested arrow rule | Its failure does not exclude other arrow rules. |
| `network_hand_look.py` | Two crosswise long-wave modes at $L/2$ for the sampled sets | The G8 measurement window excludes its target. Several conclusions concern only sampled directions. |
| `network_hand_block_look.py` | The tested axial sheets preserve hand | The box ratio misses its expectation. No oblique localized packet was tested. |
| `network_hand_mover_look.py` | Rest frequencies and near-rest dispersion | The stated top speed is a curvature coefficient. |
| `network_hand_fall_look.py` | Fall ratios of 0.9987 and 0.9961 under controlled axial gradients | These do not establish a general three-dimensional source-driven fall. |
| `network_squeeze_look.py` | The added steps can remove leading directional dependence at the derived weight | Slower modes remain. The numerical optimization reused its search directions. |
| `field_and_wave_math_look.py` | Local inversion, plane-wave projection and tidal invariance | No matter source, collapsing cube or propagating gravitational network was simulated. |
| `box_lane_delay_look.py` | Directional weighting, uniform scaling and the reported failed halo prediction | Uses the earlier edge-based control and route-dependent sampling. |
| `shared_link_look.py` | Constant-clock obstruction and convergence for smooth static inputs | The combined midpoint and tidal calculation fails exact coordinate invariance. |

## 2.2 The box geometry is predominantly sound

The following checks succeeded independently for floating-point inputs.

- All 24 signed permutations of $(1,1,2)$.
- Preservation of color.
- Reachability of an entire color on the tested even torus.
- The lower corner $p+\min(s,0)$.
- Selection of the correct long axis.
- Selection of the neighboring cube using the negative array roll.
- The first-order edge contributions.
- The flat directional speeds.
- The recently added independent eight-corner test.

The new corner test detects a deliberately introduced common one-cell shift.

Two modeling assumptions remain. Averaging the short sides and assigning all four diagonals of a distorted box a common length assumes a rectangular description that discards shear.

The networkx comparison checks the shortest-path algorithm against another implementation using the same geometry functions. It cannot independently certify those geometry functions.

## 2.3 What the three gravitational references actually establish

### Sathyaprakash and Schutz

**Published and exact.**

[Section 2.4, equations 1–2 and the following projection](https://arxiv.org/pdf/0903.0338#page=11) supports the leading far-field quadrupole approximation.

For an isolated, slowly moving source,

$$
h^{TT}_{ij}=
\frac{2G}{c^4r}
\ddot I^{TT}_{ij}(t-r/c).
$$

The superscript TT means the part perpendicular to travel with its remaining trace removed.

A link's fractional length change is

$$
s_n=\frac12h^{TT}_{ij}n_i n_j.
$$

The corrected factor $G/(c^4r)$ for the link share is right.

[Equation 14](https://arxiv.org/pdf/0903.0338#page=14) concerns the energy flux of the radiative transverse strain. It does not establish that every changing coordinate entry carries energy.

The useful physical distinction is that a standing exterior field is compatible with this theory. Uniform motion and spherically symmetric swelling do not create the leading gravitational radiation described by that quadrupole formula.

The newer wording about masses being “shaken” remains too broad.

### Will and the solar-system tests

**Published and exact.**

For a weak, nearly spherical source with negligible stresses,

$$
u=\frac{GM}{c^2r},
\qquad
h_{00}=2u,
\qquad
h_{ij}=2u\delta_{ij}.
$$

The predicted acceleration is

$$
c^2\nabla u=-\frac{GM}{r^3}\mathbf r.
$$

For light, the first-order travel-time integrand is $1+2u$. The integrated bending is

$$
\frac{4GM}{bc^2}
$$

for impact parameter $b$.

The clock and spatial contributions are equal in the stated isotropic coordinates.

[Will, sections 4.1.1–4.1.2](https://arxiv.org/pdf/1403.7377#page=40) supports the solar bending calculation and Cassini comparison. Cassini obtained

$$
\gamma-1=(2.1\pm2.3)\times10^{-5}.
$$

That supports the equal-shares interpretation within the comparison framework.

[Will, section 4.4.1](https://arxiv.org/pdf/1403.7377#page=49) supports the four Gravity Probe B gyroscopes and approximately 20% precision for frame dragging. It also discusses other tests.

The measurement concerns precession around a spinning source. It does not independently establish the three directional crossing numbers.

### GW170814

**Published.**

[GW170814, section VII](https://arxiv.org/pdf/1709.09660#page=7) supports evidence ratios exceeding 200 against the examined pure-vector hypothesis and 1000 against the pure-scalar hypothesis.

These are comparisons between particular pure-polarization models.

The paper does not establish a general upper limit on every mixture, and it does not verify the proposed network's mechanism.

Separately, [GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) gives strong observational constraints on the relative propagation speeds of gravitational and electromagnetic signals.

Those measurements present a serious problem for proposed universal speed discrepancies of several percent.

They do not individually test every possible direction, wavelength or additional lattice mode.

## 2.4 The owner's questions and the recorded answers

The reviewer found recorded answers to most of the questions in the reviewed period, including the geometry, public repository, comparisons, searches, block variants, speed, clocks, rulers, journal choices, observations and requested mathematics.

The following remain incomplete or unsupported.

- Notebook 5256–5257 requests a line-by-line explanation of a comment. The reviewer could not locate the promised complete explanation.
- Notebook 6312 requests updated proposed wording. The corresponding wording could not be identified in the record.
- Notebook 6415 asks whether anyone is using the proposed idea. The answer addresses the phrase “dark light” and ordinary gravitational strain. The specific transport-of-length mechanism was not covered adequately by that search.
- The five-face question at Notebook 5275 is answered for a contraction of points. The physical time sequence remains unspecified.

Several objections labeled as measurements actually concern choices of mathematical representation or particular assistant-built examples.

The record dismisses larger blocks, rough mixtures, generic corkscrews and certain one-tick lanes too broadly.

## 2.5 Prior work and the nearest published models

The three prior-work notes document useful bounded searches.

The independent review found additional relevant published mathematics.

| Part of the proposal | Closely related published work | Relevance |
|---|---|---|
| Delay network and local scattering | [De Toro Arias and Vanneste](https://arxiv.org/pdf/cond-mat/9808099#page=16) | Closely related local wave scattering rule |
| Two-eigenvalue network update | [Quantum walks driven by quantum coins with two multiple eigenvalues, Theorem 5.4](https://arxiv.org/pdf/2110.00716#page=21) | Gives an independent spectral route to the frequency relation |
| Isotropic quantum walks | [D'Ariano and Perinotti](https://arxiv.org/pdf/1306.1934#page=16) and [D'Ariano, Erba and Perinotti](https://arxiv.org/abs/1708.00826) | Establish restrictions under particular dimensionality and isotropy assumptions |
| Shared lengths representing geometry | [Hamber, weak-field lattice expansion](https://arxiv.org/pdf/0901.0964#page=34) | Directly relevant to the connection between lattice lengths and metric variables |
| Weak-gravity field and radiation | [Carroll, chapter 6](https://ned.ipac.caltech.edu/level5/March01/Carroll3/Carroll6.html) | Supplies the continuous equations and coordinate constraints |

The Hamber reference is particularly relevant to the present stage of the hypothesis. It addresses geometric information stored in shared lengths and the constraints imposed by a lattice subdivision.

The quantum-walk classification papers have important restrictions. Their conclusions cannot automatically be extended to arbitrary four-component rules or to rules with unequal microscopic behavior and an isotropic long-wave limit.

The reviewer searched for face-centered cubic and cuboctahedral unitary quantum walks, diagonal two-polarization transmission-line nodes, D3Q24 and quantum-walk spectral mapping. No verified closer match to the complete four-component proposal was identified in those searches.

## 2.6 Rules 2, 13, 17 and 19

**Rule 2 — reproduce before extending.**

The record acknowledges that the published delay-network paper was identified after the calculation. A related speed fraction and frequency equation are reproduced, but the review found no identified published numerical benchmark reproduced before interpretation on that code.

**Rule 13 — close numbers.**

The square-root back-turn, three-to-four timing comparison, squeeze weight and near-unity fall ratios remain exploratory. The new squeeze derivation substantially improves the mathematical case for that weight. It does not provide an independent physical selection mechanism.

**Rule 17 — one fact, one home.**

The repetition of conclusions across the hypothesis, state, notebook, log and brief has already caused several contradictions. The corrections have reduced this problem without eliminating it.

**Rule 19 — exact look before memory.**

The recent sourcing corrections improve compliance. Several statements concerning topology, material rulers, wave interaction, energy and prior work remain incompletely established.

## 2.7 Comparison with the earlier audits

The reviewer examined all 52 numbered findings across the two December 23 reports, December 24 audit and subsequent review of that audit.

### December 23 — first audit

| Finding | Independent assessment |
|---:|---|
| 1 | Agree. The demonstrated triangle leaks. Universal leakage remains unproved. |
| 2 | Agree. The ruler definition changes the result. |
| 3 | Agree. The held scalar raises the withdrawn carrier issue. |
| 4 | Agree. Both departures are now documented. |
| 5 | Agree. The question mark has been preserved. |
| 6 | Agree. The quotation is restored. The sampling inference remains excessive. |
| 7 | Agree. The frozen level is now disclosed. |
| 8 | Agree with the symmetry condition. The response subsequently generalized it too far. |
| 9 | Agree at first order. |
| 10 | Agree that the original causal explanation was unproved. Width remains a possible contributor. |
| 11 | Agree on reduced independence. The original timing of the Y5 tolerance change cannot be established. |
| 12 | Agree. Color membership and energy sensitivity are distinct. |
| 13 | Agree. Six outward white face diagonals were omitted. |
| 14 | Agree on rounding and naming, with incomplete access to the original printed values. |
| 15 | Agree within the searched delay-network scope. |
| 16 | Agree. The stale quotation survives. |
| 17 | Agree. The definition box is useful. |
| 18 | Agree. Missing scratch artifacts limit reproduction. |
| 19 | Agree on distinguishing construction identities from physical tests. Implementation checks still have value. |

### December 23 — second audit

| Finding | Independent assessment |
|---:|---|
| 1 | Agree. G8 excludes its target. |
| 2 | Agree about the constructed half and reused data. Disagree with the claimed numerical equality for B4c. |
| 3 | Agree about the missing curvature factor. The 2.14 figure is an estimate. |
| 4 | Agree that finite bandwidth is plausible. The auditor's precise averaging calculation was unavailable. |
| 5 | Agree. The labels and missing C5/C6 checks remain relevant. |
| 6 | Agree. Width can explain the large change without accounting for every remaining discrepancy. |
| 7 | Agree. The earlier mistake is now identified. |
| 8 | Agree on the distinct discrepancies. Their cause remains partially checked. |
| 9 | Agree on the dependence of several tests. Disagree with the stated limiting group velocity, which approaches zero. |
| 10 | Agree on the distinction between controls and restoration of a withdrawn rule. |

### December 24 — original audit

| Finding | Independent assessment |
|---:|---|
| 1 | Agree on the original source error. The corrected normalization still needs work. |
| 2 | Agree on the length factor and transverse projection. |
| 3 | Agree on the unresolved sign conflict. The exterior formula should not be extended to the center. |
| 4 | Agree. “Both” answered a different question. |
| 5 | Agree. Gyroscope precession provides indirect evidence. |
| 6 | Agree on the missing convention. Disagree with the original “four of the ten” wording. |
| 7 | Agree. Copying the clock onto links does not settle the withdrawn-field issue. |
| 8 | Agree that W1 and W3 contain no sources. Conservation alone does not exhaust the owner's meaning of mass changing. |
| 9 | Agree. The clock term adds to the earlier timing assumption. |
| 10 | Agree. The calculations cover selected relations. |
| 11 | Agree. The subsequent corrections improve sourcing. |
| 12 | Agree. Eight plus one is nine. |
| 13 | Agree. The proposal label is now dated. |
| 14 | Agree on test weaknesses. The new corner test helps. Integer inputs reveal a further defect. |
| 15 | Agree on identities. Matrix rank remains a useful mathematical check. |
| 16 | Agree. P1's normalization is now specified. |
| 17 | Agree. The identification remains an interpretation. |
| 18 | Agree. Multiple full accounts remain. |
| 19 | Agree that repository workflow evidence is absent. The historical remote check cannot be confirmed. |

### Subsequent review of the December 24 audit

| Finding | Independent assessment |
|---:|---|
| 1 | Agree. The midpoint response is a useful smooth-field approximation, with the newly demonstrated coordinate artifact. |
| 2 | Agree. Four free coordinate functions can change all ten components. |
| 3 | Agree. Breaking the condition does not necessarily produce a transverse swell. |
| 4 | Agree. The correction should specify a changing projected quadrupole. |

The earlier audits missed the integer-input defect, simultaneous three-face count, incorrect B4c equality, maximum-speed inference, inconsistent source normalizations, finite-spacing coordinate artifact and geometric explanation of the box-delay ratios.

They also missed the independent derivation of the squeeze weight.

---

# 3. Statements that could not be checked

The reviewer could not independently establish the following.

- The complete original conversations or precisely which later corrections were shown to the owner.
- The historical order of every scratch calculation relative to its written expectation.
- The external story revisions and original unpublished wording.
- Historical GitHub checks and earlier local suite counts.
- Several unretained scratch experiments involving ringing, packet width and prior searches.
- Every original historical attribution concerning topology, crystals and gravitational research.

The [Zenodo statistics documentation](https://zenodo.org/help/statistics) supports filtering identified robots and grouping unique downloads by visitor within the specified period. The individual record and historical download totals could not be independently retrieved. The counts cannot establish how many distinct humans read the work.

The [EPJ Plus submission guidelines](https://link.springer.com/journal/13360/submission-guidelines) and [Springer Nature preprint policy](https://support.springernature.com/en/support/solutions/articles/6000258807-preprints) support several recorded submission statements. A blanket promise of zero publication cost was not independently established.

The claim that most ordinary matter's mass is simply energy of internal motion is an oversimplification. [Yang and collaborators](https://arxiv.org/abs/1710.09011) distinguish quark energy, gluon field energy, quark masses and trace contributions. This evidence does not establish matter's vibration as a mechanism maintaining a gravitational field.

**Independent suite verification completed after the blind review:** `3c785ba` produced exactly the recorded 1,537 passing tests, 74 skips and one expected failure in 791 seconds. Seven warnings were emitted, including six overflow warnings in `scripts/observer_window.py:63`. The additional working-copy midpoint changes were outside that exported commit.

---

# 4. The three most important things the owner should know

## First — the six diagonal lengths really can represent the local geometry

The six-to-six mapping is mathematically sound.

The face diagonals can encode all six independent entries of a local spatial stretch table. That is an established piece of the proposed representation.

The present difficulty is making neighboring points share those lengths consistently while preserving the gravitational equations.

This is now a concrete mathematical and software-engineering problem.

## Second — there is a decisive new test for the web

The midpoint approach successfully approximates the prescribed static examples. It also produces a measurable numerical artifact when given a purely artificial change in coordinates.

That provides a useful failure with a known correct answer of zero.

The next version of the web can be evaluated against that answer before attempting a large simulation.

## Third — the squeeze weight deserves further investigation

The value near 0.5766 now has an equation explaining its appearance.

That is the strongest new constructive result of this review.

It identifies a precise relationship between the additional step geometry and direction-independent propagation in the long-wave limit.

The next question is whether that same relationship can emerge from the proposed physical structure while preserving the required speed, eliminating unwanted responses and avoiding another fitted parameter.

---

# 5. What should be run next, cheapest first

| Priority | Calculation | What would count against the implementation |
|---:|---|---|
| 1 | Zero-tide coordinate wave through actual shared-link reconstruction | A physical response persisting under refinement, or any nonzero response if exact equivalence is required |
| 2 | Integer-zero box grid and independent random box-corner tests | Incorrect flat lengths, missed wraparound or incorrect axis selection |
| 3 | Enumerate three-face contractions for both colors | Failure to reproduce the simultaneous count of 12 |
| 4 | Use the algebraically fixed squeeze weight on previously unused directions and wavelengths | Persistent directional dependence in the limiting speed, unwanted polarization or disagreement with the light rule |
| 5 | Reproduce an identified published scattering benchmark | Failure to match the published equation or numerical result under the same assumptions |
| 6 | Vary release shape, distance, duration and boundary size independently | A persistent departure from the derived far-field coefficient or expected gradient |
| 7 | Combine a live source, evolving links, independent light packet and independent falling packet | Wrong sign, unequal limiting propagation speeds, inconsistent delay and fall, or a persistent unwanted polarization |

The first calculation has already been performed during this review for four wavelengths. It rejects exact equivalence of the present midpoint method combined with the continuous tidal calculation.

The fourth calculation has also been partially completed. The independently determined weight passes the first-order directional check on 137 additional directions.

Neither calculation has been registered or promoted as a repository result.

---

# 6. What was unclear or potentially leading in the handoff

The handoff was sufficiently detailed to support a meaningful outside review.

Four aspects need attention for future blind reviews.

1. The seven-commit review boundary and the changing working copy differed. The new shared-link calculation was absent from the original script list.
2. Some mandatory first readings contain earlier conclusions. The reviewer could avoid the previous audit reports, but the repository's current descriptions inevitably reveal some interpretations.
3. The phrase “the mathematics she agreed to” presupposes a scope of agreement that the review was itself asked to establish.
4. The statement that all reruns create newly numbered outputs is inaccurate for `network_squeeze_look.py:455–458`, which refuses an existing run-five output. A clean clone also lacks some saved matrices used by other calculations.

The reviewer did not read the earlier December 23 outside review report. The same-family audits were examined at the end of the independent review.

---

## Overall assessment

The proposed web now has several mathematically established components and a more precise set of unresolved problems.

| Component | Assessment |
|---|---|
| Six face-diagonal lengths encoding local spatial geometry | Established algebraically |
| Box-diagonal geometry with floating-point inputs | Supported |
| Leading $9/(\pi r)$ standing-level coefficient | Independently derived |
| Direction-independent leading squeeze speed at the special weight | Independently derived and numerically verified |
| Shared-link representation of a smooth static field | Supported as an approximation |
| Exact preservation of coordinate invariance by the current midpoint readout | **Failed** |
| Common physical propagation speed for light and gravity | Unresolved |
| Derivation of the ten-number equations from collapsing cubes | Unresolved |
| Independent gravitational prediction from the complete web | Unresolved |

**The best next investment is the shared-link coordinate test alongside the newly derived squeeze-weight equation.** Both now have explicit mathematical targets, inexpensive implementations and clear failure conditions.

The repository remains unchanged by this review, in accordance with the handoff.
