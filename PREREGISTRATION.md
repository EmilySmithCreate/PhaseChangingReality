# Pre-registration

Tests registered in this repository from 4 November 2026 on. T1 to T102 and the gates are in the archive's `PREREGISTRATION.md`; `RESULTS.md` here has one line each. Numbering continues from T103. Each section: the question, the design with sizes and seeds, the held-out size where a size claim is made (rule 14), the owner's prediction in her words (or marked inferred), ours, the verdict words, and, after the run, the Reading.

## T103. The two kinds as moves: does the number of Klein stores rise with λ? (registered 4 November 2026, before the run)

**Question.** Under her rules for the two kinds as moves (`docs/design/curl_pair_moves_2026-11-04.md`; her answers of
4 November in `sandbox/NOTEBOOK.md`), on a flat torus whose ledger holds the release 4(λ − 1) per point: how many
Klein stores stand at the freeze, and how does that number move with λ?

**Design.** `configs/t103_curl_pair_moves.json` through `scripts/run_curl_pair_moves.py`
(`graphity.curl_pair_moves`). Sides 8, 12, 16, with **24 held out** (rule 14); λ = 1.05, 1.10, 1.25, 1.50, 2.00 (ours;
paper 1's 1.25 among them); barrier B = 0, 4, 12, 21 in the toy's energy units, scanned because she gave no value
(21 is the toy's own Klein relative's wall, T102, which she has said is a different object); three replicas, seeds
in the config. Moves per sweep: make full pairs across shared links while the ledger pays 2; cancel opposite neighbours
where an empty square is beside either (light leaves, never returns); join same-sign neighbours with no room into one
store at B + 4(λ − 1) from the ledger. Freeze when a sweep changes nothing. Stand-ins ours, listed in the module's
docstring.

**Her prediction (hers, verbatim, 4 November):** "as lambda rises, we have more net dark matter in the new spacetime.
lambda is related to the number of klein bottles in the network." Scored on the store count: **RISES** if at every side
and every B the mean store count never falls from one λ to the next and is higher at 2.00 than at 1.05; **FLAT** if
it is the same at every λ within the replicas' spread; **NONE** if no store forms at any setting; **FALLS** if it is
lower at 2.00 than at 1.05 everywhere; **MIXED** otherwise. Reported at every B; no verdict depends on choosing a B.

**Ours, said so they can fail.** The net twist stays near zero at every setting (a torus has no boundary row, and her
failed pair makes one store of each sign). The store count per square at the held-out side 24 lies between half and
twice its value at side 16 at the same (λ, B). The largest connected set of stores is a look for her question of
4 November (each Klein a store, the set a knot) and carries no verdict.

**What it cannot show.** The billionth, the dark particle's mass, the store-to-dark-particle energy ratio she
predicted on 4 November (this build has λ units only), or anything about the sky.

**Reading** (4 November 2026, `results/t103_curl_pair_moves.csv`, 240 rows, every run frozen within 7 sweeps).
Verdict by the registered words: **MIXED**, and in substance none: two stores in 240 cells (side 8, λ = 1.25, B = 0,
one replica; side 24, λ = 2.00, B = 4, one replica), zero everywhere else, at every B. **Her prediction failed.** The
cause is exact, not statistical: pairs are made while the ledger can pay, so the ledger is spent on pairs before any
join is considered; a join needs B + 4(λ − 1) from the ledger, and at the freeze the ledger holds at most 0.025 per
point. What her rules do make rises with λ exactly as she said: the same-sign curls left standing with no room, the
raw material of stores, go from 0.009 per square at λ = 1.05 to 0.178 at λ = 2.00 on side 24 (0.010 to 0.187 on side
16). Ours held: the net twist is exactly zero in every cell; the books balance to the last digit in every cell. The
held-out size claim is not scorable (zero against zero). The store cluster is zero everywhere. In the form rule 11
asks for: *stores rise with λ* → failed because the store's price is paid from a ledger that pair-making empties
first → replacement **hers to give**; the candidate we name (ours) is that the store's price is held in the two curls
that join, her word of 4 November ("the binding energy held"), so a join costs the ledger nothing → the test that
tells: the same run with the join paid from the curls, registered as T104 once she decides, scored on the same words.

## T104. The store's price from gravity: do the Klein stores rise with λ now? (registered 4 November 2026, before the run)

**Question.** T103's question with the store's price in her form given after T103 (hers, verbatim, 4 November, the
notebook): "Gravity, which is one directional and doesn't get lost as it's spent but increase as it's spent to make
more dense particles"; "there is no room for photons or for mobious strips to move, so Klein bottles form".

**Design.** `configs/t104_curl_pair_moves_gravity.json` through the same runner and module, `price_from = "gravity"`:
a join costs the ledger nothing and a one-way counter grows by B + 4(λ − 1) per store (a count, not an energy, ours
as the stand-in; the toy has no gravity in this state). Every other move, the sizes (8, 12, 16; **24 held out**), the
λ list, the B list (now entering only the counter) and the replica count are T103's; fresh seeds. Rule 11: T103's
previous claim → failed because the ledger was emptied by pair-making → her replacement (the price from gravity) →
this test.

**Her prediction (hers, the same words as T103):** "as lambda rises, we have more net dark matter in the new spacetime.
lambda is related to the number of klein bottles in the network." Scored on the store count with T103's words:
**RISES** / **FLAT** / **NONE** / **FALLS** / **MIXED**, the same definitions; B cannot change the count under this
form, so one verdict.

**Ours, said so they can fail.** Stores form now, and their count per square rises with λ as the no-room same-sign
curls did in T103 (0.01 to 0.18 per square), at roughly half that density since two curls make one store. Stores of
the two signs come out equal within the replicas' spread, net twist near zero. The store count per square at the
held-out side 24 lies between half and twice its value at side 16 at the same λ. The largest connected set of stores is
a look for her knot question and carries no verdict.

**Reading** (4 November 2026, `results/t104_curl_pair_moves_gravity.csv`, 240 rows, every run frozen within 7 sweeps).
Verdict by the registered words: **MIXED**, and in substance none again: two stores in 240 cells (side 24, λ = 1.50 and
2.00, one replica each), zero everywhere else. **Her prediction failed under this form too.** The books balance to the
digit; the net twist is zero everywhere; the no-room same-sign curls rise with λ as in T103. The cause is exact and is
ours, not hers: a diagnostic at side 24, λ = 2 shows the made sheet holding 193 same-sign links with no room beside
either square, and the cancel phase, run link after link before the join phase, emptying the sheet from 528 full
squares to 90 and leaving zero no-room squares before any join is tried; one cancellation opens room for its
neighbours and the pass chains through. Rule 11: *stores rise with λ* → failed because the sequential sweep cancels
before it joins (a convention of ours, choice 6 of the design document) → replacement: room judged once on the made
state, all pairs at the same instant (hers to accept) → the test that tells: a sandbox look (`sandbox/LOG.md`, 4
November) shows stores forming and rising with λ under that clock; T105 is to be registered on her word.

## T105. Her clock: do the Klein stores rise with λ? (registered 4 November 2026, before the run)

**Question.** T104's question under her clock, decided 4 November after T104's reading ("Yes to 1"): room is judged
once on the made state, for every pair at the same instant; the pairs with room cancel into light and the same-sign
neighbours without room join into stores, each square used once, cancellations first. The store's price from gravity
(T104's form). Rule 11: T104's claim → failed because the sequential sweep cancelled link after link before joining,
ours → her clock → this test.

**Design.** `configs/t105_curl_pair_moves_her_clock.json` through the same runner and module (`clock =
"simultaneous"`). Sides 8, 12, 16, **24 held out**; the λ list, the B list (entering only the gravity counter), the
replica count as T104; fresh seeds. The sandbox look of 4 November (`sandbox/LOG.md`) ran this clock at B = 0 on sides
8, 16, 24 with other seeds; T105 is the registered run and the look does not score it.

**Her prediction (hers, the same words):** "as lambda rises, we have more net dark matter in the new spacetime. lambda
is related to the number of klein bottles in the network." Scored on the store count with T103's words: **RISES** /
**FLAT** / **NONE** / **FALLS** / **MIXED**; one verdict, since B cannot change the count.

**Ours, said so they can fail.** Stores form; none at λ = 1.05 and 1.10 and a count rising from 1.25 on, since the
ledger at the low λ cannot pack the sheet (the sandbox look); stores of the two signs equal within the replicas'
spread; net twist zero. **Held-out size 24**, written before the run: stores per square at 24 within ±30 % of the
mean at 16 at the same λ, from the look's 0.108 → 0.107 at 1.25, 0.260 → 0.232 at 1.50, 0.488 → 0.417 at 2.00 (ours;
the look's seeds differ). The largest connected set of stores is reported for her knot question, no verdict.

**Reading** (4 November 2026, `results/t105_curl_pair_moves_her_clock.csv`, 240 rows, every run frozen within 13
sweeps). Verdict: **RISES. Her prediction held.** At every side the mean store count never falls from one λ to the
next and is higher at 2.00 than at 1.05: none at 1.05 and 1.10, then per square about 0.10 at 1.25, 0.18 to 0.23 at
1.50, 0.42 to 0.48 at 2.00 (sides 8, 12, 16, 24). Stores of the two signs equal within the spread (side 24, λ = 2:
124.9 against 123.8); net twist exactly zero in every cell; the books balance to the digit. B does not change the
count (the cells at different B differ only by their seeds). **Held out, side 24:** stores per square at 24 against
16 are 0.88, 0.96 and 1.03 of the value at 1.25, 1.50 and 2.00, inside the ±30 % written before the run: the size
claim held. The largest connected set of stores (her knot question, a look): 2.5 to 4 stores at 1.25, 5 to 9 at
1.50, 21 to 38 at 2.00, so stores sit together more as λ rises; whether that is her knot is hers to read. What this
shows: under her rules and her clock, on a sheet, Klein stores form only once the release packs the sheet, and their
number rises with λ. What it does not show: the billionth, the dark particle's mass, the store-to-dark-particle
ratio, or anything about the sky (λ units only).

## T107. The seed on the boundary of the loose remnant, and the kind on each side (registered 6 November 2026, before the run)

**Question.** Her picture of 5 and 6 November: the burp's cycle leaves a loose remnant at the centre of the black
hole, lower in density than the layers round it; the next seed starts at the remnant's edge with a foot on each
side; one daughter is one foot; and the first pair made across the boundary sets the outside foot's kind, every pair
after following it. Decided 6 November (late): the curled slab is a doughnut of squares, the toy's 4 x L tube is that
doughnut unrolled, and the loose band is its inner rim. Does the seed straddle the boundary, does the outside foot
grow while the inside foot stops, are the feet joined, and does her kind rule make the two feet mirror images? The
sandbox looks of 5 and 6 November (`sandbox/LOG.md`: loose band, boundary feet, feet kind) saw all four at L = 64 and
cannot score anything (rule 16); T107 runs on fresh seeds at three lengths with the fourth held out.

**Design.** `configs/t107_boundary_feet.json` through `scripts/run_t107_boundary_feet.py`
(`graphity.loose_band`, `graphity.curl_pair_moves` with `kind_rule`). Lengths **32, 48, 64**, twenty replicas each;
**128 held out** (`configs/t107_boundary_feet_heldout.json`, run only after the numbers below are filled in from the
three). The cell is T37's (lambda 1.25, g 1.5, no cap). The band: the columns whose circular distance from the centre
column is strictly less than L/16 (3, 5, 7 and 15 columns at 32, 48, 64 and 128; the look of 5 November called the
band at 64 "8 columns" and printed "of 32 band points" for what are 28, a labelling slip, now exact), loosened by
k = 4 valid switches whose four points all lie in the band. The chain runs in blocks of ten sweeps; the escape is
the first block at which at least eight points not made to read sheet (d = 2) by the loosening do so; the feet are
read at 0, 50, 200 and 500 sweeps after the escape, the pieces counted over all sheet points. At 500 sweeps after
the escape her curl state is put on the wiring's squares and her clock run (price from gravity, B = 12, room judged
once on the made state) under her kind rule and, as the control, under the coin of T103 to T105. A square's side is
read from the circular mean of its corners' columns against the band's half width.

**Her predictions (hers by adoption, 6 November, late; the wording of the night before pasted back with "this all
seems right").** Scored at every length, each a share of the twenty replicas, and at the held-out length against the
number written below before it runs (rule 14):

1. **A foot on each side.** At 200 sweeps after the escape the seed has new sheet points on both sides of the band's
   edge in more than half of the replicas: **HOLDS** if above 0.5 at every length, **FAILS** if at or below 0.5 at any.
2. **The outside foot grows and the inside foot stops.** At 500 sweeps after the escape the outside foot is larger
   than the inside foot in more than half of the replicas, and the inside foot never exceeds the band's point count:
   **HOLDS** / **FAILS** by the same rule, the two parts scored separately.
3. **The feet are joined** (read, not scored): the share of replicas whose two feet share one connected piece of
   sheet at 500 sweeps after the escape, reported at every length.
4. **The feet are mirror images under her kind rule.** Among the replicas that made a straddling pair, the outside
   foot's net twist carries the outward kind's sign and the inside foot's the reverse in more than half: **HOLDS** /
   **FAILS**; the coin control is reported beside it and expected at chance.
5. **The size falls with length** (its own test, T108 when registered; not scored here): her formula
   (red - blue)/(red + blue + all stored energy), about one in a billion, is read at each length as
   net_twist_out / (stored_on_squares + held_in_stores) and reported, no verdict.

**Ours, said so they can fail.** From the looks at 64: a foot on each side in 0.85 to 1.00 at 200 sweeps; the
outside larger than the inside in 0.8 or more at 500 sweeps, the inside at most the band's count; joined in about
0.9 at 500 sweeps; mirror images in 0.6 to 0.75 under the rule, 0.1 to 0.25 under the coin; the size ratio about
one in fifty, falling slowly with length if at all. **Held-out length 128**, to be written here from the three
fitting lengths before it runs: the shares for 1, 2 and 4 with a range of plus or minus 0.15 round the mean of the
three, and the escape sweep's median within a factor of two of the trend.

**The held-out numbers, written 6 November 2026 from the three fitting lengths, before L = 128 ran** (by the
procedure above: the mean of the three, plus or minus 0.15, capped at 1; the escape median within a factor of two of
the trend). Fitting lengths read (`scripts/analyse_t107.py`, `results/t107_boundary_feet_*.csv`): a foot on each
side at +200: 0.75, 1.00, 1.00; the outside foot larger at +500: 0.95, 0.80, 0.60; the inside foot bounded by the
band at every length; joined at +500: 0.85, 1.00, 0.90; mirror images under her rule: 0.79, 0.76, 0.68 (of 19, 17
and 19 replicas with a straddling pair); median escape sweep 40, 20, 20; the size ratio 0.021, 0.013, 0.010. So, for
**L = 128**: a foot on each side **0.92 (0.77 to 1.00)**; the outside foot larger **0.78 (0.63 to 0.93)**; mirror
images **0.74 (0.59 to 0.89)**; the escape's median sweep **20 (10 to 40)**. *Ours, said before the run so that it
can fail:* the outside-larger share falls with length across the three (0.95, 0.80, 0.60), and the reason is in the
criterion, not the picture: the inside foot's size is bounded by the band, which grows with L (12, 20, 28 points),
while the outside foot grows at a rate per sweep, so at a fixed 500 sweeps the comparison tilts toward the inside as L
grows (a criterion that scales with N; CLAUDE.md's warning). A straight line through the three puts the share at 128
near 0.1, below the registered range; if it fails there, the failure is scored as written and the replacement
criterion (the outside foot's growth rate, or the comparison at a time that scales with L) is registered as a new
test, never read into this one. Two more notes before the run: (a) the registered control for prediction 4, "the coin
at chance", was ill-posed as written (ours): under the books the two feet's twists always sum to zero, so "opposite
signs" holds whenever either is nonzero under any rule; the proper control, stated now, is the share of replicas whose
outside foot's sign matches the outward kind among those with nonzero twist, against one half by chance; at the
fitting lengths that share is 15 of 15, 13 of 14 and 13 of 15 (41 of 44), the coin having no outward kind at all.
(b) The band is 15 columns at 128 (60 points).

**Reading** (6 November 2026, night; `results/t107_boundary_feet_feet.csv`, `_kind.csv`, and `_heldout_*.csv`,
read by `scripts/analyse_t107.py`; 80 replicas, every one escaped, the books balanced to the digit in every cell).
Verdict: **MIXED: three of the four scored predictions HOLD at every length, the held-out length included; one
failed at the held-out length as the registration said it might.**

1. *A foot on each side* at +200: 0.75, 1.00, 1.00 at 32, 48, 64; **0.85 at 128**, inside the 0.77 to 1.00 written
   before the run. **HOLDS.**
2. *The outside foot larger at +500:* 0.95, 0.80, 0.60; **0.35 at 128**, below the 0.63 to 0.93 written before the
   run. **FAILS at the held-out length.** *The inside foot bounded by the band:* at every length (its +500 median
   4, 10, 13, 22 against bands of 12, 20, 28, 60). **HOLDS.** Rule 11, the failure's form: the claim "the outside
   foot is larger than the inside at a fixed 500 sweeps" → failed because the inside foot's size is set by the
   band, which grows with L, while the outside foot grows per sweep (at 128 its median is 3 at +200 and 9 at +500,
   the inside 20 and 22), so the comparison at a fixed time tilts toward the inside as L grows, a criterion that
   scales with N, said before the run → replacement: her words "the outside foot grows and the inside foot stops"
   scored on growth, not size: the outside foot's gain from +200 to +500 against the inside's (read here, not
   scored: the outside gained more than the inside in 0.80, 0.90, 0.85, 0.70 of replicas; the inside's median gain
   0, 0, 0, +4; the outside's +42, +10, +8, +3) → new test, T109 when she gives her words, with a time that
   scales with L or the gain scored directly.
3. *Joined* at +500 (read): 0.85, 1.00, 0.90, 0.75.
4. *Mirror images under her rule* among replicas with a straddling pair: 0.79, 0.76, 0.68; **0.81 at 128** (13 of
   16), inside the 0.59 to 0.89 written before the run. **HOLDS.** The proper control, stated before the held-out
   run: the outside foot's sign matched the outward kind in 15 of 15, 13 of 14, 13 of 15 and 13 of 13 replicas
   with a nonzero twist, 54 of 57 against one half by chance; the registered "coin at chance" was ill-posed (above)
   and is not scored.
5. *The size ratio* (read): 0.021, 0.013, 0.010, 0.0088, falling with length; the escape's median sweep 40, 20, 20,
   20 (128 inside the 10 to 40 written before the run).

What this shows: on the toy's tube, the doughnut unrolled, the next escape starts at the loose remnant and its seed
straddles the remnant's edge at every length; under her kind rule the two feet come out as mirror images with the
sign set by the first pair across the boundary, at every length; the outside foot grows while the inside stays
within the remnant. What it does not show: that the outside foot is *larger* than the inside at any fixed time (it
is not, once the remnant is big), the size of the surplus (one in fifty to one in a hundred here, falling with
length, against her one in a billion), or anything about the sky.

## T108 and T109. The size of the surplus against length, and growth rather than size (registered 6 November 2026, night, before the run; her predictions *inferred*, hers to confirm on 9 November)

**Why two tests from one run.** T107's reading (6 November): her kind rule sets the sign of the surplus at every
length, and "the outside foot larger than the inside at a fixed time" failed at the held-out length because that
criterion scales with the band. Rule 11: previous claim (larger at a fixed time) → failed because the inside foot's
size is set by the band, which grows with L, while the outside foot grows per sweep → replacement (growth, T109) →
this test. And her formula for the surplus, (red − blue)/(red + blue + all stored energy), about one in a billion,
is testable in the toy only as a trend with length (T108). One run serves both: T107's runner and cell, fresh seeds,
lengths **32, 48, 64, 128**, twenty replicas each, **256 held out** (`configs/t108_t109_size_and_growth.json`,
`_heldout.json`; `scripts/run_t107_boundary_feet.py`; the reader `scripts/analyse_t108_t109.py`). The band, the
escape, the feet and the kind rule exactly as in T107. She asked on 6 November, night, that the work go on
overnight and the words wait for Monday, so the predictions below are ours, inferred from her positions and marked
so; she confirms, corrects or replaces them on 9 November, and a changed word is scored as changed only if it is
written before the held-out run is read.

**T108, the size.** Read: per length, the median of |net twist outside| over (curl left on squares + held in
stores), her ratio, under her kind rule among replicas with a straddling pair. **Her prediction (inferred):** the
ratio falls with length; the form of her 5 November answer, the boundary row's share (T97's 1/R), gives ratio = a / L.
Scored on the fitting lengths as **FALLS** (every length's median below the one before) / **NOT MONOTONE**; the
fit a / L on the four fitting lengths with its exponent reported; the **held-out 256**, written here from the four
before it runs: the median within a factor of 1.5 of a / 256, and the exponent's sign. Ours, said so it can fail:
from T107's 0.021, 0.013, 0.010, 0.0088 the fall is slower than 1/L between 64 and 128 (exponent about −0.5 there),
so the fit may read an exponent between −1 and −0.5 and the held-out point may sit above a / 256; her one in a
billion is a limit, not a number this test reaches.

**T109, growth.** Read: per length, the share of replicas in which the outside foot's gain from 200 to 500 sweeps
after the escape exceeds the inside foot's gain. **Her prediction (inferred from "the outside foot grows and the
inside foot stops"):** above one half at every length: **HOLDS** / **FAILS**; the **held-out 256** number written
from the four fitting lengths before it runs (the mean of the four, plus or minus 0.15). Ours: from T107's read
values 0.80, 0.90, 0.85, 0.70 the share at 256 is near 0.65 and may fall below the range if the outside foot's
growth slows with length as it did between 64 and 128 (median gain +8 then +3).

**The held-out numbers, written 6 November 2026, night, from the four fitting lengths, before 256 ran**
(`results/t108_t109_size_and_growth_*.csv`, read by `scripts/analyse_t108_t109.py`; 80 replicas, every one escaped,
the books balanced in every cell). Fitting lengths: T108's ratio median 0.0260, 0.0228, 0.0132, 0.0100 at 32, 48,
64, 128, falling at every step (**FALLS** on the fitting lengths); the fit a / L gives a = 0.997 with a log-log slope
of −0.73 (1/L would be −1.00). T109's share 0.85, 0.70, 0.85, **0.40**: **FAILS on the fitting lengths**, at 128,
where the inside foot's median gain from 200 to 500 sweeps was +5 against the outside's +3; the inside foot does
not stop once the band is wide (15 columns, 60 points at 128), it grows inside the loose band. So for **L = 256**,
by the procedures above: T108, the median within a factor of 1.5 of 0.997 / 256 = 0.0039, that is **0.0026 to
0.0058**, and the fitted exponent negative; T109, the mean of the four, **0.70 (0.55 to 0.85)**, which the trend
(0.40 at 128) says it will miss. *Ours, said before 256 runs:* the inside foot's growth at large lengths means
her sentence "the inside foot stops" holds only while the band is narrow; what is true at every length so far is
that the outside foot grows (median gain positive at every length) and that the inside foot stays within the
band (T107); the replacement criterion, if T109 fails held out as expected, is hers to word on 9 November (our
candidate: the outside foot's gain is positive in more than half of replicas at every length, and the inside foot
stays within the band). Rule 11's form will be written in the reading.

**Reading** (6 November 2026, night; `results/t108_t109_size_and_growth_heldout_*.csv`, twenty replicas at 256,
every one escaped, the books balanced). **T108: FALLS, and the held-out size claim held.** The ratio's median at 256
is **0.0053**, inside the 0.0026 to 0.0058 written before the run; with the fitting lengths, 0.0260, 0.0228, 0.0132,
0.0100, 0.0053 at 32, 48, 64, 128, 256, every step down; the fit over all five is about 1.0 / L with a log-log
slope near −0.8. So her ratio falls with length, by a form close to the boundary row's 1/R of her 5 November answer,
and extrapolated it reaches one in a billion only at a length of about 10⁹ links, the figure she wrote on
5 November (about 2 × 10⁹ across the inner shell's radius). What this shows: the size of the surplus in the toy is set
by the length, as the boundary row's share; what it does not show: that the real number is 10⁹, or anything about
the sky. **T109: FAILS**, at 128 among the fitting lengths and at the held-out 256 (0.15 against 0.55 to 0.85),
as the registration said before the run. Rule 11: the claim "the outside foot gains more than the inside foot
between 200 and 500 sweeps" → failed because at large lengths the inside foot grows inside the wide loose band
(its gain positive in every replica at 256, median +8) while the outside foot's growth within 500 sweeps is small
(median 0, positive in 0.45 of replicas) → replacement, hers to word on 9 November; our candidate, read here and
not scored: the inside foot stays within the band at every length (true in every replica at 256, as in T107), and
the outside foot's gain is positive at a time that scales with the length rather than at a fixed 500 sweeps → new
test on her words. Read, not scored: her kind rule held again, the outside foot's sign matching the outward kind in
16 of 16 replicas with a nonzero twist at 256 (54 of 57 in T107, 41 of 44 at this run's fitting lengths), so the
sign result of T107 now stands at every length from 32 to 256 on two independent runs.

**Her words of 7 November 2026, worded after the runs and not scored** (the notebook, verbatim): T108, option (b),
"it falls faster" (than 1/L); T109, "above one half at every length (our default), above one half, but moving
towards 1/2". Against the runs: T108's fall is slower than 1/L on the fitting lengths (slope −0.73) and about 1/L to
the held-out 256, and the rules make 1/L (the net is one unit, fixed at the straddle; the stored energy grows with
the area), so "faster" is not what the toy does; T109's share crosses one half and falls to 0.15 at 256, so the
floor is zero, not one half, at a fixed clock time. The inferred predictions above are the ones scored.
**Her confirmation, 7 November 2026, after seeing this** (the notebook, verbatim: "Confirm a for t108 and t109's
replacement"): T108's prediction is (a), the ratio falls as one over the length, which is the inferred prediction
that was scored and held; T109's replacement is the candidate above, registered as T110.

## T110. Growth at a time that scales with the length (T109's replacement; registered 7 November 2026, before the run; her words)

**Rule 11.** Previous claim (T109): the outside foot gains more than the inside foot between 200 and 500 sweeps
after the escape, at every length → failed because at large lengths the inside foot grows inside the wide loose
band while the outside foot's growth within a fixed 500 sweeps is small → replacement, confirmed by her on
7 November 2026 ("Confirm a for t108 and t109's replacement"): the inside foot stays within the band, and the
outside foot's gain is positive at a time that scales with the length → this test.

**What is exact and not scored.** "The inside foot stays within the band" is exact by the toy's definition of the
feet (the inside foot is the new sheet inside the band's columns, the outside foot the new sheet outside them), so
it cannot fail and is not a criterion; what is read beside the result, not scored, is the inside foot's size against
the band's at the window's end, and its gain over the window.

**The run.** T107's runner and cell (`scripts/run_t107_boundary_feet.py`, k = 4, λ = 1.25, g = 1.5, blocks of 10,
escape at 8 new points), fresh seeds, lengths **32, 48, 64, 128**, twenty replicas each, **256 held out**
(`configs/t110_growth_scaled_window.json`, `_heldout.json`; the reader `scripts/analyse_t110.py`). The recorded
times after the escape are T109's (0, 50, 200, 500 sweeps) multiplied by L / 32 and rounded to the block, so the
window is 200 to 500 sweeps at 32, 300 to 750 at 48, 400 to 1000 at 64, 800 to 2000 at 128 and 1600 to 4000 at 256.
The scaling by L is the plainest form of "a time that scales with the length" (ours; the outside foot grows along
the tube, whose length is L).

**Her prediction (her words of 7 November, the candidate she confirmed):** the outside foot's gain over the window is
positive in more than half of the replicas at every length: **HOLDS** / **FAILS** on the fitting lengths; the
**held-out 256** number written from the four fitting lengths before it runs (the mean of the four shares, plus or
minus 0.15), scored there alone (rule 14). Ours, said so it can fail: at the fixed window T109 read the share 0.85,
0.70, 0.85, 0.40, 0.15 and the outside foot's median gain fell with length (+41, +8, +18, +3, 0); if the outside
foot's growth is set by the sweep count and not by the length, scaling the window will not rescue it and the share
will fall again at 128 or 256.

**The held-out number, written 7 November 2026 from the four fitting lengths, before 256 ran**
(`results/t110_growth_scaled_window_feet.csv`, 80 replicas, every one escaped). The outside foot's gain over the
scaled window was positive in 0.90, 0.80, 0.75, 0.90 of replicas at 32, 48, 64, 128 (**HOLDS on the fitting
lengths**), with median gains of +29, +18, +18, +46 against the inside foot's +0, +0, +0, +4; the inside foot filled
0.33 to 0.50 of the band. So for **L = 256**, by the procedure above: the share **0.84 (0.69 to 0.99)**. *Ours, said
before 256 runs:* the scaled window restored the growth that the fixed window lost at 128 (0.40 there under T109,
0.90 here), so the outside foot's growth is set by the length, not by the sweep count; the risk at 256 is the
window's end at 4000 sweeps, if growth there is slower still.

**Reading** (7 November 2026; `results/t110_growth_scaled_window_heldout_*.csv`, twenty replicas at 256, every one
escaped, the books balanced). **HOLDS.** The outside foot's gain over the scaled window (1600 to 4000 sweeps after
the escape) was positive in **1.00** of replicas at 256 (20 of 20; median gain +141), so her claim, above one half at
every length, holds at 32, 48, 64, 128 and the held-out 256. **The written held-out range was missed on the high
side:** 0.69 to 0.99 was written and 1.00 was read, one hundredth above it, because the range came from the mean of
the fitting shares plus 0.15 and the share cannot exceed one; the size claim as written (rule 14) is therefore
scored MISSED by 0.01, and the direction of the miss is toward her claim, not away from it. Rule 11 closed: the
claim "the outside foot gains more than the inside foot between 200 and 500 sweeps" → failed because the inside foot
grows inside the wide band at a fixed clock time → replacement, hers, "the outside foot's gain is positive at a time
that scales with the length" → tested here and held at every length. Read, not scored: the inside foot also grew
over the window at 256 (median +22, filling 0.49 of the band), so "the inside foot stops" stays withdrawn; what
stands is that it is bounded by the band and the outside foot is not. Her kind rule's sign held again beside it, the
outside foot's sign matching the outward kind in 15 of 18 replicas with a nonzero twist at 256.

## T113. A steady release at one point of the face-diagonal web: how the height falls with distance, and how fast a change arrives (registered 24 December 2026, before any run; her prediction *inferred*, hers to confirm)

**The number.** T111 and T112 are cited by the handoff of 22 December from a session that is not in this
record (`STATE.md`), so this test takes T113.

**The question.** Her picture has a mass releasing dark light\* steadily on the face diagonals, a height
that falls as one over the distance, and a change that goes out at light's speed and leaves a stable field
behind it. On her web, which simple rules of spreading do both? And her swinging ropes (24 December) make
the share of slowing half the square of a rope's slope: if the slope is the ripple sent out by a vibrating
mass, how does that square fall with distance?

**What is run.** `graphity.falloff` (new; `tests/test_falloff.py`: brute force against a networkx graph for
both rules, the count of everything released, the cube's symmetry, bit-for-bit repeats; nothing in it is
random, so there are no seeds). The web's points inside a ball of radius R cube edges, empty at the start, a
source at the center switched on at tick 0. Four rules:
- *walk, turn 1* and *walk, turn 0.25*: amounts that move one link a tick and at each point forget their
  heading with that chance (the exact expected density of such walkers); what leaves the ball is gone.
- *wave, steady*: the ordinary wave rule on the web (kappa 0.2, speed root 0.8 = 0.894 cube edges a tick for
  long waves) with a source of 1 every tick.
- *wave, vibrating*: the same with a source sin(2 pi t / 12); read for the ropes' slope squared.
Radii **16, 24, 32, 48** on the laptop, **64** in the cloud, **96 held out** (rule 14). Run lengths, probe
distances and time windows are fixed in `scripts/make_t113_configs.py` and written into the 24 configs
(`configs/t113_*.json`) before any run; the runner is `scripts/run_falloff.py`, the reader
`scripts/analyse_t113.py`.

**What is read, fixed now.**
- *The falloff.* The slope of the logarithm of the height against the logarithm of the distance d, by least
  squares over the whole-number distances 4 <= d <= R/2 (walk) or 4 <= d <= R/3 (wave; beyond that the wave
  has not settled in the time run). Height: the walk's amount on a point at the last tick, divided by
  (1 - d / Re) with Re = R + 0.71 root 2 / turn, the known effect of an edge that swallows; the steady
  wave's phi averaged over the window; the vibrating wave's slope squared averaged over the window.
  **ONE OVER DISTANCE** if the slope is within 0.10 of -1; **LIKE A LAMP** if within 0.20 of -2; else
  **OTHER**.
- *The arrival.* For each probe distance, the tick at which the shell's mean first reaches half its final
  value; the slope of its logarithm against the logarithm of the distance over the probes (not read where
  there are fewer than two probes, nor for the vibrating wave). **AT A FIXED SPEED** if within 0.15 of 1;
  **SPREADS SLOWLY** if within 0.30 of 2; else **OTHER**.
- *Read beside, not scored:* d times the height against the by-hand constants (walk: 3 q / (2 pi (2 - q)),
  that is 0.477 at turn 1 and 0.0682 at turn 0.25; steady wave: 1 / (2 pi 0.8) = 0.199); the wave's
  d / t_half against 0.894; the walk's t_half D / d^2 against 1.10 (D = (2 - q) / (3 q)); the spread of the
  height round a shell.

**Her prediction (*inferred* from her words; hers to confirm).** From the story version, "a steady field of
dark light, and its height falls off as one over the distance", and from 24 December, "more mass,
contraction releases a wave of change, gravitational wave traveling at the speed of light along the face
diagonals, then an updated set flow of dark light, a field of stable strength": the rule that is hers reads
**ONE OVER DISTANCE** and **AT A FIXED SPEED**. She has not said which rule of spreading is hers.

**Ours, by hand, said so it can fail.** Both walks: ONE OVER DISTANCE and SPREADS SLOWLY (a walk that turns
spreads like heat). The steady wave: ONE OVER DISTANCE and AT A FIXED SPEED. The vibrating wave's slope
squared: LIKE A LAMP. So we expect only the steady wave's height to do both, and the rope reading in which
the share is the square of a sent-out ripple to fall too fast. Where we may be wrong: at turn 0.25 a walker
goes 5.7 cube edges between turns, so at radii 16 and 24 the walk may read OTHER on both; the wave on a
lattice rings behind its front, which may push t_half off a fixed speed at the nearest probes.

**The held-out size.** Radius 96, every rule. Its numbers, with ranges, are written below from radii 16 to
48 before the cloud runs are submitted, and the size claims are scored at 96 alone.

**What this cannot show.** Neither rule is the toy's energy and neither is her rule. A pass says a rule of
that kind does both on her web; it says nothing about why a mass would feed it, about the six lengths, or
about the wiring near a mass.

**Reading of the laptop sizes** (24 December 2026; `results/t113_*_r016.csv`, `_r024`, `_r032`, `_r048`,
sixteen runs from commit `af38e30`, every setting that was run; the walks' counts balance, released = inside
+ swallowed, to 13 digits). The words are the registered ones, by the letter.

| rule | falloff slope at 16, 24, 32, 48 | word | arrival slope at 16, 24, 32, 48 | word |
|---|---|---|---|---|
| walk, turn 1 | -1.045, -1.001, -0.997, -0.996 | ONE OVER DISTANCE at all four | 1.257, 1.342, 1.418, 1.503 | **OTHER** at all four |
| walk, turn 0.25 | -1.160, -1.113, -1.079, -1.051 | OTHER at 16 and 24, ONE OVER DISTANCE at 32 and 48 | 1.208, 1.502, 1.552, 1.612 | **OTHER** at all four |
| wave, steady | -1.012, -1.003, -0.993, -0.986 | ONE OVER DISTANCE at all four | not read (one probe), 0.847, 0.847, 0.940 | OTHER at 24 and 32, AT A FIXED SPEED at 48 |
| wave, vibrating (slope squared) | -2.294, -2.177, -2.122, -2.064 | OTHER at 16, LIKE A LAMP at 24, 32, 48 | not read | |

Read beside, not scored: d times the height 0.455, 0.463, 0.467, 0.471 (walk, turn 1; by hand 0.477); 0.0724,
0.0703, 0.0696, 0.0689 (turn 0.25; 0.0682); 0.1956, 0.1955, 0.1960, 0.1972 (steady wave; 0.199). The steady
wave's d / t_half 0.80, 0.849, 0.849, 0.858 (0.894): its half-way ticks at distances 4, 6, 8, 12, 16 are 5,
7, 9, 14, 18, each the first whole tick after d / 0.894. The walks' t_half D / d^2 0.53 to 0.70 (1.10 by
hand). A walk's change is slow in plain numbers whatever its word: at radius 48 the half-way tick at distance
16 is 413 (turn 1) and 63 (turn 0.25) against the steady wave's 18.

**Scored against what was written.**
- *Hers (inferred):* the rule that is hers reads ONE OVER DISTANCE and AT A FIXED SPEED. Of the rules tried,
  only the steady wave's height reads both, and by the letter only at radius 48 (at 24 and 32 there are three
  probes, at 4, 6 and 8, and whole ticks put the slope at 0.85). The held-out size decides.
- *Ours, the steady wave* (both words): held at 48; OTHER on arrival at 24 and 32, the miss we had flagged
  ("may push t_half off a fixed speed at the nearest probes"), for a plainer reason than the one we gave
  (whole ticks at three near probes, not ringing).
- *Ours, the vibrating wave's slope squared* (LIKE A LAMP): held at 24, 32 and 48; OTHER at 16, where there
  are two distances. The square of a sent-out ripple's slope falls as one over the distance squared.
- *Ours, the walks' falloff* (ONE OVER DISTANCE): held, with the flagged misses at turn 0.25, radii 16, 24.
- ***Ours, the walks' arrival (SPREADS SLOWLY): FAILED at all eight.*** Rule 11: previous claim, "a turning
  walk's half-way time grows as the distance squared" -> failed because, as far as one look goes, of the
  ball's edge: the registered reading takes half of the *final* height, the swallowing edge lowers the final
  height by (1 - d / Re), and half of a lower height is reached sooner the nearer the probe is to the edge;
  we corrected the falloff for the edge and did not think to correct the arrival. The exact test that tells
  "the edge" from "this walk does not spread like heat": the closed form for heat from a steady point source
  in a ball with a swallowing edge, compared probe by probe (`sandbox/walk_arrival_edge_look.py`, **run**;
  LOG). It gives each half-way time at turn 1 within 3.5 % at every probe of every radius, and at turn 0.25
  within 3 % at the three probes from distance 16 on and by up to 24 % nearer in; its slopes are 1.30, 1.39, 1.45, 1.53 (turn 1) and 1.41, 1.46, 1.50, 1.56
  (turn 0.25) against the measured rows above. The look's own third expectation, slopes within 0.05 in six
  of eight runs, **failed** (four of eight; misses of 0.053 to 0.198, the largest at turn 0.25, radius 16),
  so by the look's letter the second cause is not excluded. -> Replacement, **not promoted**: "the walk's
  half-way times are heat's in a ball with a swallowing edge, and its registered slope stays below 2 at every
  size". -> New test: the formula's numbers for radii 64 and 96, written below before those runs.

**The held-out size, radius 96: numbers and ranges, written 24 December 2026 from radii 16 to 48 before the
cloud runs are submitted** (rule 14; radius 64 runs beside it and is not held out). Each size claim is
scored at 96 alone: the number inside its range, and the word.

| rule | falloff slope at 96 | word | arrival slope at 96 | word | d times height |
|---|---|---|---|---|---|
| walk, turn 1 | -0.995 (-1.010 to -0.985) | ONE OVER DISTANCE | 1.62 (1.58 to 1.67) | OTHER | 0.474 (0.472 to 0.477) |
| walk, turn 0.25 | -1.026 (-1.040 to -1.015) | ONE OVER DISTANCE | 1.69 (1.62 to 1.76) | not called: the range holds the line at 1.70 between OTHER and SPREADS SLOWLY | 0.0684 (0.0679 to 0.0689) |
| wave, steady | -0.985 (-1.000 to -0.965) | ONE OVER DISTANCE | 0.960 (0.94 to 0.98) | AT A FIXED SPEED | 0.198 (0.196 to 0.200) |
| wave, vibrating (slope squared) | -2.03 (-2.07 to -1.99) | LIKE A LAMP | not read | | |

How each was got. Falloff slopes: the trend of the four radii (turn 0.25: its distance from -1 has gone as
2.5 / R; the steady wave's slope has risen by about 0.016 a doubling of R, which continued would give
-0.970, and we give it less than that, on no better ground than that d times the height looks to be
levelling off at its by-hand value; the range holds both; the vibrating wave's distance
from -2 has more than halved from 24 to 48). Walks' arrival: the look's formula at radius 96 (1.634 at turn
1, 1.645 at turn 0.25) moved by the measured-minus-formula gap of the largest radii (-0.03 shrinking;
+0.05). Steady wave's arrival: the pattern "the first whole tick after d / 0.894" continued to the two new
probes (27 at distance 24, 36 at distance 32), with one tick either way on those two; its d / t_half 0.867
(0.859 to 0.876). The formula's radius-64 numbers, for the record and not scored as a size claim: walks'
arrival slopes 1.573 and 1.591.

**Reading of the first five cloud runs** (24 December 2026, later; submitted 21:03 UTC from the archive
repository's commit `66ac33df`, after the numbers above were pushed in `c628727`; fetched, checked against
their configs by the archive's `scripts/accept_inbox.py`, 5 of 5 pass, and copied here unchanged:
`results/t113_wave_steady_r064`, `_r096`, `t113_wave_vib_r064`, `_r096`, `t113_walk_q025_r064`; their
`.meta.json` says commit "unknown" because the cloud's image has no git, the job names carry the hash).
**Still running:** the walk of turn 1 at 64 and both walks at 96; nothing is scored for the walks yet.

| rule, radius | falloff slope | word | arrival slope | word | beside |
|---|---|---|---|---|---|
| wave, steady, 64 | -0.988 | ONE OVER DISTANCE | 0.940 | AT A FIXED SPEED | d times height 0.1976; d / t_half 0.858 |
| **wave, steady, 96 (held out)** | **-0.991** | ONE OVER DISTANCE | **0.960** | AT A FIXED SPEED | d times height 0.1980; d / t_half 0.867 |
| wave, vibrating, 64 | -2.052 | LIKE A LAMP | not read | | |
| **wave, vibrating, 96 (held out)** | **-2.035** | LIKE A LAMP | not read | | |
| walk, turn 0.25, 64 | -1.038 | ONE OVER DISTANCE | 1.585 | OTHER | d times height 0.0686; t_half D / d^2 0.740 |

**The held-out size, scored for the two wave rules** (rule 14). Steady wave at 96: falloff -0.991, written
-0.985 with range -1.000 to -0.965: **inside**, word as written. Arrival 0.960, written 0.960 with range 0.94
to 0.98: **inside**, word as written; the half-way ticks at distances 24 and 32 are 27 and 36, the pattern
continued exactly. d times the height 0.1980 (written 0.198, 0.196 to 0.200) and d / t_half 0.867 (written
0.867, 0.859 to 0.876): inside. Vibrating wave at 96: -2.035, written -2.03 with range -2.07 to -1.99:
**inside**, word as written. So at the held-out size: on her web the plain wave rule fed steadily gives a
height that falls as one over the distance (by-hand constant 0.199, read 0.198) and a change that arrives at
a fixed speed (half-way at 0.87 cube edges a tick against the long-wave 0.894), which are the two words
inferred as hers; and the square of the slope of a ripple sent out by a vibration falls as one over the
distance squared. Said beside, not a size claim: at radius 64 the walk of turn 0.25 read arrival 1.585 where
the look's formula gave 1.591, so the +0.05 gap on which its radius-96 number (1.69) leans did not continue;
that number stands as written and may miss low.

What this does and does not show is unchanged from the registration: the wave rule is neither the toy's
energy nor her rule; nothing here says why a mass would feed it, gives the six lengths, or wires the web
near a mass.

**Reading of the sixth and seventh cloud runs** (24 December 2026, late night; a second fetch on the archive
branch, its commits `5e5d4312` and `73d2f231`; checked against their configs by `scripts/accept_inbox.py`,
2 of 2 pass, and copied here unchanged: `results/t113_walk_q100_r064`, `results/t113_walk_q025_r096`).
**Still running:** the walk of turn 1 at the held-out 96, the last of the eight.

| rule, radius | falloff slope | word | arrival slope | word | beside |
|---|---|---|---|---|---|
| walk, turn 1, 64 | -0.996 | ONE OVER DISTANCE | 1.550 | OTHER | d times height 0.4722; t_half D / d^2 0.713 |
| **walk, turn 0.25, 96 (held out)** | **-1.024** | ONE OVER DISTANCE | **1.654** | OTHER | d times height 0.0684; t_half D / d^2 0.767 |

**The held-out size, scored for the walk of turn 0.25** (rule 14). Falloff -1.024, written -1.026 with range
-1.040 to -1.015: **inside**, word as written. Arrival 1.654, written 1.69 with range 1.62 to 1.76:
**inside**, in the lower half as warned in the reading above (the +0.05 gap did not continue); no word was
called for it, and it reads OTHER. d times the height 0.0684, written 0.0684 with range 0.0679 to 0.0689:
**inside**. Said beside, not a size claim: the look's closed form for heat in a ball with a swallowing edge
(`sandbox/walk_arrival_edge_look.py`) gave arrival slopes of 1.573 (turn 1, radius 64) and 1.645 (turn 0.25,
radius 96) for sizes not then run; the runs read 1.550 and 1.654, both within 0.05. That is two more sizes
on the side of "the ball's edge is most of why the walks' arrival reads OTHER"; the look's third expectation
failed at the small sizes and this does not undo that. The walks' word SPREADS SLOWLY, ours by hand,
**failed** at these two runs as at the nine before them: eleven of eleven so far.

The cloud took 1,612 seconds for the walk of turn 1 at 64 and 2,161 for the walk of turn 0.25 at 96: 0.83
seconds a tick at radius 96, against the laptop's 1.43 on which "about seven hours" for the last run was
written. At 0.83 seconds a tick its 17,162 ticks are about four hours, so it is due about 01:00 UTC on 25
December. The closing reading and the O entry wait for it.

**Closing reading: the eighth cloud run, and the test as a whole** (25 December 2026 (UTC); a third fetch
on the archive branch, its commits `bfd743ae` and `a90a4209`; checked against its config by
`scripts/accept_inbox.py`, 1 of 1 pass, 3,368 rows; copied here unchanged: `results/t113_walk_q100_r096`;
17,162 ticks in 13,862 seconds of the cloud's clock). Every one of the 24 registered runs has now run and
is read above or here; none was dropped.

| rule, radius | falloff slope | word | arrival slope | word | beside |
|---|---|---|---|---|---|
| **walk, turn 1, 96 (held out)** | **-0.996** | ONE OVER DISTANCE | **1.617** | OTHER | d times height 0.4738; t_half D / d^2 0.761 |

**The held-out size, scored for the walk of turn 1** (rule 14). Falloff -0.9964, written -0.995 with range
-1.010 to -0.985: **inside**, word as written. Arrival 1.6166, written 1.62 with range 1.58 to 1.67:
**inside**, word as written (OTHER). d times the height 0.4738, written 0.474 with range 0.472 to 0.477:
**inside**.

**The held-out size as a whole.** Eleven numbers were written with ranges for radius 96 before the cloud
runs were submitted, and six words. All eleven landed inside their ranges and all six words read as
written: the steady wave ONE OVER DISTANCE and AT A FIXED SPEED; the vibrating wave's slope squared LIKE A
LAMP; both walks ONE OVER DISTANCE, and the walk of turn 1 OTHER on arrival (no word was called for the
arrival of the walk of turn 0.25; it reads OTHER).

**Scored against what was written, in full.**
- *Hers (inferred; confirmed by her after these readings, see the end):* the rule that is hers reads ONE OVER DISTANCE and AT A FIXED
  SPEED. Of the four rules tried, only the steady wave's height reads both, by the letter at radii 48, 64
  and the held-out 96.
- *Ours, the steady wave* (both words): held at 48, 64 and 96; OTHER on arrival at 24 and 32 (three near
  probes and whole ticks).
- *Ours, the vibrating wave's slope squared* (LIKE A LAMP): held at every radius from 24 to 96.
- *Ours, the walks' falloff* (ONE OVER DISTANCE): held at every radius but the two flagged (turn 0.25 at
  16 and 24).
- ***Ours, the walks' arrival (SPREADS SLOWLY): FAILED, twelve runs of twelve.*** The slopes run from 1.21
  to 1.65 and never reach the word's band (1.70 to 2.30). Previous claim -> failed because -> replacement
  -> new test, as written in the reading of the laptop sizes. The new test was the closed form's numbers
  for the sizes not then run: 1.573 and 1.591 at radius 64, 1.634 and 1.645 at radius 96 (turn 1, turn
  0.25). The runs read 1.550, 1.585, 1.617 and 1.654: gaps of -0.023, -0.006, -0.017 and +0.009, all four
  inside the 0.05 that the look had used as its own measure. No pass mark was registered for these four,
  so this is said and not scored. The replacement ("the walk's half-way times are heat's in a ball with a
  swallowing edge, and its registered slope stays below 2 at every size") fits every size from 48 up and
  stays **not promoted**: the look's third expectation failed at the small sizes, and a sandbox look
  cannot crown (rule 16).

**What the test shows, and what it does not** (unchanged from the registration). *Measured:* on her web of
face diagonals, a plain wave rule fed steadily at one point gives a height that falls as one over the
distance (d times the height 0.198 at radius 96 against 0.199 by hand) and a change that arrives at a fixed
speed (half-way at 0.87 cube edges a tick against the long-wave 0.894). A walk that turns gets the same
falloff, and its change takes far longer to arrive (at radius 48, distance 16: 413 and 63 ticks against the
wave's 18). The square of the slope of a ripple sent out by a vibration falls as one over the distance
squared. *Interpretation, ours and unverified:* her stable field with a change at light's speed is what a
wave rule's height does, and the swinging-rope share cannot be the square of a ripple that the mass sends
out. *Not shown:* the wave rule is neither the toy's energy nor her rule; nothing here says why a mass
would feed it, gives the six lengths, or wires the web near a mass. The O entry is O187 (`ASSUMPTIONS.md`).

**Her prediction, confirmed as hers** (25 December 2026 (UTC), in chat, told the readings above and that the
prediction was still marked *inferred*: "Yes that should be registered hypothesis."). The prediction stands
as it was written before any run: the rule that is hers reads ONE OVER DISTANCE and AT A FIXED SPEED. The
confirmation came after the readings, and is recorded as that.

**Corrected after the outside review of 27 December 2026** (its 1.14 to 1.18; the check is
`docs/handoffs/REVIEW_RESPONSE_2026-12-27.md`; nothing above is rewritten, and every registered word and
held-out number stands as scored; the reviewer reran 16 of the 24 runs and read the other 8, the walks
at 48, 64 and 96 and the waves at 96, from the saved files).

- *The square of the slope cannot carry the conclusion drawn from it.* The interpretation above says the
  swinging-rope share cannot be the square of a ripple the mass sends out. The same reading, taken from the
  saved files of the **steady** wave over the same distances, falls as -1.775, -1.974, -2.008, -2.041,
  -2.144, -2.088 at radii 16 to 96: LIKE A LAMP from 24 up, the same word as the vibrating source. A steady
  source that has just been switched on is still sending ripples out, and the reading squares the slope
  each tick before averaging. With the field averaged first the exponent at radius 32 is -4.06, and the
  still field solved outright gives -4.08: a still one-over-the-distance field has a slope squared that
  falls as one over the distance to the fourth. (Rerun here: `sandbox/review_checks_dec27_look.py`, X3.)
  So the reading measures passing ripples whether or not the source vibrates. It still counts against one
  proposal, that the slowing is the square of a freely spreading ripple's slope. It does not dispose of
  swinging links.
- *The wave's edge.* `falloff.Wave` holds the field at zero outside the ball, which sends a wave back; it
  does not swallow. The config maker's "nothing reflected at the ball's edge has come back to any probe"
  used the long-wave speed as a limit, and the lattice passes a little faster: on balls of radius 16 and
  24 the shell at distance 4 differs from tick 24, by 7.9 × 10⁻⁵ against 0.047 at tick 28 (X4; the reviewer
  wrote tick 22, with a mark it did not give). Small; not nothing. The walk does lose what leaves the ball.
- *The walk's edge correction.* "The known effect of an edge that swallows" should read: the published
  figure (0.71 of a free path) for a flat edge in the continuous problem, used here as an approximation.
  The reviewer finds that at turn 0.25 the word at radius 16 changes if the edge is put at the ball's own
  radius (-1.160 to -0.993), and that at radius 32 the fitted slope runs from -1.136 to -1.022 with the
  range of distances fitted (its numbers; not rerun by us). The large-radius falloff does not depend on it
  (turn 1 at 96: -0.9964 with the correction, -0.9925 with the edge at the radius).
- *"Fits every size from 48 up"* (the closing reading). At turn 0.25, radius 48, the edge look's own gap
  is 0.055, over the 0.05 it used. It fits the four cloud runs; the sentence should not include 48.
- *Promised and not reported:* the spread of the height round a shell. The runs saved the least and the
  greatest; the reader does not print them. At radius 96, turn 0.25, distance 8 the reviewer finds the
  spread is 3.4 times the shell's mean.
- *What the test had left to find* (the reviewer's point, accepted): both height laws were in textbooks
  beforehand. What was open was the size of the lattice's departures, the edge, the walk that keeps its
  heading, and the windows. Nothing in T113 ties the release to gravity's measured field or to a clock.
- *The number.* The line at the head says T111 and T112 are cited by the handoff of 22 December. That
  handoff cites T111 only (the reviewer; not rechecked by us line by line).

## T115. Two routes to one point under her arrow rule: do the stripes follow the slow pulse alone? (registered 26 December 2026, before any run; her prediction hers; the stand-in for the blending ours)

**The number.** T114 is taken by a draft registered at her word on 26 December in a doc outside this
repository ("From a gap in the wiring to twist"), run the same day as a look, and not yet written here (the
handoff of 26 December, job R5). This test takes T115.

**The question.** Her arrow rule (the programme page, piece 9, her decisions of 21 December; the story
version): a version's arrow turns once for each full turn of its corkscrew, the tight turn is the shortest
wave there is, and a photon is the crowd of its versions adding their arrows, so that versions slightly out
of step give a sum that rises and falls slowly, "a long, red wave". Named on that page as the first test,
"small and exact", and not run until now: send the crowd by two routes to one spot, add the arrows, square.
Do the stripes on the screen follow the slow pulse alone, as red light's do?

**The measurement it must meet.** Light of one wavelength through two slits makes stripes whose spacing
follows that wavelength, bright where the two routes differ by a whole number of wavelengths, and the
pattern keeps its form wherever the screen stands (general knowledge, to verify with a source; a
measurement, so it can stop the rule as written).

**What is run.** `graphity.two_path` (new; `tests/test_two_path.py`: a sum of arrows one spot at a time, the
whole-cycle property the readings rest on, a planted pattern read back, a repeat bit for bit; nothing is
random, so there are no seeds). Lengths in shortest waves, one shortest wave being 4 root 3 cube edges on
her lane, which sets the unit and enters no result. A version of wave number k arriving by a route of
length r carries the arrow exp(2 pi i k r); at a spot reached by routes r1 and r2 every version's arrows by
both routes are added and the total's length squared.
- *The stand-in for the blending (ours; hers to confirm).* A crowd is n versions whose wave numbers run
  evenly from 1 - 2/m to 1: none turns more tightly than the shortest wave. With n = 2, her two guitar
  strings, the sum is the tight turning inside a slow rise and fall of full period m shortest waves, sign
  included (its brightness peaks every m/2). That full period is what is called **the slow pulse** below,
  the reading most favorable to her: a standard wave of that length would give stripes at exactly that
  spacing.
- *The settings, fixed in `configs/t115_two_path_m*.json` before any run.* m = **10, 20, 40**, and **80 held
  out** (rule 14). Crowds of 1 (the control), 2 (scored), 8 and 32 (read beside). The mean of the two routes
  is 651 slow pulses plus an offset of 0, 1/16, 1/8, 3/16, 1/4 of a slow pulse: the screen moved back in
  five steps. 64 samples of the route difference for each shortest wave. The runner is
  `scripts/run_two_path.py`, the reader `scripts/analyse_t115.py`.

**What is read, fixed now.** At each mean route, the brightness as the difference of the two routes runs
over a window in which every term makes a whole number of cycles (2 slow pulses for one or two versions,
n - 1 for more). Moving across the screen changes the difference; moving the screen back changes the mean.
- *The visibility at the slow pulse's spacing*, `v_pulse`: twice the mean of brightness times the cosine at
  that spacing, over the mean brightness. A standard pattern reads 1; no stripes at that spacing reads 0; a
  pattern with dark where the standard has bright reads -1. Because every faster term makes whole cycles in
  the window, this is what is left after averaging over the stripes too fine to see.
- *Beside it:* the same at twice and at half that spacing; the largest among all spacings from a quarter of
  the slow pulse up to the window; and at the three fine spacings (the loosest version's, the tightest's,
  midway).
- *The words, for the crowd of 2, over the five offsets, at each m.* **STANDARD AT THE SLOW PULSE** if
  `v_pulse` is at least 0.98 at every offset. **DEPENDS ON DISTANCE** if the greatest and least `v_pulse`
  differ by more than 0.10. **CARRIER ONLY** if its size is under 0.02 at every offset; **WRONG SPACING** in
  that case if another slow spacing reads at least 0.50 at every offset. **MIXED** otherwise.
- *The control, read before anything else (rule 2).* One version: the standard pattern at its own
  wavelength, visibility 1 at the fine spacing and nothing at any slow one.

**Her prediction (hers, 26 December 2026, before any run).** To "whether your arrow rule will reproduce the
stripes that red light really makes in a two-slit experiment": **"Yes it will"**. In the registered words:
STANDARD AT THE SLOW PULSE at every m. She has not seen or confirmed the stand-in for the blending.

**Ours, by hand, said so it can fail.** With versions of wave numbers k_j, the brightness is the sum over
pairs (j, l) of [cos(K r1) + cos(K r2)] with K = 2 pi (k_j - k_l), plus terms that turn at the fine
spacings. So what is left at slow spacings is P(r1) + P(r2), where P(r) is the crowd's own brightness along
one route: **the two routes do not interfere at the slow spacing at all; each route's own pulses are simply
added.** For the crowd of 2 that is 4 + 4 cos(4 pi rbar / m) cos(2 pi (r1 - r2) / m), rbar the mean route:
stripes at exactly the slow pulse's spacing, with visibility cos(4 pi s) at an offset of s slow pulses. So
we expect `v_pulse` = **1, 0.7071, 0, -0.7071, -1** at the five offsets, each within 0.001, at every m: the
word **DEPENDS ON DISTANCE**. The fine spacings: 0.5, 0.5 and cos(4 pi s). For n versions the visibility at
the slow pulse's spacing is (2/n) cos(4 pi s): 0.25 and 0.0625 at offset 0 for 8 and 32, so a crowd washes
it out. In published physics the leftover does not appear, because two waves of different wavelength also
tick at different rates and the cross terms average away in time (general knowledge, to verify); her arrow
depends on the route's length only. Where we may be wrong: the algebra; and the stand-in, which is the real
risk (below).

**The held-out size.** m = 80. Written now, from the algebra, since the claim is that the reading does not
depend on how long the slow pulse is: `v_pulse` for the crowd of 2 = 1.000, 0.707, 0.000, -0.707, -1.000,
each with the range plus or minus 0.001, and the same word as at 10, 20 and 40. The size claim is scored
at 80 alone, and 80 is run only after the three smaller sizes are read.

**What this cannot show.** Given the stand-in, the outcome is arithmetic: the run checks our algebra and
our code, and of its numbers only her word against ours is a test. A reading against her prediction says
that adding the arrows of versions with slightly different turn lengths is not how her photon becomes a
long wave; it does not touch the corkscrew as the shortest wave, the arrows themselves, or any other rule
of blending she may give. A reading for her prediction would say the stand-in does it, and no more: the
geometry of a real screen, the web and the toy's energy are not in this.

**Reading** (26 December 2026; `results/t115_two_path_m010.csv`, `_m020`, `_m040`, then `_m080`, four runs
from commit `4ef0246`, every setting that was run; under a second each). The first ran on a clean tree; the
other three are marked dirty in their meta files only because the earlier runs' result files, listed there,
were not yet committed, and no code differed. The words are the registered ones, by the letter.

*The control first.* One version: visibility 1.00000 at its own fine spacing and 0.00000 at every slow
spacing, at every m and offset. The standard two-slit pattern at the version's own wavelength is reproduced.

*The scored case, the crowd of 2.* `v_pulse` at offsets 0, 1/16, 1/8, 3/16, 1/4 of a slow pulse:

| m | `v_pulse` at the five offsets | word |
|---|---|---|
| 10 | +1.00000, +0.70711, +0.00000, -0.70711, -1.00000 | DEPENDS ON DISTANCE |
| 20 | +1.00000, +0.70711, +0.00000, -0.70711, -1.00000 | DEPENDS ON DISTANCE |
| 40 | +1.00000, +0.70711, +0.00000, -0.70711, -1.00000 | DEPENDS ON DISTANCE |
| 80, held out | +1.00000, +0.70711, +0.00000, -0.70711, -1.00000 | DEPENDS ON DISTANCE |

Nothing at twice or at half the slow pulse's spacing (0.00000). The fine spacings read 0.50000, 0.50000 and
the same cos(4 pi s) as the slow one. **Her prediction, STANDARD AT THE SLOW PULSE: failed** at every m, on
our stand-in. **Ours, DEPENDS ON DISTANCE: held.** The held-out size: every number inside its written range
(the largest miss 4 parts in 10^13), the same word.

*Read beside, not scored.* Crowds of 8 and 32 at the slow pulse's spacing: 0.25000 and 0.06250 at offset 0,
falling through 0 to -0.25000 and -0.06250, as written (2/n times the same cosine). Not written beforehand:
their largest slow pattern is at the window's own length, 7 and 31 slow pulses, reading 1.75 falling to
1.58 and 1.9375 falling to 1.9276 over the five offsets; that is each route's own train of sharp pulses,
2 (n - 1) / n at its strongest, and not a pattern between the two routes.

*What it says (ours; an interpretation, unverified by anyone outside).* In the form rule 11 asks for.
**Previous claim:** a photon's long wave is the slow rise and fall of its versions' added arrows, and that
slow pulse is what makes its stripes. **Failed because:** with arrows set by the route's length alone,
versions of different turn lengths give two routes that do not interfere at the slow spacing: what is left
after the fine stripes average away is each route's own pulses added, so the stripes are strongest at one
screen distance, gone an eighth of a slow pulse further back, and reversed a quarter back. Measured stripes
keep their form at every distance (general knowledge, to verify): a measurement, and by it this blending
rule cannot be how red light gets its wavelength. The result could not have come out otherwise once the
stand-in was fixed: it is our algebra, checked, and the real question is whether the stand-in is hers.
**Replacement:** hers to give; none is promoted. Candidates of ours, for her, each marked with what it
costs: (a) the crowd as a whole carries one arrow that turns once for each slow pulse, which is the
published rule with the corkscrew kept underneath as the shortest wave only; (b) the versions differ in a
way that does not change their arrow's turning with the route's length (a starting angle, say), which
gives no slow pulse along a route and so needs another source for the long wave; (c) a rule in which
versions also turn at different rates as the ticks pass, the published reason the leftover is not seen,
which brings time into the arrow. **The test that would tell them apart:** this same test, with the
replacement in place of the stand-in; it passes only if `v_pulse` is 1 at every distance. Not run: no
replacement has been given.

*Asked of her, once.* Whether the stand-in (turn lengths spread from the shortest wave up, her two guitar
strings read literally) is what she means by versions out of step; if it is not, what differs between two
versions of one photon.

**Corrected after the outside review of 27 December 2026** (its 1.3 to 1.6 and 2.3;
`docs/handoffs/REVIEW_RESPONSE_2026-12-27.md`; nothing above is rewritten; the word stands at all four
sizes, and the reviewer reran all four configs to rounding).

- *The measurement was misstated* (above, "The measurement it must meet": "the pattern keeps its form
  wherever the screen stands"). Published (the reviewer's sources: OpenStax, University Physics, 3.1;
  Milster's coherence notes; not opened by us, to verify): for two narrow openings a apart and a far screen
  at distance D, bright stripes sit where the routes differ by a whole number of wavelengths, and their
  spacing on the screen is about wavelength × D / a. Move the screen twice as far and the spacing doubles.
  What keeps its form is the rule about whole wavelengths of route difference. For two nearby wavelengths
  of equal strength, measured over a time long against their beat, the fine stripes fade, vanish and come
  back as the route difference grows.
- *"The screen moved back"* in this test changes the mean of the two routes and leaves their difference to
  be swept on its own. A real screen changes both together, and the brightness reaching it.
- *"The largest miss 4 parts in 10^13"* is against the exact cosine. Against the written 0.707 the miss is
  0.000107 (inside the written 0.001; checked, X7). The pass is unchanged.
- *"Turn lengths spread evenly"* (`TOY.md`, `RESULTS.md`, the module's first lines): the code spreads the
  **wave numbers** evenly, as "How it is built" above says. With two versions the ends are the same; with
  many the crowd is a different one.
- *Promised and not made:* "the same at twice and at half that spacing". At twice the spacing the reader
  returns no number when the window holds an odd count of slow cycles: forty rows, the crowds of 8 and 32.
  And the reader's WRONG SPACING looks only at the single strongest spacing at each offset, where the
  written rule asks whether any other spacing passes the mark at every offset; the saved files hold only
  the strongest, so the written rule cannot be reread from them. Neither touches the scored crowd of two.
- *The held-out 80* was settled by the algebra before it ran. It checks the code, not a claim about size.
- *Why published physics does not show the leftover* ("the cross terms average away in time"): right for
  a detector slow against the beat; too broad for a fast detector or for sources locked in step.
- *What failed.* Our stand-in for a crowd: a still set of versions, each turning at its own fixed rate
  along the route, equally weighted. We did not find, and the reviewer did not find, words of hers in this
  record for the decision of 21 December this test cites (the tight corkscrew, the two guitar strings,
  blending making the long wave). Her "Yes it will" answered whether her arrow rule will reproduce red
  light's stripes. So the scored line "her prediction: failed, on our stand-in" should be read with the
  weight on "our stand-in". The reviewer lists nine other things "out of step" could mean (its 2.3);
  only a fixed difference of rate is tested here.
- *The shortest wave.* 4 root 3 cube edges is the advance of a three-step winding that the box steps
  allow and no rule yet makes light follow (`HYPOTHESIS.md`, 23 December). In this test it is the unit
  of length and enters no result. "The corkscrew as the shortest wave is untouched" in the row of
  `RESULTS.md` says more than that.

## T116. Two openings on the web under the second arrow rule: do the stripes follow the wave's own length at every screen distance? (registered 26 December 2026, before any registered run; her prediction *inferred*, hers to confirm; the rule ours, a candidate)

**Why this test, in the form a failed prediction keeps (rule 11).** *Previous claim* (hers, 21 December,
tested as T115): versions slightly out of step add their arrows into a long wave, and that long wave makes
red light's stripes. *Failed because* (T115, on our stand-in): arrows that depend only on the length of the
route do not interfere between the two routes at any slow spacing; each route's own pulses are added, and
the stripes swap bright for dark as the screen moves back. *Her words after it* (26 December, chat; the
notebook has them in full): the versions differ "One version to the next at same place"; and to "Can the
versions that differ at one place be the routes that arrive there, each having come a different way?",
"Yes proceed". *Replacement, a candidate and ours:* the arrows ride the links and are passed on at every
point by the second arrow rule of 23 December; what differs at one place is which way each arrow came; a
long wave is a wave of the web itself. *What exact test tells the causes apart:* this one. T115's stand-in
fails by reading different numbers as the screen moves back; a wave of the web that carries light's
stripes reads the same at every distance. It has not run.

**The question.** Send one wave, by the second arrow rule, at a wall with two openings. Behind the wall, do
the two routes make the standard stripes, at the wave's own length, the same at three screen distances, on
her lane for light (the box diagonals, hers, 23 December), in two directions on the web?

**The measurement it must meet.** As T115: light of one wavelength through two slits makes stripes whose
spacing follows that wavelength, bright where the two routes differ by a whole number of wavelengths, and
the pattern keeps its form wherever the screen stands (general knowledge, to verify with a source; a
measurement).

**What is run.** `graphity.arrow_web` (new; `tests/test_arrow_web.py`, 27 tests: the table lossless on four
webs; on the cube edges the published node's pattern; long waves two crosswise waves at half a link a tick
in four directions on three webs; the slab's wiring against coordinates one point at a time; one tick against
a plain loop over points, the total kept, the same twice bit for bit; the layout the same on both sides; one
opening alone the mirror image of the other alone; a planted standard pattern read back as 1.000 at the
right length. Nothing is random, so there are no seeds). The rule is the one in `sandbox/network_hand_look.py`
(run 2), S = 2 PE + 2 PB - 1, moved into `src` unchanged; on the cube edges it is the published symmetrical
condensed node (Johns 1987; the prior-work note of 23 December).
- *The slab and the wall (ours).* The web's points in a box wrapped round, two layers thin along z, so
  everything is the same along z and the openings are slits. Every length is a fixed multiple of the wave
  length L (in cube edges): the wall 1.5 L past the sheet's front, 3 units thick; two openings each L/3
  wide, their middles 3 L apart; the wall swallows (arrows arriving at a wall point are set to nothing) and
  a border strip 2 L wide swallows smoothly so that nothing comes back round the box. A flat sheet of the
  one wave, 8 L long with ends ramped over L, its arrow along z, is sent at the wall and run for the time
  the wave takes to travel 10.3 L.
- *Two runs for each setting:* both openings open; one opening open. The other opening alone is the exact
  mirror image (tested), so it is not run.
- *The settings, fixed in `configs/t116_slits_*.json` before any registered run.*
  **Control:** the cube edges, L = 24, along a cube edge.
  **Scored:** the box web along a cube edge at L = **16, 24**, with **32 held out** (rule 14); the box web
  along a face diagonal at L = 24 (the second direction).
  **Read beside:** the face-diagonal web at L = 24 along a cube edge; the box web at L = 8 along a cube
  edge and along a face diagonal (a short wave).
  The runner is `scripts/run_arrow_web_slits.py`, the reader `scripts/analyse_t116.py`.

**What is read, fixed now.** On screens 3, 4.5 and 6 wave lengths behind the wall, at every point within
3.5 L of the middle line whose two routes differ by at most 1.5 L: the brightness with one opening open
(I1), with the other (I2), with both (I12), and from them C = (I12 - I1 - I2) / (2 root(I1 I2)), what the
two routes do together. For two waves that simply add, C is the cosine of the angle between their arrows;
the standard pattern is C = cos(2 pi (r2 - r1) / L), r1 and r2 the straight distances from the middles of
the two openings.
- *`v_wave`*: the size of the cos(2 pi (r2 - r1) / L) part of C, by a least-squares fit with a sine part
  beside it, every stretch of the route difference counted alike. The standard pattern reads 1; no stripes
  at the wave's own length reads 0; bright and dark swapped reads -1.
- *Beside it:* the sine part; the wave length between 0.8 L and 1.2 L that fits C best, over L; the
  dimmest point used over the brightest; and how far the field with both open is from the sum of the two
  with one open.
- *The words, for each setting, over the three screens.* **STANDARD AT THE WAVE'S OWN LENGTH** if `v_wave`
  is at least 0.90 at every screen and the best-fitting length is within 5 % of L at every screen.
  **DEPENDS ON DISTANCE** if the greatest and least `v_wave` differ by more than 0.10. **NO STRIPES** if
  its size is under 0.10 at every screen. **MIXED** otherwise.
- *The control, read before anything else (rule 2).* The cube edges are the published node, which carries
  Maxwell's waves; it must read STANDARD AT THE WAVE'S OWN LENGTH. If it does not, the wall, the layout or
  the reader is unsound and every other reading of this test is **VOID** until that is found.

**Her prediction (*inferred*; hers to confirm).** She gave none for this test in words of her own. Inferred
from "Yes it will" (26 December, to whether her arrow rule will reproduce the stripes red light really
makes, T115's question) and from "Yes proceed": **STANDARD AT THE WAVE'S OWN LENGTH** at every scored
setting. The rule the test runs on is ours; she has not said it is her rule for light.

**Ours, said so it can fail.** **STANDARD AT THE WAVE'S OWN LENGTH** at the control and at all four scored
settings, `v_wave` between 0.93 and 1.04 at every screen. Why: the rule adds (twice the input gives twice
the output, and two inputs give the sum of their outputs), so two routes to one point add as arrows; and
for long waves it carries crosswise waves at one speed in every direction (the looks and the audit of 23
December), so the arrows turn with the straight distance. That is a reason and not a derivation: nothing
here is worked by hand to a number. Where it can fail: (a) the speed depends on direction once the wave is
not long, so the two routes, which leave the openings at different angles, could turn at different rates
and the stripes drift or tilt; we expect that to show at L = 8 and do not know how strongly at 16; (b)
the wall is ours and sends a little back (the field with both open is within about 1 to 2 % of the sum,
not equal); (c) the openings are L/3 wide and the screens only a few wave lengths back. For the two
short-wave settings read beside we write no word: we do not know.

**The held-out size.** L = 32 on the box web along a cube edge. Its number, with a range, is written below
as a dated addition after 16 and 24 are read and before 32 runs; the claim "the reading does not get worse
as the wave gets longer" is scored at 32 alone.

**What was looked at while the code was built (said, since the sandbox does not peek at registered
results).** No run on the box web was read before this registration; four ticks at L = 24 and 32 were
timed with nothing read. Runs at L = 8, which is not a registered setting on these webs, were read while
the reader was being debugged: the cube edges along a cube edge, 0.976, 0.974, 0.976 at the three screens
(best-fitting length about 0.955 L); the face web along a cube edge, 0.941, 0.991, 1.000; the face web
along a face diagonal, **0.131, 0.718, 0.974** (22 to 40 points a screen; best-fitting length 0.80 L, 0.93 L,
1.01 L); and the face web along a face diagonal at L = 16, 1.007, 0.980, 1.016. So we registered knowing
that a short wave along the diagonal can read badly near the wall on the face web, and that the same web
at twice the length did not. The reader was changed three times during that work, each before any
registered run: the real both-open run took the place of the sum of two one-open runs (the sum is off by 1
to 2 %); the best-fitting length became the one leaving least over (the first form failed a planted
pattern); the diagonal layout's coordinates were made exactly mirror-symmetric (a test caught a rounding
difference).

**What this cannot show.** The rule adds, so that two routes interfere is close to built in: the control
checks our wall and reader, and the scored settings ask only whether her lane, with twenty-four steps of
length root 6, carries the standard stripes at these wave lengths and in these two directions. A pass says
the candidate rule does that for a wave of one length. It does not say the rule is hers, does not say what
a version is, and does not show a photon as a crowd of versions making a long wave: here the long wave is
put in. Everything is the same along z, so these are waves spreading in a plane. The wall is ours. The
toy's energy is not in this. Her decision of 21 December that every version turns tightly and blending
makes the long wave is not rescued by a pass and is hers to keep, reword or withdraw.

**The held-out number, written 26 December 2026 after the control, 16 and 24 were read and before 32 ran**
(rule 14; the commit order shows it). Read so far on the box web along a cube edge, `v_wave` at the three
screens: at L = 16, 0.9205, 1.0028, 0.9873; at L = 24, 1.0154, 0.9865, 1.0023. The farthest any of them
is from 1 falls from 0.08 at 16 to 0.015 at 24. For L = 32: **`v_wave` = 1.00 at each of the three screens,
with the range 0.97 to 1.03, the best-fitting length within 2 % of L at each, and the word STANDARD AT THE
WAVE'S OWN LENGTH.** The size claim, that the reading does not get worse as the wave gets longer, is scored
on those three numbers alone.

**Reading** (26 December 2026; `results/t116_slits_*.csv`, eight runs, every setting that was run; the control
and five more from commit `89c6731`, the second direction and the held-out size from `5a0d1c5`, after the
held-out number was committed). The first run of each commit ran on a clean tree; the others are marked dirty
in their meta files only because earlier runs' result files, listed there, were not yet committed, and no
code differed. The words are the registered ones, by the letter (`scripts/analyse_t116.py`).

*The control first.* The cube edges, the published node, L = 24: `v_wave` **1.007, 1.011, 1.003** at the
three screens, best-fitting length 0.99 L: **STANDARD AT THE WAVE'S OWN LENGTH**. The wall, the layout and
the reader reproduce the standard two-slit pattern on the published rule, so the other readings are not void.

*The scored settings, her lane (the box web).*

| setting | `v_wave` at screens 3, 4.5, 6 waves back | best-fitting length over L | word |
|---|---|---|---|
| along a cube edge, L = 16 | 0.920, 1.003, 0.987 | 0.995, 0.995, 0.998 | STANDARD AT THE WAVE'S OWN LENGTH |
| along a cube edge, L = 24 | 1.015, 0.987, 1.002 | 1.000, 0.998, 1.002 | STANDARD AT THE WAVE'S OWN LENGTH |
| along a face diagonal, L = 24 | 1.013, 0.994, 0.988 | 0.978, 0.979, 0.978 | STANDARD AT THE WAVE'S OWN LENGTH |
| along a cube edge, L = 32, held out | 0.991, 1.005, 0.992 | 1.002, 0.986, 0.995 | STANDARD AT THE WAVE'S OWN LENGTH |

**Her prediction (*inferred*, hers to confirm), STANDARD at every scored setting: held.** **Ours, the word:
held** at the control and all four. **Ours, the range 0.93 to 1.04: missed on one number of fifteen**, 0.920
at L = 16 on the nearest screen; the other fourteen are inside it. **The held-out size: held**, all three
numbers inside 0.97 to 1.03 and each best-fitting length within 2 % of L, so the reading does not get worse
as the wave gets longer (the farthest from 1: 0.08 at 16, 0.015 at 24, 0.009 at 32). The sine part is zero to
four places everywhere, as the mirror symmetry requires. The field with both open is within 0.3 to 0.9 % of
the sum of the two fields with one open at the scored settings.

*One thing the scored table shows that the word does not.* Along the face diagonal the stripes fit a wave
length **2.2 % shorter** than L, the same at all three screens, where along the cube edge they fit L to half
a percent. That is inside the registered 5 % and it is a difference by direction at 24 cube edges a wave.
One setting; not followed up.

*Read beside.* The face-diagonal web at L = 24: 1.004, 1.006, 1.003, STANDARD. The short wave on her lane,
L = 8, which is 1.15 of her shortest wave (4 root 3 cube edges): along a cube edge **MIXED**, `v_wave` 0.955,
0.966, 0.956 with the best-fitting length drifting from 0.98 L to 1.07 L as the screen moves back; along a
face diagonal **DEPENDS ON DISTANCE**, `v_wave` **0.049, 0.353, 0.568** with best-fitting lengths 0.84 L,
0.82 L, 0.91 L. At L = 8 the openings are under three cube edges wide, a screen holds 22 to 57 points, the
dimmest point used is as little as 0.25 % of the brightest, and the both-open field is up to 4.5 % from the
sum; so this says that the standard pattern is lost near the shortest wave in this layout, most of all along
the diagonal, and does not separate the rule from our wall and reader at that size. We wrote no word for
these two beforehand.

**What it says, and what it does not** (interpretation; ours, unverified). On her lane for light the
candidate rule carries a wave of 16 to 32 cube edges (2.3 to 4.6 of her shortest wave) through two openings
and gives the standard stripes at the wave's own length, the same at three screen distances and in two
directions, to a few percent. T115's failure does not recur: there the reading swapped bright for dark as
the screen moved back; here it does not move. So "the versions that differ at one place are the routes that
arrive there, their arrows passed along the links by this rule" is a replacement that survives its first
test. It is a candidate still: the rule is ours and she has not taken it as hers; the long wave is put in,
not made by a crowd of tightly turning versions, so her decision of 21 December is not rescued and is hers
to keep, reword or withdraw; and near the shortest wave the pattern is lost, which a rule for light on the
web must face if light that short exists. The rule adds, so interference was close to built in; what was
open was the web, and the web passed at long waves.

**What would tell more, not run.** (1) The direction difference of 2.2 %: the same setting at L = 16 and 32
along the face diagonal, to see whether it falls as the wave lengthens (expected from the looks of 23
December, which found the speed direction-dependent away from long waves; not written as a number). (2) A
short wave with openings and screens made larger in cube edges, to separate the rule from the wall at L = 8.
(3) The 0.920 at L = 16: one screen, the nearest; whether it is the opening's width or the web.

**Corrected after the outside review of 27 December 2026** (its 1.1, 1.2, 1.9 to 1.12, 2.4, 2.5;
`docs/handoffs/REVIEW_RESPONSE_2026-12-27.md`; nothing above is rewritten; all eight words stand, and the
reviewer reran all eight configs to rounding).

- **New, exact, and not seen by this test: along a cube's long diagonal the rule's packet stops near her
  shortest wave.** The two crosswise waves were followed from long waves down, one small step of wave
  number at a time (the reviewer's method; rerun here, `sandbox/review_checks_dec27_look.py`, X1, with
  every number the review prints coming back). Along (1, 1, 1) on the box web a packet's speed is 1.053
  cube edges a tick at a wave of 8, 0.788 at 7.2, 0.552 at 7.1, 0.313 at 7.05, zero at 7.008, and -0.868
  at 4 root 3 = 6.928: below 7.008 a packet of those waves travels backward. That is the axis the
  three-step winding goes round, the direction that gave "4 root 3" in the first place. Along a cube edge
  and a face diagonal, the two directions this test has, the packet still goes forward at 4 root 3 (0.618
  and 0.556; X2). This layout's wall cannot be set across a cube's long diagonal, so T116 could not have
  found it. It is a statement about our candidate rule, not about her lane or her winding.
- *A fault in the module that this test did not meet.* `arrow_web.forward_pair` took the two waves whose
  beat is nearest the long-wave line, which is not the same as following the wave. Along (1, 1, 1) it has
  left the followed wave by a wave length of 7.1 (it reports -1.86 where the followed wave gives +0.55).
  At all six registered box settings the two agree to 10⁻⁶ (X2), so no saved number changes. The module
  now checks its choice against the followed wave and refuses when they differ.
- *"A swallowing wall"*: it reflects. A wall with no opening, in a narrow box the same all the way across,
  sends back 2.8 %, 0.42 %, 0.49 % and 1.0 % of the sheet's squared size at wave lengths 8, 16, 24, 32
  (X8; the reviewer: 2.65, 0.415, 0.473, 0.968).
- *"The rule adds, so interference was close to built in"* says too much. If the field with both openings
  open is the sum of the two fields with one open, what the two routes do together lies between -1 and 1.
  That it is the cosine of the route difference needs the right arrows and the right travel besides; and
  opening or closing an opening changes the wall, so the both-open field need not be the sum (up to 4.5 %
  here). The reading v_wave is a fitted number, not a visibility: the saved files hold c up to 1.0895 (a
  cube edge, 8) and down to -1.0325 (a face diagonal, 8) (X6).
- *"To a few percent ... in two directions"*: the nearest screen at 16 is 8 % from 1, and two directions
  were scored at the wave of 24 only. *"Does not get worse as the wave gets longer"*: true of the
  stripes' strength (0.080, 0.015, 0.009 from 1 at 16, 24, 32), not of the best-fitting length (0.005,
  0.002, 0.014). The held-out range checked a bound at 32, not a steady improvement.
- *The trouble at 8 is not only the wall.* The reviewer opened each opening alone at 8 along the face
  diagonal and added the two fields exactly: the sum reads 0.046, 0.341, 0.585 at tick 80 where the
  both-open run reads 0.049, 0.353, 0.568, and both swing with the tick at which the screens are read
  (its table, 1.10; not rerun by us). The reader's thresholds also need care at their edges (1.05 less 1
  is not at most 0.05 in the machine's arithmetic); fixed in the reader, no saved word changes.
- *Her prediction.* It was inferred from "Yes it will", an answer to T115's question, and "Yes proceed",
  an answer to "can the versions be the routes, and if yes the next test is ...". That is leave to try the
  reading and run the test. It is thin ground for a prediction of four STANDARD words, and the result is
  best read as our candidate's, with her view of the candidate open.
- *What the reader does not report:* what the fitted cosine leaves over. A good fitted number can sit
  beside a poor pattern. Owed in any rerun, with the read time, the wall's thickness and the border varied
  (the reviewer's list, 2.5).
