# Reading note: the published discrete rules that carry light, read in the body and run in their own math (27 December 2026)

CLAUDE.md rules 1, 2, 13, 16, 19 and 23. A companion to
`2026-12-23_prior_work_arrow_node_on_diagonals.md`, which found these neighbors; this note reads their
dispersion (how the speed of a wave depends on its length and direction) and runs it.

**Why it was written.** The outside review of 27 December 2026 (its section 2.11) named nearer published models,
and its section 1.1 found that our candidate arrow rule stalls at a wave of 7.008 cube edges along a cube's long
diagonal on the box web. Her instruction of the same day: "Please read the nearest published, incorporating their
approach, math, models, and analogies where possible. If they do not align with what we are seeing, explain
where. I would like to lean on their definitions and work where possible and come back to our own ideas
afterward."

**Date:** 27 December 2026 (UTC). **Who read:** an assistant agent (Claude). Every reading and inference of ours
below is ours, unverified by any physicist. Outside work is a target, not a confirmation, and a close number is
not a result (rule 13).

**Labels:** **[body]** read in the source's own text (arXiv TeX source, or the text layer of a PDF), with a
locator; **[abstract]** abstract or listing only; **[general]** general knowledge, to verify; **[ours]** our
inference or arithmetic. Objections carry their kind: *convention*, *measurement*, *theory's structure*.

**The look:** `sandbox/neighbors_discrete_light_look.py`, expectations written in its header before computing;
outputs `sandbox/out/neighbors_discrete_light_look_run1.txt` and `_run2.txt` (run 2 mends a slip of ours in one
check and adds one line; its header says what). A look: it can kill, it cannot crown.

## The answer first

1. **Yes, the published rules also stop and reverse short waves, and the place is ordinary: between 2 and 3
   links.** The published arrow rule on cube edges (the symmetrical condensed node, which is our rule on the cube
   web) has a printed closed formula for its beat, and by that formula a packet along a cube's long diagonal
   stops at a wave of 4/√3 = 2.309 cube edges and runs backward below it. **[body]** for the formula, **[ours]**
   for the stall read from it; our code reproduces the formula to rounding. Our rule on the box web stops at
   2.64, 2.74 and 2.86 links along a cube edge, a face diagonal and the long diagonal. **[ours]** A box link is
   √6 = 2.449 cube edges long, and that length, not anything about the long diagonal, is what puts the stall
   near 7 cube edges.
2. **They call it a defect or a prediction, depending on the school.** The engineers call the waves past the stall
   "spurious (parasitic) propagating modes", "the most troublesome", and take ten links a wave as their
   benchmark. **[body]** The
   quantum-automaton school calls the dependence of light's speed on its wave length a prediction of a grid at
   the Planck length, to be tested on the arrival times of distant bursts. **[body]**
3. **At her winding's advance, a wave of 4√3 = 6.928 cube edges, every published rule sends a packet forward in
   all three directions** (77 % to 113 % of its own long-wave speed), and so does **our own rule on the cube, face
   and long-diagonal webs** (84 % to 100 %). Only our rule **on the box web** fails there (50 %, 45 % and −71 %). **[ours]**
   So the finding of 27 December is about the box web's long links, not about the arrow rule as such.
4. **What does not line up with her picture:** none of the published rules steps along box diagonals (1,1,2).
   They step along cube edges (engineering), face diagonals (one fluid-style model) or the cube's long diagonal
   (1,1,1) (the quantum automata). *Theory's structure* (theirs); no measurement is involved.
5. **A relation we did not expect, exact:** two ticks of the published cube-edge rule have exactly the
   even-handed blend of the beats of the right-handed and the left-handed published long-diagonal rule for
   light: cos(2 beat_cube) = [cos(beat_right) + cos(beat_left)] / 2 at every wave number. **[ours]**, to
   rounding on 2,000 random wave numbers; not stated in either source; whether it is in print elsewhere was not
   searched.

## The rules side by side, in her objects

Every rule is put on the same whole-number points, a cube edge = 1, a tick = one tick of that rule. That mapping
is a *convention*; the fair comparison is each rule against its own long-wave speed.

