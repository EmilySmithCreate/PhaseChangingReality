# Prior-work search: a closed tape's thirds of twist add to whole turns, and the braided-ribbon models

CLAUDE.md rule 15. Made on her question of 31 December 2026 (UTC), as typed: "Does the point that I bring in
match public physics? It seems pretty straightforward so I'm sure somebody else had thought of it. What
about those braided ribbon guys?" The point is the one in the draft reply to the author of the paper of
`2026-12-31_duda_one_field_chain.md`: on her lattice a closed loop with twists in thirds closes only when
they add up to whole turns, so a lone third cannot close.

**The sentences it backs**

1. "The rule itself is in print: twist plus writhe is a whole number for a closed ribbon, and the turn the
   plain folds bring the tape back by is the writhe's part of a turn." (**FOUND**; below.)
2. "We have not found in print that on paths of box diagonals the writhe is never a third or two thirds
   away from a whole number." (**NOT FOUND in a short search**; below.)

**Date of the search:** 31 December 2026 (UTC). **Who searched:** an assistant session (Claude), by web
search; and the archive's full reads of 30 October 2026 for the braided-ribbon papers.

**Labels.** [excerpt] seen in a web search summary of this day, body not opened. [archive] read in full by
an agent on 30 October 2026, with quotations (`docs/reading/notes/2026-10-30_helon_model_full_read.md` and
`2026-10-30_braid_lineage_reads.md` in the archive repository, branch `claude/particle-sector-2026-10-24`;
the mathematics taken is in this repository, `docs/design/twist_curl_relations_2026-10-30.md`). [exact]
computed here, a look. [ours] our reading, unverified.

## Where was searched

| Source | Terms used | Results looked at | Nearest hit |
|---|---|---|---|
| Web search (standard) | writhe of a self-avoiding polygon, simple cubic lattice, Janse van Rensburg, Orlandini, Sumners, Tesi, Whittington | 10 | writhe on the simple cubic lattice as an average of linking numbers with four pushed-off copies |
| Web search | Laing, Sumners, "Computing the writhe on lattices", face-centered, body-centered | 10 | arXiv:1107.2162: twelve times the writhe is whole on the body-centered lattice; irrational on the face-centered |
| Web search | writhe, polygons, lattice, "knight" or "(1,1,2)" or "box diagonal" steps | 10 | nothing on these steps; the same three lattices |
| Web search | discrete parallel transport, closed polygon, holonomy, writhe, "Discrete elastic rods" | 10 | lecture notes on discrete rods: writhe is the holonomy over a whole turn, up to whole numbers |
| Web search | Su, Schrieffer 1981, charge-density wave, commensurability 3 | 10 | Phys. Rev. Lett. 46, 738 (1981): kinks with charges in thirds |
| Web search | Standard Model group, Z6 quotient, color triality, colorless, whole charge | 10 | arXiv:1705.01853 and others: colorless states carry whole charge |
| Web search | Bilson-Thompson, Hackett, Kauffman, braided belts, arXiv:0903.1376 | 10 | the paper: three-strand belts reduce to a form without crossings |
| Earlier notes | the archive's two notes of 30 October 2026 | both | thirds from a three-fold symmetry at a point (BHKW12) |
| Web search (added later the same day) | quark charges for N colors, anomaly cancellation, "Can one see the number of colors" | 10 | arXiv:hep-ph/0105258, arXiv:hep-ph/0502008: charges ½(1/N ± 1) |
| arXiv full text, INSPIRE, Google Scholar, forward citations | not done | | |

## What is in print

