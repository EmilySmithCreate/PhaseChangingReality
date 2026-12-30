"""Sandbox look (27 December 2026): the published neighbors on time and on a universe that computes,
redone with THEIR formulas before anything of ours is set beside them.

Why: her instruction of 27 December 2026 ("Please read the nearest published, incorporating their approach,
math, models, and analogies where possible. if they do not align with what we are seeing, explain where.")
and rule 2 (reproduce a published number before leaning on it). The reading note is
docs/reading/notes/2026-12-27_neighbors_time_and_computing_universe.md.

Arithmetic and small exact matrices only; nothing is simulated, the one random draw is a seeded shuffle
(seed 20261227). A look: it can kill but not crown (rule 16). No registered result is read.

THE PUBLISHED FORMULAS USED (each read in the paper's own text, 27 December 2026)
  Lloyd, "Computational capacity of the universe", arXiv:quant-ph/0110141v1
    eq. (1)  #ops ~ rho c^5 t^4 / hbar           with his inputs rho ~ 1e-27 kg/m^3, t ~ 1e10 years
    eq. (2)  #ops ~ (t / t_P)^2                  t_P = sqrt(G hbar / c^5) = 5.391e-44 s
    eq. (3)  #bits ~ (#ops)^(3/4)                from S = (4 k_B / 3) (pi^2 n / 30)^(1/4) (rho c / hbar)^(3/4) V,
                                                 I = S / (k_B ln 2), V ~ c^3 t^3
    His sign "~" means equal up to factors like 2 pi: "log X = log Y + O(1)".
  't Hooft, "The Cellular Automaton Interpretation of Quantum Mechanics", arXiv:1405.1548v3
    eq. (2.13) to (2.18)  the cogwheel with 3 states; eq. (2.20) to (2.26) with N states:
        U|n> = |n+1 mod N>,  eigenvalues exp(-2 pi i k / N),  H|k> = (2 pi k / N)|k>,
        H = pi (1 - 1/N) - (pi/N) sum_{n=1}^{N-1} ( i / tan(pi n / N) + 1 ) U^n
    Sec. 2.2.2  any finite, deterministic, time-reversible model is a set of cogwheels
    eq. (7.1), (7.2)  the 5-state model with information loss (4)->(5)->(1)->(2)->(3)->(1)
  Moreva and others, "Time from quantum entanglement: an experimental illustration", arXiv:1310.4691v1
    eq. (1), (2)  |Psi> = (|H>|V> - |V>|H>)/sqrt 2,  H_c = H_r = i hbar w (|H><V| - |V><H|),
                  (H_c + H_r)|Psi> = 0,  and  <phi(t)|Psi> = exp(-i H_r t)|psi(0)>
    eq. (12), (13)  p(3|t1) = (1 + 2 cos^2 w tau)/4,  p(3|t2) = (1 + 2 sin^2 w tau)/4
  Dolce and Perali, "On the Compton clock and the undulatory nature of particle mass in graphene systems",
  arXiv:1403.7037v2
    eq. (4), (5)  T_C = C_h / v_F,  m = h / (C_h v_F);  for a free particle T_C = h / (m c^2)

EXPECTATIONS, written before the script was run (by hand)
  N1  Lloyd's eq. (1) with his inputs gives between 1e119 and 1e120 (by hand 2.3e119), and his eq. (2)
      between 1e121 and 1e122 (by hand 3.4e121). The two forms differ by about 150 because 1/(G t^2) is
      1.5e-25 kg/m^3 against the 1e-27 he puts in. "1e120" is right to about one and a half powers of ten.
  N2  His bits: (#ops)^(3/4) from eq. (1) is between 1e89 and 1e90 (by hand 3.3e89); with the front factor
      for light alone (n = 2) and the ln 2, between 1e89 and 1e91 (by hand 5.7e89). The entropy formula
      reproduces eq. (3) only with V to the first power (the text extracted from the arXiv PDF reads
      "V 1/4", which does not have the right units).
  N3  The same kind of count from the sheet look's own inputs: 1.5e89 particles of old light are about
      3.6 units of entropy each, so about 8e89 bits; their energy TODAY is about 1e77 proton rest energies,
      a thousandth of the matter's 9e79 (the known ratio of light to ordinary matter today, about 1.1e-3).
      A count becomes an energy only with the energy of each particle at a stated time.
  N4  The cogwheel, N = 3, 5, 12, 60: the eigenvalues are exactly exp(-2 pi i k / N); his formula (2.26)
      gives a Hermitian H with levels 2 pi k / N, evenly spaced, and exp(-i H) = U to 1e-10; U^N is the
      identity and no smaller power is. At N = 3 the matrix is his (2.18) with kappa = -1/2 + i sqrt(3)/6.
  N5  A shuffled permutation of 12 states: every state comes back after exactly its cycle's length; the
      whole machine after the least common multiple of the lengths, and not before.
  N6  His 5-state model with information loss: the matrix is not unitary; states 4 and 5 are visited once
      and never again; there are 3 classes {1}, {2,4}, {3,5} and the classes go round as a 3-cogwheel.
      So "the rule never changes" does not give "every start comes round again" even with no chance in it.
  N7  A rule with a coin. (a) Flip once, then repeat for ever: the start is never visited again, and half
      of the histories never show the other face. (b) The lazy cogwheel (advance with chance p, else stay),
      N = 12, p = 1/2: the eigenvalues 1 - p + p exp(-2 pi i k / N) lie inside the unit circle but for
      k = 0, so there is no Hamiltonian in his sense and no recurrence time: the time for one full turn is
      spread (mean N/p = 24, standard deviation sqrt(N (1-p))/p = 4.90) and no single time has chance one.
      At p = 1 it is the cogwheel again, 12 steps exactly.
  N8  Moreva: (H_c + H_r)|Psi> = 0 exactly; the part read off against the clock moves as exp(-i H_r t)
      to 1e-12; the average over the hidden time reproduces (1 + 2 cos^2 w tau)/4 and (1 + 2 sin^2 w tau)/4
      to 1e-9 at seven delays. The reading swings between 1/4 and 3/4, not 0 and 1 (a clock with two marks).
  N9  Dolce and Perali: a tube 1e-9 m round at v_F = 1e6 m/s has T_C = 1e-15 s and m = 6.6e-31 kg (0.73 of
      an electron); the free electron's T_C is 8.1e-21 s (they write "about 1e-21"). A smaller loop is a
      larger mass: m is as 1 over the circumference.

Usage: python sandbox/neighbors_time_and_computing_look.py
       (prints; writes sandbox/out/neighbors_time_and_computing_look_runN.txt, the first N that is free)
"""
import math
import sys
from pathlib import Path

