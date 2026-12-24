# Prior-work search: a lossless hop rule on the twelve face diagonals whose long waves all travel at one speed (23 December 2026)

CLAUDE.md rules 1, 13, 15 and 19. Follows `prior_work_template.md`, with a reading table added as in
`regge_light_paths_2026-12-23.md`.

**The sentence it backs** (`sandbox/LOG.md`, 23 December 2026, the line for `face_rule_candidate_check.py`, which
ends "owed a closed form, a second reader and a prior-work search (rule 15)"). After this search the sentence that
may be written is:

> "Published proofs exclude a lossless hop rule on the twelve face diagonals with 2 numbers a point (D'Ariano and
> Perinotti 2014; D'Ariano, Erba and Perinotti 2017). For more numbers a point the published work we read gives no
> classification and says the problem is hard. Within the search recorded in
> `docs/reading/notes/2026-12-23_prior_work_face_diagonal_hop_rule.md` we did not find a published lossless
> one-speed rule on these twelve steps."

**Date of the search:** 23 December 2026 (UTC).

**Who searched:** an assistant agent (Claude), asked to read bodies and to rely on nothing from memory. Every
reading and inference of ours below is ours, unverified by any physicist. Outside work is a target, not a
confirmation, and a close number is not a result (rule 13).

**Labels used on every statement:**
**[body]** read in the paper's own text by this agent (the TeX source from arXiv unless said otherwise), with a locator;
**[body, fetch]** the publisher's page read through the fetch tool's summary, not line by line;
**[body, unreviewed]** read in the text of a self-published preprint that no journal has reviewed;
**[abstract]** the abstract, the arXiv listing page, or a search engine's summary only;
**[general]** general knowledge, to verify;
**[ours]** our inference or our own arithmetic, unverified.

## The object

In the words of the record: a hop rule on the web (the face-centered cubic lattice; the twelve steps are all
arrangements of (±1, ±1, 0)), with a list of s numbers at every point, that loses nothing, and whose long waves
all travel at one speed in every direction. In the standard words: a discrete-time quantum walk, also called a
linear quantum cellular automaton, ψ(t+1, x) = Σ_h A_h ψ(t, x − h), with U(q) = Σ_h A_h exp(i q·h) unitary for
every q, and with Σ_h A_h = 1 and first moments B_i = Σ_h h_i A_h that are Hermitian and satisfy
B_i B_j + B_j B_i = 2 v² δ_ij. The candidate of 23 December has s = 8, splits into two rules with s = 4, and
v = √(2/3) cube edges a tick. It is a candidate, not a result.

## The answers in short

1. **Not found.** Within the search below we did not find a published lossless rule on the twelve face-diagonal
   steps whose long waves obey the Weyl, Dirac or Maxwell equation, or any one-speed massless wave.
2. **A published theorem covers the smallest case, and it is a no.** D'Ariano and Perinotti's lattice with twelve
   neighbors, which they call "rhombohedral", has exactly the relations of the twelve face diagonals, and their
   Appendix A proves that no lossless rule with 2 numbers a point exists on it. D'Ariano, Erba and Perinotti (2017)
   name the twelve steps outright (the corners of a cuboctahedron, "all the signed permutations" of (1, −1, 0)) and
   exclude them again. **[body]** Both proofs are for 2 numbers a point only.
3. **The candidate is outside those theorems, on two counts.** It has 4 numbers a point (the proofs use 2 at their
   first step), and each of its two halves puts unequal weight on the three planes of steps, which the published
   definition of "isotropic" forbids. So nothing we read contradicts it, and nothing we read confirms it. **[ours]**
4. **For more than 2 numbers a point the published work stops.** The same group builds its 4-number rules by
   joining two 2-number rules on the body diagonals and says so; Erba's thesis says solving the conditions for
   4 numbers on arbitrary lattices "is in general a hard computational problem"; Raynal says the 4-number case is
   not completely solved. **[body]**
5. **The condition the candidate was searched with is the published one.** Bialynicki-Birula's 1994 paper uses
   the same three statements (the matrices sum to the identity; the first moments are Hermitian; they
   anticommute). There they are proved from losslessness and symmetry for 2 numbers on the body diagonals; here
   they were imposed. **[body]** for the paper, **[ours]** for the comparison.
6. **The speed matches the published pattern.** Bialynicki-Birula's speed is one cube edge a tick for a step √3
   long; the Pavia group's is a step a tick divided by √d in d dimensions. The candidate's √(2/3) is its step,
   √2, over √3. **[body]** for the two published speeds, **[ours]** for the comparison.
7. **The nearest published things** are a Weyl rule whose points at one time form a face-centered cubic lattice
   but which steps along four tetrahedral directions and is, by its authors' own account, not lossless (Foster and
   Jacobson 2016); the theorems of item 2; and lossless rules on triangular, honeycomb and tetrahedral grids that
   keep 2-number spinors by placing them on edges or faces (Arrighi and others 2018, 2024). None is the rule
   itself.
8. **Several things given from memory in the request were wrong or loose** and are corrected in their own
   section below.

## What the theorems prove and what they assume

### D'Ariano and Perinotti, Phys. Rev. A 90, 062106 (2014), arXiv:1306.1934

