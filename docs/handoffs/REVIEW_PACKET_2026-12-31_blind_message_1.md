# Review request: a tape on a lattice, and particles as its closed loops (31 December 2026, evening)

You are a fresh reviewer. You have not seen the work behind this, and you have no access to its files:
everything you need is in this message. Your job is to find what is wrong, inconsistent, undefined or
overstated. You are given definitions, rules and questions, **not answers**. Give no credit for effort.
After you have answered you will be sent what the session that drafted this concluded, with its code, so
that the two can be set side by side. Do not guess at it.

**Background.** The owner of this hypothesis is a software engineer, not a physicist. The picture is hers.
Some rules are in her own words and some are an AI assistant's wording that she agreed to; each rule says
which. She wants errors found fast and said plainly. "This is already published" is good news to her: she
wants published mathematics she can apply to her picture. Her bar, in her words: "for us is right on the
money or no success."

**Scope.** Two things. (A) A piece of exact geometry: a strip carried along paths on a lattice, and which
closed paths bring it back onto itself. This can be computed, and nobody outside the drafting session has
checked it: please compute it yourself, with your own code and exact arithmetic where you can. (B) The
bookkeeping of particles laid on that geometry: charge, antiparticles, color, spin, weight (mass).
Gravity and cosmology are out of scope.

## How to answer

- Plain language. Define a term the first time you use it. She reads every word.
- Label every statement as one of: **exact** (you computed or proved it here; show the arithmetic or the
  code, and say what you actually ran); **published** (you opened the source in this session; name it and
  the passage); **general knowledge, to verify** (from memory); **your interpretation**.
- Take measured numbers from the Particle Data Group's tables if you can open them, and say that you did.
  If you cannot, give them from memory and mark them so.
- Label every objection as one of three kinds: a **convention** (free to change, never a reason to reject);
  a **measurement** (the rules must reproduce the number; do the arithmetic before you object); or a
  **theory's structure** (part of how the standard theory is built, replaceable by anything that gives the
  same numbers). Only a measurement can stop a rule.
- Where a rule is too vague to test, say exactly which definition is missing. Where it can be read two
  ways, test both and say which reading each result belongs to.
- Do not invent a citation. Do not write "nobody has done this"; say what you searched.
- Use only what is in this message. Earlier versions exist and were set aside; do not guess at them.
- Do not repair the picture or propose new mechanisms until question 17. First test what is written.

## Part 1. The lattice and the tape (definitions; all of Part 1 is the drafting session's wording)

1. **Points.** The points (x, y, z) with whole-number coordinates. A point is **black** if x + y + z is
   even and **white** if it is odd. A link joins two nearest points, so always a black one to a white one.
2. **Steps.** A step is one of the 24 vectors with entries ±2, ±1, ±1 in any order: the long diagonal of
   a box of 1 × 1 × 2 links. A step joins two points of one point color. The **color of a step** is one
   of three: x, y or z, the direction its two-cube box points (which entry is the ±2). Note the two
   different things called color: the black and white of points, and the three of steps.
3. **Paths.** A path is a run of steps. From a step the path may go on by any of the 24 steps, straight
   on and straight back among them (rule G2). A **closed run** comes back to its first point. A **ring**
   is a closed run that visits no point twice.
4. **Ways on.** A way on is a pair: the step just taken, v, and the next, w. The path bends there by the
   angle whose cosine is v·w / 6. Three kinds have names in the owner's picture: a **tight turn**
   (v·w = 5), a **wide bend** (v·w = −1) and a **fold** (v·w = −3). The other values of v·w have no names
   of hers yet.
5. **The hand of a tight turn.** At a tight turn both steps make the same dot product, 4 or −4, with
   exactly one of the cube's four corner-to-corner lines p = (1, 1, 1), (1, −1, −1), (−1, 1, −1),
   (−1, −1, 1). The turn is **right-handed** if (v × w)·p has the same sign as v·p, and **left-handed**
   otherwise: the hand of a screw that advances the way the path goes. Three tight turns of one hand in a
   row are called here **one whole turn of tight coil**.
6. **The tape.** A flat strip is carried along the path: at every step it has a direction across itself,
   at right angles to the step. At a way on from v to w (w not v and not −v) the strip is carried by the
   **plain fold**: the rotation about the line v × w through the angle between v and w, the least
   rotation that takes v to w. Going straight on, it is not turned. Going straight back, the least
   rotation is not one rotation: question 5 asks about it.
