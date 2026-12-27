# Reading note: path amplitudes in optics, and many interacting worlds

**Date:** 27 December 2026 (UTC). **Who read:** an assistant session, at the owner's request of this date:
*"Please read the nearest published, incorporating their approach, math, models, and analogies where
possible. if they do not align with what we are seeing, explain where. I would like to lean on their
definitions and work where possible and come back to our own ideas afterward."*

**Why these three.** The outside review of 27 December 2026 (`docs/handoffs/REVIEW_REPORT_2026-12-27.md`,
section 2.11) named them as the nearest published neighbors of two things in the record: a photon as versions
adding arrows (T115), and whole worlds as the source of quantum behavior (the versions as daughters,
`HYPOTHESIS.md`). Until today none had been opened by us.

**The answer first.**

- *Checks out.* The rule in the record for when arrows add and when odds add is the published one (Field,
  equations (2.3) and (2.8)). The arrow `graphity.two_path` gives one version, one turn for each wavelength of
  route, gives the same sums as the published arrow. Counting whole worlds with equal weight, not knowing
  which one we are in, is a published way to get the odds (Hall, Deckert and Wiseman, section I.A).
- *Does not line up.* (1) In the published rule light's own arrow does not turn in flight; the *source's*
  arrow turns while it waits to emit, and the color is the rate of that turning. (2) Versions that turn at
  different rates do not blend into a long wave: summed over the time of detection they add as brightness,
  each interfering with itself alone. T115's pattern that "depends on distance" is the published rule frozen
  at one instant; summed over time it is gone (exact, the look below). (3) Counting worlds by itself gives no
  dark stripes; the many-worlds paper needs a force between worlds for every quantum effect it reproduces.
- *Nearest published model.* For T115, Field's formula (9.5) with (9.9). For the daughters as versions, Hall,
  Deckert and Wiseman's equation of motion (11) with the potential (19), (23).

Every statement below is marked: **published** (with the section or equation we read), **exact** (arithmetic
done here), **ours, unverified** (our reading or our reasoning), or **general knowledge, to verify**. Every
mismatch names its kind: a *convention*, a *measurement*, or a *theory's structure*.

## What was read, and how

| Source | Identifier | Read | Not read |
|---|---|---|---|
| J. H. Field, "Quantum Mechanics in Space-Time: the Feynman Path Amplitude Description of Physical Optics, de Broglie Matter Waves and Quark and Neutrino Flavour Oscillations" | arXiv quant-ph/0503026 (title and author checked on the paper; the journal reference, Annals of Physics 321 (2006), is from memory, to verify) | The TeX source: sections 1 to 4, 8, and the two-slit parts of 9 (photons and the start of electrons); equations (2.1) to (2.25), (3.1) to (3.20), (4.1) to (4.20), (8.1) to (8.10), (9.1) to (9.21) | Sections 5 to 7 (refraction, reflection), the kaon and neutrino parts of 9, the appendices, the figures |
| M. J. W. Hall, D.-A. Deckert, H. M. Wiseman, "Quantum phenomena modelled by interactions between many classical worlds" | arXiv 1402.6144; Phys. Rev. X 4, 041013 (2014) (title and authors checked on the paper) | The TeX source, whole body: sections I to VII, appendix C; appendices A and B skimmed | The figures as images |
| R. P. Feynman, R. B. Leighton, M. Sands, *The Feynman Lectures on Physics*, volume III, chapter 1 | feynmanlectures.caltech.edu | **Not reached.** The site refused the automated request (403), and the session's permissions blocked an archived copy. Not retried | The whole chapter |

Equation numbers: Field's are as printed. The many-worlds paper's are counted from its arXiv TeX source and
should match the journal's; to verify against the printed version.

## 1. Field: the path-amplitude rule for light

### His definitions, then in her objects

1. **Which arrows add** (published, section 2). An experiment has one prepared start |i> and one measured end
   |f>. A *path amplitude* is the product of the amplitudes of the steps along one unobserved way of getting
   from that start to that end (2.2). The *probability amplitude* is the sum of the path amplitudes over all
   such ways (2.3), and the probability is its length squared (2.1). When the start or the end is one of a
   set, the probabilities are added over the set (2.8):
   P = sum over ends, sum over starts, of | sum over unobserved ways |^2.
   He credits the four rules to *The Feynman Lectures*, volume III, chapter 3.
   *In her objects:* a **version** is one unobserved way; its **arrow** is the path amplitude; arrows of
   versions that share the start and the end are added; once anything tells two groups apart (a different
   start, a different end) the groups' brightnesses are added. This is the rule `HYPOTHESIS.md` carries as
   "the published rule for when arrows add and when odds add (general knowledge, to verify)". It now has a
   source: Field (2.3), (2.8).
