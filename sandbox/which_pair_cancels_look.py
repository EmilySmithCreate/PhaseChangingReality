"""31 December 2026 (UTC): "4/3 cancel, 1/3 remains for spin" (hers). Which pair cancels?

A LOOK, not a result (rule 16): her lines set against the measured table of three-quark particles.

HER WORDS (31 December 2026, UTC; the third line as she corrected it in her next message, where she changed
its last word from "charge" to "spin"):
  "So electron 1/2: 4/3 per loop, 1/3 left after canceling.
   The 1/3 are far apart enough they can each catch a spin, 3/2 total.
   Protons 1/2: net 1/3, after canceling. 2/3, 2/3, -1/3 : 4/3 cancel, 1/3 remains for spin
   Heavy means no cancel 3/2 spin"

READ AS (ours, hers to correct): in a proton the two ups' twists add to four thirds, one full curl's worth;
those two cancel as spin; the down's third is left and carries the half spin. In the heavy up, up, down
nothing cancels, so three half spins. Three like thirds, far apart, each keep a spin.

WHAT IT USES
  Standing in the record: her ladder (a full curl is four thirds; a twist cancels thirds of its curl; an
  electron has three thirds on one curl, one third left); "charge is twist carried by spin; spins cancel
  while twists add"; "a curl for each quark -> but not in an electron" (hers, 29 December).
  Measured, read today from the Particle Data Group's service (edition 2026), weights in MeV and magnets in
  nuclear magnetons: proton 938.27208943, +2.7928473446 [S016M, S016MM]; neutron 939.5654219, -1.9130428
  [S017M, S017MM]; lambda 1115.683, -0.613 [S018M, S018MM]; sigma+ 1189.37, +2.458 [S019M, S019MM]; sigma0
  1192.642 [S021M]; sigma- 1197.449, -1.160 [S020M, S020MM]; xi0 1314.86, -1.250 [S023M, S023MM]; xi-
  1321.71, -0.6507 [S022M, S022MM]; omega- 1672.45, -2.02 [S024M, S024MM]; delta(1232) 1230 to 1234,
  charges mixed [B033M]; sigma(1385) +, 0, -: 1382.83, 1383.8, 1387.2 [B043]; xi(1530) 0, -: 1531.80,
  1535.0 [B049].
  General knowledge, to verify: the makeup and the spin of every particle in the two lists below; that the
  lambda is the up, down, strange in which the up and the down cancel.
  Print's assumption in part 3 (a theory's structure): a particle's magnet is the sum of its quarks' own
  magnets, each pointing with or against that quark's spin, the same in whichever particle the quark sits.

CHECKS, written before the run (we expected each from memory; the table read today decides)
  T1  "A pair cancels when its twists add to a full curl" gives a half spin to the proton and none to the
      neutron. (Could fail.)
  T2  In every makeup that comes both ways, the one of spin 3/2 is the heavier. (Could fail.)
  T3  Three like thirds are measured at spin 1/2 when the three are not all of one kind, and only at 3/2
      when they are. (Could fail.)
  T4  The three ways to cancel a pair among three half spins are only two different states; and "two of
      the same kind never cancel each other" leaves one way to a half spin for two alike and one odd, two
      for three different, none for three alike: 8 light and 10 heavy for three kinds, the measured
      counts. (The first half is arithmetic; the counts could fail.)
  T5  Under "the two alike cancel, the odd one's spin is left", two particles with the same odd one have
      the same magnet. In at least two of the three such pairs the measured magnets have opposite signs.
      (Could fail.)
  T6  Under "the two alike lined up, the odd one against them", three numbers fit to the proton, the
      neutron and the lambda give the other five measured magnets with every sign right and each within
      0.25; and the fitted up-to-down ratio is within 10 in 100 of -2, the ratio of their twists. (Print's
      known result redone; could fail through our error or a misread table.)
"""
from collections import Counter
from itertools import combinations

import numpy as np

TWIST = {"u": 2, "d": -1, "s": -1}  # thirds
WORD = {"u": "up", "d": "down", "s": "strange"}