import numpy as np

out = []


def say(s=""):
    out.append(s)
    print(s)


held = {}


def verdict(tag, ok, note=""):
    held[tag] = bool(ok)
    say(f"  {tag} {'HELD' if ok else 'FAILED'}{(': ' + note) if note else ''}")


# ---------------------------------------------------------------- constants (CODATA, general knowledge)
HBAR = 1.054571817e-34
H_PLANCK = 6.62607015e-34
C = 2.99792458e8
G = 6.67430e-11
KB = 1.380649e-23
YEAR = 3.15576e7
M_E = 9.1093837e-31
M_P = 1.67262192e-27

# ---------------------------------------------------------------- N1, N2  Lloyd
say("N1, N2  Lloyd (arXiv:quant-ph/0110141), his formulas with his inputs")
rho = 1e-27
t = 1e10 * YEAR
ops1 = rho * C**5 * t**4 / HBAR
t_p = math.sqrt(G * HBAR / C**5)
ops2 = (t / t_p) ** 2
say(f"  t = {t:.4e} s; Planck time = {t_p:.4e} s (he prints 5.391e-44)")
say(f"  eq. (1)  rho c^5 t^4 / hbar = {ops1:.3e}   (log10 = {math.log10(ops1):.2f})")
say(f"  eq. (2)  (t / t_P)^2        = {ops2:.3e}   (log10 = {math.log10(ops2):.2f})")
say(f"  ratio (2)/(1) = {ops2 / ops1:.1f};  1/(G t^2) = {1 / (G * t * t):.3e} kg/m^3 against his 1e-27")
verdict("N1", 1e119 < ops1 < 1e120 and 1e121 < ops2 < 1e122 and 100 < ops2 / ops1 < 200)