| Rule | Steps in one tick | What is kept | Long-wave speed | Handed? | Source |
|---|---|---|---|---|---|
| Symmetrical condensed node (SCN) | the 6 cube edges | an arrow across each link, each way: 12 numbers a point | 1/2 link a tick | no | Johns 1987; dispersion: Trenkic 1995, eq. (7.22) **[body]** |
| Lattice Boltzmann for Maxwell | the 12 face diagonals (and rest) | 4 numbers a step and 2 at rest: 50 a point | 1/2 link a tick (1/√2 cube edge) | not analyzed | Mendoza and Muñoz 2010 **[body]** |
| Weyl automaton, and light as a pair | the 8 long diagonals (1,1,1) | 2 numbers a point; light is a pair of two such fields | 1/√3 link a tick (1 cube edge) | yes | D'Ariano and Perinotti 2014; Bisio, D'Ariano and Perinotti 2016 **[body]** |
| Boson walk | 8 long diagonals, 12 face diagonals, 2 of the 6 cube edges | 3 numbers a point (6 for both hands) | 1 cube edge a tick | yes | Mlodinow and Brun 2021; Brun and Mlodinow 2025 **[body]** |
| Ours, the candidate arrow rule | cube, face, long-diagonal (1,1,1) or box (1,1,2) web | an arrow across each link, each way: 12, 24, 16 or 48 numbers | 1/2 link a tick | no | `graphity.arrow_web` **[ours]** |

"Handed" means the rule treats a right-hand twist and a left-hand twist differently. It decides how the slowing
begins for long waves: in proportion to the wave number for the handed rules, as its square for the others
(the look, E7: powers 1.04 and 0.96 against 2.01 to 2.03). **[ours]**

## 1. The symmetrical condensed node: its printed dispersion (our cube-edge rule)

**Source.** V. Trenkić, *The Development and Characterization of Advanced Nodes for the TLM Method*, PhD thesis,
University of Nottingham, November 1995 (open repository, eprints.nottingham.ac.uk/12113). **[body]** Chapter 7,
sections 7.1 to 7.3 (thesis pages 102 to 114), and chapter 8, sections 8.2 to 8.3 (pages 145 to 151), text layer
of the PDF. It reports the work of Nielsen and Hoefer (1991, 1993) and of Krumpholz and Russer (1994), which we
could not reach (journal access); Johns 1987 itself is still an abstract to us.

**Theirs.** The mesh: nodes a distance Δl apart on a cubic grid, joined by transmission lines; a pulse takes one
tick Δt from node to node; 12 numbers a node (two polarizations on each of six lines). One tick is the scattering
table S followed by the hand-over P, and the beats are the solutions of det(PS − e^{jθ}) = 0, θ = ωΔt (eq. 7.4).
For the 12-port node the closed form is

> 4 cos²(ωΔt) = cos χ cos η + cos η cos ξ + cos ξ cos χ + 1, with χ = k_xΔl, η = k_yΔl, ξ = k_zΔl (eq. 7.22),

"also derived in" Krumpholz and Russer. Of the twelve solutions, two are still (ω = 0), two flip every tick
(ωΔt = π), and eight travel. Long waves: (2ωΔt/Δl)² = k² (eq. 7.23), speed Δl/(2Δt). Along an axis
cos²(ωΔt) = cos²(kΔl/2) (eq. 7.28): "physical modes propagate with velocity Δl/(2Δt) at all frequencies, hence
without dispersion, as noticed by Johns". Along the main space diagonal 4 cos²(ωΔt) = 3 cos²(k_xΔl) + 1, and
"only the low frequency solutions with low wave numbers (that is k_xΔl < π/2) ... correspond to physical
propagating modes"; the rest "represent spurious (parasitic) propagating modes", which "cannot easily be
suppressed" and travel at the same speed as the physical ones. The physical branch is "almost indistinguishable"
from the straight line for k_xΔl < π/4, "i.e. for a discretization of five nodes per wavelength"; the benchmark
used throughout is ten (Δl/λ = 0.1). The error grows as the square of Δl/λ and "maximum error occurs for
propagation along the main space diagonal [1,1,1]" (page 151).

**In her objects.** Cube-edge steps; an arrow across each link in each direction; half a link a tick; exact along
a cube edge at every wave length; worst along the cube's long diagonal, where a packet stops at a wave of
4/√3 = 2.309 cube edges (k_xΔl = π/2, beat π/3) and goes backward below it. **[ours]**, read from eq. (7.22);
the thesis draws the branch (its Figure 7.1) and names the far half spurious, it does not say "stops".