7. **The path's own turning.** Round a closed run, the plain folds one after another make a rotation that
   brings the first step back to itself, so it is a turn about that step by some angle. Call it θ.
8. **Twist.** A turning of the strip about its own length, laid on a step, in whole thirds of a turn,
   with a direction. Written below as signed thirds: +2/3, −1/3.
9. **Closing as tape.** A loop with its twists closes as tape when θ and the twists together come to a
   whole number of full turns, so that the strip meets itself exactly, the same face up. A loop **can
   close** if some set of twists in whole thirds does that.

## Part 2. The rules as they stand tonight

Tags: **[owner]** her own words, standing. **[owner, leaning]** her words given as a question, a "maybe"
or an "I think"; not a decision. **[agreed]** an assistant's wording to which she answered yes. **[ours]**
the drafting session's reading; she has not confirmed it.

### Shape

- **G1 [owner].** "Tape closing and twist in thirds are kept."
- **G2 [owner].** The ways on are the eight cubes that meet at a point, with three two-cube boxes in each:
  "imagine a point in the middle of four cubes with another four cubes on top that point can go on a box
  diagonal to any of those eight cubes. Each cube 3 way angle is part of 3 boxes, up, right, and left."
  And: "back exactly is one of the 24." An earlier rule allowed only eight of the 24: the last step turned
  a third of a turn about one of the four corner-to-corner lines.
- **G3 [owner].** A coil winds either way: "I accept multiple kinds/ curl handedness". A loop is a
  particle; "a loop can have folds w/o twist."
- **G4 [owner, leaning].** "I think the color is more about which box in the hypothetical 2x2x3 the quark
  lives in. the structure requires 3 colors." **[ours]** read as: a quark's color is the color of the step
  its twist sits on.
- **G5 [owner].** "3 folds are related to the 3 colors. where possible, the fold will occur on the twisted
  coil segment."
- **G6 [owner, leaning].** "a Planck space can maybe hold just one coil per box".

### Charge, mirror images and antiparticles

- **C1 [owner].** "Charge is twist carried by spin." A loop's charge is its net twist: the signed thirds
  summed round the loop.
- **C2 [owner].** "the step it's better to think of as 2/3. 1/3 is a 2/3 going the wrong direction." An up
  quark is +2/3. A down quark is −1/3.
- **C3 [agreed].** The sign of a charge goes by the twist's own direction. It does not go by the twist's
  direction relative to the hand of the coil it sits on, and it does not go by the black or white of the
  points.
- **M1 [owner].** A mirror reverses a coil's hand together with its twist's direction: "the coil also
  reverses, so a canceling would stay canceled, and add would stay add".
- **M2 [agreed].** An antiparticle is the mirror image of its particle: every twist turned the other way
  and every coil of the other hand. **[ours]** So the picture has no mirror that keeps a charge.
- **M3 [owner].** Curl is made in pairs, curl with anti-curl, and twist with its opposite. A twist and its
  opposite that meet cancel, and their curl leaves as photons.

### Curl, coil and weight

- **W1 [owner; the wording agreed].** "four thirds of twist is one anti-curl": a full curl is worth four
  thirds of twist. A twist cancels that many thirds of the curl it sits on, and a curl's weight is the
  square of the thirds left, in **parts**. The ladder: no twist 16 parts, a down's curl 9, an up's 4, an
  electron's 1, a neutrino's 0. One part is 0.4332 MeV: the electron's measured 0.511 MeV less a cost
  for its charge, which was set by an assistant and is not under review here.
- **W2 [owner], two statements that stand side by side.** A working assumption of 28 December: three folds
  make one curl, and the loop used so far for an electron is the triangle of three folds. And on 31
  December, of a loop with one whole turn of tight coil of one hand on a quark's half and one of the
  other hand on its antiquark's half: "that is two curls one for each".
- **W3 [owner].** "I use the word coil to mean a curl without a twist". A coil weighs 16 parts, 6.9315 MeV,
  the same for every coil.
- **W4 [owner].** "Coils set together and cancel." **[ours]** read as: a right-handed with a left-handed.
- **W5 [owner].** How much coil a particle holds "has to do with can they stabilize the particle long
  enough to be created then observed, and what particles are free to combine from or break down. The rule
  is at least a curl for each quark, then a bunch of coils in diff handedness."
