# Outside review of the packet of 31 December 2026, Document E (the third reply), as received

*How this file came to be (ours, 31 December 2026 UTC).* The owner handed the working session one more
Word document and a Python script on 31 December 2026, with no words of her own about them:
`E_Omega_Particle_Review.docx` and `Omega_review_checks.py`. They are the outside reviewer's reply to
three things sent to it after its Documents C and D: the four follow-up questions
(`REVIEW_PACKET_2026-12-31_followup_questions.md`), our reply to its Document C with its section 5 and
six questions (`REVIEW_PACKET_2026-12-31_reply_to_C.md`), and the geometry handover
(`geometry_handover_2026-12-31/`, whose script it ran). Inside the Word file the document is titled "What
closing the tape decides", with the subject line "Document E. Independent review of G-9, signed counts
and the particle rules". **None of it is the owner's, and none of it has been adopted.** The labels it
uses (C1, R7, W1, S3, P2, K1, M1, M2 and the like) are those of its own Document B and of our handover,
not hers. The text below was taken out of the Word file by script: headings, paragraphs and tables are
kept in order; bold and other type styles are lost; a "|" inside a table cell is written "\|". No word or
number of the reviewer's was changed. The page header ("TWISTED-TAPE PARTICLE HYPOTHESIS / INDEPENDENT
REVIEW / E") and footer ("31 December 2026 / Document E") are left out; the Word file holds no pictures.
Its 44 links, which the text below loses, are listed at the foot of this file in the order they stand,
each with the words it was on. Its script is kept beside this file, byte for byte, as
`REVIEW_REPORT_2026-12-31_E_checks.py.txt` (the ".txt" is ours, so that nothing runs or lints it by
accident). Our check of both is `REVIEW_RESPONSE_2026-12-31_third.md`.

----

---

THE FOUR FOLLOW-UPS AND THE SIX QUESTIONS IN THE REPLY TO C

# What closing the tape decides

[E] The closing proof holds for the eight turns in the code. If charge is the signed twist, a closed loop automatically carries a whole charge. The calculation leaves open how much energy each twist removes from a curl. One full curl has a capacity of four thirds. One turn of the tape is three thirds.

## The decisive case is the neutrino

[E] Put +2 and −2 thirds on one full curl. Their signed sum is zero. The tape can close and its charge is zero. What remains of the curl depends on the meaning of “cancel.”

| Rule being tested | Neutrino, +2 and −2 | Electron, −1 three times |
| --- | --- | --- |
| B’s R7 uses the signed sum | (4 + 2 − 2)² = 16 parts | (4 − 3)² = 1 part |
| W1 if either direction reduces the curl | (4 − 2 − 2)² = 0 parts | (4 − 3)² = 1 part |

[E/P, M] At 0.4332 MeV per part, 16 parts give 6.9312 MeV. That exceeds the KATRIN limit of 0.45 eV by a factor of 15.4 million if this is the ordinary electron-neutrino mass scale. The second reading gives the requested zero baseline. The measured mass differences still need an explanation.

[E, T] The problem extends beyond one curl. Under R7, neutrality and zero parts require equal numbers of opposite-handed full curls. That gives an even count. The spin rule needs an odd count for spin ½. Page 5 shows the proof.

## Three changes to the earlier review

[I, T] Keep C1 in the test. B’s separate charge label is optional. It cannot make a twist of −4 thirds close the tape. A choice of charge sign alone cannot fix R7.

[E, T] Withdraw the blanket rejection of K1. With antiparticles negative and a pion’s net count zero, the four measured decays balance. Keeping both proposed signed counts amounts to keeping baryon number and total lepton number separately.

[I, C/T] Specify what “mirror” means. Reversing handedness and exchanging particle with antiparticle resembles the combined operation called CP. An exact claim about equal decay rates has measured exceptions. A rule for pairing shapes alone makes no such claim.

## How to read this review

The proof and code checks come first on page 2. Pages 3–7 answer the four follow-ups. The two-count test, reply question 4, is on page 6. Pages 8–12 cover the other reply questions and the arithmetic checks. The original rules and B’s proposals are kept distinct.

[E] Exact means computed from specified inputs, with displayed decimals rounded. [P] Published marks a linked passage opened for this review. [I] is my interpretation. [G] would mean general knowledge to verify. An objection marked C concerns convention, M a measurement and T a theory’s structure or missing definition. A conflict between assumptions rules out using them together. An experimental rejection requires a stated prediction.

Sources from the packet are named by rule or section. PDG means the Particle Data Group. Its linked tables and reviews are the 2026 edition. No particle geometry has been added.

REPLY 5     /     GEOMETRY CHECK

# Why the path must return the tape unturned

[E] A path must close in space. Its last direction must turn legally into its first, and its tape must match. For G-4’s turns, the last condition has three exact integer tests.

[E] Let a and b count right minus left tight turns and wide bends, respectively. Let T be the sum of signed twist thirds. The complete orientation test is a = 0, b = 0 and T divisible by 3. The last test must be applied to each closed tape separately.

## The argument for all lengths

[E] 1. The frame returns under rigid carry. Every turn is a proper rotation of the cube. Their product fixes the starting direction, a signed rearrangement of (2,1,1). The only other signed permutation fixing it would exchange the two equal-size entries with suitable signs. That has determinant −1, so a product of rotations cannot do it. The product is the identity.

