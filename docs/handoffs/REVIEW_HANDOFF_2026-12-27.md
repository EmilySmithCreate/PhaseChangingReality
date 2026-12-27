# Handoff to an outside reviewer (Codex): 24 December 2026 after the blind review, to 27 December 2026

You are a fresh, read-only reviewer from a different model family than the one that drafted this work. You
have not seen the conversations in which it was done, and that is the point. Your job is to find what is
wrong, overstated or unsupported. You are given questions, not answers. Where the record states a verdict
("held", "failed", "inside its range", "reproduced", "exact", "confirmed", "standard"), do not take it: read
the code and its output and reach your own.

**What this repository is.** The working copy of the owner's hypothesis about emergent spacetime, and of a toy
model it is tested on. The owner is a software engineer, not a physicist. The hypothesis is hers; the code,
the tests and the writing were drafted by an AI assistant (Claude) in conversation with her. She wants errors
found quickly and stated plainly. "This is already published" is good news to her, not bad.

**What was reviewed before, and what is yours.** The blind outside review of 24 December covered the commits
`ab73ea2` to `3c785ba`. Yours is everything after it: `git log --oneline 3c785ba..HEAD` on the branch
`numbers-on-the-links-2026-12-23`, the last commit `6fc490a` or later. If your copy does not show `6fc490a`,
stop and say so: the last nine commits may not be on GitHub yet.

**Two lines of work meet in your range.** One was done on the owner's laptop (24 and 25 December). The other
was done in a chat session that started from an older copy and never saw the laptop's last three commits
(26 December); it arrived as a file and was joined by the merge commit `6fc490a`. The two sessions did not
know of each other. Part D asks what that did to the record.

**Dates.** The laptop sessions wrote dates in UTC. The chat session wrote the owner's own dates (US Eastern).
The same evening can carry two dates.

## Rules for you

- **Change no file in the repository.** No edits, no new files, no formatting, no "small fixes". Run no git
  command that changes anything (`git status`, `git log`, `git diff`, `git show` are fine). Do not commit,
  push, open or comment on a pull request. Your report is your final message; keep scratch files outside the
  repository.
- **`CLAUDE.md` is this repository's rule file; read it as you would an `AGENTS.md`.** Its rules about
  capturing her words, the notebook, registration and committing bind the sessions that do the work, not you.
  The rules you are checking the record against are its numbered ones, above all 1, 2, 3, 4, 5, 7, 10, 11,
  13, 14, 16, 17, 19, 21 and 23, and its section "Things that come in two opposite kinds".
- **The sandbox looks may be run in place.** They write only under `sandbox/out/`, which is not tracked, and
  never overwrite: a rerun writes a new numbered file beside the old one. Delete nothing there.
- **The registered runners may not be run in place.** They write under `results/`, which is tracked, and
  refuse to overwrite. To rerun a registered test, see "Running things".
- Give no credit for effort. Say "I could not check this" where that is true, and why.
- Physics you state from memory is "general knowledge, to verify" unless you opened a source in this session.
  If you opened it, say which passage.
- Write in plain language. Define a term the first time you use it.
- Never write "nobody has done this". If you think something is not published, say what you searched.
- Your report will be kept in this public repository exactly as received. Put nothing private in it.

**Read first, in this order:** `CLAUDE.md`, then `WITHDRAWN.md`, then `GLOSSARY.md`, then `HYPOTHESIS.md`.

