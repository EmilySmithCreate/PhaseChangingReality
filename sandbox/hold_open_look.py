"""What holds a proton open, and what keeps it from pinching: a sandbox look (30 December 2026, UTC; ours;
nothing registered).

WHY. Her words of 30 December (notebook), in answer to "which motion holds a proton open": "The coils and
twists keep proton open, they repel, and a plank space can maybe hold just one coil per box, plus turn acks a
different paces so that keeps proton from letting the pinches happen." (as typed; read as "Planck" and as
"turns act at different paces").

WHAT THIS DOES. Arithmetic on measured and published numbers and on the record's own fitted counts. No ring
of hers is read. The rings at 7 to 14 coils are not touched.

  A  The electric push between two twists against the published pull.
  B  One coil to a box: how big a proton that makes if a box is one Planck length across, and how big a box
     the measured size needs.
  C  The published kind of box, measured with Planck's constant and not Planck's length: the wavelength of
     light of one coil's weight, and the least motion of a thing held inside a proton's radius.
  D  How many of its own ticks (weight over Planck's constant) a ring lives before it pinches: a muon, a
     neutron, and the measured bound for a proton.

NUMBERS AND WHERE THEY ARE FROM. Read from the Particle Data Group's public service (2026 edition): the muon's
mean life 2.1969811e-6 s, the neutron's 878.3 s, the proton's "more than 9e29 years" (90 percent, any way of
decaying), the proton's radius 0.8407 fm, the three weights. The record's own: a coil 6.9315 MeV (the
programme page); a proton's coils fitted at 134 (coils paying nothing) or 116 (the story version); the ball's
edge 1.08 fm (confirmed by her, 29 December); the tape 5.2 to 7.2 fm (the third look of 29 December, "if that
held at a proton's size; not read, no claim"); the published pull 0.8 to 1.0 GeV for each fm (her sources of
29 December, read in excerpts). From memory, to verify: the Planck length 1.616255e-35 m.

CHECKS WRITTEN BEFORE THE FIRST RUN (each already done by hand, so these check the arithmetic and are not
predictions):
  R1  The electric push between two up twists (two thirds each) 0.84 to 1.08 fm apart is under 1 MeV for
      each fm, short of the published pull by 800 to 2,000 times.
  R2  One coil to a box one Planck length across: 134 coils fill a ball about 3 Planck lengths in radius, or
      a ring of 134 boxes; either is short of 0.8407 fm by more than 10^17.
  R3  The box the measured size needs for one coil each is 0.3 to 0.4 fm across as a ball and 0.03 to 0.07
      fm along the tape; both are over 10^18 Planck lengths.
  R4  Light of one coil's weight has a wavelength of 170 to 190 fm, over 200 times the proton's radius.
  R5  Ticks before a pinch: a muon 10^16 to 10^17, a neutron about 10^26, a proton more than 10^60.

Usage: python sandbox/hold_open_look.py
"""
from __future__ import annotations

import math

HBARC = 197.3269804          # MeV fm
ALPHA = 1.0 / 137.035999084
H_MEV_S = 4.135667696e-21    # Planck's constant, MeV s
M_P, M_N, M_MU = 938.27208943, 939.5654219, 105.6583755     # MeV
R_P = 0.8407                 # fm, measured charge radius
BALL_EDGE = 1.08             # fm
COIL = 6.9315                # MeV
COILS = (134, 116)
TAPE = (5.2, 7.2)            # fm
PULL = (800.0, 1000.0)       # MeV for each fm
PLANCK_FM = 1.616255e-35 / 1e-15   # Planck length in fm (from memory, to verify)
YEAR = 3.15576e7             # seconds in a year of 365.25 days

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, held: bool, detail: str) -> None:
    RESULTS.append((name, held, detail))
    print(f"  [{name}] {'HELD' if held else 'FAILED as written'}: {detail}")


def part_a() -> None:
    print("A. The electric push between two twists, against the pull")
    ratios = []
    for r in (R_P, BALL_EDGE):
        push = (2.0 / 3.0) ** 2 * ALPHA * HBARC / r ** 2
        lo, hi = PULL[0] / push, PULL[1] / push
        ratios += [lo, hi]
        print(f"   two up twists {r:.4f} fm apart push with {push:.3f} MeV for each fm; the pull is {lo:,.0f} to {hi:,.0f} times that")
    worst_push = (2.0 / 3.0) ** 2 * ALPHA * HBARC / R_P ** 2
    check("R1", worst_push < 1.0 and min(ratios) > 800 and max(ratios) < 2000,
          f"push at most {worst_push:.3f} MeV/fm; short by {min(ratios):,.0f} to {max(ratios):,.0f} times")
    need = math.sqrt(PULL[0] * R_P ** 2 / (ALPHA * HBARC)), math.sqrt(PULL[1] * BALL_EDGE ** 2 / (ALPHA * HBARC))
    print(f"   For electricity alone to match the pull, each twist would need a charge of {need[0]:.0f} to {need[1]:.0f}, not two thirds.")
    print()


