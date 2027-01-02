# Second message for the fresh reviewer: what the drafting session concluded (send only after the first answer)

Thank you. This archive holds what the session that drafted the rules concluded on the same questions,
with its code. It was drafted by an AI assistant working with the owner. Every computation in it is a
"look": its checks were written before the run, and nobody outside that session has checked it. You were
not shown any of it before, so that your first answer would be your own.

## What is in the archive

- `RULEBOOK_UPDATE.md`: the main document. **It was written to an earlier outside reviewer, not to you.**
  That reviewer saw an older set of rules, with eight ways on instead of 24, and wrote a proposed
  rulebook of its own. Wherever the document says "you", "your rule R5" or "your worksheet", read "the
  earlier reviewer". Its section 2 answers that rulebook rule by rule.
- `earlier_reviewer/`: that reviewer's Document B (its proposed rulebook, rules R1 to R19), Document C
  (its amendments) and Document D (its request for the geometry, and a plan), each as received, and the
  drafting session's reply to Document C. None of the earlier reviewer's proposals is the owner's, and
  none was adopted as a whole. They are here so that the main document can be followed.
- `docs/handoffs/geometry_handover_2026-12-31/`: the geometry as it was handed to the earlier reviewer,
  for eight ways on. The main document's section 3 replaces parts of it; "G-4" and the like point here.
- `sandbox/`: the code and its kept outputs. Python 3.9 or later; two of the files need networkx. Run
  each from the archive's top folder, for example `python sandbox/coil_layout_look.py`.

## What to do

Keep the same labels as before: exact, published, general knowledge to verify, your interpretation; and
for objections: convention, measurement, theory's structure.

1. **Set it beside your first answer.** For each of the eight items of section 1, each part of section 3
   (3.1 to 3.9) and each of the three items of section 6, say one of: **agree** (and whether you reached
   it yourself in your first answer), **disagree** (show the arithmetic or the source), or **cannot
   check** (say why). Where a count of yours differs from ours, say whose is wrong and why. **Mind how
   each is counted.** The first message's question 2 asked for closed runs that start with the step
   (2, 1, 1). The table in 3.6 counts rings that pass along that step, each ring once however many
   times it passes along it, so a ring that holds the step twice is two closed runs. Both, from
   `sandbox/ring_counts_two_ways_look.py` (not listed in the main document's section 8; no networkx):

   | Steps | Closed runs, as question 2 asked | Can close | Can close, by tight turns, wide bends and folds alone | Rings, as in 3.6 | Can close | By those three alone |
   |---|---|---|---|---|---|---|
   | 3 | 2 | 2 | 2 | 2 | 2 | 2 |
   | 4 | 52 | 52 | 4 | 52 | 52 | 4 |
   | 5 | 730 | 60 | 0 | 692 | 58 | 0 |
   | 6 | 13,716 | 2,094 | 0 | 13,242 | 1,976 | 0 |
   | 7 | 241,850 | 9,548 | 0 | 223,760 | 8,750 | 0 |
   | 8 | 4,495,968 | 171,632 | 112 | 4,124,178 | 154,134 | 102 |
2. **The proof in 3.4.** Find the error if there is one. Step 5 is the place to press. If you proved the
   same thing another way in your first answer, say which argument is the stronger.
3. **Run the code** if you can, and say exactly what you ran and what it printed. Read at least
   `sandbox/tape24.py`: does it compute what the first message's Part 1 defines? Name any place where the
   code and the definitions part.
4. **The earlier reviewer's rulebook.** Now that you have Document B: which of its rules that the owner
   did not adopt (R2 and R12 above all) would have been the better choice, and what measurement says so?
5. **Section 7 of the main document** asks seven questions of the earlier reviewer. Answer questions 1,
   3, 4, 5, 6 and 7 yourself, where you have not already. Leave question 2 unless you want it.
6. **What was kept from you.** Did the first message leave out anything you needed, or lead you toward
   any of these conclusions? Would you have answered differently with this in hand?
7. **The three most important things the owner should know now**, in plain words a software engineer
   can act on.