bits_bare = ops1**0.75
V = C**3 * t**3
n_dof = 2.0
s_over_k_V1 = (4.0 / 3.0) * (math.pi**2 * n_dof / 30.0) ** 0.25 * (rho * C / HBAR) ** 0.75 * V
s_over_k_V14 = (4.0 / 3.0) * (math.pi**2 * n_dof / 30.0) ** 0.25 * (rho * C / HBAR) ** 0.75 * V**0.25
bits_full = s_over_k_V1 / math.log(2)
say(f"  eq. (3)  (#ops)^(3/4) = {bits_bare:.3e}")
say(f"  entropy formula with V^1   and n = 2: S/k = {s_over_k_V1:.3e}; bits = {bits_full:.3e}")
say(f"  entropy formula with V^1/4 as extracted: {s_over_k_V14:.3e} (not a pure number: wrong units)")
say(f"  (rho c / hbar)^(3/4) V / (#ops)^(3/4) = {(rho * C / HBAR) ** 0.75 * V / bits_bare:.12f}")
kT = (30.0 * HBAR**3 * C**5 * rho / (math.pi**2 * n_dof)) ** 0.25
say(f"  the temperature if all his matter became light: {kT / KB:.2f} K")
verdict(
    "N2",
    1e89 < bits_bare < 1e90
    and 1e89 < bits_full < 1e91
    and abs((rho * C / HBAR) ** 0.75 * V / bits_bare - 1) < 1e-9,
)

# ---------------------------------------------------------------- N3  the sheet look's inputs, counted his way
say()
say("N3  the same bookkeeping on the inputs of sandbox/sheet_size_options_look.py (general knowledge, to verify)")
ETA = 6.1e-10
N_GAMMA = 4.11e8
R_OBS = 4.40e26
T_CMB = 2.7255
vol = 4.0 / 3.0 * math.pi * R_OBS**3
n_light = N_GAMMA * vol
n_matter = ETA * n_light
ZETA3 = 1.2020569031595943
s_per_photon = 2 * math.pi**4 / (45 * ZETA3)          # entropy of black-body light for each particle, in k
e_per_photon = math.pi**4 / (30 * ZETA3) * KB * T_CMB  # mean energy of a particle of black-body light
bits_light = n_light * s_per_photon / math.log(2)
e_light_today = n_light * e_per_photon
e_matter = n_matter * M_P * C**2
say(f"  particles of old light {n_light:.3e}; of matter {n_matter:.3e}")
say(f"  entropy for each particle of light {s_per_photon:.4f} k; bits in the old light {bits_light:.3e}")
say(f"  energy for each particle of light today {e_per_photon:.4e} J = {e_per_photon / 1.602176634e-19:.3e} eV")
say(f"  energy of the old light today, in proton rest energies: {e_light_today / (M_P * C * C):.3e}")
say(f"  light's energy over matter's rest energy today: {e_light_today / e_matter:.3e}")
verdict(
    "N3",
    5e89 < bits_light < 1.2e90
    and 5e76 < e_light_today / (M_P * C * C) < 2e77
    and 0.9e-3 < e_light_today / e_matter < 1.3e-3,
)

# ---------------------------------------------------------------- N4  the cogwheel
say()
say("N4  't Hooft's cogwheel (arXiv:1405.1548, eq. 2.13 to 2.26)")


def cogwheel(N):
    U = np.zeros((N, N), dtype=complex)
    for n in range(N):
        U[(n + 1) % N, n] = 1.0
    return U


def hooft_H(U):
    N = U.shape[0]
    H = math.pi * (1 - 1.0 / N) * np.eye(N, dtype=complex)
    Un = np.eye(N, dtype=complex)
    for n in range(1, N):
        Un = Un @ U
        H = H - (math.pi / N) * (1j / math.tan(math.pi * n / N) + 1.0) * Un
    return H


def expm_herm(H):
    w, v = np.linalg.eigh(H)
    return (v * np.exp(-1j * w)) @ v.conj().T


