"""31 December 2026 (UTC): what catches a half spin, a curl or a third of twist? (hers)

A LOOK, not a result (rule 16): two ways of counting set against the measured table.

HER WORDS (31 December 2026, UTC, typing fixed; as typed in the notebook): "yes if it hasn't been
mentioned, because it helps explain a bit more about twist and spin and what about spin of 3/2 is a
question people will have if we don't address it. because an electron has 3 -1/3 and 1/2 spin in this
model, is that right? they are all on the same loop so they can only catch a 1/2 spin across all the 3
twists". The "yes" is to: does "The 1/3 are far apart enough they can each catch a spin" return as an
open leaning.

HOW IT IS READ (ours, hers to correct). Her "loop" here is one curl: on the same day she wrote of the
electron "4/3 per loop", and four thirds is her full curl. In the record's words a loop is the whole
particle, and a proton is one loop of three curls. So: thirds that share a curl catch one half spin
between them; thirds on curls of their own, "far apart", catch a half spin each.

WHAT IT USES
  The table of `half_spin_rule_look.py` (sixteen particles, their measured spins, the count of curls that
  hold twist in her picture). General knowledge, to verify: every charge, spin and makeup in it.
  Her ladder for the thirds on each curl: an up two, a down one, an electron three, a neutrino four (two
  each way). A strange quark is not in her picture: one third, as print's charge of a third, is ours.
  Standing (HYPOTHESIS.md, "Her decision of 31 December 2026"): in the lightest particles of three quarks
  two of the same kind never cancel each other's spin.
  Measured, read 31 December 2026 from the Particle Data Group's service (edition 2026): the electron's
  magnet is 1 + 0.00115965218062 of one spinning charge's [S003MM]; the proton's 2.79284734463 of the
  same for its weight [S016MM]; the particle of down, down, strange at spin 1/2, 1,197.449 MeV [S020M],
  and at spin 3/2, 1,387.18 MeV [B043].

CHECKS, written before the run
  Q1  Counting a half spin for each curl that holds twist allows the measured spin of all fourteen
      particles that have a count. (Run before as S2 of `half_spin_rule_look.py`; it is print's rule with
      her count of curls for print's count of quarks, so it can fail only where the two counts differ.)
  Q2  Counting a half spin for each third of twist fails for the neutron and for the neutrino. (Could
      fail: the table decides.)
  Q3  The electron and the three-down particle hold the same number of thirds and the same charge and
      differ in curls, one and three. By curls the electron can only make 1/2 and three downs can make
      3/2; by thirds the two cannot be told apart. (Arithmetic.)
  Q4  "Each catches a spin" allows both 1/2 and 3/2 for three curls, and down, down, strange is measured
      at both. So what keeps three downs from 1/2 is not the catching; it is the standing rule on two of
      the same kind. (Arithmetic and two measured masses.)
  Q5  The electron's magnet is within two parts in a thousand of one spinning charge's, and the proton's
      is not within a factor of two of it. (Measured; a fact beside her line, not a test of it: her
      picture has no rule for a magnet.)
"""
from fractions import Fraction as F

from half_spin_rule_look import TABLE, show, spins_from

# thirds of twist on each curl that holds twist, by her ladder (strange: ours, see the docstring)
THIRDS = {
    "electron": [3],
    "neutrino": [4],
    "proton": [2, 2, 1],
    "neutron": [2, 1, 1],
    "lambda": [2, 1, 1],
    "delta ++": [2, 2, 2],
    "delta +": [2, 2, 1],
    "delta 0": [2, 1, 1],
    "delta -": [1, 1, 1],
    "omega -": [1, 1, 1],
    "pion -": [2, 1],
    "pion 0": [2, 2],
    "kaon -": [2, 1],
    "rho -": [2, 1],
}
ELECTRON_MAGNET = 1 + 0.00115965218062
PROTON_MAGNET = 2.79284734463
SIGMA_MINUS_HALF = 1197.449
SIGMA_MINUS_THREE_HALVES = 1387.18

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def can(n):
    return " or ".join(show(s) for s in spins_from(n))


