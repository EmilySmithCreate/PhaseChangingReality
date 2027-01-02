# Handoff to an outside reviewer (Codex): the tape picture and the particle's loop, 28 to 30 December 2026

You are a fresh, read-only reviewer from a different model family than the one that drafted this work. You
have not seen the conversations in which it was done, and that is the point. Your job is to find what is
wrong, overstated or unsupported. You are given questions, not answers. Where the record states a verdict
("held", "failed", "exact", "never", "smallest", "the right sign", "all taken"), do not take it: work it out
yourself, or read the code and its output, and reach your own.

**What this repository is.** The working copy of the owner's hypothesis about emergent spacetime, and of a toy
model it is tested on. The owner is a software engineer, not a physicist. The hypothesis is hers; the code,
the tests and the writing were drafted by an AI assistant (Claude) in conversation with her. She wants errors
found quickly and stated plainly. "This is already published" is good news to her, not bad.

**What she asked for.** On 30 December 2026 she asked for one document to be reviewed,
`docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md`, and for a handoff to you for an independent review.
That your review also takes in the work under that document is the drafting session's choice of scope, not
her words. That document is a handoff
from the session on her laptop to a second AI session (her "chat session", which keeps a page about the
hypothesis that is not in this repository). It reports three days of work on one subject: a particle as a
closed loop of tape on a lattice, and what such a loop would have to give for an electron, a muon, a proton
and a neutron. Do not open it yet; Part E says when.

**What was reviewed before, and what is yours.** The last outside review covered the commits up to `6fc490a`
(27 December). Yours is the tape picture: the commits `09d0ff8`, `a1171e7`, `52611d9`, `3983037` and
`9368d38` (28 and 29 December), **and a batch that is not committed**: eleven changed files and about twenty
new ones on the laptop's disk, held back at the owner's word. `git log --oneline 15c4a9b..HEAD` shows the
commits; `git status --short` and `git diff HEAD` show the rest. If your copy has no
`sandbox/arrangement_by_makeup_look.py`, stop and say so: you are in a clone, and the batch is not on GitHub.
The four commits `bbffaef` to `15c4a9b` (27 December) are on other subjects and have had no outside review;
if time is left at the end, say what in them most needs one.

**Nothing registered is in your range.** No file under `src/`, `tests/`, `configs/`, `scripts/` or `results/`
changed, and neither did `PREREGISTRATION.md`, `RESULTS.md` or `ASSUMPTIONS.md`. Everything is a "sandbox
look": a script in `sandbox/` with no registration, which by the repository's rule 16 "can kill but not
crown". Part of your job is to say whether the record keeps to that.