[E] 2. The differences add. A roll about the old direction becomes the same roll about the new direction when carried through a rotation. Thus G-7 gives the plain-fold angle −aA − bB, modulo one turn. Let A and B be the tight and wide roll angles. With s = i√6, their unit complex numbers are z = (−5 + 4s)/11 and w = (1 + 2s)/5. Their squared magnitudes are (25 + 96)/121 = 1 and (1 + 24)/25 = 1.

[E] 3. Remove the thirds. Matching with twists requires zᵃwᵇ to be a cube root of 1. Cube first, so z³ᵃw³ᵇ = 1. If a is negative, change s to −s on both sides. This flips the signs of both exponents. For a positive a, clear denominators. The right side has a factor 11. Set s = 7 modulo 11, valid since 7² + 6 = 55. The left factors −5 + 4s and 1 ± 2s become 1 and either 4 or 9, even allowing negative b through the conjugate numerator. Their product cannot be 0 modulo 11. Hence a = 0.

[E] 4. Only b remains. If b is nonzero, conjugate if needed so b is positive. Clear the powers of 5 and set s = 3 modulo 5, since 9 + 6 = 15. The numerator 1 + 2s becomes 2. No power of 2 is 0 modulo 5. Hence b = 0. The path contributes zero, leaving exactly T = 3k. Replacing 3 by any positive denominator proves the rational-turn version.

## What the two runs established

[E] The unchanged script passed 23/23 default checks and 25/25 in full mode. The default JSON equals the supplied data numerically. Four zeros printed with a different sign. Full mode adds the 10–12 step counts. The family limit stayed at 36 tight turns.

[E] An independent rational-matrix check of all 192 turns found 48 tight, 96 wide and 48 folds. Using the shortest rotation P from u to v and the supplied rigid R, the cosine of the roll is (trace(RPᵀ) − 1)/2. The results were −5/11, 1/5 and 1. Exact products give identity for R-1 through R-7. R-8 returns in space with (a,b) = (−2,4) and fails.

[I, T] This proof uses the coded eight turns. The owner’s earlier wording includes reversing, which G-4 excludes. Admitting other turns would require a fresh transport check. K6 samples cycles of directions. K8 checks a finite box of exponents. The proof above supplies the all-length argument.

FOLLOW-UP 1     /     DOCUMENT B’S WORKSHEET

# Which rows close, and which keep their charge?

[E] T counts thirds, so under C1 the charge in units of the positive elementary charge is Q/e = T/3. For a full curl of hand h = ±1, R7 gives (4h + Tᵢ)² parts at site i. Reversing h and every twist on that site negates the residual and preserves its square.

[E] “Pass” below covers the twist sum on a balanced path. The last column gives a choice of site totals that also gives the intended charge. A one-site reversal is an algebraic test here. Its physical availability on a particular ring is open.

| B worksheet row | Original T | Twists | Parts | C1 with the same parts |
| --- | --- | --- | --- | --- |
| Electron | −3 | Pass | 1 | −3 on one curl. |
| Neutrino | −4 | Fail | 0 | Impossible. The only totals are ±4. |
| Muon | −3 − 4 = −7 | Fail | 1 | Impossible. Totals are ±7 or ±1. |
| Proton | −2 − 2 + 1 = −3 | Pass | 17 | +2, +2, −1. Reverse all three. |
| Neutron | −2 + 1 + 1 = 0 | Pass | 22 | +2, −1, −1 for u,d,d. |
| Δ⁺⁺ | −6 | Pass | 12 | +2, +2, +2. |
| Δ⁺ and Δ⁰ | −3 and 0 | Pass | 17, 22 | Same choices as proton and neutron. |
| Δ⁻ | −3 | Pass | 27 | −1, −1, −1. |
| π⁺ and ρ⁺ | −2 + 1 = −1 | Fail | 13 | +2, +1. Reverse the first site. |
| Photon | Unspecified | Open | — | T = 0 would pass. No path or mass rule is given. |

[E] The proton’s original row closes with the wrong charge under C1. The original neutron happens to be neutral but assigns the opposite sign to each quark. For the pion and rho, the new sum is +3 and the parts stay 4 + 9 = 13. Each entry excludes common bare coils.

## Whole charge follows from closing under C1

[E] An up contributes +2 ≡ −1 modulo 3. A down contributes −1. Each antiquark gives the opposite remainder. With n quarks and m antiquarks the test is n − m ≡ 0 modulo 3. The possible signed totals for up and down are below.

| Contents | Possible T | Pass? | Contents | Possible T | Pass? |
| --- | --- | --- | --- | --- | --- |
| 1 quark | −1, 2 | No | 4 quarks | −4, −1, 2, 5, 8 | No |
| 2 quarks | −2, 1, 4 | No | 2 and 2 anti | −6, −3, 0, 3, 6 | Yes |
| 3 quarks | −3, 0, 3, 6 | Yes | 4 and 1 anti | −6, −3, 0, 3, 6, 9 | Yes |
| 1 and 1 anti | −3, 0, 3 | Yes | Separate loops | Check each loop | — |

[P/I, T] This matches the remainder called color triality, p. 1. Zero triality permits color-neutral combinations without choosing one. A quark and antiquark can also be in a colored state. Placement, exchange symmetry and particle existence remain separate questions.

[I, T] Keep B’s separate checks for geometry, energy and quantum state. Under C1, compute charge from the same signed T and drop R6 as an independent restriction. If electric signs are independent, R6 is needed in that branch. B’s separate label cannot cure its two impossible rows.

