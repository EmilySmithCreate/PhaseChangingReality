"""A rule for a magnet: candidates built only from what the record already has. A look (sandbox).

Her words of 2 January 2027: "A rule for a magnet. this seems really important and like something we
should be able to figure out as we have charge and spin to work with. what are some ideas that fit
within the existing framework."

Ours, unaudited, exploratory. It can stop a candidate; it cannot crown one (rule 16). Arithmetic on
measured numbers and on the record's own figures; no ring is read.

What it takes from the record
  - charge in thirds of twist: up +2, down -1, electron -3 (hers);
  - a half spin on each curl that holds twist, a curl for each quark (hers, the putting together ours);
  - in the lightest particles two of the same kind never cancel each other's spin (print's rule, on
    her agreement, 31 December 2026);
  - her ladder: one part 0.4332 MeV (with our split of the electron's weight), an up's curl 4 parts,
    a down's 9, a coil 16 parts.
What it takes from print
  - one spinning charge e of weight m and half spin is a magnet of e/(2m) in natural units (Dirac's
    value, "one magneton"; general knowledge, to verify);
  - how three half spins add (the ordinary rules for adding spins).

Candidate rule (print's, in her objects): each curl that holds twist is a small magnet, its charge
divided by the weight it carries round, along its spin; the particle's magnet is their sum, each
counted by its share of the spin. The candidates differ only in "the weight it carries round":
  A  its own curl's weight on her ladder;
  B  an equal share of the whole particle's weight;
  C  its own curl's weight and an equal share of the coil.

Checks, written before the run (M1, M2 and M8 could fail; the rest are arithmetic)
  M1  Two alike lined up (spin 1) with one odd, total a half: the shares of spin are 2/3, 2/3, -1/3.
  M2  With one weight for an up's and a down's curl, neutron over proton is -2/3 exactly, whatever
      the weight; the measured ratio is within 3 percent of it.
  M3  Candidate A gives a proton's magnet more than 100 times the measured one (stopped).
  M4  Candidate B gives 3 and -2 (each in its own particle's magnetons); both within 8 percent.
  M5  Candidate C differs from B by less than 1 percent.
  M6  The weights the two measured magnets ask of an up's and a down's carrier add, for a proton, to
      more than the proton weighs.
  M7  An electron and a muon as one charge with the whole weight: one magneton each, measured to
      within 0.12 percent; the remainder is within 1 percent of 1/(2 pi 137.036).
  M8  Print's figures come out (reproduce before extending): one weight for an up's and a down's
      carrier, fitted to the proton's magnet, is 336 MeV; the neutron is then -1.86, a delta of
      charge two 5.59 (twice 2.7928; print's table rounds it to 5.58) and a delta of charge one 2.79
      nuclear magnetons. (Reworded 2 January 2027 on the audit: this said 5.58 while the check asks 5.59.)
  M9  A delta of charge two (three ups, all lined up, 1,232 MeV): candidate B gives a magnet inside
      the measured 4.52 +- 0.67. (Written after the arithmetic was done by hand, so it scores
      arithmetic and is not a prediction. The measurement is too wide to decide: print's 5.58 is
      1.6 of its error bars away.)

Measured values: Particle Data Group, public service, 2026 edition, read 2 January 2027:
S016MM, S017MM (magnets, in nuclear magnetons), S003MM, S004MM ((g - 2)/2), S016M, S017M.
Print's rule and figures: the group's review "15. Quark Model" (revised August 2025), section 15.6,
equations 15.35 to 15.39 and Table 15.8, read again in its own text on 2 January 2027; the measured
magnets of the two deltas, 4.52 +- 0.67 and 2.3 to 4.5, are that table's.

Runs. Run 1 (kept, `sandbox/out/magnet_rule_look_run1.txt`) had two slips of ours: a proton's curls
were counted as 18 parts (they are 17), which moved candidate C's proton by 0.0003; and M8 compared
with "338 and 322 MeV, the published fit", recalled from memory. The review as opened has no such
fit: it uses one weight, 336 MeV. Run 2 corrects both and adds M9.
"""
import math
import sys
from fractions import Fraction as F
from itertools import product

sys.stdout.reconfigure(encoding="utf-8")

MU_P, MU_N = 2.7928473446, -1.9130428
A_E, A_MU = 0.00115965218062, 0.00116592072
M_P, M_N = 938.27208943, 939.5654219
PART = 0.4332
UP_CURL, DOWN_CURL, COIL = 4 * PART, 9 * PART, 16 * PART
Q_UP, Q_DOWN = F(2, 3), F(-1, 3)

