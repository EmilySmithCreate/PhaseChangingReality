# The outside review of 23 December 2026: what was checked of it, what held, what it got wrong, what was done

Rule 12 of `CLAUDE.md`: a red-team pass is recorded with what it found and what it got wrong. The review as
received is `REVIEW_REPORT_2026-12-23.md` in this folder; the handoff it was given is
`REVIEW_HANDOFF_2026-12-23.md`. This page is the one home of the check; other pages link here.

Who checked: the working session and three fresh sessions it briefed (one for the D4 table, one for the
line-by-line error list, one for the wave). They are the same model as the working session, so they are a
second read and not a second kind of reader. Each claim below says how it was checked: **run** (a calculation
made here, expectations written first, output under `sandbox/out/`), **read** (the lines opened and quoted), or
**not checked**.

## 1. The answer first

The review is right on almost every point that could be checked, and its main charge holds: several looks put
in by hand the very thing they were then credited with showing, and the cube move itself had never been
built and read. Its recommended calculation was run the same day and gives a plain, uncomfortable result
(section 3). One correction of ours was wrong in a way that had stopped an idea of hers that is not stopped
(the vibration; section 2, line 17).

## 2. What it found, claim by claim

| | The review's claim | How checked | Verdict |
|---|---|---|---|
| 1 | The missing D4 table reproduces once the mass is placed the author's way | run (`sandbox/d4_regge_source_look.py`) | **Held.** All eight numbers within 0.00042 of the preprint's table, the same under three fit windows. The author's public archive was found and read, not run (github.com/raghu91302/ssmtheory, `d4_static_scripts.zip`, `kspace_response.py`). |
| 2 | The author's source leaves 5.95 to 6.20 % of the equation unmatched at wave number 0.2; ours under 2 × 10⁻¹² | run (the same script) | **Held**, with a qualification the review did not make (section 4). |
| 3 | The long-wave result (Newton's strength, γ = 1) survives | run | **Held**, to 1.2 × 10⁻⁹ with the author's source too. |
| 4 | Smaller faults in `d4_regge_static_look.py`: two different denominators for the gauge tolerance; the comparison cube lattice passes with 0.0054 % of one equation unmatched and no rejection rule; thresholds that are only in the code while the output says they were in the docstring | read | **All three true.** The first is harmless in size (4.9 × 10⁻¹⁶ either way). |
| 5 | The wave rule's exact relation; 2√k is the speed of long smooth waves only | run (`sandbox/sharp_change_wave_look.py`) | **Held**, exact to 7 × 10⁻¹⁶. At a wavelength of 8 cube edges the speed is 1.7 to 4.4 % low at k = 0.2, by direction. |
| 6 | With a one-tick rise the arrival is late by 0.498, 0.628, 0.427 tick at about 24 edges | run | **Held at k = 0.25** (to three decimals); the review did not say which setting. At k = 0.2 the figures are 0.596, 0.514, 0.557. Our expectation line, which assumed k = 0.2, failed as written on that part. |
| 7 | k = 0.25 is exactly on the edge of stability; the wrapped box's average grows without limit | run | **Held.** At k = 0.26 a small start grows by 1.49 a tick. The old run was read before the wrap could matter (tick 100; a wrapped copy arrives at tick 106), so its numbers stand. |
| 8 | `light_on_kinks_look.py`, case A, cannot give anything but zero | read | **True.** Case A has the same travel number everywhere, so no bending follows by construction. "Longer links bend no light" was the look's assumption and was written up as its finding. Cases B and C stand as a check that many small kinks add up to the smooth curve. Nothing in the look gets the kinks from the cube move. |
| 9 | `collapse_rings_look.py` still prints light-bending figures from the reading the record calls unsound; "the measured Earth, +1.5 mm" is not a measurement | read | **True**, both. 1.5 mm is GM/3c² for an evenly dense ball. |
| 10 | The colors match under two mirror flips as well as the quarter turns | run (`sandbox/one_cube_closure_look.py`; the chat's own `glue.txt` shows it too) | **True.** 24 of the 106 fitting closures are one-sided. |
| 11 | "The same in every direction to 0.15 %" came from four chosen pairs | run | **True.** (5,5,4) against (8,1,1) differ by 0.281 %; over all 201 equal-distance groups in the fit range nine exceed 0.15 % and the worst is 0.53 %. |
| 12 | `spread.py` prints 1/16π where its own normalization gives 1/4π | read | **True**; the notebook had already said so. New: its "9.1 links" are cube edges, about 6.5 link lengths. |
| 13 | `carrier_kind_look.py` has stretch and squeeze named the wrong way round in its description | run | **True**; ranks and conclusions unaffected. |
| 14 | With removal ∝ 1/r, "no pull" is too strong; "no inverse-square pull for any setting" is the defensible line | run (sympy) | **True.** The pull is −CK/r³ − 2K²/r⁵: zero only for K = 0, never inverse-square. |
| 15 | Mass is not "the chance of turning round"; the chance in one step is sin²θ | read | **True.** A share m/d off the angle is 2m/d off the chance. |
| 16 | "A rule that allows a move allows its reverse" was asserted; "two loops" disagrees with the recorded 4 + 4 | read | **True.** |
| 17 | The vibration was stopped too early | read, and the record's own example | **True, and it matters.** We wrote that a jiggle at 11.2 km/s would smear every atom's line by v/c and that a measurement stops it. A fast, bounded vibration does not smear a line by v/c; it shifts it by v²/2c² (the iron atoms of the record's own Pound and Rebka example move at 360 m/s and the line stays sharp). At 11.2 km/s that shift is the Earth's own 7 × 10⁻¹⁰. General knowledge, to verify. Her "can it just be vibrating a little bit?" is **open, not stopped**. |
| 18 | The acceptance threshold of the rule search is written as 10⁻¹⁰ and coded as 10⁻⁹ | read | **True** (the written one is on line 32, not 16). No run falls between the two. |
| 19 | "Every number came out again" is contradicted by the record's own counts | read | **True.** |
| 20 | Two counting slips in the Regge reading note | read | **True**, both (4 + 1 + 4 + 10 is 19, not 15; a dropped 10/V). |
| 21 | `net_removal_look.py`: +2m/r³ is not "the sphere's surface"; the curvature number was called "removal" with no derivation | run (sympy), read | **True**, both. It is the curvature of the surrounding space in the plane touching the sphere; the sphere's own is 1/r². And Regge's length-weighted sum over a region is half of R added up, 8π × the mass, which is the handoff's own figure, not the 16π the record gave for it. |
| 22 | The glossary's published meaning of "charge" is wrong | read | **True.** |
| 23 | The steady-release look never scores its promised 0.2-tick test, and does not test its stated wander formula | read | **True.** The printed midpoints do sit within 0.07 and 0.11 tick. The wander formula misses by 20 to 53 % and E4 scored only two weaker inequalities. |
| 24 | `moving_beat_look.py`, E2, could not have failed | read | **True.** 11.186 km/s is √(2GM/R) from the same GM and R. |
| 25 | "The handoff's decision 10 had m/d" | read | **True, a misattribution of ours**, in six places. Decision 10 has no number. |
| 26 | "Kinks of twice that seems to align and make seses" was promoted to an accepted numerical rule | read | **True.** Her words say the doubled case fits; the 2m/d rule is ours. |
| 27 | The Kulkarni note puts three sentences in quotation marks as "her three statements"; none is her wording | read | **True.** "Alone", "one hop, one tick" and "γ = 1" are ours. |
| 28 | The fourth-power count was over-read | run | **True.** The unevenness is a short-wave correction (long waves on the face web have one speed), and links between ticks are one remedy among others. |
| 29 | Penrose 1965 and Poisson and Israel 1990 do not say what the notebook has them say; "the published books already give her what she needs" is unsupported | read; the papers not opened | **True as to our wording.** Both were unread pointers and stay owed. |
| 30 | "True of any wave rule"; "a steady source loses nothing" (not computed); the flow across a sphere "is the force"; the one-dial rule copied onto six | read; two small runs | **True**, all four. A small mass term in the same rule ends the standing 1/d. An energy tally added to the k = 0.25 rule does stay flat once the switch-on ends, so the sentence holds for the one-number rule and was not computed by the look. |
| 31 | Lines of the record that pull apart or are stale | read | Seven pairs checked: four conflict as written, one is stale, two are not conflicts in meaning (section 4). |

## 3. The calculation the review asked for: one cube removed, the hole closed with colors matched

`sandbox/one_cube_closure_look.py`; expectations in its docstring before the first run; the numbers are in
`sandbox/LOG.md`, 23 December. Nothing was supplied: no 1/d, no clock rule, no bending figure, no source.

Exact (every length kept):
- A straight shift does not fit: the two faces' diagonals disagree. **Her rule "black meets black and white
  meets white" is exactly the condition for the pieces to fit.**
- 960 color-matched ways of pairing the six faces; 106 fit (the chat's count, by a separate test); 82 of them
  two-sided. Every one leaves 2 merged points and 1,800° of **extra** angle in all, on the black-to-white
  links only. With the same screw on all three pairs it is 450° extra on each of four link classes.
- Round every face diagonal the angle stays 360°: on a web of diagonals only, the move shows nothing round any
  link. What changes is at the two merged points, each with three and a half spheres' worth of surroundings.
- The outer surface is unchanged in every angle: from outside, nothing has happened.
- In Regge's bookkeeping a mass leaves **missing** angle (general knowledge, to verify; the reading note of
  23 December). Extra angle is the opposite sign. Kind of objection: a theory's structure plus arithmetic,
  not a measurement; it cannot stop the picture, and it says what the lengths' rule has to do.

With lengths free (ours; two stand-in rules, since her picture does not yet give one):
- "As flat as it can be made" has no sound answer: the search crushes pieces to no thickness and stretches
  lengths fourfold. No flat inside was reached in 21 starts. Our guess of the sign failed as written.
- With each length also preferring its old value, while every piece keeps a real shape the balance stays
  extra angle, and the sign of what the outside reads changes with the size of the block (positive at one
  cube of margin, negative at two). By the review's own test that reading is the box's, not the move's.

So: the move as drawn fits, and by itself, with lengths kept, it leaves the opposite of a mass's mark and no
mark at all outside. What it leaves once lengths relax depends on a rule the picture does not have yet.

## 4. What the review got wrong or left loose

- **"A phase on the source" is not the whole difference.** Two changes are needed together: fixed shares of
  the mass for each link type whatever the wavelength (not cell centers), and the phase. Either alone misses
  the table by 0.07 to 0.08.
- **The 6 % never reaches the table.** It sits in the imaginary part, which the author's script does not read.
  What reaches the table is the real part's mismatch (0.15 to 0.2 % at wave number 0.2, growing as k²), the
  same order as the table's off-axis entries; throwing the unmatched part away in two other ways moves the six
  off-axis numbers by up to 0.0185 (ours, exploratory). The two numbers along a cube edge do not move.
- **Along a cube edge at k = 0.25 every wavelength travels at exactly 1.** The "0.628 tick late" there is not
  a delay: the level stays zero until tick 26 and then swings to several times its final value and keeps
  swinging. The first change arrives at a tick set by the wiring (19, 26, 23), not by 2√k.
- **Two of its seven "conflicting pairs" are not conflicts in meaning.** "Moves along a single edge" is the
  edge of a one-sided strip in her words of November, not a cube edge (the state page had dropped that).
  "Cancel into two photons" and "2 dark photons are released" speak of different pairs.
- **The cube move was not wholly unbuilt.** The chat's `glue.py` had the 810° and the 1,800° of excess. What
  the record had never said is that excess is the sign opposite to a mass, which is the review's point.
- **"About 99 %" of the proton's mass** is the common figure and was marked "to verify"; the review's 9 %
  figure for the quark-mass share is one scheme's. Left as "to verify" with both.
- A line number (16 for 32).

## 5. What could not be checked here

The reviewer's own code and definitions (its numbers agree with ours to three digits). The author's scripts
were read and not executed, so "the author's source" is our reading of them applied to our lattice. The
papers the review cites for measurements (its links were lost in the paste) were not opened; every physics
statement taken from it into the record is marked "general knowledge, to verify". The chats of 21 and
22 December, which neither the reviewer nor this session has.

## 6. What was changed in the record

- `HYPOTHESIS.md`, the section of 22 December: the "exact" note on the move (mirror flips; the solid cube
  against the space round the hole; the extra angle); the "kinks of twice the size" line (her words a
  preference, the number ours; decision 10 has no number); "longer links bend no light" marked as an
  assumption; "net removal ... 16π" reworded; three stale lines brought up to date. No decision of hers was
  added, removed or reworded.
- `GLOSSARY.md`: the move's row; the published meaning of charge.
- `WITHDRAWN.md`, section 5: two stale sentences.
- `STATE.md`: a section for the review above the day's section; nine lines corrected in place, each marked.
- `sandbox/NOTEBOOK.md`: an entry for the review with every correction; ten markers at the lines corrected.
- `sandbox/LOG.md`: a line for each new look, one for the overnight search, one of corrections to earlier
  looks (their scripts and outputs are left as they ran).
- Both reading notes of 23 December: a corrections section at the end, a pointer at the head.

## 7. Left for her, not raised unless she asks

- The wording of the 22 December decisions that is not in her quotation marks (already tabled, question 6 of
  the notebook's list): the review could not audit it and neither can we.
- Four pairs of lines that are hers to settle: "The links don't bend" beside "bending the diagonal that it is
  riding"; "It goes straight ahead along a face diagonal" beside "moves around the faces of the 1x1x4 space
  section"; the release as "the hot lump: light" beside "starts as dark matter and dark antimatter" (open since
  11 November); and whether the one-cube move's lengths stay or relax, and by what rule.
- The faults the review found in its own handoff (its section 6) are accepted for the next one: say that the
  22 December material is a summary, list three scripts as needing jax, separate our words from hers inside
  block quotes, ask for "a closer model?" and not "the nearest", and put the cube closure first.