**Checked (rule 2).** Our tick on the cube web has exactly these beats: on 200 random wave numbers eight beats
satisfy eq. (7.22) to 1.8 × 10⁻¹⁵ and the other four are 0 or π; the followed packet speed along a cube edge is
0.500000 at all nine wave lengths; the followed pair stalls along (1,1,1) at 2.3094 cube edges (E0a, E6). So
"our rule on cube edges is the published node" now rests on the printed dispersion as well as on the printed
table.

**Lean on.** The formula itself; the names "physical" and "spurious"; the rule of thumb (five links a wave to be
close, ten to be safe); the fact that the long diagonal is the worst direction; the method (det(PS − e^{jθ}) = 0
is what `arrow_web._modes` solves).

**Does not line up.** (a) It is a numerical method, and its authors treat every departure from Maxwell as error
to be made small, not as physics. *Theory's structure.* (b) Her shortest wave has three steps a turn, 2.83 box
links a wave: by this literature's own standard that is far below what such a rule resolves. *Theory's
structure*; it is why T116 held at 16 to 32 cube edges and the stall appears near 7.

## 2. Mendoza and Muñoz: Maxwell on the face diagonals

**Source.** M. Mendoza and J. D. Muñoz, "Three dimensional lattice-Boltzmann model for electrodynamics",
arXiv:0806.2678v2 (Phys. Rev. E 82, 056708, 2010, to verify). **[body]** Section 2 and the conclusions, TeX
source. The follow-up by Rubiano Murcia and others, arXiv:2309.08068, was searched for the word "dispersion"
only.

**Theirs.** A cubic grid with "13 velocity vectors per cell": the 12 face diagonals, of "magnitude √2", and rest.
Each moving vector carries four numbers (two for the electric and two for the magnetic part), "50 density
functions" a cell. Fields are sums: D = Σ f e, B = Σ f b, with e and b at right angles to the step. The update is
relaxation to an equilibrium with relaxation time 1/2. "c = 1/√2 in normalized lattice units", so "the
Courant-Fredericks-Levy criterion is automatically fulfilled". Tested against five benchmarks "with errors
between 1 % and 3 %".

**In her objects.** Face-diagonal steps; light at half a link a tick, the same as ours on the face web.

**Lean on.** That face-diagonal steps with crosswise arrows give Maxwell at half a link a tick is in print, with
benchmarks. Their reading of the step as the direction of the energy flow (the Poynting vector).

**Does not line up.** (a) No dispersion relation, no short-wave analysis: the paper cannot say where its rule
stalls. Ours on the face web stalls at 3.55, 3.74 and 3.80 cube edges (2.5 to 2.7 links) along the three
directions. **[ours]** (b) With relaxation time 1/2 the update replaces what arrived by twice the equilibrium
less itself; whether that is entry for entry our face-web table was not checked here (the 23 December note says
one polarization a step; this reading finds four numbers a step). **To verify.**

## 3. The Weyl automaton and light as a pair (D'Ariano's group)

**Sources.** G. M. D'Ariano and P. Perinotti, "Derivation of the Dirac equation from principles of information
processing", arXiv:1306.1934 (Phys. Rev. A 90, 062106, 2014). **[body]** Sections III, IV and VII, TeX source.
A. Bisio, G. M. D'Ariano and P. Perinotti, "Quantum cellular automaton theory of light", arXiv:1407.6928 (Annals
of Physics 2016, to verify). **[body]** All sections but the two appendices, TeX source.

**Theirs.** Ask for a rule that is lossless (unitary), linear, local, the same everywhere, and with no preferred
direction among its neighbors. With two numbers a point, of the three lattices they consider (6, 8 or 12
neighbors) "the only lattice that has a nontrivial set of transition matrices giving a unitary automaton is the
BCC lattice": the 8 hops (±1, ±1, ±1). There are two such rules, A⁺ and A⁻, mirror images of each other, each
given as eight printed 2 by 2 hop tables. Their beat is

> ω = arccos(c_x c_y c_z ∓ s_x s_y s_z), c_α = cos(k_α/√3), s_α = sin(k_α/√3).

