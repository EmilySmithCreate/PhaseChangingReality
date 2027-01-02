# Outside review of the packet of 31 December 2026, Document B (a proposed rulebook), as received

*How this file came to be (ours, 31 December 2026 UTC).* The second of two Word documents the owner handed
to the working session with no words of her own; see the note at the head of
`REVIEW_REPORT_2026-12-31_A.md`. It is the outside reviewer's **proposal**, written in answer to the packet's
question 12, and by its own first lines "a testable specification, not confirmed physics". **None of it is
the owner's, and none of it has been adopted.** The text below was taken out of the Word file by script:
headings, paragraphs and tables are kept in order; bold and other type styles are lost; a "|" inside a table
cell is written "\|"; the reviewer's ten lines of pseudocode are set as a code block. No word or number of
the reviewer's was changed. The page header and footer are left out. Our check of it is
`REVIEW_RESPONSE_2026-12-31.md`.

---

# Proposed curl & twist rulebook

Document B  |  Version 0.1 — a testable specification, not confirmed physics

Goal: turn the owner’s loop picture into a deterministic candidate generator and a mass model that can fail. This is a proposed replacement for selected packet rules, not a claim that closed tape explains real particles. Source: REVIEW_PACKET_2026-12-31_message_1.md (31 Dec 2026); original-rule audit is Document A.

Labels: [I] proposed interpretation or new rule; [E] arithmetic from explicit assumptions; [P] verified published comparator; [G] general knowledge, to verify. Every numbered R rule is [I] unless otherwise stated. A configuration may be internally allowed while still not being an observed particle. Mass below means rest energy M = mc², in MeV.

## Core decision: three ledgers, not one

| Ledger | Variable | What it governs |
| --- | --- | --- |
| Geometric | t = signed geometric twist in thirds; g = frame transport | Whether an oriented tape returns to its starting orientation. |
| Electric | n = signed charge units of e/3 | Charge Q/e = Σn/3; independent of spatial hand. |
| Energy | h = curl hand ±1; a = capacity; r = signed residual | Local residual circulation energy εr², not electric net charge. |
| Quantum | f = flavor, c = color, j = spin state | Exchange symmetry, particle identity, permitted transitions. |

[I] The key change is that electric charge sign and geometric twist sign are independent labels on the same packet. This introduces an internal degree of freedom, which must eventually be derived from geometry or rejected. It fixes the mirror/antiparticle conflict and permits two electrically opposite packets to reduce one curl’s energy together. It does NOT preserve a literal reading of “charge is signed geometric twist.”

## R1–R3 | Object definitions

R1. A candidate is a closed ordered path of allowed box diagonals, with a transported oriented tape frame, a list of folds and bends, and non-overlapping sites. A site contains one coil (six tight turns) or another explicitly defined curl support. A full curl has capacity a=4; an anti-curl has h=−1. Coil count N is geometric, not a mass fit. For now, one bare full curl per bare six-turn coil; 67 and 134 cannot be interchanged.

R2. A twist packet has n∈{−2,−1,+1,+2} and geometric t∈{−2,−1,+1,+2}, with |t|=|n| for charged packets in the minimal branch. No neutral nonzero t packet in this branch; an empty site has n=t=0. Each elementary third carries one signed charge label; ±2 packets are two locked same-charge thirds. A packet may reverse spatial hand without reversing n. The +2 and −1 labels differ by 3 in charge; do not equate them.

R3. A full curl can hold multiple packets within a single designated site, total absolute geometric twist ≤4 in the minimal branch. Half curl capacity a=2 is reserved for the photon branch until its geometry and quantum dynamics are defined. Zero curl cannot hold an energy-cancelling twist. Multiple curls may share a loop, not an overlapping site.

# R4–R6 | Placement and exact closure

R4. Enumerate eligible sites using the reviewed lattice geometry. A twist must be on a designated fold-associated curl segment (G3/G4). A fold may be untwisted; a bare coil, wide bend or plain diagonal is not eligible unless the geometry explicitly marks it as a fold-associated site. One site can host several packets; same packet may not straddle sites. Fold association must be recorded by edge/fold IDs, not chosen after mass comparison. If the geometry lacks site IDs, result = UNKNOWN, not forbidden.