FOLLOW-UP 2     /     THE NEUTRINO AND THE ELECTRON

# Can opposite twists empty one curl?

[E] No under R7. Yes under the unsigned reading of W1. The choice concerns the energy of a twist. Both readings keep the sign of each twist when calculating charge and tape closure.

[E] In this table ±2 means two thirds of one sign. The twists share one balanced tape unless stated otherwise. “Electron” tests three negative thirds, which give charge −1 and pass the twist test on one tape.

| Reading | Neutrino parts | Closes?   Q/e | Electron test |
| --- | --- | --- | --- |
| One full curl, +2 and −2, either order | (±4 + 2 − 2)² = 16 | Yes, 0 | 1 against h, 49 with h. |
| Two full curls, one packet per curl | 4 + 4 = 8, 4 + 36 = 40 or 36 + 36 = 72 | Yes, 0 | Split 2 + 1 costs at least 4 + 9 = 13. |
| One full curl, both packets the same way | 0 against h or 64 with h | No, ±4/3 | 1 if opposing. This changes P2. |
| B’s separate electric labels, both geometric packets alike | 0 or 64. Electric signs can differ. | No, 0 by label | 1 if opposing. Closing still fails. |
| One ±2 packet on each of two separate loops | 8, 40 or 72 in all | Neither, ±2/3 each | Only one loop with all three can pass. |
| Only opposing twists reduce. Ignore the others. | (4 − 2)² = 4 | Yes, 0 | 1 if opposing. This changes R7. |
| Either sign reduces the same full curl | (4 − \|2\| − \|−2\|)² = 0 | Yes, 0 | (4 − 3)² = 1. Both targets hold. |

[I, T] R-2 has four wide bends and no folds. It passes the frame test, but B’s fold placement rule gives it no eligible site if read strictly. Neither R-1 nor R-2 contains a tight coil from which to read a hand. Charging two opposite segments against one shared capacity would require defining that local hand. B-10 leaves this open.

## All full-curl splits of two positive and two negative thirds

[E] If the ±2 packets may break up, these are all additional groupings, up to swapping signs or sites. Each has T = 0 and passes on one balanced tape. One site with x net thirds costs (4 ± x)². Here “++” means two positive thirds on the same site.

| Sites | All possible parts | Electron on that many occupied sites |
| --- | --- | --- |
| ++−, − | 18, 34, 50 | Two sites give 13, 29, 45 or 61. |
| +−, +− | 32 | Two sites still cost at least 13. |
| ++, −, − | 22, 38, 54, 70, 86 | Three sites give 27, 43, 59 or 75. |
| +−, +, − | 34, 50, 66 | Three sites still cost at least 27. |
| +, +, −, − | 36, 52, 68, 84, 100 | Three thirds cannot occupy four sites. |

[E/I, T] Two opposed capacity-2 halves could give 0 + 0 on one tape at Q = 0. Three like thirds cannot fit on one half. A 2 + 1 split on opposite hands costs 9 or 17. With independently chosen like hands it can give 1. This is outside B’s full-curl matter rules and supplies no geometry.

FOLLOW-UP 2     /     MASS AND SPIN

# A neutral state with zero parts needs an even count

[E, T] Under B’s signed R7, the problem survives even if the four thirds are moved around. There is a short proof that does not depend on where the twists sit.

## Start with the four thirds in P2

[E] Every full curl costs a square. For the total to be zero, every occupied site must give zero separately. On any one site 4h + Tᵢ = 0 requires four thirds of the same sign, since the capacity is four. A supply of two positive and two negative thirds cannot fill even one site in that way.

[E] The cheapest full-curl placement costs 8 parts. Put +2 on a negative hand and −2 on a positive hand. The cost is (−4 + 2)² + (4 − 2)² = 4 + 4. These two occupied curls would also give integer spin under S3. With an odd number of occupied curls the cheapest P2 choice is 16 parts on one site. Three occupied sites cost at least 22.

## The same obstruction holds for any number of full curls

[E] For zero parts, Tᵢ = −4hᵢ at every occupied site. Neutrality under C1 requires the sum of those Tᵢ to be zero. Therefore 0 = −4 × (number of positive hands − number of negative hands). The numbers of the two hands must be equal, so their total is even.

[E/I, T] By S3, an even number of spin-½ contributions has integer spin, even with integer orbital angular momentum. The three requirements of neutrality, zero parts and half-integer spin cannot coexist with C1, signed R7 and S3 for full curls. This conclusion concerns the specified local term. It assumes no extra spin carrier or energy subtraction.

## What the mass measurement rules out

[P] KATRIN’s tritium endpoint measurement bounds the effective electron-neutrino rest energy at less than 0.45 eV at 90% confidence. In the ordinary three-neutrino description this is a weighted combination, mβ² = Σ |Uₑᵢ|² mᵢ². The weights describe how strongly each mass state contributes in electron beta decay. See PDG §14.9.1, equations 14.91 and 14.96.

[E, M] With 1 MeV = 1,000,000 eV, one part is 433,200 eV. Thus n parts correspond to 962,667 × n times the limit, rounded. The 4-, 8- and 16-part readings exceed it by factors of 3.85, 7.70 and 15.40 million. This rejects them as a common active mass scale if the other energy terms are nonnegative. The bound is not a separate limit on every possible hidden state.

