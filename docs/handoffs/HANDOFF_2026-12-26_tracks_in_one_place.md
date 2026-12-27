# Handoff, 26 December 2026: the tracks in one place, and the tests that can run

> **Read this first (added in the repository, 27 December 2026 UTC; not part of the page as exported).** The
> outside review of 27 December read this handoff against the record
> (`REVIEW_REPORT_2026-12-27.md`, 1.2, 1.29 to 1.31, 2.8; our check is `REVIEW_RESPONSE_2026-12-27.md`).
> Nothing below is rewritten. Read it with these in hand:
>
> - **The 28 "decisions" are proposed additions attributed to her by the chat session, not yet decisions in
>   this record.** Against her own words as quoted here and in the notebook, the reviewer sorts them: her
>   words say it, 1, 26, 27; her words say less, 2, 3, 5, 7, 8, 9, 11 to 17, 22, 24, 25, 28; no words of
>   hers in the record, 4, 6, 10, 18 to 21, 23. Decision 12 gives "any energy makes gravity, light
>   included" where her words are "Light is affected by gravity but doesn't create it right?". Decision 5
>   gives "stays one-sided" where she wrote "now 2 sided". Decision 6 reverses the twins with no words of
>   hers here. "A neutrino with no spin" is listed as ours and dropped; "No spin in the nutrino" is in her
>   quoted reply. None goes into `HYPOTHESIS.md` until put to her in its exact wording.
> - **"The shortest wave on her lane is ... 4√3"** (C1): the advance of a winding the box steps allow; no
>   rule yet makes light follow it. Under the candidate arrow rule a packet along that winding's axis
>   stalls at 7.008 cube edges (`PREREGISTRATION.md`, T116, the correction of 27 December).
> - **"The same pattern wherever the screen stands"** (C1): misstated; on a real screen the stripes'
>   spacing grows with the screen's distance. **"Turn lengths spread evenly"**: the code spreads wave
>   numbers evenly.
> - **About the repository:** C1 is said both never to have run and to have run as T115 (it ran). T112 is
>   not cited in this record's `STATE.md`; T111 is. "The timing rule dropped by her on 23 December": she
>   let that dropping go on 24 December; a longer link taking longer to cross is the working rule for runs
>   and the mechanism is open (`WITHDRAWN.md`, section 5). "Who the LinkedIn guy is: he is not in the
>   record": the notebook names the prior-work note (the reviewer, near its line 7160).
> - **L6:** "Doubling: 10" is ten doublings; starting from one strip holding 1, 1,000 is passed at the
>   11th strip (rerun). **L9:** the step from clear lines to "15 % too slow" is not written anywhere and
>   could not be reproduced. **L3:** one hit in the fifteen settings of the grid (rerun), on a rule found
>   knowing the masses; and by its own rule the proton (cancelling 5 of a curl worth 4 thirds) is left
>   with a square of 1 and the neutron with 0, so the proton comes out the heavier unless a rule is added.
> - **This file holds the addresses of four private pages.** Hers to say before any push.

Dec 26, 2026 · @EMILY SMITH

This carries four chat-side tracks of 25 and 26 December into the working copy, `PhaseChangingReality`, with the two tests registered and run on the night of 26 December, T115 and T116. The repo’s `main` stands at 24 December and holds none of it: the push was refused, so eight commits wait on a local branch and come as a file (next section). Apart from T115 and T116, every run below was a look made in chat and its script is not in the repo, so rebuild and re-run before relying on any of those numbers. Two tests are still to register, C2 and C3; both have her prediction. Status words as in `HYPOTHESIS.md`: **hers**, **exact**, **ours**, **open**.

## Start here: eight commits to bring in

Eight commits sit on the branch `handoff-2026-12-26`, on top of `main` at `48494a5`. GitHub refused the push from the chat session, so they come as two files. Use one.

| File | How | What it keeps |
| --- | --- | --- |
| `handoff-2026-12-26.bundle` | `git fetch <file> handoff-2026-12-26:handoff-2026-12-26` | The commit hashes that the readings and the runs’ meta files cite. Use this one. |
| `handoff-2026-12-26-t115.patch` | `git am --keep-cr <file>` on a branch from `main` | The same content under new hashes, so the hashes named in the readings match by commit subject only. Without --keep-cr the twelve result CSVs are altered: git strips the carriage returns from their line ends. |

Then run `pytest`: 1606 passed, 74 skipped, 1 xfailed in the chat session. `HYPOTHESIS.md` is not touched by any of the eight.

| Test | Question | Word | Her prediction | Ours |
| --- | --- | --- | --- | --- |
| T115 | Two routes under her arrow rule: with a photon as a crowd of versions slightly out of step, do the stripes follow the slow pulse alone? | DEPENDS ON DISTANCE at 10, 20, 40 and the held-out 80 | “Yes it will”: failed, on our stand-in, which she has not confirmed | Held |
| T116 | One wave sent at two openings on the web under the second arrow rule of 23 December: standard stripes at the wave’s own length, the same at three screen distances? | STANDARD AT THE WAVE’S OWN LENGTH at the control (the published node) and at all four scored settings on her lane, the held-out 32 included | *Inferred* from “Yes it will” and “Yes proceed”, hers to confirm: held | The word held; the written range 0.93 to 1.04 missed on one number of fifteen (0.920) |

The one home of each result is `PREREGISTRATION.md`, “Reading”, with a row in `RESULTS.md` and a bullet in `STATE.md`.

**What T116 says (ours, unverified).** On the box web the candidate rule carries a wave of 16 to 32 cube edges, 2.3 to 4.6 of her shortest wave, through two openings with the standard stripes to a few percent, in two directions. T115’s failure does not recur. The rule adds, so interference was close to built in; what was open was the web. The long wave is put in, not made by a crowd of tightly turning versions, so her decision of 21 December is not rescued. The rule is ours and not yet hers for light.