# name, makeup, weight in MeV, magnet in nuclear magnetons (None: not measured)
LIGHT = [
    ("proton", "uud", 938.27208943, 2.7928473446),
    ("neutron", "udd", 939.5654219, -1.9130428),
    ("lambda", "uds", 1115.683, -0.613),
    ("sigma +", "uus", 1189.37, 2.458),
    ("sigma 0", "uds", 1192.642, None),
    ("sigma -", "dds", 1197.449, -1.160),
    ("xi 0", "uss", 1314.86, -1.250),
    ("xi -", "dss", 1321.71, -0.6507),
]
HEAVY = [
    ("delta ++", "uuu", 1232.0, None),
    ("delta +", "uud", 1232.0, None),
    ("delta 0", "udd", 1232.0, None),
    ("delta -", "ddd", 1232.0, None),
    ("sigma* +", "uus", 1382.83, None),
    ("sigma* 0", "uds", 1383.8, None),
    ("sigma* -", "dds", 1387.2, None),
    ("xi* 0", "uss", 1531.80, None),
    ("xi* -", "dss", 1535.0, None),
    ("omega -", "sss", 1672.45, -2.02),
]
MAKEUPS = ["uuu", "uud", "udd", "ddd", "uus", "uds", "dds", "uss", "dss", "sss"]

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def words(makeup):
    return ", ".join(WORD[q] for q in makeup)


def thirds(makeup):
    return ", ".join(f"{TWIST[q]:+d}/3" for q in makeup)


def alike_pairs(makeup):
    return [(i, j) for i, j in combinations(range(3), 2) if makeup[i] == makeup[j]]


# ---- the three rules for "which pair may cancel", each giving the number of ways to a half spin
def ways_full_curl(makeup):
    """A pair cancels when its twists add to a full curl, four thirds, either direction."""
    return 1 if any(abs(TWIST[makeup[i]] + TWIST[makeup[j]]) == 4 for i, j in combinations(range(3), 2)) else 0


def ways_alike_cancel(makeup, far_apart_rule):
    """The two alike cancel, whatever they add to. With her second line, three alike keep their spins."""
    n = len(alike_pairs(makeup))
    if n == 3:
        return 0 if far_apart_rule else 1
    return 1 if n == 1 else 0


def swap(i, j):
    """Three half spins adding to +1/2 along one line: the state is a list of three numbers, one for each
    place the single lowered spin can sit. Swapping two quarks swaps two of the three numbers."""
    m = np.eye(3)
    m[[i, j]] = m[[j, i]]
    return m


def ways_alike_never(makeup):
    """Two of the same kind never cancel each other: the state does not change when the two are swapped.
    Counted exactly: half-spin states (the three numbers add to zero) that every swap of two alike leaves
    unchanged."""
    rows = [np.ones((1, 3))]
    for i, j in alike_pairs(makeup):
        rows.append(swap(i, j) - np.eye(3))
    return 3 - int(np.linalg.matrix_rank(np.vstack(rows)))


def part_1():
    print("1. HER ARITHMETIC, AND 'A PAIR CANCELS WHEN ITS TWISTS ADD TO A FULL CURL'")
    print("   Electron: a curl is 4 thirds, its twist cancels 3, so 4 - 3 = 1 third is left (her ladder).")
    print("   Proton:   2/3 + 2/3 = 4/3, one full curl's worth; the down's 1/3 is the one not in that pair.")
    print("   Both sums are right. Her corrected last word, 'spin', agrees with her standing line 'spins")
    print("   cancel while twists add': for charge the three still add, 2/3 + 2/3 - 1/3 = 3/3.")
    print()
    print("   Is 'one third left' the mark of a half spin? Thirds of curl left on one curl in her ladder:")
    print("   neutrino 0, electron 1, up 2, down 3, and each is a half spin (the neutrino by her own line,")
    print("   'so the neutrino spins'). So the half spin does not go by how much is left.")
    print()
    print("   The rule tried on every light three-quark particle (all measured at spin 1/2):")
    print(f"   {'':<9} {'makeup':<22} {'twists':<18} a pair adding to 4/3?   rule gives   measured")
    got = {}
    for name, mk, _, _ in LIGHT:
        w = ways_full_curl(mk)
        got[name] = w
        print(f"   {name:<9} {words(mk):<22} {thirds(mk):<18} {'yes' if w else 'no':<23} "
              f"{'1/2' if w else '3/2 only':<12} 1/2{'' if w else '   <-- does not hold'}")
    n_ok = sum(got.values())
    print(f"   It gives the half spin of {n_ok} of {len(LIGHT)}. Three ups also hold a pair adding to 4/3, so"
          " it would")
    print(f"   make a light three-up particle of half spin (ways: {ways_full_curl('uuu')}); none is measured"
          " below 1,232 MeV.")
    check("T1", got["proton"] == 1 and got["neutron"] == 0,
          "it holds for the proton and not for the neutron")
    return got