def part_b() -> None:
    print("B. One coil to a box")
    shorts = []
    for n in COILS:
        ball = (3.0 * n / (4.0 * math.pi)) ** (1.0 / 3.0)
        ring = n / (2.0 * math.pi)
        s_ball, s_ring = R_P / (ball * PLANCK_FM), R_P / (ring * PLANCK_FM)
        shorts += [s_ball, s_ring]
        print(f"   {n} coils, a box one Planck length across: a ball {ball:.2f} Planck lengths in radius (short {s_ball:.1e} times),")
        print(f"       or a ring of {n} boxes, radius {ring:.1f} Planck lengths (short {s_ring:.1e} times)")
    check("R2", min(shorts) > 1e17, f"short of the measured radius by at least {min(shorts):.1e} times")

    volume = 4.0 / 3.0 * math.pi * BALL_EDGE ** 3
    balls = [(volume / n) ** (1.0 / 3.0) for n in COILS]
    tapes = [t / n for t in TAPE for n in COILS]
    print(f"   The box the measured size needs: {min(balls):.3f} to {max(balls):.3f} fm across as a ball of edge {BALL_EDGE} fm,")
    print(f"       {min(tapes):.4f} to {max(tapes):.4f} fm along a tape of {TAPE[0]} to {TAPE[1]} fm;")
    print(f"       in Planck lengths {min(tapes) / PLANCK_FM:.1e} to {max(balls) / PLANCK_FM:.1e}")
    check("R3", 0.3 < min(balls) and max(balls) < 0.4 and 0.03 < min(tapes) and max(tapes) < 0.07
          and min(tapes) / PLANCK_FM > 1e18,
          f"ball {min(balls):.3f}-{max(balls):.3f} fm, tape {min(tapes):.4f}-{max(tapes):.4f} fm")
    print()


def part_c() -> None:
    print("C. The published kind of box: measured with Planck's constant")
    wavelength = 2.0 * math.pi * HBARC / COIL
    print(f"   Light of one coil's weight ({COIL} MeV) is {wavelength:.1f} fm long, {wavelength / R_P:.0f} times the proton's radius")
    check("R4", 170 < wavelength < 190 and wavelength / R_P > 200, f"{wavelength:.1f} fm, {wavelength / R_P:.0f} times")
    for n in COILS:
        together = 2.0 * math.pi * HBARC / (n * COIL)
        print(f"   {n} coils taken as one wave ({n * COIL:.0f} MeV): {together:.3f} fm long")
    held = HBARC / R_P
    print(f"   A thing held inside {R_P} fm moves with about hbar c over that, {held:.1f} MeV: {M_P / held:.3f} of these make the")
    print(f"       proton's weight (the record's \"4.0\"; flagged there as one of five shares, not a result)")
    print()


def part_d() -> None:
    print("D. Ticks of its own before a pinch")
    muon = M_MU / H_MEV_S * 2.1969811e-6
    neutron = M_N / H_MEV_S * 878.3
    proton = M_P / H_MEV_S * 9.0e29 * YEAR
    print(f"   muon     {muon:.3e} ticks (mean life 2.1969811e-6 s)")
    print(f"   neutron  {neutron:.3e} ticks (mean life 878.3 s)")
    print(f"   proton   more than {proton:.2e} ticks (mean life over 9e29 years)")
    print(f"   proton over neutron: more than {proton / neutron:.1e}")
    check("R5", 1e16 < muon < 1e17 and 1e26 < neutron < 3e26 and proton > 1e60,
          f"{muon:.2e}, {neutron:.2e}, more than {proton:.1e}")
    print(f"   The neutron is {M_N - M_P:.4f} MeV heavier than the proton and an electron weighs 0.5110: it has room to")
    print(f"       pinch into a proton and an electron. Nothing lighter than a proton is measured to carry its count.")
    print()


def main() -> None:
    print("What holds a proton open, and what keeps it from pinching: a look (30 December 2026, UTC; ours)")
    print()
    part_a()
    part_b()
    part_c()
    part_d()
    held = sum(1 for _, ok, _ in RESULTS if ok)
    print(f"Checks written first: {held} of {len(RESULTS)} held. They check arithmetic; none is a prediction.")


if __name__ == "__main__":
    main()
