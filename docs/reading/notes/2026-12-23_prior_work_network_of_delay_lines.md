# Prior-work search: a lossless network of delay lines with a turning-back node, as a wave and as a slowness near a mass (23 December 2026)

CLAUDE.md rules 1, 13, 15 and 19. Follows `prior_work_template.md`, with the reading table of
`2026-12-23_prior_work_face_diagonal_hop_rule.md` added.

**The sentence it backs** (to be placed by the main session wherever the record describes the network of delay
lines; no such sentence is in a tracked file yet). After this search the sentence that may be written is:

> "The network of delay lines is a published construction. Its node, S = cos θ (2/d) J − e^{iθ} F, is the
> scattering matrix of de Toro Arias and Vanneste (1997) without their node current, and, up to an overall phase,
> the vertex matrix of a quantum graph with a point potential (Kottos and Smilansky 1999). At θ = 0 it is the
> scalar node of the transmission-line-matrix method and of the digital waveguide mesh, and the vertex of the
> scattering and Grover quantum walks. The relation cos ω = cos θ C(k) and the non-traveling modes are
> published. Within the search recorded in `docs/reading/notes/2026-12-23_prior_work_network_of_delay_lines.md`
> we did not find this node on the 24 steps (1,1,2), nor a network whose links are longer near a mass and which
> gives the factor of two between light's delay and a clock's slowing."

**Date of the search:** 23 December 2026 (UTC).

**Who searched:** an assistant agent (Claude). Every reading and inference of ours below is ours, unverified by
any physicist. Outside work is a target, not a confirmation, and a close number is not a result (rule 13).

**Labels:** **[body]** read in the paper's own text by this agent (arXiv TeX source unless said otherwise), with a
locator; **[abstract]** abstract, listing page, repository record or a search engine's summary only;
**[title]** title only, not read; **[general]** general knowledge, to verify; **[ours]** our inference or arithmetic.

## The object ("ours")

Complex numbers on the links of a regular lattice, one for each direction of travel. At a point with d links the
d arriving numbers a become b = S a, S = cos θ (2/d) J − e^{iθ} F (J all ones; F sends what arrived along h back
out along −h). Each leaving number takes a whole number of sub-ticks to cross its link, and the number may differ
from link to link. Derived by us for equal delays: two traveling branches with cos ω = cos θ C(k), C(k) the mean
of cos(k·h) over the d steps; d − 2 modes at a point that do not travel; long waves at L/√3 a crossing in three
dimensions. Lattices of interest: the 12 steps (1,1,0), the 8 steps (1,1,1), the 24 steps (1,1,2). Use: delays
longer near a mass, and θ depending on the local delay.

A scratch check by this agent (random k and θ, 200 trials on each of the three step sets) reproduced the relation
to 1e-15 and the count d − 2 of modes with e^{−2iω} = e^{2iθ}, and confirmed the two matrix identities used in C.
**[ours]**; the script is in the scratch folder, not in the repository, and is not a registered result.

## The answers in short

- **A. Found.** θ = 0 is the vertex of the scattering quantum walk (Hillery, Bergou and Feldman 2003) and of the
  Grover walk; cos ω = C(k) and the d − 2 non-traveling modes are published for it (Higuchi, Konno, Sato and
  Segawa 2014; Inui, Konishi and Konno 2004).
- **B. Found.** θ = 0 with equal delays is the scalar node of the transmission-line-matrix method and of the
  digital waveguide mesh: reflection 2/d − 1, transmission 2/d; long-wave speed 1/√2 (two dimensions) and 1/√3
  (three) of the link speed; slower media made with a stub or self-loop at the node, not with longer links;
  meshes with 4 links (tetrahedral), 8 links (body diagonals) and a "cubic close-packed" one.
- **C. Found, exactly.** The node with θ is printed in de Toro Arias and Vanneste (1997), with the Klein-Gordon
  equation as its limit; the same matrix times a phase is the quantum-graph vertex with a point potential; the
  relation is printed for d = 2 (Strauch 2006) and for a rectangular lattice of wires (Exner 1996).
- **D. Partly found.** Lossless nodes with unequal link lengths are published (quantum graphs; feedback delay
  networks, lossless for any delays). Quantum walks in curved spacetime are published, on a fixed lattice with
  the metric in the node. The factor of two is published for a continuous medium (the polarizable vacuum).
  **Not found in this search:** slowing made by longer links near a mass, or the factor of two on any network.