- **The assumptions.** Linearity, unitarity (lossless), locality, homogeneity and isotropy. **[body]** Sec. II
  ("QCAs and symmetries"), the list that opens the requirements.
- **What "isotropic" means there.** A group L of symmetries of the lattice that carries any step of S₊ (one of
  each pair of opposite steps) to any other, together with a faithful unitary representation U of L on the s
  numbers, such that Σ_h T_h ⊗ A_h = Σ_h T_{l(h)} ⊗ U_l A_h U_l† for every l in L. **[body]** Sec. II, the
  covariance condition. In plain words: turning the lattice must be undone by a fixed change of basis of the
  numbers. It follows that every step in S₊ carries the same weight. **[ours]** (a change of basis does not change
  a matrix's size); the paper states the same for its own solution: "A necessary condition for isotropy is that"
  the strengths α of all steps are equal. **[body]** Appendix A, the body-centered case.
- **The three lattices.** "For d = 3, the only Cayley graphs are the primitive cubic (PC) lattice ..., the body
  centered cubic (BCC), ... and the rhombohedral, having six generators" h₁ ... h₆ "with relators h₁ − h₂ = h₄,
  h₂ − h₃ = h₅ and h₃ − h₁ = h₆. The corresponding coordination numbers are 6, 8, and 12". **[body]** Sec. IV.
  With h₁ = (1,1,0), h₂ = (1,0,1), h₃ = (0,1,1) these relations give h₄ = (0,1,−1), h₅ = (1,−1,0),
  h₆ = (−1,0,1), and the six with their opposites are exactly the twelve face diagonals. **[ours]**, by hand; the
  handoff of 22 December said the same. The paper adds that other lattices are these three "modulo stretching
  transformations that do not change the graph". **[body]** Sec. IV. The words "face-centered" do not appear in
  the paper. **[body]** (searched in the source).
- **Smallest size.** With 1 number a point the only isotropic lossless rule is "the trivial automaton"; "From now
  on we will then consider the simplest nontrivial automaton, having s = 2". **[body]** end of Sec. III.
- **The result.** "The unitarity conditions are very restrictive, and allow for a solution only on one out of
  three possible Cayley graphs", the body-centered one, with four solutions. **[body]** Sec. IV.
- **The proof for twelve neighbors.** Appendix A opens: "we study the unitarity conditions ... for s = 2 ... and
  we prove the impossibility of a unitary solution on the PC and on the rhombohedral lattices." Its first step:
  the condition for a displacement of two equal steps has one term, |A_h||A_−h| = 0, and "since s = 2 and by
  definition the |A_±h|'s are non-null" each matrix has rank one. The subsection "The rhombohedral case" then
  shows the remaining conditions contradict one another and ends "This proves the impossibility of a unitary
  automaton on the rhombohedral lattice." **[body]** Appendix A, opening and third subsection. The argument is
  printed as a sketch ("It turns out that there are only two ways of arranging the couples"); we did not
  reproduce it. As printed, that subsection uses rank one (so s = 2) and that all twelve matrices are non-zero; it
  does not use equal weights. **[ours]**, our reading.
- **More than 2 numbers.** Not classified. The Dirac rule is made by joining two Weyl rules. **[body]** the title
  of Sec. V and the opening of Appendix B; neither read further.
- **Its own speed, short waves and extra slow waves.** "the speed of light c is slower than the causal speed"
  (one site a tick) "by a factor √3. Indeed, isotropy is recovered only in the relativistic limit"; "the
  rescaling factor in the general case is √d"; and in the three-dimensional rule's plot of frequency against
  wave vector, "in addition to the central ball ... one can notice four balls corresponding to the
  so-called Fermion-doubling". **[body]** Sec. VII ("The relativistic limit"), one passage.

### D'Ariano, Erba and Perinotti, Phys. Rev. A 96, 062101 (2017), arXiv:1708.00826

- "We present a thorough classification of the isotropic quantum walks on lattices of dimension d = 1, 2, 3 with
  a coin system of dimension s = 2. For d = 3 there exist two isotropic walks", both on the body-centered
  lattice. **[body]** abstract and the proposition titled "Classification of the isotropic QWs ...".
- The earlier paper had used a "technical assumption" about how the lattice sits in space and "most of the
  derivation did not use the isotropy principle"; this one uses isotropy from the start and drops that
  assumption. **[body]** Introduction.
- The twelve steps by name: the list of candidate step sets with tetrahedral or octahedral symmetry includes
  "The cuboctahedron, whose vertices are all the signed permutations of the coordinates of" α(1, −1, 0); "for
  v₀ ∈ {v_s, v_b, v_c, v_to} condition ... is not violated, thus excluding the cases of S₊ = O_L(v₀)".
  **[body]** Appendix A, first subsection. The reason given is that a symmetry group containing a threefold turn
  cannot be represented on 2 numbers in the way the conditions demand (the proposition just before that list).
  The remaining symmetry groups are treated in later subsections, which we did not read line by line; the main
  proposition's statement that the admissible lattice is unique rests on them.
- Scope: s = 2 throughout. **[body]** ("From now on we will restrict to s = 2").

### Bialynicki-Birula, Phys. Rev. D 49, 6920 (1994), arXiv:hep-th/9304070

- The rule: 2 numbers a point, eight steps (±1, ±1, ±1) "to eight nearest sites". He calls the lattice "cubic";
  later authors call it body-centered. **[body]**, the opening of the massless case.
- The conditions: Σ_h W(h) = 1 ("a homogeneous wave function does not change in time", his assumption A); the
  matrices s_i = Σ_h h_i W(h) "must be hermitian"; and, from losslessness and "the equivalence of all ... lattice
  directions (assumption B)", every W†(h)W(h) has the same eigenvalues (1/4 and 0) and s_i s_j + s_j s_i = 2δ_ij.
  **[body]**, the passage "I shall show now that for every set of 2 × 2 matrices ...". So equal treatment of all
  steps is an assumption there too, and the one-speed condition is a consequence for 2 numbers.
- Speed: c = a/Δt, with a the cube edge and steps √3 a long. **[body]**
- The face-centered lattice is not discussed: the words "face" and "fcc" do not occur. **[body]** (searched in
  the source). The arXiv listing has one version (April 1993) under the title "Dirac and Weyl Equations on a
  Lattice as Quantum Cellular Automata", and that text does not contain the word "Maxwell". The journal version's
  title adds Maxwell; **the journal text was not read**, so what it does for light is not checked here.

### What the same literature says about more than 2 numbers a point

- Bisio, D'Ariano, Perinotti and Tosini (arXiv:1601.04832): "Instead of deriving the most general QCAs with
  s > 2", the Dirac rule is obtained "from the local coupling of two Weyl automata". **[body]** Sec. VI. Light
  is modeled as "a correlated pair of Fermions evolving according to the Weyl QCA", on the body-centered lattice,
  not as a rule of its own on another lattice. **[body]** Sec. VII.
- Erba's thesis (Pavia, manuscript of 24 January 2018): "Finding a solution of the unitarity conditions ... for
  s = 4 and for arbitrary graphs is in general a hard computational problem. One can use the Weyl QWs as building
  blocks". **[body]** Sec. 4.3 (PDF text extraction). The cuboctahedron appears there only in the same exclusion
  for 2 numbers.
- Raynal (Phys. Rev. A 95, 062344, 2017; arXiv:1703.05890): "D'Ariano et al. extended Bialynicki-Birula's and
  Meyer's no-go results to the rhombohedral lattice"; "our technique can directly be used for all Bravais
  lattices"; and, of 3 and 4 numbers on the body diagonals, "More efforts will be required to solve completely
  the three and four-dimensional cases". **[body]** Introduction and Conclusion. ("Two-dimensional" and
  "four-dimensional" there count numbers a point, not space dimensions.)