held = []


def check(name, ok, text):
    held.append(ok)
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


# M1: the state of total spin 1/2, up, built from two alike in spin 1 and one odd.
# |1/2,+1/2> = sqrt(2/3) |1,+1>|down> - sqrt(1/3) |1,0>|up>;  |1,0> = (|ud> + |du>)/sqrt(2).
amp = {}
amp[(1, 1, -1)] = math.sqrt(2 / 3)
amp[(1, -1, 1)] = -math.sqrt(1 / 3) / math.sqrt(2)
amp[(-1, 1, 1)] = -math.sqrt(1 / 3) / math.sqrt(2)
norm = sum(a * a for a in amp.values())
share = [sum(a * a * s[i] for s, a in amp.items()) / norm / 2 for i in range(3)]   # in units of spin
# the same by exact counting: weights 2/3, 1/6, 1/6
w = {(1, 1, -1): F(2, 3), (1, -1, 1): F(1, 6), (-1, 1, 1): F(1, 6)}
sig = [sum(p * s[i] for s, p in w.items()) for i in range(3)]      # twice the spin each carries
# total spin squared of the three must be 3/4: check the state is the half-spin one, by brute force
def total_s2(amps):
    states = list(product((1, -1), repeat=3))
    vec = {s: amps.get(s, 0.0) for s in states}
    out = {s: 0.0 for s in states}
    for s in states:
        a = vec[s]
        if a == 0.0:
            continue
        # sum over pairs of s_i . s_j = (1/4) sz sz + (1/2)(flip-flop)
        diag = 3 * 0.75
        for i in range(3):
            for j in range(i + 1, 3):
                diag += 2 * 0.25 * s[i] * s[j]
                if s[i] != s[j]:
                    t = list(s)
                    t[i], t[j] = t[j], t[i]
                    out[tuple(t)] += 2 * 0.5 * a
        out[s] += diag * a
    return sum(vec[s] * out[s] for s in states) / sum(v * v for v in vec.values())


s2 = total_s2(amp)
check("M1", sig == [F(2, 3), F(2, 3), F(-1, 3)] and abs(s2 - 0.75) < 1e-12
      and all(abs(share[i] * 2 - float(sig[i])) < 1e-12 for i in range(3)),
      f"shares of the spin {sig[0]}, {sig[1]}, {sig[2]}; total spin squared {s2:.4f} (3/4 is a half spin)")


def magnet(q_alike, m_alike, q_odd, m_odd):
    """In nuclear magnetons: sum of share x charge x (proton weight / carried weight)."""
    return float(2 * sig[0] * q_alike) * M_P / m_alike + float(sig[2] * q_odd) * M_P / m_odd


# M2
ratios = [magnet(Q_DOWN, m, Q_UP, m) / magnet(Q_UP, m, Q_DOWN, m) for m in (1.0, 50.0, 336.0, 5000.0)]
exact_ratio = (2 * sig[0] * Q_DOWN + sig[2] * Q_UP) / (2 * sig[0] * Q_UP + sig[2] * Q_DOWN)
meas_ratio = MU_N / MU_P
check("M2", exact_ratio == F(-2, 3) and all(abs(r + 2 / 3) < 1e-12 for r in ratios)
      and abs(meas_ratio / float(exact_ratio) - 1) < 0.03,
      f"neutron over proton {exact_ratio} by the rule; measured {meas_ratio:.5f}, "
      f"{100 * (meas_ratio / float(exact_ratio) - 1):+.2f} percent from it")

print()
print(f"{'candidate':<44}{'proton':>9}{'neutron':>10}   against measured {MU_P:.4f} and {MU_N:.4f}")


def row(name, p, n):
    print(f"{name:<44}{p:>9.3f}{n:>10.3f}   {100 * (p / MU_P - 1):+9.1f} %  {100 * (n / MU_N - 1):+8.1f} %")


# A: bare curls
pA = magnet(Q_UP, UP_CURL, Q_DOWN, DOWN_CURL)
nA = magnet(Q_DOWN, DOWN_CURL, Q_UP, UP_CURL)
row("A  its own curl's weight (4 and 9 parts)", pA, nA)
# B: an equal share of the whole
pB = magnet(Q_UP, M_P / 3, Q_DOWN, M_P / 3)
nB = magnet(Q_DOWN, M_N / 3, Q_UP, M_N / 3)
row("B  a third of the whole particle each", pB, nB)
# C: own curl and a third of the coil
coil_p = M_P - (2 * UP_CURL + DOWN_CURL)              # 17 parts: two ups and a down
coil_n = M_N - (UP_CURL + 2 * DOWN_CURL)              # 22 parts
pC = magnet(Q_UP, UP_CURL + coil_p / 3, Q_DOWN, DOWN_CURL + coil_p / 3)
nC = magnet(Q_DOWN, DOWN_CURL + coil_n / 3, Q_UP, UP_CURL + coil_n / 3)
row("C  its own curl and a third of the coil", pC, nC)
print()

