# Prior-work search: a lossless node that carries an arrow on every link (two polarizations), on the cube edges and on the diagonals (23 December 2026)

CLAUDE.md rules 1, 13, 15 and 19. Follows `prior_work_template.md` and the layout of
`2026-12-23_prior_work_network_of_delay_lines.md` (the scalar node; this note is its vector companion).

**The sentence it backs** (placed the same day in `docs/design/numbers_on_links_brief_2026-12-23.md`, section 3, item 1, in shorter
words). After this search the sentence that may be written is:

> "On the six cube-edge steps the arrow node is the symmetrical condensed node of the transmission-line-matrix
> method (Johns 1987): the same 12 by 12 matrix after a relabeling of ports (our check against the matrix as
> reprinted in two sources), built there from conservation of charge and flux and continuity of the fields,
> lossless, with waves at half the link speed and no dispersion along the axes. The form 'twice the projector
> onto the six field patterns, minus one' is also in print on the twelve face-diagonal steps, in a lattice
> Boltzmann model with one polarization a step and the same speed, half the step length (Mendoza and Muñoz
> 2010). Lossless rules for light on the eight body-diagonal steps are published with speed L/√3, not L/2 (Bisio,
> D'Ariano and Perinotti; Brun and Mlodinow). Within the search recorded in
> `docs/reading/notes/2026-12-23_prior_work_arrow_node_on_diagonals.md` we did not find the two-polarization
> node on the 12, 8 or 24 steps, nor the rule S = 2P − 1 stated for a general set of steps; Vanneste's 'A wave
> automaton for Maxwell's equations' (2001), the likeliest place for it, was not read."

**Date of the search:** 23 December 2026 (UTC).

**Who searched:** an assistant agent (Claude). Every reading and inference of ours below is ours, unverified by
any physicist. Outside work is a target, not a confirmation, and a close number is not a result (rule 13).

**Labels:** **[body]** read in the source's own text by this agent (arXiv TeX source, or the text layer of a
PDF), with a locator; **[abstract]** abstract, listing page, index record or a search or fetch tool's summary
only; **[title]** title only, not read; **[general]** general knowledge, to verify; **[ours]** our inference or
arithmetic. Quotations are verbatim from the extracted text; German is quoted and then translated by us.

## The object ("ours")

A lattice point has d links along step vectors h of one length L. On each link, for each direction of travel,
an arrow a_h perpendicular to the link (two numbers). At a point: E = Σ a_h, B = Σ ĥ × a_h; the arrow leaving
along h is (3/d)[E_perp(h) + B × ĥ] − a_h, where a_h is the arrow that arrived traveling along h. In matrix
form S = 2P − 1, P the projector onto the six "field patterns". Derived by the main session: lossless when
Σ ĥ = 0 and Σ ĥĥᵀ = (d/3)·1; long waves in Maxwell's form at L/2 a tick, on the 6 steps (1,0,0), the 12 steps
(1,1,0), the 8 steps (1,1,1) and the 24 steps (1,1,2).

Scratch checks by this agent (not registered results; scripts in the scratch folder named at the end). **[ours]**

- The node is orthogonal on all four step sets; for long waves each has two modes that stand still and four
  that move at L/2 (20 random directions, agreement to 1e-7); at a point S has eigenvalue +1 six times and −1
  on the other 2d − 6 numbers (6, 18, 10, 42).
- On the cube edges, with wavelength 10 links, the phase speed is exactly L/2 along [100], 0.4 per cent low
  along [110] and 0.6 per cent low along [111].

## The answers in short

- **1. Yes, found.** The cube-edge node is Johns's symmetrical condensed node. Our matrix, relabeled from
  "direction of travel" to "port", equals the printed 12 by 12 matrix under a relabeling of ports with no sign
  changes (our check, against two printings). Published in the bodies we read: 12 ports, entries 0 and ±1/2,
  four per row; derived from charge and flux conservation and field continuity; unitary; mesh speed half the
  link speed; no dispersion along the axes; "spurious modes" because 12 numbers carry 6 fields. Johns's own
  paper was seen at abstract level only.
- **2. Partly found.** Published: nodes of this family on triangles and tetrahedra (Sewell and others 2004,
  2005) and on deformed six-faced cells (Hein 1994), all built as circuits with unequal links made equal in
  time by stubs; a "wave automaton for Maxwell's equations" (Vanneste 2001), abstract only; and, in the lattice
  Boltzmann literature, rules of the form "new = 2 × equilibrium − old" on the 12 face diagonals and on the 6
  cube edges. **Not found in this search:** a two-polarization node on face-centered, body-centered or other
  regular non-cubic link sets, or S = 2P − 1 stated for a general step set.
- **3. Found, and different.** Bialynicki-Birula's rule (arXiv version) and the D'Ariano group's are on the 8
  body-diagonal steps with 2 numbers a point and speed L/√3; light is a pair of such fields (Bisio, D'Ariano and
  Perinotti), or a 6-number walk on the same steps at the same speed (Brun and Mlodinow 2025). The quantum
  lattice algorithm of Vahala and others is on the cubic lattice, 4 or 8 numbers, exact only for small steps,
  1 and 2 dimensions so far. None is our node.
- **4. (a) Not found as a statement; found by putting sources side by side.** (b) Mass: found for stubs as a
  medium (slower wave, no rest frequency), for a mixing angle in the Dirac rule, and one sentence that stubs
  "may add mass ... much alike a Higgs field" (Hein). **Not found:** a turning-back phase on a vector node.
- **5. Not found in this search.**

## 1. The cube-edge case and Johns's symmetrical condensed node

**The matrix.** Johns, "A symmetrical condensed node for the TLM method", IEEE Trans. Microwave Theory Tech. 35,
370–377 (1987): **[abstract]** (a database record through a search summary: the node condenses the field
components to one point and removes the asymmetry of the earlier condensed node). The body was not reached.
The matrix was read where others reprint it:

- Duffy, "Coupling of electromagnetic waves into wires: experiments and simulations", PhD thesis, University of
  Nottingham, 1993, Sec. 2.2.1, Eq. (2.6), "The scattering matrix S ... is given by [47]", [47] being Johns
  1987: a 12 by 12 matrix, a factor 1/2 in front, entries 0, 1 and −1, four nonzero in each row. **[body]** (PDF
  text; two rows ran together in extraction and were separated by us; the result is symmetric and squares to
  one, which a mistyped entry would almost surely break.)
- The encyclopedia article "Transmission-line matrix method": the same matrix in block form, three 4 by 4
  blocks S₀ = (1/2)[[0,0,1,−1],[0,0,−1,1],[1,1,0,0],[1,1,0,0]] and their transposes; "It consists of 12 ports
  because two field polarisations are to be assigned to each of the 6 sides of a mesh cell"; "More general
  energy and charge conservation principles are to be used." **[body]** of a tertiary source (page source).
- Herring, "Developments in the Transmission-Line Modelling Method for Electromagnetic Compatibility Studies",
  PhD thesis, University of Nottingham, 1993, Sec. 2.2: the twelve scattered pulses written out, each one half
  of a signed sum of four incident pulses. **[body]** Its port names (line direction, side, polarization) are
  the plainest; "V_ynx (port 1 in the original scheme)".

**Our comparison.** Built from the rule above, with in and out both labeled by direction of travel, our matrix
has entries 0 and ±1/2, four per row, nothing straight through and nothing straight back. Engineers label by
port: a pulse arriving at a face and the pulse leaving through the same face share a label. After that
relabeling our matrix equals Duffy's printing of Johns's matrix, and the encyclopedia's, under a relabeling of
the twelve ports with no sign change (96 such relabelings exist; 768 if signs may flip). *[Correction, 27
December 2026, the outside review of that date, 1.13 (`docs/handoffs/REVIEW_RESPONSE_2026-12-27.md`): 96 is
wrong; it is 48. Counted again two ways: the relabelings that leave the printed table exactly as it is
(`sandbox/review_checks_dec27_look.py`, X9: 48, and 768 with signs free), and the relabelings from our table
(`graphity.arrow_web`, the cube steps) onto the printed one (a scratch count, not kept: 48 with no sign
change when each port's arrow is signed by the x, y, z axes, as Herring's names are; 768 with signs free).
The script behind the 96 is not in this repository. "No sign change" rests on that signing: with the
module's own choice of the two arrows across each step, no relabeling without a sign change exists, and the
768 with signs do. The equality with the published table stands.]* By hand, our rule for
the pulse leaving on the negative-y side with x polarization gives one half of (V_znx + V_zpx + V_xny − V_xpy),
which is Herring's printed line. **[ours]** So the belief from memory is confirmed: same matrix.

**How it is derived in print.**

- "The scattering matrix was originally obtained by Johns [19] from Maxwell's equations using the concepts of
  charge and energy conservation"; Herring then rederives it from four principles, "conservation of charge",
  "conservation of magnetic flux", "continuity of electric field", "continuity of magnetic field": "The twelve
  equations (2.1)-(2.12) are linearly independent and when solved for the scattered pulses yield the required
  scattering matrix." "A consequence of the fact that energy is conserved is that the scattering matrix is
  unitary ... This condition was fundamental to Johns' original derivation." **[body]** Herring, Sec. 2.2.
- Mangold, dissertation, Technische Universität München (submitted 21 November 2000), Ch. 3, p. 53, sketches
  Johns's steps: which ports can couple is read from Maxwell's equations (a wave at port 1 can reach only ports
  2, 9, 12, 3 and 11 and itself); symmetry leaves four free parameters; "Die mit den Wellen transportierte
  Ladung muß im Knoten erhalten bleiben" (the charge carried by the waves must be conserved at the node); no
  loss, so "STS = 1"; the solution is "a = 0, b = 0, c = 1/2, d = 1/2". **[body]** (our translation.)
- A lecture slide: "Components of S are determined through conservation of energy" (Bakr, McMaster University,
  course EE750, Lecture 5, 2003). **[body]**

**Can it be written S = 2P − 1?** Yes, in two ways, neither found printed in those words.

- In components it is printed. Salama, "TFDTLM: a new computationally efficient frequency domain TLM based on
  transient analysis techniques", PhD dissertation, Virginia Tech, 1997 (repository handle 10919/30753; the
  thesis the delay-line note could not name), Appendix A: three node voltages and three loop currents are
  formed from the incident pulses, Eqs. (A.6)–(A.8) and (A.15)–(A.17), and then "V_ynx^r = V_x − I_z Z_yx −
  V_ynx^i", "V_ypx^r = V_x + I_z Z_yx − V_ypx^i", Eqs. (A.20)–(A.21). **[body]** With equal impedances V_x is
  half the sum of four pulses and I_z Z half a signed sum of four, so this reads "reflected = twice the
  projection onto six patterns, minus the incident pulse at the same port". **[ours]**
- From the printed matrix: it is symmetric, squares to one and has trace zero, so (S + 1)/2 is a projector of
  rank 6. **[ours]**, checked numerically. In port labels the six patterns are the three voltage patterns and
  three loop-current patterns of the circuit; in travel labels (ours) they are the E and B patterns of the
  arriving pulses and the term subtracted is the straight-through pulse. The two readings are the same matrix.
  **[ours]**, by hand: the port swap R commutes with both, and (1 − R)/2 is the sum of the two rank-3 pieces.