R5. Path closure and tape closure are different. Require final position = initial position, tangent matches, and transported normal matches initial normal (oriented tape, no Möbius half-turn). Compute the geometry-only frame holonomy g in units of 120° (rotation accumulated by all bends/folds around the tangent after transport). For a closed tangent path with scalar rotations expressed in a consistently transported frame, require g+Σt=3k, k integer. If g is not an integer, the chosen twist alphabet cannot close unless the exact frame test says otherwise. Use actual rotation matrices if transport is not reducible to scalar thirds; never round a mismatch into closure.

R6. Separately require Σn=3m for the free color-singlet particle sector being modeled. Fractional-charge quark sites inside the loop are allowed; an isolated one is not a candidate in this sector. This integer-charge gate is an empirical restriction for this model domain, not a universal geometry theorem. Use signed sums, not total absolute twists. A zero-turn closure (k=0) counts as a whole-turn multiple. Do not confuse 3 thirds closure with 4 thirds curl capacity.

| Geometric example | Σt | Required g mod 3 | Outcome if g=0 |
| --- | --- | --- | --- |
| No twist | 0 | 0 | Pass orientation only |
| One +1 or −2 | +1 or −2 | 2 | Fail |
| One −1 or +2 | −1 or +2 | 1 | Fail |
| Three −1 thirds | −3 | 0 | Pass |
| Two opposite ±2 packets | 0 | 0 | Pass |
| Two same −2 packets | −4 | 1 | Fail until g=+1 mod 3 |
| −2, −2, +1 | −3 | 0 | Pass |
| −2, +1, +1 | 0 | 0 | Pass |
| Three −2 packets | −6 | 0 | Pass |

[I] The table does not assert any of those g values occurs in the lattice. A missing geometry map is the main blocker. Ask the existing geometry reviewer for exact frame rotations, fold eligibility, legal hands, loop lengths, and site enumerations. Only then can the closure column be upgraded from conditional to proven.

# R7 | Master local curl–twist table

[I] Set h=+1 for a right-hand curl, −1 for left; a=4 for full, a=2 for half. Let T=Σt on that site. Residual r=ah+T, parts=r². Each row uses the same physical units: t and r are integer thirds; charge is Σn/3 independently. A twist opposite to h reduces magnitude (canceling); same hand increases it (adding). [E] A left curl reverses all t signs in the right-curl table. ε=0.433 MeV/part is the packet’s rounded calibrated scale, not a new prediction.

| T on right full curl | Left full curl T | Effect | r² parts | εr² MeV |
| --- | --- | --- | --- | --- |
| -4 | +4 | Complete cancellation | 0 | 0.000 |
| -3 | +3 | 3 cancel; 1 remains | 1 | 0.433 |
| -2 | +2 | 2 cancel; 2 remain | 4 | 1.732 |
| -1 | +1 | 1 cancels; 3 remain | 9 | 3.897 |
| 0 | 0 | Bare or opposed net | 16 | 6.928 |
| +1 | −1 | 1 adds; 5 remain | 25 | 10.825 |
| +2 | −2 | 2 add; 6 remain | 36 | 15.588 |
| +3 | −3 | 3 add; 7 remain | 49 | 21.217 |
| +4 | −4 | 4 add; 8 remain | 64 | 27.712 |

[E] Example right curl +2 geometric twist: (4+2)²=36; left curl −2 gives (−4−2)²=36. They have identical local energy; electric charges could be different. A half curl under the same square law has bare energy 4ε=1.732 MeV, so this law cannot also be its photon rest mass. Reserve half curl as a distinct massless branch, with E=pc [G], until a derivation connects the two.

## All elementary pair categories at one full site

| Geometric packets (h=+1) | Σ\|t\|; T | Parts | Interpretation |
| --- | --- | --- | --- |
| −1,−1 / +1,+1 | 2; −2 / +2 | 4 / 36 | Cancel / add together |
| −1,+1 | 2; 0 | 16 | Geometric cancellation; curl remains |
| −2,−1 / +2,+1 | 3; −3 / +3 | 1 / 49 | Cancel / add together |
| −2,+1 / +2,−1 | 3; −1 / +1 | 9 / 25 | One net third |
| −2,−2 / +2,+2 | 4; −4 / +4 | 0 / 64 | Full cancellation / enhancement |
| −2,+2 | 4; 0 | 16 | Opposite geometric packets; no curl reduction |

[I] All triples and quadruples of single thirds are covered by the master table with capacity gate Σ|t|≤4. e.g. −1,−1,−1,−1 gives 0; three −1 and one +1 gives 4; two each gives 16; reverse signs gives 36 or 64. Mixed sizes use the same equation; no separate exception.