2. **Where the arrow turns** (published, sections 2 and 4). For light the step "the photon flies from here to
   there" has the amplitude 1/r with **no turn**: (2.13), from the general (3.11) with zero mass. His footnote
   quotes Feynman's *QED*, page 103: "Once a photon has been emitted there is no further turning of the arrow
   as the photon goes from one point to another in space-time." What turns is the **source**: the excited atom
   waiting to emit carries exp[-(i/hbar)(E_i - E_f - i Gamma/2)(t_emit - t_0)] (4.6), Feynman's "stopwatch
   hand". The photon then moves at c along each way, so a longer route means an earlier emission (4.7), when
   the hand had turned less.
3. **The arrow of one route** (published, (4.8) to (4.11)). With kappa = (E_i - E_f)/(hbar c), which is
   2 pi over the wavelength (4.9), (4.20), and rho = Gamma/(2 hbar c) (4.10), a route of total length r seen at
   the time t_D carries, up to factors that do not turn,
   exp[(i kappa + rho) r] * exp[-c (i kappa + rho)(t_D - t_0)].
   At one detection time that is one turn for each wavelength of route. *In her objects:* this is exactly the
   arrow of `graphity.two_path`, exp(2 pi i k r), for one version; the second factor is common to every route.
4. **Waves fall out** (published, (4.12), (4.13)). When the source lives long (rho much less than kappa) the
   dependence on distance is the spherical wave exp(i kappa r)/r, which obeys the standard wave equation; "the
   description provided by the path amplitude formalism is mathematically identical to the classical wave
   theory of light."
5. **Two openings with real distances** (published, (9.3) to (9.9)). Summed over the detection time,
   P = 2 tau |A_0|^2 { 1 + exp[-(r_B - r_A)/(2 c tau)] cos(kappa (r_B - r_A)) }   (9.5),
   with r_B - r_A = 2 (d + h/2) y / l for a spot at height y on a screen l away (9.7), so the stripes are
   wavelength * l / (2 (d + h/2)) apart (9.9). His 2 (d + h/2) is the distance between the openings (our
   reading of (9.7); the figure was not rendered). His number: l = 10 cm, 1 mm, 5893 angstrom gives 29
   micrometers.
6. **The source's lifetime is the length over which stripes last** (published, (9.5) and a footnote in
   section 4): the factor exp[-(route difference)/(2 c tau)]; the "coherence length" c hbar / Gamma is about
   3 m for an atom and 30 km for a laser.
7. **Matter is different** (published, (3.11), (9.14)). A particle with mass carries the turn
   exp(-i m c^2 tau / hbar) in its *own* time tau; for an electron the phase comes from the electron's own
   flight, for light entirely from the source ("the contribution from the photon propagator vanishing").
8. **Paths and worlds** (published, section 2, his comparison with Everett): "Everett's two possible 'worlds'
   are simultaneously present when the corresponding path amplitudes are added"; with endlessly many paths,
   "it is as though an infinite number of classically distinct 'worlds' contribute, in parallel".

### What we can lean on directly

- The rule for adding, (2.3) with (2.8), as the definition of "versions not yet told apart".
- The two-slit formula (9.5), (9.7), (9.9) as the measurement-shaped target for any light rule of ours:
  bright where the routes differ by a whole number of wavelengths; spacing wavelength * l / a; fading over the
  source's coherence length.
- "Light carries no clock, matter carries one at the rate m c^2 / hbar in its own time" ((3.11), (4.5) and
  the text under it). This is the published form of two lines of hers (time from matter; no clock in empty
  space); the other reading notes of this date cover the clock papers.

### Where it does not line up with our record