def part_2():
    print()
    print("2. 'HEAVY MEANS NO CANCEL, 3/2 SPIN', AND THE THREE LIKE THIRDS")
    light = {}
    for name, mk, w, _ in LIGHT:
        light.setdefault(mk, []).append((name, w))
    heavy = {mk: (name, w) for name, mk, w, _ in HEAVY}
    print(f"   {'makeup':<26} {'twists':<18} {'spin 1/2 (MeV)':<36} spin 3/2 (MeV)")
    both_ok = True
    n_both = 0
    for mk in MAKEUPS:
        ls = light.get(mk, [])
        hn, hw = heavy[mk]
        ltxt = "; ".join(f"{n} {w:,.1f}" for n, w in ls) if ls else "none measured"
        print(f"   {words(mk):<26} {thirds(mk):<18} {ltxt:<36} {hn} {hw:,.1f}")
        if ls:
            n_both += 1
            both_ok = both_ok and all(w < hw for _, w in ls)
    check("T2", both_ok and n_both == 7,
          f"{n_both} makeups come both ways, and in each the one of spin 3/2 is the heavier")
    like = [mk for mk in MAKEUPS if len(set(TWIST[q] for q in mk)) == 1 and TWIST[mk[0]] == -1]
    half_like = [mk for mk in like if mk in light]
    one_kind = [mk for mk in MAKEUPS if len(set(mk)) == 1]
    print()
    print("   Three like thirds (-1/3 each): " + "; ".join(words(mk) for mk in like) + ".")
    print("   Of these, measured at spin 1/2 as well as 3/2: " + "; ".join(words(mk) for mk in half_like) + ".")
    print("   Measured at 3/2 only: " + "; ".join(words(mk) for mk in like if mk not in light) + ".")
    check("T3", set(half_like) == {"dds", "dss"} and all(mk not in light for mk in one_kind),
          "three like thirds cancel down to a half spin when not all of one kind; three of one kind never")
    print("   So three like thirds do not each keep a spin because they are thirds, or far apart: the")
    print("   same three thirds are found at a half spin when one of the three is a different kind.")
    print("   What is found only at 3/2 is three of the SAME KIND (three ups, three downs, three stranges).")


