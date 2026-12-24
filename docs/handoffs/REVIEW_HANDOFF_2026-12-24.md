# Handoff to an outside reviewer (Codex): 23 December 2026 after the first review, and 24 December 2026

You are a fresh, read-only reviewer from a different model family than the one that drafted this work. You
have not seen the conversation in which it was done, and that is the point. Your job is to find what is
wrong, overstated or unsupported. You are given questions, not answers. Where the record states a verdict
("held", "failed", "reproduced", "exact", "audited", "corrected"), do not take it: read the script and its
output and reach your own.

**What this repository is.** The working copy of the owner's hypothesis about emergent spacetime, and of a toy
model it is tested on. The owner is a software engineer, not a physicist. The hypothesis is hers; the code,
the tests and the writing were drafted by an AI assistant (Claude) in conversation with her. She wants errors
found quickly and stated plainly. "This is already published" is good news to her, not bad.

**What was reviewed before, and what is yours.** An outside review covered 22 December and the first part of
23 December (commit `ab73ea2`). Yours is everything after it: `git log ab73ea2..HEAD` on the branch
`numbers-on-the-links-2026-12-23` (seven commits, the last `3c785ba` or later). Two same-family audits of this
range exist. Do not read them, or the earlier review, until Part D tells you to.

## Rules for you

- **Change no file in the repository.** No edits, no new files, no formatting, no "small fixes". Run no git
  command that changes anything (`git status`, `git log`, `git diff`, `git show` are fine). Do not commit,
  push, open or comment on a pull request. Your report is your final message; if you need scratch files, keep
  them outside the repository.
- **`CLAUDE.md` is this repository's rule file; read it as you would an `AGENTS.md`.** Its rules about
  capturing her words, the notebook, registration and committing bind the sessions that do the work, not you.
  The rules you are checking the record against are its numbered ones, above all 1, 2, 7, 10, 13, 15, 16, 17,
  19, 20, 21 and 23, and its section "Things that come in two opposite kinds".
- **You may run the scripts listed below.** They write only under `sandbox/out/`, which is not tracked, and
  they never overwrite: a rerun writes a new numbered file beside the old one. Do not delete anything there.
- Give no credit for effort. Say "I could not check this" where that is true, and why.
- Physics you state from memory is "general knowledge, to verify" unless you opened a source in this session.
  If you opened it, say which passage.
- Write in plain language. Define a term the first time you use it.
- Never write "nobody has done this". If you think something is not published, say what you searched.
- Your report will be kept in this public repository exactly as received. Put nothing private in it.

**Read first, in this order:** `CLAUDE.md`, then `WITHDRAWN.md`, then `GLOSSARY.md`, then `HYPOTHESIS.md`.

**Do not read until the part that says so:** `STATE.md`; the paragraphs marked "Ours" in
`sandbox/NOTEBOOK.md`; `sandbox/LOG.md`; anything in `docs/handoffs/` other than this file. They hold the
drafting sessions' verdicts and the earlier reviewers' findings.

## Running things

- **In a fresh clone:** Python 3.10 or later, `pip install -e ".[dev]"`. `sandbox/out/` does not exist in a
  clone (it is ignored by git), so there are no earlier outputs to compare with: run the scripts and read what
  they print. The record quotes the numbers each run gave; compare with those.
- **On the owner's laptop:** `/c/Users/emily/AppData/Local/Microsoft/WindowsApps/python.exe` with
  `PYTHONIOENCODING=utf-8` (numpy, scipy, sympy, networkx; no jax). The earlier outputs are in `sandbox/out/`,
  dated in their names. A trap there: outside `pytest`, a bare `import graphity` finds another repository's
  copy of the package. Put this repository's `src` first on `sys.path` in anything you write.
- **Tests:** `pytest tests/test_box_diagonals.py tests/test_diagonals.py` takes seconds. The whole suite takes
  about eleven minutes. There is no tests workflow on GitHub for this repository; the only runs are local.
- Most looks take seconds; a few take a minute or more. Each script's header says how it is run and gives
  its expectations, which the rules require to have been written before the run.

## Part A. Is the record faithful to her words?

Her messages are quoted in `sandbox/NOTEBOOK.md` in block quotes, under dated headings. Your range starts at
the heading that begins "23 December 2026, after the outside review, later: \"I have this mental image" and
runs to the end of the file. Everything outside the block quotes was written by an assistant. Her clear
typing slips are corrected in the quotes at her instruction; the wording is hers.

Run `git diff ab73ea2 HEAD -- HYPOTHESIS.md WITHDRAWN.md GLOSSARY.md TOY.md README.md` and, for each added
or changed line:

1. Is every statement attributed to her backed by words of hers in a block quote? List each one that is not,
   or that says more than her words do.
2. Did anything she asked as a question, or marked with "maybe", "?", "we could say" or "if", get written as a
   decision? Was any conditional answer of hers treated as unconditional, and who judged the condition?
3. Is anything of the assistant's promoted to hers, or left unlabeled? Is any reading of her words by the
   assistant presented as her meaning?