- **W6 [agreed; "Agreed it is a fit"].** The number of coils in a particle has so far been chosen to match
  its measured weight: about 134 for a proton. She also writes of a proton with "67 coils w no twist". The
  two counts are not reconciled.
- **W7 [owner].** A fold and a wide bend weigh nothing. Of the ways on that have no name: "If a turn weighs
  nothing, 4 turns can't weigh as much as a coil".
- **W8 [owner: "a good current hypothesis"].** Loops with the same twists and the same coil are **versions**
  of one particle. (Versions is her word for the alternatives in a quantum superposition.)

### Particles

- **P1 [owner].** Electron: three thirds of one direction (−1/3, −1/3, −1/3) on one loop, sharing one curl.
- **P2 [owner].** Neutrino: "2/3 each way". Net twist zero; its curl is cancelled completely.
- **P3 [owner].** Proton: up, up, down, with "a curl for each quark -> but not in an electron." Neutron:
  up, down, down, a curl each **[agreed]**.
- **P4 [owner: "yes this makes sense"].** A quark with an antiquark on one loop (a pion, for one). Such a
  loop "must also have some ... coils to get it up to the pions observed weight".
- **P5 [owner, "I think"].** Of the rho, the same pair as a pion with spin 1: "the twist on it and anti
  twist are held on the opposite side of the particle. They each take half of a spin and there would have
  to be a lot more coils to support that".
- **P6.** Not defined by any rule: what makes a strange quark differ from a down; the heavier quarks; the
  muon's and the tau's layout; the W and Z.

### Spin

- **S1 [owner].** "full spin on half a curl (the photon, spin 1); half spin on a full curl (matter, spin
  1/2); spin needs twist present, not net twist, so the neutrino spins."
- **S2 [agreed].** A half spin for each curl that holds twist; spins may cancel in pairs. Her words of the
  electron: "they are all on the same loop so they can only catch a 1/2 spin across all the 3 twists".
- **S3 [agreed].** In the lightest particles of three quarks, two of the same kind never cancel each
  other's spin; two of different kinds may.
- **S4 [owner].** "Heavy means no cancel 3/2 spin".

### Counts, and what holds a particle open

- **K1 [owner, leaning].** "I think loop count is conserved".
- **F1 [agreed].** The pull between quarks is steady: moving two quarks apart means more coil between
  them, and every coil costs the same.

### Open, and the owner's to decide (do not fill these in; say only what each choice would cost)

How a twist cancels thirds of its curl: whichever way it turns, or only against the hand of the coil it
sits on. What one curl is on the tape (W2). Where on a loop a twist sits. Whether a loop may cross
itself, and whether tape may lie doubled on itself. Whether a loop of a quark with an antiquark counts as
a loop in K1. What a tight turn that is not part of a whole turn weighs.

## Part 3. Questions

Answer in order. Where a question cannot be answered because something is undefined, say what is missing.

### A. The geometry (compute it yourself; say what you ran)

1. **The path's own turning.** For a closed run, which values can θ take? Is θ ever exactly a third or two
   thirds of a turn? State the condition under which a closed run can close as tape, for runs of every
   length, and prove it or give a counterexample. When a run can close, what must its twists add to? Does
   closing depend on where on the loop the twists sit?
2. **Counts.** Count the closed runs that start at the origin with the step (2, 1, 1), visit no point
   twice, and are back at the origin after n steps, for n = 3 to 8, or as far as your tools reach (say
   where you stopped). For each n give: how many there are; how many can close as tape; and how many can
   close among those whose every way on, the last back to the first included, is a tight turn, a wide bend
   or a fold.
3. **Hands.** On a loop that can close, is the number of right-handed tight turns tied to the number of
   left-handed ones? Can a loop that closes hold one whole turn of tight coil and no other tight turn?
   What is the smallest ring that can close and holds a whole turn of tight coil, and what else does it
   hold? Where does a run of tight turns go in space, in one hand and in mixed hands?
4. **Crossing.** Can two steps of one ring cross, meaning that the two segments meet at a point that is
   not an end of both? If so, where, and how common is it among rings that can close?