# R8–R10 | Which combinations cancel or are allowed?

R8. Electric cancellation means Σn=0; geometric cancellation means Σt=0; energy cancellation means ah+Σt=0. The three conditions are logically independent. Keep the packets and their quantum labels even when a sum is zero. Physical annihilation is a transition, not merely a zero sum.

| Combination / right full curl | Charge Q/e | Parts | Rule result / why |
| --- | --- | --- | --- |
| n=−1,t=−1 (down-like) | −1/3 | 9 | Local yes; free loop no if lone packet |
| n=+2,t=−2 (up-like) | +2/3 | 4 | Local yes; free loop no if lone packet |
| n=+1,t=−1 (anti-down-like) | +1/3 | 9 | Local yes; opposite charge, same energy |
| n=−2,t=−2 (anti-up-like) | −2/3 | 4 | Local yes; opposite charge, same energy |
| n=(−1,−1,−1); t all −1 | −1 | 1 | Electron template; g=0 needed |
| n=(+2,−2); t=(−2,−2) | 0 | 0 | Neutral energy-canceling template; g=1 needed |
| n=(+2,−2); t=(−2,+2) | 0 | 16 | Charge and twist cancel; not energy |
| n=(+1,+1); t=(−1,+1) | +2/3 | 16 | Twist cancels but electric charge remains |
| n=(+2,+2); t=(−2,−2) | +4/3 | 0 | Local allowed; standalone integer-charge gate fails |
| n=(+2,+2,−1); t=(−2,−2,−1) | +1 | n/a | One site forbidden: \|t\| sum=5>4 |
| Two full curls, h=(+1,−1), bare | 0 | 32 | Opposite curl hands do not erase separate energies |
| Same curl, sum \|t\|>4 | varies | n/a | Forbidden in v0.1; capacity exceeded |
| Twist on unmarked wide bend | varies | n/a | Forbidden by R4; if site unknown, UNKNOWN |

R9. Keep packet identities locked: a quark-like +2 cannot split into two +1 sites unless a defined interaction changes the state. In the minimal branch, bare sites cannot accept a packet unless geometry allows it and the site belongs to the same sector. The lepton templates are single-site bound groups, not three independent quarks. This stops unrestricted W6 spreading by assumption, not by a derived energetic barrier. A future dynamics must explain locking.

R10. Creation/annihilation: charge pairs n and −n may be produced only with total energy and quantum numbers conserved. Spatially opposite t may geometrically cancel; full curl and anti-curl on separate sites have positive energies. Annihilation into radiation needs a defined interaction and final momenta. Do not subtract one positive rest energy from the other.

# R11–R13 | Color, mirror, and spin

R11. Binary lattice color b∈{black,white} describes geometry only. Strong color c∈{R,G,B, anti-R,anti-G,anti-B, none} is a separate internal label. Propose mapping fold direction to c after geometry review; no mapping is currently supplied. Free baryons require the antisymmetric color singlet, a quantum state proportional to RGB−RBG+GBR−GRB+BRG−BGR (normalize by √6). A meson singlet is (R anti-R + G anti-G + B anti-B)/√3. A single fixed RGB assignment is only one component, not a color singlet. No color charge surcharge by default.

| Sector | Color gate | Status / reason |
| --- | --- | --- |
| Single quark or two quarks | Not singlet | No free candidate in minimal sector |
| Three quarks RGB | Antisymmetric superposition required | Candidate if spin/flavor allowed |
| Three same colors / two alike colors | No baryon singlet component | Forbidden for simple qqq singlet |
| q and anti-q matching color | Singlet superposition required | Meson candidate |
| q and anti-q mismatched colors | Not singlet by itself | Forbidden as standalone simple meson |
| Lepton / photon | Color none | Pass color gate |
| Four or more quarks | Not implemented | UNKNOWN; not excluded from nature |

R12. Spatial mirror P: h→−h, t→−t, g→−g, n unchanged. Charge conjugation C: n→−n, color→anti-color, B and L→opposites; keep geometry h,t,g unchanged in v0.1. Then Q(P)=Q, Q(C)=−Q and r(P)=−r, r(C)=r. Local energies agree for particle and antiparticle. CP can reverse both. Weak dynamics may distinguish P; these transformations only define labels. [E] Electron n=−3 becomes positron n=+3 under C, while P leaves −3.