**Speed.** "the timestep can be written as Δt = Δl/2c"; "The velocity of waves on the transmission-line
structure is therefore half the velocity of the pulses on the individual link-lines." **[body]** Herring,
Sec. 2.2 (the fraction is rebuilt by us from broken extraction; the sentence is verbatim). Duffy: Δl/Δt = kc and
"for the symmetrical condensed node ... k = 2". **[body]** Sec. 2.2.1. Salama: Eq. (2.24) gives a largest time
step of S/(2c₀) for cell size S. **[body]** Mangold: "für eine in Achsrichtung dispersionslos fortschreitende
Welle eine Ausbreitungsgeschwindigkeit von c_l/2. Im Fall des zweidimensionalen TLM war dieser Skalierungsfaktor
nur 1/√2" (for a wave advancing without dispersion along an axis a speed of half the line speed; in two
dimensions the factor was only 1/√2). **[body]** p. 53.

**Dispersion.**

- Along the axes, none: "In the absence of stubs, a plane wave travelling parallel to one of the axes, subject
  to the appropriate boundary conditions, will propagate without dispersion"; at other angles "such waves will
  be subject to increased dispersion". **[body]** Herring, Secs. 4.6.1 and 4.6.2. Our scratch numbers agree.
- The general relation is the determinant of (1 − P S T) = 0, with P the matrix of phase factors that pairs
  opposite ports (1 with 12, 5 with 7, 2 with 9, 4 with 8, 3 with 11, 6 with 10). **[body]** Salama, Eqs.
  (4.1)–(4.5), following Nielsen and Hoefer.
- Morente, Giménez, Portí and Khalladi, "Group and phase velocities in the TLM-symmetrical-condensed node
  mesh", IEEE Trans. Microwave Theory Tech. 42, 514–517 (1994): closed forms along three directions; [1,1,1]
  the most dispersive; behavior likened to the finite-difference scheme at Courant number 1/√3. **[abstract]**
  (an index page through the fetch tool.) Our scratch numbers put [111] worst, in agreement. **[ours]**
- Isotropic for long waves: implied by the published equivalence with Maxwell's equations (next item), and by
  our own long-wave check; a sentence saying "isotropic to second order" was not read. Krumpholz and Russer,
  "On the dispersion in TLM and FDTD", IEEE Trans. Microwave Theory Tech. 42, no. 7 (1994): **[abstract]**.
- Consistency with Maxwell's equations is treated as a real question in print: "the non-trivial question of
  consistence of Johns' symmetrical condensed node (SCN) ... with Maxwell's equations and the intimately related
  problem of convergence ... have been tackled, and in parts solved, by Rebel" (Hein, arXiv:math/0309261,
  Introduction). **[body]** Rebel's thesis (TU München, 2000) and Rebel, Aidam and Russer's convergence paper
  (2001): **[abstract]**; the search summary says second-order convergence needs a field mapping at the cell
  boundaries, and that convergence order cannot be read from the dispersion alone.

**Spurious modes.**

- "Bei nichtausbreitungsfähigen Artefakten (Spurious Modes) handelt es sich um unphysikalische Lösungsanteile
  des TLM-Gitters, die nicht den Maxwell'schen Gleichungen gehorchen ... Pro Raumpunkt mit 6 Feldkomponenten
  existieren im TLM-Gitter mindestens 12 Zustandsvariablen" (spurious modes are unphysical parts of the
  solution that do not obey Maxwell's equations; for each point with 6 field components the mesh has at least
  12 state variables). Their existence "ist allgemein bekannt (Nielsen & Hoefer 1993) und konnte von Krumpholz
  (1994) auch bewiesen werden". Mangold adds modes that do not travel: confined to 2 × 4 cells, alternating
  between two states, with a static part. **[body]** Mangold, Ch. 3, pp. 76–77 (spelling corrected in one word).
- Nielsen and Hoefer, IEEE Trans. Microwave Theory Tech. 41, 1375–1384 (1993): physical and spurious solutions
  both come out of the dispersion relations; of four schemes only the expanded-node mesh avoids harmful
  spurious ones. **[abstract]** (search summary.)
- Our node has the same count: 2d − 6 numbers at a point outside the field patterns, sign-flipping each tick
  at zero wave number. **[ours]**
- **Two sub-meshes.** The alternating scheme (Bader and Russer 1995) uses "einer Redundanz im SCN-Schema ohne
  Stichleitungen" (a redundancy in the node scheme without stubs) to halve the cells needed; a rotated variant
  halves again in a uniform medium. **[body]** Mangold, p. 51. That is the cube-edge wiring being two-colored.
  **[ours]** The 12 and 24 steps are not two-colored, so this halving does not carry over; not read anywhere.

## 2. Nodes of this kind on other link sets

**Triangles and tetrahedra (Nottingham).** Sewell, Benson, Christopoulos, Thomas, Vukovic and Wykes,
"Transmission-line modeling (TLM) based upon unstructured tetrahedral meshes", IEEE Trans. Microwave Theory
Tech. 53, 1919–1928 (2005), DOI 10.1109/TMTT.2005.848078: first full theory for tetrahedra; neighboring
tetrahedra are merged to avoid very small time steps. **[abstract]** (index page through the fetch tool; note
the title differs from the one we were given, which belongs to the 2004 triangular paper, vol. 52, 1490–1497:
**[abstract]**, search summary.) The body of neither was reached. The construction was read in two theses on
the two-dimensional method:

- "TLM node must coincide with the circumcentre of the Delaunay triangle"; "Stubs are inserted at the end of
  each transmission line to compensate for the discrepancy in transmission lines lengths, and to allow signal
  to travel with the same velocity between nodes." (Khashan, "Dispersion analysis of two-dimensional
  unstructured transmission line modelling (UTLM)", PhD thesis, University of Nottingham, 2015, Sec. 2.7.)
  **[body]** It also says the unstructured mesh has "the disadvantage of intermodal coupling".