[P/E, M] A zero baseline is allowed. Identical final masses for all three give every squared-mass difference equal to zero. The PDG lepton table, pp. 10–11 reports (7.60 ± 0.17) × 10⁻⁵ eV² for one difference and a magnitude near 2.5 × 10⁻³ eV² for another. W7 gives no numbers to compare. One mass can still vanish.

[I, T] W1 read as “count either direction” is the only one-full-curl reading tested here that gives both ladder entries and closes. It abandons R7’s directional energy rule for mixed signs. S5’s proposal that some alignments add energy would then need an independent definition.

FOLLOW-UP 3 AND REPLY 4     /     CONSERVATION

# What the two signed counts conserve

[E] Let B count baryons, the three-quark particles, and L count leptons such as electrons, muons and neutrinos. Their antiparticles count negatively. A bar denotes an antiparticle. For the first count use +1 for a baryon or lepton, −1 for its antiparticle, and 0 for light.

[E] The three middle columns count loops. The last column gives both proposed counts together, using net zero for pions. The charge balances in every row. γ denotes a photon. The first four are the measured decays in A. The following rows test what else gets through.

| Transition | Pion 0 | Pion +1 | Pion +1−1 | (Loops, curls) before → after |
| --- | --- | --- | --- | --- |
| n → p e⁻ ν̄ₑ | 1 → 1 | 1 → 1 | 1 → 1 | (1, 3) → (1, 3) |
| μ⁻ → e⁻ ν̄ₑ νμ | 1 → 1 | 1 → 1 | 1 → 1 | (1, 1) → (1, 1) |
| π⁺ → μ⁺ νμ | 0 → 0 | 1 → 0 | 0 → 0 | (0, 0) → (0, 0) |
| Δ⁺ → p π⁰ or n π⁺ | 1 → 1 | 1 → 2 | 1 → 1 | (1, 3) → (1, 3) |
| p → e⁺ π⁰ | 1 → −1 | 1 → 0 | 1 → −1 | (1, 3) → (−1, −1) |
| n → ν ν ν | 1 → 3 | 1 → 3 | 1 → 3 | (1, 3) → (3, 3) |
| n → ν ν ν̄ | 1 → 1 | 1 → 1 | 1 → 1 | (1, 3) → (1, 1) |
| n → ν π⁰ | 1 → 1 | 1 → 2 | 1 → 1 | (1, 3) → (1, 1) |
| Δ⁻ (ddd) → e⁻ γ | 1 → 1 | 1 → 1 | 1 → 1 | (1, 3) → (1, 1) |
| ν → n alone (K2) | 1 → 1 | 1 → 1 | 1 → 1 | (1, 1) → (1, 3) |
| μ⁺ → e⁺ γ | −1 → −1 | −1 → −1 | −1 → −1 | (−1, −1) → (−1, −1) |

[E] Neutron decay gives 1 + 1 − 1 = 1 and 3 + 1 − 1 = 3. Muon decay gives 1 − 1 + 1 = 1 in both counts. A positive pion gives −1 + 1 = 0. A delta gives 1 + 0 and 3 + 0. Zero net loops and a loop paired with an anti-loop are indistinguishable here.

[E] X = B + L and Y = 3B + L. Subtract to get B = (Y − X)/2 and L = (3X − Y)/2. So conserving both is equivalent to conserving B and L separately on these assignments. This rejects all of A’s unobserved examples and forbids none of the measured rows. Neutrino flavor changes leave total L unchanged. It also forbids K2 alone, which separately fails energy and momentum for an ordinary free neutrino.

[P/I, M] Both counts still allow μ⁺ → e⁺γ. MEG II, abstract limits its branching fraction, the fraction of decays in that channel, to less than 1.5 × 10⁻¹³ at 90% confidence. A count gives no decay rate. A model predicting a fraction above the limit would face a measurement objection.

[P/I, T] K1 survives as a signed selection rule on this set. A literal positive headcount gives 1 → 3 for neutron and muon decay. The assigned Y gives every lepton one unit even if a muon uses several sites. It is not yet a count of occupied sites. PDG, Tests of Conservation Laws §6 discusses why exact B + L at all energies is stronger than standard theory.

[P] Decay entries and limits are in N baryons, pp. 1–5, Leptons, p. 2, Light mesons, pp. 1–2 and Δ baryons, p. 1. If a photon counted +1, the Δ⁻ example would give 1 → 2 and the measured π⁰ → γγ would give 0 → 2. Light is zero in the reply.

FOLLOW-UP 4     /     MIRRORS AND ANTIPARTICLES

# What the mirror operation can mean

[I, C/T] The earlier “fails by measurement” verdict was too broad. The ordinary spatial mirror keeps the particle’s charge by the definition of the operation. M2 can name a different operation that also exchanges particle and antiparticle.

[P] PDG, CP Violation in the Quark Sector, opening paragraph defines parity P as reversing space and charge conjugation C as exchanging internal particle labels. CP does both. A plane reflection differs from a full inversion by a rotation. For example, CP maps a left-handed electron to a right-handed positron.

[E] Charge equals the integral of charge density. Under P a density ρ(x) becomes ρ(−x). Substituting y = −x leaves the volume integral unchanged. Under C the density changes sign. This is a definition plus a transformation law. A parity test measures how real processes respond to a reversal.

[I, T] Call M2 CP on the particle state only if it also reverses spatial momentum and conjugates all relevant internal labels, including those of neutral particles. M1 fixes only the changes of hand and twist. A map of internal shapes alone leaves the full operation unspecified.

## Tests in order of how soon they can rule out a reading

