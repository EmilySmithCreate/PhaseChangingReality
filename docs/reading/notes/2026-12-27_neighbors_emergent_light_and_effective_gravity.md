# Reading the nearest published, group C: light out of a lattice, and gravity as a medium (27 December 2026)

CLAUDE.md rules 1, 2, 13, 15, 16, 19 and 23. Written because she asked (27 December 2026, in chat, after
the outside review of that date):

> "Please read the nearest published, incorporating their approach, math, models, and analogies where
> possible. if they do not align with what we are seeing, explain where. I would like to lean on their
> definitions and work where possible and come back to our own ideas afterward."

This note covers two rows of the review's table of neighbors (`docs/handoffs/REVIEW_REPORT_2026-12-27.md`,
2.11): "photon-like waves from a discrete system" and "swinging links or ropes". The other rows have their
own notes of the same date.

**Date of the reading:** 27 December 2026 (UTC). **Who read:** an assistant session (Claude). Every reading
and inference of ours below is ours, unverified by any physicist. Outside work is a target, not a
confirmation, and a close number is not a result (rule 13).

**Labels.** **[body]**: read today in the paper's own text (PDF from arXiv, turned to text, the passages
named read line by line). **[general]**: general knowledge, to verify. **[ours]**: our inference or
arithmetic. Each misalignment names its kind: a *convention* (free to change), a *measurement* (her rules
must reproduce the number), or a *theory's structure* (replaceable by anything that gives the same numbers).

**The look that goes with it:** `sandbox/neighbors_effective_gravity_look.py`, run 1 in `sandbox/out/`.
Nine expectations written first; eight held, one failed as written through my own round-off (its P5).

## The short answer

1. **Her two shares have published definitions, and they can be taken over whole.** Puthoff's "polarizable
   vacuum" telling of weak gravity uses one number at each place, K. A clock's tick is longer by the square
   root of K; the square root of K more rods fit across the same far-away stretch; light, told from far
   away, is slower by K; for a still round mass K = exp(2 G M / (r c^2)). The clock half and the rod half
   each turn light by half the measured amount. That is exactly A1, A2 and B1 of
   `sandbox/clock_and_angle_look.py` (the look's P1 to P3: his exact K gives the sun's 1.75 seconds of arc,
   his rods laid on our web of triangles give B1's sum to 1 part in 10,000).
2. **The thing that falls as one over the distance is the logarithm of K, and it is linear, not a square.**
   Half the logarithm of K is the share itself, G M / (r c^2). In his equations it obeys Laplace's rule
   outside the mass. The square of its slope falls as the distance to the power -4. This is the published
   form of the "middle rule" that `HYPOTHESIS.md` says is owed for her swinging ropes: the share is set by
   the *height* of a steady field, not by the square of a ripple or of a slope.
3. **Where that published telling stops is said by its own author and by measurement.** One number at each
   place has no entry for the drag of a spinning mass (measured, to 10 to 20 %) and gives a one-kind wave
   where measurement favors two crosswise kinds. It is a telling of the still, round case, with the field's
   equation chosen to match.
4. **"Half from the clock, half from the angles" is one telling, not a measurement.** The analogue-gravity
   literature tells the same still mass as flat space with a medium flowing inward; the look traced that
   (R1) and got the full turn with no clock share and no angle share put in. Only the whole turn is
   measured.
5. **Light out of a lattice is published, and it needs two things our arrow web does not have.** In Levin
   and Wen's model, light is the wobble of strings that are not allowed to end (that is why it has two
   crosswise kinds and no third), and it exists only when the strings are in a quantum "liquid". String
   ends are the charges, made and unmade in pairs. Their papers do not treat short waves. Opening their
   equation for small ripples (ours) gives a packet that still runs at 90 to 97 % of full speed at a wave
   of 4 root 3 cube edges and stops only at 1.2 to 2 edges. So the stall of our candidate arrow rule at
   7.008 edges is a property of our rule on the long box links, not of lattices as such (in links it is
   the ordinary cutoff: `2026-12-27_neighbors_discrete_light_rules.md`).