ok4 = True
for N in (3, 5, 12, 60):
    U = cogwheel(N)
    ev = np.linalg.eigvals(U)
    want = np.exp(-2j * math.pi * np.arange(N) / N)
    d_ev = max(min(abs(e - w) for w in want) for e in ev)
    H = hooft_H(U)
    herm = np.abs(H - H.conj().T).max()
    lev = np.sort(np.linalg.eigvalsh((H + H.conj().T) / 2))
    d_lev = np.abs(lev - 2 * math.pi * np.arange(N) / N).max()
    d_exp = np.abs(expm_herm((H + H.conj().T) / 2) - U).max()
    P = np.eye(N, dtype=complex)
    first_identity = None
    for m in range(1, N + 1):
        P = P @ U
        if np.abs(P - np.eye(N)).max() < 1e-12:
            first_identity = m
            break
    say(
        f"  N = {N:2d}: eigenvalues off by {d_ev:.1e}; H Hermitian to {herm:.1e}; levels off 2 pi k/N by "
        f"{d_lev:.1e}; exp(-iH) - U = {d_exp:.1e}; first power that is the identity: {first_identity}"
    )
    ok4 = ok4 and d_ev < 1e-10 and herm < 1e-10 and d_lev < 1e-10 and d_exp < 1e-10 and first_identity == N
kappa = -0.5 + 1j * math.sqrt(3) / 6
H3_book = (2 * math.pi / 3) * np.array(
    [[1, kappa, kappa.conjugate()], [kappa.conjugate(), 1, kappa], [kappa, kappa.conjugate(), 1]]
)
d218 = np.abs(hooft_H(cogwheel(3)) - H3_book).max()
say(f"  N = 3 against his printed matrix (2.18): largest difference {d218:.1e}")
verdict("N4", ok4 and d218 < 1e-10)

# ---------------------------------------------------------------- N5  a general permutation
say()
say("N5  a shuffled permutation of 12 states (his Sec. 2.2.2: a set of cogwheels)")
rng = np.random.default_rng(20261227)
perm = rng.permutation(12)
seen = [False] * 12
cycles = []
for s in range(12):
    if not seen[s]:
        cyc = []
        x = s
        while not seen[x]:
            seen[x] = True
            cyc.append(x)
            x = int(perm[x])
        cycles.append(cyc)
lengths = sorted(len(c) for c in cycles)
whole = math.lcm(*lengths)
ok5 = True
for c in cycles:
    for s in c:
        x, steps = int(perm[s]), 1
        while x != s:
            x, steps = int(perm[x]), steps + 1
        ok5 = ok5 and steps == len(c)
x = list(range(12))
first_whole = None
for m in range(1, whole + 1):
    x = [int(perm[v]) for v in x]
    if x == list(range(12)):
        first_whole = m
        break
say(f"  the map: {perm.tolist()}")
say(f"  cycle lengths {lengths}; least common multiple {whole}; the whole machine first returns at step {first_whole}")
verdict("N5", ok5 and first_whole == whole)

# ---------------------------------------------------------------- N6  information loss
say()
say("N6  his 5-state model with information loss, (4)->(5)->(1)->(2)->(3)->(1)  (eq. 7.1, 7.2)")
nxt = {4: 5, 5: 1, 1: 2, 2: 3, 3: 1}
U5 = np.zeros((5, 5))
for a, b in nxt.items():
    U5[b - 1, a - 1] = 1.0
book = np.array([[0, 0, 1, 0, 1], [1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 1, 0]], float)
say(f"  our matrix equals his printed (7.2): {bool((U5 == book).all())}")
say(f"  U^T U is the identity: {bool(np.allclose(U5.T @ U5, np.eye(5)))} (diagonal of U U^T: {np.diag(U5 @ U5.T).tolist()})")
visits = {s: 0 for s in nxt}
s = 4
for _ in range(1000):
    visits[s] += 1
    s = nxt[s]
say(f"  visits in 1,000 steps from state 4: {visits}")


def meet(a, b, horizon=20):
    for _ in range(horizon):
        if a == b:
            return True
        a, b = nxt[a], nxt[b]
    return a == b


classes = []
for s in sorted(nxt):
    for cl in classes:
        if meet(s, cl[0]):
            cl.append(s)
            break
    else:
        classes.append([s])
cls_of = {s: i for i, cl in enumerate(classes) for s in cl}
class_map = {i: cls_of[nxt[cl[0]]] for i, cl in enumerate(classes)}
well = all(cls_of[nxt[s]] == class_map[cls_of[s]] for s in nxt)
i, turn = class_map[0], 1
while i != 0:
    i, turn = class_map[i], turn + 1
