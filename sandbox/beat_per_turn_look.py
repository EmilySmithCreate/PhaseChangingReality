"""A look (sandbox; not registered; ours, unaudited): runs with her assumption of 2 January 2027 that
the vibration of mass is the turning of a version's arrow, one beat for each turn of the hand.

Her words. 2 January 2027, on gravity: "matter and dark matter, mass, vibrates, which makes the box
diagonals vibrate and swing". Asked whether that vibration is the arrow's turning, one beat for each
turn, she answered the same day: "yes lets run some with this assumption." Standing since 24 December
2026: "vibration is the clock."

What is borrowed from print, and labeled so: the pace, one turn for each stretch of own time equal to
Planck's constant divided by the weight; the rule that arrows of versions not told apart are added;
that a moving clock runs slow and a raised clock runs fast (both measured; general knowledge, to
verify, first order in speed squared and in height).

Already in the record and not redone here: the formula for gravity's shift of a neutron's wave comes
out as this beat times the difference of two clocks 1 cm apart in height, 9.5 beats of 8.7 x 10^18;
the first measurement (Colella, Overhauser and Werner 1975) was 8.6, give or take 0.3, and later ones
0.93 to 0.99 of their formulas (`sandbox/wave_gravity_look.py`, 30 December 2026). Corrected 2 January
2027 on the fresh reader's audit: this paragraph had the 9.5 as the measured shift.

From the same audit (`docs/handoffs/AUDIT_2027-01-02.md`): V1 to V3 are print's arithmetic. V1's ratio
is the ratio of the weights by construction, V2 compares two forms of one formula, and no weight
enters V3's path. None of them can fail on her assumption, so nothing here tests it.

Checks written before the first run:
  V1  The beat of each rung of her ladder, and how far light goes in one beat. An electron's comes to
      2.4263 trillionths of a meter (print's Compton wavelength, from memory, to verify) and a proton's
      is shorter by the ratio of their weights, 1,836.15.
  V2  A beat that is carried along is a wave. With print's rule for a moving clock, the beat of a
      particle moving at speed v reads, along its line of flight, as a wave of length Planck's constant
      over weight times speed; for electrons of 54 eV that is 1.67 angstrom (measured in 1927 as 1.65,
      from memory, to verify).
  V3  Free fall from the beat. Between two fixed events, count the beats along every path, a raised
      clock running fast and a moving clock slow. The path with the most beats is free fall at g, and
      it is the same path for every weight. Paths near it differ in their count only at second order,
      which is where print's rule says the arrows add up.
  V4  The size of it: thrown up to come down one second later, against staying put, the extra beats
      of an electron and of a proton.

Run: python -B sandbox/beat_per_turn_look.py
"""
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")
held = []


def check(name, ok, text):
    held.append(bool(ok))
    print(f"{name}  {'held' if ok else 'DID NOT HOLD'}: {text}")


H = 4.135667696e-21          # Planck's constant, MeV s (exact in SI)
C = 299792458.0              # m/s (exact)
G_EARTH = 9.80665            # m/s^2, the standard value
ELECTRON = 0.51099895        # MeV, measured (Particle Data Group)
PROTON = 938.27208816        # MeV, measured (Particle Data Group)
PART = 0.4332                # MeV, her ladder's unit (set from the electron; the split is ours)
COIL = 16 * PART

# ---------------------------------------------------------------- V1: the beats
rows = [("one part", PART), ("electron", ELECTRON), ("a down's curl, 9 parts", 9 * PART),
        ("an up's curl, 4 parts", 4 * PART), ("one coil, 16 parts", COIL), ("proton", PROTON)]
print("beats a second, and how far light goes in one beat:")
length = {}
for name, w in rows:
    f = w / H
    lam = C / f
    length[name] = lam
    print(f"  {name:24s} {w:12.5f} MeV   {f:.4e} beats a second   {lam:.4e} m")
check("V1", abs(length["electron"] - 2.42631e-12) < 2e-17
      and abs(length["electron"] / length["proton"] - PROTON / ELECTRON) < 1e-9
      and abs(PROTON / ELECTRON - 1836.15) < 0.01,
      f"electron {length['electron']:.5e} m; proton {length['proton']:.5e} m; ratio "
      f"{length['electron'] / length['proton']:.2f}")