[E/P, M] 1. Get the sign right. M1 sends (h,t) to (−h,−t), so (4h + t)² stays fixed. With C1 the charge flips. With the relative sign ht, it stays fixed. If that latter operation alone creates the positron, it predicts |q₊ + q₋|/e = 2. The bound is below 4 × 10⁻⁸, a mismatch by more than 50 million. PDG, electron listing, p. 2 identifies the Hughes–Deutch comparison of Rydberg energies and cyclotron frequencies.

[E/I, T] 2. Define which reflection. In G-1, reflecting x to −x changes the coordinate sum by −2x. Reflecting to 1 − x changes it by 1 − 2x, swapping black and white. Both reverse the hand. A charge sign determined only by point color therefore depends on the plane. Also, a single loop stays on one point color, while a proton or neutral P2 needs both twist signs.

[P/I, M] 3. Match the particle and its antiparticle. BASE, Penning-trap comparison found proton and antiproton charge-to-mass magnitudes equal within 16 parts per trillion. The PDG lepton table, p. 1 gives |m₊ − m₋|/m < 8 × 10⁻⁹ for electrons and positrons. M1 preserves local squares. The total energy needs the same check.

[P/I, M] 4. Separate handedness from charge. SLAC E158, opening and method used both electron helicities, meaning spin along or against the direction of motion. Both were electrons. Wu and the NBS team, cobalt-60 experiment found beta electrons favored emission opposite the nuclear spin. Neither result equates a change of spin direction to a change of charge.

[P/I, M] 5. Test rates only if M2 requires equal rates. Christenson, Cronin, Fitch and Turlay observed the long-lived neutral kaon decaying to two pions. NA48 and KTeV established direct CP violation. PDG’s opening example gives a kaon charge asymmetry near 0.003, where exact CP would require 0. This stops universal equality of CP-related rates.

[P/I] What favors M2? Equal mass, opposite charge and the weak interaction’s paired handedness fit a CP-like correspondence. ATLAS, W → τν, abstract and §1 reports polarization compatible with −1 in its charge convention. None of these experiments observes a reflected coil or distinguishes the tape proposal from other explanations.

REPLY 1 AND 2     /     PAIR SPINS AND SEPARATION

# What “three times in four” actually means

[E/I] The probability table is right in the lowest-state quark model. Say “the two alike have total pair spin 1. If you test either specified unlike pair for total spin 0, the probability is ¾.” Here AAB means two quarks of one kind and one of another kind.

[P] A singlet is a spin-0 pair. A triplet is a spin-1 pair. The latter includes a state with zero spin projection along the chosen axis. The calculation uses the symmetric lowest spatial state and standard spin and flavor assignments in PDG Quark Model §§15.5–15.6, including the Λ discussion after equation 15.39. See also PDG spin addition tables.

| Three quarks | First pair | Its spin-0 probability | Each other pair |
| --- | --- | --- | --- |
| AAB, total ½ | AA | 0 | ¾ |
| Λ, total ½ | up and down | 1 | ¼ |
| Σ⁰, total ½ | up and down | 0 | ¾ |
| Spin 3/2, no orbital motion | Any | 0 | 0 |

[E] For spins measured in units of ħ, the pair product sᵢ·sⱼ has values −¾ for spin 0 and +¼ for spin 1. The spin-0 probability is therefore ¼ minus the average product. Summing the three products gives [J(J + 1) − 9/4]/2, where J is the total spin.

[E] At J = ½ the sum is −¾. If the first pair has spin 1, each of the other two has average (−¾ − ¼)/2 = −½ by symmetry, giving ¼ + ½ = ¾. For Λ the first product is −¾, leaving zero apiece and probability ¼. At J = 3/2 the sum is +¾, forcing all three products to +¼.

[E/I, T] The two unlike-pair tests share a quark. Their spin-0 tests cannot be read as two mutually exclusive ways of choosing a partner. Their probabilities add to 1½. “Always lined up” also misleads. In the spin-up AAB state, the AA pair has projection +1 with probability ⅔ and projection 0 with probability ⅓. Both have pair spin 1.

[P/I] I found no direct ¾ measurement in the pair-correlation or scattering work checked. Jefferson Lab’s flavor-separated measurements constrain up and down contributions. Double parton distributions, abstract and §4 tests the symmetric model against a numerical calculation of the strong interaction and finds differences. Neither directly measures the table.

## Do the two spin states sit differently?

[P] The Mainz experiment, Table 2 measures the proton-to-Δ transition at 0.20 (GeV/c)². The electric and Coulomb quadrupole-to-dipole ratios are −1.96% and −5.09%. These probe the angular pattern of a change of state. SELEX, abstract gives the Σ⁻ squared radius as 0.61 ± 0.12 ± 0.09 fm², consistent with the PDG radius of 0.78 ± 0.10 fm. CLAS, abstract measures a Σ(1385)⁺ → Σ⁺γ partial width of about 250 keV.

[I, T] I found no matched pair of measured elastic radii for p and Δ⁺ or Σ and Σ(1385). The 2026 Δ form-factor study, introduction distinguishes calculated radii from measured transitions. Nonzero quadrupoles constrain a model of the transition. They do not identify the distances between three quarks or decide the “far apart” idea.

REPLY 3     /     THE PROTON RADIUS

# How short is the proposed proton tape?

[E/I] Steps (i)–(iii) give a valid upper bound for point charges measured from the tape’s uniform length centroid. Under that identification the discrepancy survives even the most favorable arrangement. The centroid assumption must be stated.

