# Handoff to a reviewer: the two days of 22 and 23 December 2026

You are a fresh, read-only reviewer. You have not seen the conversation in which this work was done, and that
is the point. Your job is to find what is wrong, overstated or unsupported. You are given questions, not
answers. Where the record states a verdict ("held", "failed", "reproduced"), do not take it: read the script
and its output and reach your own.

**Rules for you.** Change no file. Run no git command that changes anything (`git status` and `git diff` are
fine). You may run the scripts listed below; they write only under `sandbox/out/`, which is not tracked. Give
no credit for effort. Say "I could not check this" where that is true. Physics you state from memory is
"general knowledge, to verify" unless you opened a source. Write in plain language; the owner is a software
engineer, not a physicist.

**Read first, in this order:** `CLAUDE.md` (the rules of this repository), then `WITHDRAWN.md`, then
`GLOSSARY.md`. Do not read `STATE.md` or the "Ours" parts of `sandbox/NOTEBOOK.md` until Part C tells you to.

**Python.** `/c/Users/emily/AppData/Local/Microsoft/WindowsApps/python.exe` with `PYTHONIOENCODING=utf-8`
(numpy, scipy, sympy). Two scripts need jax, which that Python lacks: make a throwaway environment outside the
repository if you want to run them.

## Part A. Is the record faithful to her words?

Her messages of both days are quoted verbatim in `sandbox/NOTEBOOK.md`, in block quotes, under headings dated
22 and 23 December 2026 (from the heading "22 December 2026: gravity on the diagonals" to the end of the file).
Everything outside the block quotes in those entries was written by an assistant.

Run `git diff -- HYPOTHESIS.md WITHDRAWN.md GLOSSARY.md TOY.md` and, for each added line:

1. Is every statement attributed to her backed by words of hers in a block quote? List each one that is not,
   or that says more than her words do.
2. Did anything she asked as a question, or marked with "maybe" or "?", get written as a decision?
3. Is anything of the assistant's promoted to hers, or left unlabeled?
4. Do any two of her statements, as recorded, contradict each other without the record saying so? Does any
   contradict a line of `WITHDRAWN.md` or an older part of `HYPOTHESIS.md`? Quote both lines.
5. `WITHDRAWN.md` gained lines. Is each one withdrawn by her words, or by a measurement after arithmetic, as
   the rules require? Was anything withdrawn on an assistant's say-so?
6. The glossary now stars five of her words. Is the "published meaning" given for each one right?
7. Every question she asked on those two days: is it answered somewhere in the record (rule 21)? List any
   that is not.

## Part B. Does each look show what its output says?

For each script: read its docstring (the question and the expectations), then the code, then its output file
under `sandbox/out/`. Re-run the quick ones. For each, answer:

- Does the code compute what the docstring says it computes? Any bug?
- Is each expectation one that could have failed? Was any made true by construction?
- Do the stand-ins (what was built in place of her object) change the answer?
- Is the tolerance for "held" reasonable, and was it fixed before the run as far as you can tell?
- What is the strongest reading of the output, and what is the strongest reading against it?

| Script | The question it asks |
|---|---|
| `sandbox/handoff_checks_look.py` | Do seven countable claims of the chat handoff (`docs/handoffs/HANDOFF_2026-12-22_gravity_on_the_diagonals.md`) come out? |
| `sandbox/gravity_looks_2026-12-22/*.py` (ten, as received from a chat session) | What does each of these actually test: the owner's rule, or only the tool that reads it? |
| `sandbox/hop_formula_look.py` | How does a mover's fall rate depend on its turn-back angle? |
| `sandbox/carrier_kind_look.py` | Which sets of links at a point of the cubic web can hold a general small change of lengths, and can one number a point hold a stretch-one-way, squeeze-the-other wave? |
| `sandbox/collapse_rings_look.py` (two runs) | With points removed round a mass, what do hop counts and link lengths read? Is the reader sound? |
| `sandbox/face_rule_search_look.py` (needs jax) | Is there a one-speed hop rule on the face diagonals with 4, 6 or 8 numbers a point? What does "none found" weigh? |
| `sandbox/flat_space_flow_look.py` | In the published flat-space form of a mass's field, how fast must space be taken away at each distance? |
| `sandbox/light_on_kinks_look.py` | Do many small turns at cell walls add up to the smooth bending of light, and how large must the cells' numbers be to give 1.75 arcseconds? |
| `sandbox/steady_release_look.py` (two settings: none, and `0.25`) | From a source releasing at a steady rate on the face web, what level stands at distance d, and how does a change arrive? |
| `sandbox/half_curl_screw_look.py` | How fast does a four-step screw of face diagonals climb, against light's published lattice rule, under two timing rules? |
| `sandbox/moving_beat_look.py` | Does the hop rule slow a moving thing's beat by the accepted amount? |
| `sandbox/net_removal_look.py` | In Einstein's space at a moment of rest, where does the net missing angle sit? |
| `sandbox/d4_regge_static_look.py` with `d4_regge_complex.py`, `d4_regge_action.py` (needs jax; long) | Does Regge's action on the D4 lattice with a resting mass give Newton's strength and the standard bend of space for long waves? Which of the source paper's numbers does it match and which not? |

Three of these deserve the most care, because later reasoning leans on them:

1. `d4_regge_static_look.py`. It was written and run by one session and is 646 lines. It claims to reproduce
   one headline number of an unreviewed preprint and to fail to reproduce a table of it. Check the
   triangulation, the action, the second variation, the gauge handling and the definition of the two numbers
   it reads. Is the reproduced limit forced by anything other than the lattice (for example by how the source
   is normalized)? Is the failed table a matter of convention, and can you find the convention?
2. `light_on_kinks_look.py`. Its three cases set a number per cell and bend the ray by Snell's law. Is the
   mapping from "a ring's growth short by k m/d for each step" to "cell number 1 + k m/d" right? Is case A
   anything more than a tautology?
3. `steady_release_look.py`. Is the stated speed (2 times the square root of k) right for this lattice? Is the
   k = 0.25 setting stable beyond 100 ticks? Does "one speed in three directions" survive a sharper change
   than the 12-tick ramp?

## Part C. The reasoning between the looks

Now read the "Ours" parts of the notebook entries of 22 and 23 December, the two reading notes
(`docs/reading/notes/regge_light_paths_2026-12-23.md`, `docs/reading/notes/kulkarni_d4_2026-12-23.md`) and the
22 and 23 December sections of `STATE.md`. For each claim there that is marked "general knowledge, to verify",
say whether it is right, with a source if you can open one. Then:

1. List every place where a look's output was stretched into a statement about her hypothesis that the look
   does not support.
2. List every objection that was raised against an idea of hers. For each: was it labeled a convention, a
   measurement or a theory's structure, and is the label right? Was any idea stopped by something other than a
   measurement?
3. The record names several "nearest published models". For each, is it the nearest, and is it described
   correctly?
4. Is anything on `WITHDRAWN.md` being proposed again, openly or in other words?
5. What is the single cheapest calculation that could show the current picture wrong? Say what it would
   compute and what result would count against the picture.

## What to hand back

One report, in this order: (1) errors you are sure of, each with file and line; (2) things that are probably
wrong; (3) statements you could not check and why; (4) the three most important things the owner should know,
in plain words; (5) what you would run next. Then a last section: what in this handoff itself was unclear or
seemed to steer you.
