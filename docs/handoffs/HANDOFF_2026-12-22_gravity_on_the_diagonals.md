# Handoff, 22 December 2026: gravity on the diagonals

Carries one chat session (22 December 2026) into the working copy, `PhaseChangingReality`. Status words as in
`HYPOTHESIS.md`: **hers**, **exact**, **ours**, **open**. Nothing below is registered. Every run was a look, made
in chat, with no prediction written first. The scripts are in `gravity_looks_2026-12-22.zip`; put them under
`sandbox/` and re-run before relying on any number.

## 1. Her decisions of the day (hers; her words in quotes)

1. **The move.** Take one cube out of the center of a 3x3x3 block whose nodes alternate two colors. Twist and shift
   the top "so that black meets black and white meets white": 4 dark matter and 4 dark antimatter loops. Collapse
   the square the same way: 1 more of each. When they meet, 2 dark photons are released.
2. **Only diagonals are real.** "Only the diagonals count for anything, links connecting black and white help
   visualize but math should be done using diagonals. Link may indicate travel or force directions."
3. **Where it happens.** "In every part of space near mass", fully or partly, "in same identical version". It is a
   wave "because many different arrangements of cubes collapsing would not leave a macro dimensional difference".
4. **Nothing bends.** "The links don't bend, they join at a different angle from how they join in flat lattice
   space." This part uses face diagonals and dark matter only.
5. **The three ways a removal can close blend** (one blended state). Link lengths are flexible and can relax.
6. **The variation from place to place is what counts.**
7. **The cost.** Matter "pays by existing and doesn't lose anything". The collapse follows energy, not the number
   of loops.
8. **Source and carrier.** "Mass provides the energy of collapse and collapse releases dark photons." "Mass does
   keep making dark matter but it keeps canceling to release the dark photons immediately."
