# The blind outside review of 24 December 2026: what was checked of it, what held, what it got wrong, what was done

Rule 12 of `CLAUDE.md`: a red-team pass is recorded with what it found and what it got wrong. The review as
received is `REVIEW_REPORT_2026-12-24.md` in this folder (saved there by the owner; a fresh session of
another model family, given `REVIEW_HANDOFF_2026-12-24.md` and never our conclusions). This page is the one
home of the check; other pages link here.

Who checked: the working session alone, the same day. Each claim says how it was checked: **run** (a
calculation made here with our own code, expectations written first, output under `sandbox/out/`), **by
hand** (algebra, shown), **read** (the lines opened), or **not checked** (taken as the reviewer's statement).

## 1. The answer first

The review is right on every point we could check, and we found one point where it reads the record
wrongly (1.8, the two lengths of a turn). Four of its own calculations were rerun here and all four came
back to the places it prints (`sandbox/review_checks_look.py`, four of four held). It found a real defect
in `src/` that 1,537 passing tests did not see (a field of whole numbers gave a flat box diagonal of 2, not
2.449); fixed, with two tests that fail on the old code. Its best news is real too: the squeeze weight of
0.5766 is the root of an equation, not only a fitted number. Its most serious finding about the math we had
already met in its shorter form (the reviewer's follow-up): the middle-of-the-link reading shows a false
tidal signal under a pure relabeling.

What matters most for the owner: three statements of ours had been written under her name or as wider than
they are, and are now marked (1.7, 1.8, 1.9); and two things we had used to dismiss ideas were too strong
(1.4 "one number on a link can only swell"; 1.5 the speed limit "on any lane").

## 2. Its section 1, claim by claim

| | The review's claim | How checked | Verdict | What was done |
|---|---|---|---|---|
| 1.1 | The middle-of-the-link reading gives a false tidal entry (k²/4)(cos(k/2) − 1) for a wave along x with h_xy = 1, h_0y = −1, a pure relabeling | run (V1) | **Held**, to all eight places at wavelengths 8, 16, 32, 64; our reading returns h_xy = C and h_0y = −(1 + C)/2 as it says | The brief's "Limits" paragraph now cites the reviewer's own example beside ours (T1). The reading was already marked provisional |
| 1.2 | The corrected source shares are still not on one scale: clock K(E + p)/4, a length K((E − p)/4 + T_nn/2), one-way K·T_0i | run (V2), 1,000 random sources to rounding | **Held.** Our corrected sentence made the clock's source twice a length's for matter with no pushes, against the brief's own item 1 | The brief's sentence replaced; `HYPOTHESIS.md` notes it. Carroll, chapter 6, is the reviewer's source: not opened by us, to verify |
| 1.3 | A source that conserves does not by itself keep the side (Lorenz) condition; "cancels exactly when" suggests an equivalence the looks do not show | by hand (the divergence of the wave rule gives a free wave rule for the condition's miss) | **Held** | The brief's rule and its item 6 reworded; a note in the header of `field_and_wave_math_look.py` |
| 1.4 | "One number on a link can only swell" is wrong: six links with a number each hold plus (0, 0, ¼, ¼, −¼, −¼) and cross (½, −½, 0, 0, 0, 0) | read (the brief's own item 5 has these numbers, from W1) | **Held.** The record contradicted itself | Reworded: one number *shared by all the links at a point* can only swell |
| 1.5 | "A lossless rule's long waves travel at most at the step over root 3, on any lane" is too wide; a shift along x is lossless and travels at the full step; two upper limits do not stop two lanes sharing a speed; a six-number counter rule on box steps matches 0.8165 by a chosen turn | by hand (the shift); the counter rule **not checked** (its construction is not in the report) | **Held** for the wording. `HYPOTHESIS.md` and `STATE.md` did carry "one-speed" and the zero-wave-number condition; `WITHDRAWN.md` did not | Notes in `WITHDRAWN.md` (section 5) and `STATE.md` |
| 1.6 | The squeeze weight is the positive root of (3√2 + 4t)²(5 + 2t) = 32(9/2 + 3t), t = w²: 0.5766172371439903; fast speed 0.99857, slow 0.49928 | run (V3): the root; a = 2b there; the repository's `build()` on 200 directions not used before | **Held.** Spread of the fast speed 2.7 × 10⁻⁷ at the root against 2.4 × 10⁻⁴ at 0.001 either side; fast 0.9985664, slow 0.4992831. The derivation itself (why a = 2b gives one speed) is the reviewer's and was not rederived | The brief's line on the candidate. Still open, as the review says: why those steps, why that weight, the slower waves, and the speed against light's |
| 1.7 | "I agree w 10 number math" supports the broad proposal, not each later correction, the middle-of-the-link reading, or reopening a withdrawn line; D9 attributes the revised form to her | read | **Held.** The corrections were told to her in chat as they were made (the reviewer could not see that), but telling is not her agreeing | D9 and the `HYPOTHESIS.md` bullet now say what she agreed to and when, and that the later corrections are ours |
| 1.8 a | The headline "What feeds the standing field is the matter's vibration" drops her "i think" and her condition | read | **Held** | Headline reworded |
| 1.8 b | Light's lane is her decision; the three-step winding round a body diagonal was built by us and no rule makes light follow it | read | **Held** | Labeled in `HYPOTHESIS.md` |
| 1.8 c | `STATE.md` compares the axial advance of light's turn (6.93) with the traveled length of dark light's (5.66) | by hand | **Not held.** Dark light goes straight, so its traveled length and its advance are the same 4√2; both figures are advances along the axis for one full turn. The convention was unstated, which is fair | Convention stated in `STATE.md` |
| 1.9 | The wrong reading of her "both" survives in the brief's question 9 and the look's header | read | **Held** | Both marked; the brief's D5 too |
| 1.10 | In Schwarzschild's labeling a link at angle α to the radius is longer by u·cos²α, not "only the links that point at the mass"; the three labeling-free facts each need fine print; the clock half and space half of light's bending is a way of telling it | by hand (h_ij = 2u r̂_i r̂_j) | **Held** | The brief's convention paragraph corrected |
| 1.11 | Keeping area does not rule out a lasting change of length; gravitational-wave memory is published | by hand (first claim); the sources **not opened** | **Held** as logic. Our notebook line "leaves no length behind" said too much. Favata, arXiv:1003.3486, is the reviewer's source, to verify | Notebook correction entry. This bears on her "carrying the length outward": the published memory effect is a lasting change left by a passing burst |
| 1.12 | Three faces combining: 16 of 20 for black, 16 for white, 12 for both at once | run (V4) | **Held**; four or five faces work for both (15 of 15, 6 of 6) | Notebook correction entry; LOG |
| 1.13 | `box_lengths` and `cube_edge_lengths` inherit the input's number type; whole-number zeros give a box diagonal of 2 | run (two new tests, failing before the fix) | **Held.** A real defect in `src/` | Fixed in `src/graphity/diagonals.py` and `box_diagonals.py`; `tests/test_diagonals.py` and `tests/test_box_diagonals.py` each gained a test |
| 1.14 | The mover's "top speed" (0.973 of light's at a back-turn of 0.4) is the square root of a coefficient near rest, where a wave hardly travels; a top speed needs the whole relation | by hand | **Held** | The brief's two places marked. The whole relation at 0.4 is not examined: owed |
| 1.15 | "B4c is 2 times (light's measured turn over the rays' turn)" is not what the output shows: 2.003, 2.009, 1.955 against 2.026, 2.032, 2.042 | read (`sandbox/out/network_bending_look_2026-12-23_run3.txt`) | **Held** | The brief's sentence corrected |
| 1.16 | `rulers_and_links_look.py` counts the points at r links out and calls it the way round; those points are one color and no link joins them | read | **Held** | A note in the look's header |
| 1.17 | The release's standing level is 9q/(πr) by derivation; point source supported, source shape and exact evenness not; signed amounts kept is not energy kept | **not checked** (the elimination was not redone; 9/π = 2.8648 is our measured figure) | Taken as the reviewer's | Recorded here and in `STATE.md` as the reviewer's derivation |
| 1.18 | The failed box-delay guess has a plain geometric cause (the box route cannot swing as wide, and feels x-stretch twice as much) | **not checked** | Plausible; taken as the reviewer's | Recorded here |
| 1.19 | Nine further conflicts (table in the report) | read, the three in `HYPOTHESIS.md`; the six notebook lines **not rechecked one by one**; the line it cites as `STATE.md:376` (a rough change passing about 83 %) could not be found by us at that line | The three in `HYPOTHESIS.md` **held** | "The rule those lengths follow" now tells the large-scale math from the missing step-by-step rule; "takes no energy away" beside "is gravity's wave" is noted as needing a word from her (not yet asked); whose clock counts a tick is the subject of her ideas of the same evening. Notebook lines: one correction entry pointing here |

## 3. Its section 2 and after

- *2.1, the table of every look.* Taken as stated; nothing in it contradicts the outputs we have. Its
  recurring point is fair: several looks' "held" lines follow from how the look was set up.
- *2.2, the box geometry.* Sound for decimal input, as it says; the whole-number defect is 1.13. Its two
  remaining modeling notes (a distorted box is given one length for all four diagonals; the networkx test
  shares the geometry functions) are right; they are recorded on this page only.
- *2.3, the three references.* Agrees with what we read. It adds that "shaken" is still too broad for
  what sends a wave: the exact condition is a changing mass moment across the line of sight, and a round
  body pulsing in and out sends nothing. Marked in the brief. The story version's sentence, taken by the
  owner the same evening ("When masses are shaken, or swing round each other ..."), is plain speech and
  hers; the exact statement is in the brief.
- *2.4, her questions.* Three are **owed in the record** (rule 21): the line-by-line breakdown of the
  comment she asked for (given in chat, not written down); the updated wording for that comment (a local
  draft, hers to post); and a prior-work search for "dark light carries length" as a mechanism (our answer
  covered the phrase and ordinary strain only). Listed in `STATE.md`.
- *2.5, prior work.* Five sources named by the reviewer. *(Corrected the same evening: we first wrote "none opened by us yet". Hamber's weak-field section was read on 23 December, `docs/reading/notes/regge_light_paths_2026-12-23.md`; the other four are unopened.)* Hamber on lattice lengths
  in weak gravity (arXiv:0901.0964), the quantum-walk papers (arXiv:2110.00716, 1306.1934, 1708.00826),
  Carroll's chapter 6. Hamber is the one that bears on the shared-link problem. Owed: the other four, and Hamber's section reread for that problem.
- *2.6, rules 2, 13, 17, 19.* Accepted. Rule 2 in particular: no published number from the delay-network
  paper was matched before the looks on that code were read.
- *2.7, the earlier audits.* It agrees in the main with all 52 findings and disagrees with one statement inside three of them: the
  second audit's "B4c is twice the ray ratio" and its limiting speed near rest (both taken up above, 1.15
  and 1.14), and the day's audit's "four of the ten" (already corrected).
- *Section 3.* Nothing to add; the claim about where a proton's mass comes from is marked in the brief.
- *Section 5, what to run next.* Its items 1, 3 and part of 4 are now rerun here (V1, V4, V3); item 2 is
  the new tests. Items 5 to 7 are owed.
- *Section 6, the handoff.* All four points are fair. The fourth is a fact about our own words: the
  handoff said every rerun writes a new numbered output, and `network_squeeze_look.py run5` refuses instead.

## 4. What the review got wrong, or could not know

1. *The two lengths of a turn (1.8 c).* Not a mixed comparison: a straight path's traveled length is its
   advance.
2. *What was shown to the owner (1.7, its section 3).* The corrections were given to her in chat the same
   day. The review's conclusion still stands: that is not agreement.
3. *A line reference we could not match* (`STATE.md:376`, the 83 %): the working copy moved under the
   reviewer; not a fault of the review.

## 5. Owed after this

A check of the mover's whole speed relation at a back-turn of 0.4 (1.14); the reviewer's counter rule on
the box steps, rebuilt (1.5); the release derivation redone (1.17); the three answers of 2.4 in the record;
four of the five sources of 2.5 opened; the review's items 5 to 7. The next version of the web's reading has a test
with a known answer of zero (V1).