- For each cell a circuit is built so that "the travel time on each of the constituent transmission lines
  equals Δt", "the low frequency response equals that of an equally shaped region of free space", and "in the
  lossless case, only passive or energy conserving elements are present"; link lines carry the inductance,
  open stubs the capacitance, Eqs. (4.25)–(4.30); the time step is bounded by the shortest link, Eq. (4.31).
  (Simmons, "Hybrid methods for modelling advanced electromagnetic systems using unstructured meshes", PhD
  thesis, University of Nottingham, 2016, Sec. 4.2.) **[body]** One scalar per link in two dimensions.

So the published general construction is a circuit one: match the low-frequency capacitance and inductance of
the cell, keep every element passive, equalize times with stubs. It is lossless, but it is not our rule: with
unequal links the node holds stubs (numbers that wait at the node), and the matrix is not 2P − 1 on the link
numbers alone. **[ours]** Whether the tetrahedral node reduces to 2P − 1 for a regular tetrahedron: not read.

**Deformed cells (Hein).** Hein, "Finite-difference time-domain approximation of Maxwell's equations with
non-orthogonal condensed TLM mesh", Int. J. Numer. Model. 7, 179–188 (1994): **[abstract]** (search summary: a
convex six-faced cell of arbitrary shape, generalizing Johns's node). Mangold, p. 51, describes Hein's work as
reaching irregular meshes "durch die Entwicklung vier- und fünfflächiger TLM-Zellen" (by developing four- and
five-faced cells). **[body]** for Mangold's sentence; the two descriptions disagree on the cell shapes and the
paper itself was not read. Hein's later framework replaces lines by "abstract scattering channels" and treats
stub numbers as "internal gauge degrees of freedom"; the node matrix is split as K + L + M + N between link and
stub spaces. **[body]** arXiv:math/0309261, abstract and Introduction; arXiv:math/0006093, abstract and the
section "The S-matrix propagator". Read in part only; whether K alone is 2P − 1 there was not worked out.

**A wave automaton for Maxwell's equations.** Vanneste, Eur. Phys. J. B 23, 391–404 (2001), DOI
10.1007/s100510170059: "Using elementary processes obeying a discrete Huygens' principle and satisfying
fundamental symmetries such as time reversal and reciprocity, this new wave automaton is capable of modeling
Maxwell's equations in 3+1 dimensions." **[abstract]** (archived journal page.) This is the vector sequel to de
Toro Arias and Vanneste (1997), the paper that turned out to hold the scalar node exactly. Its lattice, its
matrix and its speed were not read; the file is behind the publisher's wall and no open copy was found.

**Lattice Boltzmann models for Maxwell's equations.** A different community, the same move.

- Mendoza and Muñoz, "Three dimensional lattice-Boltzmann model for electrodynamics", arXiv:0806.2678 (journal
  reference to verify). Twelve velocity vectors: "They have magnitude √2 (in lattice units) and lie on the
  diagonals of the planes"; with each, "two electric ... and two magnetic auxiliary vectors", electric ones
  "perpendicular to v ... on the same plane", magnetic ones "perpendicular to the plane"; D = Σ f e, B = Σ f b;
  equilibrium (ε/4) E·e + (1/8μ) B·b; relaxation time "τ = 1/2"; a "cubic regular grid of lattice constant
  δx = √2 c δt ... that is, c = 1/√2 in normalized lattice units". **[body]** Sec. on the model, Eqs. for the
  vectors, fields and equilibrium. With τ = 1/2 the collision is "new = 2 × equilibrium − old". In vacuum,
  leaving out the rest population, that map is twice an orthogonal projector of rank 6 minus one, it is
  orthogonal, and long waves move at 1/√2 of a cube edge a tick, which is half the step length. **[ours]**,
  scratch check. So the face-diagonal relative of our rule is in print, at the same speed. It is not our node:
  its two numbers per step weight the vectors +e and −e, one polarization (E in the cube face of the step) and
  one sign-flipping scalar, where ours has two polarizations. **[ours]**
- Hauser and Verhey, "Stable lattice Boltzmann model for Maxwell equations in media", Phys. Rev. E 96, 063306
  (2017): **[title]**; read as restated by Rubiano Murcia, Salas Estrada and Hernandez Ortega, "A comparison of
  two lattice Boltzmann models for electrodynamics", arXiv:2309.08068: six cube-edge velocities, a vector e_i
  and h_i on each (36 numbers), e_i^eq = (1/6)(D − 3 v_i × B/μ), h_i^eq = (1/6)(B + 3 v_i × D/ε), collision
  "f' = 2 f^eq − f"; "the speed of electromagnetic waves in the vacuum is equal to 1/3 in lattice units. Values
  greater than this limit can result in numerical instabilities. However, the authors of the model do not
  provide an explanation for this specific limit." **[body]** As we transcribed it the equilibrium map is a
  projector of rank 6 but not a symmetric one, so the step is not norm-preserving; it stayed bounded at speeds
  1/3 and 1/4 and grew at 1/2 (400 random wave vectors). **[ours]**, scratch check. Johns's node does at 1/2,
  with 12 numbers, what this model cannot. **[ours]**

**Finite-difference solvers on other grids.** Maxwell solvers on the face-centered grid report more even
dispersion than the cubic grid (Potter and Nauta; Potter, Lamoureux and Nauta 2011). **[abstract]**, already in
`2026-12-23_prior_work_face_diagonal_hop_rule.md`. Not scatter-and-step rules.

**Scalar nodes on other lattices** (4, 8, 12 links) are in the delay-line note. Enders and Vanneste (2003):
isotropy holds for the lossless scalar network in two dimensions "but not for a 3D lossless network".
**[abstract]** (search summary.)

**Not found in this search:** a two-polarization (12-port-style) node on the 12 face-diagonal, 8 body-diagonal
or 24 (1,1,2) steps, on a rhombic-dodecahedral or other regular non-cubic cell; the conditions Σ ĥ = 0 and
Σ ĥĥᵀ = (d/3)·1; the rule S = 2P − 1 stated for a general step set.