- **E. Found.** Each weakness asked about is stated in print; two more are added (items 5 and 7).

## A. The plain node (θ = 0)

- Hillery, Bergou and Feldman, Phys. Rev. A 68, 032314 (2003), arXiv:quant-ph/0302161. States live on directed
  edges; each vertex is a lossless device. For n edges: "the amplitude to be reflected is r, and the amplitude to
  be transmitted through any of the other edges is t", with (n−1)|t|² + |r|² = 1 and (n−2)|t|² + r*t + t*r = 0;
  "for the case n = 3, possible values ... are r = −1/3 and t = 2/3". **[body]** Sec. "Vertices with more than two
  edges". Our node, r = (2/d) cos θ − e^{iθ} and t = (2/d) cos θ, meets both conditions for every θ. **[ours]**
  The paper's own word is interferometric; "scattering quantum walk" is the later name. Feldman and Hillery,
  Phys. Lett. A 324, 277 (2004), arXiv:quant-ph/0312062, use the same vertex. **[body]** (the vertex passage.)
- Higuchi, Konno, Sato and Segawa, J. Funct. Anal. (2014), arXiv:1401.0154. For the Grover walk on a crystal
  lattice, spec(U) = φ⁻¹(spec of the simple random walk) ∪ {1}^N ∪ {−1}^N with φ(x) = (x + 1/x)/2 and N infinite
  when the lattice has cycles; on Z^d, cos φ(k) = (1/d) Σ cos k_j; the limit density sits in a ball "of radius
  1/√d"; "localization is ensured" when the quotient graph has Betti number above one. **[body]** abstract,
  Propositions "key" and "cristalspec", the Corollary after them, Sec. 4. Per wave vector +1 and −1 each have
  multiplicity |E| − |V| of the quotient graph; for one point a cell and d links that is d/2 − 1 each, d − 2 in
  all. **[ours]** from their proposition. Worked examples there: square, triangular, hexagonal lattices only.
- Inui, Konishi and Konno, arXiv:quant-ph/0311118 (journal reference to verify): on the square lattice the four
  eigenvalues at each wave vector are −1, 1 and a pair with λ + 1/λ = −(cos ξ_m + cos ξ_n); "the key factor for
  the localization is due to the degeneration of eigenvalues". **[body]** abstract, Sec. "Eigenvalues". The minus
  sign is their shift convention. **[ours]**
- The same from quantum graphs. Equal edges: "the spectrum ... essentially consists of the values z such that
  cos √z lies in the spectrum of the corresponding discrete ... Laplacian", up to "the Dirichlet spectrum of the
  edges", which on Z^n is point spectrum for n ≥ 2 (Pankrashkin, arXiv:math-ph/0512090, Introduction and the Z^n
  example; journal reference to verify). **[body]** The plain vertex is "−δ_{jj'} + 2/v_i", "independent of k"
  (Kottos and Smilansky, Annals of Physics, arXiv:chao-dyn/9812005 of December 1998, the equation labeled
  "smatrix"; the journal year 1999 and pages are to verify). **[body]**
  "In the Neumann boundary condition, in the limit of edge length zero, we can see the Grover walk again"
  (Higuchi and others, "Quantum graph walks I", arXiv:1211.0803, Introduction; Tanner, arXiv:quant-ph/0504224,
  makes the same link). **[body]**
- Szegedy's 2004 paper: **[title]**. Not found in this search: the Grover or scattering walk worked out by name
  on the 12, 8 or 24 steps; the theorem above covers any crystal lattice.

## B. The engineering methods

- Node. "the reflected pulse at port one should have a reflection coefficient of −1/2", the other three 1/2 (a
  Virginia Tech dissertation's chapter "Review of Time Domain TLM", repository handle 10919/30753, author not
  identified here). **[body]** (PDF text.) The waveguide junction: V_J = (1/2) Σ (incoming) for four links,
  outgoing = V_J − incoming (Van Duyne and Smith, "The Tetrahedral Digital Waveguide Mesh", CCRMA copy; venue to
  verify). **[body]** (PDF text, badly spaced.) That is (2/d) J − F. **[ours]** For any dimension and for m equal
  lines (2/m): Enders and Vanneste, Int. J. Numer. Model. (2003). **[abstract]** (search summary; file not reachable.)