R13. Spin is a quantum angular momentum label, not leftover thirds. Lepton template has J=1/2 even for zero residual and zero charge. Each quark site has j=1/2. Two spin-1/2 sites combine to S=0 or 1; three give S=1/2 or 3/2. J combines total spin S and orbital angular momentum Lorb; in lowest spatial state Lorb=0, J=S. Enforce the exchange rule in the next table. Photon: massless helicities ±1 only [G], not a massive residual-energy state. W/Z not assigned. These are imported quantum constraints, not derived from tape mechanics.

# R14 | Ground-state particle combination table

[I] For a color-singlet qqq lowest spatial state, spin × flavor must be symmetric, as in the published quark model [P, A ref. 5]. Identical flavors have pair spin 1. Unlike flavors may have pair spin 0 or 1, subject to full symmetry. New provisional s label: same charge as d but independent flavor f=s; geometry/mass distinction is UNKNOWN. Antiparticles conjugate all charges/colors. The table is conditional on actual closure and eligible sites.

| Makeup / site n | Q/e | Allowed lowest J | Reference / reason |
| --- | --- | --- | --- |
| uuu (2,2,2) | +2 | 3/2 only | Δ++; all identical |
| uud (2,2,−1) | +1 | 1/2, 3/2 | p, Δ+; pair spin 1 |
| udd (2,−1,−1) | 0 | 1/2, 3/2 | n, Δ0; pair spin 1 |
| ddd (−1,−1,−1) | −1 | 3/2 only | Δ−; all identical |
| uus (2,2,−1) | +1 | 1/2, 3/2 | Σ+, Σ*+; s≠d |
| dds (−1,−1,−1) | −1 | 1/2, 3/2 | Σ−, Σ*− |
| uss (2,−1,−1) | 0 | 1/2, 3/2 | Ξ0, Ξ*0 |
| dss (−1,−1,−1) | −1 | 1/2, 3/2 | Ξ−, Ξ*− |
| uds (2,−1,−1) | 0 | two 1/2; one 3/2 | Λ (ud spin 0), Σ0 (ud spin 1), Σ*0 |
| sss (−1,−1,−1) | −1 | 3/2 only | Ω−; all identical |
| u anti-d (2,+1) | +1 | 0, 1 | π+, ρ+; q–anti-q |
| d anti-u (−1,−2) | −1 | 0, 1 | π−, ρ− |
| u anti-u / d anti-d | 0 | 0, 1 | Neutral π/ρ need flavor superpositions |
| u anti-s / s anti-u | +1 / −1 | 0, 1 | K± / K*±; s mechanism missing |

[I] “Allowed” means a quantum-state template, not a geometry solution or prediction of existence. Higher orbital/radial excitations, multiquark states, and flavor mixing are outside this minimal table. Do not classify unimplemented particles as impossible. Same net charge and even same parts can correspond to distinct flavor and spin states. E.g. udd and uds both yield 22 parts, but neutron and Λ have different masses; any model without a flavor distinction necessarily misses that difference.

# R15–R16 | A mass equation that can be tested

R15. Baseline rest-energy equation for a geometry candidate X:

M₀(X) = ε Σᵢ (aᵢhᵢ + Σⱼ tᵢⱼ)² + E_EM(X) + E_geom(X) + E_flavor(X) + E_spin(X).

All terms are MeV. Sum includes each bare coil exactly once (16ε); do not add a second bare coil term. ε is global; use 0.433 only to compare with the packet. E_EM is electromagnetic energy; E_geom is geometric confinement/kinetic/bending energy not already included in the curl term; E_flavor and E_spin are new independent terms. For exploratory runs set unimplemented terms to zero and label the result “baseline only,” not a physical prediction. No color surcharge: color enters allowed quantum states and interaction energy.

R16. For a finite-size charge distribution, use one electromagnetic rule, not a local surcharge plus an unqualified second whole-particle surcharge. Example candidate energy, with positions in fm and normalized smeared charge density ρ (integral Q/e): E_EM = (1.439965 MeV·fm)/2 × ∫∫ ρ(x)ρ(y)/|x−y| d³x d³y. Need smearing radius from geometry and one consistent self-energy prescription; do not fit a radius per particle. This is a classical approximation, not QED. Alternatively keep W2 as a separate legacy benchmark; never mix prescriptions. If electron ε calibration includes EM, use ε = M_e−E_EM(e)−other terms for its one-part template.