## 3. Unitary lattice rules, cellular automata and quantum walks for Maxwell's equations

- **Bialynicki-Birula, Phys. Rev. D 49, 6920 (1994).** The arXiv version (hep-th/9304070) has a different
  title, "Dirac and Weyl equations on a lattice as quantum cellular automata", and no Maxwell section. In it:
  a two-component wave function, updated from the eight sites at (±1,±1,±1)a, so the steps are the body
  diagonals (his word for the lattice is "cubic"); matrices W = q± P_i with q± = (1 ± i)/4; "where c = a/Δt";
  eigenvalues with cos φ = c_x c_y c_z + s_x s_y s_z; mass by mixing the two helicities with cos(ma) and
  i sin(ma). **[body]** The step length is √3 a, so the speed is L/√3 a tick. **[ours]** The journal abstract
  adds "spin-1 particles (Maxwell theory)". **[abstract]** (search summary.) The Maxwell rule itself, its
  number of components and its speed: not read (the journal file was not reached; no author copy found). The
  recollection "body-centered" is right in substance; see also the face-diagonal note.
- **Bisio, D'Ariano and Perinotti, "Quantum cellular automaton theory of light", arXiv:1407.6928** (Annals of
  Physics 2016, to verify). "The only lattice that has a nontrivial set of transition matrices giving a unitary
  automaton is the BCC lattice" (for 2 numbers a point); the same cos λ = c_x c_y c_z ± s_x s_y s_z; light is
  a bilinear of two such fields, "the photon turns out to be a composite particle made of a pair of correlated
  massless Fermions"; ∂_t F = (k/√3) × F for small k, with lengths in units of "the distance between
  neighboring cells"; "the electromagnetic waves are no longer exactly transverse"; speed c(k) ≈ 1 ± 3 k_x k_y
  k_z/|k|², "the correction is not isotropic and can be superluminal". **[body]** Secs. 2, 4 and
  "Phenomenological analysis". So: 8 steps, 2 + 2 numbers, speed L/√3, uneven at first order in k. **[ours]**
  for the summary. Bisio, D'Ariano, Perinotti and Tosini, arXiv:1601.04842: the same Maxwell automaton, read by
  word search only. **[body]** (word search.)
- **Brun and Mlodinow, "Quantum electrodynamics from quantum cellular automata ...", arXiv:2503.05998** (journal
  to verify). "The graph we consider is the body-centered cubic lattice"; the walk moves "one unit Δx in each
  of the three cardinal directions at each time step"; for light the internal space is built from spin-1
  matrices and doubled: "We will therefore work with a six-dimensional internal space", "giving two
  zero-energy, two negative-energy, and two positive-energy modes for each allowed momentum"; bosons "propagate
  ... at the speed of light c = Δx/Δt"; "we know of no construction of a QW with a four-dimensional internal
  space that gives rise to the Maxwell theory". **[body]** Secs. 2 to 4 and the boson automaton section, by word
  search. So: 8 steps, 6 numbers a point, speed L/√3. **[ours]** Its mode count (2 still, 4 moving) is ours
  too; its speed and its number of components are not.
- **Vahala, Vahala, Soe and Ram, "Unitary quantum lattice simulations for Maxwell equations in vacuum and in
  dielectric media", arXiv:2002.08450** (J. Plasma Phys. 86, 2020). Cubic lattice, interleaved unitary
  "collision" and "streaming" by ±1 site along one axis at a time; "the QLA requires only 4 spinor components
  per spatial lattice node, while for inhomogeneous media ... an 8-spinor"; "2nd order accurate under diffusion
  ordering. To attain this ordering one must introduce a small parameter ε into the unitary collision
  operators"; "1D and 2D ... while the 3D version will be addressed in the future"; only "the time-dependent
  parts of Maxwell's equations and not the divergence equations". **[body]** (PDF text.) The wave advances a
  small fraction of a site per tick; a speed in lattice units is not quoted. Not a one-step exact rule.
- **Arrighi and coauthors.** No walk for Maxwell's equations by them was found. Nearby: walks coupled to
  discrete gauge fields in two dimensions (Arnault and Debbasch, arXiv:1508.00038; arXiv:1710.11123).
  **[abstract]** (search summary.)
- **Raynal, arXiv:1703.05890**: a short derivation of the two body-centered 2-number automata. **[body]**
  abstract.

## 4. Two speeds on one lattice, and mass on a vector node

**(a) Speeds.** No source was found that says a massless vector rule and a massless scalar rule on one lattice
run at different speeds. Side by side, in step lengths per tick:

| Steps | Rule | Numbers a point | Long-wave speed | How known |
|---|---|---|---|---|
| 6 cube edges | scalar node | 6 | 1/√3 | **[body]**, delay-line note (Van Duyne and Smith; Bilbao) |
| 6 cube edges | Johns's node | 12 | 1/2 | **[body]** Herring; Mangold; Duffy |
| 6 cube edges | Hauser and Verhey | 36 | 1/3 (stated limit) | **[body]** arXiv:2309.08068 |
| 12 face diagonals | Mendoza and Muñoz | 24 (+2) | 1/2 | **[body]** c and step; **[ours]** the ratio |
| 8 body diagonals | Weyl rule | 2 | 1/√3 | **[body]** arXiv:hep-th/9304070; arXiv:1407.6928 |
| 8 body diagonals | light as a pair | 2 + 2 | 1/√3 | **[body]** arXiv:1407.6928 |
| 8 body diagonals | spin-1 walk | 6 | 1/√3 | **[body]** arXiv:2503.05998; **[ours]** the ratio |
| 6, 12, 8, 24 | arrow node | 2d | 1/2 | **[ours]** |
| 12, 8, 24 | delay-line node | d | 1/√3 | **[ours]**, delay-line note |