**The closed ribbon's rule.** For a closed ribbon, the linking number of its two edges is its twist plus
the writhe of its center line, and the linking number is a whole number (Călugăreanu; White; Fuller's
"Decomposition of the linking number of a closed ribbon", Proc. Natl. Acad. Sci. 1978, is in the
reference list of the notes below) [excerpt]. Lecture notes on discrete rods
(https://ddg.math.uni-goettingen.de/pub/Rods_Oberwolfach) [excerpt]: "Lk = Tw + Wr", with the writhe
equal to the holonomy over a whole turn "modulo 1"; and for a polygon, "discrete parallel transport from
one edge to the next is given by rotating by the angle between consecutive edges about the normal to the
plane they span ... a discrete notion of holonomy (or writhe) for closed polygonal curves is obtained."
That rotation is the record's plain fold, and that holonomy is the record's "turn by which the plain
folds bring the tape back". The paper those notes go with: Bergou, Wardetzky, Robinson, Audoly, Grinspun,
"Discrete elastic rods", SIGGRAPH 2008 [excerpt: abstract].

*Checked here* [exact; `sandbox/turning_is_writhe_look.py`, runs 1 and 2, three checks of three held]: on
every ring of three to seven steps from one step in which no two steps touch (241,420 rings), the turn
worked from the plain folds and the writhe worked from the solid angles differ by a whole number, with one
sign throughout. A ring closes as tape exactly when its writhe is a whole number (0, 1 or 2 either way
among those found), and none is a third or two thirds off. The largest writhe at five and at six steps,
1.0000 and 1.5641, is the record's sheet of 30 October again (its E3).

**The writhe on lattices.** On the simple cubic lattice the writhe is the average of the linking numbers
with four pushed-off copies (a theorem credited to Lacher and Sumners, and Laing and Sumners), so four
times it is whole [excerpt]. On the body-centered cubic lattice "12 W_r(ω) is an integer", and on the
face-centered "the writhe of a polygon in the FCC lattice is normally an irrational number", with a
constant made from arccos 3 and π (Janse van Rensburg and Rechnitzer, "Minimal knotted polygons in cubic
lattices", arXiv:1107.2162) [excerpt]. Also: "the linking number of a lattice ribbon was recently proved
to be equal to the writhe of the centre line of the lattice ribbon" on the simple cubic lattice [excerpt;
the paper not identified].

*Checked here* [exact; `sandbox/writhe_on_corner_lines_look.py`, run 1, one check held]: with the eight
corner-to-corner lines (±1, ±1, ±1) as steps, twelve times the writhe is whole on every ring to ten steps
(160,446 rings), as published. **And a third does occur there:** 72 of the 222 rings of six steps have a
writhe a third or two thirds away from a whole number, the first being (1,1,1), (1,1,−1), (1,−1,1),
(−1,−1,−1), (−1,1,−1), (−1,−1,1) at +1/3. So on that lattice a tape can come back turned by a third, and
on her box diagonals it never does (the closing proof of this day). "A lone third cannot close" is a
property of her steps, not of lattices in general [ours].

**Thirds of charge on a closed chain.** Su and Schrieffer, "Fractionally charged excitations in
charge-density-wave systems with commensurability 3", Phys. Rev. Lett. 46, 738 (1981): kinks in a
one-third-filled chain carry fractional charge [excerpt]; a companion abstract gives ±1/3 and ±2/3 of a
charge [excerpt; its authors not confirmed]. Goldstone and Wilczek, Phys. Rev. Lett. 47, 986 (1981), is
the general statement (named by the paper of the other note of this day; not opened). That on a closed
chain the kinks must add to a whole turn of the phase, and so to a whole charge, is general knowledge, to
verify.

**Colorless means whole charge.** The Standard Model's group is taken as its three factors divided by a
group of six elements, which ties a third of charge to color: "For the colorless particles we have the
Milikan charge quantization ... but for colored particles the charge deviate from being integer by −1/3
elementary charge for quarks and by +1/3 for antiquarks" (one of arXiv:hep-ph/9905445 and
arXiv:hep-ph/9905357; the excerpt did not say which); D. Tong, "Line operators in the Standard Model",
arXiv:1705.01853 [excerpt]. Print states it as a fact about which charges exist; it does not derive it
from a ribbon closing.

**The braided-ribbon models** [archive unless marked].

- S. Bilson-Thompson, "A topological model of composite preons", arXiv:hep-ph/0503213 (2005). A particle
  is three ribbons braided. "A twist through ±2π is interpreted as an electric charge of ±e/3"; half
  twists exist only in pairs. Three twisted ribbons are an electron or positron; two twisted and one not,
  an up quark; the three places the odd ribbon can sit are the three colors; quarks must group into
  color-neutral sets of whole charge. Unresolved in his words: "the origin of spin, the origin of mass,
  and the nature of Cabbibo-mixing."
- Bilson-Thompson, Markopoulou, Smolin, "Quantum gravity and the standard model", arXiv:hep-th/0603022:
  the braids as states of a network of ribbons (general knowledge, to verify; not read).
- Bilson-Thompson, Hackett, Kauffman, Smolin, arXiv:0804.0037 (2008): every capped braid of three strands
  reduces to twists alone, a triplet (a, b, c); "The simplest choice is then that charge is 1/3(a + b +
  c)". No mass; "the states we have identified as fermions have not been shown to be either spinorial or
  fermionic". It cites no twist-and-writhe paper.
- Bilson-Thompson, Hackett, Kauffman, J. Math. Phys. 50, 113505 (2009), arXiv:0903.1376: three-strand
  belts "may be reduced to a simplified form (without crossings), classified by a triplet of real
  numbers" [excerpt].
- Bilson-Thompson, Hackett, Kauffman, Wan, "Emergent braided matter of quantum geometry", SIGMA 8 (2012)
  014, arXiv:1109.0080. In the networks with four tubes at a node, the node's three-fold symmetry makes
  "the smallest distinguishable twist π/3" and "All twists are valued in Z in units of π/3"; the
  candidate charge "naturally, rather than by hand, gives rise to charge quantization and fractional
  charges". Mass: "the number of crossings in a braid can be a candidate for its mass", conjectured.
  Spin: "we do not know yet what features of a braid correspond to" it. In the three-tube networks the
  braids "will not decay" and the scheme is "too stable".

## What came closest, and how hers differs

- **The same:** charge as a signed count of twist in thirds; an electron as three of them; three colors
  as three places; an antiparticle as every twist reversed; a closed ribbon's twist tied to its shape.