## Proposed spin splitting experiment

[I] For fixed three-quark geometry, add E_spin=κ Σᵢ<ⱼ sᵢ·sⱼ, with s dimensionless angular momentum operators, κ in MeV. [E] Σ pairs = [J(J+1)−3×3/4]/2 = −3/4 for J=1/2, +3/4 for J=3/2. Difference = 1.5κ. Calibrating once to Δ+−p≈293.728 MeV gives κ≈195.819 MeV; if geometry and all other terms are identical, it predicts Δ0−n≈293.728 MeV → Δ0≈1233.293 MeV. That lies within the mixed-charge Breit–Wigner range 1230–1234 [P, A ref. 2], but is not a precision confirmation. The universal κ would also predict Σ*−Σ and Ξ*−Ξ gaps ≈294 MeV rather than ≈190 and ≈215 [G]: it fails as a universal flavor-independent splitting. Next test a single flavor/geometry-dependent pair coupling derived independently, not one κ per particle.

## Rest size and geometry energy

[I] If confinement is modeled as E=σL+A/L, use L in fm, σ MeV/fm, A MeV·fm. [E] L*=√(A/σ), E*=2√(σA). Determine A from the twist/quantum mode or one independent calibration. If 16εN already represents tension energy, use that instead of σL, not both. The full eigenenergy, including motion, is needed; a static minimum alone does not establish a particle.

# Worked mass and existence worksheet

[E] Baseline uses ε=0.433, cancellation alignment |t| opposite h, no EM/geometry/flavor/spin terms, N_bare additional untwisted full curls. g is required modulo 3 for the example hand choices, not measured. Reference masses from A [1–3] or [G]. “Unknown” is deliberate where no geometry exists. All values in MeV.

| Template / chosen t | Q/e; J | Parts + 16N_bare | Baseline M₀ | Closure g; state |
| --- | --- | --- | --- | --- |
| e−, h+, −1−1−1 | −1; 1/2 | 1+16N | 0.433+6.928N | 0; calibrated branch needs EM |
| ν, h+, −2−2 | 0; 1/2 | 0+16N | 6.928N | 1; N=0 massless baseline |
| μ−, two h+ sites: −3; −4 | −1; 1/2* | 1+0+16N | 0.433+6.928N | 1; new two-site template |
| p, h=(+,+,−), t=(−2,−2,+1) | +1; 1/2 | 17+16N | 7.361+6.928N | 0; geometry unknown |
| n, h=(+,−,−), t=(−2,+1,+1) | 0; 1/2 | 22+16N | 9.526+6.928N | 0; geometry unknown |
| Δ++, all h+, t=−2 each | +2; 3/2 | 12+16N | 5.196+6.928N | 0; geometry unknown |
| Δ+ / Δ0, same p/n t | +1 / 0; 3/2 | 17 / 22 +16N | 7.361 / 9.526 +6.928N | 0; spin energy needed |
| Δ−, all h+, t=−1 each | −1; 3/2 | 27+16N | 11.691+6.928N | 0; geometry unknown |
| π+ / ρ+, h=(+,−), t=(−2,+1) | +1; 0 / 1 | 13+16N | 5.629+6.928N | 1; spin and meson geometry unknown |
| Photon half curl | 0; helicity ±1 | not applied | 0 rest mass required | Separate branch, unproved |

*Muon uses a proposed lepton-family spin label, not two independent j=1/2 sites (which would give integer spin). The second site holds a neutral bound pair, spin 0 as a composite internal degree; this is a new assumption requiring a geometric/quantum derivation. Original seven thirds cannot fit on one capacity-4 site. For e− N=0 baseline 0.433 vs observed 0.510999; remaining 0.078 is calibration, not prediction. For p/n N=134 baseline gives 935.713 and 937.878; difference 2.165 MeV. With N=67, p baseline=471.537. Neither count should be chosen by these results. [E] Muon N=15 gives 104.353 before corrections, but choosing 15 because 105.658 is known is fitting.

# R17–R19 | Decays and candidate existence

R17. Replace literal loop-count conservation with conserved total electric charge, energy, momentum and angular momentum; in the ordinary low-energy sector enforce baryon number B and lepton number L (phenomenological gates; not universal proofs). Lepton flavor may mix in neutrino propagation. B=1 for qqq, −1 for antiquarks×3, 0 for mesons/leptons; L=±1 for lepton/antilepton, 0 for hadrons. Do not infer these labels from charge alone.