Units: "l_P as half of the side of the conventional BCC cell, and t_P as the time of a single automaton step", so
the cube edge here is their Planck length and their k is √3 times radians a cube edge. Long waves obey Weyl's
equation at c = l_P/t_P, which is "slower than the causal speed" of one site a tick "by a factor √3"; faster
packets are possible, "bounded by √3c". Light (the 2016 paper): take two such fields, one with the table and one
with its complex conjugate; the pair with total wave number k and each member near k/2 turns like a 3-arrow
about the axis 2n(k/2), which gives "modified Maxwell's equations" with

> ω(k) = 2 |n_{k/2}| = 2 arccos(c_x c_y c_z ± s_x s_y s_z) at half angles (their modified dispersion relation).

Consequences they draw (section "Phenomenological analysis"): a speed that depends on the wave number,
c∓(k) ≈ 1 ± 3 k_x k_y k_z/|k|² ≈ 1 ± k/√3 along (1,1,1), "not isotropic and can be superluminal, though uniformly
bounded"; the wave is "no longer exactly transverse" (a tilt of about 2k); and the photon, being a pair, cannot be
packed without limit (far beyond any laser). Only the first is said to be testable, on "arrival times of pulses
originated at cosmological distances", which "are now approaching a sufficient sensitivity". **No numerical
bound is given in the paper.** The observations it cites (Abdo and others 2009; Vasileiou and others 2013) put
the scale of a linear dependence at or above the Planck energy. **[general]**, to verify.

**In her objects.** Steps along the cube's long diagonal only; two numbers at a point, nothing on the links; one
cube edge a tick for long waves; a right-handed and a left-handed rule; light is not a thing in itself but a pair.

**Checked (rule 2).** The eight printed tables with ζ = (1 ± i)/4 give a lossless matrix at every wave number
with exactly the printed beat (E0b). Three things in print did not come back as printed. **[ours]** (i) The
Fourier form carries an extra factor 1/4 with which it cannot be lossless: a misprint. (ii) The printed product
form e^{−i k_xσ_x/√3} e^{∓i k_yσ_y/√3} e^{−i k_zσ_z/√3} is the tables' matrix only after relabeling the two
numbers (σ_y on both sides): the same rule. (iii) **The printed first-order speed is too large by 3√3.** From
their own exact beat the speed along (1,1,1) is 1 ∓ k/9 (computed: −0.1115 and +0.1107 times k at k = 0.02),
not 1 ± k/√3; in a general direction 1 ∓ (1/√3) k_x k_y k_z/|k|², not 3 k_x k_y k_z/|k|². The form and the signs
are as printed. Read from the arXiv source of July 2014; the journal version is to verify. And the largest
packet speed of the Weyl rule on 80,000 random wave numbers in its zone is 1.2246 cube edges a tick, under their
bound of √3 = 1.732 and not near it.

**Lean on.** The derivation from stated requirements, and its strong result in her terms: *a lossless rule with
two numbers a point and no preferred neighbor cannot run on cube edges or on the twelve face-diagonal neighbors;
it runs only on the cube's long diagonals.* The exact beat. The language of a "relativistic limit" (long waves)
and a zone edge (the shortest waves the grid can hold: 2, 2.83 and 2.31 cube edges along the three directions).
The idea that the speed's dependence on wave length is a prediction to test on the sky.

**Does not line up.** (a) Their steps are (1,1,1); her lane's are (1,1,2). Their uniqueness proof covers nearest
neighbors of the three lattices only and says nothing about (1,1,2). *Theory's structure.* (b) Their rule is
handed, ours is not: along (1,1,1) at 4√3 their packet runs at 0.775 (A⁺) or 1.134 (A⁻) of the long-wave speed,
ours on the long-diagonal web at 0.951. *Theory's structure.* (c) A handed rule slows in proportion to the wave
number, which is the kind of dependence the burst timings test hardest; with the corrected coefficient, along
(1,1,1) the shift is 0.19 E/E_Planck, where the printed one gives 1. **[ours]** on a **[general]** bound, to
verify; *measurement*, and not yet arithmetic that could stop anything: it bites only if the cube edge is the
Planck length, and it vanishes along cube edges and in the coordinate planes. Our rule and the SCN slow as the
square (−0.042 and, on the box web, −0.126 times the squared wave number in radians a cube edge, as a fraction
of the long-wave speed), which those observations test far more weakly. **[general]**, to verify. (d) The photon
as a pair of two-number fields is their construction; nothing of hers is a pair of that kind. *Theory's
structure.*