4. Do any two of her statements, as recorded, contradict each other without the record saying so? Does any
   contradict a line of `WITHDRAWN.md` or an older part of `HYPOTHESIS.md` that was not marked as changed?
   Quote both lines.
5. On 24 December she agreed to a piece of mathematics ("I agree w 10 number math"). Read what she had been
   shown before she said it (the notebook entry before, and section 7 of
   `docs/design/numbers_on_links_brief_2026-12-23.md` as it stood in commit `8b39164`). What exactly did she
   agree to? Does the record now attribute to that agreement anything she had not been shown, or anything that
   was changed afterwards?
6. Every question she asked in your range: is it answered somewhere in the record (rule 21)? List any that
   is not, and any answer you think is wrong.
7. Each objection raised against an idea of hers: was it labeled a convention, a measurement or a theory's
   structure, and is the label right? Was any idea of hers stopped, or quietly replaced, by something other
   than a measurement?

## Part B. Does each look show what its output says?

For each script: read its header (the question and the expectations), then the code, then run it or read its
output. For each, answer:

- Does the code compute what the header says it computes? Any bug?
- Is each expectation one that could have failed? Which were true by construction? Was any tolerance or
  expectation plainly fitted to the result?
- Do the stand-ins (what was built in place of her object) change the answer?
- What is the strongest reading of the output, and what is the strongest reading against it?

| Script (modes in brackets) | The question it asks |
|---|---|
| `sandbox/block_contents_look.py` | What does a block hold, and what turn does closing it ask for: one cube, a 1 x 1 x 2 body, a 2 x 2 x 2 cube? |
| `sandbox/faces_at_once_look.py` | The six faces of a cube combining at once, and in two steps: what does each leave? |
| `sandbox/light_on_box_look.py` | Light on the box diagonals: what do the steps reach, and how fast in each direction? |
| `sandbox/rulers_and_links_look.py` | Is "rulers shrinking near a mass" the same statement as "diagonals lengthening"? |
| `sandbox/compact_no_touch_look.py` | If links change length, no dots touch and the wiring stays, what do light and clocks read? |
| `sandbox/which_links_longer_look.py` | When like-colored corners draw together, which links could get longer? |
| `sandbox/longer_segment_look.py` [several] | What does a longer segment do to a wave and to a mover, when a longer link takes longer to cross? |
| `sandbox/speed_by_length_look.py` | What sets the speed of a lossless hop rule's long waves? Must two lanes be of one length to travel together? |
| `sandbox/time_by_length_checks_look.py` | Which of the record's open conflicts change when a longer link takes longer to cross? |
| `sandbox/network_of_links_look.py` | A structure in three directions, numbers on the links and one rule at every point: what travels, how fast, in which directions? |
| `sandbox/network_release_look.py` [none, `run2`, `run3`] | From a steady release, what level stands at a distance, and what passes through a link there? |
| `sandbox/network_slowness_look.py` [none, `two`, `fall2 A`, `fall2 B02`, `fall2 B04`, `fall2 C`] | With some links slower to cross, what do a wave and a mover do? |
| `sandbox/network_strain_look.py` | Does the web's moving-in show to a wave in the structure? |
| `sandbox/network_still_patterns_look.py` [none, `box`] | What are the patterns that do not travel? |
| `sandbox/network_loop_look.py` [none, `run2`, `run3`] | Run in one piece: a release, a standing level, slower crossing, a mover. Does the mover fall, and by how much? |
| `sandbox/network_bending_look.py` [none, `run2`, `run3`] | Light passing the release: which way does it turn, and by how much? |
| `sandbox/network_arrow_look.py`, `network_hand_look.py` [none, `through`], `network_hand_block_look.py` | Can an arrow across each link give the structure's light a handedness? |
| `sandbox/network_hand_mover_look.py`, `network_hand_fall_look.py` | Is there a mover in the arrow rule, and does it fall? |
| `sandbox/network_ring_backturn_look.py` | Does a ring of flow hold when links differ in crossing time and there is a back-turn? |
| `sandbox/network_squeeze_look.py` [none, `run2` to `run5`] | A squeeze across each link, as a rule for a wave of the measured kind: what does it carry, and how does its speed depend on direction? |
| `sandbox/field_and_wave_math_look.py` [none, `run2`] | Do the relations of the brief's section 7 hold as algebra? |
| `sandbox/box_lane_delay_look.py` | For the same stretched links, how does light's delay on the box-diagonal lane compare with the body-diagonal lane? |
| `src/graphity/box_diagonals.py` with `tests/test_box_diagonals.py` | Light's shortest path over box-diagonal steps, with lengths derived from the cube edges. Compare `src/graphity/diagonals.py`, which it is modeled on. |

Five of these deserve the most care, because later reasoning leans on them:

1. **`network_of_links_look.py` and `network_release_look.py`.** The record says this structure's rule is a
   published one and names the paper (`docs/reading/notes/2026-12-23_prior_work_network_of_delay_lines.md`).
   Is it the same rule? Rule 2 of this repository says a published number is matched before anything on that
   code is interpreted: was one matched, and which? Is the coefficient of the standing level derived or read
   off the run? Does "the same in every direction" survive farther out, a longer run, a source of another
   shape? In `run3`, which of the three expectations test anything?