check("M3", pA / MU_P > 100, f"candidate A's proton is {pA:.0f} nuclear magnetons, {pA / MU_P:.0f} times the measured")
check("M4", abs(pB - 3) < 1e-9 and abs(nB * M_N / M_P + 2) < 1e-9
      and abs(pB / MU_P - 1) < 0.08 and abs(nB / MU_N - 1) < 0.08,
      f"candidate B: 3 and -2 in each particle's own magnetons ({pB:.4f} and {nB:.4f} nuclear magnetons)")
check("M5", abs(pC / pB - 1) < 0.01 and abs(nC / nB - 1) < 0.01,
      f"candidate C: {pC:.4f} and {nC:.4f}; the coil in a proton is {coil_p:.1f} MeV of {M_P:.1f}")

# M6 and M8: what the two measured magnets ask
mu_u = (4 * MU_P + MU_N) / 5
mu_d = (4 * MU_N + MU_P) / 5
m_u = float(Q_UP) * M_P / mu_u
m_d = float(Q_DOWN) * M_P / mu_d
m_equal_p = M_P / MU_P
m_equal_n = -2 / 3 * M_P / MU_N
print()
print(f"What the measured magnets ask: an up's magnet {mu_u:.4f}, a down's {mu_d:.4f} nuclear magnetons;")
print(f"   two weights solved from the two magnets (ours): {m_u:.1f} MeV (up) and {m_d:.1f} MeV (down), "
      f"{m_u / COIL:.1f} and {m_d / COIL:.1f} coils;")
print(f"   two ups and a down: {2 * m_u + m_d:.1f} MeV, {100 * ((2 * m_u + m_d) / M_P - 1):+.1f} percent on the proton's {M_P:.1f};")
print(f"   one weight for both: {m_equal_p:.1f} MeV from the proton, {m_equal_n:.1f} from the neutron.")
check("M6", 2 * m_u + m_d > M_P, f"the carriers' weights add to {2 * m_u + m_d:.1f} MeV, more than the proton's {M_P:.1f}")
kappa = MU_P
check("M8", round(m_equal_p) == 336 and f"{-2 / 3 * kappa:.2f}" == "-1.86" and f"{2 * kappa:.2f}" == "5.59"
      and f"{kappa:.2f}" == "2.79",
      f"print's one weight {m_equal_p:.1f} MeV; neutron {-2 / 3 * kappa:.2f}, delta of charge two {2 * kappa:.2f} "
      f"(the table prints 5.58), delta of charge one {kappa:.2f}")

# M9: the deltas, three half spins all lined up, so each curl counts whole
M_DELTA = 1232.0
d2_B = 3 * float(Q_UP) * M_P / (M_DELTA / 3)
d1_B = (2 * float(Q_UP) + float(Q_DOWN)) * M_P / (M_DELTA / 3)
print()
print(f"Deltas (three half spins lined up): candidate B {d2_B:.2f} (charge two) and {d1_B:.2f} (charge one);")
print(f"   print's one fixed weight {2 * kappa:.2f} and {kappa:.2f}; measured 4.52 +- 0.67 and 2.3 to 4.5.")
check("M9", abs(d2_B - 4.52) < 0.67,
      f"candidate B's delta of charge two is {d2_B:.2f}, {abs(d2_B - 4.52) / 0.67:.2f} error bars from 4.52; "
      f"print's {2 * kappa:.2f} is {abs(2 * kappa - 4.52) / 0.67:.2f}")

# M7: leptons
schwinger = 1 / (2 * math.pi * 137.035999)
check("M7", A_E < 0.0012 and A_MU < 0.0012 and abs(A_E / schwinger - 1) < 0.01 and abs(A_MU / schwinger - 1) < 0.01,
      f"electron 1 + {A_E:.8f}, muon 1 + {A_MU:.8f} magnetons; 1/(2 pi 137.036) = {schwinger:.8f}")

print()
print(f"{sum(held)} of {len(held)} held")