## 4. Mlodinow and Brun: a walk whose long waves are Maxwell's

**Sources.** L. Mlodinow and T. A. Brun, "Fermionic and bosonic quantum field theories from quantum cellular
automata in three spatial dimensions", arXiv:2011.05597 (Phys. Rev. A 103, 052203, 2021, to verify). **[body]**
The whole letter, TeX source. T. A. Brun and L. Mlodinow, "Quantum electrodynamics from quantum cellular
automata, and the tension between symmetry, locality, and positive energy", arXiv:2503.05998 (Entropy 2025, to
verify). **[body]** Sections 2 to 4 and 6. The two-dimensional paper, arXiv:2010.09104, was downloaded and not
read. This is the review's "three-dimensional cellular automaton recovering Maxwell behavior in a long-wave
limit".

**Theirs.** A walker with a small internal arrow of three numbers on a cubic grid. In one tick it is offered,
for each axis in turn, a step forward, a step back or no step, chosen by projectors built from the spin-one
tables J_x, J_y, J_z; staying put on all three is forbidden. In wave-number form one tick is
U_k = e^{i k_z J_z} e^{i k_y J_y} e^{i k_x J_x}: three turns of a 3-arrow, one about each axis, by the angle the
wave's phase advances along that axis. Long waves: U_k ≈ 1 + i (k·J) Δx, the photon's wave function E + iB
obeying Maxwell's two time equations at c = Δx/Δt, with a still longitudinal pattern left over. The 2025 paper
doubles this to six numbers (σ_Z ⊗ J) because with three "the dynamics ... ties the polarization to the sign of
the energy: right-handed photons come with a positive energy and left-handed photons with a negative energy,
and there is no parity operator"; and says a lattice "would be reflected in a modification of the free-particle
dispersion relation", with rotation symmetry holding only "effectively at long wavelengths". **Neither paper
prints the beat for short waves or says where a packet stalls.**

**Checked.** **[ours]** (E1) The beat of their tick is the same function as the pair-light of section 3, in
cube-edge units: trace U_k = 4d² − 1 with d = cos cos cos ± sin sin sin at half angles, to 10⁻¹⁵; the sign is set
by the order of the three factors, which the paper prints one way in position form and the other way in
wave-number form (it calls the order arbitrary). So the two quantum constructions of light, built differently,
share one dispersion relation, and everything computed for one holds for the other. In the six-number version
the two circular polarizations take the two signs: along (1,1,1) at 4√3 they run at 0.775 and 1.134 of the
long-wave speed, a grid that splits light by handedness. (E2) The moves of one tick: all 8 long diagonals, all 12
face diagonals, and of the cube edges only the two along the middle factor's axis; 22 moves.

**In her objects.** A turn about each axis in turn is the nearest published thing to an arrow that turns as it
steps. The steps are long diagonals and face diagonals together.

**Lean on.** "One tick is three turns" as a definition of a light rule; the photon wave function E + iB; the
count of patterns (two still, the rest moving) and the need for six numbers to have both hands.

**Does not line up.** (a) The state sits at points, not on links, and is a particle's amplitude, not a field's
arrow. *Theory's structure* (for one particle the two are the same arithmetic). (b) Handed, as in section 3.
(c) No (1,1,2) steps. *Theory's structure.*

## 5. What the look gives (packet speeds, and where each rule stalls)

Packet speed at her winding's advance, a wave of 4√3 = 6.928 cube edges, as a fraction of each rule's own
long-wave speed (the full table at nine wave lengths is in the saved output). **[ours]**

| Rule | along a cube edge | along a face diagonal | along the long diagonal (1,1,1) |
|---|---|---|---|
| SCN = ours on the cube web | 1.00 | 0.97 | 0.96 |
| Pair-light A⁺ (and the boson walk, one hand) | 1.00 | 0.97 | 0.77 |
| Pair-light A⁻ (the other hand) | 1.00 | 0.97 | 1.13 |
| Ours, face web | 0.94 | 0.95 | 0.96 |
| Ours, long-diagonal web | 0.84 | 0.95 | 0.95 |
| Ours, box web | 0.50 | 0.45 | −0.71 |