Mangold prints the two engineering factors in one sentence (1/2 for the 12-port node, 1/√2 for the
two-dimensional mesh). **[body]** The pair 1/2 against 1/√3 in three dimensions is each published; their
comparison as a physical statement is not found. On the body diagonals every published rule for light runs at
1/√3, where the arrow node runs at 1/2. **[ours]** A speed in ticks is a convention of the rule; a ratio of two
speeds on the same links is not.

**(b) Mass.**

- Stubs as a medium: "the capacitance and/or inductance deficiency are compensated for through the use of open
  circuited and/or short circuited stubs" (Salama, Sec. 2.4.1); stubs add dispersion (Herring, Sec. 4.5.1).
  **[body]** A stub that stores part of the pulse slows the wave; a rest frequency is not claimed. **[ours]**
- "Stubs in a generalized sense may for instance add mass to a field much alike a Higgs field" (Hein,
  arXiv:math/0006093, Introduction, citing his paper in the 1997 Munich workshop proceedings). **[body]** for
  the sentence; the cited paper: **[title]**. What kind of stub, and for which field: not read.
- Plasma: the 12-port node with three extra ports for a cold plasma or a Drude medium is published (Abrini,
  Iben Yaich and Khalladi; Yaich, Khalladi, Zekik and Morente). **[abstract]** (search summary.) A cold plasma
  gives light a rest frequency: **[general]**, to verify. Not read as "mass" there.
- Mixing angle: Bialynicki-Birula's cos(ma), i sin(ma) between the two helicities. **[body]** A Dirac mass,
  not a vector one. The scalar node's e^{iθ} (de Toro Arias and Vanneste) is in the delay-line note.
- A massive gauge field in a unitary lattice model: Yepez, "Quantum computational representation of gauge
  field theory", arXiv:1612.09291, "a system of fermions interacting via a massive gauge field", keywords
  "Proca equation". **[body]** abstract and keywords only.
- **Not found in this search:** a turning-back phase on a 12-port or other vector node; a Proca-type lossless
  scattering node.

## 5. The 24 steps (1,1,2)

**Not found in this search**, for a vector node, a scalar node, a walk or a lattice Boltzmann model. The 24
vectors are the third shell of the face-centered lattice. **[ours]**, by counting. The delay-line note reached
the same answer for the scalar node.

## Weaknesses the published work already states (for the cube-edge node; ours inherits each)

1. **Half the numbers are not field.** Twelve states for six fields; spurious solutions, some of which do not
   travel and include a static part (Mangold, pp. 76–77). **[body]** Ours: 2d − 6, so 18, 10 and 42. **[ours]**
2. **What is the field?** Mapping 6 fields onto 12 (or 18) numbers is "eigentlich unterbestimmt"
   (underdetermined); a careless source excites the spurious part (Mangold, p. 76). **[body]**
3. **Uneven short waves.** No dispersion on the axes, some elsewhere (Herring; Morente and others). The
   body-centered rules are uneven already at first order in k (Bisio and others). **[body]**, **[abstract]**.
4. **Unequal links need stubs.** Every published irregular node equalizes travel times with stubs and bounds
   the tick by the shortest link (Khashan; Simmons; Sewell and others). **[body]**, **[abstract]** A network of
   arrow nodes with unequal delays and no stubs was not found.
5. **Convergence is not automatic.** It depends on how fields are read off the numbers (Rebel, Aidam and
   Russer). **[abstract]**

## Where was searched

All on 23 December 2026 (UTC). No query carried the owner's name or the project's name. Web search, standard
mode, 34 queries, about ten summaries read for each (verbatim, numbered, a bold slash between queries):