| Transition | Gate result | Reason |
| --- | --- | --- |
| n→p e− anti-νe | Allowed kinematically | Q=0, B=1, L=0 each side; 0.782 MeV available ignoring ν mass |
| μ−→e− anti-νe νμ | Allowed kinematically | Q=−1, B=0, L=1; energy available |
| π+→μ+ νμ | Allowed kinematically | Q=+1, B=L=0; energy available |
| Δ→Nπ | Allowed kinematically | B=1; charges match appropriate branch |
| p→e+π0 | Forbidden by B/L gates | B 1→0, L 0→−1; observed limit [A1] |
| n→3ν | Forbidden by B gate | B 1→0 even with antineutrinos |
| Δ−→e−γ | Forbidden by B/L gates | B 1→0, L 0→1 |
| ν→n alone | Forbidden by B/L and energy | B 0→1, L 1→0; mass threshold |

R18. Pinch/split/rejoin only if daughter paths independently pass geometry, tape closure, charge and color tests; preserve transition quantum numbers and four-momentum. For dynamics define a Hamiltonian H (energy operator) with matrix elements between loop states. A transition rate requires an interaction amplitude and final-state density, not merely a pinch frequency. Zero amplitude can protect an otherwise energetically allowed state. No rate equation currently justified.

R19. Candidate status: REJECT if a hard gate fails; UNKNOWN if input geometry, flavor, interaction or convergence is missing; ALLOWED if every discrete gate passes; MODEL STATE if the quantized energy operator gives a normalizable bound state or a resonance pole with predicted energy/width; OBSERVED MATCH only after comparison to independent data with agreed uncertainty. A state above a decay threshold may be a real short-lived resonance, not automatically rejected. Do not equate a positive mass with existence.

# Implementation and falsification plan

## Data record per configuration

geometry_id, ordered_edges, frame_transport, g, folds, site_ids, curl_hand[], capacity[], packet_n[], packet_t[], packet_site[], flavor[], color_state, spin_state, orbital_state, B, L, N_bare, mass_terms[], model_version, geometry_status, rejection_reason, reference_mass (validation only). Store measured masses in a separate table; candidate generator cannot read them.

## Generator pseudocode

```
for path in enumerate_paths(fixed_cutoff):
    if not closed_position_and_tangent(path): continue
    for sites, hands, packets in allowed_assignments(path):
        if not eligible_sites_and_capacity(sites, packets): continue
        if not exact_frame_closure(path, packets.t): continue
        if sum(packets.n) % 3 != 0: continue
        for state in permitted_color_spin_flavor_states(packets):
            energy = evaluate_global_model(path, state)
            emit_candidate(path, state, energy, missing_inputs)
compare_held_out_measurements_only_after_generation()
```

## Tests in increasing cost order

| Test | Pass condition / stop signal |
| --- | --- |
| 1. Unit tests for closure and parity | Enumerate all T=−4…+4, both hands; P preserves charge and parts, C flips charge and preserves parts. No orientation match from rounding. |
| 2. Exact geometry inventory | List all legal sites, g and coil counts for smallest paths, before using any target mass. If ν/e templates cannot close, reject or revise explicitly. |
| 3. Spin/color inventory | No low spatial uuu/ddd/sss spin 1/2; two uds spin 1/2 states; neutral leptons spin 1/2. Do not hard-code particle names. |
| 4. Mass calibration and holdout | Freeze ε, EM and at most one shared spin coefficient using named training inputs. Predict n−p, muon, Δ0 and strange/meson gaps with uncertainty; current baseline fails. |
| 5. Dynamics / new particles | Solve quantum spectrum, decay channels and widths; compare known states and report extra states plus predicted production/decay signatures. No post-hoc parameter per state. |

[I] Unresolved blockers: no geometric frame/placement map; no derived relation between internal charge and spatial twist; no flavor mechanism, photon rest-energy derivation, quantum dynamics, universal EM prescription or size scale. Thus the proposed rules form a coherent bookkeeping starting point, not a completed particle theory. The most valuable next deliverable is the exact geometry inventory and a frozen candidate generator, not another fitted mass list.

Published comparators: see Document A references [1–8], particularly PDG 2026 N baryons and Δ tables, PDG 2025 Quark Model §§15.5–15.7, and Bilson-Thompson arXiv:hep-ph/0503213. All R rules are proposals, not conclusions of those sources.