- Speed. "Both the rectilinear and the tetrahedral mesh ... model a wave speed of c = √(1/3) space samples per
  time sample" (Van Duyne and Smith). **[body]** The link speed is √3 times the wave speed at the bound for the
  rectilinear, octahedral and tetrahedral meshes, and √2 times in two dimensions (Bilbao, Stanford thesis "Wave
  and Scattering Methods for the Numerical Integration of Partial Differential Equations", online copy dated
  22 January 2002, Sec. 4.7 and Appendix A). **[body]** For Johns's 12-port node for light the mesh speed is half
  the link speed: **[general]**, to verify.
- Slower media. "shunt open circuited stubs are added to compensate the deficiency in capacitance" (the Virginia
  Tech chapter, shunt node); "self-loops, necessary when we are operating away from the CFL bound" (Bilbao, Sec.
  4.7). **[body]** So the engineering way to slow the wave is to park part of it at the node, not to lengthen
  the links. **[ours]**
- A difference scheme in disguise. The mesh "is mathematically equivalent to a finite difference scheme" (Van
  Duyne and Smith, abstract). **[body]** At the bound the cubic scheme reads U(n+1) + U(n−1) = (1/3) Σ over the six
  neighbors (Bilbao, Appendix A, with λ² = 1/3; the equation's middle is cut off in the page text), which is
  cos ω = C(k). **[ours]** for the last two steps.
- Other lattices. Four links (diamond): Van Duyne and Smith reduce it to a rule on "the twelve equally spaced
  junctions ... two time steps away", V_A = (1/4) z⁻²/(1 + z⁻² + z⁻⁴) Σ V_i. **[body]** Those twelve are the
  face-diagonal steps. **[ours]** Eight links (body diagonals): Bilbao's "octahedral mesh". **[body]** Sec. 4.7.
  "Rectilinear, tetrahedral, cubic close-packed and octahedral" meshes "suggested in the literature": Campos and
  Howard, IEEE Trans. Speech Audio Process. 13, 1063 (2005). **[abstract]** (repository record; that "cubic
  close-packed" means twelve links is **[general]**, to verify.) A 13-point scheme on the face-centered and a
  9-point scheme on the body-centered lattice: Hamilton and Bilbao (2013 conference paper). **[abstract]**
- Johns and Beurle 1971; Johns 1987; Hoefer 1985 (IEEE Trans. Microwave Theory Tech. 33, 882); Christopoulos's
  book (1995); Sewell and others on unstructured tetrahedral meshes (DOI 10.1109/TMTT.2005.848078): **[title]**,
  not read. What is said above comes from the sources named, not from them.
- Not found in this search: a waveguide or transmission-line mesh on the 24 steps (1,1,2).

## C. Mass by extra turning back

- **De Toro Arias and Vanneste, "A new construction for scalar wave equations in inhomogeneous media", J. Phys. I
  France 7, 1071 (1997), arXiv:cond-mat/9808099.** Scalar "currents" on the bonds of a lattice and a scattering
  matrix at each node, built from a discrete Huygens principle, time reversal, reciprocity and isotropy:
  s_kl = λ₁ − μ δ_kl, μ = e^{iθ}, λ₁ = (μ + 1/μ)/(2d + |ν|²) (their d is the dimension, so 2d links; ν couples a
  "node current" that "does not propagate"). **[body]** the equations labeled "scatt_iso", "coef_trans",
  "scatt_matrix". With ν = 0 this is our S, entry for entry. **[ours]**, checked numerically. The field obeys
  φ(t+τ) + φ(t−τ) = [2 cos θ/(2d + ν²)] [Σ_k φ(r_k, t) + ν² φ], "the discretized version of the Klein-Gordon
  equation", with c² = c₀² 2 cos θ/(2d + |ν|²), a² = 2(1 − cos θ)/τ², "c_max = c₀ (cos θ/d)^{1/2}", and "the role
  of the node current is to slow down the wave". **[body]** Sec. "Discussion of the wave equation". A plane wave
  in that equation with ν = 0 gives cos ω = cos θ C(k). **[ours]**; the cosine form is not printed (the word
  "dispersion" does not occur). The construction is said to hold on "a triangular lattice, a quasiperiodic
  lattice or even a random lattice"; the continuum limit is taken on the Cartesian one. **[body]** Earlier work:
  Sornette and others, Phys. Lett. A 178, 292 (1993); Vanneste, Sebbah and Sornette, Europhys. Lett. 17, 715
  (1992). **[title]** (from the reference list.)
- **Quantum graphs.** With a point potential λ_i at a vertex of v_i edges, σ = −δ_{jj'} + (1 + e^{−iω_i})/v_i,
  ω_i = 2 arctan(λ_i/(v_i k)) (Kottos and Smilansky, the same equation). **[body]** With θ = ω_i/2 this is e^{−iθ}
  times our S. **[ours]**, checked numerically. So θ is a point potential at the node seen at one wave number;
  in the quantum graph it falls as the wave number rises, in ours it is fixed.
- **The relation itself.** d = 2: "cos ω(k) = cos θ cos k", mass tan θ, speed cos θ (Strauch,
  arXiv:quant-ph/0508096, citing Meyer; journal reference to verify). **[body]** A rectangular lattice of wires
  with sides ℓ₁, ℓ₂ and a point potential c at every vertex: Σ_j (cos θ_j ℓ_j − cos kℓ_j)/sin kℓ_j − c/(2k) = 0
  (Exner, "Contact interactions on graph superlattices", arXiv:funct-an/9509001, the equation labeled "delta
  band condition", credited there to earlier work; journal reference to verify). **[body]** For ℓ₁ = ℓ₂ and
  tan θ = c/(4k) this is cos(kℓ − θ) = cos θ C. **[ours]**, by hand. Exner's form also covers unequal sides.
- Neighbors. A phase on one part of the three-state Grover coin on a line gives ω = φ ± arccos(−(1/3)(2 + cos k)
  cos φ) and keeps the non-traveling mode (Štefaňák, Bezděková and Jex, arXiv:1206.0881, Sec. 4). **[body]**
  The Klein-Gordon equation as the limit of the two-step law of a Dirac walk in 2+1 dimensions (Arrighi and
  Facchini, arXiv:1309.7773, abstract and Introduction). **[body]** O'Connor and Clune, transmission-line-matrix
  solutions of the Klein-Gordon equation (2001, 2002): **[abstract]** (search summary; files not reachable).

## D. Unequal delays, and gravity

- Unequal lengths are the normal case for quantum graphs: "The derivations ... are valid for any choice of the
  lengths", with S_B(k) = D(k) T, D diagonal with entries e^{ikL}, T the vertex matrices (Kottos and Smilansky).
  **[body]** That is our network at one frequency. **[ours]** In the time domain a feedback delay network "is
  lossless for any set of delays" when its feedback matrix is unitary, credited to Stautner and Puckette 1982
  (Schlecht and Habets, IEEE Trans. Signal Process. 2017, arXiv:1606.07729, abstract and the lemma "Any unitary
  matrix A is unilossless"). **[body]** So "lossless for any choice of delays" is a published theorem.
- Quantum walks in curved spacetime. Di Molfetta, Brachet and Debbasch, Phys. Rev. A 88, 042301 (2013),
  arXiv:1212.5821: angles depending on place and time, limit "a massless Dirac fermion in an arbitrary
  gravitational field", one space dimension; the density "closely follows null geodesics" of a Schwarzschild
  metric. **[body]** Arrighi, Facchini and Forets, arXiv:1505.07023; Arrighi and Facchini, arXiv:1609.00305;
  Arrighi, Di Molfetta and Facchini, arXiv:1711.04662: the lattice is fixed and the metric sits in the node ("the
  local coin operator dictates that speed"). **[body]** (abstracts and a word search.) None of the four contains
  the words redshift, time dilation, deflection, Shapiro or clock. **[body]** (word search.)
- The factor of two, in a continuous medium. Puthoff, "Polarizable-Vacuum (PV) representation of general
  relativity", arXiv:gr-qc/9909037 (Found. Phys. 2002, pages to verify), after Wilson and Dicke: light's speed is
  c/K; rods shorten and clocks slow so that "the measured velocity of light ... renormalizes from its 'true'
  value c/K to the value c"; K ≈ 1 + 2GM/rc²; redshift, bending of light and Mercury's perihelion follow.
  **[body]** (PDF text; the square-root signs did not survive extraction, so "rods and clocks each by √K" is read
  from Eq. (15), where two equal factors multiply to K: to verify on the page.) So a clock slows by GM/rc² and
  light by 2GM/rc². **[ours]** from those lines. Not a lattice; a search summary says an encyclopedia classes
  the approach as outside the mainstream. **[abstract]**
- Unreviewed: a forum post, "Toy model: gravity as network latency in a computational graph". **[abstract]**
  (search summary only.) Regge's blocks with unequal edges: `regge_light_paths_2026-12-23.md`, not searched again.
- **Not found in this search:** delays longer near a mass on a network of lossless nodes; θ tied to the local
  delay; the factor of two derived on any network, mesh or walk.

## E. Weaknesses the published work already states

1. **Non-traveling modes.** d − 2 of the d numbers at a point never leave: the Grover walk's eigenvalues ±1
   and its localization (A above). The engineering name is spurious or parasitic modes (Nielsen and Hoefer, IEEE
   Trans. Microwave Theory Tech. 41, 1375, 1993: **[abstract]**; Bilbao, Appendix A, hexagonal scheme: **[body]**,
   where the energy let into them "must vanish as the grid spacing ... is decreased").
2. **Short waves are uneven.** "frequency- and direction-dependent plane wave propagation speed dispersion error"
   (Van Duyne and Smith). At a wavelength of four links the phase speed is off by up to 7 per cent on the cubic
   mesh and 5 per cent on the eight-link mesh, with none along the eight diagonals and the six axes respectively
   (Bilbao, Appendix A, Figures A.8 and A.9). **[body]**
3. **Two sub-lattices.** At the bound the cubic and the eight-link scheme each split into "two mutually
   exclusive subschemes" (Bilbao, Appendix A). **[body]** That is the mark of bipartite wiring; what happens on
   the 12 and 24 steps, which are not bipartite, was not read anywhere. **[ours]**
4. **Changes of spacing reflect.** Where mesh density changes "the waveguide mesh cannot be made consistent with
   the wave equation" at edges and corners; "numerical reflection should be minimal, and should vanish in the
   limit" (Bilbao, Sec. 4.9.5). **[body]** That a change of speed over less than a wavelength reflects part of
   any wave: **[general]**, to verify.
5. **Irregular delays scatter.** Quantum graphs with generic lengths are studied for "the connection between
   random matrix theory and the underlying chaotic classical dynamics" (Kottos and Smilansky, abstract).
   **[body]** Schanz and Smilansky (2000) are cited for localization on a random chain (Higuchi and others,
   "Quantum graph walks I", Introduction: **[body]** for the citation only), and the 1990s wave automaton was
   used for Anderson localization (Sebbah, Sornette and Vanneste 1993: **[title]**).
6. **A scalar has no polarization or spin.** The engineering node for light has 12 ports, "two field
   polarisations" on each of six faces (encyclopedia article on the method, through the fetch tool).
   **[abstract]** Scalar waves "need only one type of current"; a spinor or a vector field needs several (de Toro
   Arias and Vanneste, Introduction). **[body]**
7. **Speed and mass are tied.** In the 1997 construction "the mass, the velocity or the potential remain
   correlated" until a second node current is added. **[body]** Introduction. Ours has the same tie: the
   long-wave speed carries a factor (cos θ)^{1/2}. **[ours]**

## Where was searched

All on 23 December 2026 (UTC). No query carried the owner's name or the project's name. Web search, standard
mode, 30 queries, about ten summaries read for each (verbatim, numbered, a bold slash between queries):

- (1) Hillery Bergou Feldman "Quantum walks based on an interferometric analogy" scattering quantum walk arXiv **/** (2) Higuchi Konno Sato Segawa "Spectral and asymptotic properties of Grover walks on crystal lattices" spectral mapping localization arXiv **/** (3) transmission line matrix TLM scalar node scattering matrix propagation velocity 1/sqrt(2) 1/sqrt(3) stubs Hoefer review "The Transmission-Line Matrix Method—Theory and Applications"
- (4) digital waveguide mesh tetrahedral "cubic close-packed" octahedral mesh topologies dispersion Campos Howard room acoustic **/** (5) Tanner "From quantum graphs to quantum random walks" unitary bond scattering matrix arXiv **/** (6) Di Molfetta Brachet Debbasch "Quantum walks as massless Dirac fermions in curved space-time" Schwarzschild
- (7) Feldman Hillery "Scattering theory and discrete-time quantum walks" Physics Letters A 324 277 arXiv quant-ph **/** (8) Inui Konishi Konno "Localization of two-dimensional quantum walks" Grover walk arXiv quant-ph degenerate eigenvalue **/** (9) Grover walk generalized coin phase "I - (1 - e^{i" lattice dispersion relation mass Klein-Gordon scattering quantum walk reflection phase
- (10) Klein-Gordon equation transmission line matrix TLM model stub dispersion "Klein-Gordon" lossless node **/** (11) quantum graph equilateral spectrum "cos" eigenvalue transition matrix discrete Laplacian von Below Cattaneo Pankrashkin Kirchhoff vertex scattering matrix 2/d - delta **/** (12) "quantum walk" curved spacetime lattice gravitational redshift OR "Shapiro delay" OR "light deflection" factor of two discrete model refractive index
- (13) Puthoff "Polarizable-vacuum (PV) approach to general relativity" refractive index K clocks rods light speed c/K factor of two deflection **/** (14) Sewell Wykes Benson Christopoulos Thomas Vukovic "Transmission-line modeling using unstructured tetrahedral meshes" IEEE Trans Microwave Theory Tech **/** (15) Nielsen Hoefer "Generalized dispersion analysis and spurious modes of 2-D and 3-D TLM formulations" spurious modes
- (16) Hamilton Bilbao "On finite difference schemes for the 3-D wave equation using non-Cartesian grids" face-centered cubic body-centered cubic dispersion **/** (17) Hoefer 1985 "Transmission-Line Matrix Method" theory and applications IEEE MTT-33 882 velocity of waves on mesh 1/sqrt(2) open-circuited stub permittivity pdf **/** (18) lossless feedback delay network unitary feedback matrix lossless for arbitrary delay lengths "unilossless" Schlecht Habets
- (19) discrete-time quantum walk dispersion relation "cos" omega = cos theta cos k Dirac equation mass coin angle Klein-Gordon Strauch "Relativistic quantum walks" **/** (20) network of transmission lines OR delay lines discrete model gravitational time dilation light bending variable link delay "refractive index" lattice analog gravity scattering network **/** (21) massive scattering quantum walk Grover walk self-loop "lazy" lattice dispersion relation effective mass Klein-Gordon continuum limit d-dimensional
- (22) TLM mesh "velocity" "1/√2" OR "c/√2" OR "1/sqrt(2)" two-dimensional shunt node network velocity link line Johns Beurle low frequency "slow-wave" dispersion 45 degrees no dispersion **/** (23) Enders "Huygens' principle" transmission line matrix scalar node n dimensions reflection coefficient arXiv "discrete Huygens" propagation model **/** (24) O'Connor Clune "Klein-Gordon" TLM "transmission line matrix" International Journal of Numerical Modelling 2001 2002 stub anchored string
- (25) "quantum graph" OR "metric graph" unequal edge lengths model of curved space OR gravity wave propagation effective metric continuum limit "edge lengths" **/** (26) TLM "symmetrical condensed node" pulses travel "twice" OR "half" velocity link lines free space Δl/Δt = 2c scalar acoustic TLM 3D node velocity c/√3 **/** (27) "toy model" gravity as network latency computational time dilation half of light bending delay lattice forum post
- (28) Grover walk OR "scattering quantum walk" on "face-centered cubic" OR "body-centered cubic" OR "fcc lattice" OR "bcc lattice" spectrum localization flat band **/** (29) "waveguide mesh" OR "transmission line matrix" OR "finite difference" wave equation lattice 24 neighbours "(1,1,2)" OR "(2,1,1)" OR "24-point" stencil non-nearest-neighbour isotropic dispersion **/** (30) acoustic TLM "transmission line matrix" "face-centred cubic" OR "face-centered cubic" OR "close-packed" OR "body-centred cubic" node scalar 12 branches mesh

| Source | Terms used | Results looked at | Nearest hit |
|---|---|---|---|
| Web search | the 30 queries above | about 300 summaries | de Toro Arias and Vanneste 1997 (query 23) |
| The closest source's own reference list | arXiv:cond-mat/9808099 | about 20 entries | Sornette and others 1993; Johns and Beurle 1971 |
| Papers citing the closest source | **not searched** | | |
| arXiv full-text search, Google Scholar, INSPIRE-HEP | **not searched** (no tool for them in this session) | | |
| `REFERENCES.bib` and earlier notes in this folder | the author names above | none is in `REFERENCES.bib` | the face-diagonal note of the same day names Johns 1987 at abstract level |

Scratch files (not in the repository; the folder can be cleared by a reboot):
`C:\Users\emily\AppData\Local\Temp\claude\s\411791297182\scratchpad\delaynet\` (`dl\` extracted texts, `raw\`
downloads, `scripts\check_dispersion.py` the check named under "The object").

## What was read, and how

| Source | Identifier | How far read |
|---|---|---|
| de Toro Arias and Vanneste 1997 | arXiv:cond-mat/9808099 | TeX: abstract, Introduction, the end of the scattering-matrix section, "Discussion of the wave equation" to the first-order case. Not: the symmetry proofs, the Schrödinger part, the two-current section, the Appendix |
| Kottos and Smilansky | arXiv:chao-dyn/9812005 | TeX: abstract, the vertex and bond matrices, the passages on lengths. Not: the spectral statistics |
| Hillery, Bergou and Feldman 2003 | arXiv:quant-ph/0302161 | TeX: the cycle, vertices with more than two edges, the general graph |
| Higuchi, Konno, Sato and Segawa 2014 | arXiv:1401.0154 | TeX: abstract, Introduction, the propositions and corollary quoted, the Z^d formulas. Not: proofs |
| Bilbao, thesis | ccrma.stanford.edu/~bilbao/master/ | Online pages: "FDTD and TLM", Sec. 4.7, Sec. 4.9 opening, Sec. 4.9.5 in part, Appendix A's schemes. Equations only where the page gave them as text |
| Van Duyne and Smith | ccrma.stanford.edu/~jos/pdf/tetrmesh.pdf | PDF text: abstract, Sec. 1, the dispersion results |
| Inui and others; Pankrashkin; Exner; Strauch; Štefaňák and others; Schlecht and Habets; Tanner; Feldman and Hillery; "Quantum graph walks I"; Arrighi and Facchini; the four curved-spacetime walk papers; Puthoff; the Virginia Tech chapter | as given above | the passages quoted, found by word search |
| Everything marked [abstract] or [title] | | not read |

## Verdict

**FOUND** for the object as a wave model: (A) the plain node as the scattering and Grover walk vertex, with its
relation and its non-traveling modes; (B) the same node as the scalar node of the transmission-line-matrix
method and the digital waveguide mesh, on 4-link and 8-link lattices in the body and a 12-link one at abstract
level; (C) the node with θ, its Klein-Gordon limit and its speed in de Toro Arias and Vanneste (1997), and the
same matrix up to a phase in Kottos and Smilansky. "Derived by us" may stay as a statement of how we got the
relation; a claim that the model is ours may not.

**NOT FOUND in this search (queries listed)** for two narrower things: the node on the 24 steps (1,1,2); and a
network whose links are longer near a mass, with or without θ tied to the delay, that gives the factor of two.
For these the sentence at the head may be written with a link to this note. "Nobody has done this" may not.

**What would change the verdict:** the papers citing de Toro Arias and Vanneste (not searched) and the "spinor"
sequel they announce; the bodies of Campos and Howard and of Hamilton and Bilbao (the 12-link mesh); Hoefer
1985, Christopoulos's book and Enders and Vanneste 2003, none read; quantum-graph work on periodic graphs with
unequal edges after Exner; a full-text search for "delay" with "gravitational" in the analog-gravity literature.

## Most worth the owner's reading time

1. **De Toro Arias and Vanneste (arXiv:cond-mat/9808099), Introduction and "Discussion of the wave equation".**
   It is this model: the node, the mass angle, the speed c₀ (cos θ/d)^{1/2}, and a published way to slow the
   wave from place to place (a current that waits at the node).
2. **Bilbao's thesis, Sec. 4.7 and Appendix A (online).** Pictures and error maps for the 6-, 8- and 4-link
   meshes, and the plain statement that such networks are difference schemes for the wave equation.
3. **Puthoff (arXiv:gr-qc/9909037), the sections on rods and clocks, redshift and the bending of light.** The
   factor of two worked in a medium picture. A continuous medium and a disputed framing: a target, not a support.