- **What they have and she does not:** a reason for the fraction. In the 2012 review the unit of twist
  comes from a three-fold symmetry at a node. In her picture twist in thirds is kept by her word and not
  derived: the closing would allow any whole-number part of a turn. The cube's corner-to-corner line is a
  three-fold line, but the tape's twist is about a box diagonal, which is not one. *Corrected later the
  same day, on her question "dont we use thirds as the 3 angles in each of 8 directions?"* (this note first
  said nothing computed ties the lattice's thirds to the twist's): on the triangle of three folds a third
  of a turn round a corner line moves the three steps round, and with the closing that forces three equal
  twists into thirds and nothing finer (exact; `sandbox/thirds_from_three_angles_look.py`, a look). On
  her 24 ways on, rings with four and six matching steps exist, where the same argument gives quarters
  and sixths, and it does not reach unequal twists. So a reason for thirds on the smallest loop, the
  same kind as the 2012 review's and in a different place; not yet a reason on every loop.
- **Print's own reason for thirds** (a search the same day, excerpts only, bodies not opened): the
  number of colors. With N colors the two lightest quarks must carry ½(1/N + 1) and ½(1/N − 1) for the
  published theory to be consistent, 2/3 and −1/3 at N = 3 (Bär and Wiese, arXiv:hep-ph/0105258; Wiese,
  arXiv:hep-ph/0502008; arXiv:2102.02542). In the look, three matching steps are always one of each
  color.
- **What she has and they do not, as far as read:** one tape on a lattice with a closing rule that can be
  computed, which forbids a lone third and makes every loop that closes carry a whole charge; in the 2005
  model a quark's braid exists on its own and whole charge comes from a separate rule for color. And
  weights, as a ladder and a fit, where they have a conjecture.
- **The specific lattice fact:** not found for steps (±2, ±1, ±1). The published facts are for the simple
  cubic, body-centered and face-centered lattices. The kind of statement is the same (the writhe's part
  of a turn is a whole-number mix of a few fixed angles); hers has three such angles.
- **Named by the first blind reviewer, 1 January 2027** (opened by it as it reports, not by us;
  `docs/handoffs/REVIEW_REPORT_2027-01-01_blind_1.md`, its question 16): Wang, Jüttler, Zheng and Liu,
  "Computation of rotation minimizing frames", ACM Transactions on Graphics (2008), DOI
  10.1145/1330511.1330513, a frame carried along a path with the least turning, which is her plain fold;
  "Topological preons from algebraic spinors", European Physical Journal C 81, 506 (2021), a later paper
  on the braided ribbons; Lam, "Special relativity at the quantum scale" (2014), for Feynman's
  checkerboard. For the gap between a pair with spin 1 and with spin 0: De Rújula, Georgi and Glashow,
  "Hadron masses in a gauge theory" (1975), abstract only.
- **Named by the same reviewer in its second answer, 1 January 2027**
  (`docs/handoffs/REVIEW_REPORT_2027-01-01_blind_1_stage_2.md`). *Opened by us this day, abstract pages
  only:* Androic and others (the Qweak experiment), "Precision measurement of the weak charge of the
  proton", Nature 557, 207-211 (2018), arXiv:1905.08283: electrons spinning the two ways along their
  motion scatter off protons differently by −226.5 ± 9.3 parts in a thousand million, as the reviewer
  quotes. The LHCb collaboration, "Observation of charge-parity symmetry breaking in baryon decays",
  arXiv:2503.16954 (2025): the title is as it says; its figure, (2.45 ± 0.46 ± 0.10) %, is not on the
  page we opened and is **not confirmed by us**. Neubert, "Heavy Quark Symmetry", Physics Reports 245,
  259-396 (1994), arXiv:hep-ph/9306320: the abstract does not state the regularity the reviewer draws
  from it (the squares of the weights of a spin-1 and a spin-0 meson with one heavy quark differ by
  nearly one amount, four times a number written λ2: general knowledge by its own label, **to verify
  in the body**). *Not opened by us:* the National Institute of Standards and Technology's account of
  the 1957 experiment on mirror symmetry; Landau, "On the conservation laws for weak interactions"
  (1957), of which it reached the abstract.

## Verdict

Sentence 1: **FOUND.** Her closing rule is the published rule for a closed ribbon, in its published
discrete form. Sentence 2: **NOT FOUND in a short search**, which is not a search of arXiv's full text,
INSPIRE or forward citations; it may be written as "we have not found, in a short search", linking this
note, and never as "nobody has done this". None of this is a confirmation of her picture (rule 13): it
is published mathematics that her picture can use, and one fact about her steps that is ours and unaudited.

**What would change the verdict:** Laing and Sumners, "Computing the writhe on lattices" (J. Phys. A,
2006; from memory, to verify) and Lacher and Sumners opened; arXiv:1107.2162 opened; a full-text search
for writhe on other step sets; Bergou and others opened for the exact statement on closed polygons.