def part_1():
    print("1. A HALF SPIN FOR EACH CURL, OR FOR EACH THIRD OF TWIST?")
    print(f"   {'':<10} {'makeup':<30} {'spin':>4}   {'curls':>5} {'can make':<11}   {'thirds':>6} {'can make':<22}")
    fails_curl, fails_third = [], []
    for name, makeup, _net, spin, curls in TABLE:
        if curls is None:
            print(f"   {name:<10} {makeup:<30} {show(spin):>4}   (no count of curls in her picture)")
            continue
        thirds = THIRDS[name]
        assert len(thirds) == curls, name
        by_curl = spins_from(curls)
        by_third = spins_from(sum(thirds))
        ok_c, ok_t = spin in by_curl, spin in by_third
        if not ok_c:
            fails_curl.append(name)
        if not ok_t:
            fails_third.append(name)
        print(f"   {name:<10} {makeup:<30} {show(spin):>4}   {curls:>5} {can(curls):<11}{'' if ok_c else ' X'}"
              f"   {sum(thirds):>6} {can(sum(thirds)):<22}{'' if ok_t else ' <-- does not hold'}")
    print()
    print("   By curls, does not hold for:", ", ".join(fails_curl) or "none")
    print("   By thirds, does not hold for:", ", ".join(fails_third))
    check("Q1", not fails_curl, "by curls all fourteen pass")
    check("Q2", "neutron" in fails_third and "neutrino" in fails_third,
          f"by thirds {len(fails_third)} of fourteen fail, the neutron and the neutrino among them")
    print("   Why by thirds fails: a half spin needs an odd count, and a neutron's thirds are 2 + 1 + 1.")


def part_2():
    print()
    print("2. THE ELECTRON BESIDE THE THREE-DOWN PARTICLE")
    e, d = THIRDS["electron"], THIRDS["delta -"]
    print(f"   electron:    thirds {sum(e)} on {len(e)} curl;   by curls {can(len(e))};  by thirds {can(sum(e))};"
          f"  measured 1/2")
    print(f"   three downs: thirds {sum(d)} on {len(d)} curls;  by curls {can(len(d))};  by thirds {can(sum(d))};"
          f"  measured 3/2")
    ok = (sum(e) == sum(d) and len(e) == 1 and len(d) == 3
          and spins_from(len(e)) == [F(1, 2)] and F(3, 2) in spins_from(len(d))
          and spins_from(sum(e)) == spins_from(sum(d)))
    check("Q3", ok, "same thirds and charge; by curls 1/2 only against 1/2 or 3/2; by thirds no difference")
    print("   So her two lines say one thing: thirds that share a curl share one half spin (the electron);")
    print("   thirds on curls of their own, 'far apart', catch one each (three downs: three halves).")
    print("   If each of an electron's thirds caught its own half spin, an electron would be put together")
    print("   as three downs are, and three alike are found only at 3/2 (the standing rule; carrying it")
    print("   from quarks to an electron's thirds is ours).")


def part_3():
    print()
    print("3. DOES 'EACH CATCHES A SPIN' GIVE 3/2 BY ITSELF?")
    three = spins_from(3)
    print(f"   Three half spins can make {can(3)}: all three lined up, or one turned against two.")
    print(f"   down, down, strange: the same three thirds on three curls; measured at 1/2 "
          f"({SIGMA_MINUS_HALF:,.3f} MeV) and at 3/2 ({SIGMA_MINUS_THREE_HALVES:,.2f} MeV).")
    print("   down, down, down:    measured at 3/2 only among the lightest.")
    ok = three == [F(1, 2), F(3, 2)] and SIGMA_MINUS_THREE_HALVES > SIGMA_MINUS_HALF
    check("Q4", ok, "three curls allow both; the particle with one strange is found at both, the heavier at 3/2")
    print("   So 'far apart' answers how many half spins there are (three). Why three downs never turn")
    print("   one against two is the standing rule: two of the same kind never cancel each other's spin,")
    print("   and in three alike every pair is of the same kind. A reason for that rule in her picture is")
    print("   still open.")


def part_4():
    print()
    print("4. A MEASURED FACT BESIDE HER LINE: THE MAGNETS")
    print(f"   electron: {ELECTRON_MAGNET:.8f} of what one spinning charge of its weight gives")
    print(f"   proton:   {PROTON_MAGNET:.8f} of the same for its weight")
    ok = abs(ELECTRON_MAGNET - 1) < 0.002 and PROTON_MAGNET > 2
    check("Q5", ok, f"the electron is off by {1000 * (ELECTRON_MAGNET - 1):.2f} parts in a thousand; the proton by a factor of 2.79")
    print("   An electron acts as one spinning charge; a proton does not, which print reads as three")
    print("   spins inside. That sits with one half spin across an electron's three thirds. It is not a")
    print("   test of her line: her picture has no rule yet for a magnet.")


def main():
    part_1()
    part_2()
    part_3()
    part_4()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