2. **`speed_by_length_look.py`.** It states a limit on the speed of the long waves of any lossless hop rule,
   on any lane. Is that a theorem? Under what assumptions? Prove it, or give a rule that beats it.
3. **`field_and_wave_math_look.py` and section 7 of the brief.** This is the mathematics the owner agreed to
   on 24 December, so treat it as the center of the review (Part C).
4. **`src/graphity/box_diagonals.py`, its tests, and `box_lane_delay_look.py`.** Is the geometry right: the 24
   steps, which box a step crosses, the box's sides, wraparound? Would each test fail if the code were wrong
   in the way it guards against? One expectation of the delay look failed. What sets the size it found?
5. **`network_squeeze_look.py`, runs 4 and 5.** They add a second set of steps with a weight. How was the
   weight's value chosen, and what is left of the result if it is taken as a free knob?

## Part C. The mathematics she agreed to

Read section 7 of `docs/design/numbers_on_links_brief_2026-12-23.md` and row D9 of the box at its head. The
section says it is a published rule for weak gravity written in the owner's objects: ten numbers at a point,
one wave rule, and a list of consequences. Passages marked "corrected after the audit" were changed on
24 December after a same-family audit; judge the text as it now stands, and say separately whether each
correction is itself right.

1. Derive each relation yourself, from a source you open or from first principles, and say for each:
   right; wrong (give the right form); or dependent on a convention (say which, and whether the text states
   it). Check signs and factors of two. The relations: a link's length share from the stretch table; a link's
   crossing time from its length share, the clock's share and a one-way number; what feeds each of the ten
   numbers; the field of a still mass; the pull; the two halves of light's bending; the far wave from a
   changing source; which patterns a free-floating thing can read from a passing wave; the tidal table.
2. The section states a convention about how points are labeled, and lists what does not depend on it. Is
   that list right and complete? Is anything elsewhere in the section, or in `HYPOTHESIS.md`, still stated as
   a fact that holds only in one labeling?
3. The owner's objects are links of a lattice: six face diagonals through a point, each shared with a
   neighboring point. Is "ten numbers at a point, written on the links through it" a sound mapping? Can six
   face-diagonal lengths at every point be chosen freely, or do shared links and closure tie them together?
   Does the mapping lose or add anything against the published rule?
4. The section cites three papers as read: arXiv:0903.0338 (Sathyaprakash and Schutz), arXiv:1709.09660
   (GW170814) and arXiv:1403.7377 (Will). If you can open them, check each quotation and each number against
   the text, and whether the passage supports the sentence it is attached to. If you cannot, say so.
5. The section answers three questions of hers with "what observations say". For each: is the observation
   described correctly, and does it bear on the question as she asked it?
6. She said that a field stands round a mass and that "when the mass changes that forms the wave". What does
   the published rule say about each half? Does the record tell her so plainly?
7. Is the published rule named here the nearest published model to her picture as `HYPOTHESIS.md` now states
   it? Name any nearer one. What in her picture does this rule leave unexplained that she might take it to
   explain?
8. The record says the rule is "taken, not derived" from her picture of collapsing cubes. Is that kept to
   everywhere, or does some sentence in `HYPOTHESIS.md`, `STATE.md` or the brief let it read as following
   from her picture, or as supported by the looks?
9. Read `WITHDRAWN.md`, section 5 (gravity). Does the adopted mathematics bring back anything on it, openly or
   in other words? Quote the line.

## Part D. The reasoning between the looks, and the earlier reviewers

Now read the "Ours" paragraphs of the notebook entries in your range, the lines added to `sandbox/LOG.md` and
`STATE.md` since the first review (`git diff ab73ea2 HEAD -- sandbox/LOG.md STATE.md`), and the three
prior-work notes `docs/reading/notes/2026-12-23_prior_work_*.md`.

1. List every place where a look's output was stretched into a statement about her hypothesis that the look
   does not support.
2. For each claim marked "general knowledge, to verify": is it right? Give a source if you can open one.
3. The three prior-work notes each end in a "found" or "not found". Is each search adequate for what it
   concludes (rule 15)? Name any published model nearer than the ones found, for the structure of numbers on
   links with one rule at every point, for the arrow rule, and for the hop rule on the face diagonals.
4. Rule 13: is any close number in your range treated as a result without the checks that rule asks for?
5. What is the single cheapest calculation that could show the current picture wrong? Say what it would
   compute and what result would count against the picture.

Last, read `docs/handoffs/AUDIT_2026-12-23.md` and `docs/handoffs/AUDIT_2026-12-24.md` (two audits of this
range by a model of the drafting family, each with the drafting session's response), and
`docs/handoffs/REVIEW_OF_AUDIT_2026-12-24.md` (an outside check of the second audit, with a response). For each of their
findings, say: agree; disagree, and why; or could not check. Then say what both missed. If you also read
`REVIEW_REPORT_2026-12-23.md` and its response, say whether anything it found has come back in your range.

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