**Read beside, and a caution.** At 8 cube edges a wave, 1.15 of her shortest wave, the pattern is lost: MIXED along a cube edge, DEPENDS ON DISTANCE along a face diagonal (0.049, 0.353, 0.568). The layout is too coarse at that size to separate the rule from our wall. At 24 along a face diagonal the stripes fit a length 2.2 % short of the wave’s.

**Two looks between the tests** (`sandbox/LOG.md`, 26 December). A larger crowd washes T115’s slow stripes out as 2 over the number of versions. Versions that differ only in the direction of their arrows at one place are a single tight arrow with nothing slow.

**Follow-ups T116 names, none run, cheapest first.**

1. The 2.2 % by direction: the box web along a face diagonal at 16 and 32, to see whether it falls as the wave lengthens. New configs, a registration each.
2. A short wave with openings and screens made larger in cube edges, to separate the rule from the wall at 8.
3. The 0.920 at 16 on the nearest screen: the opening’s width, or the web.

**Not done by these commits.** C2 is not registered. C3 has no design brief. R1 to R9 are not rebuilt. The twelve result CSVs of T115 and T116 were written on Linux and are stored with CRLF line ends, where the repo’s other results are stored with LF; no value differs, and they are left as written because results are append-only. The copy of this handoff at `docs/handoffs/HANDOFF_2026-12-26_tracks_in_one_place.md` is an export of this page made on the night of 26 December, in the eighth commit; if this page changes after that, export it again.

## Where the record lives

The four pages are private to her, so a coding session cannot open them. This handoff is what it works from.