# ---------------------------------------------------------------- V2: a carried beat is a wave
K = 54e-6                                    # MeV
gamma = 1 + K / ELECTRON
v = C * math.sqrt(1 - 1 / gamma ** 2)
f0 = ELECTRON / H
# own time at place x and time t for a clock moving at v: gamma (t - v x / c^2). At one instant the
# hand's angle changes by one turn over this distance:
lam_beat = C ** 2 / (f0 * gamma * v)
pc = math.sqrt(K * K + 2 * K * ELECTRON)      # MeV
lam_print = H * C / pc
check("V2", abs(lam_beat / lam_print - 1) < 1e-12 and abs(lam_beat * 1e10 - 1.67) < 0.005,
      f"from the beat {lam_beat * 1e10:.4f} angstrom; from Planck's constant over weight times speed "
      f"{lam_print * 1e10:.4f}; speed {v:.4e} m/s")

# ---------------------------------------------------------------- V3: free fall from the beat
T_FALL = 1.0
N = 2000
dt = T_FALL / N
ts = [i * dt for i in range(N + 1)]


def extra_beats(z):
    """Beats beyond staying put at height 0, for each beat a second of the clock: the sum along the
    path of g z / c^2 - v^2 / (2 c^2)."""
    total = 0.0
    for i in range(N):
        zm = 0.5 * (z[i] + z[i + 1])
        vel = (z[i + 1] - z[i]) / dt
        total += (G_EARTH * zm / C ** 2 - vel * vel / (2 * C ** 2)) * dt
    return total


fall = [0.5 * G_EARTH * t * (T_FALL - t) for t in ts]
s_fall = extra_beats(fall)
closed = G_EARTH ** 2 * T_FALL ** 3 / (24 * C ** 2)

# the path with the most beats, found from a wrong start (staying put) by solving where the count
# stops changing: for each inner point, d(count)/d(z_i) = 0
a = [-1.0] * (N - 1)
b = [2.0] * (N - 1)
c_ = [-1.0] * (N - 1)
d = [G_EARTH * dt * dt] * (N - 1)
for i in range(1, N - 1):                     # Thomas algorithm
    m = a[i] / b[i - 1]
    b[i] -= m * c_[i - 1]
    d[i] -= m * d[i - 1]
best = [0.0] * (N + 1)
best[N - 1] = d[N - 2] / b[N - 2]
for i in range(N - 3, -1, -1):
    best[i + 1] = (d[i] - c_[i] * best[i + 2]) / b[i]
gap = max(abs(x - y) for x, y in zip(best, fall))
accel = [(best[i + 1] - 2 * best[i] + best[i - 1]) / dt ** 2 for i in range(1, N)]
acc_off = max(abs(x + G_EARTH) for x in accel)

worse = True
second_order = True
for k in (1, 2, 3, 7):
    drops = []
    for eps in (0.01, 0.02):
        path = [z + eps * math.sin(k * math.pi * t / T_FALL) for z, t in zip(fall, ts)]
        drop = s_fall - extra_beats(path)
        drops.append(drop)
        worse = worse and drop > 0
    second_order = second_order and abs(drops[1] / drops[0] - 4) < 0.01
check("V3", abs(s_fall / closed - 1) < 1e-5 and gap < 1e-9 and acc_off < 1e-6 and worse and second_order,
      f"the path of most beats is the fall to {gap:.1e} m, its acceleration -g to {acc_off:.1e}; every "
      f"bent path tried has fewer beats, by an amount that goes as the square of the bend; the weight "
      f"does not enter the path")

# ---------------------------------------------------------------- V4: the size of it
e_extra = closed * ELECTRON / H
p_extra = closed * PROTON / H
check("V4", 5000 < e_extra < 6000 and 0.9e7 < p_extra < 1.1e7,
      f"in one second an electron beats {ELECTRON / H:.3e} times and a proton {PROTON / H:.3e}; thrown up "
      f"to come down a second later, against staying put: {e_extra:,.0f} more beats for the electron, "
      f"{p_extra:,.0f} for the proton (a share of {closed:.3e})")

print(f"\n{sum(held)} of {len(held)} checks held")