6. **None of the medium analogies derives the pull from the medium.** In every one the "geometry" is set
   by hand (a pump, a drain, a driving beam, a chosen equation). The review article says so in terms.

## Where was searched

No new search. These are the papers the outside reviewer named, plus one companion paper the first one
points to for its own equations.

| Source | How found | Read |
|---|---|---|
| Levin and Wen, "Photons and electrons as emergent phenomena", arXiv:cond-mat/0407140v2 (Rev. Mod. Phys. 77, 871, 2005: journal details from memory, to verify) | the review, 2.11 | all nine pages [body] |
| Levin and Wen, "Quantum ether: photons and electrons from a rotor model", arXiv:hep-th/0507118v2 (journal details to verify) | cited by the first as "Levin and Wen, 2004"; it has the equations the colloquium leaves out | all ten pages [body] |
| Puthoff, "Polarizable-Vacuum (PV) representation of general relativity", arXiv:gr-qc/9909037 (Found. Phys. 32, 927, 2002: from memory, to verify) | the review, 2.10 and 2.11; our note of 24 December | all 24 pages [body], this time line by line |
| Bilić, "Relativistic Acoustic Geometry", arXiv:gr-qc/9908002v1 (Class. Quantum Grav. 16, 3953, 1999: from memory, to verify) | the review, 2.11 | sections 1 to 4, 6 and appendix A [body]; section 5 (surface gravity) skimmed |
| Barceló, Liberati and Visser, "Analogue gravity", arXiv:gr-qc/0505065v4 (the version of 29 November 2024; first published Living Rev. Relativity 8, 12, 2005) | ours, for the standard definitions | sections 2.3, 2.4, 2.8, 7.8, 7.9 [body]; the other 200 pages not read |
| Marino, "Acoustic black holes in a two-dimensional 'photon fluid'", arXiv:0808.1624v2 (Phys. Rev. A 78, 063804, 2008: from memory, to verify) | the review's "a photon-fluid model of effective gravity"; our best guess at which paper it meant | all five pages [body] |
| Will, "The Confrontation between General Relativity and Experiment", arXiv:1403.7377v1 | already in our notes | abstract, sections 4.1.1, 4.1.2, 4.2 (the bound on beta), 4.4.1 [body] |