- (1) Johns "symmetrical condensed node" TLM scattering matrix 12 ports entries 1/2 derivation charge conservation energy conservation field continuity **/** (2) Sewell Wykes Benson Christopoulos Thomas Vukovic "Transmission-line modeling using unstructured tetrahedral meshes" IEEE Trans Microwave Theory Tech 2005 **/** (3) Bialynicki-Birula "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata" body-centered cubic arXiv hep-th/9304070
- (4) Herring "Developments in the Transmission-Line Modelling Method for Electromagnetic Compatibility Studies" PhD thesis Nottingham 1993 symmetrical condensed node dispersion pdf **/** (5) symmetrical condensed node TLM dispersion relation spurious modes axial propagation dispersionless Nielsen Hoefer "A complete dispersion analysis of the condensed node TLM mesh" **/** (6) Hein "Consistent finite difference modelling of Maxwell's equations with flexible mesh spacing" OR "TLM numerical solution" symmetrical condensed node "projection" OR "S = 2P" field subspace arXiv
- (7) Bialynicki-Birula "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata" Phys. Rev. D 49 6920 pdf photon Riemann-Silberstein spin-1 lattice algorithm **/** (8) Bisio D'Ariano Perinotti "Quantum cellular automaton theory of light" Maxwell equations Weyl automata bcc lattice photon composite vacuum dispersion **/** (9) Vahala Soe Vahala Ram "Unitary quantum lattice simulations for Maxwell equations in vacuum and in dielectric media" qubit lattice algorithm Riemann-Silberstein
- (10) unstructured tetrahedral TLM node scattering derivation "circumcentre" OR "circumcenter" Delaunay Voronoi link lines stubs "two polarisations" OR "two polarizations" each face thesis pdf Sewell **/** (11) "tetrahedral" TLM node "link lines" "circumcentre" OR "circumcenter" scattering "three" ports per face stub "unstructured transmission line modelling" 3D UTLM formulation description arXiv **/** (12) symmetrical condensed node dispersion "no dispersion" along coordinate axes "spurious" solutions propagation velocity half link line velocity thesis Trenkic "advanced nodes" TLM
- (13) Krumpholz Russer "field theoretical derivation of TLM" Hilbert space symmetrical condensed node 12 dimensional 6 field components mapping projection spurious modes **/** (14) Trenkic "The development and characterisation of advanced nodes for the TLM method" core.ac.uk download pdf **/** (15) Rebel "On the foundations of the transmission line matrix method" dissertation TU München symmetrical condensed node cell-centered mapping non-physical spurious modes convergence pdf
- (16) Nielsen Hoefer "Generalized dispersion analysis and spurious modes of 2-D and 3-D TLM formulations" abstract spurious modes condensed node low frequency high spatial frequency **/** (17) "symmetrical condensed node" TLM equivalent to finite difference scheme "two" interlaced Yee grids OR "FDTD" equivalence Jin Vahldieck centered differencing averaging dispersion "axial" "diagonal" spurious eigenvalues -1 **/** (18) Mendoza Muñoz "Three-dimensional lattice Boltzmann model for electrodynamics" D3Q13 cuboctahedral velocity vectors electric magnetic auxiliary vectors speed of light 1/sqrt(2) arXiv
- (19) FDTD Maxwell equations "face-centered cubic" grid Potter Lamoureux Nauta isotropy dispersion "FCC" Yee alternative "body-centered cubic" electromagnetic time domain non-Cartesian lattice **/** (20) TLM electromagnetic node non-Cartesian "hexagonal" OR "rhombic dodecahedron" OR "face-centred cubic" OR "body-centred cubic" condensed node three-dimensional vector "transmission line matrix" new node topology isotropy **/** (21) Russer Bader "alternating transmission line matrix" ATLM scheme symmetrical condensed node state space splits two independent subsets half the wave amplitudes "rotated TLM"
- (22) "quantum walk" "Maxwell equations" continuum limit photon discrete-time lattice three dimensions Riemann-Silberstein unitary "quantum cellular automaton" electromagnetic field arXiv **/** (23) unstructured TLM tetrahedral cell "scattering" "link lines" "circumcentre" "stubs" equivalent circuit three ports per triangular face "admittance" Sewell open access PIER OR URSI OR arXiv "UTLM" formulation review **/** (24) Bialynicki-Birula publications "unitary cellular automata" 1994 Phys Rev D pdf cft.edu.pl birula "Weyl, Dirac, and Maxwell equations on a lattice"
- (25) lattice 24 velocity vectors "(1,1,2)" OR "(2,1,1)" OR "<112>" discrete velocity set lattice Boltzmann OR "quantum walk" OR "cellular automaton" OR "transmission line matrix" wave equation Maxwell isotropy **/** (26) "Proca" OR "massive vector field" OR "massive photon" lattice scattering "transmission line matrix" OR "lattice Boltzmann" OR "quantum cellular automaton" OR "quantum walk" discrete-time unitary mass term vector field stub **/** (27) TLM "symmetrical condensed node" speed c/2 "scalar" 3D node speed c/√3 comparison acoustic versus electromagnetic mesh velocity link line "1/√3" "1/2" same Cartesian mesh
- (28) Krumpholz Russer TLM Hilbert space "projection operator" symmetrical condensed node "cell boundary mapping" bijective 12 wave amplitudes 6 field components spurious modes "field state space" **/** (29) Vanneste Sornette "wave automaton" vector waves OR electromagnetic OR elastic scattering matrix lattice time-reversal "discrete Huygens" polarization extension Maxwell equations **/** (30) "A wave automaton for Maxwell's equations" Eur. Phys. J. B 2001 Vanneste abstract discrete Huygens principle time reversal reciprocity 3+1 dimensions scattering matrix
- (31) Hauser Verhey "Stable lattice Boltzmann model for Maxwell equations in media" Phys. Rev. E 2017 D3Q7 equilibrium speed of light lattice units **/** (32) face-centered cubic lattice third nearest neighbours 24 vectors (2,1,1) wave equation OR Maxwell OR "quantum walk" scheme stencil "third-neighbor" isotropic discrete-time propagation **/** (33) Hein "Finite-difference time-domain approximation of Maxwell's equations with nonorthogonal condensed TLM mesh" Int. J. Numer. Model. 1994 tetrahedral OR "four-faced" OR hexahedral cells
- (34) TLM symmetrical condensed node cold plasma Drude model stub cutoff plasma frequency dispersion "ω² = ωp² + c²k²" OR "plasma frequency" time-domain TLM unmagnetized plasma node

| Source | Terms used | Results looked at | Nearest hit |
|---|---|---|---|
| Web search | the 34 queries above | about 340 summaries | Johns's node (1, 4); Mendoza and Muñoz (18); Vanneste 2001 (29, 30) |
| arXiv listing search (programming interface) | all:"wave automaton" AND all:Maxwell | 0 | none; Vanneste 2001 is not on arXiv under those words |
| HAL open archive search (programming interface) | title: "wave automaton" | 2 | the two 1993 papers of Sebbah, Sornette and Vanneste; not the 2001 one |
| Reference lists of sources read | Hein's two arXiv papers; Mangold; Duffy; Khashan | about 150 entries, by word search | Hein 1994; Chen, Ney and Hoefer 1991; Jin and Vahldieck (title only) |
| Papers citing Johns 1987, Vanneste 2001 or Mendoza and Muñoz | **not searched** | | |
| arXiv full-text search, Google Scholar, INSPIRE-HEP, IEEE Xplore full text | **not searched** (no tool for them in this session) | | |
| `REFERENCES.bib` and earlier notes in this folder | Johns, Bialynicki, D'Ariano, Mendoza, Vanneste, Sewell, Hein | none in `REFERENCES.bib` | the face-diagonal note (Bialynicki-Birula, D'Ariano group, Johns at abstract level); the delay-line note (scalar node, de Toro Arias and Vanneste) |

Could not be opened (refused, behind a wall, or not found): Johns 1987; Sewell and others 2004 and 2005 and
the Nottingham preprints on tetrahedral cells; Trenkic's thesis (1995); Rebel's thesis; Krumpholz and Russer's
papers; Nielsen and Hoefer; Vanneste 2001; the journal version of Bialynicki-Birula 1994; Hauser and Verhey
2017; Enders and Vanneste 2003; the University of Victoria pages and theses; Christopoulos's book; Hoefer's
reviews. Three Nottingham theses and the Munich dissertation were read from Internet Archive copies.