5. **Straight back.** Take the loop of two steps, out along one step and straight back. The least
   rotation at a turn-back is not one rotation. What are the natural ways to carry a strip round a
   turn-back? Under each, which pairs of twists, one on each leg, let the loop close? Does any
   measurement choose between them? Can a ring of three or more steps hold a straight back?
6. **Loops that are their own image through their middle point.** Take m steps v1 to vm and then the same
   steps each reversed, −v1 to −vm. Which of these can close as tape? Put one twist on a step and one on
   the step half-way round: when is the loop with its twists its own mirror image?
7. **Thirds of a turn about a corner line.** Turn a step v a third of a turn about one of the four
   corner-to-corner lines to get w, again the same way to get x; a third time gives v back. For every v
   and every line: which kinds of way on are these three, and where has the path gone after them?
8. **Mirrors and colors.** What does a mirror through a plane of points (x to −x) do to the black and
   white of points, to the color of steps, to the hand of a tight turn and to a twist? And a mirror
   through a plane half-way between two such planes (x to 1 − x)? Do three steps that close a triangle
   hold one of each step color? Does anything in a loop's shape tell which of the three colors is which?

### B. The bookkeeping

9. **Contradictions.** Do any two rules contradict each other? Quote both. Does any rule use a word in two
   senses ("cancel", "curl", "coil", "loop", "hand", "color")? Say where.
10. **Charge.** With C1 to C3 and your answer to question 1: which of these can close, and with what
    charge: a lone quark; two quarks; three quarks; a quark with an antiquark; four quarks; two quarks
    with two antiquarks; four quarks with an antiquark? Set the list beside what is measured. Is "a free
    particle carries a whole charge" a separate rule here, or does it follow? What is still put in by hand?
11. **One mirror.** By M2 the only mirror turns a particle into its antiparticle. Name every *measurement*
    you can find that this must face, with the numbers, and say whether it stops the rule: what is
    measured about mirror images, about particles against antiparticles, and about the two together.
    Which neutral particles would be their own antiparticle by the rules, and which are measured to be?
12. **A curl.** W2 holds two statements. Is there one definition, in the objects of Part 1, that gives one
    curl for an electron, three for a proton and two for a pion? Give every candidate you can find and
    what each leaves undefined. Do not choose for her.
13. **Weight.** Suppose every curl and every coil is one whole turn of tight coil, and take your answer
    to question 3. Which numbers of coils are then allowed for a charged pion, a neutral pion, a proton
    and a neutron? With W1 and W3, what weights do the allowed numbers nearest the measured weight give,
    and how far off are they? List every number that was put in. Does any weight come out that was not?
14. **Spin 1 against spin 0.** Take the measured weights of the rho and the pion, the K\* and the K, the
    D\* and the D, the B\* and the B, and the delta and the proton. What do the five differences come to,
    in MeV and in coils of 6.9315 MeV? Which published formula gives them from the fewest inputs? Can P5
    as written tell a rho from a neutral pion, given your answer to question 6?
15. **Color and spin.** Does G4 give what a color must give for S3 to follow: three values, one of each
    in a three-quark particle, a colorless pair for a quark with an antiquark, and a whole that turns into
    its opposite when two quarks are swapped? Which of these does the geometry give and which is missing?
16. **Nearest published models.** For each of these, name the nearest published model or theorem, say
    what it got right, and say what limits it: a strip carried along a closed path and the turn it comes
    back with; charge as thirds of a twist on a ribbon; an antiparticle as a mirror image; a particle as a
    path on a lattice whose weight is what it holds; versions (W8). Say which you opened.
17. **What to do next.** What is the single cheapest exact calculation that could show this picture of a
    particle wrong? What is the shortest path to one number the rules give that was not put in, and what
    would have to be decided first? Only here: if one small change to a rule would remove a failure you
    found, name the change and the test that would check it.
18. **This message.** What in it was unclear, or seemed to steer you toward an answer?

## What to hand back

1. Your answers to questions 1 to 8, with the code you ran or the proof, and every count as a number.
2. A table, one row for each rule of Part 2: its tag; then one of *holds so far*, *fails* (give the
   measurement and the arithmetic), *undefined* (say what is missing), or *convention*.
3. Your answers to questions 9 to 16.
4. The three most important things the owner should know, in plain words a software engineer can act on.
5. Questions 17 and 18.
