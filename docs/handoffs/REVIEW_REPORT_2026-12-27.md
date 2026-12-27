# Outside review of 24 to 27 December 2026, as received

*How this file came to be (ours, 27 December 2026 UTC).* The owner pasted this report into the working
session. It is the reply of a fresh, read-only session of another model family to
`REVIEW_HANDOFF_2026-12-27.md` (the paste's last line named the model as "GPT-6.3 Astra High"). The paste had
lost its markup: headings, tables, block quotes and code marks were put back by us, and four lines of
interface text at its end were dropped. No word or number of the reviewer's was changed. Our check of it is
`REVIEW_RESPONSE_2026-12-27.md`.

---

# Outside review of 24–27 December 2026

Reviewed through commit 6fc490a on numbers-on-the-links-2026-12-23, starting after 3c785ba.

I made no repository changes. I ran the registered calculations in an exported copy outside the repository, using this repository's implementation of graphity.

The central finding is that the registered numerical results reproduce, but several conclusions drawn from them are stronger than the calculations support. There is also a previously unreported problem with the proposed rule for light at the shortest wavelength.

I use four labels throughout this report.

- Exact means I calculated it, checked the implementation, or reproduced the result numerically. Numerical precision and the limits of the model still apply.
- Published means I opened the cited source during this review. I identify the relevant passage.
- General knowledge, to verify means I have not independently established the statement from a source.
- Interpretation means my assessment of what the evidence supports.

For compactness, P means `PREREGISTRATION.md`, H means `HYPOTHESIS.md`, N means `sandbox/NOTEBOOK.md`, and H26 means `docs/handoffs/HANDOFF_2026-12-26_tracks_in_one_place.md`. The brief is `docs/design/numbers_on_links_brief_2026-12-23.md`. References to `STATE.md` use the working copy supplied for review, which contains a short addition after the merge.

## 1. Errors I am sure of

### 1.1 The proposed light rule selects the wrong wave near the proposed shortest wavelength

Exact.

`src/graphity/arrow_web.py:72–79` describes its function as returning

> the two crosswise waves going forward at wave number k.

The actual selection is

```python
idx = np.argsort(np.abs(w - (L / 2.0) * np.linalg.norm(k)))[:2]
```

This selects the two frequencies nearest an extrapolation from the long-wave speed. It does not establish that they belong to the original waves or that they travel forward.

I independently calculated the frequencies of the full 48-by-48 update matrix on the box web. I followed the two waves continuously from small wave number along the body diagonal, the direction about which the proposed three-step corkscrew winds.

A wave number is \(2\pi\) divided by wavelength. The group speed is the rate at which frequency changes with wave number. It is the speed of a narrow packet of waves.

| Wavelength in cube edges | Group speed of the continued wave | Group speed selected by the code |
|---|---|---|
| 8.000 | 1.053 | 1.053 |
| 7.200 | 0.788 | 0.788 |
| 7.100 | 0.552 | −1.864 |
| 7.050 | 0.313 | −1.630 |
| 7.000 | −0.074 | −1.249 |
| \(4\sqrt3=6.9282\) | −0.868 | −2.183 |

I checked continuity of the two-dimensional wave space over 500 successive intervals. The smallest overlap between successive spaces was 0.9988. The gathered electric arrows of the continued waves remained transverse, meaning perpendicular to their direction of travel.

The continued wave reaches zero group speed at approximately 7.00812 cube edges.

At precisely \(4\sqrt3\), the first three positive frequency pairs are approximately 1.020597, 1.081643 and 1.101616. The code selects the third. Its selected pair cannot produce every requested transverse arrow. `sheet_pattern` raised its own assertion when I requested one such arrow.

There are therefore two separate findings.

1. The function that identifies the wave fails near the proposed minimum.
2. Following the original wave correctly still gives a reversal of its packet's direction near that minimum.

The registered T116 settings avoid this particular selection error. Their scores stand.

`arrow_web.py:245–248` also calculates a run length by dividing distance by the selected speed and then uses `range(ticks)`. A negative speed can therefore produce a run of zero steps without an error, if the selected pattern otherwise passes construction.

Interpretation. The candidate has a serious short-wave problem along the very direction used to motivate the shortest wavelength. T116 reports trouble at wavelength 8, but it does not discover this problem. Its wall layout does not support the body-diagonal direction at all.

This is the most important new calculation in my review.

### 1.2 The claimed shortest wavelength is a geometric construction, not a consequence of the rule

Exact.

`src/graphity/two_path.py:14–16` says

> light on her lane makes one turn in three box-diagonal steps and advances 4 root 3 cube edges doing it

H26:150 calls this the shortest wave.

But H:278–280 already contains the necessary qualification

> the winding is a path of ours that the steps allow and no rule yet makes light follow

Three suitably chosen steps of length \(\sqrt6\) have total traveled length \(3\sqrt6=7.3485\) and an axial advance of \(4\sqrt3=6.9282\). The geometry is correct.

The wave update neither demands that sequence of steps nor establishes that its axial advance is the minimum wavelength.

Changing `SHORTEST_WAVE` in T115 changes the recorded unit, not its brightness calculation.

Interpretation. The previous review corrected this distinction in the hypothesis. The stronger version has returned in the new module, the two registrations and the new handoff.

### 1.3 The two-slit measurement is misstated in both registrations

Published and exact.

P:608–611 and 748–751 say

> the pattern keeps its form wherever the screen stands

H26:153 repeats the assertion.

For two narrow coherent openings separated by \(a\), a distant screen at distance \(D\), and a position \(y\) across it, the approximate route difference is

\[
\Delta r \simeq \frac{ay}{D}.
\]

Bright bands occur at \(\Delta r=m\lambda\), giving a physical spacing on the screen of approximately

\[
\Delta y=\frac{\lambda D}{a}.
\]

Move the screen twice as far away and the physical spacing approximately doubles.

The rule about whole wavelengths of route difference survives under the ideal assumptions. The pattern in screen coordinates does change.

OpenStax, University Physics, section 3.1 shows the construction of the two routes and the condition on their difference in its discussion of Young's experiment and accompanying figures.

Finite openings also give a brightness envelope. Nearby screens can have additional structure.

For two nearby wavelengths of equal intensity, with the detector averaging over their difference in frequency, the idealized result is proportional to

\[
1+\cos(2\pi\bar{k}\Delta r)
       \cos(\pi (k_1-k_2)\Delta r),
\]

where the \(k\)'s here count cycles per unit length.

The fine bands fade, disappear and return as the route difference grows.

Milster, University of Arizona, Coherence Part A, slides 5A-9 to 5A-14 treats two frequencies arriving from each pinhole, the detector's integration time, and addition of the two resulting fringe patterns. Delft's Optics textbook, chapter 5 explains the time average in the intensity calculation.

T115 changes the mean route while independently sweeping the route difference. A physical screen generally changes both together, along with the intensity reaching it.

Interpretation. T115 has a valid mathematical question. Its literal description of the screen movement and of what a measurement fixes is too strong.

### 1.4 The T115 calculation is right, and its central result is compulsory

Exact.

For two versions, write

\[
k_1=1,\qquad k_2=1-\frac2m.
\]

At route length \(r\), the arriving arrow is

\[
A(r)=e^{2\pi i r}+e^{2\pi i(1-2/m)r}
=2e^{2\pi i(1-1/m)r}\cos(2\pi r/m).
\]

The slow factor has a signed period \(m\). Its brightness peaks every \(m/2\).

Let \(R=(r_1+r_2)/2\), \(\Delta=r_1-r_2\), and \(B=\cos(4\pi R/m)\).

Expanding the brightness of the two routes gives

\[
\begin{aligned}
|A(r_1)+A(r_2)|^2={}&4+4B\cos(2\pi\Delta/m)\\
 &+2\cos(2\pi\Delta)\\
 &+2\cos(2\pi(1-2/m)\Delta)\\
 &+4B\cos(2\pi(1-1/m)\Delta).
\end{aligned}
\]

Every term that comes from interference between the two routes has a fine spacing. The slow term is entirely the sum of the separate route brightnesses.

The mean route is chosen to be \(651m\) plus the registered offset. This gives exactly the five readings

\[
1,\quad 1/\sqrt2,\quad 0,\quad -1/\sqrt2,\quad -1.
\]

The 651 also aligns the larger crowds because it is divisible by 7 and 31.

The registration's choice of signed period \(m\) is indeed favorable to the proposed explanation. Taking the spacing between intensity peaks instead would make its comparison worse.

I obtain the following words at each of \(m=10,20,40,80\).

| Versions | Registered word | What determines it |
|---|---|---|
| 1 | CARRIER ONLY | One fine frequency |
| 2 | DEPENDS ON DISTANCE | Exact cosine above |
| 8 | DEPENDS ON DISTANCE | Range of 0.5 |
| 32 | DEPENDS ON DISTANCE | Range of 0.125 |

The one-version control also passes its separate requirement.

P:666–669 gives the held-out prediction for 80 as 0.707 and −0.707, each within 0.001. Both pass.

There is a smaller reporting error at P:698 and `RESULTS.md:113`

> the largest miss 4 parts in 10^13

The miss against the written number 0.707 is approximately 0.000106781. The much smaller error is against the unrounded cosine. The distinction does not change the pass.

Interpretation. The held-out 80 checks implementation and arithmetic. There was no live uncertainty about whether the formula would continue to hold at 80.

### 1.5 T115 says it spreads turn lengths evenly. It spreads their reciprocals evenly

Exact.

`src/graphity/two_path.py:9–11`

> turn lengths run evenly from the shortest wave up to a little longer

The implementation at line 44 is

```python
return 1.0 - 2.0 / m + (2.0 / m) * np.arange(n_versions) / (n_versions - 1)
```

That is an even spacing in wave number. Turn length is its reciprocal.

P:619–621 describes the code correctly. `TOY.md:101`, `RESULTS.md:113`, H26:152 and the crowd discussion use the other description.

With two versions this distinction does not change the endpoints. With many versions it changes the distribution, the exact recurrence and the closed form used in the crowd look.

### 1.6 T115 promises measurements that its reader does not always make

Exact.

P:638 promises

> the same at twice and at half that spacing

`src/graphity/two_path.py:104` returns `nan` for the twice-spacing value whenever the window contains an odd number of slow cycles.

That happens for the 8- and 32-version crowds. There are 40 such rows across the four CSV files.

A second issue is `scripts/analyse_t115.py:25–30`. The written WRONG SPACING condition asks whether another spacing reaches the threshold at every offset. The reader considers only the single strongest spacing at each offset, and requires the same winner throughout.

A persistent second-strongest spacing could satisfy the written condition and be missed.

Neither issue changes the scored two-version result.

The whole-cycle test at `tests/test_two_path.py:27–34` also checks each version's cycles without directly checking the half-sums of frequencies that occur when the two route lengths move oppositely. The registered inputs happen to satisfy the necessary condition.

### 1.7 The larger-crowd look does not show that no light arrives anywhere

Exact.

N:8590–8596 says

> sends no light anywhere

`LOG.md:108` says

> a crowd spread in turn length is in step only at the source

For \(n\) equally spaced wave numbers, the one-route brightness divided by its value at the source is

\[
\left[
\frac{\sin(2\pi\rho n/(n-1))}
 {n\sin(2\pi\rho/(n-1))}
\right]^2,
\]

where \(\rho\) is distance in slow pulses.

It is nonzero at ordinary distances. At 2,048 versions it is about 0.405 at 0.25 pulses and \(2.36\times10^{-6}\) at 100.25 pulses.

It returns to exactly one at 1,023.5 pulses.

The notebook also changes the sampled distances 10.25 and 100.25 into 10 and 100. Those changes matter for an oscillating function.

The stated large-crowd upper bound is for the limiting approximation. It is not a global upper bound on the finite sum, which revives.

`sandbox/two_path_crowd_look.py:70` implements “two figures” as a relative tolerance of 5%. Those are different requirements.

E1 follows from the chosen frequencies and offsets. E2 and E3 reproduce the finite sum and miss the written last estimate. That failure is correctly recorded.

Interpretation. What this establishes is a serious coherence problem for a stationary, equally weighted spread of rates. There is no evolution in time or calculation of energy flowing through a detector here.

### 1.8 The directions look overstates its own theorem

Exact.

N:8653–8656 and `LOG.md:109` conclude

> two routes interfere at the spacing of whatever turns along the route, and at no other

The script's own equation at `sandbox/two_path_directions_look.py:15–19` gives a counterexample to that wording.

If versions have rates 0.8 and 1, one term between the routes varies at the mean rate 0.9. No version has that rate.

The correct statement is that, with the fixed starting phases and positive narrow range of rates used here, the between-route frequencies remain in that narrow range.

E1 and E2 are the identity

\[
\sum_j e^{i\phi_j}e^{2\pi ir}
=e^{2\pi ir}\sum_j e^{i\phi_j}.
\]

E3 is the expansion of the squared sum. The random starting directions test the implementation, not the general proposition. Exact cancellation of the common sum is also possible, in which case normalized visibility needs separate handling.

### 1.9 T116's wall does reflect some of the incoming wave

Exact.

`src/graphity/arrow_web.py:19–24` says

> the wall swallows, it does not reflect

and shortly afterwards

> this wall sends a little back along itself

The mask sets arriving values to zero. That does not demonstrate that a wave traveling through this update rule sees a reflection-free boundary.

I ran an additional flat, completely closed wall against the same web with the wall removed. I used a narrow transversely uniform box and the registered sheet, border, propagation time and wall position.

I measured the squared difference of the two states in a region upstream of the wall, from eight wavelengths before the origin to two before it, divided by the initial state's squared size.

| Wavelength | Upstream difference |
|---|---|
| 8 | 2.65% |
| 16 | 0.415% |
| 24 | 0.473% |
| 32 | 0.968% |

These are measurements of a disturbance sent back into the upstream region. They are not calibrated physical reflection coefficients.

The claim of no reflection is false for this implementation.

The statement that the both-open field is within about 1% of the sum at wavelength 8 is also too broad. The registered diagonal case reaches 4.45%.

### 1.10 Linearity does not guarantee the T116 reading

Exact.

N:8617–8619 says

> Those rules are lossless and add, so two routes interfere at the wave's own length at every distance

Let \(E_1,E_2\) be complex vector fields at a detector. If the actual combined field is \(E_1+E_2\), then

\[
C=\frac{\operatorname{Re}(E_1^\dagger E_2)}
{\lVert E_1\rVert\lVert E_2\rVert}.
\]

This guarantees \(-1\le C\le1\) when both fields are nonzero.

Getting the particular cosine of the geometric route difference additionally requires appropriate relative polarization and phase propagation.

Opening and closing slits changes the evolution operator. The operations

\[
U_{12}^t E,\qquad U_1^t E+U_2^t E
\]

need not agree even if every operator is linear.

The saved results demonstrate it. `results/t116_slits_box_x_l08.csv:4` contains a maximum \(C\) of about 1.0895. `results/t116_slits_box_xy_l08.csv:2` contains a minimum of about −1.0325.

The registered coefficient `v_wave` is a fitted cosine coefficient. It is not constrained to be a physical fringe visibility between zero and one.

I independently opened each slit alone in the wavelength-8 diagonal case. The assumed mirror image agrees to about \(4\times10^{-15}\). That shortcut is sound in this symmetric example.

The more important difficulty survives when the two single-slit fields are added exactly.

| Tick | Actual both-open coefficients at the three screens | Exact sum of single-slit fields |
|---|---|---|
| 70 | .033, .471, .572 | .028, .454, .584 |
| 80 | .049, .353, .568 | .046, .341, .585 |
| 90 | .229, .525, .488 | .230, .525, .511 |
| 100 | −.069, .683, .507 | −.066, .730, .530 |

Interpretation. The wavelength-8 trouble cannot be explained entirely by the difference between the one-open and both-open walls. The choice of observation time matters substantially.

### 1.11 T116's claim of accuracy is wider than its results

Exact.

P:892–895 says

> the same at three screen distances and in two directions, to a few percent

`RESULTS.md:114` and H26:25 repeat it.

Here is my complete reading of the eight registered settings. In the table, \(x\) is a cube-edge direction and \(xy\) is a face-diagonal direction.

| Web, direction, wavelength | Fitted coefficients at 3, 4.5 and 6 wavelengths | Best fitted wavelength divided by input | My word |
|---|---|---|---|
| Cube x 24 | 1.007, 1.011, 1.003 | .993, .988, .990 | STANDARD |
| Box x 16 | .920, 1.003, .987 | .995, .995, .998 | STANDARD |
| Box x 24 | 1.015, .986, 1.002 | 1.000, .998, 1.002 | STANDARD |
| Box xy 24 | 1.013, .994, .988 | .978, .979, .978 | STANDARD |
| Box x 32 | .991, 1.005, .992 | 1.002, .986, .995 | STANDARD |
| Face x 24 | 1.004, 1.006, 1.003 | .994, .990, .993 | STANDARD |
| Box x 8 | .955, .966, .955 | .982, 1.020, 1.065 | MIXED |
| Box xy 8 | .049, .353, .568 | .836, .818, .909 | DEPENDS ON DISTANCE |

STANDARD abbreviates the registration's STANDARD AT THE WAVE'S OWN LENGTH.

All registered words agree with the record. The written range of 0.93 to 1.04 misses one of the fifteen scored and control readings. The record acknowledges that miss.

Three qualifications matter.

- An error of nearly 8% in the coefficient at wavelength 16 exceeds the ordinary meaning of “a few percent”.
- Only wavelength 24 was scored in both directions.
- The reader does not report the residual of the fitted cosine, meaning the size and shape of what the fit fails to explain. A good coefficient can coexist with a poor pattern.

P:872 says the held-out result shows

> the reading does not get worse

The maximum coefficient error improves from .0795 to .0154 to .0094 along the three axial sizes. The maximum wavelength error instead changes from .005 to .002 to .014.

The held-out range permits worsening relative to 24. It verifies a bound at 32, not monotonic improvement of both measurements.

The reader has a smaller boundary bug at `scripts/analyse_t116.py:21–22`. In ordinary Python arithmetic, `abs(1.05 - 1.0) <= 0.05` is false. Both 1.05 and 0.95 need care if the stated inclusive boundary is intended. None of the saved words changes.

### 1.12 The proposed speed of the long waves is correct, with important qualifications

Exact.

I checked the node independently on the cube, face, body and box steps.

The two collections of three field patterns in `arrow_web.py:56–69` are orthogonal. The combined projection \(P\) obeys \(P^2=P\), so \(S=2P-I\) obeys \(S^2=I\). The unmasked update preserves squared size.

For these symmetric step sets,

\[
\sum_h \hat h\hat h^T=\frac d3 I.
\]

Projecting the first-order propagation onto the six field patterns gives two transverse waves of each sign, at speed half the step length, and two stationary combinations.

The other internal modes have not disappeared. At zero wave number their update eigenvalue is −1 rather than +1.

My independently calculated long-wave speeds, in cube edges per tick, are 0.5, 0.707107, 0.866025 and 1.224745 for the four webs respectively.

Exact. On the box web I obtain the following. Phase speed is frequency divided by wave number. Group speed was defined in finding 1.1.

| Wavelength | Axial phase speed | Axial group speed | Face-diagonal phase speed | Face-diagonal group speed |
|---|---|---|---|---|
| 6.928 | 1.112 | .618 | 1.136 | .556 |
| 7 | 1.117 | .665 | 1.142 | .652 |
| 8 | 1.157 | .952 | 1.176 | 1.027 |
| 16 | 1.212 | 1.184 | 1.215 | 1.195 |
| 24 | 1.219 | 1.208 | 1.221 | 1.212 |
| 32 | 1.222 | 1.216 | 1.223 | 1.218 |

This suggests nearly ordinary interference at the longer wavelengths and appreciable direction-dependent distortion at 8.

I also made an independent approximate diffraction calculation. I found the wave number in each outgoing direction at the incident frequency, then used the phase of the outgoing ray that reaches each registered screen point. I omitted the wall response and finite packet.

That approximation predicts fitted coefficients near .99–1.00 at the longer wavelengths. At wavelength 8 it predicts approximately .91, .87, .85 axially and .94, .90, .88 diagonally. The corresponding fitted lengths are about 1.07–1.10 and .90–.93 respectively.

Interpretation. Direction-dependent propagation provides a reason to expect trouble at 8. It does not on its own predict the very small .049 on the nearest diagonal screen. The actual calculation includes additional effects that the simple outgoing-wave approximation leaves out.

### 1.13 The published cube-node match holds, but the recorded count of relabelings is wrong

Exact and published.

The earlier note `docs/reading/notes/2026-12-23_prior_work_arrow_node_on_diagonals.md:96–97` says

> 96 such relabelings exist; 768 if signs may flip

I opened the transmission-line matrix method article, section “A 3D symmetric condensed node”, including its displayed block matrix and \(S_0\).

I constructed that matrix independently, converted the repository's travel-direction labeling to common port labeling, and enumerated all graph isomorphisms preserving its nonzero entries and their signs.

I counted 48 relabelings without additional sign changes. I counted 768 signed equivalences when sign assignments are allowed. I obtained the same unsigned count by comparing the printed matrix with itself.

The important equivalence survives. The count without signs does not.

`tests/test_arrow_web.py:24–33` checks magnitudes, nonzero counts and forbidden positions. It does not check the signed matrix equivalence. Reversing every sign would pass that particular test.

I did not independently obtain the body of Johns's original 1987 paper.

### 1.14 T113's wave boundary is not a swallowing boundary

Exact.

`scripts/make_t113_configs.py:12–13` says

> nothing reflected at the ball's edge has come back to any probe

`src/graphity/falloff.py:148–157` sets the field outside the permitted region to zero on every step. This is a fixed-value boundary. For the ordinary wave equation it reflects.

The runner tries to avoid the returning wave by stopping early. Its estimate uses the long-wave speed as a strict limit on the earliest influence.

I ran the steady source with radii 16 and 24 for the same first 28 ticks, reading the radius-4 shell. At tick 22 a difference was already apparent. At tick 28 the two shell means differed by approximately \(7.85\times10^{-5}\), against a field of approximately .04672.

This is small. It disproves “nothing”.

The walk really does lose what passes out of the ball. The two boundaries have different meanings.

The wave can also continue ringing forever in the finite undamped system. Its reported settled height is a finite-window measurement.

### 1.15 T113's squared-slope reading cannot distinguish a vibrating source from the transient of a steady source

Exact.

This is a control already available in the result files.

I fitted the saved `slope2` of the steady wave using exactly the distances registered for the vibrating wave.

| Radius | Steady source, squared slope exponent | Registered vibrating source |
|---|---|---|
| 16 | −1.775 | −2.294 |
| 24 | −1.974 | −2.177 |
| 32 | −2.008 | −2.122 |
| 48 | −2.041 | −2.064 |
| 64 | −2.144 | about −2 |
| 96 | −2.088 | −2.035 |

The steady-source control also reads LIKE A LAMP at every size from 24 up.

At radius 32 I performed two further checks.

- Squaring the slope at each tick and then averaging gives −2.0079.
- Averaging the field first, then squaring its slope, gives −4.0632.

I independently solved the stationary difference equation on the same radius-32 ball with a numerical linear solver. Its squared slope gives −4.0847.

The stationary calculation has the expected explanation. If

\[
h(r)=A/r,
\]

then

\[
|\nabla h|^2=A^2/r^4.
\]

For an outgoing periodic wave \(A\cos(kr-\omega t)/r\), the time-averaged squared slope contains both a term proportional to \(k^2/r^2\) and one proportional to \(1/r^4\).

The transient generated by switching on the steady source also contains traveling waves.

Interpretation. T113 measures the result of its prescribed averaging operation. That operation is sensitive to unresolved motion even when the source itself is steady. This is missing from P:579–588, H:535–538, `ASSUMPTIONS.md:25–28`, `RESULTS.md:112` and `STATE.md:440–447`.

The result does count against the specific proposal that a freely spreading periodic ripple's squared slope directly supplies a \(1/r\) clock slowdown. It does not dispose of swinging links generally.

### 1.16 T113's edge correction is a model-dependent approximation

Exact and published.

P:382 calls the added radius

> the known effect of an edge that swallows

The coefficient 0.71 is recognizable. Aronson's paper on diffusion boundary conditions explains the extrapolation distance of approximately 0.7104 transport mean free paths for the plane-boundary Milne problem.

That is a continuous transport calculation under stated assumptions. The coefficient does not become an exact boundary correction for this discrete walk on a ball.

For this walk, the correlation between headings \(j\) ticks apart is \((1-q)^j\). Summing the correlations gives the long-time diffusion constant

\[
D=\frac{2-q}{3q}.
\]

The web has one point per two cubic units of volume. The infinite-space diffusion approximation for a unit steady release is consequently

\[
h(r,t)=\frac{1}{2\pi Dr}
\operatorname{erfc}\left(\frac r{\sqrt{4Dt}}\right).
\]

Its limiting height is proportional to \(1/r\). The half-arrival time obeys \(t_{1/2}D/r^2\simeq1.099\).

A spherical boundary held at zero changes the steady solution to

\[
h(r)=\frac{1}{2\pi D}
\left(\frac1r-\frac1{R_e}\right).
\]

This explains division by \(1-r/R_e\).

For the ordinary wave counterpart, before a returning wave, the continuous solution is

\[
h(r,t)=\frac{1}{2\pi c^2 r}
\,\mathbf{1}_{t\ge r/c}.
\]

Both expected height laws were therefore available in advance. Their arrival laws differ.

I repeated the height fits without the registered correction and with a zero-height edge at the actual radius.

| Walk at radius 96 | Registered correction | No correction | Edge at actual radius |
|---|---|---|---|
| Turn 1 | −.9964 | −1.2653 | −.9925 |
| Turn .25 | −1.0243 | −1.2820 | −1.0092 |

For turn .25 at radius 16, replacing the extrapolated edge with the actual radius changes the fitted slope from approximately −1.160 to −.993. That changes the word.

At radius 32 with turn .25, the registered fit is −1.079. Fitting from 4 to \(R/3\) gives approximately −1.136. Fitting from 8 to \(R/2\) gives approximately −1.022.

The word can change with the fit interval.

There is also significant directional variation within some shells. At radius 96, turn .25 and distance 8, the difference between the highest and lowest saved heights is about 3.4 times the shell mean.

P:390–393 promises the shell spread as an additional reading. The runner saves extrema, but `scripts/analyse_t113.py:47–86` does not calculate the spread or report that example.

Interpretation. The main large-radius result is compatible with the familiar \(1/r\) law. The particular success or failure at small radius is sensitive to assumptions that need their own checks.

### 1.17 The walk-arrival replacement misses one of the sizes said to fit

Exact.

P:575 and `STATE.md:463–464` say the replacement

> fits every size from 48 up

The saved arrival-edge output at turn .25, radius 48 gives

- Measured slope 1.6124.
- Formula 1.5577.
- Difference .0547.

This exceeds the look's stated .05 comparison.

The four later cloud differences are inside .05. The record correctly says those four had no separately registered pass mark.

The second run of `sandbox/walk_arrival_edge_look.py` deserves a separate assessment.

Lines 18–35 explain that E4 originally used an effective radius of one million with 6,000 terms, then changed to 4,000 and introduced tolerances of .03 and .02.

That is a sensible numerical repair, transparently disclosed. The original calculation has a second problem at line 59. The lower search limit of \(10^{-9}\) already exceeds the correct dimensionless half-time of approximately \(1.76\times10^{-11}\) for distance 4 and radius one million.

Increasing the number of terms alone would not repair it.

The second run gets dimensionless half-times near 1.079–1.097 and a slope near 1.992. The infinite-space answer can be obtained directly without an oversized finite ball.

E1 and E2 pass. E3 fails at four successes out of eight. E4 passes under the revised specification.

There is a reproducibility trap now. Lines 87–88 read every available walk CSV and line 129 still requires six successes. A fresh run against the joined repository tests twelve runs against the old six-success threshold.

Interpretation. Run 2 is a legitimate diagnostic calculation. Its E4 success is post-result evidence. It should stay separate from the original expectations.

### 1.18 T113's registered words reproduce

Exact.

For completeness, these are my calls. The radii are 16, 24, 32, 48, 64 and 96 in order.

| Rule and quantity | 16 | 24 | 32 | 48 | 64 | 96 |
|---|---|---|---|---|---|---|
| Walk 1 height | 1/r | 1/r | 1/r | 1/r | 1/r | 1/r |
| Walk 1 arrival | Other | Other | Other | Other | Other | Other |
| Walk .25 height | Other | Other | 1/r | 1/r | 1/r | 1/r |
| Walk .25 arrival | Other | Other | Other | Other | Other | Other |
| Steady wave height | 1/r | 1/r | 1/r | 1/r | 1/r | 1/r |
| Steady wave arrival | Unread | Other | Other | Fixed | Fixed | Fixed |
| Vibrating squared slope | Other | Lamp | Lamp | Lamp | Lamp | Lamp |

Here 1/r, Fixed and Lamp mean the registered ONE OVER DISTANCE, AT A FIXED SPEED and LIKE A LAMP.

The held-out numbers also agree.

| Radius 96 quantity | My reading | Registered range |
|---|---|---|
| Walk 1 falloff | −.9964 | −1.010 to −.985 |
| Walk 1 arrival | 1.6166 | 1.58 to 1.67 |
| Walk 1 distance times height | .4738 | .472 to .477 |
| Walk .25 falloff | −1.0243 | −1.040 to −1.015 |
| Walk .25 arrival | 1.6539 | 1.62 to 1.76 |
| Walk .25 distance times height | .0684 | .0679 to .0689 |
| Steady falloff | −.991 | −1.000 to −.965 |
| Steady arrival | .960 | .94 to .98 |
| Steady distance times height | .1980 | .196 to .200 |
| Steady distance over half-time | .8671 | .859 to .876 |
| Vibrating squared slope | −2.0348 | −2.07 to −1.99 |

All eleven are inside. All six called words hold. The .25 walk arrival word was explicitly left uncalled.

The original SPREADS SLOWLY prediction fails twelve times.

What remained open in this experiment was the size of the discrete deviations, the effect of the edge, the response of the persistent walk, the near-source region, the time windows and the particular finite-size fits.

Nothing in it identifies the release with gravity's measured field, provides a physical unit of time, or derives a coupling between the field and a clock.

One small implementation defect remains at `src/graphity/falloff.py:172–175`. It documents an infinite diffusion constant at turn zero but direct evaluation with a Python zero divides by zero. The runner avoids that call.

### 1.19 The clock-and-angle calculation is cited for the opposite of what it calculated

Exact.

H:486–488 and `STATE.md:387` say shorter links at unchanged count leave light

> unbent

and cite B3.

`sandbox/clock_and_angle_look.py:45–46` specifies B3 as

> the angles turn light AWAY from the mass

That is what the numerical result gives.

A3 is the no-turn calculation. Its assumed slowness is \(1+u-u=1\). The cancellation is supplied in advance.

My assessment of the six expectations is as follows.

| Expectation | Assessment |
|---|---|
| A1 | The ray tracing checks the imposed slowness \(1+u\). |
| A2 | The ray tracing checks the imposed slowness \(1+2u\). |
| A3 | Constant propagation speed is an identity in the specified input. |
| B1 | A genuine numerical check of the sum of the triangle-angle deficits for the chosen geometry. |
| B2 | Uniform scaling of a complete triangle preserves its angles by geometry. |
| B3 | The net sign reverses. Testing an aggregate does not establish that every individual angle changes sign exactly. |

B1 gives about .9644 of the infinite-region expression, and approximately the stated answer when the finite region is used.

There is another overstatement at H:676–678. Scaling every length of the triangles preserves angles. Scaling only the links incident on a point while leaving their opposite sides unchanged generally changes those angles.

Interpretation. The sign and size of a measured bend constrain a complete propagation rule. They do not select the assistant's separate bookkeeping of clock effects and angle effects.

### 1.20 The swinging-rope result includes the desired equality as a leading-order assumption

Exact.

`STATE.md:431–432` says

> the two shares come out equal exactly when the rope's swing runs at light's speed

H26:139 gives a similar reading.

`sandbox/swinging_rope_look.py:17–22` specifies three assumptions.

1. A traveling disturbance on the rope has speed \(c_{\rm rope}\).
2. A runner constrained to the moving rope has total speed one.
3. The rope has the particular standing-wave shape \(A\sin(kx)\cos(c_{\rm rope}kt)\).

For small slope amplitude \(Ak\), averaging the squared spatial and time derivatives gives

\[
s\simeq\frac{A^2k^2}{8},
\qquad
p\simeq c_{\rm rope}^2\frac{A^2k^2}{8}.
\]

Thus \(p/s\simeq c_{\rm rope}^2\) follows from the setup.

The definitions at lines 94–96 also give the exact arithmetic identity

\[
\text{light lateness}=\frac{p+s}{1-s}.
\]

The output itself contains the counterexample to exact equality.

| \(Ak\) | Rope speed | \(p/s\) | Light lateness divided by pace lateness |
|---|---|---|---|
| .004 | 1 | 1.00001 | 2.00000 |
| .04 | 1 | 1.00085 | 1.99955 |
| .04 | .5 | .25004 | 5.00037 |
| .4 | 1 | 1.09176 | 1.95345 |

E1 through E4 meet their written tolerances. E4 is the most independent numerical information of the four.

The calculation runs a traveler on a periodic moving curve. It does not build the proposed closed clock. The distance between the fixed nodes and the instantaneous length of the prescribed curve also do not implement an exactly inextensible rope. The code uses a mean arc length.

Published. Will's review, section 4.1.2 and the Cassini discussion on page 43 reports the Doppler tracking result

\[
\gamma-1=(2.1\pm2.3)\times10^{-5}.
\]

This is correctly quoted in the prior-work note. It measures a parameter controlling the propagation delay in a specified gravitational model. It does not directly measure the two rope quantities.

The notebook's inference at N:7478–7483 that Cassini therefore measures the speed of a rope's swing to two parts in 100,000 requires a derivation connecting the rope model to that observation. Even accepting its simplest proposed identification, taking a square root changes the fractional uncertainty.

Interpretation. This look identifies a possible leading-order mechanism worth testing. It has not derived the observed gravitational delay.

### 1.21 The row-end look does not measure how much wave passes through

Exact.

`sandbox/wave_past_row_ends_look.py:29` and `LOG.md:105` conclude

> nothing here is blocked

The measured number at lines 101–104 is

\[
Q=\frac{\sum_t N\,\overline{u(t)}^2}
        {\sum_t\sum_j u_j(t)^2}.
\]

It measures how nearly the values across a line move together.

Multiplying every transmitted value by one millionth leaves \(Q\) unchanged. A nearly completely blocked wave could score one.

The control's uniformity largely follows from symmetry. Along the added rows the minimum is approximately .986. Across a pair of extra rows the four results are .0195, .4982, .8523 and .9616.

The phase-delay model predicts 0, .5, .8536 and .9619. This is good agreement.

The header's claim that spreading “can only raise the share” is contradicted by the last three comparisons.

The code demonstrates a phase disturbance past the row ends in this scalar square-grid model. It has not measured transmitted energy, reflected energy, particle passage, or gravitational-wave blockage.

### 1.22 The sheet-of-stores arithmetic omits the unmatched row from its total

Exact.

`sandbox/sheet_size_options_look.py:9–12` defines \(D\) as the number of rows turned into light for each unmatched row.

Lines 77–84 then calculate total stores as

```python
stores = n_light / k
```

That counts the stores going into light.

Under the stated one-store-per-matter-position assumption, total stores are

\[
N_{\rm stores}=N_\gamma/k+N_b.
\]

At \(k=1\) the correction is negligible. At \(k=10^9\), an example included in the script, the omitted term increases the quoted total by approximately 61%.

The claim at line 84 that sufficiently high \(k\) allows the sheet to fit the mass budget of the largest black hole also fails under the script's own fixed-proton-mass assumption. The unmatched row alone already exceeds that budget.

The circular sheet and zipper-cell formulas likewise use leading approximations that neglect the unmatched portion and, for intersecting seams, shared positions.

### 1.23 Photon counts are treated as a measured energy budget

Exact.

`sandbox/sheet_size_options_look.py:96–98`, its drawing at lines 62–63, and N:8420–8425 claim

> Short by about 80 powers of ten, in the matter and in the light.

The script divides the number of photons by a quantity expressed as energy in curl units.

No conversion between those units has been established. A photon count does not give an energy without a spectrum or at least a mean photon energy at a specified time.

There is a related inconsistency at N:8384–8388. A store calibrated to a proton's mass does not imply a photon yield near one. The notebook itself subsequently acknowledges that the answer depends on temperature.

N:8425 also says a bond worth 5,508 count units is

> about 2,750 times each

of two one-unit loops. It is 5,508 times each, or 2,754 times their combined value.

N:8426–8428 treats twelve cubes as having 36 distinct faces. That is a bulk accounting convention suitable for a periodic tiling. A finite \(2\times2\times3\) block has

\[
3(2)(3)+2(3)(3)+2(2)(4)=52
\]

distinct faces and 104 face diagonals.

The drawing and explanation should identify which counting convention they use.

### 1.24 The sky inputs are mostly reasonable approximations, but several meanings have changed

Published and exact.

I checked the inputs in `sandbox/sheet_size_options_look.py:14–23`.

| Input | Independent check | Assessment |
|---|---|---|
| Matter-to-light ratio \(6.1\times10^{-10}\) | Particle Data Group, Big Bang nucleosynthesis review, discussion of the baryon-to-photon ratio gives approximately \(6.12\times10^{-10}\). | Good for ordinary baryon number divided by background photon number. |
| Background photons \(4.11\times10^8\) per cubic meter | PDG astrophysical constants, page 1 lists 410.7 per cubic centimeter. | Correct. |
| Observable radius \(4.40\times10^{26}\) m | Western Washington University, Cosmic Evolution, page 11 gives approximately 46.5 billion light-years for the present particle horizon. | Reasonable rounded cosmological estimate. |
| Solar mass \(1.19\times10^{57}\) proton masses | PDG gives \(1.98841\times10^{30}\) kg. NIST 2022 constants, page 2 gives \(1.67262\times10^{-27}\) kg for the proton. | Correct to the stated precision. |
| Largest black hole \(10^{11}\) solar masses | Carr, Kühnel and Visinelli, introduction reports an estimate of \(7\times10^{10}\) for TON 618. The Cosmic Horseshoe study reports approximately \(3.6\times10^{10}\). | Useful generous scale. I did not establish \(10^{11}\) as a measured current record. |
| Number of stellar black holes \(4\times10^{19}\) | SISSA's description of the Sicilia et al. study gives that estimate and describes the population model. | Correct as a published estimate. |
| Initial lumps \(10^{-5}\) | NASA's COBE science discussion describes temperature differences of about one part in 100,000. | The measured temperature contrast cannot be assigned directly to a seam width, occupied fraction or matter density difference at every scale. |

The script's arithmetic using those rounded inputs gives

- Volume approximately \(3.57\times10^{80}\) cubic meters.
- Background photon count approximately \(1.47\times10^{89}\).
- Ordinary baryon count approximately \(8.95\times10^{79}\).
- Baryonic mass approximately \(7.52\times10^{22}\) solar masses.
- \(Dk\simeq1.639\times10^9\).

E1 holds as arithmetic. E2 gives the stated disk radius of approximately \(3.28\times10^9\), approximately \(2.06\times10^{10}\) positions on its edge, and a matter deficit of approximately \(4.34\times10^{69}\).

E3 has the missing-row problem. E4 solves for \(k\simeq32,787\) after assuming a cell width of 100,000. E5 lacks the conversion from photon count to energy.

Interpretation. The round sheet with a single surplus edge and the stated calibration fails to supply both counts. A long ribbon or a tiled sheet can satisfy the two counting constraints because their dimensions and yield are available to adjust. None demonstrates an energy source or passes a parent-black-hole mass budget under the fixed calibration.

A closed Klein bottle also has no boundary edge in the ordinary geometrical sense. A surplus seam needs a specified construction.

### 1.25 An unchanging rule does not imply that every possible start recurs

Exact.

H:638–641, N:8298–8302 and `STATE.md:543–545` say

> her “the rules never change” is that condition

The condition is that each possible start retains a chance of appearing.

A counterexample is a machine that chooses one fair random bit at its first step and then repeats that bit forever.

The rule never changes. At every numbered position the probability of zero is one half. Nevertheless, half the histories never contain zero.

Independence of trials would be sufficient. So would a suitable positive lower bound on the conditional probability after every history. Neither follows from an unchanged rule.

A fixed deterministic rule can also settle into one repeating state and abandon other possible states.

The claim at N:8330–8331 that the chance of a given start appearing only once is zero needs the same qualification.

The finite-set argument that at least one kind recurs in an infinite chain is correct.

Published. Aguirre and Tegmark, section II.D and page 9 make assumptions about the ensemble. Their example of \(10^{1000}\) copies gives accuracy to 100 decimal places subject to a residual component of extremely small norm. It is not a universal count that makes any collection of versions obey the quantum probabilities.

### 1.26 Bell's result is stated without hypotheses it needs

Published and interpretation.

H:599–601 and N:7913–7916, 8135–8137 say

> a machine with one definite value at every point cannot give the measured quantum results

This is wider than Bell's result.

Locality and the relationship between the hidden state and the measurement settings are essential assumptions. Friedman et al., abstract and introduction explicitly examine the role of measurement independence in Bell inequalities.

The statement should identify what sort of machine is excluded. Giving each possible world amplitudes also does not by itself reproduce the observed correlations. A calculation of the joint outcomes and their weights is still needed.

### 1.27 An observation has been used to reject a wider class of flaws than it tests

Published and interpretation.

H:554–556 and N:7731–7739 classify two objections as measurements.

> every galaxy's field crossed them long ago

and

> A flaw ... blocks a gravitational wave

The first is a generalization from distance and age. Galaxies formed at differing times. The age of the universe is not the time for which every current galaxy has existed.

The second cites the coincident observations of gravitational radiation and light from the neutron-star merger of 2017.

The joint gravitational-wave and gamma-ray paper reports a delay of \(1.74\pm0.05\) seconds and derives important constraints on propagation.

That observation constrains the actual route and the relative propagation of those signals. It does not establish that no local defect could ever block, scatter or delay a wave.

The conversion of “beyond the reach” into “where the field is weak” at N:8119–8123 is an assistant-proposed replacement. The owner authorized suggested wording, but the replacement changes the physical proposal.

The record should retain the original question as open, subject to her instruction to table the flaws.

### 1.28 The claim that published geometry already supplies the particular web's lengths is too strong

Published and interpretation.

H:548–549 and N:7691–7697 say

> the lengths can be got out of her web by published mathematics, with a mass at the center

Regge calculus is a genuine relevant published framework. Hamber's review, the sections on deficit angles and the weak-field lattice expansion, describes curvature on a subdivision into flat pieces and an action built from their geometry.

A computation for this web would still need to specify the subdivision, admissible lengths, time direction, source action, boundary conditions and coordinate choices.

Stationarity of a vacuum curvature action alone does not supply the central mass. Stationarity is also not necessarily a minimum.

The published framework supports trying a derivation. The derivation for these links has not been supplied.

### 1.29 Several claims about the merge and the test numbering are factually wrong

Exact.

I compared both parents with 6fc490a.

| File | Finding |
|---|---|
| `PREREGISTRATION.md` | The laptop's T113 closure and the chat's T115 and T116 are present in sequence. |
| `RESULTS.md` | The newer T113 row correctly supersedes the older incomplete row. T115 and T116 are present once each. |
| `STATE.md` | Both sides' substantive additions are retained. Both earlier titles and the chat parent's obsolete instructions for finishing T113 were replaced. |
| `sandbox/NOTEBOOK.md` | Both lines of work survive in chronological sequence. |
| `sandbox/LOG.md` | Both sets of additions survive. |
| Other files | I found no additional file whose merged contents differed from both parents. |

`STATE.md:175` says

> no line of either side dropped but the older T113 row

The replacement of the obsolete six-line running status and the titles makes that literally false. The replacement was sensible.

All twelve T115/T116 CSV files and their twelve metadata files are byte-for-byte identical to the chat parent's committed versions. The twelve CSV files use CRLF. The T113 CSV blobs use LF. Python's CSV readers handle both. I found no numerical consequence.

Other record errors follow.

- P:355 says T111 and T112 are cited by the December 22 handoff. That handoff cites T111 at lines 81 and 91. I found no T112 there.
- H26:49 says the base `STATE.md` mentions both. It mentions T111, not T112.
- H26:49 says no file mentioned December 25. Even at 48494a5, `STATE.md:407` mentions the expected completion on December 25.
- The newest registered test after the merge is T116. T114 is a reported external registration whose original design was replaced. Its text and original executable experiment are absent.
- H26:147 says C1 has never run. H26:158 and the opening section say it has.
- H26:158 describes the repository's copy as predating the test. The current copy includes T116.
- H26:214 says the previously discussed independent author's identity is absent from the record. N:7160 identifies the relevant prior-work note.
- `STATE.md:487`, 528, 539 and 547 preserve statements that the work is uncommitted after the corresponding commits exist.
- `ASSUMPTIONS.md` has O187 for T113. I found no corresponding O entries for T115 and T116, despite rule 17.
- `STATE.md:182` counts three private page addresses. H26:45–48 contains four.

The last point matters before publication. I have deliberately omitted those addresses from this report.

### 1.30 The timing decision is reported three different ways

Exact.

H26:217 describes

> the timing rule dropped by her on 23 December

The December 25 handoff, line 29, lists

> A longer link takes longer to cross

as hers.

H:321–323, 377–379, `WITHDRAWN.md:119–120` and `STATE.md:357–358` give the more careful history.

Her actual December 24 words at N:6998 are

> the diagonal's length does not matter or change anything -> we can let this idea go.

Those words withdraw the claim that length has no effect. They do not uniquely select proportional crossing time. She had previously authorized running the proportional rule to see how it worked.

The defensible current status is a working rule for calculations, with the physical timing mechanism still open.

### 1.31 The arithmetic in the eleven-look handoff has one counting ambiguity and one definite off-by-one error

Exact.

I independently recounted the requested cases from H26:111–121.

#### L1. Closing triangles

I enumerated grid points, joined permitted steps, and counted unordered triples with all three sides present.

| Block | Face-diagonal triangles | Box-diagonal triangles |
|---|---|---|
| 1×1×1 | 8 | 0 |
| 2×2×2 | 64 | 8 |
| 2×2×3 | 96 | 16 |
| 3×3×3 | 216 | 64 |
| 2×2×6 | 192 | 40 |
| 10×10×10 | 8,000 | 5,832 |

The parity counts are 14 and 13 in the 2×2×2 block, and 18 and 18 in the 2×2×3 block.

Three body-diagonal steps cannot close because each coordinate changes by an odd amount on each step.

The main figures reproduce. These are overlapping possible triangles. They are not a count of particles that can coexist.

#### L2. Step closure and tiling

I reproduce 48 ordered three-step closures, 24 ordered two-step reversals and zero one-step closures.

Independently filling the twelve cubes with adjacent two-cube pieces gives 32 tilings, eight with two pieces along each of the three axes.

The statement about “six swaps of direction and two that swap nothing” needs a definition of what is being counted. Three directions have six permutations in total, one of which is the identity. A different set of labeled objects may yield eight operations.

#### L3. The mass pattern

H26:134 specifies the search. I used curl values \(c=3,\dots,8\), powers \(p=1,2,3\), electron cancellation of three thirds, up cancellation of two and down cancellation of one.

The normalized predictions are

\[
m_u=m_e\left(\frac{c-2}{c-3}\right)^p,\qquad
m_d=m_e\left(\frac{c-1}{c-3}\right)^p.
\]

Three settings at \(c=3\) cannot be normalized because the electron would have zero mass. Of the remaining fifteen, one places both quarks within 6%. There are no other hits in the requested grid.

It is \(c=4,p=2\).

| Particle | Hand rule, MeV | Target used in the handoff | Relative error |
|---|---|---|---|
| Electron | .511 | .511 | Calibration |
| Up | 2.044 | 2.16 | −5.37% |
| Down | 4.599 | 4.70 | −2.15% |

Singh's paper, page 44 explicitly discusses the square-root ratio 1:2:3 for the electron, up and down quarks. The pattern has a published precedent.

The quoted central values and uncertainties agree with the indexed PDG 2024 quark summary table. Both deviations exceed the quoted .07 MeV uncertainty individually. An appropriate statistical comparison additionally needs the mass convention and correlations.

There is a separate problem with the proposed proton and neutron ordering. With one curl worth four thirds and the squared residual rule, cancellation by five gives a residual of −1, whose square is one. Cancellation by four gives zero. On that reading the proton is heavier. If the nucleons have a different number of curls or a separate residual rule, it needs to be written.

The small grid is a useful rule-13 check. It does not account for all the choices made knowing the masses, including assigning the cancellation counts, choosing the particles and selecting 6% as the tolerance.

#### L6. Stacks

The linear, square, paired and ten-per-curl counts of 1,000, 32, 500 and 100 reproduce.

Applying the recurrence

\[
E_i=E_{i-1}+(2i-1)(1+gE_{i-1})
\]

gives 17 at \(g=.01\) and 9 at \(g=.1\).

H26:116 reports

> Doubling: 10

That is ten doublings. Starting with one strip carrying one unit, it takes eleven strips to reach 1,024. Ten strips give 512.

#### L9. Clear lines

For independent filling probability .001, the clear fraction is \(.999^n\).

At 100, 1,000 and 10,000 cubes the percentages are approximately 90.48%, 36.77% and .0045%.

With independent ten-cube clumps, the corresponding calculation gives 99.00%, 90.48% and 36.77%.

Those figures reproduce for those assumptions.

I opened DESI DR2, the distance-measurement table. At effective redshift .510 it gives \(D_H/r_d=21.863\pm.427\), about 1.95% uncertainty. That is a measured distance ratio involving the expansion rate and a reference scale.

The handoff provides no derivation turning the blocked-line fractions into a 15% discrepancy with that measurement. I could not reproduce that part.

#### L11. The budget

The conversion of \(6\times10^{80}\) proton masses gives about \(5.04\times10^{23}\) solar masses.

A billion is 29.90 doublings. \(10^{25}\) is 83.05 doublings.

These figures reproduce. The number of proton equivalents being converted is an assumption about the composition.

#### Additional check on C2

I also constructed the three tube wirings described at H26:163 and counted four-edge cycles independently using the fourth power of the adjacency matrix.

The extra cycles are 8, 16, 32 and 64 for the straight tube and the long-way flip. They are two at each size for the other flip.

The result for the second flip depends on the mirror passing through two rows. Moving the mirror by half a row removes those fixed rows and breaks the two-color property in this construction.

The published count in the handoff is correct for the specified two-color gluing. It does not predict the energy released by either tube.

## 2. Things that are probably wrong or insufficiently established

### 2.1 Registration, provenance and reproducibility

I ran 83 focused tests covering the three registered modules and both diagonal modules. All passed.

I reran 28 of the 36 registered configurations.

| Test | Rerun in exported copy | Read from stored results only |
|---|---|---|
| T113 | Both walks at 16, 24, 32. Both waves at 16, 24, 32, 48, 64. | Both walks at 48, 64, 96. Both waves at 96. |
| T115 | All four configurations | None |
| T116 | All eight configurations | None |

The saved and rerun rows agreed to floating-point precision.

- T113's rerun fields agree exactly after CSV parsing except for differences up to \(8.33\times10^{-17}\) in the vibrating radius-64 time series.
- T115's largest difference over all numeric columns was \(2.84\times10^{-14}\). The scored coefficient differed by at most \(2.22\times10^{-16}\).
- T116's largest speed difference was about \(6.1\times10^{-12}\). Its fitted coefficients differed by at most \(2.45\times10^{-15}\).

No verdict changed.

#### T113

af38e30 contains the registration and configurations. c628727 contains the smaller results and the held-out ranges. 1909827 records submission. Subsequent readings appear in a00a46a, 719b5de and b280863.

The sixteen laptop metadata files identify af38e30 and a dirty tree. Their untracked lists are consistent with five pre-existing unrelated outputs followed by the registered outputs accumulating in pairs. The longer lists become truncated.

The eight cloud metadata files do not identify an actual source commit. Their commit is unknown and their dirty state is null.

The registration's account of the archive submission and retrieval is plausible. A configuration match and a valid row count cannot establish which implementation produced an output.

The held-out values were committed before the recorded submission. They are genuine finite-size forecasts, though strongly informed by earlier results and continuous formulas.

The December 23 `steady_release_look.py` calculations and `LOG.md:46,49` had already examined a steady source, propagation and the heading-forgetting comparison. The T113 question was therefore partly explored before registration. Its new ball sizes, windows and held-out radius remain useful.

The owner's prediction is a fair inference from her stable-field and fixed-speed language. N:8336–8346 explicitly records that she saw the held-out reading before confirming it. That is subsequent confirmation of authorship, not a newly obtained blind prediction.

#### T115

4ef0246 contains the registration and 1cad6e7 the results.

The first run is clean. The next three report two, four and six untracked output files respectively. The explanation is consistent with the record.

The held-out settings were written before the saved outputs. The result was algebraically determined for every held-out choice with the specified window.

#### T116

89c6731 contains the registration. 5a0d1c5 contains the earlier results and the range for 32. 756f7e4 contains the final reading.

The cube control was clean. The earlier output pairs explain the subsequent untracked counts up to ten. After the range commit, the diagonal 24 run was clean and the 32 run had the preceding pair of outputs.

P:819–831 properly discloses the early cube and face-web trials, the bad short diagonal pilot, the longer successful pilot and three reader changes. This is material. The researchers knew a diagonal short wave might fail and a longer wave might pass.

The registration's 5% best-length tolerance just includes the reported pilot cube result of approximately .955. Its choice of which lengths count as scored and which are read beside is informed by exploratory work.

I found no evidence that saved box results had already been read before the registration. I also cannot establish that the thresholds were independent of the pilot outcomes.

The held-out 32 is a real additional calculation. It tests a fairly generous long-wave bound. It supplies considerably less information about direction than a held-out diagonal setting would.

#### What the metadata cannot establish

`src/graphity/results.py:67–76` records the commit, a dirty flag and untracked filenames. It does not record the actual content of modified tracked files or a digest of the executed source tree.

Consequently, a dirty flag explained by earlier outputs is compatible with unchanged code. It does not prove unchanged code.

The independent reruns are stronger evidence that the saved outputs can be produced by the committed repository.

I found no missing registered configuration in the three groups. That finding cannot exclude undocumented runs on another machine.

### 2.2 What the tests protect against

Interpretation.

The strongest tests are the independent small-graph calculations in `test_falloff.py`, the direct one-step comparison in `test_arrow_web.py`, and the explicit scalar sums in `test_two_path.py`.

| Module | What the tests genuinely guard | Important failures they could miss |
|---|---|---|
| Falloff | Wrong neighbors, movement order, loss accounting, symmetry, field update, shell partition | Reflections contaminating the window, a wrong fitting range, edge correction, arrival classification or a misleading interpretation of slope squared |
| Two paths | Incorrect addition of arrows, the two-rate identity, chosen frequency endpoints, a planted harmonic, deterministic repetition | Wrong physical meaning of the distribution, missing harmonics, an incomplete classifier, normalization at cancellation, non-integer cycle leakage for new inputs |
| Arrow web | Node orthogonality, lossless unmasked propagation, slab wiring, one-step arithmetic, a sampled long-wave speed, symmetry and an ideal planted pattern | Signed published-node mismatch, wrong short-wave branch, packet reversal, reflection, time dependence, extra modes, poor residuals and incomplete CSVs |
| Diagonals | The newly identified integer-input truncation and the tested geometric arrangements | A disagreement shared by the geometry function and another test using it, or whether the chosen geometry represents a distorted physical box |

The integer-type fix addresses a real defect. Integer zeros now produce the intended noninteger lengths in the covered functions.

None of the analyzer scripts comprehensively validates that every required setting, screen, offset and successful control is present before issuing a word.

The long-wave tests also omit the body web from the parameter list at `test_arrow_web.py:36`. I checked that web separately.

### 2.3 What T115 actually tests about the owner's proposal

I searched the notebook, the hypothesis, the story text in the repository, the handoffs and the relevant committed history for her December 21 wording about a tight corkscrew, two guitar strings and the origin of a red wavelength.

I did not find her original words establishing that specific rule.

H26:256–265 contains December 21 comments, but none gives the described mathematical mechanism.

The December 26 answer at N:8541–8543 is clear.

> Yes it will

The question was whether her arrow rule would reproduce red light's stripes. It was not a question about an equally spaced distribution of wave numbers.

After hearing the failure and the two larger-crowd readings, she wrote at N:8580

> Yes slightly different, arrow directions, Regge calc.

She subsequently specified at N:8636

> One version to the next at same place

Several distinct models are compatible with parts of this wording.

| Possible meaning | Consequence |
|---|---|
| Different constant starting phases, one common short rate | The common short rate factors out. No new long wavelength appears. |
| Different fixed short rates | T115's argument applies to the slow between-route terms, subject to the rate range. |
| Even distribution in turn length | Different weighting and recurrences from T115. Still no ordinary slow between-route term for a narrow positive range. |
| Different route lengths through geometry | Phases depend on actual paths. The result cannot be obtained from the fixed-mean calculation alone. |
| Different polarizations | Interference depends on the inner products of the vector arrows. It may weaken or disappear. |
| A packet of frequencies evolving in time | A moving envelope and detector-time dependence appear. |
| Versions with records distinguishing their paths | Their observable intensities can add without the same interference terms. |
| A collective long phase arising through interactions | A new dynamical rule is required. T115 does not test one. |
| An already established long-wave mode of the web | T116 tests propagation of such a mode, subject to its layout and reader. |

The explanation at P:661–663 about different temporal frequencies averaging away is correct for a detector whose exposure is long compared with the beat time. It is too broad if applied to fast detection, phase-locked sources or all wave packets.

The warranted conclusion is that the assistant's stationary blending construction fails its intended comparison.

### 2.4 What “Yes proceed” supports in T116

N:8677–8681 records the complete exchange.

> Can the versions that differ at one place be the routes that arrive there, each having come a different way? If yes, the next test is two openings on the web under your second arrow rule, with stripes read at several screen distances and two directions.

> Yes proceed

This reasonably authorizes trying the proposed route interpretation and conducting that experiment.

It does not establish that she selected the node, accepted every incoming direction as a version, predicted all four registered STANDARD words, or agreed to replace her previous account of where long wavelengths come from.

N:8683–8686 and P:798–801 properly say the prediction is inferred. That inference is weak because the earlier “Yes it will” applied to the previous, materially different question.

The result should be attributed to the assistant's candidate and its prewritten expectation. It remains open whether the owner endorses that candidate.

### 2.5 The physical limitations of T116 are larger than its discussion suggests

Interpretation, supported by the exact checks in section 1.

The following choices can all change the answer.

- Wall thickness. It remains three cube edges while the wavelength changes by a factor of four. Its relative thickness therefore changes.
- Slit width. One third of a wavelength becomes only a few lattice positions at short wavelengths. Its effective width and location depend on orientation.
- Two-layer slab. The calculation studies a field invariant along one direction. It cannot establish arbitrary three-dimensional propagation or the response of a finite-height opening.
- Finite packet. The initial sheet has a plateau and ramps. It contains more than a single exact wave number.
- Border. A smoothly attenuating mask reduces unwanted returns. Its success needs a numerical comparison against a wider region.
- Observation time. All three screens are read simultaneously. They sample differing parts of the outgoing packet.
- Screen distance. Three to six wavelengths behind the wall is not generally a far-field limit.
- Dim points. The smallest single-opening intensity reaches about .25% of the largest in the short diagonal run. Division by a small intensity product magnifies errors.
- Symmetric layout. Reflection symmetry largely ensures that the sine fit is zero. That quantity adds little independent evidence.
- Search interval. The best wavelength is confined to .8–1.2 times the input. An optimum at the edge is a warning, not a measured wavelength outside the interval.

The code's own wall and packet explain why an independent experiment at several times and with several geometries is necessary.

### 2.6 The other exploratory calculations

#### Shared links

Exact.

The first and second shared-link looks reproduce the important objections.

- S1 has rank 255 for the endpoint clock-agreement constraints on 256 points. A connected web forces a constant clock if each shared link is required to give exactly the same clock value at both ends.
- S2 and S3 reconstruct the chosen smooth inverse-distance field increasingly accurately at increasing distance. The recorded approximately .77% length error and .2% pull error at the smaller reference scale agree with the calculation.
- S4 counts 18 stored numbers per point against ten local quantities. This is a count of storage locations.
- R1 confirms that four coordinate choices can affect all ten metric entries while preserving the tidal table.
- R2 gives a violation of the coordinate side condition without a transverse swell.
- T0 reproduces the nine-changing-components example.
- T1 produces a false tidal signal under a pure relabeling. The reported approximately 1.60%, .40% and .10% at wavelengths 16, 32 and 64 reproduce.
- T2 leaves rank 1,344 out of 1,536, with 192 invisible patterns.

S1, S4 and the count underlying T2 largely follow from connectivity and linear algebra. R1 and R2 check explicit mathematical examples. The smooth-field error bounds and finite-wave leakage were genuine numerical questions.

The sampled reconstruction uses a field supplied from outside. It does not show that the web generates that field, that the surplus crossing-time values are harmless, or that its dynamics respects changes of coordinate.

#### Are the corrected statements in section 7 of the brief right?

Published and exact.

The main corrections are substantially right.

Carroll's general relativity notes, chapter 6, equations 6.20–6.22 define removal of the trace, the coordinate side condition and the linear wave equation.

Undoing that trace transformation gives the recorded source coefficients at brief:403, using the stated normalization,

\[
K(E+p)/4,\qquad
K[(E-p)/4+T_{nn}/2],\qquad
K T_{0i}.
\]

The sign of the one-way term needs a consistent distinction between a covariant component \(T_{0i}\) and ordinary positive momentum density.

Three remaining qualifications are needed.

1. Brief:421 says the side-condition error must start at zero. For the second-order wave equation its initial time derivative must also be zero, with appropriate incoming boundary data.
2. Brief:465–471 is a leading weak-field, slow-source radiation result. Sathyaprakash and Schutz, section 2.4 gives the projected second derivative of the mass moment. The changing projected moment, including its time derivatives, is what matters. “Shaken” remains imprecise.
3. Brief:572 describes the difference as the slope times half a link. Each midpoint differs from the central value by approximately half a link times the directional slope. The two opposite midpoints differ by a full link times that slope.

The brief now correctly treats the midpoint reconstruction as provisional. Its false tidal signal remains a failure of the current representation.

#### Review checks

Exact.

`sandbox/review_checks_look.py` reproduces V1, V2 and V4.

The root in V3 is approximately 0.5766172371439903. The fast and slow speeds near the long-wave limit are approximately .9985664 and .4992831.

The predicted root has an independent algebraic reason. The precise finite-wave number used in the script gives a slightly smaller spread at the already known .576616 than at the algebraic root. The script acknowledges this.

The root explains a leading-order equality in a particular construction. It supplies no reason for the physical web to choose that construction, and the slower wave remains.

The 12-of-20 count for both colors, 16 for either color individually, and the four- and five-face counts reproduce.

#### The strength of the exploratory results

Interpretation.

The strongest positive reading is that several chosen mathematical structures really do possess the broad behavior being sought.

The strongest negative reading is that, across these looks, the property being sought is frequently built into a projection, a choice of propagation speed, a prescribed geometry, a normalized observable or a counting convention.

None of the exploratory numerical agreements yet demonstrates that the owner's proposed matter, space, clock and light arise together from one update rule.

### 2.7 The record of the owner's words

I compared the changes in the five requested files with her recorded words, treating text she quoted back from an assistant separately from her own additions.

The main problems are concentrated in the hypothesis and later summaries.

| Location | Recorded wording or claim | What her words support |
|---|---|---|
| H:495–500, N:7247–7259, `STATE.md:399–402` | “Her answer … (a)” and each turn-back releasing dark light | She offered a tentative vibration mechanism with “i think”. The quoted answer does not establish one release per turn-back. |
| N:7074–7078, `STATE.md:377` | More, shorter links near a mass | She quoted part of a question. Her later answer explicitly says “no extra” at N:7185. This was corrected later in the record. |
| H:514–529, N:7407–7410 | The same number of links traversed more slowly | A reasonable interpretation of the rope analogy, but she said “fewer in the same time”, without specifying the loop's total link count. H labels the reading more carefully than N. |
| H:539–545 | Collapse “is” accomplished through versions | She says the flashes “may need” multiple versions and describes a conditional possibility. |
| H:546–549 | Put the lengths in for the paper | Directly supported at N:7590–7592. The subsequent derivation claim is the assistant's addition. |
| H:554–556 | The flaw and reach proposals fail measurements | The original proposals are hers. Their claimed elimination is insufficiently supported. |
| H:571–576 | Time is the result of vibrating matter | Strong earlier support for the broad idea exists at N:2589. The later question about completely empty space remains more tentative. |
| H:591–595 | Her daughters give the published proposal's odds | A proposed extension of the paper. The required probability structure has not been supplied. |
| H:606–615 | Whole daughters are the source of the versions | Her actual question at N:8041 is “can this be the source”. She also expressly allows that the daughters could be possibilities. |
| H:620–631, `GLOSSARY.md:46` | A complete rule identifying versions, adding arrows and then counting groups | She adopts the terminology and wants the connection explained. The precise equivalence and weighting rule remains partly supplied by the assistant. |
| H:632–645, `STATE.md:532–545` | Repetition follows from unchanged rules | Her “maybe” supports a proposed finite set. The probability argument is the assistant's and is incomplete. |
| H:646–656, December 25 handoff:28 | “No clock runs in empty space” | She says “makes sense to me but we have to see what measurement says”. The stronger unconditional statement loses this qualification. |
| H:675–680, `STATE.md:362–364` | Her rejection of a second number on a link | She says an angle takes at least two diagonals. That does not settle whether a link carries an independent delay number. H acknowledges the inference. |
| H:669–674 | Her proposed split is the published split | A mathematical analogy is established under assumptions. The proposed physical mechanism is still untested. |
| H:960–961 | Three steps “so” give the photon's spiral | The geometric possibility is correct. The nearby qualification at H:280 needs to apply here too. |
| `TOY.md` entries for T115 and T116 | Her arrow rule and the shortest wave | T115's precise origin remains unverified. T116's candidate is correctly identified as the assistant's in most places. |

`WITHDRAWN.md:119–120` records the timing withdrawal with appropriate care.

The reworded step 6 in `HYPOTHESIS.md` and `docs/A_PHASE_CHANGING_REALITY.md` is directly supported by N:8293–8294. “This is good” immediately follows the actual sentence. It is fair to count that as acceptance of that sentence.

`GLOSSARY.md:45` correctly reflects her clarification that a field and a changing stream were different things in her terminology. The further association of her changing stream with radiative energy loss is a physical interpretation.

#### Contradictions that still need explicit treatment

The count of links and their length.

H:495 says

> the links around the mass pulled toward it and longer

H:518–519 quotes her

> it is because the lengths of the box diagonals are shorter not longer

The later account attempts to distinguish arc length, end-to-end distance and the spacing inferred by a distant observer. That is a reasonable candidate resolution. Her words do not yet establish every part of it.

The dark-light path.

H:278 says

> It goes straight ahead along a face diagonal

N:4170–4171 says

> the dark photon contains a half curl that moves around the faces of the 1x1x4 space section.

The record has both a rotating hand on a straight route and an actual path around a column. The previous review response's defense of \(4\sqrt2\) as an axial advance works for the straight route. For four face-diagonal steps around the illustrated column the axial advance is four cube edges, while the travelled length is \(4\sqrt2\).

The energy of the released wave.

N:4291 says

> a released dark photon does not take energy away

H:318 says

> The dark photon* is gravity's wave

N:7351–7356 proposes applying the first statement to the static field only. That is a sound distinction in the published gravitational calculation. The owner has not explicitly resolved her two claims that way.

Whole-world versions.

`WITHDRAWN.md:146` says

> survives only at the object level

H:580–595 makes whole versions central again. N:8176–8183 explains that the new proposal uses a different basis and the old renaming mechanism remains withdrawn. This is a useful distinction, but the hypothesis and withdrawn list still need the same cross-reference. The assistant's claim that recurrence of daughters supplies quantum odds is a further step.

The origin of the first light.

H:557–560 says

> The first form of the burp's energy is not known

H26:72 says

> So light first forms at the second stop

The second is a much more specific proposed account and needs its status reconciled with the first.

### 2.8 The 28 decisions in the December 26 handoff

I counted support only when her own words in the available record support the proposition. An existing assistant-written summary is evidence of what was recorded, but is not another independent quotation.

Direct support for the central claim applies to 1, 26 and 27.

Her words support part of the claim, or a less definite version, for 2, 3, 5, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 22, 24, 25 and 28.

I found no direct support for the distinctive new decision in 4, 6, 10, 18, 19, 20, 21 and 23.

Here is the decision-by-decision record.

| No. | Assessment | Evidence and qualification |
|---|---|---|
| 1 | Direct | H26:278 explicitly says “A fixed limit where store snaps”. |
| 2 | Partial | H26:282 supports the electron and doubts that the entire stack shares one curl. “I don't think so” is less definite than the handoff. |
| 3 | Partial | H26:284 says “it could be” and proposes switching twist direction. The arithmetic of adding it to curl is the assistant's. |
| 4 | None | No available quotation establishes that thirds always cancel curl and only halves can add. |
| 5 | Partial, contradictory | N:2938 supports a one-sided skin in November. H26:284 explicitly proposes “now 2 sided”. The later closure is labeled ours. Charge does not settle sidedness. |
| 6 | None | No quotation withdraws twins or establishes that every daughter is matter. Earlier quotations at H26:260–261 discuss twins. |
| 7 | Partial | H26:278,290–291 support a snap limit, a tentative fixed release per point and barrier language. The two numerical thresholds, universal seam profile, outward propagation and stellar-hole conclusion are additional claims. |
| 8 | Partial | N:3676 supports paired curl and anti-curl. H:963–965 contains the earlier pair-creation rule. I found no direct December 26 quotation of the stated correction about light. |
| 9 | Partial | H26:268,275–277 support different energy contributions, vibrating points and boxes. The complete three-way classification and the numerical allocation are not given in her quoted words. |
| 10 | None | No quotation establishes one-sided creation of matter with the opposite side empty, or storing uncurl as twist. |
| 11 | Partial | H26:287–288 directly supports waiting for room, continuing crowding and eventual cancellation. “I think” and the exact second-stop account should remain separate. |
| 12 | Partial | H26:285–286 supports a distinction between two effects and light traveling as a wave. “Light … doesn't create it right?” is a question pointing the other way on gravitational sourcing. |
| 13 | Partial | H26:275,277 support the proposed tiny diagonals, high frequency, rows and paired dots. The wording is exploratory. |
| 14 | Partial | H26:270 quotes an assistant conclusion followed by “Yes push them”. That is insufficient for every clause of the proposed energy account. The eternity inference is explicitly marked. |
| 15 | Partial | H26:282,284 contain exploratory cancellation and neutrino language. They do not supply the complete mass formula. |
| 16 | Partial | N:2936 supports a closed proton loop. Her broader versions proposal is recorded. I found no quotation making every quark and color assignment simultaneous in this specific fashion. |
| 17 | Partial | N:2585 supports a whole curl. H26:282 supports the electron's shared curl. The quark-by-quark rule and “across versions” are additional statements. |
| 18 | None | A box-diagonal lane is supported at N:7531–7532. A quark being precisely one step and color being its box orientation are not established. |
| 19 | None | H26:277 compares a gluon with a loop without twist. It does not establish the complete gluon and meson topology. |
| 20 | None | I found no quoted decision replacing the existing spin account with this one. |
| 21 | None | Coils are discussed, but I found no quoted reversal establishing integer coil multipliers as mass. |
| 22 | Partial | N:4170–4171,4282–4284 and her later confirmation of the drawing support movement around faces and travel at light speed. Forward advance as the precise speed convention remains unresolved. |
| 23 | None | I found no quotation parking the dark-to-ordinary ratio as such. H26:275 earlier requests an investigation of it. |
| 24 | Partial | H26:281–282 supports fewer growth lines, versions and a possible distribution of flaws. It remains a proposal. |
| 25 | Partial | H26:276,283 support the two-rope picture, a slower rhythm and a tentative quark-spin explanation. Wavelength, propagation speed and frequency must be separated. |
| 26 | Direct | H26:266 explicitly says both fields and waves are from versions. |
| 27 | Direct | N:8534–8539 and H26:291 establish the first gluing and the barrier-energy explanation. |
| 28 | Partial | N:8537–8539 directly gives tessellating pairs, repeated segment counts and a compressed point. The surviving spatial pattern of intact and snapped stores is explicitly the assistant's interpretation. |

Before entry as settled decisions, I would return every partial or unsupported proposition to her in its precise proposed wording. Items 5, 6, 10, 12, 15, 20 and 21 deserve priority because they affect existing definitions or withdrawals.

This is not a request to revive topics she tabled. They can remain recorded as unresolved until she returns to them.

#### Conflicts with the existing hypothesis and withdrawals

| Decision | Earlier record | New wording and conflict |
|---|---|---|
| 5 | H:76–78 gives a store made by joining two same-direction half twists into one whole twist. | H26:63 says “stays one-sided”, while her own H26:284 says “now 2 sided”. |
| 6 | H:114 says “Each burp makes twin daughters”. `CLAUDE.md:60–61` requires opposite-surplus twins. `WITHDRAWN.md:76` withdrew daughters all sharing a direction. | H26:67 says “Every daughter is matter”. This is a major reversal of all three. |
| 6 and 10 | `CLAUDE.md:58–59` says matter and antimatter are “made as equal pairs by rule”. H:184 says “Curl and uncurl always total zero”. | H26:71 permits a matter-only opening. A balancing account is required. |
| 10 | H:924 says “no curl, no twist”. | H26:71 says “Uncurl is stored as twist”. The definition of the proposed stored state is missing. |
| 11 and 13 | H:557–560 expressly leaves the initial energy form unresolved. | H26:72,74 give a particular order of first vibration, stable matter and light. |
| 12 | H26:285 asks “Light is affected by gravity but doesn't create it right?” | H26:73 gives “Any energy makes gravity, light included” as her decision. |
| 15 and 20 | H:948–949 says “the neutrino spins”. | H26:284 contains “No spin in the nutrino”. H26:103 lists this among ideas dropped as ours, although the phrase occurs in her quoted reply. |
| 21 | H:951 says the coil is “a shape, not a charge and not a mass”. `WITHDRAWN.md:92–93` says writhe is shape and the mass accounting was revised. | H26:85 says “The coil is mass, in whole numbers”. It acknowledges one previous statement but lacks her quoted reversal. |
| 22 | H:278 says “straight ahead along a face diagonal”. | H26:86 says “corkscrews round four faces”. The two paths have different forward advances. |
| 24 | H:174 requires a clear growth region. The December 25 handoff:56–59 records the flaws as tabled. | H26:91 supplies graded growth and an approximately fixed flaw distribution. Her later words provide grounds for reopening parts, but not for treating the whole mechanism as settled. |

H26:225 also proposes changing the final two entries in `CLAUDE.md` concerning twins and the two curled slabs. Nothing in the quoted decision list independently establishes the replacement configuration of both slabs and the rod.

The distinctions between curl of opposite signs, twist of opposite signs, the two colors and the two matter kinds must survive any rewrite unless the owner explicitly changes each relevant rule.

### 2.9 Questions, objections and replacements

The notebook gives recorded responses to most questions in the requested range.

I located answers concerning the story's status, comparison with prior work, the length and angle shares, the origin of the other half of the bend, the rope simulation, Aguirre and Tegmark, Einstein's lengths, versions and amplitudes, emergent time, the rubber-band analogy, the estimated completion time, the sheet dimensions, the proton calibration, the tube gluings and the final handoff.

The following remain incomplete.

- N:8634 asks whether the linked discussion can help. N:8640–8642 explicitly says it was not answered. Its content is not included in this working record.
- N:7814–7815 asks about an incoming particle as well as a wave. The wave look does not test a particle.
- N:7562–7568 asks for a mechanical explanation of inverse-square force and wave/particle observation. Geometric spreading and the adopted amplitude rule explain parts of the mathematical behavior. The proposed mechanism remains missing.
- N:8401–8412 asks about an energy budget and inferring the starting point. The reply supplies counts but cannot infer an initial energy or temperature history from those counts alone.
- The three older missing answers acknowledged at N:7065–7067 remain missing from the repository's record.
- Questions embedded in H26's external thread excerpts have not all been carried into the notebook with a dated answer. These include the dimensional counting question at H26:267 and the detailed neutron/proton energy questions at H26:278–279.

Several objection labels need correction.

| Objection | Appropriate classification |
|---|---|
| Proton mass about 1,836 electron masses rather than 4,500 | Measurement. NIST's proton-electron mass ratio confirms it. |
| A specific constant-slowness example leaves light unbent | Consequence of that model, compared with a measurement. |
| A signed angle sum supplies half the measured bending | Result of a specified representation. The total bending is measured. |
| Moving matter radiates gravitational waves | A theory's structure with measured consequences. Motion alone is insufficient. |
| A classical orbiting electron radiates | A consequence of a particular classical model, with atomic stability as the observational check. |
| The electron cloud therefore cannot have the owner's proposed origin | Too broad without an explicit proposed dynamics. |
| Every point holding one definite value violates experiment | Too broad without stating Bell's assumptions. |
| A flaw cannot block any gravitational wave | Too broad for the cited observation. |
| The count of versions produces the probabilities | A theoretical claim requiring a probability measure and a rule for amplitudes. |
| Calling the universe a simulation requires an external operator | A choice of terminology tied to one use of “simulation”. |
| A chance distribution cannot produce the early structure | The calculation excludes a particular independent random-placement model. |
| The current T115 blending mechanism fails | Exact consequence of that proposed implementation, with a comparison to optical measurements. |

The replacements at N:8111–8123 were made under an instruction to improve wording. They still require clear attribution when they alter the physical content.

### 2.10 Published work and the claims marked for verification

The following is my source check of the groups of claims in the new record. Where several notebook lines repeat the same claim, I group them.

#### Gravity, clocks and waves

Published.

- N:7033–7036,7092,7429–7431 and the swinging-ropes note. Puthoff, sections II and III gives the variable propagation speed, clock and measuring-rod relations. Its weak-field expansion gives the stated factors of one and two. It does not derive a vibrating link.
- N:7054–7057. Favata's gravitational-wave memory review, abstract and introduction confirms a lasting displacement after a wave has passed. A temporary area-preserving distortion does not exclude that effect.
- N:7204,7283,7319–7333,7413–7416,7462 and 7682–7688. Will's review, sections 4.1 and 4.4 supports the weak-field expansion, light-delay measurement and evidence for frame dragging. Its Gravity Probe B discussion reports much poorer precision for frame dragging than for the geodetic effect. The near-Earth and solar-surface fractions in the notebook are reasonable.
- N:7351–7355 and `GLOSSARY.md:45`. Sathyaprakash and Schutz, sections 2.4 onward gives the radiative mass-moment calculation and gravitational-wave energy transport. Will's binary-pulsar discussion treats the measured orbital decay.
- N:7462 onward and the rope note. GW170814, section VII gives the quoted strong preference for pure tensor over pure vector and pure scalar polarizations. It is a comparison of restricted alternatives. It does not establish that every possible scalar contribution has been excluded.
- N:7735–7739,7945–7948. The GW170817 timing paper supports the nearly simultaneous arrival. The generic blockage inference does not follow.

Exact. The estimate \(1.4766\ {\rm km}\times\ln(215)\simeq7.93\) km at N:7420–7425 is correct in the stated radial calculation. It does not establish that the only possible discrete implementation changes the wiring.

#### Particles, paths and amplitudes

Published.

- N:7266–7274,7650–7656. The checkerboard construction in Discrete Physics and the Dirac Equation is a weighted sum over lattice paths for a one-space-dimensional Dirac equation. Its mass-dependent reversal weights do not establish a literal measured rate of quark turn-backs in a proton.
- The lattice calculation of proton mass contributions, page 5 and abstract distinguishes quark energy, gluon energy, the trace contribution and the approximately 9% scalar contribution. Adding the three light-quark mass parameters gives a different quantity of order 1%. The record is right to distinguish the two calculations, but neither establishes the proposed diagonal count.
- N:7640–7648. NIST's constants confirm a Bohr radius of approximately \(5.292\times10^{-11}\) m and the relevant dimensionless coupling. The size comparison is reasonable for hydrogen. The ground state's lack of orbital angular momentum does not mean zero kinetic energy.
- N:7671–7675. Feynman's Lectures, volume I, chapter 13, spherical-shell derivation supports the inverse-square shell result under spherical symmetry.
- N:7676–7678. Visser's summary of Sakharov's induced gravity supports a published connection between quantum effects and effective gravitational terms. It does not establish the proposed cube collapse.
- N:7754–7759,8228–8231,8607–8613. Feynman's Lectures, volume III, chapter 1 treats interference and the distinction between alternatives with and without a distinguishing measurement. The formulation in terms of indistinguishable alternatives is a useful neighbor. Counting separate daughter universes still needs an additional argument.

General knowledge, to verify. The classical hydrogen collapse-time estimate of order \(10^{-11}\) seconds is reasonable for the textbook classical model. The virtual-pair language, the identification of measured atomic corrections with the proposed macroscopic disappearance of cubes, the detailed history of the zig-zag electron picture, the original Wheeler anecdote and the exact claims about indistinguishable particles were not all independently sourced in this review. A literal identification of those examples with the proposed mechanism is unsupported.

#### Time and a universe that computes itself

Published.

- The time note's designation of Page and Wootters as support for a clock requiring matter with mass is too strong. Moreva et al., abstract presents an experimental illustration of relational time using the polarizations of two photons.
- Rugh and Zinkernagel, page 35 discusses the absence of a suitable physical clock in a conformally invariant phase and quotes Penrose's proposal. Losing a physical scale is narrower than proving that time literally ends.
- Purdy and collaborators' discussion of atom-interferometer clocks questions the interpretation that a clock directly divides down a Compton oscillation. The notebook correctly says this interpretation is disputed.
- Lloyd's computational capacity of the universe, abstract treats physical evolution as information processing. ’t Hooft's cellular-automaton interpretation offers a more specific deterministic framework. Susskind's holographic proposal, abstract relates three-dimensional physics to information represented on a surface.
- Boddy, Carroll and Pollack's de Sitter analysis supplies a published argument about absence of dynamical fluctuations in particular stationary states. It does not exclude fluctuation-created observers under every interpretation or every cosmological state.

Interpretation. The self-running-universe note is adequate for its limited claim that individual ingredients have published relatives. The stronger N:8132 wording “quantum mechanics rebuilt on such a grid” reads as an established general construction. The source is a proposed interpretation.

The time-from-matter note should reduce its FOUND verdict on the necessity of mass, particularly its reliance on Page and Wootters.

#### Cosmology and the sheet

Published.

- Planck 2018 cosmological parameters, abstract and parameter tables give an age near 13.8 billion years, a present-model expansion rate of \(67.4\pm.5\) kilometers per second per megaparsec, a baryon density near .0224, a cold-dark-matter density near .120 and a scalar spectral index near .965.
- The ratio .120/.0224 is approximately 5.36. It is a modeled mass-density ratio.
- NASA's COBE account describes the temperature contrast. The nearly scale-independent primordial spectrum is a separate inference. A spectrum with index .965 changes in dimensionless power by about 7.7% per decade and in amplitude by about 4%. Neither description means density contrast is exactly \(10^{-5}\) everywhere at every scale.
- Planck's cosmic-defect analysis computes microwave-background constraints for specified string and defect networks. N:8507–8511 correctly recognizes that continuous active seeding faces strong constraints. Those limits cannot be directly assigned to an unspecified one-time zipper process.
- Affleck-Dine baryogenesis and dilution explicitly discusses dilution by later decay processes. N:8390–8392 correctly names a published type of mechanism.
- Christodoulou and Rovelli's black-hole volume calculation distinguishes interior volume from the horizon area. It does not demonstrate an available store of arbitrary energy behind a given external mass.
- The causal entropic principle is a genuine neighboring proposal for weighting events inside a causal region.

Exact. The present expansion-rate conversion at N:8251–8257 gives approximately seven percent per billion years and a distance \(c/H\) near fourteen billion light-years. Translating that into one link per light hop additionally assumes the proposed length and timing map.

The estimate \(1/\sqrt{10^{68}}=10^{-34}\) is arithmetically correct for independent counting noise. It is not a bound on correlated primordial perturbations.

General knowledge, to verify. I did not independently establish the precise upper expansion-rate endpoint of 73 in the notebook's chosen range, the claimed intergalactic clock comparison of one part per million, the cosmic diamond reaching its maximum at four billion years, or the detailed historical attributions to Kibble, Barbour, Rovelli, Wheeler, Zuse and the older elastic-defect literature.

The claim of a universal zero total energy for a closed universe at N:8475–8476 is especially unsafe without a precise definition of energy and boundary conditions.

The statements about the matter-to-photon ratio staying fixed since the earliest seconds need qualifications about the thermal history and entropy production. In particular, they cannot be used to exclude the very additional release of energy being proposed.

#### Rule 19

As of this review, claims first added on December 24–26 have not yet reached the seven-day deadline.

Several older unsourced claims appear again in these additions. Repetition should not restart the original seven-day period. I did not establish the original introduction date of every older claim, so I cannot give a reliable complete overdue count.

### 2.11 Are there closer published models?

Published and interpretation.

I searched for photon path amplitudes, multiple histories, electromagnetic lattice Boltzmann models, body-centered quantum walks, transmission-line nodes, relational and Compton clocks, emergent elastic geometry, string-net excitations and self-computing cosmologies.

The following deserve attention before a stronger originality claim.

| Subject | Published neighbor | What it actually supplies |
|---|---|---|
| Versions of a photon adding arrows | Field's treatment of Feynman path amplitudes in optics and Feynman's two-slit discussion | Explicit path amplitudes, their temporal behavior and interference. |
| Separate worlds producing quantum behavior | Hall, Deckert and Wiseman, Many Interacting Worlds | A proposed interaction between worlds. It illustrates the additional dynamics required beyond simply counting worlds. |
| Photon-like waves from a discrete system | Levin and Wen, photons and electrons as emergent phenomena | Collective excitations arising in a string-network model, with a mechanism for emergent particle behavior. |
| Face-diagonal electromagnetic propagation | Mendoza and Muñoz, sections on the discrete velocities and field distributions | A lattice Boltzmann construction with related velocity sets and projections. Its state variables differ from this node. |
| Other discrete light rules | Brun and Mlodinow, abstract | A three-dimensional cellular automaton recovering Maxwell behavior in a long-wave limit. |
| Universe processing its own information | Lloyd and ’t Hooft | Physical computation and a proposed underlying deterministic system. |
| Time from matter's change | Moreva et al., Rugh and Zinkernagel and Dolce and Perali | Relational clocks, limits on operational time and mass-associated periodicity. |
| Swinging links or ropes | Puthoff, relativistic acoustic geometry and a photon-fluid model of effective gravity | Related effective propagation and clock/geometry descriptions. They do not establish the proposed rope mechanism. |

I did not verify a published implementation identical to the two-polarization node on all three diagonal sets. The December 23 search note reasonably limits its conclusion to its documented searches. The original Vanneste candidate remains an important outstanding source.

Of the four December 24 notes, the Aguirre–Tegmark note has the strongest textual basis. It distinguishes the authors' assumptions from the extension to daughters. The swinging-ropes note appropriately calls its mechanism search unclear. The other two notes rely heavily on summaries. Their positive verdicts should be restricted to the individual concepts their sources actually describe.

### 2.12 Close numbers and rule 13

Interpretation.

The following are still exploratory.

- The combination of three box steps and four face steps.
- The near-unity squeeze speed and the fitted weight.
- The near-unity acceleration ratios in the earlier mover calculations.
- The agreement of the two rope shares at a chosen swing speed.
- The approximate mass pattern in L3.
- The six-to-one and 4.8-to-one triangle ratios.
- The 33,000-photon yield obtained from an assumed seam spacing.
- The comparison of a calibrated store count with the cosmological dark-matter ratio.

The newly derived squeeze weight has stronger support as mathematics than it did before. Its physical selection remains open.

The sheet calculation appropriately labels some of its fitted numbers as solved for. The same caution should apply to the comparisons appearing in the story, the hypothesis and the state summaries.

### 2.13 Check of the earlier reviewers and their corrections

I compared the December 24 blind report, its response and the review of the audit with the current record.

| Earlier finding | Present status |
|---|---|
| 1.1 False tidal signal from midpoint reconstruction | Correctly retained as a limitation. Still an unresolved defect of the construction. |
| 1.2 Source factors inconsistent | Corrected at brief:403 and independently checked. |
| 1.3 Conservation and coordinate condition conflated | Substantially corrected. Initial derivative and incoming boundary data still need explicit treatment. |
| 1.4 One scalar per link cannot carry tensor patterns | Corrected to a scalar shared by every link at a point. |
| 1.5 Universal speed bound | Narrowed in `WITHDRAWN.md` and `STATE.md`. The restrictions on the update and common speed must remain attached wherever it is used. |
| 1.6 Squeeze weight | Algebraic explanation and the numerical rerun are present. Its physical origin and slower waves remain unresolved. |
| 1.7 Owner agreed to later corrections | Corrected in H:425 onward and brief D9. The December 25 handoff again compresses this into an unqualified acceptance. |
| 1.8a Tentative vibration promoted | Corrected at H:416. Related unqualified claims reappear in the later clock account. |
| 1.8b Corkscrew construction promoted | Corrected at H:280. Reappears as a physical minimum in T115/T116 and H26. |
| 1.8c Advance versus traveled length | The convention is now stated. The unresolved distinction between a straight rotating hand and a winding path still matters. |
| 1.9 Misreading “both” | Corrections are present in the brief and the earlier look. The original answer still does not decide the later delay mechanism. |
| 1.10 Coordinate conventions | Brief:381–392 now contains the principal qualifications. Later clock-and-angle prose again treats the two shares too literally as measured. |
| 1.11 Lasting gravitational-wave memory | Corrected in N:7054–7057. Older shorthand about carrying no length remains liable to misreading. |
| 1.12 Three-face count | Corrected and reproduced. |
| 1.13 Integer-input defect | Fixed and tested. |
| 1.14 Top speed inferred near rest | A correction is present. The original “top speed” wording still appears beside the qualification at brief:224–225. |
| 1.15 Bending ratio | Corrected at brief:114. |
| 1.16 Shell population called circumference | Header correction present. No independent physical circumference follows from the old count. |
| 1.17 Release coefficient | Recorded as the earlier reviewer's derivation. The promised independent reconstruction remains outstanding in the drafting record. |
| 1.18 Box-delay explanation | Retained as a plausible earlier explanation, without a new independent demonstration. |
| 1.19 Additional conflicts | The five notebook issues are acknowledged at N:7060–7064. Several continue in older text and derivative summaries. |

One earlier finding that the response could not locate does still exist.

`STATE.md:696–697` says 17% is sent back through a random mix and then concludes

> a rough one does not

let a mover through.

That leaves approximately 83% transmitted under its reported measure. The original reviewer was right about the inconsistency.

The audit review's four main findings were substantially addressed. The added S1 and T2 calculations correctly distinguish endpoint agreement, the number of storage locations and the rank of midpoint reconstruction. The false signal remains.

The earlier review's outstanding items on the published numerical benchmark, full mover speed relation, alternative box update, the three owner questions, and the detailed source checks have not all been completed.

A fresh drafting-family audit of December 25–26 should begin with the provenance of the 28 decisions, the timing-rule conflict, T116 mode selection and wall behavior, the T113 squared-slope control, and the sheet's count-to-energy conversion.

## 3. Statements I could not check

1. The original December 21 photon decision. The repository contains descriptions attributed to the owner, but I could not locate her direct statement of the guitar-string or equally spaced rate mechanism.
2. The four external pages and their complete comment threads. The handoff excerpts omit context and some replies. I could not establish whether other comments supply the missing decisions. I have not treated absence from the supplied record as proof that she never said them.
3. The exact code that produced the eight T113 cloud results. The source identity is absent from their own metadata. I checked the saved inputs and readings, and reproduced the radius-64 waves independently. The queue submission and archive retrieval account cannot be reconstructed from this repository alone.
4. The claimed absence of additional exploratory runs. The tracked settings are complete. Git history and the metadata cannot establish the contents of every earlier scratch session.
5. The chronological order in which individual CSVs were read. The commits establish a credible order of registration, saved outputs and later ranges. They do not establish what a person or assistant viewed before each commit.
6. The complete earlier full-suite reports. I ran the 83 focused tests. I did not rerun the entire reported suite of 1,606 passes, 74 skips and one expected failure.
7. The external scripts behind L4, L5, L7, L8 and L10. The available arithmetic and summaries can be inspected, but their full implementations, random states, failed attempts and output records are absent. The original T114 design and replacement must be kept distinct.
8. The exact 15% predicted expansion shortfall in L9. The clear-line calculation and approximately 2% DESI measurement uncertainty are reproducible separately. The mapping between them is missing.
9. The current absolute record for the heaviest black hole. Published estimates support the broad scale used in the script. Methods and candidates differ. I could not verify a unique current record at \(10^{11}\) solar masses.
10. The original Johns paper, the complete relevant Vanneste construction, and several older sources cited only from summaries. I checked the printed cube matrix and the available neighboring papers. I cannot establish publication priority or exact equivalence for the diagonal generalizations.
11. The outstanding linked discussion at N:8634. The record contains the question and an explanation of the failed earlier access, without the substantive material needed to answer it.
12. Every older rule-19 deadline. The newly introduced claims are within the week. Some inherited statements still need their original attribution dates traced.
13. Every claimed change to the public story and external status pages. I checked what the repository says was changed. I could not verify every external revision or acceptance independently.

## 4. The three most important things the owner should know

### First, test the proposed light rule at the wavelength that motivated it

Exact. The wave traveling along the proposed corkscrew axis slows to a stop at approximately 7.008 cube edges and reverses below there. The proposed shortest wavelength is 6.928.

The existing helper also starts following a different wave before reaching that point.

This is a small matrix calculation. It can be made into a permanent regression test without running a wall or a large web.

### Second, keep the three distinct light questions separate

Interpretation.

1. Can a crowd of short-turning versions generate a genuinely long optical phase?
2. Can the proposed web carry a long wave once it is supplied?
3. Can that wave reproduce a measured optical experiment with realistic source and detector conditions?

T115 answers a restricted instance of the first question negatively.

T116 provides encouraging evidence for the second at selected wavelengths.

Neither establishes the proposed origin of the long wave. A result about the second question cannot repair a failed mechanism for the first.

### Third, protect the hypothesis from changes introduced through summaries

The 28-item handoff contains important possible changes to matter, antimatter, charge, spin, gravity, the topology of the stores and the origin of light.

Several are supported only by questions, tentative remarks, or assistant paraphrases. A few conflict directly with the owner's available words.

Before promoting them, preserve three separate fields for each item.

- The owner's actual words and date.
- The assistant's mathematical interpretation.
- The experiment or measurement that could distinguish it from another interpretation.

That would prevent a short “yes” to running a calculation from becoming acceptance of its assumptions, prediction and eventual interpretation.

## 5. What I would run next, cheapest first

### 1. A permanent short-wave dispersion test

Cost: seconds.

I have already run its decisive numerical part independently.

For each of the cube, face, body and box webs, calculate the complete update spectrum from long wavelengths down through the proposed minimum.

Follow each relevant two-dimensional wave space by overlap with its previous value. Record frequency, phase speed, group speed, polarization and longitudinal contamination.

Include the axial, face-diagonal, body-diagonal and several unsymmetrical directions.

A reversal, disappearance of a transverse polarization, or failure to carry a forward packet at the claimed minimum counts against the proposed rule.

The current box rule already fails the forward-packet condition along the body diagonal.

### 2. The steady-source squared-slope control

Cost: seconds from existing output.

Add the comparison from finding 1.15 to the registered reader as a clearly identified subsequent diagnostic.

At one manageable radius compare the stationary linear-system solution, the slope of the averaged field, and the averaged squared slope.

This separates a static field from the motion left by switching on the source.

### 3. A detector calculation for T115

Cost: seconds.

Use actual two-slit distances, give each version its temporal frequency, vary the detector exposure, and normalize the incident power.

Compare a single red wave, two close frequencies, a broad crowd, fixed phase offsets, and a moving packet.

Record the slow and fine parts separately, including the term between routes. Check both equal spacing in wavelength and equal spacing in wave number.

The decisive requirement is a genuine long-wavelength between-route interference term that survives the intended detector averaging.

### 4. A T116 wall and time-window audit

Cost: seconds to minutes at small sizes.

For wavelengths 8 and 16, repeat the following with the same input.

- No wall.
- Completely closed wall.
- Each slit open separately.
- Both open.
- Several read times.
- Several wall thicknesses and absorbing borders.

Save the incoming, reflected and transmitted amounts as well as the fitted pattern. Save the actual residual of the cosine fit.

Use direct determination of both one-opening fields as a check on the mirror shortcut.

The four-time calculation in finding 1.10 establishes that this test is needed.

### 5. The two missing diagonal wavelengths

Cost: minutes.

Register box-diagonal-direction runs at wavelengths 16 and 32 using a reader fixed before either result is viewed.

The important comparison is the direction difference as wavelength increases. Avoid using the newly viewed exploratory numbers as an independent held-out prediction.

### 6. A corrected walk-edge diagnostic

Cost: seconds for the analytic part.

Use the infinite-space complementary-error-function solution directly. Freeze the original eight-run set for the earlier E3 test.

Then compare boundary corrections across more than one radius and more than one fitting interval. Include a prediction for a boundary parameter inferred exclusively from independent walk calculations.

### 7. A genuine closed clock on a swinging link network

Cost: minutes for a small system.

Build a closed route rather than converting an open travel calculation into a clock by definition.

Specify what fixes the rope's length, how its endpoints move, how the runner traverses a junction, and which quantity sets the clock reading.

Vary the wave speed and wavelength independently. Compare the result with a static curved path of the same mean length.

A failure of the one-share clock and two-share propagation relation under these controls would count against the proposed mechanism.

### 8. A coordinate-invariant shared-link check

Cost: small matrices initially.

Require that an arbitrary relabeling of flat space creates zero physical tidal signal according to the discrete rule itself.

Use the earlier exact counterexample and several other directions. Test the invisible alternating length patterns.

This should precede an attempt to claim that the web carries the published ten-number mathematics dynamically.

### 9. A dimensionally consistent store budget

Cost: arithmetic until a release rule is provided.

Keep four quantities separate throughout.

- Number of stores.
- Energy per store.
- Number of released photons.
- Energy per photon at the specified release epoch.

Include the unmatched rows in the total and specify any later production of entropy.

Until those quantities are connected, a matched matter-to-light count cannot determine the initial energy or certify the size of the starting object.

## 6. What in the review handoff was unclear or leading

1. “The owner's shortest wave” assumes an unresolved conclusion. The geometry supplies a possible advance. Whether it is the physical minimum is one of the questions the dynamics must answer.
2. The wording “one wave sent … on four webs” is misleading. Four step sets exist in the module. The eight registered wall settings use three of them. There is no registered body-web slit experiment.
3. The instructions about sandbox reruns are not universally true. Several scripts use a fixed output name and refuse to overwrite it. They do not all create the next numbered file automatically. The sheet look and walk-arrival look are examples. I avoided changing the repository.
4. The phrase “exact” is used for several different things. Deterministic floating-point simulations, exact identities, graph counts and numerical approximations should be distinguished. Deterministic does not mean free of numerical or modeling error.
5. A question framed as whether the second edge look was adjusted until it agreed invites an inference about motive. The evidence establishes a disclosed numerical change and revised tolerances after a failure. It does not establish intent to obtain a desired result.
6. The 28-decision count presupposes that all 28 are decisions. A neutral description would call them proposed additions attributed to the owner by the chat session.
7. The provenance question correctly asks for metadata, but the metadata format cannot establish all the facts requested. In particular, the source of a dirty run and the contents of an external submission require more than a commit identifier and an untracked-file list.
8. The division between the blind portion and the later source review is useful. It would be clearer to distinguish registered predictions, exploratory predictions already informed by earlier calculations, and mathematical consequences that could be written down without running the experiment.
9. The handoff's emphasis on three prior-work searches leaves some necessary sources outside its immediate scope. In particular, the measurement underlying the two-slit comparison and the assumptions behind the absorbing boundary deserve the same priority as the nearest proposed model.
10. Dates should consistently carry their originating time zone. December 25 UTC can describe work done on the evening of December 24 Eastern. The December 26 Eastern chat can appear as December 27 UTC. The merge commit order is more reliable than apparent day-to-day order in the prose.

Overall assessment. The registered calculations are reproducible within the scope I could rerun. Their numerical words largely survive independent review. The most consequential failures are in the identification of the shortest propagating wave, the interpretation of squared slopes, the optical measurement used as a target, the conversion of counts to energy, and the promotion of assistant interpretations into the owner's decisions.

The immediate scientific priority is the short-wave propagation problem. The immediate record-keeping priority is preserving the distinction between what the owner said, what the assistant constructed, and what the calculation actually established.