## The geometric bound

[E] (i) Let C be the average position along a closed curve of length L. From any point P, the straight distance to a point s along the curve is at most the shorter arc. The distance to the average is at most the average distance. Thus |P − C| ≤ (2/L) × [(L/2)²/2] = L/4. The two halves of the path contribute equally.

[E] (ii) Measure each distance r from C. The net charge is +1, so the signed mean square is (2r₁² + 2r₂² − r₃²)/3. Drop the negative term and apply L/4 to both positive terms. The result is ≤ (4/3)(L/4)² = L²/12. This does not require all three positions to be attainable together.

[E] (iii) At 134 × 6.9315 = 928.821 MeV and an assumed 800–1,000 MeV per fm, L = 0.929–1.161 fm. The radius is at most L/√12 = 0.2682–0.3352 fm. Dividing 0.8407 by those bounds gives 3.13 to 2.51. The minimum length required is 0.8407√12 = 2.912 fm.

[I, T] Uniform coil mass alone does not place the whole center of energy at C. The charge locations and the relation to the measured radius also need a definition. The Cornell comparison, equation 2.5 concerns a static heavy-quark potential. The packet correctly fixes C’s equation number. A light loop with this tension is an assumption.

## What the measured radius includes

[P] A form factor describes how a particle responds as the momentum transfer changes. The electric radius comes from the slope at zero of the electric form factor Gᴇ. In units with c = 1, write Gᴇ = F₁ − Q²F₂/(4M²), with F₂(0) = κ. Here Q² is momentum transfer squared, M is proton mass and κ is its excess magnetic moment. See Miller, equations 5–6 and 14, with κ absorbed into F₂ here.

| Contribution | Arithmetic using the measured proton values | fm² |
| --- | --- | --- |
| Electric radius squared | −6(ħc)² Gᴇ′(0) = 0.8407² | 0.706776 |
| Magnetic (Foldy) term | (3/2)(2.792847 − 1)(197.32698/938.27209)² | 0.118946 |
| Dirac slope | −6(ħc)² F₁′(0) = 0.706776 − 0.118946 | 0.587830 |

[E/I, M] If the tape bounds the Dirac term alone, even adding the entire magnetic term gives √(0.3352² + 0.11895) = 0.481 fm at best. Another 0.476 fm² would be needed. If it already models Gᴇ, adding this term twice is wrong. The Dirac slope has no unique measured split into point positions, motion and internal charge clouds. These data do not give separate sizes for those contributions.

[E/I] Even a center anywhere inside the convex hull, the smallest convex region containing the whole tape, is within L/2 of every point. The same bound then becomes L/√3 = 0.670 fm at most. Adding the magnetic term in quadrature would give at most 0.754 fm. This additional check assumes all positive mass lies on the tape.

[P/E, C] PDG N baryons, p. 1 and Physical Constants, p. 1 supply the numbers. The separate Darwin–Foldy convention term ¾(ħc/M)² = 0.03317 fm² is excluded from this radius. See Jentschura, §2 and conclusions. No independently measured correction here supplies a factor of 2.5.

REPLY 5     /     DEPENDENCIES IN DOCUMENT D

# Where each of the four layers has to stop

[I, T] The lattice can supply bare paths and an exact orientation test. The first missing definition for a particle is how to recognize one curl on a path. No placement or energy calculation can count occupied curls reliably until that is known.

| Layer | What can be used now | What still has to be defined |
| --- | --- | --- |
| 1   Geometry | G-1 to G-8 give the steps, turns, hands, folds and path transport. B-2 supplies a counting unit of six tight turns. | B-8 and B-9 need a geometric definition of a full curl, a half curl, an anti-curl and each site’s hand. A unit of six turns need not occur as one stretch. Clarify G-4’s reversal issue. |
| 2   Eligibility | G-9 tests orientation. G-10 excludes repeated points. B-6 permits bare folds. | B-4 to B-7 leave zigzags, crossings, wide-bend eligibility, twist locations and sharing open. C.2 lacks a limit on spreading. Define when rotations, reversal and reflection count as the same state. |
| 3   Properties | C1 gives charge if the signed twists are known. EQ-9 gives a spin range if the occupied curls are known. | C3 and M2 need compatible sign operations. G4 needs a color state and exchange rule. P8 lacks flavor. The signed counts need a mapping from sites. No rule gives a magnetic moment. |
| 4   Predictions | EQ-5 to EQ-8 allow conditional arithmetic. No number of coils follows from closing alone. | B-10 leaves the energy sign open. The model needs an independent choice of size, a length scale, an energy for motion and binding, a charge response, and transition strengths for decay rates. |

## Three checks before generating particles

[E/I, T] Three folds per curl. Applied universally, B-8 gives R-1 one curl, R-2 zero, R-3 and R-4 one each, and R-5 two. The proposed assignments require 1, 1, 3, 3 and an odd occupied count for the muon. With capacity four, its seven thirds need at least two sites, hence at least three for an odd occupied count. This is a conflict among proposals, independent of mass.

[E] A balanced frame can have an open path. The valid cyclic directions (2,1,1), (−1,−2,1), (1,1,2), (1,−2,−1) have both nets zero but sum to (3,−2,3). CODE-1’s closes_as_tape checks only the nets. Position, ring validity and twist sum must be checked separately.