Scratch files (not in the repository; in the session's scratch folder, which a reboot can clear): `raw\`
downloads, `txt\` extracted texts, `scripts\check_scn.py` and `check_scn_all.py` the comparison with the printed matrix,
`check_disp.py` the speeds along three directions, `check_lb.py` and `check_hv.py` the two lattice Boltzmann
models). The main session ran `check_scn.py` and `check_scn_all.py` again the same day and got the same result
(the printed matrix in them is as this agent typed it from the two reprintings; the main session did not read
the sources).

## What was read, and how

| Source | Identifier | How far read |
|---|---|---|
| Herring, thesis, Nottingham 1993 | repository item 27911 (archived copy) | PDF text: Sec. 2.2 in full, Secs. 4.6.1 and 4.6.2. Equations partly broken in extraction. Not: the rest |
| Duffy, thesis, Nottingham 1993 | repository item 13658 (archived copy of the aggregator's file) | PDF text: Sec. 2.2.1 with Eq. (2.6) |
| Mangold, dissertation, TU München | university media server, document 601514 (archived copy) | PDF text, German: pp. 51–53 and 76–77, found by word search. Not: the rest |
| Salama, dissertation, Virginia Tech 1997 | handle 10919/30753 | PDF text: Ch. 1, Ch. 2 Sec. 2.4, Appendix A, Ch. 4 to Sec. 4.2 |
| Encyclopedia article on the method | English Wikipedia, page source | the section "3D TLM models" |
| Khashan, thesis, Nottingham 2015 | repository item 28509 (archived copy) | PDF text: Sec. 2.7 and the opening of Ch. 3, by word search |
| Simmons, thesis, Nottingham 2016 | repository item 33230 (archived copy) | PDF text: Sec. 4.2 in part |
| Hein | arXiv:math/0309261; arXiv:math/0006093 | TeX: abstracts, Introductions, part of Sec. 2 and the opening of Sec. 5 of the first; the S-matrix section of the second |
| Mendoza and Muñoz | arXiv:0806.2678 | TeX: the model section (vectors, fields, collision, equilibrium). Not: the expansion appendix, the tests |
| Rubiano Murcia, Salas Estrada and Hernandez Ortega | arXiv:2309.08068 | TeX: the two model sections |
| Bialynicki-Birula | arXiv:hep-th/9304070 | TeX: whole (short). **Not: the journal version** |
| Bisio, D'Ariano and Perinotti | arXiv:1407.6928 | TeX: Secs. 2 to 4 in part, "Phenomenological analysis" in part |
| Brun and Mlodinow | arXiv:2503.05998 | TeX: passages found by word search (lattice, walk, spin-1, speed, modes) |
| Vahala, Vahala, Soe and Ram | arXiv:2002.08450 | PDF text: Sec. II, Summary |
| Bakr, lecture slides | McMaster University, EE750 Lecture 5 (2003) | PDF text: the two slides on the 3D node |
| Bisio and others (arXiv:1601.04842); Raynal (arXiv:1703.05890); Yepez (arXiv:1612.09291); Sewell and others, arXiv:1601.02241 | as given | word search or abstract only; the last has nothing on the node's construction |
| Everything marked [abstract] or [title] | | not read |

## Verdict

**FOUND** for the cube-edge case: it is Johns's symmetrical condensed node, matrix for matrix (our relabeling
check against two printings; Johns's own paper at abstract level), with its derivation, unitarity, half-speed,
dispersion-free axes and spurious modes read in theses. "Derived by us" may stay as a statement of how we got
the rule; on the cube edges a claim that the node is ours may not.

**FOUND IN PART** for other link sets: the same kind of rule on the face diagonals with one polarization a step
(Mendoza and Muñoz; our reduction of their collision to 2P − 1 is ours); circuit-built nodes on triangles,
tetrahedra and deformed cells; lossless rules for light on the body diagonals at a different speed, L/√3.

**NOT FOUND in this search (queries listed):** the two-polarization node on the 12, 8 or 24 steps; the general
rule S = 2P − 1 with its two conditions on the steps; a published remark that vector and scalar rules on one
lattice differ in speed; a turning-back phase or other mass term on a vector node; anything on the steps
(1,1,2). For these the sentence at the head may be written with a link to this note. "Nobody has done this"
may not.

**What would change the verdict:** the body of Vanneste 2001 (it may state the general vector rule, as the
1997 paper did the scalar one); the body of Johns 1987 and of Sewell and others 2005 (a regular tetrahedron
there gives the 4-link case); the Maxwell section of Bialynicki-Birula's journal paper; Hein 1994 and his 1997
workshop paper (cells with four faces; mass by stubs); Trenkic's thesis and Krumpholz and Russer's papers (the
projector language may be there); papers citing Mendoza and Muñoz (a two-polarization version may exist);
Christopoulos's book, not seen.

## Most worth the owner's reading time

1. **Herring's thesis, Sec. 2.2 (five pages).** The cube-edge node derived from four plain principles, the
   twelve output lines written out, and the half-speed sentence. It is our rule in engineers' words.
2. **Mendoza and Muñoz (arXiv:0806.2678), the model section.** The twelve face-diagonal steps, vectors at right
   angles to each step, "2 × equilibrium − old", and the speed 1/√2 of a cube edge: the nearest published
   relative of the diagonal case, with one polarization where ours has two.
3. **Bisio, D'Ariano and Perinotti (arXiv:1407.6928), Secs. 2 to 4.** Light on the body diagonals built the
   other way, from pairs of two-number fields, at L/√3 and with an unevenness the authors offer as a
   prediction. A target to compare against, not a support.