Where the packet speed first reaches zero, in cube edges (and in links of that web). **[ours]**

| Rule | cube edge | face diagonal | long diagonal (1,1,1) |
|---|---|---|---|
| SCN = ours on the cube web | none | none | 2.309 (2.31 links) |
| Pair-light A⁺ | none | none | 2.309, exactly its zone edge |
| Pair-light A⁻ | none | none | none |
| Ours, face web (link 1.414) | 3.546 (2.51) | 3.737 (2.64) | 3.797 (2.69) |
| Ours, long-diagonal web (link 1.732) | 4.000 (2.31) | 2.828 (1.63) | none down to 2 |
| Ours, box web (link 2.449) | 6.466 (2.64) | 6.702 (2.74) | 7.008 (2.86) |

Expectations: E0a, E0c, E0d, E1 to E7 held; E0b held but for its last clause (the product form entry for entry),
which failed as written and holds up to a relabeling. E0d was an expectation that a printed number would *not*
come back, and it did not. One guess (a stall on the face and long-diagonal webs along (1,1,1) at 2 to 3 links)
held for the face web and did not apply to the long-diagonal web, which has no stall there.

## 6. The questions asked

**Do the published rules slow, stop or reverse a packet at short waves?** Yes: section 1 (stops at 2.309 cube
edges along the long diagonal, backward below) and the handed rules (A⁺ stops exactly at its zone edge, the same
2.309; the boson walk, whose zone is larger, goes backward below it in one hand: −0.21 cube edges a tick at a
wave of 2, by a scratch check of ours). Along cube edges none of them slows at all.

**Is a cutoff near 7 cube edges ordinary?** In links, yes; in cube edges it is long only because box links are
long. Published: 2.31 links in the worst direction. Ours on the box web: 2.64 to 2.86 links in all three
directions, so the stall is not special to the winding's axis; the long diagonal is only where it comes first.
A wave of 4√3 on the box web is 2.83 links: under the stall along the long diagonal, a little over it along the
other two. *Theory's structure* (ours). Close numbers (2.83 against 2.86, 6.928 against 7.008) are not a result
(rule 13).

**Would a published rule be a better-founded carrier for light on her lane?**

- *The SCN on cube edges* is the best founded (derived from conservation laws, decades of benchmarks, a closed
  dispersion formula, exact along cube edges, no hand). Adopting it changes one thing: light steps along cube
  edges. The state (an arrow across each link, each way), the two polarizations and the code (`arrow_web` with
  the cube web) stay. At 4√3 it carries a packet forward at 96 % to 100 %.
- *The long-diagonal quantum rules* are the best derived from first principles (and say two numbers a point can
  only run on long diagonals). Adopting one changes the state from links to points (2 + 2 numbers as a pair, or
  6), makes light handed at short waves, and brings in the pair picture or the walker picture. At 4√3: 77 % or
  113 % along the long diagonal, 97 % to 100 % elsewhere.
- *Our own rule on the long-diagonal web* (ours, sandbox) keeps everything as it is but the step, and has no
  stall along the long diagonal at all; at 4√3 it runs at 84 % to 95 %.
- *None of them steps along box diagonals.* Whether light on her lane must step along the lane's own links, or
  may ride any web whose long waves are Maxwell's, is hers to say; T116's yes at 16 to 32 cube edges stands on
  any of them.

## 7. Not read, not reached, not done

- Johns 1987; Nielsen and Hoefer 1991 and 1993; Krumpholz and Russer 1994; Morente and others 1994: journal
  access. Read as reported in Trenkić's thesis, **[body]** of the thesis only.
- Bialynicki-Birula 1994 (the root of both quantum constructions): its Maxwell section is still unread (as on
  23 December).
- Vanneste 2001, "A wave automaton for Maxwell's equations": still the outstanding candidate for our node on
  diagonals; not reached.
- The journal versions of the four arXiv papers; the burst-timing papers and their bounds (**[general]** here).
- Whether Mendoza and Muñoz's update is our face-web table; whether the relation of point 5 is in print; a
  packet actually launched at 4√3 on the cube, face and long-diagonal webs (the speeds here are slopes of the
  beat, not runs). None is registered; a claim on any of them needs a registration and fresh data (rule 16).