9. **Spreading.** Diagonal to diagonal with nothing lost. The share of collapse at a distance follows the arrow's
   length (the wave's height, 1/d), not the count of dark photons (1/d²). Agreed.
10. **Near and far.** The cube move happens at the mass and is the source. Further out the effect is fewer new
    lines of space starting. Agreed.
11. **Dark photon.** Massless and as fast as light: a hop takes time in proportion to the diagonal's length. It
    goes straight ahead along a face diagonal while its hand turns 90° a step, 4 steps to a full turn; light on a
    body diagonal turns 120° a step, 3 steps. That sets the shortest wavelength (4√2 ≈ 5.66 and 3√3 ≈ 5.20 edge
    lengths). The actual wavelength comes from the source and the journey. The heavy, slower dark photon of
    21 December is set aside.
12. **The beginning is special.** She does not hold that dark light spills into ordinary light. The form of the
    first release is open: "the amount of energy that is released while space didn't start as big as it is changes
    form a lot of times".
13. **Movers.** Use the published body-diagonal rule in the toy: "better to handle 3 things than layer 3 diff
    rules". Dark matter moves only on face diagonals and has mass.
14. **Process.** Settle the picture, then register. Paper 1 (λ > 1) stays as it is.

## 2. What the looks showed (ours; exact arithmetic or small numerical runs)

| Script | Question | Result |
|---|---|---|
| `glue.py` | Close the hole left by one cube, colors matched | A quarter turn is forced. Top to bottom alone: 4 nodes, 8 links, 5 loops. All three face pairs by the same screw: 2 nodes, 4 links, 9 cube corners (810°) round each. This is the published hypercubical (quaternion) manifold. Every closed color-matched gluing totals 1800° of excess. |
| `diag.py` | The same with diagonals only | Each color's web has 4 loops after twist and meet, 5 after the fold. Round every face diagonal the angle stays 360°. Removing a tetrahedron instead: best case +70.5°, +70.5°, −797.9°. No triangle of diagonals contains a body diagonal. |
| `lean.py` | Three closings; can the web hold Einstein's space | With the removed piece counted, each closing gives +1, +1, −2 along the cube directions; an equal mix is exactly zero. A one-color face-diagonal web given Einstein's weak-field lengths returns his +2, −1, −1 pattern to 0.2 %. |
| `sq.py` | Is a brace needed; what does one removed square do | No brace: octahedra kept flat inside. Four directions, one slanted, all to 0.2 %. One removed square with rigid regular pieces: 10 links one way, 10 the other, net −19° of about 920°. Superseded by the next row. |
| `relax.py` | Let lengths relax | One removed square re-knits exactly flat (1,027 pieces, none flipped). So a single removal leaves no bend; only variation from place to place does. |
| `rule.py` | Which variation gives Einstein | Rings short by a fixed amount (tangential −2M/r): exactly flat. Rings whose growth per step is short by M/r (tangential −2M ln r / r): Einstein. Radial lengths longer by M/r: Einstein. All lengths longer by M/r: Einstein. All lengths shorter by M/r: Einstein reversed. The three that work are one geometry in three labelings. |
| `spread.py` | Lossless hopping from one spot on the face web | Steady level ∝ 1/d and net flow ∝ 1/d², the same in every direction to about 1 %. With 0.4 % lost a hop (a made-up figure) the reach is about 9 links. Random hopping is too slow to be the carrier; kept only for the shape, which a static wave shares. |
| `hop.py` | A mover that always steps at light speed and turns back at a rate set by its mass (Feynman's checkerboard, one direction) | At rest it stays. Pushed, it coasts at 0.24, 0.70, 0.94 of light speed, matching the formula. Under a clock slope of 2 × 10⁻⁵ a link, masses 0.1, 0.2, 0.4 fall at 0.993, 0.986, 0.946 of Einstein's rate. |
| `face4c.py` | A lossless, local, same-everywhere rule on the 12 face diagonals | 2 numbers a point: none (153 starts; agrees with the published proof). 3: none (15 starts). 4: found. 4 with the same speed in every direction: none in about 38 starts, which is not a proof. Check: body diagonals with 2 numbers found at once, speed 1 every way. |
| `corks.py` | Zigzag or straight | A zigzag would give dark light 71 % forward progress against light's 33 %. Her decision (straight, the hand turns) removes this. The steps of both webs spread evenly over all directions (exact). |

Sizes, from Einstein's weak field (general knowledge, to verify): GM/c²r is 7.0 × 10⁻¹⁰ at Earth's surface and
2.1 × 10⁻⁶ at the Sun's. Earth's radius is about 1.5 mm longer than its surface implies. Total missing angle times
length is 8πG/c² = 1.87 × 10⁻²⁶ m a kilogram: 0.11 m for Earth, 37 km for the Sun.

## 3. The working model to build (ours, from her decisions)

1. **Web.** One color's face diagonals: tetrahedra and octahedra. Gravity is read by Regge's sum, the angle
   missing round each face diagonal. Method in `sq.py` (the octahedron's inner diagonal solved so it is flat).
2. **Source.** Energy of every kind, at each point.
3. **Dark-light wave φ** on the web: a wave at light speed, sourced by energy. Static answer φ ∝ 1/d. φ is the
   arrow's length, not a count.
4. **Response.** Where φ is higher fewer new lines of space start: a ring's growth for each step outward is short
   by the share φ. Equivalent labelings in section 2.
5. **Movers.** Body diagonals: the published two-number rule (Bialynicki-Birula; D'Ariano and Perinotti), mass as
   the coupling to the mirror image. Face diagonals: at least four numbers a point.
6. **Clock.** Tick rate from the same φ. Not built.

## 4. Tests to register (proposed; her prediction before each run, one size held out)

| | Test | Fails if |
|---|---|---|
| G1 | Lengths from the rule: point source, solve φ, apply the response, relax, read the angles | The pattern is not +2, −1, −1 falling as 1/d³, or it depends on the lattice's direction |
| G2 | Speed: change the source and time the change | It does not travel at light speed in every direction |
| G3 | Kind of carrier: the stretch-one-way, squeeze-the-other pattern on a square | An arrow part travels with it |
| G4 | A face-diagonal rule with one speed in every direction (4, then 6 and 12 numbers) | None exists |
| G5 | Clock: the same φ slows clocks as 1/d (joins T111) and by the same share as it stretches space | The two shares differ |
| G6 | Every kind of energy sources the same φ for each unit of energy (joins T100's one α) | The share depends on the make-up |
| G7 | Falling in three directions: a body-diagonal mover in φ's clock | The rate depends on the mover's mass |
| G8 | A shaken knot's dark light against Einstein's ratio of pull to radiation | It sheds far more |

Also owed: paper 1's squares rewritten on diagonals (each square is one black and one white diagonal crossing).

## 5. Where this conflicts with the working copy

- `HYPOTHESIS.md` step 8 and `graphity.lengths`: gravity carried on the edges, a length on every link set by its
  curl. T84, T100 and T111 are built on edges. Today only diagonals count.
- `HYPOTHESIS.md` step 5: the dark photon is still heavy there. The programme page and the story were changed on
  22 December.
- `STATE.md`, not lining up, item 7 (the speed of gravity): now has a candidate.
- The sheet plan's sentence that cancelling pairs become dark light and then ordinary light: not hers (decision 12).
- Withdrawn in the session, ours: "squares facing the mass are rarer" (rigid pieces only); a background collapse
  that energy holds open; dark photons that undo collapse; dark matter stepping in pairs on body diagonals; a
  zigzag path.

## 6. Against accepted physics

**Matches.** Regge calculus (flat pieces, gravity in the angles). Earth's excess radius. A steady field as pairs
that appear and cancel. The published lattice rules for movers, which exist on body diagonals and not on cube edges.

**Must be met** (general knowledge, to verify): different materials fall alike to about 1 part in 10¹⁵; gravity's
waves and light arrive together to about 1 part in 10¹⁵ (GW170817); orbiting neutron stars lose energy at Einstein's
rate; the early universe allows extra radiation of only a few percent of light's, which caps the dark light a burp
may release; gravity's carrier must be the stretch-and-squeeze kind (spin 2).

**Departures to defend.** Lattice directions must wash out in the blend. A massless carrier on the face web with one
speed in every direction is not yet found.

**People.** Hagen Kleinert (the "world crystal") died in March 2025; no note can go to him.

## 7. Open, hers

- The four numbers a dark-matter mover carries. Proposed, not answered: curl or anti-curl, times the twist's hand.
- What one "turn back" is for a loop.
- Why a hop's time follows the diagonal's length.
- What happens to a pair pulled apart before it cancels, as at a black hole's edge.
- The form of the first release (left open by her choice).

## Sources

- I. Bialynicki-Birula, "Dirac and Weyl equations on a lattice as quantum cellular automata", arXiv:hep-th/9304070.
- G. M. D'Ariano and P. Perinotti, "Derivation of the Dirac equation from principles of information processing",
  arXiv:1306.1934; A. Bisio, D'Ariano, Perinotti and A. Tosini, arXiv:1601.04832. The 12-neighbour lattice is
  called rhombohedral there; reading it as the face-diagonal web is ours (the 12 face diagonals satisfy its
  relations exactly).
- The hypercubical manifold: arXiv:2506.19402; arXiv:2409.19303.
- Archive: `docs/papers/curled_torus/paper.tex`, `docs/papers/gravity/paper.tex`.

Scripts need Python 3 with numpy and scipy; `face4c.py` also needs jax.