- Farrelly and Short (Phys. Rev. A 89, 062109, 2014; arXiv:1312.2852): any massless lossless rule with 2 numbers
  a point obeys the Weyl equation for long waves, after "a simple relabeling of the coordinate axes" or under
  rotational symmetry, "regardless of the specific details of the evolution". For more numbers this fails: "it is not true that discrete evolutions with more than two extra degrees of freedom become
  relativistic", with a lossless 3-number example whose long waves obey H = J·P, J being the three spin-one
  matrices. **[body]** abstract, Sec. V and its subsection "More than two extra degrees of freedom". (That H has
  branches at the full speed both ways and one that does not travel: **[general]**, to verify.) So with 4
  numbers "one speed" is a condition that has to be imposed, as the search did. **[ours]**
- Mlodinow and Brun (Phys. Rev. A 97, 042131, 2018; arXiv:1802.03910): a rule made of three one-axis steps in a
  row lands on the body diagonals; requiring "that it be equally likely for the walker to move in any of the
  eight allowed directions" (their "equal norm condition") forces the three
  first-moment operators to anticommute and the internal space to have 4 numbers. **[body]** Secs. IV and V.A.
  Again equal treatment of all steps is the route to one speed.

### Where the candidate sits against each assumption

| Assumption, or first step, in the published proofs | The candidate (each half, 4 numbers) | The pair (8 numbers) |
|---|---|---|
| 2 numbers a point | No: 4. The rank-one step of both proofs does not apply | No: 8 |
| Opposite steps have matrices with nothing in common (\|A_h\|\|A_−h\| = 0) | Yes, to 6e-14: every A_h has rank 2 of 4, and A_h A_−h† = 0 | Yes: rank 4 of 8 |
| All twelve matrices non-zero | Yes | Yes |
| Equal weight on every step (needed for the published "isotropic") | **No**: 1/2, 1/6, 1/3 on the three planes | Yes: 2/3 each |
| The full covariance condition under a symmetry group | Cannot hold, since the weights differ **[ours]** | **Not checked** |
| Σ_h A_h = 1 | Yes, to 6e-15 | Yes |

The middle and right columns are **[ours]**: a scratch script read the saved matrices
(`sandbox/out/face_rule_face_8_block1_4.npy`, `..._block2_4.npy`, `face_rule_face_8.npy`) and printed ranks,
weights and the products. It also showed that within one step the two non-zero singular values are equal
(1/2, 1/√12 or 1/√6 by plane), so each A_h is a number times a matrix that keeps lengths on half the space. The
script is not in the repository (scratch folder, named in the search table); if the check is to be kept it needs
a copy in `sandbox/` and a line in `sandbox/LOG.md`.