| Ours | Published | Kind |
|---|---|---|
| The arrow turns as the light goes, once for each turn of its corkscrew | The arrow does not turn in flight; the source's hand turns; a route's arrow is set by when the light had to leave | For one rate of turning, a **convention**: the sums are the same (the look, E6, and T116's control). As a statement of where the color lives, a **theory's structure** |
| The tight turn is the shortest wave there is, and red light is a crowd of tight versions slightly out of step | The wavelength is the source's own: kappa = (E_i - E_f)/(hbar c). "There is no length scale in the propagator of a free on-shell particle" (after (3.11)) | **Theory's structure** (a rule on a continuum has no shortest wave; hers has a web). No measurement is named here for or against a shortest wave |
| T115's stand-in: the arrows of versions with different wave numbers are added at one frozen instant | Different wave numbers turn at different rates in time. Field sums the brightness over the detection time ((8.5), before (9.5)); for electrons his sum over momenta pairs each momentum only with itself (the delta function in (9.21)). Summed over a beat, each version interferes with itself alone (ours from his (4.11); **exact** in the look, E7) | **Theory's structure**, with the **measurement** behind it that stripes sit at the source's own wavelength * l / a (Field calls (9.8) "identical with the well-known result derived using the classical wave theory") |
| "The pattern keeps its form wherever the screen stands" (already corrected, 27 December) | Spacing grows in step with the screen's distance (9.9) | **Measurement** |
| A version is a winding path | Each way is straight flights at c between places the light could be scattered (source, opening, detector); nothing winds | **Theory's structure** |

**Does anything here resemble "many versions of one photon, each a tight winding"?** No. The many versions
are the many *places the light could have gone* (every point of an opening, of a glass sheet), all carrying
the one rate of the one source. The nearest published thing to a tightly zig-zagging path is the checkerboard
for a particle *with mass* in one dimension, already in the notebook; nothing read today does it for light.

**A caution about this source (ours, unverified).** Field's paper also reports results that differ from
standard physics: a reflection coefficient "markedly different" from Fresnel's formula, a different phase
for neutrino oscillations, and the claim that a photon has no wave packet in space. Fresnel's formula is
measured (general knowledge, to verify), so those parts are not leaned on. What is leaned on is where he
reproduces standard optics: sections 2 to 4 and the photon two-slit. One printed number did not reproduce
(below, E2).

## 2. Feynman's Lectures, volume III, chapter 1

Not reached (see the table). What is on record from it comes through Field: he cites volume III, chapter 3
for the four rules above and chapter 1 for the electron two-slit thought experiment. The sentence "amplitudes
add for alternatives that cannot be told apart, probabilities add for those that can" stays **general
knowledge, to verify** as Feynman's wording; as a rule it is **published** in Field (2.3), (2.8).

## 3. Hall, Deckert and Wiseman: many interacting worlds

### Their definitions, then in her objects

1. **A world** (published, abstract and section I): "an entire universe with well-defined properties,
   determined by the classical configuration of its particles and fields." There is "a huge, but finite,
   number" N of them. No wave function exists; it is "recovered (as a secondary object) from the motion of
   these worlds".
2. **Odds by counting** (published, section I.A and (12)): "Probabilities arise only because observers are
   ignorant of which world they actually occupy, and so assign an equal weighting to all worlds compatible
   with the macroscopic state of affairs they perceive." *In her objects:* her versions not yet told apart,
   counted with equal weight, "no way to tell which we are in". This part lines up.
3. **The extra thing beyond counting** (published, section II.A, equation (11)):
   m x''_n = f(x_n) + r_N(x_n; X): each world obeys Newton's law, plus a force r_N from the *other worlds*.
   "In the absence of the interaction with other worlds, each world evolves according to classical Newtonian
   physics. All quantum effects arise from, and only from, the interaction between worlds."
4. **The force** (published, (15), (19), (20)): it comes from a potential
   U_N = sum over worlds and coordinates of g^2 / (2 m), with g about (hbar/2) (grad P)/P, P the density of
   worlds in configuration space. It is a push apart between worlds whose configurations are close. In one
   dimension with the worlds in order x_1 < ... < x_N (23):
   U_N = (hbar^2 / 8m) sum_n [ 1/(x_{n+1} - x_n) - 1/(x_n - x_{n-1}) ]^2.
   The force on one world involves five neighbors (24), (25). Two worlds can never share a configuration.
5. **Near means near in everything** (published, section I.A): the force matters only when two worlds are
   close in configuration space, that is, when *every* particle of one is near its partner in the other;
   they call the result "super-nonlocality" (section VII).
6. **What is needed for the quantum limit** (published, section II.B): the worlds spread as |Psi|^2, *and*
   their velocities set by a smooth phase, (3), at one time; and N going to infinity.

### What they reproduce, and with how many worlds (published)

| Result | Worlds | Where |
|---|---|---|
| The mean position and momentum follow the classical law (Ehrenfest) | any N, exactly | (26) |
| A free packet's spread grows as time squared | any N, exactly | (29) |
| Tunneling and reflection at a barrier | 2, by hand: the lead world passes if v_0 + hbar/(2 m q_0) exceeds sqrt(2 V_0 / m) | (30) to (34) |
| Zero-point energy of an oscillator: (1 - 1/N) hbar omega / 2 | any N; 11 worlds give 5/11 against the quantum 1/2 | (36), (37) |
| The ground state's bell shape | 11, from the recurrence (42), (43) | section V, figure 2 |
| Two-slit stripes | 41, one dimension, "at least qualitatively" | section VI |

### What they do not do (published, sections VI and VII)

- Spin, and entanglement ("teleportation and Bell-inequality violation"), are "matters for future
  investigation"; they need worlds of two or more dimensions.
- Nodes: two wave functions with the same density and the same velocities (a real one and its absolute value)
  give the same worlds and "are indistinguishable in the MIW approach, contrary to quantum predictions".
- How the two-slit result converges as N grows "remains to be investigated".
- Which starts give quantum behavior is "one of the big questions"; the velocities must be put in by hand.
- For finite N the approach "can only ever give an approximation to quantum mechanics".

### Against her picture

| Hers (`HYPOTHESIS.md`, 24 and 25 December) | Theirs | Kind |
|---|---|---|
| A version is one of the endlessly many daughters that began exactly as ours did | A world is a whole universe; a huge but *finite* number; worlds must *differ* (no two may share a configuration), and how densely they sit is the whole content | **Theory's structure**. Her "versions not yet told apart" (alike in all that has touched the observer) is the closer match than "began exactly alike" |
| The odds come from counting versions | The same: equal weight, Laplace's counting | Lines up (published) |
| The cancelling "needs the published arrows", put in (step 10) | No arrows at all; the dark places are where the push between worlds keeps worlds away | **Theory's structure**: a published second way to get dark stripes, shown only roughly (41 worlds, one dimension), with the node problem open |
| No rule in this record lets one daughter act on another (ours, from reading `HYPOTHESIS.md`; to check) | Without a force between worlds every world is classical | **Theory's structure**, and **exact** in the look: with the force off, the worlds all sit at the bottom, spread 0, energy 0 |
| Daughters are born (a burp, twins) and are separate | Worlds have no birth and no place; they coexist and push on each other wherever they are alike | **Theory's structure** |

**The headline "Can whole daughters that began alike be the source of the versions?"** The paper's answer to
its own form of that question: of the set and the odds, yes by counting; of the interference, only with an
added force between worlds that are nearly alike, and only in the limit of very many worlds. That agrees
with our line under her headline ("it is not the source of the cancelling"), and adds the published
alternative to arrows.

**The withdrawn line** (`WITHDRAWN.md`, section 7, "Superposition as the set of undetectably different
versions of the whole world"). A relation only, nothing proposed back: this paper is the nearest published
form of "superposition is a set of whole worlds", and it differs from the withdrawn line in the two ways
that carry its results: its worlds differ in configuration, and they push on each other.

## 4. The look: their arithmetic, reproduced, then on our objects

`sandbox/neighbors_path_amplitudes_look.py`; output `sandbox/out/neighbors_path_amplitudes_look_run1.txt`.
Ten expectations written in its header before the first run. Nine held; one failed as written. A first look
is not a finding (rule 16).

| | Expectation | Result |
|---|---|---|
| E1 | Field (9.9) gives between 29.0 and 30.0 micrometers (printed: 29) | **Held**: 29.465 |
| E2 | Field's printed fading "exp(-1.8e-11 n)" is not reproduced by (9.5); ours 1.8e-7 for each stripe | **Held**: 1.820e-7. Four powers of ten from the print; which is right is not settled, and nothing leans on it |
| E3 | The recurrence (42), (43) gives the paper's closed forms at 2, 3 and 4 worlds | **Held**: (-0.70711, 0.70711); (-1, 0, 1); (-1.17915, -0.33108, 0.33108, 1.17915) |
| E4 | Energy for each world is (1 - 1/N)/2 from their (18) with (23), and their force (24), (25) balances, at N = 2, 3, 4, 11, 41 | **Held**: to 6e-17; largest unbalanced force 1.5e-11; 11 worlds give 0.454545 = 5/11 |
| E5 | 11 worlds: the stepped density within 15 % of the bell curve at the four central steps (a guess) | **Held**, much closer: 0.984 to 0.985 at the center, 1.045 at the outer steps; spread 10/11 of the quantum one (C1) |
| E6 | Control: one instant reproduces `two_path.brightness` and T115's reading 1, 0.70711, 0, -0.70711, -1 at m = 10, 20, 40, 80 | **Held**: to 4e-13 |
| E7 | The same crowds (2, 8, 32 versions) summed over one whole beat of detection time: same brightness at all five distances; nothing at the slow pulse's spacing; brightness = sum over versions of 2 (1 + cos(2 pi k (r1 - r2))); a crowd of 2 reads 0.5 and 0.5 at its two tight spacings | **Held**: change with distance 2e-11 of the mean; reading at the slow spacing 8e-15; miss against "each with itself alone" 2e-11; 0.500000, 0.500000 |
| E8 | One version on a real screen (openings 20 wavelengths apart; screens at 2,000, 4,000, 8,000): first bright stripe at D/a within 0.1 % | **Failed as written**: 100.126, 200.251, 400.502, that is 0.126 % wide of D/a. The spacing doubles exactly with the distance. Our tolerance was wrong: wavelength * D / a is the formula for openings many wavelengths apart; on exact routes the stripe is at D / (a sqrt(1 - (wavelength/a)^2)), 0.125 % wider at a = 20, at every distance |
| E9 | T115's crowd of 2 (m = 40) summed over a beat, same screens: first bright stripe at D/(a k_mid) within 0.2 % | **Held**: 102.632, 205.263, 410.524 against 102.56, 205.13, 410.26 |
| E10 | Field's fading factor in (9.5) is what a crowd spread like the source's natural line gives when its members add as brightness | **Held**: largest miss 3e-4 (the cut-off tails of the line) |

What E6, E7 and E9 say together (exact, for the published rule applied to our stand-in's crowd; ours,
unverified as physics): T115's "depends on distance" is the pattern at one frozen instant. That pattern
slides along at light's speed, and a detector that sums over time sees none of it. What it sees is stripes
at the *tight* spacing, the same at every distance, fading and returning as the route difference grows (for
a crowd of 2 the depth is |cos(2 pi difference / m)|: gone at a quarter of the slow pulse, back at a half).
Under the published rule a crowd of tight versions is short-wave light with a short reach of stripes. It is
not long-wave light. In the review's three light questions this is question 1, and the published answer is
no. It also means T115's failure was not special to how we froze the crowd: the time sum removes the
slow stripes altogether, it does not repair them.

What E3 to E5 say (exact): eleven whole worlds with the published push between them already sit in the bell
shape to 2 % at the center, with 10/11 of the quantum spread and 5/11 of hbar omega of energy for each. The
same eleven with the push switched off all sit at the bottom. The shape is made by the force, not by the
counting.

## 5. What this leaves open (ours, unverified; questions, not decisions)

- Under the published rule the color of light is the rate of the source's turning, and light in flight does
  not turn. If the corkscrew of her lane is kept, the published rule gives it nothing to do for color; it
  could still be how light *moves* on the web (T116's question), which the other notes of this date address.
- If the versions are to make the stripes without arrows put in, the only published route read today is a
  force between worlds that are nearly alike. Her record has the counting and not the force.
- Not checked: Field's sections 5 to 7; whether the time-summed result holds for a detector faster than the
  beat (general knowledge, to verify: beats between two light sources are seen in time by fast detectors);
  the many-worlds paper's two-slit run itself (41 worlds; not rerun here).

## Sources not opened, named in what was read

Feynman, *QED: The Strange Theory of Light and Matter* (Field's source for the arrows); *The Feynman
Lectures*, volume III, chapters 1 and 3; C. Sebens, "Quantum mechanics as classical physics", arXiv 1403.0014
(named by Hall, Deckert and Wiseman as the independent suggestion of the same idea, and for the node
problem); Schiff and Poirier, "Quantum Mechanics without Wavefunctions", J. Chem. Phys. 136, 031102 (2012)
(a continuum of trajectories read as a kind of many worlds).