say(f"  classes {classes}; the classes map as {class_map} (well defined: {well}); they go round in {turn} steps")
verdict(
    "N6",
    (U5 == book).all()
    and not np.allclose(U5.T @ U5, np.eye(5))
    and visits[4] == 1
    and visits[5] == 1
    and sorted(map(sorted, classes)) == [[1], [2, 4], [3, 5]]
    and well
    and turn == 3,
)

# ---------------------------------------------------------------- N7  a rule with a coin
say()
say("N7  a rule with a coin in it")
# (a) flip once, then repeat for ever: states S, H, T; column = from, row = to
Ma = np.array([[0, 0, 0], [0.5, 1, 0], [0.5, 0, 1]])
p = np.array([1.0, 0, 0])
back_to_start = 0.0
for _ in range(200):
    p = Ma @ p
    back_to_start = max(back_to_start, p[0])
say(f"  (a) flip once then repeat: chance of being at the start at any later step {back_to_start:.1f}; "
    f"after 200 steps the chances are {p.tolist()}; eigenvalues {sorted(np.linalg.eigvals(Ma).real.tolist())}")
say("      a history that reads H never shows T, and the other way round: half never show the other face")
# (b) the lazy cogwheel
N, pp = 12, 0.5
Mb = (1 - pp) * np.eye(N) + pp * cogwheel(N).real
evb = np.linalg.eigvals(Mb)
want_b = 1 - pp + pp * np.exp(-2j * math.pi * np.arange(N) / N)
d_evb = max(min(abs(e - w) for w in want_b) for e in evb)
mods = np.sort(np.abs(want_b))[::-1]
tmax = 400
dist = [0.0] * (tmax + 1)
for tt in range(N, tmax + 1):
    dist[tt] = math.comb(tt - 1, N - 1) * pp**N * (1 - pp) ** (tt - N)
tot = sum(dist)
mean = sum(tt * q for tt, q in enumerate(dist))
var = sum(tt * tt * q for tt, q in enumerate(dist)) - mean**2
say(f"  (b) lazy cogwheel, N = {N}, p = {pp}: eigenvalues off 1-p+p exp(-2 pi i k/N) by {d_evb:.1e}; "
    f"largest moduli {mods[0]:.4f}, {mods[1]:.4f}; smallest {mods[-1]:.4f}")
say(f"      time for one full turn: total chance {tot:.12f}, mean {mean:.6f} (N/p = {N / pp:.1f}), "
    f"standard deviation {math.sqrt(var):.6f} (sqrt(N(1-p))/p = {math.sqrt(N * (1 - pp)) / pp:.6f}); "
    f"the likeliest single time has chance {max(dist):.4f}")
dist1 = [math.comb(tt - 1, N - 1) * 1.0**N * (0.0 ** (tt - N)) for tt in range(N, N + 3)]
say(f"      at p = 1 the chances of a full turn at {N}, {N + 1}, {N + 2} steps are {dist1}")
verdict(
    "N7",
    back_to_start == 0.0
    and abs(p[1] - 0.5) < 1e-12
    and abs(p[2] - 0.5) < 1e-12
    and d_evb < 1e-10
    and abs(mods[0] - 1) < 1e-12
    and mods[1] < 1 - 1e-3
    and abs(mean - N / pp) < 1e-6
    and abs(math.sqrt(var) - math.sqrt(N * (1 - pp)) / pp) < 1e-6
    and max(dist) < 1
    and dist1 == [1.0, 0.0, 0.0],
)

# ---------------------------------------------------------------- N8  Moreva and others
say()
say("N8  Moreva and others (arXiv:1310.4691): a still whole whose part moves against a clock part")
w = 1.0
h1 = 1j * w * np.array([[0, 1], [-1, 0]], dtype=complex)   # i w (|H><V| - |V><H|), basis (H, V)
I2 = np.eye(2, dtype=complex)
Htot = np.kron(h1, I2) + np.kron(I2, h1)
eH, eV = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)
Psi = (np.kron(eH, eV) - np.kron(eV, eH)) / math.sqrt(2)
say(f"  |(H_c + H_r) Psi| = {np.abs(Htot @ Psi).max():.1e};  H_c Hermitian: {bool(np.allclose(h1, h1.conj().T))}")