**Do not read until the part that says so:** `STATE.md`; `RESULTS.md`; `ASSUMPTIONS.md`; `sandbox/LOG.md`;
the paragraphs marked "Ours" in `sandbox/NOTEBOOK.md`; anything in `docs/handoffs/` other than this file; and
in `PREREGISTRATION.md`, anything below the first heading that begins "**Reading" in each test's section
(in T116's section, stop one heading earlier, at "**The held-out number"). They hold the drafting sessions'
verdicts and the earlier reviewers' findings.

## Running things

- **In a fresh clone:** Python 3.10 or later, `pip install -e ".[dev]"`. `sandbox/out/` does not exist in a
  clone, so there are no earlier outputs to compare with: run the scripts and read what they print.
- **On the owner's laptop:** `/c/Users/emily/AppData/Local/Microsoft/WindowsApps/python.exe` with
  `PYTHONIOENCODING=utf-8` (numpy, scipy, sympy, networkx; no jax). A trap there: outside `pytest`, a bare
  `import graphity` finds another repository's copy of the package. Set `PYTHONPATH=src`, or put this
  repository's `src` first on `sys.path` in anything you write.
- **To rerun a registered test without touching the repository:** export the tree to a folder outside it
  (`git archive HEAD | tar -x -C <your folder>`), delete that copy's `results/t115_*` and `results/t116_*`,
  and run there with that copy's `src` on the path. T115: `python scripts/run_two_path.py
  configs/t115_two_path_m010.json`, under three seconds a config, four configs. T116: `python
  scripts/run_arrow_web_slits.py configs/t116_slits_cube_x_l24.json`, five seconds to five minutes a config,
  eight configs, about seventeen minutes in all. The readers are `scripts/analyse_t115.py` and
  `scripts/analyse_t116.py`, each given the CSV files. Nothing in either test is random.
- **T113** has 24 configs. Radii 16 to 48 ran on the laptop; 64 and 96 ran in a cloud queue that is not in
  this repository and took up to several hours each. Rerun what your time allows (`scripts/run_falloff.py`,
  the same way) and read the rest from the stored CSV files with `scripts/analyse_t113.py`. Say which you
  reran and which you only read.
- **Tests:** `pytest tests/test_two_path.py tests/test_arrow_web.py tests/test_falloff.py` takes seconds to
  a minute. The whole suite takes about eleven minutes. There is no tests workflow on GitHub for this
  repository; the only runs are local.

## Part A. The three registered tests

These are the center of the review. Each has a section in `PREREGISTRATION.md` written, the record says,
before its runs. For each: read the section down to the stopping place named above and stop. Read the module,
its tests, the runner, the reader and the configs. Decide for yourself what you expect. Run it or read the
stored results. Call each registered word yourself, by the letter of the registration. Only then read the
rest of the section and compare.

For all three:

1. Does the code compute what the registration says? Any bug? Would each test in `tests/` fail if the code
   were wrong in the way it guards against?
2. Could the registered outcome have come out otherwise, or was it settled by the setup? Say which numbers
   test something and which are arithmetic the setup guarantees.
3. Were the settings, thresholds and words fixed before the runs? Check the order of the commits and the
   `git_commit` and `git_dirty` fields of each `results/*.meta.json`. Where a meta file says the tree was
   dirty, is the record's explanation enough? Say what this evidence can show and what it cannot.
4. Rule 14 asks for a held-out size: a number with a range written before the largest size runs. Was each
   one written before its run? Is each a real test of a claim about size, or would it pass by construction?
5. Was the owner's prediction recorded in her own words before the run (rule 4)? Where it is marked
   *inferred*, is the inference fair to the words it is drawn from? Where it was confirmed later, what had
   she been shown by then?
6. Is every setting that was run reported (rule 3)? Is anything that was looked at before registration
   declared, and does it change what the registered result is worth (rule 16)?
7. Does the "what it says" paragraph claim more than the numbers support? Does the "what this cannot show"
   paragraph leave anything out?

**T113** (`src/graphity/falloff.py`, `scripts/run_falloff.py`, `scripts/make_t113_configs.py`,
`scripts/analyse_t113.py`, `configs/t113_*.json`, `results/t113_*`). A steady release at one point of a web.

8. A steady point source under the ordinary wave rule, and a walk that forgets its heading: what do
   textbooks say each gives for the height against distance and for the arrival of a change, in an
   unbounded space and in a ball with an edge that swallows? Given that, what did this test have left to
   find out?
9. The walk's height is divided by an edge correction before the slope is fitted. Where does that
   correction come from, is it right for this walk on this web, and how much do the fitted slopes depend
   on it and on the range of distances fitted?
10. The registration draws a conclusion about "swinging ropes" from the square of a vibrating wave's
    slope. Is that step sound? What would a still (not vibrating) field's slope give instead?
11. The 64 and 96 runs came from another repository's queue. From the meta files alone, can you tell
    which code produced them?
12. `sandbox/walk_arrival_edge_look.py` was run twice. What changed between the runs, and is the second
    run a fair rerun or a result adjusted until it agreed?

**T115** (`src/graphity/two_path.py`, `scripts/run_two_path.py`, `scripts/analyse_t115.py`,
`configs/t115_*.json`, `results/t115_*`). Two routes to one point; a photon as a crowd of "versions".

13. The test rests on a stand-in, written by the assistant, for how the versions of one photon are "out of
    step", and the registration cites a decision of hers of 21 December for it. Find her own words for
    that decision anywhere in the repository. If you cannot, say so, and say what the test is then
    resting on. If you can: is the stand-in a fair reading of them? Name every other reading you can,
    and for each say whether the outcome would differ.
14. Derive the brightness at the screen by hand for a crowd of two. What is "the slow pulse": is its
    spacing defined in the way most favorable to her prediction, as the registration says?
15. State the measurement the test is held against, from a source you open: what two slits give for light
    of one wavelength, and for light that mixes two nearby wavelengths, as the screen moves back and as
    the route difference grows. Is the registration's sentence about it right? Is "the screen moved back"
    in the test (a change in the mean of the two routes) the same thing as moving a real screen?
16. The registration says why published physics does not show the leftover pattern. Is that right?

**T116** (`src/graphity/arrow_web.py`, `scripts/run_arrow_web_slits.py`, `scripts/analyse_t116.py`,
`configs/t116_*.json`, `results/t116_*`). One wave sent at a wall with two openings, on four webs.

17. The rule is said to be, on the cube edges, a published one (the symmetrical condensed node, Johns
    1987; the three notes `docs/reading/notes/2026-12-23_prior_work_*.md`). Is it? On the other three
    webs, is it any published scheme, and does it still carry the waves it is said to carry?
18. Work out the rule's speed against wavelength and direction on the box web (the 24 steps of
    `src/graphity/box_diagonals.py`), by algebra or by a run of your own. What should two openings then
    show at each registered wavelength and direction? Compare with what the runs gave.
19. The reading uses C = (I12 - I1 - I2) / (2 root(I1 I2)), with I2 taken as the mirror image of I1.
    The rule adds. What does that alone guarantee about C, and what is left for the test to find?
    Should the field with both openings open equal the sum of the two fields with one open?
20. The wall, the swallowing border, the slab two layers thin, the openings a third of a wavelength wide
    and the screens three to six wavelengths back are all the assistant's choices. Which of them could
    produce or hide the result? The registration lists what was looked at, and changed in the reader,
    before it was registered: does that list affect the thresholds or the written range?
21. The owner's shortest wave is given as 4 root 3 cube edges. What does the rule do at that wavelength
    and just above it? Is the record plain about it?
22. The registration presents this test as following from an answer of hers ("Yes proceed") to a question
    with two parts. Read the notebook entries of that night. What did she agree to? Does the record
    attribute more to her than that?

## Part B. The looks

For each script: read its header (the question and the expectations), then the code, then run it or read its
output. For each, answer:

- Does the code compute what the header says it computes? Any bug?
- Is each expectation one that could have failed? Which were true by construction? Was any tolerance or
  expectation plainly fitted to the result?
- Do the stand-ins (what was built in place of her object) change the answer?
- What is the strongest reading of the output, and what is the strongest reading against it?

| Script (modes in brackets) | The question it asks |
|---|---|
| `sandbox/shared_link_look.py` [none, `run2`] | A link has two ends: what do the numbers on the links read at a point, and can a relabeling alone look like a signal? |
| `sandbox/review_checks_look.py` | Four calculations of the blind review of 24 December, rerun with this repository's code |
| `sandbox/clock_and_angle_look.py` | "What slows clocks is the length change", and the bend as an angle |
| `sandbox/swinging_rope_look.py` | A rope that swings: what does it do to a step along it and to a clock? |
| `sandbox/walk_arrival_edge_look.py` | Does the edge of the ball explain the walks' arrival times in T113? |
| `sandbox/wave_past_row_ends_look.py` | Does a row that ends partway block a passing wave? |
| `sandbox/sheet_size_options_look.py` (with `sandbox/drawings/2026-12-25_sheet_size_options.html`) | Which sizes of a sheet of stores fit the measured ratios? |
| `sandbox/two_path_crowd_look.py` | T115's crowd made large |
| `sandbox/two_path_directions_look.py` | Versions that differ in the direction of their arrows at one place |
| `src/graphity/box_diagonals.py` and `src/graphity/diagonals.py`, the lines changed in your range, with their tests | A defect in the box lengths, said to be fixed |

Three deserve the most care:

1. **`swinging_rope_look.py`.** It rests on three assumptions of the assistant's. Which of its results is
   an assumption handed back? Later text leans on a measurement here (light's delay near the Sun): is the
   measurement stated correctly, and does the look bear on it?
2. **`sheet_size_options_look.py`.** Every input from the sky is marked "general knowledge, to verify".
   Verify each from a source you open: the share of matter to light, the counts for the part of the
   universe we can see, the heaviest black hole reported, the count of black holes, the strength of the
   early lumps. Then: is the arithmetic right, and does any option in it survive?
3. **`shared_link_look.py`.** It answers findings of the earlier outside reviewer. After your own reading
   of it, say whether the record's corrected statements in section 7 of
   `docs/design/numbers_on_links_brief_2026-12-23.md` are now right.

## Part C. Is the record faithful to her words?

Her messages are quoted in `sandbox/NOTEBOOK.md` in block quotes or in quotation marks, under dated headings.
Your range starts at the heading "24 December 2026, evening: the blind outside review, read and answered
(ours)" and runs to the end of the file. Everything outside her quoted words was written by an assistant. Her
clear typing slips are corrected in the quotes at her instruction; the wording is hers.

Run `git diff 3c785ba HEAD -- HYPOTHESIS.md WITHDRAWN.md GLOSSARY.md TOY.md docs/A_PHASE_CHANGING_REALITY.md`
and, for each added or changed line:

1. Is every statement attributed to her backed by words of hers in the notebook? List each one that is not,
   or that says more than her words do.
2. Did anything she asked as a question, or marked with "maybe", "?", "I think" or "it could be", get
   written as a decision? Was a short answer of hers ("yes", "proceed", "this is good", "I agree") taken to
   cover more than the thing she had just been shown?
3. Is anything of the assistant's promoted to hers, or left unlabeled? Is any reading of her words by the
   assistant presented as her meaning?
4. Do any two of her statements, as recorded, contradict each other without the record saying so? Does any
   contradict a line of `WITHDRAWN.md`, an older part of `HYPOTHESIS.md`, or the list "Things that come in
   two opposite kinds" in `CLAUDE.md`, without being marked as a change? Quote both lines.
5. Every question she asked in your range: is it answered somewhere in the record (rule 21)? List any that
   is not, and any answer you think is wrong.
6. Each objection raised against an idea of hers: was it labeled a convention, a measurement or a theory's
   structure, and is the label right? Was any idea of hers stopped, or quietly replaced, by something
   other than a measurement?

Now read `docs/handoffs/HANDOFF_2026-12-26_tracks_in_one_place.md`. It was written in the chat session from
four pages that are not in this repository. It lists 28 decisions as hers, most of them paraphrased, and ends
with a section of her words copied from comment threads. None of the 28 is in `HYPOTHESIS.md` yet.

7. For each of the 28: is it backed by words of hers in that last section or in the notebook? Sort them
   into: her words say this; her words say less than this; no words of hers in the record. Before any of
   them is written into `HYPOTHESIS.md`, which need to be put to her again?
8. Does any of the 28 contradict `HYPOTHESIS.md` as it stands, a line of `WITHDRAWN.md`, or the record of
   25 December (the notebook entries dated 25 December, and `docs/handoffs/HANDOFF_2026-12-25.md`, which
   you may read now)? Does any bring back something withdrawn without saying so? Quote both lines.
9. The handoff describes the state of the repository as the chat session saw it. Which of its statements
   about the repository are wrong for the repository as it is now?
10. Its table "What the looks showed" gives figures from eleven looks whose scripts are not in the
    repository. Recount the ones that are plain counting or arithmetic (L1, L2, L6, L9, L11) by your own
    method and say which figures you reproduce. For L3, do the check rule 13 asks for: how many other
    simple settings of that hand rule would match the same two masses as well?

## Part D. The join, the reasoning between the looks, and the earlier reviewers

The merge commit `6fc490a` has two parents: `7ecdadd` (the laptop's line) and `63c3162` (the chat session's).

1. Compare the merge with each parent (`git diff 7ecdadd 6fc490a`, `git diff 63c3162 6fc490a`). Was any
   line of either side lost, doubled or put out of order in `PREREGISTRATION.md`, `RESULTS.md`, `STATE.md`,
   `sandbox/NOTEBOOK.md` or `sandbox/LOG.md`? Is any other file different from both parents?
2. The twelve result files of T115 and T116 were written on another machine. Are they byte for byte what
   the chat session committed? Do their line endings differ from the repository's other result files, and
   does that matter to any reader script?
3. After the join, does the record say one thing in each place? Look for a fact with two homes that now
   disagree (rule 17): the number of the newest test and what T111, T112 and T114 are; whether "a longer
   link takes longer to cross" stands; what is owed by the owner; the date each thing happened.

Now read the "Ours" paragraphs of the notebook entries in your range, the lines added to `sandbox/LOG.md`,
`STATE.md`, `RESULTS.md` and `ASSUMPTIONS.md` since the last review
(`git diff 3c785ba HEAD -- sandbox/LOG.md STATE.md RESULTS.md ASSUMPTIONS.md`), and the four notes
`docs/reading/notes/2026-12-24_*.md`.

4. List every place where a look's or a test's output was stretched into a statement about her hypothesis
   that it does not support. Check each row added to `RESULTS.md` and each bullet added to `STATE.md`
   against the "Reading" it summarizes.
5. For each claim marked "general knowledge, to verify" in your range: is it right? Give a source if you
   can open one. Rule 19 gives such a claim a week to get a source: which are past due?
6. Each prior-work note ends in a "found" or "not found". Is each search adequate for what it concludes
   (rule 15)? Several sources are said to have been read from abstracts or summaries only: is any
   sentence in the record leaning on the body of one of them? Name any published model nearer than the
   ones found, for: versions of a photon adding their arrows; a universe that runs itself; time as what
   vibrating matter makes; ropes that swing.
7. Rule 13: is any close number in your range treated as a result without the checks that rule asks for?
8. What is the single cheapest calculation that could show the current picture of light wrong? Say what
   it would compute and what result would count against the picture.

Last, read `docs/handoffs/REVIEW_REPORT_2026-12-24.md` (the blind review before yours) with
`REVIEW_RESPONSE_2026-12-24.md`, and `REVIEW_OF_AUDIT_2026-12-24.md`. For each finding the response says was
corrected: is it corrected in the record as it stands now? Has anything those reviews found come back in
your range, in the same words or in others? No audit by the drafting family exists for 25 or 26 December;
say what such an audit should look at first.

## What to hand back

One report, in this order:

1. Errors you are sure of, each with file and line, the quoted text, and how you checked.
2. Things that are probably wrong.
3. Statements you could not check, and why.
4. The three most important things the owner should know, in plain words a software engineer can act on.
5. What you would run next, cheapest first.
6. What in this handoff itself was unclear, or seemed to steer you toward an answer.

Label each physics statement of your own as one of: exact (you computed it); published (you opened the
source); general knowledge, to verify; or your interpretation.