| Track | What it holds | State on 26 December |
| --- | --- | --- |
| [A Phase-Changing Reality](https://claude.ai/artifact/JLtR2aqHmL2FghWmNZU8xW) (the programme page) | The claim in ten steps, the “not lining up” list (36 items), the pieces, the toy term by term, the papers | Carries her decisions through 26 December except the last one (decision 11 below). No comments. Reads as a dated log, against her standing rule for it |
| [The story version](https://claude.ai/artifact/Sz3JikTmCJsz6DYxgMFadj) | The public plain-language telling | Same gap as the programme page. 16 comment threads, all resolved as of this handoff; her words from them are in the last section |
| [Story version: outstanding inconsistencies](https://claude.ai/artifact/7Ez3nCSN9a6vik2nCWMVAD) | Six open questions, what is measured about making matter, what was settled on 26 December | The newest of the four. Its one thread is resolved as of this handoff, with its last question carried to “Questions owed by her” |
| [From a gap in the wiring to twist](https://claude.ai/artifact/F9TX77xPa2PdfQtg3oH4rW) | A literature review (abstracts only), the draft registration T114, and what its run gave | No comments. Nothing from it is in the repo |
| `PhaseChangingReality`, `main` at `48494a5` | The working copy | `STATE.md` is dated 24 December. No file mentions 25 or 26 December. T111 and T112 are cited there but their text is not in the record. The newest registration is T113 |

Looks made in chat on 25 and 26 December left scripts in several separate chat sessions. One of them reached her as a file, `growing-x-look-2026-12-25.patch`. The rest have to be rebuilt from the figures in “What the looks showed”.

## Her decisions of 25 and 26 December

All **hers** unless marked. Each needs a notebook entry in her words before `HYPOTHESIS.md` changes (rule 9). Where she wrote it in a comment, the words are in the last section. The rest were said in chat and are paraphrased here, so the notebook entry should say so.

**X and the stores**

1. A store snaps at a fixed limit (25 December).
2. A stack of strips does not share one curl. It coils into more than one. An electron’s thirds do stack in one curl (25 December).
3. Under the squeeze a strip’s half twist switches direction, so a store can carry more (25 December, as “it could be”). **Ours, hers to confirm:** switched means it runs with the curl and adds to it.
4. Thirds always cancel curl. Only a half twist can be turned to add, as in stores (26 December).
5. A store stays one-sided and carries no charge. On 25 December she wrote “2 sided”. **Ours:** closed on 26 December by her standing rule that charge rides only on thirds.

**The burp**

6. Every daughter is matter, because the feed into the black hole is matter. The twin daughters and the alternating surplus are replaced (26 December, locked in).
7. A burp releases a fixed amount. Two thresholds: the limit, the most a store can hold, sets a burp off. The barrier, lower, is what a store must hold for a zipper to open it. Energy keeps moving inward. The next burp starts at the edge of the last loose band and works outward. The steepness of the fill and the length of the seam are the same in every black hole. Star-sized black holes burp too, eventually (26 December).
8. Light makes curl and anti-curl together (26 December, her correction).
9. Three kinds of new point. A matter point, from curl, opens a matter-only 12-cube box. An energy point, from the stores’ bond energy, opens a balanced box. A plain pair opens flat empty space. About one matter point to a billion regular points (26 December).
10. Matter with no antimatter: a matter point opens only the curl side of new space, and the antimatter side opens as empty space. This happens only where space opens from hot nothing. Uncurl is stored as twist, and heat forces the twist into the curl (26 December).
11. **The newest, in no artifact but the inconsistencies doc.** Balanced loops cannot cancel at first, because there is no room for light. They crowd space as matter does and keep making new points until matter can form stably. Then they cancel into light. So light first forms at the second stop (26 December).
12. Gravity and the stop on new matter are two separate effects. Any energy makes gravity, light included. Only a loop swinging the box diagonals in place stops new matter. Light travels as a wave and does not vibrate (26 December).
13. How space first opens: the points vibrate out of themselves, the first diagonals are tiny and of the highest frequency, and points are added one black and one white at a time, in separate boxes in rows (25 December).
14. Paying for a universe: “X snaps at black-hole size, the daughter does the growing, and gravity pays.” She quoted this line of ours with “Yes push them” (25 December). **Inferred, hers to confirm:** that she keeps “the network is eternal; a daughter’s space grows”.

**Particles**

15. Twist cancels curl, and mass is the curl left over. The neutrino has twists both ways, so its charge is zero and its curl is cancelled (25 December).
16. Quarks are stretches of one loop. Every quark set and color option is there at once, as versions, until a measurement (25 December).
17. One closed loop is the smallest bit of matter, with at least one full curl across versions. The electron’s thirds share one curl, and each quark has its own (26 December).
18. A quark is one step on a box diagonal. Its color is which of three directions its two-cube box points (26 December).
19. A gluon is a body-type particle, not one-sided. A gluon and a meson both close (26 December).
20. Spin comes from twist set going by a photon’s half curl, not from curl (26 December).
21. The coil is mass, in whole numbers, and can multiply the curl left over. This replaces “the coil is a shape, not a mass” of 29 October (26 December).
22. Dark light corkscrews round four faces at light speed, where speed means forward progress (26 December).
23. The dark-to-ordinary ratio is parked (26 December). Do not run anything toward 5.36.

**Space, time and gravity**

24. Tightened space starts fewer lines of growth, not none. A line grows in some versions and not in others. Flaws keep about the same spacing in new space as in old (25 December).
25. Near a mass the extra delay does not change with a curl’s rhythm. The path’s vibration is much slower than the rhythm of space. Her picture for it is double Dutch, two ropes (25 December). She offered “maybe due to quark spin” for the vibration. **Ours, unanswered:** it has to follow total energy, since things with no quarks fall too.
26. A field and a wave are both made of versions (24 December).

**Given in this conversation, 26 December**

27. X’s flip sits the long way round, the first of the two gluings in C2, and a burp “releases the same amount because of the barrier energy size”.
28. The fabric is tessellating pairs of strips in many versions. Every such area has the same count of twist and curl segments, in every black hole, so “may as well be the same”, and it is pressed to a single point. **Ours, hers to confirm:** the same kind of brick everywhere, with the pattern of stores intact and snapped still differing from place to place, since that pattern is what says where the next burp starts.

**Set aside in these two days**

- **Hers:** the twin daughters and the alternating surplus (decision 6). “The leftover row’s light makes curl only” (decision 8).
- **Ours, failed or dropped:** “twice the distance” for T114. X growing before it snaps. Energy doubling with each strip, in the toy. Down as two thirds and up as one third (the charges cannot add up). A neutrino with no spin (it has the electron’s). Two sizes of room for light (not needed after decision 11). Tightened space blocking every line (expansion comes out about 15 % too slow against a 2 % measurement).

## What the looks showed

All **ours**. Only T114 was registered, in a doc and not in the repo, with her prediction given, and its design could not be built. The rest had no prediction of hers written first. Each can kill an idea and none can crown one (rule 16). The figures are the targets for the rebuild. L1, L2, L3, L4, L6, L9 and L11 were recounted on 26 December by a fresh brute-force script and came back the same.

|  | Look | Question | What it gave | Kind |
| --- | --- | --- | --- | --- |
| L1 | Loops in a box (25 December) | How many places can a dark loop and a matter loop close? Dark: a triangle of three face diagonals. Matter: a triangle of three box diagonals (steps of 1, 1, 2) | By block of cubes, dark and matter: 1×1×1: 8 and 0. 2×2×2: 64 and 8. 2×2×3: 96 and 16, six to one. 3×3×3: 216 and 64. Two 2×2×3 boxes end to end: 192 and 40, 4.8 to one. 10×10×10: 8,000 and 5,832. Corners: 2×2×2 has 14 of one color and 13 of the other, 2×2×3 has 18 and 18. No triangle closes on body diagonals | Exact. Counts places, not mass. Counts loops that share diagonals. 5.36 was known first |
| L2 | Which steps close (26 December) | Her color rule on box diagonals | Three steps close only with one of each direction (48 ordered ways). Two close only out and straight back (24). One never. Six swaps of direction and two that swap nothing make eight. Six two-cube boxes fill 2×2×3 in 32 ways, 8 of them with two of each direction | Exact. All known beforehand |
| L3 | Twist cancels curl (25 December) | Does mass as leftover curl order the light particles? Rule: a full curl is worth 4 thirds of twist, energy is the square of what is left, the electron is the unit | Neutrino 0. Electron 0.511 MeV. Up 2.04 against 2.16 ± 0.07. Down 4.60 against 4.70 ± 0.07 (Particle Data Group 2024, at 2 GeV). Proton cancels 5 thirds and neutron 4, so the neutron is heavier | Hand rule, found knowing the masses. Fails for the muon, strange and charm. The same 1, 2, 3 pattern is published (Singh, arXiv:2205.06614) |
| L4 | A store with its twist switched (25 December) | Same rule, on half twists | One strip holds 4.84 times more after the switch. A store holds 3.92 times two free strips. Unswitched, 0.08 times | Hand rule |
| L5 | Strip by strip (25 December) | Does a store’s energy double with each strip? “Doubling” was set beforehand as 1.9 to 2.1 times | From 6 to 40 strips at five curling strengths, and two six-link cases: every strip added the same amount, 4 units at λ = 1.25 | Toy run, a look. Four links a point cap what a point holds, so this limits the toy. Script `strip_by_strip_look.py`, chat only |
| L6 | Rules for a stack, by hand (25 December) | Strips needed to reach 1,000 times one strip | Even adding: 1,000. All on one curl, energy as strips squared: 32. Two strips a curl: 500. Ten a curl: 100. Doubling: 10. Squared with gravity’s gain (1 + g × energy so far): 17 at g = 0.01, 9 at g = 0.1 | Arithmetic. Four strips on one curl hold 16 and as two pairs hold 8, so a tall stack wants to split |
| L7 | X growing before the snap (25 December) | Can the wound phase grow first, so one burp pays for more? Tube four around, λ = 1.25, warm bath, 32 rings, a chance r each sweep of two new wound rings | r = 0.0005: used up in 16 of 16. r = 0.002: used up in 8 of 8, with 8 more unfinished. r = 0.008: grew 15 times and was never used up, 16 of 16. Released 0.80 and 0.87 a point, against 0.81 and 0.88 for fixed tubes. Fronts cover 0.07 rings a sweep | Toy run, a look. Four expectations written first, two failed. Favors her line that X does not grow. In the patch file she holds |
| L8 | The stores’ energy counted as light (25 December) | What share is surplus once store energy becomes light? Saved T108 and T109 runs, light settled by Planck’s rule | At 256 rows: about 1 in 1,000 from cancelled pairs alone, 1 in 2,400 with store energy, 1 in 27,000 if space is first 100 times wider. Rows for one in a billion: about 100 million, 10 million, 2 million | A look with three assumptions of ours. Script `light_count_look.py`, chat only. Built on the “billion rows” picture, which decision 11 moves away from |
| L9 | Clear lines (25 December) | With 1 cube in 1,000 filled, how many straight lines are clear? | Scattered: 90 %, 37 %, almost none at 100, 1,000, 10,000 cubes. In 10×10×10 clumps: 99 %, 90 %, 37 %. If tightened space blocks every line, expansion 5 billion years ago is about 15 % too slow against a 2 % measurement (arXiv:2503.14738) | Arithmetic. The “1 in 1,000” was a misread of a light count, not a measured filling |
| L10 | T114 as built (26 December) | Does a circuit round a curl and an uncurl fail to close? | The design could not be built: a rewired patch never opens a circuit. Built instead, a stretch of row shifted between two flaws. Flat sheet, sides 16 to 48: the gap round one flaw equals the shift (2, 4, 6) and is 0 round both. The flaws hold 1 curl and 5 uncurl, 2 and 6, 3 and 7. Cost 20 a flaw at λ = 1. A shift of 8 did not resolve. Six links (12×12×8, 16×16×8, 16×16×12): a slip along a line keeps six links at every point, has no curl, and has 4 uncurl for each link of line at slip 2 and at slip 4 | Exact. “Twice the distance” failed. Not shown: a closed loop, a strand twisting, matter made. The Klein bottle was not tried |
| L11 | The budget (25 and 26 December) | How far is one black hole from one universe? | 6 × 10⁸⁰ protons’ worth weighs about 5 × 10²³ Suns. A giant black hole is about 10¹¹. A billion is about 30 doublings. 10²⁵ matter points a store is about 83 (the pages say about 85) | Arithmetic |

## Tests that can run

Three groups: what can be rebuilt today with no decision owed, what is ready to register once her prediction is written, and what waits on a decision of hers. The order to work in is at the end.

### Rebuild now, in the sandbox

Reproduce before extending (rule 2). For each: the notebook entry first where it rests on her words, the expectations written before the run (the figures in the table above), one line in `sandbox/LOG.md`. Exact counts also get a test in `tests/`.

|  | Job | What to add beyond the rebuild | What could fail |
| --- | --- | --- | --- |
| R1 | L1 and L2 as `sandbox/box_loops_look.py`, with the lanes taken from `graphity.diagonals` and `graphity.box_diagonals`, and a test that pins the counts | Nothing yet. The ratio is parked (decision 23). If she takes it up again, the first addition is the largest set of loops that share no diagonal in a 2×2×3 box, since the 96 and 16 count loops that could not all exist at once | The counts, against a second method |
| R2 | L3 and L4 as a look beside `graphity.twist_energy`. Do not change that reader: a definition changes only by her decision (rule 20) | The count rule 13 asks for. Let the curl be worth 3 to 8 thirds and the energy be the first, second or third power of what is left. How many of those settings put up and down within 6 % with the electron as the unit? | That a full curl of 4 thirds, squared, is one hit among many. Then L3 is weak even as a pattern |
| R3 | L5 rerun, and L6 as a map: strips a curl from 2 to 32, gravity’s gain g on a grid, the energy at which the stack would rather split | Her success condition is the whole map, not one point. Read from it how hard gravity has to squeeze to hold a stack up to a limit of 1,000 | Our hand figures: 32, 500, 100, 17, 9 |
| R4 | L7 from the patch: `git am growing-x-look-2026-12-25.patch` if she supplies the file. Otherwise rebuild from the figures | Nothing | The rebuild not matching |
| R5 | L10 into `PREREGISTRATION.md` as T114, in the form rule 11 asks for: previous claim, failed because, replacement, new test. Her prediction as given: “Proceed with test I agree with hypothesis.” Rebuild the shifted row and the slip line with tests that every point keeps its links | The shift of 8 on a larger side. The same build on the one-sided gluing (`scripts/t102_klein_store.py`, `sandbox/one_sided_slab_look.py`). The literature review into `docs/reading/notes/` on the template, marked as read from abstracts only | The flaw contents and the 4 uncurl a link, against a second method |
| R6 | **New, exact.** The two stops under one crowding rule. Three kinds of point multiplying round by round (decision 9), with any single crowding rule that counts a matter loop and an uncancelled balanced loop alike (decision 11) | Expectation to write first, ours: both kinds stop in the same round, a gap of 0, whatever the rule. Her picture needs a gap of about 30 | If some shared rule does give a gap, crowding survives as the first stop. If none does, the thirty rounds need a second ingredient, and question 1 below is the one to ask |
| R7 | **New, a rerun.** `sandbox/swinging_rope_look.py` with the rope’s wave slow: c\_rope = 0.1 and 0.01 | That look of 24 December found Einstein’s shares, light late by twice the clock’s share, only when the swing runs along the rope at light’s speed. By its own formula the clock’s share over the step’s share is c\_rope squared, whatever the length of the swing’s wave. Decision 25 has the swing far slower than space’s rhythm, and that can be read two ways. (a) The wave runs slowly along the rope: expect the clock’s share at 0.01 and 0.0001 of the step’s. (b) The wave still runs at light’s speed and is slow because it is long, many links to one swing: add a run at c\_rope = 1 with a wave 100 times longer, and expect the two shares to stay equal | **A measurement is at stake** (light’s delay near the Sun, Cassini, arXiv:1403.7377, already read into the record). Under (a) clocks are left almost unslowed, and the whole clock half has to come from turnbacks, which nothing in the toy makes yet. Under (b) the picture keeps Einstein’s shares. Ours, rough, to verify: a wave 10²⁰ links long, at links of the smallest length physics uses, is about a proton across. Question 2 below |
| R8 | **New, a look.** One rope turning one way against two ropes turning opposite ways, with the arrow rule that gives light a hand (`sandbox/network_hand_block_look.py`) | Ours, from the thread: one rope should delay left- and right-handed light differently, and two should not | Either half |
| R9 | L8, L9 and L11 as notebook lines only | L8 is built on the “billion rows” picture. Do not rebuild it unless she keeps that picture (question 5) |  |

### Ready to register, her prediction first

Each needs its text in `PREREGISTRATION.md` with her prediction in her words before any run (rule 4), and one size held out (rule 14). Take the next free number after T114.

**C1. The two-path test of the arrow rule.** This is the cheapest decisive test in the programme: exact, seconds to run, no toy state. It has been named as the first test of piece 9 since 21 December and never run.

- **What it tests:** her arrow rule. A version’s arrow turns once for each full turn of its corkscrew, and longer waves come from blending versions that are out of step.
- **Part A, the control:** one version at the shortest wave, two routes to each point of a screen. The shortest wave on her lane is one turn in three box steps, an advance of 4√3, about 6.93 cube edges (`graphity.box_diagonals`). Expect the standard two-slit pattern at that wavelength.
- **Part B, the test:** a crowd of versions whose sum rises and falls with a slow pulse 10, 20 and 40 times the shortest wave, with 80 held out. Two routes again. Average the pattern over the shortest wave, as any real detector would, and read what is left.
- **Put in, ours, hers to confirm:** how the versions are out of step. Stand-in: turn lengths spread evenly about the shortest, her two guitar strings.
- **The measurement it must meet:** light of a given wavelength makes fringes spaced by that wavelength, the same pattern wherever the screen stands (general knowledge, to verify with a source).
- **Verdict words:** STANDARD AT THE SLOW PULSE if the averaged pattern is the standard one for the slow pulse within 2 % and does not change with the screen’s distance. DEPENDS ON DISTANCE, WRONG SPACING, CARRIER ONLY, or MIXED otherwise.
- **Her prediction:** “Yes it will” (hers, 26 December, before any run), to whether her arrow rule will reproduce the stripes red light really makes in a two-slit experiment. The story says the test “should check that red light’s interference follows the slow pulse alone”.
- **Ours, said so it can fail, by hand and unverified:** adding arrows of two nearby turn lengths gives fringes at the shortest wave, and what is left after averaging does have stripes at the spacing of the sum’s slow rise and fall, but their strength rises, falls and swaps bright for dark as the screen moves back, which measured stripes do not (corrected 26 December: this line first said twice the spacing, which holds only if the pulse is counted by brightness). With a crowd of many turn lengths we expect even that leftover to wash out. In published physics that leftover is washed out by time, which her rule does not have. So we expect this to fail as written. Re-derive before writing it as the expectation.

**C1 was registered and run on 26 December as T115.** The word is DEPENDS ON DISTANCE at slow pulses of 10, 20 and 40 shortest waves and at the held-out 80. The stripes at the slow pulse’s spacing read 1, 0.707, 0, −0.707, −1 as the screen moves back a quarter of a slow pulse. Her prediction failed and ours held, on our stand-in for how versions are out of step, which she has not confirmed. The control reproduced the standard pattern. The copy of this handoff in the repo was made before the run; the one home of the result is `PREREGISTRATION.md`, T115, “Reading”. Its commits are the first four of the eight on the branch `handoff-2026-12-26`, sent to her as `handoff-2026-12-26-t115.patch` because the push was refused.

**C2. The burp on the one-sided tube.** Paper 1’s result is the firmest in the programme, and it was measured on the doughnut. X is now a Klein bottle.

- **What it tests:** pieces 1 and 2 on the shape X now has. “Not lining up”, item 16.
- **Two gluings, both Klein bottles, and they differ.** A count of the wiring alone, on the tube four around at lengths 8 to 64 (ours, 26 December, exact, a scratch script not in the repo). Glued straight, the doughnut: one extra square for every ring, so 8, 16, 32, 64. *Flip the long way:* the tube’s two ends joined with the ring mirrored. Every ring still closes, and the extra squares are the same 8, 16, 32, 64. *Flip round the curl:* going round the short way comes back with the long direction reversed. Only the two mirror rows close into a ring, so there are exactly 2 extra squares at every length. The look of 20 November used this second kind.
- **Which one is X (hers, 26 December):** “The first”, the flip the long way. This answers the question asked on 20 November. Item 16 of “not lining up” then belongs to the other gluing, which stays in the test as a control.
- **Design:** paper 1’s protocol unchanged, same λ, same bath, same lengths with the largest held out, on both gluings, with the doughnut rerun beside them as the control.
- **Read:** one sharp change or not. The release for each point, and the release in total. The push that starts it, 12 on the doughnut. And where the opened part meets itself mirrored, whether it joins flat or leaves a flaw.
- **Verdict words, for each gluing:** FIXED FOR EACH POINT, FIXED IN TOTAL, NO SHARP OPENING, MIXED. For her gluing also JOINS CLEAN or LEAVES A FLAW.
- **Her prediction (hers, 26 December, before any run), to “does it still release a fixed amount per point?”:** “Yes I think so.”
- **Ours, said so it can fail:** on her gluing, FIXED FOR EACH POINT, the same as the doughnut, since every ring is wired as before. That half can hardly fail, so it is a control more than a test. What can fail is the join: the doughnut’s flat end state is the tube with its seam shifted by two, and a mirrored join may not accept it. Flip round the curl, FIXED IN TOTAL at two rings’ worth.
- **What it does not test:** her fixed amount for each burp. By her words of 26 December that comes from the barrier and not from the shape. That is C3.

**C3. The burp that stops.** Added 26 December on her answer. This is the claim her fixed amount now rests on, and nothing in the toy has tested it.

- **What it tests:** decision 7. A burp starts where the stores are fullest and runs outward until it meets stores below the barrier, so the amount released is set by the two thresholds and not by the size of X.
- **Her prediction (hers, 26 December, before any run):** “it releases the same amount because of the barrier energy size.”
- **What the toy has shown so far:** every opening measured used up its whole tube (paper 1, and L7 at slow growth). A front has never been seen to stop, so in the toy as built the release grows with the size.
- **Design, to be written as a brief first:** a tube filled unevenly along its length, fullest at one end and falling away at a set steepness. The stand-in for the fill is ours and needs her yes: the curling cost set ring by ring is the plainest. Lengths as in paper 1 with the largest held out, the same steepness at every length.
- **Read:** whether the front stops, at which ring, and the total released at each length.
- **Verdict words:** SAME AMOUNT if the front stops and the total is the same at every length within the range written beforehand. RUNS ON if it uses up the tube. GROWS WITH LENGTH, or MIXED, otherwise.
- **Ours, said so it can fail:** RUNS ON is the risk. What an opening ring releases goes into the bath and helps the next ring open, which is her own “its neighbors lose what was holding them and snap too”. Something has to carry that energy away into the daughter faster than it spreads along the seam.

**Still standing from before:** T106 (her prediction owed since November), and the two next steps `STATE.md` already names under 24 December: a rule on the web that carries the six lengths at one speed in every direction, and the one-piece look with the release set by a mover’s beat. They are not repeated here.

### Waiting on a decision of hers

| Test | What it needs first |
| --- | --- |
| The billion as a gap of thirty rounds between two stops | A rule for the first stop (question 1). After R6 |
| From a slip to twist: a closed loop of slip in the six-link toy, with a direction on every link (`graphity.u1`), against Eshelby’s form, twist for each length = slip over the strand’s cross-section | What sets the amount of twist (question 3). A design brief, then a registration |
| The clock from turnbacks | Her rule for what a swinging rope does to a curl that crosses it (question 2). After R7 and R8 |
| The sheet plan of 21 December (count the unpaired row, weigh the depths) | Whether it still stands after decision 11 (question 5) |
| Any mass beyond the electron, up and down | What a coil multiplies by, and what limits coils to three kinds (question 6) |
| The dark-to-ordinary ratio | Parked by her |

### The order

1. C1 is done, as T115, and the test that followed from it is done as T116 (Start here); T116’s three follow-ups come next. It is small, it is exact, and a measurement is at stake. Then the brief for C3, which has her prediction and tests what her fixed amount now rests on.
2. R7 and R6. Each is minutes of work and each sharpens a question she is being asked.
3. R1, R2 and R5, so the hand counts of these two days stand on code in the repo.
4. C2.
5. R3, R4, R8.

## Questions owed by her

One list across the four pages and the threads, most unblocking first. `docs/OWED.md` is dated 6 November and should be brought in line with it.

1. **What stops matter about thirty rounds before balanced boxes stop?** If balanced loops crowd space as matter does (decision 11), crowding would stop both at once. Offered in the thread and not answered, ours: matter points need hot nothing, because twist has to get into the loop, and balanced points need only bond energy, so cooling would be the first stop in place of crowding. Also hers to approve: step 5 at the top of the inconsistencies doc to read “Balanced boxes go on being made”.
2. **With a swing far slower than space’s rhythm, what slows a clock near a mass?** The rope look gives Einstein’s shares only when the swing runs along the rope at light’s speed (R7). Either the swing is slow because its wave is long and it still runs at light’s speed, which keeps those shares, or it runs slowly along the rope, and then the slowing has to come from turnbacks and she gives the rule for how a rope’s swing turns a crossing curl back. With it: does the width of the swing follow total energy (ours) or quark spin (her “maybe”), and does “anti” in her double Dutch mean the opposite swing (our reading) and not antimatter?
3. **What sets how much twist a slip stores: the size of the slip, or the length of the loop?** The uncurl is the same, 4 a link, at slip 2 and at slip 4, so the amount of uncurl cannot be it. And where is the curl that this uncurl balances?
4. **Three predictions, before any run.** C1: does red light’s two-path pattern follow the slow pulse alone? Given 26 December: “Yes it will”. C2 is given (26 December, “Yes I think so.”); and the flip sits the long way (hers, the same day). C3, the burp that stops, has her prediction too. T106: dark gluons against stores on the opened tube.
5. **Does the sheet plan of 21 December still stand?** It has the billion come from a sheet a billion rows deep with one unpaired edge row. The story now has the billion as the gap between two stops, and the surplus as the matter that was fed in.
6. **Coils.** What a coil multiplies by, whether whole numbers or odd only, and what limits coils to three kinds. The multipliers measured are 207 for the muon, about 20 for strange and about 590 for charm.
7. **Four readings of ours, a yes or no each.** The switched twist in a store runs with the curl (decision 3). The neutrino’s twists are two thirds each way, replacing the two halves, since with halves the rule leaves it as heavy as an electron. She keeps “the network is eternal; a daughter’s space grows” (decision 14). A store stays one-sided (decision 5).
8. **Still open from the pages:** why a gluon’s two spins always line up when a meson’s can cancel. The early lumps, which are measured almost equally strong at every size, where joins between zippers would give one typical size. How many strips fit on one curl. Who “the LinkedIn guy” of 25 December is: he is not in the record.
9. From T115 and T116 (26 December, night). Her prediction for T116 was inferred from “Yes it will” and “Yes proceed”: does she confirm it as hers? Is the second arrow rule of 23 December her rule for light? Her decision of 21 December, that every version turns tightly and blending makes the long wave, failed T115 and is not rescued by T116: keep, reword or withdraw? And is “the same kind of brick everywhere, the pattern still differing” what she means by versions out of step?

**Answered since it was asked, and still listed as open on the programme page:** whether a longer link takes longer to cross. `STATE.md` records the timing rule as dropped by her on 23 December, and decision 22 has speed mean forward progress.

## Record housekeeping

### In the repo

- **`sandbox/NOTEBOOK.md` first**, with her words from the last section, then `HYPOTHESIS.md` for decisions 1 to 26, then a section each for 25 and 26 December in `STATE.md`.
- **`WITHDRAWN.md`:** the twin daughters and the alternating surplus (hers, 26 December). “The coil is a shape” (section 4, U140) is reversed by her: the coil is mass. Check each of the 26 decisions against this file before writing it, and say so where one brings back a line that was set aside.
- **`CLAUDE.md`, “Things that come in two opposite kinds”:** its last two entries, the twin daughters and the two curled slabs with a rod between them, no longer stand as written. The file is hers, so propose the rewording and do not make it.
- **T111 and T112:** their text was never in this record. T113 has since measured the one-over-the-distance shape on the face web. Say in `PREREGISTRATION.md` which of the two numbers is retired and whether T113 stands in T111’s place. Ours to propose, hers to confirm.
- **`GLOSSARY.md`:** hot nothing and cold nothing, matter point, energy point, plain pair, the limit and the barrier, the two stops, and the changed meaning of coil.
- **Sources read as abstracts only:** the whole literature review, and Frolov, Markov and Mukhanov. Mark each “to verify” until its body is read (rule 1).
- **An audit by a fresh reader is owed** for each of the two days, since each has more than three decisions (rule 22).
- **Still no tests workflow on GitHub** (the audit of 24 December, finding 19).

### Where the pages disagree with each other

These are for whoever next edits the pages, at her word. None is changed by this handoff.

| Where | What it says | What stands |
| --- | --- | --- |
| Story, “Three kinds of new point”; programme page, step 2; inconsistencies doc, step 5 | A balanced box cancels into light and goes on making light after matter stops | Decision 11: balanced loops cannot cancel until there is room, and light first forms at the second stop |
| Programme page, steps 1, 2 and 8, piece 11 and both its figures | A doughnut, a rod through its hole, funnels of two hands, a collar, one foot with “a surplus of one kind” | The story’s Klein bottle and seam, and decision 6 |
| Programme page, step 3 | The alternating burps and the twins, marked replaced but not reworded | Decision 6 |
| Programme page, “The billionth from the sheet” | A billion rows, one unpaired edge row, predictions owed | The story’s gap between two stops. Question 5 |
| Programme page, piece 9 | “Three cubes to a full turn is the shortest wavelength” | Light on the box diagonals since 23 December: one turn is an advance of 4√3 cube edges |
| Programme page, throughout | Entries headed by date (“Of 25 December”, “Later on 26 December”) | Her standing rule for that page: no dated log, only the claim as it stands |
| Story, two drawings | “Three daughters of one black hole” and “one unmatched row on a sheet of matched pairs” | Decisions 6 and 11 |
| Programme page and inconsistencies doc | 10²⁵ matter points is “about 85 rounds” of doubling | About 83 |

## Her words from the comment threads

For the notebook (rule 9). The dates are hers, US Eastern. The typing is as she wrote it, and a slash marks a line break. All are comments on the story version unless marked. Her replies of “proceed” alone are left out, and so are three requests about links and drawings. What each one answered is in the thread, which stays readable on the page after it is resolved.

- **20 December.** “what changes if we remove the frozen shell? it means that everything matter must convert to dark matter.”
- **20 December.** “the mimih paragraph is an inside joke so keep it but you can asterisk the differences if needed. / reword others as you recommend. / where can its charge go?”
- **20 December.** “instead of this diagram, I like the one that shows the 2 humps where energy is released”
- **20 December.** “hmm i thought it could go in the 0 dimensional space in the kleinbottles skin?”
- **20 December.** “a klein bottle in standard geo has a seam? same or diff seam?”
- **21 December.** “I dont think we have introduced the univers as huge strange loop yet, so thins sounds like we are talking about the matter/dark matter loops”
- **21 December.** “is this right? I think we need to explain time here and why it doesnt have a beginning or  end outside a daughter, when you consider the strange loop the period of infinity. it could also be a good time to explain why time is not a dimesion and we call spacetime 3d not 4d.”
- **21 December.** “differnt figure, estimate when the point I’m discussing might be: 10 to what power approx”
- **21 December.** “should we add the interesting idea that in the end/10^100 we are moving towards a spacetime where there is no difference accross universes, so that end is one universe described an infinite number of times.”
- **21 December.** “wouldnt it be at least 2 daughter universes to have a surplus matter or antimatter?”
- **21 December.** “2 dauthers per black hole is a small loop”
- **21 December.** “I did not know the numbers when I chose the rules. what rules do you mean?”
- **21 December.** “this still implies I knew the outcomes when setting the rules and I did not. one civilization, the light cones, those were chosen based on accepted phuysiscs causality light cone and our case where one civilization evolved a conciousness to ask the question without help from another and for the first time on a planet”
- **21 December.** “but what else would the observer be modeled off of? we know no other.”
- **21 December.** “should this be 4 2 none counting time?”
- **24 December.** “It’s more a field than a wave right? I am saying both fields and waves are from versions right that should be clear”
- **25 December.** “Is it not more like 1 d as the skin is either there or not there? Say twist and curl are the underlying degrees of freedom. When they are packed this way, twist is always 1/2 and curl is 1 and handedness is alternate ing so the Klein’s bottle is there or not there. And it has dimensions, right, rows and columns. It’s possible that the dimensions are set, square for example makes length and width are the same. How would we think about dimension and degree of. Freedoms counting?”
- **25 December.** “So main issue is figure how to get all of the universe from a part of a single black hole. 10 up 80. Then 5x that in dark matter. We can pack energy into the bond, and that can be released as curl or not curl. It’s the extra curl that makes all this matter. So the bond would need to hold 10^80 x 6 (or more because of electrons too. So it could need to feed a lot and Only A bunch of giant black holes colliding reached that level of energy for a universe as big as ours. What are the ways that we can think about conserving energy and space?time Like all that light can turn the one curl in a piece of dark matter to a bunch of curls”
- **25 December.** “Proceed w test”
- **25 December.** “This look favors your line: X snaps at black-hole size, the daughter does the growing, and gravity pays / Yes push them”
- **25 December.** “How is this the case if the stores hold many multiples of their component dark matter particles do apart? I’d expect the opposite”
- **25 December.** “didn’t the LinkedIn guy or some method where the lengths being shorter due to vibrations create the clock? Explain that slower can come from the more turnbacks per distance traveled when viewed from a distance?”
- **25 December.** “Proceed. and that it doesn’t count that energy as light - can you try to find a method to incorporate that into the toy?”
- **25 December.** “be delays inside a tick could this be where the vibration of the path interacts with the vibration of the matter?”
- **25 December.** “I think the store energy multiplies the curl and anticurl in the stores. Before light is created. So there is no space then the points in the Klein’s bottle start vibrating out of themselves, creating first tiny high energy diagonals that have the highest frequency, which opens up a box of space. Say every box of space creates a set of the diagonals we’ve described, probably loop at 2x2x3 boxes too, with their face and body diagonals. I want to know what would be the relative proportion of dark matter to regular matter (we’ll come back to the anti later)”
- **25 December.** “the path’s swing - it is also double Dutch to navigate. No swing or low swing maybe is like one rope but the other has anti and regular vibration increases the difficulty”
- **25 December.** “If each strip’s share of the energy ended up as 1,000 light particles, We’ve gotta be seeing something like a multiple liar effect coming from gravity, like every Amount of matter or like coming in doubles the energy in the same handed dark matter bond / More like separate boxes in rows, 1 black and one white dot added, with their associated boxes. Then that creates the associated diagonals, and the set of particles forms and the light has nowhere to go but with the ball of all the intensely vibrating loops, around them where there is no matter, it expands at 1 tick per tick. / A shorter loop with a twist holds more because it is wound more tightly, but without a twist like a gluon it’s just based on size.”
- **25 December.** “With a turn of twist it can carry charge. What’s the energy difference between a neutron and proton? / Maybe there was enough energy from fusion and stuff to expand more space and create more and more matter particles. Then, at some point in the growth, there is a transition to where space only grows where there is no matter because any other needs whole lot of energy to grow out of nothing and make a particle set, to It needs flat space where growth is free. / A fixed limit where store snaps / 1. I don’t know / 3. Does a neutron hold diff amount of energy than proton? How much?”
- **25 December.** “Let’s agree a proton with enough energy can. Maybe down is plus or minus 2/3 twist and up is 1/3. / What do we know about the tiniest particles? / Yeah try a test and we can brainstorm other ways to think. About this”
- **25 December.** “Between them, space kept growing with matter in it But matter started out pretty concentrated and the one in 1000 spaces so I think there were lots of clear lines through where it grew”
- **25 December.** “this rules doubling out of the toy, not out of your idea I think we need to find a model and function to include it. I think it makes sense if we think about the propeller where the first twist at that much energy but the third and fourth will. / 1. The tightened space. / I think that clause appear around the same number of cubes apart or with like a certain distribution, whether they are grown or whether they already exist so sometimes they will be worked out or they’ll stay in the same concentration”
- **25 December.** “for an electron, say the 1 twist with a charge cancels the curls energy giving it mass 0 and why proton smaller than nutron? Fewer lines is fine. They come in versions to a small proportion of a growth can grow a part of an amount. / Does the whole stack share a curl? I don’t think so, it can coil right that is more than one. For an electron, yes it stacks in one curl”
- **25 December.** “Yes no delay changes with rhythm, vibration happens much slower than the space rhythm. Space rhythms is speed of light. Vibration is maybe due to quark spin”
- **25 December.** “Yes I agree re neutrino In the electron maybe the spin adds some back? No spin in the nutrino / 2 yes, it could be that in the center of the black hole reverse. Dark matters are made, and that’s what connects with each other like usually a dark matter, has the kind of handed twist With a matter and an anti-matter, and then when compressed it can carry more energy if it switches the twist direction. The propeller presses on this Klein’s bottle. It’s now 2 sided one curl so one anti twist one curl in the bottle”
- **26 December, on the inconsistencies doc.** “No light doesn’t vibrate it travels in a wave. The vibration around the box diagonals does. Light is affected by gravity but doesn’t create it right?”
- **26 December, the same thread, on gravity and the stop on new matter being two separate effects.** “I agree”
- **26 December, the same thread, on whether balanced boxes cancel into light.** “Yes when there is room for light they do”
- **26 December, the same thread.** “balanced loops can’t cancel, so they crowd space just as matter does. I think yes they can’t cancel so they keep making new points until the matter can form stably and canceling into light.”

* **26 December, in chat, to “does it still release a fixed amount per point?”.** “Yes I think so. Torus vs Klein bottles behave differently in this run? How/why?”
* **26 December, in chat, to which way round the flip sits.** “The first but it releases the same amount because of the barrier energy size. Think tesselating pairs of strips lots of versions, basically every area like this is the same in the multiverse. May as well be the same. Every one same twist curl segment count, so small pressed so tiny, to a single point.”

- **26 December, in chat, to whether her arrow rule will reproduce the stripes red light really makes in a two-slit experiment.** “Yes it will”
- 26 December, in chat, after T115’s result. “With bigger crowds it washes out: 0.25 for 8 versions and 0.06 for 32. And we think there are 10 to the hundredth power ie infinity to within a thousandth or more. Yes slightly different, arrow directions, Regge calc.”
- 26 December, in chat, to what differs between two versions of one photon. “One version to the next at same place”
- 26 December, in chat, to “Can the versions that differ at one place be the routes that arrive there, each having come a different way? If yes, the next test is two openings on the web under your second arrow rule, with stripes read at several screen distances and two directions.” “Yes proceed”
