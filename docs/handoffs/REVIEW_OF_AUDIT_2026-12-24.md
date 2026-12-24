# An outside reviewer's check of the audit of 24 December 2026, as received, with our response

**What this is.** On 24 December 2026 the owner asked for a handoff for an outside reviewer of another model
family (`REVIEW_HANDOFF_2026-12-24.md`) and then pasted the report below into the working session. The paste
does not name its author. It is a check of the day's audit (`AUDIT_2026-12-24.md`) and of the corrections
made after it (commit `3c785ba`); it says itself that it is **not** the separate blind review the handoff
asks for, which is still to run. It is below exactly as received (its links are as pasted and do not resolve
from this folder). Our response follows. Nothing here is her decision.

---

## The report, as received

I reviewed [the December 24 audit](docs/handoffs/AUDIT_2026-12-24.md) and its corrections in commit 3c785ba. The numerical results reproduce, but four issues remain.
What the audit missed
1. Shared links present a mathematical problem. If two neighboring points share a link, its length and crossing times must agree at both ends. L1's formula would then force both points to have the same clock slowdown. Applied across the connected web, that eliminates the clock gradient responsible for gravity. I checked this algebraically. The current representation needs a rule distinguishing local readings from whole-link values.
2. The coordinate correction is still inaccurate. [Section 7, line 384 (line 384)](docs/design/numbers_on_links_brief_2026-12-23.md#L384) says relabeling changes four of the ten numbers. Four independent coordinate freedoms can change more than four components. I constructed a counterexample changing nine while leaving the tidal table unchanged. See Carroll, equations 6.17–6.22.
3. The conservation claim remains too strong. [Lines 454–457 (line 454)](docs/design/numbers_on_links_brief_2026-12-23.md#L454) suggest breaking the wave's side condition necessarily produces a swell. I constructed a counterexample violating that condition with zero transverse swell.
4. Motion alone does not guarantee radiation. [HYPOTHESIS.md, line 441 (line 441)](HYPOTHESIS.md#L441) still overstates this. At leading order, radiation depends on the second derivative of the mass quadrupole, with the appropriate projection. Sathyaprakash and Schutz, equations 1–2.
Verified independently
- All 14 diagonal tests passed.
- All four December 24 numerical runs reproduced their recorded results.
- The new box test caught the deliberately shifted geometry.
- The reported Cassini and Gravity Probe B measurements and GW170814 polarization comparisons check out.
My recommendation: Resolve the shared-link problem first. It directly tests whether the adopted mathematics can live on your web while preserving spatially varying gravity.

I made no repository changes. I did not rerun the full test suite or perform the separate blind outside review.

---

## Our response (24 December 2026; ours)

**The answer first.** All four findings hold. The first three were checked by number before anything was
changed (`sandbox/shared_link_look.py`, expectations written first, six of six held; its line in
`sandbox/LOG.md`). The fourth is a published formula and was checked against the review it cites. We found
nothing in the report that was wrong. Two of the four are errors we introduced this morning while correcting
after the audit, and one of those two was the audit's own wording.

| Finding | Checked how | Result | What was done |
|---|---|---|---|
| 1. A link has two ends | S1: one color's face web on an 8 x 8 x 8 torus, 256 points and 1,536 links; demand the same clock's share at both ends of every link | The only clock fields left are the constants. The reviewer is right: read exactly at both ends, the links leave no slope and no pull | The brief's section 7 has a new paragraph, "A link has two ends"; our sentence that a rule must "keep the six copies equal" is withdrawn there, in `HYPOTHESIS.md`, in the look's header and in D9 |
| 1, the way out the reviewer asks for | S2, S3: a link's numbers taken at the link's middle, a point's ten read from its twelve links, for a still and a slowly moving mass | The ten come back to a share falling as (link over distance) squared: lengths 0.77 % at 8 cube edges, a quarter of that at 16; the clock to 0.001 %; the pull read from links alone is the published one to 0.2 % at 8 | Recorded as arithmetic, ours. Not a rule on the web. The count (S4): 18 numbers a point on the links against 10; lengths six for six; crossing times twelve for four, eight to spare and unaccounted for |
| 2. "Changes four of the ten" | R1: 1,000 relabelings of a wave not along an axis | All ten numbers change in every trial; the tidal table does not (3e-15); the changes span four combinations | The convention paragraph of section 7 now says four free choices that can change all ten. The wording "four of the ten" was the audit's (its finding 6), taken over by us; our "no finding was wrong" in `AUDIT_2026-12-24.md` missed it |
| 3. "Does not cancel when they break it" | R2: a wave along z with h_ij = diag(1, -1, 0), h_00 = 0.7 | It breaks the side condition (by 0.35 w, as by hand) and has no swell across the travel. Reported beside it: it shows a stretch along the travel instead | Section 7, item 6: a wave that breaks the condition can show a swell and need not |
| 4. Motion alone | Read against arXiv:0903.0338, its equation `hjk` (h_jk = (2/r) times the second rate of change of the mass moment; read in full earlier the same day) | Right. Our "a change in how the mass is arranged or moves" was too wide | Section 7, item 6, and `HYPOTHESIS.md`: a wave needs masses that are shaken or swing round each other; steady straight motion sends none (that last example: general knowledge, to verify) |

**What we could not check.** "Carroll, equations 6.17–6.22" was not opened by us; the claim it is cited for was
checked by number (R1). The reviewer's four "verified independently" lines are its own statements; they agree
with what we ran, and we did not re-derive how it ran them. Its counterexample "changing nine" was not given;
ours changes all ten.

**What the report did not cover**, by its own last line: the full test suite, and the blind review of
`REVIEW_HANDOFF_2026-12-24.md`. Both remain owed.

**What this changes for the owner, in one paragraph.** The mathematics she agreed to still stands as
published. What changed is how it can sit on her web. A link cannot be read as carrying exactly the numbers
of the point at each of its ends, because then nothing could differ from place to place and nothing would
fall. Read at its middle, it can: the fall is then the difference between the links on one side of a point
and the links on the other. Her six lengths fit the links exactly, six numbers for six links a point. The
crossing times do not fit exactly: the links have room for twelve a point where the math uses four. And her
sentence "when the mass changes that forms the wave" is narrower in this math than we told her this morning:
not a change in the amount, and not every motion, but masses shaken or swinging round each other.

---

# Second part: the reviewer's follow-up (24 December 2026), as received, with our response

**What this is.** Later the same day the owner pasted a second message from the same reviewer, with her own
words under it: "incorporate this then commit and push". The reviewer asks that the first part above be kept
as the record of its first review; it is unchanged. The follow-up is below as received (the first line stood
above the pasted block in her message; the last line is text of the reviewer's interface; the table arrived
as tab-separated lines).

## The follow-up, as received

I'll read that file and compare it with the full blind review so I can tell you what it records and what's still outstanding.

I reviewed [REVIEW_OF_AUDIT_2026-12-24.md](docs/handoffs/REVIEW_OF_AUDIT_2026-12-24.md). It accurately records my first review and the subsequent response.

Three things now need updating in light of the completed blind review.
1. Lines 52–53 are outdated. Both the blind review and full test suite are now complete. The suite reproduced all 1,537 passes, 74 skips and one expected failure.
2. The midpoint solution remains provisional. It successfully reconstructs the tested smooth gravitational field, but the blind review demonstrated a false tidal signal under a pure coordinate change. That limits its claimed equivalence to the published mathematics.
3. "Her six lengths fit the links exactly" is too strong. The saved S1 calculation itself reports only 192 independent length fields remaining out of 1,536 under exact endpoint agreement. Matching the number of storage locations does not establish independent geometric freedom.
The missing nine-component counterexample
Lines 47–50 mention that my original counterexample was unavailable. Here it is for the record.

Using wave vector \(k=(1,2,2)\), frequency \(\omega=3\), and coordinate displacement \(\xi=(1,3,5,7)\), the calculated changes are:

| Quantity | Changes |
|---|---|
| Clock share | −3 |
| Three directional numbers | −8, −13, −19 |
| Six face-diagonal length shares | 12, 1, 15, 2, 24, 0 |
| Tidal table | Exactly zero |

Nine of the ten entries change. The physical tidal effect remains zero.

My recommendation: Preserve this document as the historical record of the initial review. Record the completed blind review separately as REVIEW_REPORT_2026-12-24.md, following the existing December 23 convention.

The blind review has been delivered in this conversation but has not been saved in the repository. I have made no file changes.

Work locallyLocal

## Our response to the follow-up (24 December 2026; ours)

Checked by a second run of the same look (`sandbox/shared_link_look.py run2`, expectations written first,
three of three held; its line in `sandbox/LOG.md`). We found nothing in the follow-up that was wrong.

| Point | Checked how | Result | What was done |
|---|---|---|---|
| 1. The blind review and the suite are done | Cannot be checked from here: the blind review was delivered in the reviewer's own conversation and has not been pasted into the working session. The suite's counts are the same as ours | Taken as the reviewer's statement | `STATE.md` says so. **`REVIEW_REPORT_2026-12-24.md` is not written**, because we do not have the report; it is owed as soon as she pastes it, as received, with a claim-by-claim response beside it |
| 2. Provisional: a false tidal signal under a relabeling | T1, our own construction since the blind review's is not with us: a pure relabeling of flat space as a wave along (1, 2, 2)/3, put on the links at their middles, read back at a point | In the published rule its tidal table is zero. Read back from the links: 1.60 %, 0.40 %, 0.10 % of a real wave's at wavelengths of 16, 32, 64 cube edges, smaller by four per doubling, as expected by hand | The brief's section 7 has "Limits of the middle-of-the-link reading"; `HYPOTHESIS.md` and `STATE.md` call the reading provisional |
| 3. "Fit the links exactly" is too strong | T2: the reading from the 1,536 link lengths of S1's torus to the 1,536 numbers at its points | 192 patterns of link lengths read as nothing at every point (one alternating pattern for each line of links; the same 192 as S1's count). The reading is not one to one | Our "six for six, none to spare" is corrected in the brief and in `HYPOTHESIS.md`; the first part above is left as it was written, with the phrase in it |
| The nine-of-ten example | T0 | Reproduced exactly: -3; -8, -13, -19; 12, 1, 15, 2, 24, 0; tidal table exactly zero. The one length that does not change is the sixth, along (0, 1, -1) | Recorded in the brief |

One note on point 3. The reviewer cites S1's 192 "under exact endpoint agreement". That is the count for the
reading we had already dropped. T2 shows the same number bears on the reading we kept: it is the number of
lines of links, and a pattern alternating along a line is invisible at every point either way.

## Later the same day

The blind review's report was saved by the owner as `REVIEW_REPORT_2026-12-24.md` in this folder. It is
answered claim by claim in `REVIEW_RESPONSE_2026-12-24.md`. The statements above that the report "is not
written" and "has not been given to us" describe the hour they were written in.
