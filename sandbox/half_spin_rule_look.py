"""31 December 2026 (UTC): her rule for a half spin, and "can you explain 3 half spins?" (hers).

A LOOK, not a result (rule 16): her rule set against the measured table, beside the record's standing lines.

HER WORDS (31 December 2026, UTC): "Can you explain 3 half spins? I think for a half spin, you need a loop with
surplus twist: the 1/3 not canceling in 2/3,2/3,-1/3; for a electron, 3/3 surplus on one loop, are there
others that might operate like this or does it seem a consistent rule to add"

WHAT IT USES
  Standing in the record (HYPOTHESIS.md, Part 2, "Spin", hers, "precise"): "full spin on half a curl (the
  photon, spin 1); half spin on a full curl (matter, spin 1/2); spin needs twist present, not net twist, so
  the neutrino spins". And "charge is twist carried by spin; spins cancel while twists add" (WITHDRAWN.md,
  section 4, the line that ends there). And "a curl for each quark -> but not in an electron" (hers, 29
  December).
  Set aside in the record (WITHDRAWN.md, section 4): "spin angle = 1/2 x net twist, spin a function of
  charge -> killed by the neutron, the charged pion and the photon"; "'An uncharged coil takes no spin' ->
  spin needs twist present, not net twist".
  Measured, read today from the Particle Data Group's service (edition 2026): the proton's magnet
  2.79284734463 and the neutron's -1.91304276 nuclear magnetons [S016MM, S017MM]; the three-strange
  particle 1,672.45 MeV, mean life 8.21e-11 s [S024M, S024T]; delta(1232) 1,230 to 1,234 MeV [B033M], with
  separate mass lines for its members of charge +2, +1 and 0 and none for the one of charge -1.
  General knowledge, to verify: every charge, spin and makeup in the table of part 1.
  Print's assumption in part 3 (a theory's structure): each quark's magnet goes by its charge, and an up
  and a down weigh the same inside a proton.

CHECKS, written before the run
  S1  Her rule read as "half spin if and only if the loop's net twist is not zero" fails for the neutron,
      the neutrino and the charged pion, the three the record names. (Could fail: the table decides.)
  S2  "A half spin for each curl that holds twist, and spins may cancel in pairs" (her standing lines put
      together; the putting together is ours) allows the measured spin of every particle in the table
      whose count of such curls her picture gives, and a muon passes with one such curl and fails with
      two. (It is print's rule with her count of curls for print's count of quarks, so it can fail only
      where the two counts differ.)
  S3  Of three ways to leave a half spin in up, up, down, the measured magnets are nearest the one with
      the two alike lined up and the odd one against them, and "the two ups cancel, the down is left"
      gives the proton's magnet the wrong sign. (Could fail: the measured ratio decides.)
  S4  The state used for that third way is a half spin: raising it gives nothing. (Arithmetic.)
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt

MU_P = 2.79284734463
MU_N = -1.91304276

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def spins_from(n):
    """Total spins n half spins can make, as fractions."""
    top = F(n, 2)
    out = []
    s = top
    while s >= 0:
        out.append(s)
        s -= 1
    return sorted(out)


def show(s):
    return str(s.numerator) if s.denominator == 1 else f"{s.numerator}/{s.denominator}"


# name, makeup, net twist in thirds, measured spin, curls that hold twist in her picture (None: no reading)
TABLE = [
    ("electron", "three thirds on one curl", -3, F(1, 2), 1),
    ("neutrino", "twists both ways on one curl", 0, F(1, 2), 1),
    ("proton", "up, up, down", 3, F(1, 2), 3),
    ("neutron", "up, down, down", 0, F(1, 2), 3),
    ("lambda", "up, down, strange", 0, F(1, 2), 3),
    ("delta ++", "up, up, up", 6, F(3, 2), 3),
    ("delta +", "up, up, down", 3, F(3, 2), 3),
    ("delta 0", "up, down, down", 0, F(3, 2), 3),
    ("delta -", "down, down, down", -3, F(3, 2), 3),
    ("omega -", "strange, strange, strange", -3, F(3, 2), 3),
    ("pion -", "anti-up, down", -3, F(0), 2),
    ("pion 0", "a quark and its antiquark", 0, F(0), 2),
    ("kaon -", "anti-up, strange", -3, F(0), 2),
    ("rho -", "anti-up, down", -3, F(1), 2),
    ("photon", "half a curl (her own line)", 0, F(1), None),
    ("W -", "no reading in her picture", -3, F(1), None),
]


def part_1():
    print("1. HER RULE AS 'HALF SPIN IF AND ONLY IF THE LOOP'S NET TWIST IS NOT ZERO'")
    print(f"   {'':<10} {'makeup':<30} {'net twist':>9}  {'spin':>4}   rule says      measured")
    fails = []
    for name, makeup, net, spin, _ in TABLE:
        says = net != 0
        is_half = spin.denominator == 2
        ok = says == is_half
        if not ok:
            fails.append(name)
        print(f"   {name:<10} {makeup:<30} {net:>+6}/3  {show(spin):>4}   "
              f"{'half spin' if says else 'no half spin':<14} {'half' if is_half else 'whole':<6}"
              f"{'' if ok else '  <-- does not hold'}")
    print()
    print("   Does not hold for:", ", ".join(fails))
    check("S1", all(x in fails for x in ("neutron", "neutrino", "pion -")),
          "the neutron, the neutrino and the charged pion are among them")
    print("   Half spin with no surplus: the neutron, the neutrino, the lambda, the delta of no charge.")
    print("   Surplus with no half spin: the charged pion, the kaon, the rho, the W.")
    print("   Note: up, up, down adds to 2/3 + 2/3 - 1/3 = 3/3, the same size of surplus as an electron's")
    print("   (the other direction), not 1/3.")
    return fails


def part_2():
    print()
    print("2. 'A HALF SPIN FOR EACH CURL THAT HOLDS TWIST; SPINS MAY CANCEL IN PAIRS'")
    print("   (her standing lines put together, the putting together ours: 'half spin on a full curl',")
    print("   'spin needs twist present, not net twist', 'spins cancel while twists add', 'a curl for each")
    print("   quark -> but not in an electron')")
    print(f"   {'':<10} {'makeup':<30} {'curls':>5}  can make        measured")
    ok_all = True
    for name, makeup, net, spin, curls in TABLE:
        if curls is None:
            print(f"   {name:<10} {makeup:<30} {'-':>5}  (outside this rule)   {show(spin)}")
            continue
        can = spins_from(curls)
        ok = spin in can
        ok_all = ok_all and ok
        print(f"   {name:<10} {makeup:<30} {curls:>5}  {' or '.join(show(s) for s in can):<14}  {show(spin):<4}"
              f"{'' if ok else '  <-- does not hold'}")
    muon = {n: F(1, 2) in spins_from(n) for n in (1, 2, 3)}
    print()
    for n in (1, 2, 3):
        print(f"   muon (measured spin 1/2) with {n} such curl{'s' if n > 1 else ''}: can make "
              f"{' or '.join(show(s) for s in spins_from(n))}  ->  {'passes' if muon[n] else 'does not hold'}")
    check("S2", ok_all and muon[1] and not muon[2],
          "every particle of the table passes; a muon passes with one such curl or three, not with two")
    print("   So three half spins: three quarks, a curl each, half a spin on each. Lined up they make")
    print("   3/2 (the four deltas, the three-strange particle). Two one way and one the other make 1/2")
    print("   (the proton, the neutron). An electron has one curl, so one half spin and no other choice.")
    print("   Any particle of half spin needs an odd number of such curls: her muon as a six-cornered")
    print("   ring of two curls, or as an electron's curl beside a neutrino's, would make 0 or 1.")
    print("   Bare coil is left out by her own line: spin needs twist present.")


def part_3():
    print()
    print("3. WHICH QUARK'S SPIN IS LEFT OVER IN UP, UP, DOWN? THE MEASURED MAGNETS")
    qu, qd = F(2, 3), F(-1, 3)
    # the third way: two alike in a state of spin one, the odd one against them, total a half
    amp = {("u", "u", "d"): sqrt(2 / 3), ("u", "d", "u"): -sqrt(1 / 6), ("d", "u", "u"): -sqrt(1 / 6)}
    # here u/d in the keys are spin up/down of quark 1, 2 (alike) and 3 (odd)
    raised = 0.0
    for (a, b, c), v in amp.items():
        raised += v * [a, b, c].count("d")  # each lowered spin raises to the one all-up state
    share = [F(0), F(0), F(0)]
    weights = {("u", "u", "d"): F(2, 3), ("u", "d", "u"): F(1, 6), ("d", "u", "u"): F(1, 6)}
    for k, w in weights.items():
        for i in range(3):
            share[i] += w * (1 if k[i] == "u" else -1)
    check("S4", abs(raised) < 1e-12 and sum(share) == 1,
          "raising the state gives nothing, and its three shares add to one half spin")
    print(f"   In that state the shares of the half spin are {share[0]}, {share[1]} for the two alike and"
          f" {share[2]} for the odd one.")
    ways = {
        "A  the two alike cancel, the odd one is left": lambda alike, odd: odd,
        "B  one alike and the odd one cancel, the other alike is left": lambda alike, odd: alike,
        "C  the two alike lined up, the odd one against them": lambda alike, odd: share[0] * alike
        + share[1] * alike + share[2] * odd,
    }
    measured = MU_P / MU_N
    print(f"   measured: proton {MU_P:+.4f}, neutron {MU_N:+.4f} nuclear magnetons; ratio {measured:.4f}")
    res = {}
    for name, f in ways.items():
        p = f(qu, qd)  # proton: alike are ups, odd is the down
        n = f(qd, qu)  # neutron: alike are downs, odd is the up
        ratio = float(p / n)
        signs = (p > 0) and (n < 0)
        res[name[0]] = (ratio, signs)
        print(f"   {name:<62} proton {str(p):>5}, neutron {str(n):>5}: ratio {ratio:+.3f}"
              f"  signs {'as measured' if signs else 'BOTH WRONG'}")
    nearest = min(res, key=lambda k: abs(res[k][0] - measured))
    check("S3", nearest == "C" and not res["A"][1],
          f"nearest is C, off by {100 * abs(res['C'][0] - measured) / abs(measured):.1f} in 100; A has both signs wrong")
    print("   So the count of three half spins stands, and the one left over is not simply the down's:")
    print("   the proton's magnet points with its spin, as a positive charge's does. In C the shares are")
    print("   2/3, 2/3 and -1/3, the same three numbers as the proton's charges. That match is the")
    print("   proton's alone: in the neutron the shares are again 2/3, 2/3, -1/3 (the two downs and the")
    print("   up) and the charges are -1/3, -1/3, +2/3. A share of spin is not a twist.")


def part_4():
    print()
    print("4. IS THE THREE-DOWN PARTICLE OBSERVED?")
    print("   Yes, as the member of charge -1 of the delta family at 1,232 MeV: four members, charges")
    print("   +2, +1, 0, -1, all of spin 3/2. It lasts about 5.6e-24 s, so it is seen as a rise in how")
    print("   often a pion and a neutron collide at that energy, never as a track (general knowledge, to")
    print("   verify). The table read today has separate mass lines for the members of charge +2, +1")
    print("   and 0 and none for -1: it is the least well weighed of the four.")
    print("   Its cousin of three strange quarks, each -1/3 like a down and heavier, is seen directly:")
    print("   1,672.45 MeV, spin 3/2, lasting 8.21e-11 s, long enough to leave a track.")


def main():
    part_1()
    part_2()
    part_3()
    part_4()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