Not opened: Wilson 1921, Dicke 1957 and 1961 (Puthoff's sources for the rules he states without proof);
Wen, Phys. Rev. B 68, 115413 (where Levin and Wen say the speed of light and the coupling are worked out);
Vocke and others on a rotating photon superfluid; Girelli, Liberati and Sindoni on gravity out of a
condensate (quoted below only as the review article describes them).

## 1. Puthoff: one number K for the clock, the rod and light

### What he defines, in his terms [body, sections II and III; equation numbers his]

- The vacuum is treated as a medium whose "dielectric constant" K differs from 1 near a mass (3).
- Light's speed, told from far away, is c / K (7). "The dielectric constant of the vacuum plays the role of
  a variable refractive index."
- A system's energy is E0 / root K (8, taken from Dicke); a mass is m0 K^(3/2) (9).
- A clock's rate is slower by root K: "the time interval between clock ticks is increased" (10, 11).
- A rod is shorter by root K (13). His reason is the size of an atom (12), with the charge, Planck's
  constant and the fine-structure constant held fixed. "[T]here is no such thing as a perfectly rigid rod."
- The count that matters: a far-away stretch that is "a 'true' distance ∆X" measures, with the shrunken
  rod, ∆Xm = ∆X × root K (the line before 15). **More rods fit.**
- Light's speed measured on the spot with those rods and that clock is c again: (c / K) × root K × root K
  = c (15).
- The same thing as a curved-space interval: clock part 1 / K, each space part K (17, 19).
- For a round still mass, K = exp(2 G M / (r c^2)) (20). Then: redshift G M / (R c^2) (22); light past the
  sun turns by 4 G M / (R c^2) = 1.75 seconds of arc (29); Mercury's 43 seconds of arc a century (40).
  Einstein's form and his agree "to the order of expansion shown" (42 to 46).
- Where K comes from: an energy rule for K is written down (54) with a free function and a free constant,
  and "a correct match to experiment requires that we take λ = c^4 / 32πG and f(K) = 1 / K^2". The still
  solution of the resulting equation (61) is the exponential (62).
- What he says is left out: "important topics such as gravitational radiation and frame-dragging effects
  were not addressed" (section VI). And his note 18: for larger departures from flatness "the two
  approaches ... begin to diverge".

### The same in her objects [ours]

Write u for the share, G M / (r c^2). Then root K = exp(u), and to first order:

| His | Her picture, and our look |
|---|---|
| tick longer by root K = 1 + u | the pace share: a quark's trip round its loop takes longer (the clock's way, A1) |
| root K = 1 + u more rods across the same far-away stretch | the step share, told as *more rope to cross between the same two far-away marks* (the angle's way, B1) |
| light slower by K = 1 + 2u, told from far away | light loses both shares; `HYPOTHESIS.md`: "(1 - u) / (1 + u)" (A2) |
| light measured on the spot still at c | the two shares are equal |
| ln(root K) = G M / (r c^2), Laplace's rule | "a swing whose square is set by the height of the steady field" (the middle rule owed) |

Three things worth taking over as they stand.

- **Why the two shares are equal, in his telling.** Not a swinging link. They are equal exactly when someone
  standing near the mass, using rods and clocks made of the same stuff, still measures light at its usual
  speed (15). That is a published, checkable way to say what "the two shares are equal" means, and it is
  the same condition that came out of `sandbox/swinging_rope_look.py` as assumption R1 (the rope's own wave
  runs at light's speed). **[body] for his statement; [ours] for the link to the rope.**
- **The share is one half of the logarithm of K.** The look's P5: his still equation holds for
  root K = exp(k / r), and ln(root K) = k / r is the field that obeys Laplace's rule. His exact answer is
  exp(2u) instead of 1 + 2u because the field's own energy (the square of its slope, his 60) feeds back
  into the field. So in his equations the square of the slope does appear, but as a second-order
  correction, never as the share itself. **[body] for the equations; [ours] for the reading.**
- **The 7.9 km.** His ruler laid along a radius from the sun's edge to the earth's orbit counts 7.93 km
  more than the far-away length (P4), the notebook's by-hand number of 24 December. His sentence for it:
  a circle measures less than 2 pi times its measured radius, "a consequence of the ruler being relatively
  shorter ... when closer to the body".

### Where it does not line up with what we have

- **"Shorter" has two readings, and only one is his.** *Convention, with a measurement behind it.* His
  closing table says "objects (spaces) shrink", which reads like the nodes moving closer. His equations say
  the far-away marks stay put and more rods fit between them. On a web that is "each link holds more rods"
  (our B1; the look's P3 gives a turn of 2 k / b toward the mass). Links shorter *at the same count*, so
  that there is less to cross, is the opposite rule (our B3 turns light away; our A3 leaves it unbent), and
  it is not a case he has. Her words are "the nodes are closer, not farther" and "the rope keeps its
  length". To sit on his definitions, the rope's own length is what plays his count of rods, and the far-away
  stretch must hold more rope than it would without the mass. `HYPOTHESIS.md` already says the wiring
  "cannot be the regular one if nodes are closer and no links are added"; his telling is the published
  form of that sentence. Which of the two her ropes do is hers to say; the measurement (light turns toward
  the sun, by the full 1.75 seconds of arc) allows only the first.
- **A spinning mass.** *Measurement.* His interval has no cross terms between time and space (19), so one
  number K gives no drag of space round a spinning body. It is measured: Gravity Probe B to 20 %, the
  LAGEOS satellites to 10 % (Will, 4.4.1) [body]. He says it was not addressed. Our earlier note said this
  from an encyclopedia page; this is now from the two primary texts.
- **Waves.** *Measurement, against a restricted set of alternatives.* His K obeys a wave equation for one
  number (59): one kind of wave [ours, from the equation]. He says radiation was not addressed. Measured:
  the orbital decay of the binary pulsar agrees with Einstein's two crosswise kinds "to better than half a
  percent" (Will, abstract) [body]; GW170814 prefers pure tensor (our note of 24 December) [body there].
- **Strong fields.** *Theory's structure, measurement to find.* His rod part leaves Einstein's at the square
  of the share (by u^2 / 2), his clock part at the cube (the look's P6). At the sun's edge that is 2 parts
  in a million million. He points to Yilmaz's variant. What black-hole images and mergers say about an
  exponential form with no horizon: [general], to verify, not read.
- **Where the size comes from.** *Theory's structure.* The constant in front of the field's energy is
  chosen to match Newton. Nothing in the paper says why a mass polarizes the vacuum by that much. So it
  supplies definitions and bookkeeping for her ropes; it does not supply the reason for the swing's size.
- **A correction to our own note of 24 December** (`2026-12-24_prior_work_swinging_ropes.md`): it says the
  words "gravitational wave" and "gravitational radiation" do not occur in his paper "(searched)". The
  phrase "gravitational radiation" does occur, once, in section VI, split across two lines of the PDF,
  which is why the search missed it. The sentence is the one quoted above. That note should carry a dated
  correction; this note does not edit it.

### Question (a), answered

*What single field must fall off as one over the distance so that both shares come out right?* Half the
logarithm of K: u = ln(root K) = G M / (r c^2). The clock's tick is longer by exp(u), exp(u) more rods fit
across a far-away stretch, light told from far away is slower by exp(2u). One field, both shares, and light
turns by the full 4 G M / (b c^2). *Can our clock-and-angle look adopt that as its definitions?* Yes, for
a still round mass and to first order it already has them (A1, A2, B1); taking his wording fixes the
"shorter or longer" confusion the outside review found (its 1.10 and our response on B3). *Where does it
fail or stay untested?* A spinning mass (measured, no entry); waves of two crosswise kinds (measured, not
addressed); strong fields (leaves Einstein's form at second order); and the origin of the size (put in).

## 2. The same bending told three ways (Will; Barceló, Liberati and Visser)

- **Will, 4.1.1 [body].** The turn of light is (1 + gamma) / 2 times 1.7505 seconds of arc. "The first
  factor '1/2' holds in any metric theory, the second 'gamma/2' varies from theory to theory": the first
  half is the turn "relative to local straight lines, as established for example by rigid rods", the second
  comes "because of space curvature around the Sun". Cassini: gamma - 1 = (2.1 ± 2.3) × 10^-5; VLBI:
  (-1.6 ± 1.5) × 10^-4. In her words gamma is the step share over the pace share. This is the published
  sentence for "half from the clock, half from the angles", and it is told from clocks and rods that stand
  still.
- **Barceló, Liberati and Visser, 2.8 [body].** The same still round mass can be written so that "the
  constant-time spatial slices are completely flat ... all the spacetime curvature of the Schwarzschild
  geometry has been pushed into the time-time and time-space components" (their 103, the
  Painlevé-Gullstrand form). As a medium: waves of fixed speed in a fluid flowing inward at
  root(2 G M / r).
- **The look's R1 [ours].** A ray traced in flat space through that inward flow turns by 1.0005 of
  4 k / b, though the flow itself is thirty-five times larger than the turn. No clock share, no angle
  share: all of it is the flow.

So there are three tellings of one measured number: an index (Puthoff), a clock half plus a rod half
(Will), a flow in flat space (the analogue literature). *Convention.* The outside review's point 1.10
("later clock-and-angle prose again treats the two shares too literally as measured") stands on published
ground: only the whole turn and the whole delay are measured.

## 3. Sound in a moving medium as a geometry (Bilić; Barceló, Liberati and Visser; Marino)

### Their definitions [body]

- **The acoustic interval** (Barceló, Liberati and Visser, their 35): for sound of speed c_s in a fluid of
  density ρ0 flowing at v0,
  ds^2 = (ρ0 / c_s) [ -c_s^2 dt^2 + (dx - v0 dt)^2 ].
  Sound rays are the straightest paths of this interval. The time-time part holds c_s^2 - v0^2; the
  time-space part holds the flow; the space part is flat apart from the factor in front.
- **Bilić's version for a fluid moving near light's speed** (his 21 and 26): the acoustic interval is the
  background interval with a piece along the fluid's own four-velocity scaled by 1 - c_s^2, all times
  n / (w c_s) (particle density over enthalpy and sound speed). For a fluid at rest it is the plain
  interval with time slowed by c_s: an index of 1 / c_s.
- **Marino's photon fluid** (his 1 to 9): light in a medium whose index falls with brightness behaves as a
  two-dimensional fluid; brightness is the density, the slope of the phase is the flow, and ripples on it
  are "sound" with speed set by the brightness (c_s^2 = c^2 n2 ρ0 / n0^3). Their beat against wave number
  K is Ω^2 = c_s^2 K^2 + (c^2 / 4 k^2 n0^2) K^4: ordinary sound at long waves, faster and faster at waves
  shorter than a "healing length" ξ. Below that length "this geometrical interpretation fails".

### In her objects [ours]

What plays the clock: the wave's own speed in the medium (through the time-time part). What plays the
angles: nothing of its own. The space part is flat up to an overall factor, and an overall factor does not
turn a ray. What a medium has instead is the *flow*, a third thing that her picture and Puthoff's do not
have, and it is the flow that carries the drag of a spinning body (Marino's vortex, Bilić's rotating
example). So the two published medium tellings split the job differently: Puthoff's index can hold the
still mass but not the spin; a flow can hold a kind of spin but, as fluids go, not the exact still mass
(next list).

### Where it does not line up

- **The geometry is put in, in every one of them.** *Theory's structure.* Barceló, Liberati and Visser,
  2.4: "in Einstein gravity the spacetime metric is related to the distribution of matter by the nonlinear
  Einstein-Hilbert differential equations. In contrast, in the present context, the acoustic metric is
  related to the distribution of matter in a simple algebraic fashion." Bilić's fluid sits in a background
  geometry that is given. In Marino's the driving beam "pins" it. None has a mass that makes the slowing.
- **An inverse-square pull is not derived from a medium's own motion.** *Theory's structure.* To copy the
  still round mass a fluid needs an inward flow of root(2 G M / r) at fixed sound speed; continuity then
  forces the density to fall as r^(-3/2), so the result is the right geometry only up to an overall factor
  ("conformal to the Painlevé-Gullstrand form ... but not identical to it"), and the force needed to hold
  that flow is "rather non-trivial and difficult to realise" (their 2.8 and its note 17). Where the
  medium's own dynamics was worked out for a condensate, the review reports "a modified Poisson equation
  ... completely non-relativistic, giving place to a short range interaction (on the order of the healing
  length)", and from more abstract systems a one-number ("Nordström") gravity, "relativistic though not
  Einstein" (7.9; the papers themselves not opened). The one route to Einstein's equations it describes
  needs a condition that "is not implemented in helium three, nor in any known condensed-matter system".
- **Too few numbers at each place.** *Theory's structure.* A general geometry has six free numbers at each
  point, the acoustic one at most three, two after continuity (2.4); and they report "the impossibility of
  casting the Kerr geometry [a spinning black hole] in acoustic form" (2.8).
- **Short waves go the other way from ours.** *Theory's structure.* In the photon fluid short waves run
  *faster* without limit; on our arrow web they run slower and stall. Both papers say the geometric
  picture is a long-wave statement only. That matches the review's separation of our three light
  questions: carrying a long wave says nothing about the short one.

### Question (c), answered

*What in the medium must vary to get an inverse-square pull?* Either the wave speed (an index that rises
toward the mass as 1 + 2 G M / (r c^2): Puthoff), or an inward flow of root(2 G M / r) (the fluid
telling), or a mix. *Do any derive it from the medium's own dynamics?* Not among those read. Puthoff's
field equation is chosen to match; the fluids are driven from outside; the worked-out condensate gives a
short-range pull or a one-number gravity. This is where her swinging ropes would be doing something the
neighbors do not: giving the reason. It is also why a neighbor cannot be leaned on for that step.

## 4. Levin and Wen: light as the wobble of strings that cannot end

### Their definitions [body]

- **The setting.** A lattice with a small quantum object on each link ("local bosonic model"); in the
  worked example, a rotor on each link of a cubic lattice with a whole-number angular momentum L^z.
- **Strings.** A string is a chain of links with L^z not zero, alternately +1 and -1 along the chain. The
  alternation follows the two kinds of lattice point: the charge at a point is
  Q = (-1)^I × (the sum of L^z on its six links), with (-1)^I = +1 or -1 on alternate points.
- **Three energy terms** (rotor paper, 1): V Σ Q^2 (a string that ends costs V: when "strings end ... in
  empty space, the system incurs a finite energetic penalty"); J Σ (L^z)^2 (the "string tension": long
  strings cost); and -g Σ (B + its conjugate) on every square, where B raises and lowers L^z in turn round
  the square (the "string kinetic energy": it makes or reshapes a small loop).
- **Two phases.** If tension wins (J much greater than g), almost no strings: the "normal" state, no light.
  If the loop term wins (V ≫ g ≫ J), the ground state is a quantum superposition of every pattern of
  closed strings: "string-net condensed". Only there is there light.
- **Light.** "[T]he vibrations of the strings give rise to gauge bosons." Why two crosswise kinds: "strings
  can only vibrate in two transverse directions ... A motion along the string does not result in any new
  states." The speed is of the order of root(g J) times a, a the lattice spacing; the strength of the coupling is
  of the order of root(J / g) (rotor paper, II C). Neither paper gives the wave's beat against its length.
- **Charges.** "[T]he endpoints of the strings behave like electric charges." Ends come in pairs: "there is no way to
  create a single end of a string all by itself." With a hopping term, charges move, are made two at a
  time on neighboring points, and the hopping term "allows positive and negatively charged fermions to
  annihilate each other if they occupy neighboring sites".
- **Fermions by a "twist".** Multiplying the square term by a sign that depends on nearby links (their
  "twist") turns the ends from bosons into fermions; the light is unchanged. With more engineering (charges
  confined to two sublattices, half a turn of phase through each doubled square) the ends are massless
  electrons with a linear beat near special short wave numbers on the lattice's long diagonals.
- **What they say is not reached.** One speed for light and for the electrons is not automatic: "the speed
  of light ... and the speed of the massless Dirac fermion ... are not the same in our rotor model.
  However, we can tune the value of t". And: "we do not know how to produce the neutrinos, SU(2) gauge
  bosons, or gravitons"; "we do not know how to obtain chiral fermions ... from any local lattice model";
  the models "are neither simple nor beautiful".

### Question (b), answered

*What does the lattice need so that light has two crosswise kinds and one speed in every direction at long
waves?* Two things [body]: a rule that strings do not end (their V term, which is the lattice form of "what
flows in flows out" at every point), and the strings in the fluctuating quantum phase. The first removes
the third, lengthwise wave; the second makes the wave massless. One speed in every direction at long waves
is not argued in the papers; in our small-ripple opening of their equation (the look's L1, L2) the two
crosswise kinds have the same beat at every wave length and in every direction, and the speed is the same
in all directions up to a correction of the order of (lattice spacing / wave length) squared **[ours, to
verify against Wen 2003]**. *What happens at short waves?* The papers do not say. By the same opening
[ours]: the packet slows as cos(π / L) along a cube edge for a wave L edges long, and stops at L = 2
(edge), 1.41 (face diagonal), 1.15 (long diagonal). At L = 4 root 3 it runs at 0.899, 0.949 and 0.966 of
full speed.

### Beside our record

- **T116 and the arrow web.** *Theory's structure.* Our candidate arrow rule carries a long wave (T116) and
  stalls along a cube's long diagonal at 7.008 edges (the correction of 27 December). The plain lattice
  photon stalls six times shorter, and at 4 root 3 edges our rule's packet runs at 0.51 and 0.46 of its own
  long-wave value along an edge and a face diagonal where the lattice photon keeps 0.90 and 0.95. The webs
  and rules differ (ours has face and box-diagonal steps, a table at each node and a tick; theirs is a
  cubic lattice in continuous time), so this is not a test of our rule. It does say that slowing near the
  grid's own size is ordinary for lattice light, that *where* it sets in belongs to the rule, and that a
  stall at seven edges is early. A question it raises for our node table, ours to check: does the table
  have the lattice form of "what flows in flows out", and what are its other ten waves doing at short
  lengths? In their model the unwanted waves are pushed out of reach by an energy cost; ours has none.
- **String ends and her flaws.** Not to be forced. What is alike **[ours]**: charges come only in opposite
  pairs, made together and unmade together by rule, as her matter and antimatter are; and the sign of a
  charge in their bookkeeping rides on the two kinds of lattice point, as her black and white points do. What
  is not alike: their charge is the *end of a line of excited links*; her matter is curl on the black-to-black
  diagonal of a square and antimatter on the white-to-white one, a property of a square. Their "twist" is a
  sign in an energy term that changes how two ends behave when swapped; it is not her twist, and the shared
  word means nothing. Their pair that meets leaves nothing behind in the model as written; hers leaves two
  photons.
- **T115 (a crowd of versions making a long wave).** Their light exists only as a quantum superposition of
  string patterns. It is not a crowd of classical versions added up afterwards, and nothing in it bears on
  whether such a crowd can make a long wave. No help and no objection.
- **"No clock runs in empty space".** All of group C takes time as given from outside (they say so: "our
  approach is based on Hamiltonian formalism where space and time are treated very differently"; the fluid
  papers use laboratory time). They neither support nor oppose her statement. *Theory's structure.*

## What we can lean on, in one list

| Lean on | From | For |
|---|---|---|
| K; tick × root K; rods per far-away stretch × root K; light / K; ln(root K) = G M / (r c^2), Laplace's rule | Puthoff, 7, 11, 13 to 15, 20, 61 | the definitions box of the clock-and-angle work; the "middle rule" for the swing |
| "the two shares are equal" = "light measured on the spot is unchanged" | Puthoff, 15 | saying what a rule for the swing must deliver |
| (1 + gamma) / 2; the first half in any metric theory, the second from space | Will, 4.1.1 | the measured statement of the two shares; Cassini's 2 parts in 100,000 |
| the acoustic interval; the inward-flow form of the still mass | Barceló, Liberati and Visser, 2.3, 2.8 | saying plainly that the split into shares is a telling |
| strings that cannot end → two crosswise kinds; string ends in pairs → charges | Levin and Wen | a published checklist for any rule that claims to carry light on a web |
| "the geometric picture is a long-wave statement" | Marino; the review article | keeping the three light questions apart |

## Verdict (rule 15)

- The bookkeeping of the two shares: **FOUND**, now read line by line (Puthoff; Will for the measurement).
- A published reason for the *size* of the slowing that comes out of a medium's own motion: **NOT FOUND
  among the papers read here**; the review article reports attempts that give a short-range or one-number
  gravity. This is a statement about seven papers, not a search.
- A swinging or vibrating link as the reason the shares are equal: still **UNCLEAR** (unchanged from
  24 December; nothing read today bears on it except Puthoff's different reason).
- Light with two crosswise kinds out of a lattice: **FOUND** (Levin and Wen), by a quantum mechanism our
  toy does not have.

What would change this: Dicke 1957 and 1961 read (where the rules Puthoff quotes are argued); Wen 2003 read
(the photon's beat on the lattice, to replace our opening); Girelli, Liberati and Sindoni read (the
medium's own Poisson equation); the published criticisms of the polarizable-vacuum telling found and read;
a physicist's eye on sections 1 and 4.