def part_3():
    print()
    print("3. WHICH PAIR CANCELS? THE COUNTS, THEN THE MAGNETS")
    s12 = np.array([0, 1, -1.0])  # lowered spin at place 2 minus at place 1: places 1 and 2 cancel
    s13 = np.array([1, 0, -1.0])
    s23 = np.array([1, -1, 0.0])
    rank = int(np.linalg.matrix_rank(np.vstack([s12, s13, s23])))
    print(f"   Three half spins can cancel a pair in three ways (1 with 2, 1 with 3, 2 with 3). These are"
          f" {rank}")
    print("   different states, not 3: the third is the difference of the other two (exact).")
    print()
    print(f"   {'makeup':<26} measured   pair adds to 4/3   two alike cancel   two alike cancel,    two"
          " alike")
    print(f"   {'':<26} at 1/2                         (alone)            3 alike keep spins   never"
          " cancel")
    n_light = Counter(mk for _, mk, _, _ in LIGHT)
    tot = Counter()
    rules = {
        "full": ways_full_curl,
        "alike": lambda mk: ways_alike_cancel(mk, False),
        "alike_far": lambda mk: ways_alike_cancel(mk, True),
        "never": ways_alike_never,
    }
    match = Counter()
    for mk in MAKEUPS:
        row = {k: f(mk) for k, f in rules.items()}
        for k, v in row.items():
            tot[k] += v
            match[k] += int(v == n_light[mk])
        print(f"   {words(mk):<26} {n_light[mk]:<10} {row['full']:<18} {row['alike']:<18} "
              f"{row['alike_far']:<20} {row['never']}")
    print(f"   {'total at spin 1/2':<26} {sum(n_light.values()):<10} {tot['full']:<18} {tot['alike']:<18} "
          f"{tot['alike_far']:<20} {tot['never']}")
    print(f"   {'makeups matched, of 10':<26} {'':<10} {match['full']:<18} {match['alike']:<18} "
          f"{match['alike_far']:<20} {match['never']}")
    check("T4", rank == 2 and match["never"] == 10 and tot["never"] == 8 and len(HEAVY) == 10,
          "two states; 'two alike never cancel' matches all 10 makeups: 8 light, and the 10 heavy are one each")

    print()
    print("   The magnets. (a) If the two alike cancel and the odd one's spin is left, the particle's")
    print("   magnet is the odd one's own, so two particles with the same odd one have the same magnet:")
    mag = {name: (mk, m) for name, mk, _, m in LIGHT if m is not None}
    by_odd = {}
    for name, (mk, m) in mag.items():
        c = Counter(mk)
        if sorted(c.values()) == [1, 2]:
            odd = [q for q, n in c.items() if n == 1][0]
            by_odd.setdefault(odd, []).append((name, m))
    opposite = 0
    for odd, lst in sorted(by_odd.items()):
        (n1, m1), (n2, m2) = lst
        opp = m1 * m2 < 0
        opposite += int(opp)
        print(f"     odd one {WORD[odd]:<8} {n1:<8} {m1:+.4f}   {n2:<8} {m2:+.4f}"
              f"   {'OPPOSITE SIGNS' if opp else 'same sign, sizes ' + f'{abs(m1):.2f} and {abs(m2):.2f}'}")
    check("T5", len(by_odd) == 3 and opposite >= 2,
          f"{opposite} of 3 pairs have opposite signs: the odd one's spin is not what is left")

    print()
    print("   (b) If the two alike are lined up and the odd one is against them, the shares of the half")
    print("   spin are 2/3, 2/3 and -1/3 (the look of the last reply), so magnet = (4 x alike - odd) / 3.")
    mp, mn, ml = mag["proton"][1], mag["neutron"][1], mag["lambda"][1]
    mu = {"u": (4 * mp + mn) / 5, "d": (4 * mn + mp) / 5, "s": ml}
    print(f"   Fit to the proton, the neutron and the lambda: up {mu['u']:+.4f}, down {mu['d']:+.4f}, "
          f"strange {mu['s']:+.4f}.")
    ratio = mu["u"] / mu["d"]
    print(f"   Up over down: {ratio:+.3f}; their twists are 2/3 and -1/3, ratio -2.")
    worst = 0.0
    signs = True
    print(f"     {'':<9} {'makeup':<26} {'rule':>8} {'measured':>9} {'off by':>7}")
    for name, mk, _, m in LIGHT + HEAVY:
        if m is None or name in ("proton", "neutron", "lambda"):
            continue
        c = Counter(mk)
        if len(c) == 1:
            pred = 3 * mu[mk[0]]
        else:
            a = [q for q, n in c.items() if n == 2][0]
            b = [q for q, n in c.items() if n == 1][0]
            pred = (4 * mu[a] - mu[b]) / 3
        worst = max(worst, abs(pred - m))
        signs = signs and (pred * m > 0)
        print(f"     {name:<9} {words(mk):<26} {pred:>+8.3f} {m:>+9.3f} {abs(pred - m):>7.3f}")
    check("T6", signs and worst < 0.25 and abs(ratio + 2) / 2 < 0.10,
          f"five magnets from three numbers, every sign right, worst off by {worst:.3f}; up over down"
          f" {100 * abs(ratio + 2) / 2:.0f} in 100 from -2")
    print("   So the pair that cancels in a proton is one up with the down, and an up's spin is what is")
    print("   left. The two ups never cancel each other: that one rule gives the half spin of all eight")
    print("   light ones, leaves three of one kind only at 3/2, and gets the sign of every magnet.")


def main():
    part_1()
    part_2()
    part_3()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