## The neighbors

**Nearest in lattice: Foster and Jacobson, "Spin on a 4D Feynman Checkerboard" (arXiv:1610.01142; published
version DOI 10.1007/s10773-016-3170-0; a later paper cites it as Int. J. Theor. Phys. 56, 129, 2017, to
verify).** A discrete Weyl equation on a four-dimensional lattice tilted so that time runs along its long
diagonal. "The spatial lattice at
one time is a face-centered cubic (fcc) lattice." Each tick the particle steps along one of four tetrahedral
directions at "three times the speed of light", with amplitude given by a spin projector. Its long-wave limit is
the Weyl equation. **[body]** Sec. "Lattice" and abstract. But: "our scheme has a serious flaw: the discrete
propagator is not unitarity"; a state on one point has norm 1/2 after one step. They contrast it with
Bialynicki-Birula's lossless rule. **[body]** Sec. "Discussion". Why it is not the rule: four steps, not the
twelve face diagonals; lossy. Their earlier paper (arXiv:hep-th/0310166, "Propagating spinors on a tetrahedral
spacetime lattice") is an earlier form of the same construction. **[abstract]**

**Nearest in kind: the two theorems above.** They are about exactly this type of rule on exactly these twelve
steps and say no for 2 numbers.

**Other grids with lossless rules and a Dirac limit.**

- Arrighi, Di Molfetta, Márquez-Martín and Pérez, Phys. Rev. A 97, 062111 (2018), arXiv:1803.01015: honeycomb and
  triangular lattices in two dimensions. They cite the 2017 theorem ("only the square lattice supports the Dirac
  equation" for 2 numbers) and say their rule "circumvents this no-go theorem ... by making use of
  two-dimensional spinors which lie on the edges shared by adjacent triangles", that is, by more numbers per
  cell. **[body]** Introduction. The same way out as the candidate's (more numbers than 2), in two dimensions.
- Jay, Debbasch and Wang, Phys. Rev. A 99, 032113 (2019), arXiv:1803.01304: four lossless rules on triangular and
  honeycomb lattices with the Dirac equation as limit; two dimensions. **[abstract]**
- Nzongani, Eon, Márquez-Martín, Pérez, Di Molfetta and Arrighi, "Dirac quantum walk on tetrahedra",
  arXiv:2404.09840 (journal reference not on the arXiv page; to verify): three dimensions, 4 numbers on each
  tetrahedron. The tetrahedra are six pieces of a cube, and "our strategy here will be to ... recover" the known
  rule on the cubic lattice; the amplitudes sit "in the middle of the small cubes and at the center of their
  faces" and move along the cubic grid. **[body]** Sec. II. Not the face-centered web's twelve steps.
- Chandrashekar, Scientific Reports 3, 2829 (2013), arXiv:1309.3911: 2-number rules on square, cubic,
  triangular and kagome lattices made of one-axis steps in turn. **[body]** (searched in the source; no
  face-centered lattice).
- D'Ariano, Mosco, Perinotti and Tosini, arXiv:1603.06442: "only the body-centred cubic lattice (BCC) allows one
  to define a QW satisfying the above assumptions". **[body]** (one sentence, citing the 2014 paper).
- D'Ariano, Erba and Perinotti, "Chirality from quantum walks without quantum coin", arXiv:1902.10227: 1-number
  rules on larger groups whose coarse-grainings are the known 2-number rules; only the square and body-centered
  lattices appear. **[body]** (searched in the source).

**Lattice gases and lattice-Boltzmann work (classical).**

- The twelve face-diagonal velocities are a standard set: "D3Q13" is the rest particle plus these twelve
  (d'Humières, Bouzidi and Lallemand, Phys. Rev. E 63, 066702, 2001). **[abstract]** (titles and later papers'
  descriptions; the paper itself not read).
- The four-dimensional face-centered hypercubic lattice (the D4 lattice) was brought in for three-dimensional
  fluids because, as later papers put it, no regular three-dimensional lattice makes the fourth-order tensor of
  its velocities isotropic (d'Humières, Lallemand and Frisch, Europhys. Lett. 2, 291, 1986; Frisch, d'Humières,
  Hasslacher, Lallemand, Pomeau and Rivet, Complex Systems 1, 1987, pages 648 to 707 as Boghosian and Taylor's
  reference list gives them). **[abstract]** (search summaries of later papers; neither original read). This
  is a statement about fluids, which need the fourth-order tensor. A first-order wave needs only the first
  moments, so it does not bear on the candidate's long-wave speed; it is in line with the candidate's short
  waves being uneven. **[ours]**

**Quantum lattice gases and quantum lattice-Boltzmann.**

- Meyer, J. Stat. Phys. 85, 551 (1996), arXiv:quant-ph/9604003: one dimension. **[abstract]**
- Boghosian and Taylor, arXiv:quant-ph/9604035 (journal reference to verify: the search could not confirm
  Phys. Rev. E 57, 54): lossless lattice-gas rules for the many-particle Schrödinger equation on "Cartesian
  lattices of arbitrary dimension"; the hypercubic lattice is cited only as classical background. **[body]**
  (searched in the source).
- Yepez, arXiv:quant-ph/0210093: a lossless collide-and-stream rule for the three-dimensional Dirac equation on a
  cubic lattice, streaming along the axes; it describes Bialynicki-Birula's rule as on "a body-centered cubic
  lattice". **[body]** (searched in the source). Yepez's fluid lattice gas of 2015 (Phys. Rev. E 92, 033302) is
  reported to use the face-centered hypercubic lattice, for a fluid and with measurement, not a lossless wave
  rule. **[abstract]** (a search summary only).
- Succi and Benzi, Physica D 69, 327 (1993). **[abstract]**
- We found no quantum lattice-gas or quantum lattice-Boltzmann rule on the twelve-velocity or the hypercubic
  set whose limit is the Weyl, Dirac or Maxwell equation.

**Other things looked at.**

- Finite-difference Maxwell solvers on face-centered grids exist and report more even dispersion than cubic
  grids (Potter and Nauta, IEEE Trans. Antennas Propag. 61, no. 4, 2013, DOI 10.1109/TAP.2012.2234074; the
  group's scalar-wave paper, DOI 10.1016/j.jcp.2011.04.027). **[abstract]** These are numerical schemes, not
  lossless one-step rules of the kind searched for.
- The transmission-line-matrix method's "symmetrical condensed node" (Johns, IEEE Trans. Microwave Theory Tech.
  35, 370, 1987) is a lossless scatter-and-step rule for Maxwell's equations with 12 numbers a point on the cubic
  lattice. **[general]**, to verify; only its abstract was seen. No face-centered version was found.
- Lattice fermions on "hyperdiamond" lattices (Bedaque, Buchoff, Tiburzi and Walker-Loud, arXiv:0804.1145;
  Kimura and Misumi, arXiv:0907.3774 and arXiv:0907.1371 as the search summary gave them, authors to verify;
  arXiv:0812.0332 is withdrawn in favor of the first of these). **[abstract]** These are
  actions for a path integral in four Euclidean dimensions, not one-tick lossless rules.
- Croes, "A 4D 24-Cell Quantum Cellular Automaton with Emergent Fermions, Gauge Fields, and Regge Gravity",
  Zenodo, 14 January 2026 (record 18247229). A rule on the 24 nearest neighbors of the D4 lattice with 4 numbers
  a point, written as a sum over the 24 steps of projectors (1 + n·Γ)/2 "normalized such that" they sum to the
  identity, followed by a local rotation; it claims a Dirac equation for long waves. **[body, unreviewed]**
  Secs. 3.3 and 4.1 to 4.7. The text calls the step unitary and gives no proof. By our arithmetic, if each
  matrix is such a projector divided by 12, the sum of A†A over the 24 steps is 1/12 of the identity, not the
  identity, so the step as written loses norm; this is the same defect Foster and Jacobson report for their
  projector rule. **[ours]**, by hand, on our reading of a definition whose symbols did not all survive text
  extraction.
- Kulkarni, "Defect Migration in the D4 Vacuum Lattice: Hop Parity, Site Symmetry, and Soliton Kinematics",
  Symmetry 18(9), 1571 (2026), DOI 10.3390/sym18091571 (found among the papers citing Bialynicki-Birula). Its
  rule for motion is a postulate ("advances by one nearest-neighbor bond of D4 per update"), and "No such
  operator is constructed here". Its Sec. 3.4 describes a walk of the standard kind: "three conditional shifts
  along the cubic axes of the void sublattice" and a coin, needing four internal states that the paper says it
  cannot yet identify. **[body, fetch]** So it does not contain a rule on the twelve face diagonals. The
  publisher's page refused a direct download; the reading is the fetch tool's. See also
  `kulkarni_d4_2026-12-23.md` for the same author's two preprints.
- Topa, "Fermionic quantum field theories as probabilistic cellular automata in three dimensions",
  arXiv:2609.14749 (an independent researcher's preprint): on the cubic lattice and in a different class of rule
  (classical bits with probabilities); reports that 2-number constructions give only fine-tuned isotropic points
  while "a four-component carried coin" gives "an exactly isotropic Weyl cone", with an unevenness at shorter
  waves that it finds unavoidable for 4 numbers in its class. **[body]** abstract, Introduction and its
  two-component theorem only. A neighbor in pattern (4 numbers where 2 fail), not in lattice.

## Corrections to the list given from memory

1. **"Weyl, Dirac and Maxwell quantum cellular automata, arXiv:1601.04832".** Two papers by Bisio, D'Ariano,
   Perinotti and Tosini sit side by side. arXiv:1601.04832 is "Free quantum field theory from quantum cellular
   automata: derivation of Weyl, Dirac and Maxwell quantum cellular automata", Found. Phys. 45, 1137 (2015).
   arXiv:1601.04842 is "Weyl, Dirac and Maxwell Quantum Cellular Automata: analitical solutions and
   phenomenological predictions ...", Found. Phys. 45, 1203 (2015), DOI 10.1007/s10701-015-9927-0. **[abstract]**
   (arXiv listing pages). We read the first in its body; the second not at all.
2. **"Quantum walks, Weyl equation and the Lorentz group"** is Bisio, D'Ariano and Perinotti, Found. Phys. 47,
   1065 (2017), arXiv:1707.08455. **[abstract]** It is about the symmetries of the body-centered Weyl rule, not
   about which lattices admit rules. Not read.
3. **"Jay, Debbasch, Di Molfetta".** The paper is by Jay, Debbasch and **Wang**. Di Molfetta is an author of the
   other triangular-lattice paper (Arrighi and others). **[abstract]** (arXiv listing pages).
4. **Bialynicki-Birula "on the body-centered cubic lattice".** Right in substance; his own word is "cubic", with
   steps to the eight sites (±1, ±1, ±1). **[body]** And the arXiv text has no Maxwell part.
5. **"Isotropy requiring equal treatment of all steps".** Confirmed as stated in three places (D'Ariano and
   Perinotti's Appendix A; Bialynicki-Birula's assumption B; Mlodinow and Brun's equal norm condition), each for
   the body diagonals. **[body]**
6. **"D3Q12/D3Q13".** D3Q13 is confirmed as rest plus the twelve face diagonals at abstract level; we did not
   find "D3Q12" as a named set.

## What weakens or qualifies the candidate

1. **Each half is not "isotropic" in the published sense.** A reader from this literature would say: the
   face-centered lattice admits no isotropic rule with 2 numbers; the candidate's 4-number halves treat the three
   planes unequally (1/2, 1/6, 1/3), so they are lossless rules whose long waves happen to have one speed, not
   isotropic rules. Only the pair of 8 numbers weighs the twelve steps equally, and whether the pair meets the
   covariance condition has not been checked. **[ours]**
2. **The published 2-number rule on the body diagonals is the stronger object.** It has fewer numbers, equal
   weights, a closed form, and a uniqueness proof. The candidate has none of the last three yet.
3. **One speed for long waves is all that was imposed.** For more than 2 numbers the published examples show
   that nothing further comes free (Farrelly and Short). The short waves of the candidate are uneven by its own
   check; the published body-diagonal rule's are too ("isotropy is recovered only in the relativistic limit").
   **[body]** for the published rule (D'Ariano and Perinotti, Sec. VII), **[ours]** for the comparison.
4. **It is a rule of the Weyl and Dirac kind, not of the Maxwell kind.** Every branch travels at ±v, with 2
   numbers of each hand in each half; that is the long-wave form of a massless Dirac field. In the published
   work light is built from pairs of such movers (Bisio and others), and a first-order Maxwell rule has a branch
   that does not travel (general knowledge, to verify). The candidate's check took "light's speed" from the
   published body-diagonal rule, which is of the same Weyl kind; so the statement that the two speeds are equal
   compares two movers of that kind, and neither rule is a rule for light in the published sense. **[ours]**
5. **Extra slow waves elsewhere have not been looked for.** The published body-diagonal rule has further wave
   vectors, away from zero, where the frequency returns to zero: "four balls corresponding to the so-called
   Fermion-doubling". **[body]** D'Ariano and Perinotti, Sec. VII. (Bakircioglu, Arnault and Arrighi,
   arXiv:2505.07900, "Fermion Doubling in Quantum Cellular Automata", is on this for such rules: title only.) The
   candidate's check sampled long waves and three short lengths, not the whole range of wave vectors. **[ours]**
6. **A rule that uses the twelve steps is easy to make if the tick is allowed three parts.** A step along x
   then y is a face-diagonal step in the xy plane; cycling xy, yz, zx over three ticks gives a lossless rule on
   the web built from the standard one-axis pieces (the construction used on the cubic and body-centered lattices
   by several of the papers above). The candidate differs by being one fixed rule every tick. This cheaper
   relative was not searched for by name. **[ours]**, to verify.
7. **Nothing found contradicts the candidate's existence.** The no-go proofs need 2 numbers.

## Where was searched

All on 23 December 2026 (UTC). No query carried the owner's name or the project's name.

| Source | Terms used | Results looked at | Nearest hit |
|---|---|---|---|
| Web search, standard | quantum walk face-centered cubic lattice Weyl equation continuum limit | 10 | Foster and Jacobson, arXiv:1610.01142 |
| Web search, standard | D'Ariano Perinotti "Derivation of the Dirac equation from principles of information processing" BCC lattice unique Weyl automaton rhombohedral | 10 | arXiv:1306.1934; Raynal, arXiv:1703.05890 |
| Web search, standard | quantum cellular automaton FCC lattice Dirac equation twelve nearest neighbors isotropic | 10 | none on that lattice |
| Web search, standard | Bialynicki-Birula "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata" body-centered cubic | 10 | arXiv:hep-th/9304070 |
| Web search, standard | Foster Jacobson "Spin on a 4D Feynman checkerboard" Weyl equation lattice fcc | 10 | arXiv:1610.01142, hep-th/0310166 |
| Web search, standard | quantum lattice Boltzmann OR "quantum lattice gas" Dirac OR Maxwell "face-centered" OR FCHC OR D3Q12 unitary | 10 | none on those sets |
| Web search, extended | "quantum walk" "fcc lattice" OR "face-centred cubic" OR "face-centered cubic" Dirac OR Weyl discrete-time unitary coin | 9 | none; Mlodinow and Brun (body-centered) |
| Web search, standard | isotropic quantum walks Cayley graphs coin dimension four classification Weyl Dirac "s=4" D'Ariano Erba Perinotti | 10 | arXiv:1708.00826; Erba's thesis; no classification for 4 |
| Web search, standard | Mlodinow Brun "Discrete spacetime, quantum walks and relativistic wave equations" body-centered cubic lattice internal space dimension | 10 | arXiv:1802.03910 |
| Web search, standard | FDTD "face-centered cubic" grid Maxwell equations isotropic numerical dispersion | 10 | Potter and Nauta 2013 |
| Web search, standard | Bialynicki-Birula Phys. Rev. D 49 6920 1994 "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata" photon lattice | 10 | the arXiv listing; nothing on the Maxwell part |
| Web search, standard | d'Humières Lallemand Frisch 1986 "Lattice gas models for 3D hydrodynamics" face-centered hypercubic FCHC isotropy fourth-rank tensor fcc not isotropic | 10 | later papers' summaries |
| Web search, standard | d'Humières Bouzidi Lallemand "Thirteen-velocity three-dimensional lattice Boltzmann model" D3Q13 fcc velocities | 10 | Phys. Rev. E 63, 066702 |
| Web search, standard | D3Q13 lattice Boltzmann velocity set "(±1,±1,0)" twelve velocities rest particle d'Humières 2001 face-centered cubic | 10 | later papers' descriptions |
| Web search, standard | Jay Debbasch Di Molfetta "Dirac quantum walks on triangular and honeycomb lattices" arXiv | 10 | arXiv:1803.01304 (authors corrected) |
| Web search, standard | Bisio D'Ariano Perinotti "Quantum walks, Weyl equation and the Lorentz group" Foundations of Physics arXiv | 10 | arXiv:1707.08455 |
| Web search, extended | unitary cellular automaton OR "quantum walk" cuboctahedron OR "twelve neighbours" OR "twelve neighbors" OR "close-packed" lattice Weyl OR Dirac OR Maxwell continuum limit | 9 | none |
| Web search, standard | quantum lattice gas algorithm Dirac equation three dimensions Yepez "relativistic path integral as a lattice-based quantum algorithm" lattice stream collide | 10 | arXiv:quant-ph/0210093 |
| Web search, standard | lattice fermions "F4 lattice" OR "body-centered hypercubic" OR hyperdiamond minimally doubled fermions Celmaster Neuberger Creutz Bedaque | 10 | arXiv:0804.1145 and Kimura's papers; nothing on "F4" |
| Web search, standard | "quantum walk" OR "quantum cellular automaton" "D4 lattice" OR "24-cell" OR "four-dimensional" face-centered hypercubic Dirac Weyl Cayley graph Z^4 | 10 | Croes, Zenodo 2026 |
| Web search, standard | Boghosian Taylor ...; Meyer "From quantum cellular automata to quantum lattice gases" ...; Succi Benzi "Lattice Boltzmann equation for quantum mechanics" ... (one query) | 30 | the three papers |
| Web search, standard | transmission line matrix TLM symmetrical condensed node unitary scattering matrix Maxwell; TLM on face-centred cubic OR tetrahedral OR "rhombic dodecahedron" mesh dispersion isotropy | 10 | Johns 1987; none face-centered |
| Web search, standard | "quantum lattice gas" OR "quantum lattice Boltzmann" FCHC OR "face-centered hypercubic" OR "fcc lattice" unitary collision streaming | 10 | Yepez 2015 (a fluid) |
| Web search, extended | quantum walk Dirac equation lattice more directions than coin dimension Clifford algebra "non-orthogonal" directions unitary conditions "Gram matrix" transition matrices Bravais lattices four-dimensional coin | 10 | none new |
| Papers citing the closest sources (Semantic Scholar's citation lists, titles only) | arXiv:hep-th/9304070 (195 titles), 1306.1934 (103), 1601.04832 (20), 1708.00826 (14), 1703.05890 (8), 1610.01142 (5) | all titles scanned for lattice words | Kulkarni 2026; Topa 2026; the triangular-lattice papers; none on the face-centered lattice |
| The closest sources' own reference lists | arXiv:1803.01015 (led to the 2017 theorem); arXiv:2609.14749 (Introduction) | | arXiv:1708.00826 |
| arXiv full-text search, Google Scholar, INSPIRE-HEP | **not searched** (no tool for them in this session) | | |
| `REFERENCES.bib` and earlier notes in this folder | Bialynicki, D'Ariano, Perinotti, Foster, Arrighi, Frisch, Yepez, Meyer, Succi, Raynal, Erba | none in `REFERENCES.bib`; the handoff of 22 December and `STATE.md` list D'Ariano and Perinotti's body as unread | this note reads it |

Scratch files (not in the repository; the folder can be cleared by a reboot):
`C:\Users\emily\AppData\Local\Temp\claude\s\411791297182\scratchpad\priorwork\` (`dl\` the downloaded sources,
`cites\` the citation lists, `check\theorem_assumptions_check.py` and its output `check\check_out.txt`).

## What was read, and how

| Paper | Identifier | How far read |
|---|---|---|
| D'Ariano and Perinotti 2014 | arXiv:1306.1934; DOI 10.1103/PhysRevA.90.062106 | TeX source: Secs. II to IV, one passage of Sec. VII, Appendix A opening, its first subsection in part, its third subsection in full. Not: Secs. V and VI, the rest of Sec. VII and of Appendix A, Appendices B and C |
| D'Ariano, Erba and Perinotti 2017 | arXiv:1708.00826; DOI 10.1103/PhysRevA.96.062101 | TeX source: abstract, Introduction, the main propositions, Appendix A opening and first subsection in part, Conclusions. Not: the solving of the conditions line by line, Appendix A's later subsections |
| Bialynicki-Birula 1994 | arXiv:hep-th/9304070; DOI 10.1103/PhysRevD.49.6920 | TeX source of the arXiv version: the massless and massive constructions and the continuum-limit argument. **Not: the journal version** |
| Bisio, D'Ariano, Perinotti and Tosini 2015 | arXiv:1601.04832; DOI 10.1007/s10701-015-9934-1 | TeX source: Secs. V and VI, opening of Sec. VII |
| Raynal 2017 | arXiv:1703.05890; DOI 10.1103/PhysRevA.95.062344 | TeX source: abstract, Introduction, opening of Sec. II, end of Sec. IV, Conclusion |
| Erba, PhD thesis, Pavia | https://iris.unipv.it/retrieve/e1f104fb-ccca-8c6e-e053-1005fe0aa0dd/PhDThesis.pdf (no DOI found) | PDF text extraction: title pages, Sec. 4.3 opening, a word search |
| Farrelly and Short 2014 | arXiv:1312.2852; DOI 10.1103/PhysRevA.89.062109 | TeX source: Introduction in part, Sec. V's two subsections |
| Mlodinow and Brun 2018 | arXiv:1802.03910; DOI 10.1103/PhysRevA.97.042131 | TeX source: Sec. IV, Sec. V.A, Discussion opening |
| Foster and Jacobson 2016 | arXiv:1610.01142; DOI 10.1007/s10773-016-3170-0 | TeX source: Sec. "Lattice" by word search, Discussion's passage on unitarity in full |
| Arrighi and others 2018 | arXiv:1803.01015; DOI 10.1103/PhysRevA.97.062111 | TeX source: Introduction |
| Nzongani and others 2024 | arXiv:2404.09840 | TeX source: abstract, Sec. II |
| Croes 2026 | Zenodo record 18247229 | PDF text extraction: Secs. 2.4 to 4.8 |
| Kulkarni 2026 | DOI 10.3390/sym18091571 | publisher's page through the fetch tool, two questions; its last 6 % not read |
| Topa 2026 | arXiv:2609.14749 | TeX source: abstract, Introduction, the two-component theorem |
| Boghosian and Taylor; Yepez 2002; Chandrashekar 2013; D'Ariano, Mosco, Perinotti and Tosini 2016; D'Ariano, Erba and Perinotti 2019; D'Ariano, Erba, Perinotti and Tosini 2015 (arXiv:1511.03992); Mlodinow and Brun 2020 (arXiv:2006.08927, arXiv:2011.05597); arXiv:2505.07900 | as given above | TeX source, word search for the lattice names only |
| Everything marked [abstract] | | listing pages or search summaries only |

## Verdict

**NOT FOUND**, with a published theorem beside it: found the neighboring results (A) D'Ariano and Perinotti 2014
and D'Ariano, Erba and Perinotti 2017, which prove that no lossless rule with 2 numbers a point exists on the
twelve face-diagonal steps; (B) Foster and Jacobson 2016, a Weyl rule on face-centered cubic time slices that
steps along four tetrahedral directions and is not lossless; (C) lossless Dirac rules on triangular, honeycomb
and tetrahedral grids that use more numbers per cell (Arrighi and others 2018, 2024; Jay, Debbasch and Wang
2019); within the search recorded here we did not find the face-diagonal rule itself, for any number of numbers
a point. The published theorem does not rule the candidate in or out: the candidate has 4 numbers a point and
unequal weights, and the theorem assumes 2.

The sentence at the head of this note may be written with a link to this note. "Nobody has done this" may not.

**What would change the verdict:**

- A search of arXiv full text, Google Scholar and INSPIRE-HEP for "face-centered cubic" or "cuboctahedron" with
  "quantum walk" or "unitary automaton"; none was possible here.
- The journal version of Bialynicki-Birula's paper (its Maxwell section), unread; and any later paper of his on
  a lattice rule for light, not searched for.
- The rest of Erba's thesis and the Pavia group's papers after 2019, for any rule with more than 2 numbers on a
  lattice other than the body-centered one.
- The later subsections of the 2017 paper's Appendix A, read line by line, to confirm that the twelve steps are
  excluded under every symmetry group and not only the tetrahedral and octahedral ones.
- A question to an author of the 2017 paper: is a lossless rule with 4 numbers a point on the cuboctahedron's
  twelve steps, one speed for long waves, unequal weights on the three planes, known? (An outward step; the
  owner's to decide.)
- A closed form of the candidate. If it turns out to be a known rule in disguise (for example the product
  construction of "What weakens", item 6, or two copies of a planar rule), the verdict becomes FOUND.