def U1(tt):
    c, s = math.cos(w * tt), math.sin(w * tt)
    return np.array([[c, s], [-s, c]], dtype=complex)       # exp(-i h1 t)


worst = 0.0
psi0 = np.kron(eH.conj(), I2) @ Psi
for tt in np.linspace(0.0, 3.0, 13):
    phi_t = U1(tt) @ eH
    psi_t = np.kron(phi_t.conj(), I2) @ Psi
    worst = max(worst, np.abs(psi_t - U1(tt) @ psi0).max())
say(f"  <phi(t)|Psi> against exp(-i H_r t)<phi(0)|Psi>, 13 times: largest difference {worst:.1e}")
M = 20000
phi = (np.arange(M) + 0.5) * 2 * math.pi / M
worst12 = worst13 = 0.0
lo, hi = 1.0, 0.0
for wtau in np.linspace(0.0, math.pi, 7):
    p31 = np.mean(np.cos(phi + wtau) ** 2 * np.cos(phi) ** 2)
    p41 = np.mean(np.cos(phi + wtau) ** 2 * np.sin(phi) ** 2)
    p32 = np.mean(np.sin(phi + wtau) ** 2 * np.cos(phi) ** 2)
    p42 = np.mean(np.sin(phi + wtau) ** 2 * np.sin(phi) ** 2)
    c1, c2 = p31 / (p31 + p41), p32 / (p32 + p42)
    worst12 = max(worst12, abs(c1 - (1 + 2 * math.cos(wtau) ** 2) / 4))
    worst13 = max(worst13, abs(c2 - (1 + 2 * math.sin(wtau) ** 2) / 4))
    lo, hi = min(lo, c1, c2), max(hi, c1, c2)
say(f"  eq. (12): largest difference {worst12:.1e};  eq. (13): {worst13:.1e};  the reading runs from {lo:.4f} to {hi:.4f}")
verdict(
    "N8",
    np.abs(Htot @ Psi).max() < 1e-12 and worst < 1e-12 and worst12 < 1e-9 and worst13 < 1e-9
    and abs(lo - 0.25) < 1e-9 and abs(hi - 0.75) < 1e-9,
)

# ---------------------------------------------------------------- N9  Dolce and Perali
say()
say("N9  Dolce and Perali (arXiv:1403.7037): a mass from a loop of something that has none")
C_h, v_F = 1e-9, 1e6
T_tube = C_h / v_F
m_tube = H_PLANCK / (C_h * v_F)
T_e = H_PLANCK / (M_E * C * C)
lam_e = H_PLANCK / (M_E * C)
lam_p = H_PLANCK / (M_P * C)
say(f"  tube 1e-9 m round, v_F = 1e6 m/s: T_C = {T_tube:.2e} s; m = {m_tube:.3e} kg = {m_tube / M_E:.3f} electron masses")
say(f"  free electron: T_C = h/(m c^2) = {T_e:.3e} s; the loop light would have to run for that mass: "
    f"{lam_e:.4e} m (electron), {lam_p:.4e} m (proton)")
say(f"  twice the loop, half the mass: m(2 C)/m(C) = {(H_PLANCK / (2 * C_h * v_F)) / m_tube:.2f}")
verdict(
    "N9",
    abs(T_tube - 1e-15) < 1e-20 and 0.70 < m_tube / M_E < 0.76 and 8.0e-21 < T_e < 8.2e-21 and lam_p < lam_e,
)

# ---------------------------------------------------------------- tally
say()
n_ok = sum(held.values())
say(f"TALLY: {n_ok} of {len(held)} expectations held" + ("" if n_ok == len(held) else
    "; FAILED: " + ", ".join(k for k, v in held.items() if not v)))

outdir = Path(__file__).resolve().parent / "out"
outdir.mkdir(exist_ok=True)
k = 1
while (outdir / f"neighbors_time_and_computing_look_run{k}.txt").exists():
    k += 1
target = outdir / f"neighbors_time_and_computing_look_run{k}.txt"
target.write_bytes(("\n".join(out) + "\n").encode("utf-8"))
print(f"\nwrote {target}")
sys.exit(0)