[E/I, T] The “39 rings” are not identifiable from DATA-1. The family run gives 20 + 72 + 60 + 184 = 336 five-corner entries with stretches capped at six. At nine steps the general search has 36 such paths, of which 20 have the fixed step immediately after a corner, as the family routine requires. The counting convention for 39 needs a separate record.

[I] K19–K21 test restricted families. K22 examines at most 40 per bin. The full run adds small rings through 12 steps. It does not establish the longer family claims or the 39-ring radius range. The intentionally withheld sizes were left untouched.

REPLY 6     /     SPIN BY CURL OR BY THIRD

# Where the spin rule can fail

[E] The 14-of-14 compatibility count and the eight failures both check out. These counts distinguish two ways to assign spin. They do not independently show that the lattice produces the assigned number of curls.

[E] With n independent spin-½ contributions, the possible totals before additional restrictions run from n/2 down in steps of one to 0 or ½. Integer orbital motion can change the total but cannot turn integer into half-integer spin. Here the “thirds” column counts individual thirds of either sign, including ones whose charges add to zero.

| Candidate | Observed J | Occupied curls | Thirds | By thirds |
| --- | --- | --- | --- | --- |
| Electron | ½ | 1 | 3 | Pass |
| Neutrino | ½ | 1 | 4 | Fail |
| Proton | ½ | 3 | 5 | Pass |
| Neutron and Λ | ½ | 3 | 4 | Fail twice |
| Δ⁺⁺ and Δ⁰ | 3/2 | 3 | 6 and 4 | Fail twice |
| Δ⁺ and Δ⁻ | 3/2 | 3 | 5 and 3 | Pass twice |
| Ω⁻ | 3/2 | 3 | 3 | Pass |
| π⁺ and K⁺ | 0 | 2 | 3 | Fail twice |
| π⁰ | 0 | 2 | 4 or 2 | Pass |
| ρ⁺ | 1 | 2 | 3 | Fail |

[P/E] References for J are Leptons, p. 1, Fermilab on neutrino spin, N, Λ, Δ and Ω tables, Light mesons, pp. 1, 2 and 4 and Strange mesons, p. 1. The quark content used here is the supplied comparison, including s as charge −⅓. P8 has no strange mechanism. The photon and W remain outside the count.

## The electron question

[E] Three −⅓ twists on one occupied curl give Q/e = −1 and J = ½ by P1 and S3. Three independent spins instead give (0 ⊕ 1) combined with ½, hence two spin-½ sectors and one spin-3/2 sector. The observed electron spin fits both readings. I found no direct count of hidden spins. A distinction needs an accessible excited state or a prediction for how the electron scatters or responds to fields.

[P/I, M] PDG, p. 1 gives the electron’s normalized magnetic moment magnitude as 1 + 0.00115965218062 = 1.00115965218062. The proton’s is 2.792847 in its own mass unit. Neither number by itself counts spins. CMS, excited-lepton search, abstract excludes excited electrons below 3.9 TeV at 95% confidence for its specific interaction and equal mass and compositeness scale. This is not a universal bound on hidden spins.

[I, T] A measured spin can test a curl count fixed independently by geometry. Examples include forcing a neutral neutrino to occupy two curls, forcing both constituents of a pion to share one, or forcing a lepton with seven thirds onto exactly two. Each gives the wrong even or odd count. A single shared curl for a spin-3/2 delta would also fail at zero orbital motion, even though its count is odd.

REPLY 6 CONTINUED     /     NUMERICAL CROSS-CHECKS

# Which muon layouts survive the stated tests?

[E] Seven thirds at charge −1 require five negative and two positive thirds, since p + n = 7 and p − n = −3. The supplied 11 parts totals use (4 − k)² per site of size k. Under R7 this is the minimum and requires one sign per site, opposing its hand. To preserve those totals, a subset of site sizes must sum to two. S3 then requires an odd number of occupied sites.

| Layout | Parts | Charge at listed parts | Odd sites? | Both, with ±2 locked? |
| --- | --- | --- | --- | --- |
| 4, 3 | 1 | No | No | No |
| 4, 2, 1 | 13 | Yes | Yes | Yes |
| 4, 1, 1, 1 | 27 | Yes | No | No |
| 3, 3, 1 | 11 | No | Yes | No |
| 3, 2, 2 | 9 | Yes | Yes | Yes |
| 3, 2, 1, 1 | 23 | Yes | No | No |
| 3, 1, 1, 1, 1 | 37 | Yes | Yes | No |
| 2, 2, 2, 1 | 21 | Yes | No | No |
| 2, 2, 1, 1, 1 | 35 | Yes | Yes | Yes |
| 2, 1, 1, 1, 1, 1 | 49 | Yes | No | No |
| 1, 1, 1, 1, 1, 1, 1 | 63 | Yes | Yes | No |

[E/I] Nine pass the charge test, five also have odd site count, and three survive if both ±2 packets must stay intact. This last condition is B’s additional assumption. For instance, −3, +2, −2 gives −3 total and 1 + 4 + 4 = 9 parts. In 4,3 one could use −4 and (+2 − 1). That gives charge −1 but costs 0 + 9 parts at best. Under unsigned W1, all layouts can carry the signs if thirds are freely divisible, and six layouts have odd site count.

[E] Using the supplied 105.658 MeV, the fitted count is (105.658 − 0.4332 × parts × c)/6.9315. For 13 parts and c = 1 this gives 14.4307. The full range is 10.5991 to 15.1807. Three values lie within 0.1 of an integer at c = 1, none at 1.1795. The chance benchmark 11 × 0.2 = 2.2 presumes uniform fractional remainders. These fits do not count rings.