**Three kinds of writer meet in your range.** The laptop session. The chat session, whose handoff of 28
December arrived as a file on its own branch and was joined at the merge commit `3983037`. And "fresh
readers": read-only sessions of the drafting family (another model of it), whose audits are
`docs/handoffs/AUDIT_2026-12-28.md`, `AUDIT_2026-12-29.md` and `AUDIT_2026-12-30.md` (the last holds three
readers' reports, one after another, each with the response to it). None of them is from outside the
family. Dates are UTC.

## Rules for you

- **Change no file in the repository.** No edits, no new files, no formatting, no "small fixes". Run no git
  command that changes anything (`git status`, `git log`, `git diff`, `git show` are fine). Do not commit,
  push, open or comment on a pull request. Your report is your final message; keep scratch files outside the
  repository.
- **`CLAUDE.md` is this repository's rule file; read it as you would an `AGENTS.md`.** Its rules about
  capturing her words, the notebook, registration and committing bind the sessions that do the work, not you.
  The rules you are checking the record against are its numbered ones, above all 1, 3, 7, 10, 11, 13, 14, 15,
  16, 17, 19, 20, 21, 22 and 23, and its section "Things that come in two opposite kinds".
- **The looks named in Part C may be run in place.** Each prints to the screen and writes no file. Keep what
  they print outside the repository. Do not run any `sandbox/*_drawing.py`: those overwrite the pictures in
  `sandbox/drawings/`.
- **One count is held out and must stay uncounted.** The owner has not yet given her prediction for how often
  rings holding 7 to 14 coils (42 to 84 tight turns; the words are defined below) come close to themselves,
  which the record calls "pinching". By her instruction ("Keep rings 7 to 14 unread.") nobody has counted it.
  Do not count close approaches, contacts or crossings for rings of 42 tight turns or more, with the
  repository's code or your own, and do not raise the limit in `part_b` of `sandbox/energy_ledger_look.py`
  (as it stands it reads 3 to 6 coils, which is fine). Whether rings of those sizes *close* is not held out.
- Do not open `results/ashley-run-outputs-2026-11-07/`. It is not part of this review.
- If you search the web, search for the physics only. Put no name, path, quotation or other text from this
  repository into a query.
- Give no credit for effort. Say "I could not check this" where that is true, and why.
- Physics you state from memory is "general knowledge, to verify" unless you opened a source in this session.
  If you opened it, say which passage.
- Write in plain language. Define a term the first time you use it.
- Never write "nobody has done this". If you think something is not published, say what you searched.
- Your report will be kept in this public repository exactly as received. Put nothing private in it.

## Running things

- **Where.** In the owner's working copy on her laptop, or a full copy of that folder. A fresh clone lacks the
  uncommitted batch, and it lacks `sandbox/out/`, where the kept outputs are (that folder is not tracked).
- **Python.** `/c/Users/emily/AppData/Local/Microsoft/WindowsApps/python.exe`, with `PYTHONIOENCODING=utf-8`,
  and with `-B` so that no cache folders are written (numpy, scipy, sympy, networkx; no jax). Run from the
  repository's top folder, for example `python -B sandbox/coil_hand_look.py`. The looks import one another
  from `sandbox/`.
- **Time.** Most looks take seconds. `sandbox/tape_rings_look.py` takes about three minutes (`quick`: under
  one); `sandbox/energy_ledger_look.py census families` a few minutes; the ring searches a few minutes each.
- **Kept outputs.** `sandbox/out/<script>_runN.txt`. Where several runs are kept, the script's header or
  `sandbox/LOG.md` says what changed between them. Read a script before you read what it printed.
- **Tests.** Nothing under `src/` or `tests/` changed in your range. The suite last ran before commit
  `9368d38` (1629 passed, 74 skipped, 1 expected failure; about eleven minutes). You need not run it. There
  is no tests workflow on GitHub for this repository.

## The lattice, as defined

Parts A and B are done **before you open any file of the repository other than this one**. Part A needs only
these definitions and code of your own. They are given here as the scripts' headers give them; whether the
scripts keep to them is a question for Part C.

- **Points and steps.** Points are the whole-number points of space. A point is **black or white** by
  whether x + y + z is even or odd. A **step** is one of the 24 vectors (±2, ±1, ±1), the entries in any
  order: the long diagonal of a 1 × 1 × 2 box.
- **Turns.** A cube has four corner lines ("poles"): (1, 1, 1), (1, −1, −1), (−1, 1, −1), (−1, −1, 1). After
  a step v, the next step is v turned a third of a turn, either way, about one of the four poles. That gives
  eight next steps. Straight on and straight back are not among them.
- **Kinds of turn**, by the dot product of the step with the pole n it turns about: |v·n| = 4 is a **tight
  turn**; 2 is a **wide bend** (the code says "loose"); 0 is a **fold** (the code says "flat").
- **Hand.** The hand of a tight turn or a wide bend is the sign of v·n times the sense of the turn about n
  (+1 for a turn of +120 degrees by the right-hand rule). The record calls +1 right-handed. A fold has no
  hand.
- **Loop**, or ring: a closed run of steps that comes back to its first point and visits no point twice.
- **Corner**: a fold or a wide bend. **Stretch**: a run of tight turns of one hand between two corners.
  **Coil**: as the record counts it, six tight turns. **Zigzag**: a tight turn of one hand followed at once
  by a tight turn of the other, with no corner between.
- **The tape.** A strip is carried along the steps. At each turn it is folded plainly: its frame is carried
  from step a to step b by the least rotation that takes a to b. Round a loop the frame comes back turned
  about the first step by some angle. The loop **closes as tape** when that angle is a whole number of
  thirds of a turn. (The owner's rule: the tape's end may be twisted only in thirds.)

## Part A. Blind: the lattice, from its definitions

Write your answers down before you go on. In Part E you will set them beside the record's. If by then you
have seen one of the record's answers, say so beside yours. For every search, say exactly what was searched
and where it stopped; for every "never" or "always", say whether you have a proof or a search. Nothing here
needs a ring of more than 36 tight turns.

1. From one step, how many of the eight next steps are tight turns, wide bends and folds, and of which
   hand? Is it the same from every step?
2. For each kind of turn, set the plain fold beside carrying the strip rigidly through the third of a turn
   about the pole. By what angle about the new step do the two differ? Give exact cosines if you can.
3. Carried rigidly through every turn, how does the strip come back round a closed run of steps? From that
   and question 2: for a loop with given numbers of tight turns and wide bends of each hand, by what angle
   does the plainly folded strip come back? Which loops close as tape?
4. Can a loop whose tight turns are all of one hand close as tape, at any size? Give a proof or a smallest
   example. Would the answer change if the tape's end could be twisted in quarters, fifths or any other
   whole-number part of a turn in place of thirds?
5. Setting the tape aside: do loops with all their tight turns of one hand close in space, with four, five
   and six corners? How many, to what size, counted how?
6. Can a loop with exactly three corners hold a tight turn? Give the reason for every length and either
   hand, or the smallest example.
7. A run of tight turns of one hand: what curve is it? How many steps make one turn of it, how far does it
   move and along what line, and how many unit cubes does one turn pass through? How much of a turn can one
   unit cube hold?
8. What shape is a zigzag? At a fold, what is the angle between the line the tape was winding along and the
   line it winds along next?
9. Count the loops of up to 12 steps that close as tape and hold at least one tight turn. How many of them
   hold a zigzag? State how you count. (The record counts loops whose first step is (2, 1, 1), two being the
   same loop if one is the other started at a different place.)
10. Loops with exactly four corners, all folds: the hands of the four stretches, at every size you reach.
11. Loops with exactly five corners, three folds and two wide bends, that close as tape: at which numbers of
    tight turns up to 34 do they exist, and how many at each (say what you count as the same ring)? For each
    ring: how far apart are the three folds; where do the two wide bends sit among the folds, along the tape
    and in space; which two of the five corners are closest?
12. Loops with exactly six corners, all folds, up to 36 tight turns: does each hold three stretches of one
    hand? Are those three ever at the corners of an equal-sided triangle, or equally spaced along the tape?
13. Is there a loop with three stretches of one hand, of equal length, whose middles sit at the corners of
    an equal-sided triangle? What is the smallest number of corners for which one exists: when the whole
    loop is asked to be one piece laid down three times round a pole, and when nothing is asked of it?
14. What does a mirror do to the hand of every tight turn, and to black and white? What does moving a whole
    loop one unit along an axis do to each? Can the two points a step joins differ in color? Is a turn the
    record calls right-handed a right-handed spiral?

## Part B. Blind: arithmetic on measured numbers

Still before opening the repository. Take each measured number from a source you open (the Particle Data
Group's tables for masses, radii and mean lives) and say which.

1. Three point charges of 2/3, 2/3 and −1/3 sit at the corners of a triangle and carry equal weight. About
   the middle of the weight, what is the charge-weighted mean of the squared distances (the "mean-square
   charge radius"), in terms of the triangle's sides? The same for charges of −1/3, −1/3 and 2/3 at the same
   corners. What do the two give with the three at equal distances; with two unlike charges at one point and
   the third elsewhere; with the two like charges at one point? Now take the proton's measured charge radius
   and the neutron's measured mean-square charge radius. If a neutron is a proton with the charges
   exchanged, what do the two numbers fix about the triangle, and what do they leave free? What changes if
   the weight is not at the charges, for instance spread evenly round a ring the charges sit on?
2. From sources you open: what is the published account of the neutron's negative mean-square charge radius?
   Is reading it as "where the charges sit" agreed (look up the Foldy term and what has been argued about
   it)? What do published three-quark pictures, and quark and diquark pictures, say about which quarks sit
   closer together in a proton, and in the delta of the same quark content?
3. Two charges of 2/3 one femtometer apart: the electric force between them, in GeV for each femtometer.
   Set it beside the published pull between quarks at about that distance (find a value and its source), and
   beside the gravity between them.
4. A loop's energy is a steady pull times its size plus a term that falls as one over its size. At the size
   where it rests, what share of the energy is each term? The same for a term that falls as one over the
   size squared.
5. For a proton, Planck's constant over mass times the speed of light, in femtometers, in both the plain and
   the "reduced" form. By the same rule, what mass goes with a width of 0.8407 fm? Work out radius times
   mass for the proton, the charged pion and the charged kaon from measured radii. If you were told that a
   simple fraction of the proton's mass gives its measured radius by this rule, what would you ask before
   calling that a result?
6. Gravity acting on a matter wave: derive the shift of the wave for a neutron in the experiment of Colella,
   Overhauser and Werner (1975), and work one published row from a source you open. How close do
   measurements come to theory, and in which direction do the most careful ones miss? Is "the shift is the
   particle's inner ticking times the difference between two clocks" an agreed reading, or argued over?
7. A proton's measured lower bound on its lifetime, a free neutron's mean life and a muon's, each as a count
   of the particle's own "ticks" (mass times the speed of light squared, over Planck's constant).
8. The Planck length against a proton's radius. Which published rule says "one to a box", how is the box
   measured, and for which particles is it measured to hold and not to hold?
9. In the published three-quark model with a spin force between quarks: is there a relation between the
   neutron's mean-square charge radius, the gap between the delta and the proton, and the spacing of the
   model's levels? State it from a source you open (N. Isgur, arXiv:hep-ph/9812243, and the papers it
   cites), and work it out for measured numbers.

## Now read

In this order: `CLAUDE.md`, `WITHDRAWN.md`, `GLOSSARY.md`, `HYPOTHESIS.md`.

**Do not read until the part that says so:** `STATE.md`; `sandbox/LOG.md`; the paragraphs marked "ours" in
`sandbox/NOTEBOOK.md`; `docs/design/energy_ledger_brief_2026-12-29.md`; anything in `docs/handoffs/` other
than this file; and anything under `sandbox/out/` before you have read the script that printed it. They hold
the drafting sessions' verdicts and the earlier readers' findings.

## Part C. The looks

For each script: read its header (the question and the checks), then the code, then run it or read its kept
output. For each, answer:

- Does the code compute what the header says it computes? Any bug? Does it keep to the definitions above?
- Is each check one that could have failed? Which were true by construction? Was any tolerance or check
  plainly fitted to the result?
- The headers say which checks were "written before the first run". These files were never committed between
  runs, so git cannot show the order. Say what evidence there is (the headers, the kept runs, the notebook)
  and what it can and cannot show. Where a part was added after an earlier run had been seen, what is each
  of its checks then worth?
- Do the stand-ins (what was built in place of her object) change the answer?
- For every search: is its range stated wherever its result is used? Does any sentence say "never",
  "always", "smallest" or "none" past what was searched?
- What is the strongest reading of the output, and what is the strongest reading against it?

| Script (modes in brackets) | The question it asks |
|---|---|
| `sandbox/tape_rings_look.py` [none, `quick`] | The chat session's counts of 28 December, made again: the eight turns, every small ring, rings by corners and stretches, the closing rule, a muon's weight |
| `sandbox/energy_ledger_look.py` [none, `census`, `families`] | The weight of each part of a loop as arithmetic; six-fold rings at 3 to 6 coils; whether closing picks a count of coils |
| `sandbox/curl_each_look.py` | Her answers of 29 December as arithmetic: a curl for each quark; one rule for weights, tried on other measured particles |
| `sandbox/shape_numbers_look.py` | Three measured targets from one layout of charges on a five-cornered ring |
| `sandbox/spin_line_look.py` | Gravity inside a proton; two scales of vibration; a spin rule's link between the neutron's charge spread and the gap from proton to delta |
| `sandbox/wave_gravity_look.py` | Gravity's shift of a matter wave: the published sizes, worked again |
| `sandbox/hold_open_look.py` | What could hold a proton open against a steady pull and keep it from pinching |
| `sandbox/three_corner_why_look.py` | Why a loop with three corners holds no coil; four folds |
| `sandbox/same_hand_stretches_look.py` | Three stretches of one hand, equally spaced |
| `sandbox/coil_hand_look.py` | What a change of hand is; loops of one hand; hand against black and white |
| `sandbox/tape_closing_proof_look.py` | Whether the two hands must balance at every size |
| `sandbox/eight_corner_look.py` | A recheck of one audit finding on three equal stretches |
| `sandbox/arrangement_by_makeup_look.py` | Her line of 30 December on how three twists are arranged, against two measured radii and on the five-cornered rings |

Six deserve the most care:

1. **`tape_closing_proof_look.py`.** Its header sets out an argument in four steps. Is each step true? Is
   the fourth a proof, and of what exactly? Does it reach "for any whole-number part of a turn"? Set it
   beside your own answer to A4.
2. **`shape_numbers_look.py`.** No reader but its writer has read it through. Read every line. Which of its
   printed numbers are identities, which are fits, and which could have come out otherwise? It counts
   placements "within a tenth" of two targets: do the check rule 13 asks for.
3. **`arrangement_by_makeup_look.py`.** Set its formulas beside your answer to B1. It names three folds of a
   ring in two ways (by which are closest in space, and by where they sit along the tape): does each
   sentence in its output say which is meant, and is each right? What do its results depend on that the
   owner has not said?
4. **`same_hand_stretches_look.py` and `eight_corner_look.py`.** Set them beside your answers to A12 and
   A13. The first was run four times: what changed each time, and was any change made to get an answer?
5. **`curl_each_look.py` and `energy_ledger_look.py`.** They hold the rule that turns counts into weights.
   How many choices does the rule have, how many measured numbers does it meet, and which were used to set
   it? Which counts of coils are fits, and does the record always call them fits? Is any weight in them
   predicted rather than put in?
6. **`spin_line_look.py`.** Set its relation beside your answer to B9. It reads one number "six ways": is
   every way reported, and what would a reader conclude from the best and from the worst?

## Part D. Is the record faithful to her words?

Her messages are quoted in `sandbox/NOTEBOOK.md` in block quotes or in quotation marks, under dated headings.
Your range starts at the heading "28 December 2026: the tape picture; twist on the tape; coils as mirror
pairs; no corner without twist; the muon's ring and its decay (hers, chat)" and runs to the end of the file.
Everything outside her quoted words was written by an assistant. Her clear typing slips are corrected in the
quotes at her instruction, and each entry gives the words as typed where a reading was needed; the wording
is hers.

Run `git diff 15c4a9b HEAD -- HYPOTHESIS.md WITHDRAWN.md GLOSSARY.md CLAUDE.md` for what is committed and
`git diff HEAD -- HYPOTHESIS.md WITHDRAWN.md GLOSSARY.md CLAUDE.md` for what is not, and for each added or
changed line:

1. Is every statement attributed to her backed by words of hers in the notebook? List each one that is not,
   or that says more than her words do.
2. Did anything she asked as a question, or marked with "maybe", "?", "I think" or "I could see", get written
   as a decision? Was a short answer of hers ("yes", "Yeah", "Yes, proceed", "I agree") taken to cover more
   than the thing she had just been shown? Several of those answers were to questions or statements worded
   by an assistant, some by the chat session: does the record keep the question's wording apart from hers?
3. Is anything of an assistant's promoted to hers, or left unlabeled? Is any reading of her words presented
   as her meaning? Where a word of hers was unclear and a reading was chosen ("plank", "turn acks", "resort
   to", "hands"), is the reading marked, and is another reading as likely?
4. On 30 December she said "Update docs to only focus on the newer statements". For each line moved to
   `WITHDRAWN.md`, section 4, in your range: do her newer words reverse it, in whole or only in part? Was
   anything moved that her words did not reverse? Is anything her newer words do reverse still written as
   standing in any tracked file?
5. Do any two of her statements, as recorded, contradict each other without the record saying so? Does any
   contradict a line of `WITHDRAWN.md`, an older part of `HYPOTHESIS.md`, or the list "Things that come in
   two opposite kinds" in `CLAUDE.md`, without being marked as a change? Quote both lines. The record uses
   "hand" for two things and "color" for two things: is each use clear where it stands?
6. `CLAUDE.md` changed twice in your range, each time on a "yes" of hers. Does each change say only what
   she agreed to?
7. Every question she asked in your range: is it answered somewhere in the record (rule 21)? List any that
   is not, and any answer you think is wrong.
8. Each objection raised against an idea of hers: was it labeled a convention, a measurement or a theory's
   structure, and is the label right? Was any idea of hers stopped, or quietly replaced, by something other
   than a measurement?

Now read `docs/handoffs/HANDOFF_2026-12-28_tape_picture.md`, the chat session's handoff, which lists
decisions as hers.

9. For each decision it lists: is it backed by words of hers in that file or in the notebook? Sort them
   into: her words say this; her words say less than this; no words of hers in the record. Which of them
   did the laptop session then write into `HYPOTHESIS.md` as hers?
10. Set its counts ("looks") beside your answers to Part A. Which do you reproduce?

## Part E. The handoff of 30 December, and the audits

Now read `docs/handoffs/HANDOFF_2026-12-30_to_chat_session.md`, the document the owner asked to have
reviewed. Then `STATE.md` (the entries for 28, 29 and 30 December), `sandbox/LOG.md` (the lines for those
days) and `docs/design/energy_ledger_brief_2026-12-29.md`.

1. Section 1, every row: her words against the notebook, word for word; and the column "What it is" against
   what her words say. Is anything in the lists under the table ("replace", "Not replaced", "Kept") more
   than her words carry?
2. Section 3 and every other line marked "exact": set each beside your answers to Part A. Give a table:
   the handoff's claim, your number, agree or not, and how you got yours. Is each search's range stated?
3. Section 2 and every line of arithmetic on measured numbers: set each beside your answers to Part B, the
   same way. Is each measured number the one in the tables, with its error?
4. Every number in the handoff against the kept output it comes from. List every number the outputs print
   that bears against the handoff's account and is not in it (rule 7).
5. Every "failed as written" in the handoff: was the check a fair one, and is the failure reported as
   plainly as the checks that held?
6. Section 4 concerns a page that is not in this repository. Do not try to fetch it. Say which statements
   you could not check for that reason.
7. Sections 6 to 9 and the Sources list: does the handoff say one thing in each place? Is anything stated
   as settled that section 8 lists as open? Does the file itself write as hers anything that section 9 says
   is "not to be written as hers"? For each source: open it if you can; does it say what the handoff says it
   says; and does any sentence lean on the body of a source that was read only in its abstract, an excerpt
   or its title?
8. Read as the chat session would read it, with nothing else to go on: what would it get wrong, what could
   it not act on, and what is missing?
9. Does the handoff agree with `HYPOTHESIS.md`, `STATE.md`, `WITHDRAWN.md`, `GLOSSARY.md` and the brief, fact
   by fact (rule 17: one fact, one home)? Quote each pair of lines that disagree.

Last, read `docs/handoffs/AUDIT_2026-12-28.md`, `AUDIT_2026-12-29.md` and `AUDIT_2026-12-30.md`, the fresh
readers' reports with the responses to them.

10. For each finding the response says was taken: is it corrected in the record as it stands now? Did any
    response correct too far, or write the reader's wording in as fact without checking it?
11. Has anything those audits found come back later in your range, in the same words or in others?
12. What did those audits miss that you found? What does that say about what a reader of the drafting
    family can and cannot be relied on to catch?

## Part F. The picture against physics

1. For each element of the picture as `HYPOTHESIS.md` now has it (a tape that closes with its end turned
   only in thirds; coil of two hands; folds and wide bends; a curl for each quark and none in an electron;
   twist in thirds; a steady pull; a push between coils and twists that "is not electricity"; one coil to a
   box; arrangements of three twists that differ by quark type): name the nearest published model, from a
   source you open, and say what measurement the element must face that the record does not list. Label
   each objection a convention, a measurement or a theory's structure.
2. Rule 13: list every close number in your range (a computed number set beside a measured one). For each:
   was it derived independently, was the input's error carried through, were the neighbors tried, and were
   the other simple combinations that would match counted?
3. The owner's bar, in her words of 29 December: "for us is right on the money or no success." Is there any
   number in your range that the picture gives without its having been put in? If not, what is the shortest
   path to one, and what would have to be decided first?
4. On 29 December she asked for tests that would "clearly define the energies associated with each component
   and their interactions, especially to determine if there is a factor at play we have not identified, an
   identified factor has an emergent or combinatorial effect, or we mis-described an effect". Having read
   the brief and the looks: which of the three has the work so far shown, where, and how surely? What is
   the next test you would run for each?
5. What is the single cheapest calculation that could show the current picture of a particle wrong? Say
   what it would compute and what result would count against the picture.

## What to hand back

One report, in this order:

1. Errors you are sure of, each with file and line, the quoted text, and how you checked.
2. Things that are probably wrong.
3. Statements you could not check, and why.
4. Your answers to Parts A and B, as you wrote them down before reading, with the tables of Part E.
5. The three most important things the owner should know, in plain words a software engineer can act on.
6. What you would run next, cheapest first.
7. What in this handoff itself was unclear, or seemed to steer you toward an answer.

Label each physics statement of your own as one of: exact (you computed it); published (you opened the
source); general knowledge, to verify; or your interpretation.