## Check of the 16 mass differences

[E/P] One ratio lies within 0.1 of an integer, |27.911 − 28| = 0.089. The PDG Σ table, pp. 1 and 3 gives 1382.83 − 1189.37 = 193.46 MeV, with √(0.34² + 0.07²) = 0.35 MeV assuming independent errors. The 16-row uniform benchmark is 3.2.

[E/I] I used the printed ratios times 6.9315 MeV. Maximizing the mean cosine over 8,001 units from 4 to 12 MeV gives 4.529 MeV and 0.592716. With independent uniform additions from 0 to 12 MeV, Python Random seed 20261229, 347/2,000 rescans matched or exceeded that peak. The reply reports 350. The original unrounded inputs and random generator were not supplied. Both give about 17%. The scan gives no compelling preference for one unit.

[I] Rescanning each randomized set already accounts for the grid search within this comparison. It does not cover selection of the gaps, a different randomization rule or omitted mass uncertainties. Run the companion script with the ZIP as its argument. Add --scan for the randomized trials. It reads only the geometry data.

----

## The links in the Word file, in order (listed by our script; the words each link was on, then its address)

1. "KATRIN limit of 0.45 eV": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-neutrino-mixing.pdf#page=41>
2. "color triality, p. 1": <https://kiskis.physics.ucdavis.edu/student/phy245a_06/triality.pdf>
3. "KATRIN’s tritium endpoint measurement": <https://www.kit.edu/kit/english/pi_2025_029_astroparticle-physics-neutrinos-weigh-less-than-0-45-electronvolts.php>
4. "PDG §14.9.1, equations 14.91 and 14.96": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-neutrino-mixing.pdf#page=41>
5. "PDG lepton table, pp. 10–11": <https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf#page=10>
6. "MEG II, abstract": <https://arxiv.org/abs/2504.15711>
7. "PDG, Tests of Conservation Laws §6": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-conservation-laws.pdf#page=13>
8. "N baryons, pp. 1–5": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-N.pdf#page=5>
9. "Leptons, p. 2": <https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf#page=2>
10. "Light mesons, pp. 1–2": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-light.pdf>
11. "Δ baryons, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Delta.pdf>
12. "PDG, CP Violation in the Quark Sector, opening paragraph": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-cp-violation.pdf>
13. "PDG, electron listing, p. 2": <https://pdg.lbl.gov/2026/listings/rpp2026-list-electron.pdf#page=2>
14. "BASE, Penning-trap comparison": <https://base.web.cern.ch/a-16-parts-per-trillion-comparison-of-the-protonantiproton-charge-to-mass-ratios/>
15. "PDG lepton table, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf>
16. "SLAC E158, opening and method": <https://arxiv.org/abs/hep-ex/0312035>
17. "Wu and the NBS team, cobalt-60 experiment": <https://nvlpubs.nist.gov/nistpubs/sp958-lide/html/111-115.html>
18. "Christenson, Cronin, Fitch and Turlay": <https://home.cern/cern-result-provides-definite-answer-to-one-of-natures-most-subtle-secrets/>
19. "ATLAS, W → τν, abstract and §1": <https://arxiv.org/abs/1204.6720>
20. "PDG Quark Model §§15.5–15.6": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-quark-model.pdf#page=13>
21. "PDG spin addition tables": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-clebsch-gordan-coefs.pdf>
22. "Jefferson Lab’s flavor-separated measurements": <https://www.jlab.org/news/stories/quarks-pair-protons-and-neutrons>
23. "Double parton distributions, abstract and §4": <https://arxiv.org/abs/2401.14855>
24. "The Mainz experiment, Table 2": <https://arxiv.org/abs/nucl-ex/0611033>
25. "SELEX, abstract": <https://arxiv.org/abs/hep-ex/0106053>
26. "PDG radius of 0.78 ± 0.10 fm": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Sigma.pdf#page=2>
27. "CLAS, abstract": <https://arxiv.org/abs/1111.5444>
28. "2026 Δ form-factor study, introduction": <https://link.springer.com/article/10.1140/epjc/s10052-026-15889-5>
29. "Cornell comparison, equation 2.5": <https://link.springer.com/article/10.1140/epjc/s10052-025-14339-y>
30. "Miller, equations 5–6 and 14": <https://arxiv.org/pdf/1812.02714#page=4>
31. "PDG N baryons, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-N.pdf>
32. "Physical Constants, p. 1": <https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf>
33. "Jentschura, §2 and conclusions": <https://arxiv.org/pdf/1012.4029>
34. "Leptons, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf>
35. "Fermilab on neutrino spin": <https://www.fnal.gov/pub/science/inquiring/questions/neutrinospin.html>
36. "N": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-N.pdf>
37. "Λ": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Lambda.pdf>
38. "Δ": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Delta.pdf>
39. "Ω": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Omega.pdf>
40. "Light mesons, pp. 1, 2 and 4": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-light.pdf>
41. "Strange mesons, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-mesons-strange.pdf>
42. "PDG, p. 1": <https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf>
43. "CMS, excited-lepton search, abstract": <https://arxiv.org/abs/1811.03052>
44. "PDG Σ table, pp. 1 and 3": <https://pdg.lbl.gov/2026/tables/rpp2026-tab-baryons-Sigma.pdf>
