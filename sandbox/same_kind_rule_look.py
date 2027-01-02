"""31 December 2026 (UTC): "Explain this two of the same kind never cancel rule?" (hers).

A LOOK, not a result (rule 16): the rule rebuilt from its two published parts, by counting, to see that it
follows and what it follows from.

HER WORDS (31 December 2026, UTC): "Explain this two of the same kind never cancel rule?"

THE TWO PARTS (both print's; general knowledge, to verify)
  P1  The exclusion rule (Pauli, 1925): swap two identical particles of half spin and the whole description
      of the pair changes sign. Measured in every atom: two electrons in the same place have their spins
      cancelled, which is why shells fill in pairs.
  P2  Color (Greenberg, 1964; Han and Nambu, 1965): a quark carries one more label with three values, and
      in a particle of three quarks the three labels are all different, in the one combination that changes
      sign under every swap. (Print's "color"; nothing to do with the black and white of her points.)
  In the lightest particles the three quarks sit in the same pattern of place, so swapping two changes
  nothing there. That leaves kind (up, down, strange) and spin to carry whatever sign is still owed.

CHECKS, written before the run
  K1  A cancelled pair of half spins changes sign when the two are swapped; a lined-up pair does not.
      (Exact.)
  K2  Two electrons in the same place: one state, the cancelled pair. (Exact; P1 alone.)
  K3  Three labels give exactly one combination that changes sign under every swap; two labels give
      none. (Exact.)
  K4  With color (kind and spin together must NOT change sign): two alike and one odd give one way to a
      half spin and one to 3/2; three alike give none and one; three different give two and one. Eight
      and ten in all, the measured table. (Could fail through our arithmetic; it is print's known count.)
  K5  Without color (kind and spin together MUST change sign): three alike cannot exist at all, only one
      particle of 3/2 exists, and in up, up, down the two ups are cancelled. That is the reading "the two
      ups cancel". With color the two ups are lined up. (Could fail through our arithmetic.)
"""
from fractions import Fraction as F
from itertools import permutations, product

import numpy as np

KINDS = "uds"
WORD = {"u": "up", "d": "down", "s": "strange"}
MAKEUPS = ["uuu", "uud", "udd", "ddd", "uus", "uds", "dds", "uss", "dss", "sss"]
MEASURED_HALF = {"uuu": 0, "uud": 1, "udd": 1, "ddd": 0, "uus": 1, "uds": 2, "dds": 1, "uss": 1, "dss": 1,
                 "sss": 0}
MEASURED_3HALF = {mk: 1 for mk in MAKEUPS}

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def sign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s


def count(states, flips):
    """How many independent combinations of the given states change sign under every swap (flips=True) or
    change under none (flips=False). Counted exactly: for each reordering, the number of states it leaves
    as they are, with its sign if flips, averaged over the reorderings."""
    n = len(states[0])
    total = F(0)
    perms = list(permutations(range(n)))
    sset = set(states)
    for p in perms:
        fixed = sum(1 for s in sset if tuple(s[i] for i in p) == s)
        total += (sign(p) if flips else 1) * fixed
    total /= len(perms)
    assert total.denominator == 1
    return int(total)


def words(mk):
    return ", ".join(WORD[q] for q in mk)


def part_1():
    print("1. WHAT 'CANCEL' AND 'LINED UP' DO WHEN TWO ARE SWAPPED")
    # two half spins: basis uu, ud, du, dd
    swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])
    cancelled = np.array([0, 1, -1, 0.0]) / np.sqrt(2)
    lined = [np.array([1, 0, 0, 0.0]), np.array([0, 1, 1, 0.0]) / np.sqrt(2), np.array([0, 0, 0, 1.0])]
    c = float(cancelled @ swap @ cancelled)
    ls = [float(v @ swap @ v) for v in lined]
    print(f"   Two half spins. Cancelled (no spin in all): swapped, it comes back times {c:+.0f}.")
    print(f"   Lined up (one whole spin, three ways):     swapped, each comes back times "
          + ", ".join(f"{x:+.0f}" for x in ls) + ".")
    check("K1", abs(c + 1) < 1e-12 and all(abs(x - 1) < 1e-12 for x in ls),
          "cancelled changes sign, lined up does not")
    two = list(product("^v", repeat=2))
    n_flip = count(two, True)
    print(f"   Two electrons in the same place (P1 alone: the pair must change sign): {n_flip} state, the")
    print("   cancelled pair. So for electrons, same place means spins cancelled.")
    check("K2", n_flip == 1, "one state")


def part_2():
    print()
    print("2. THE THREE-VALUED LABEL (PRINT'S COLOR)")
    out = {}
    for n in (2, 3, 4):
        labels = list(product(range(n), repeat=3))
        out[n] = count(labels, True)
        print(f"   {n} labels, three quarks: {out[n]} combination(s) that change sign under every swap.")
    check("K3", out[3] == 1 and out[2] == 0, "three labels give exactly one, two give none")
    print("   So with three labels the color part is fixed: it always changes sign, in one way only.")
    print("   P1 asks for one change of sign in all, and color has supplied it. Everything else, kind")
    print("   and spin together, must then NOT change sign.")


def sector(mk, ups):
    """All ways to give three quarks the kinds of this makeup and this many raised spins."""
    out = []
    for kinds in set(permutations(mk)):
        for spins in product("^v", repeat=3):
            if spins.count("^") == ups:
                out.append(tuple(zip(kinds, spins)))
    return out


def ways(mk, flips):
    n32 = count(sector(mk, 3), flips)          # all three raised: only a 3/2 can do that
    n12 = count(sector(mk, 2), flips) - n32    # two raised: a 3/2 or a half spin
    return n12, n32


def two_ups(flips):
    """In up, up, down with two spins raised: are the two ups lined up (+1) or cancelled (-1)?"""
    st = sector("uud", 2)
    idx = {s: i for i, s in enumerate(st)}
    n = len(st)
    proj = np.zeros((n, n))
    perms = list(permutations(range(3)))
    for p in perms:
        for s in st:
            t = tuple(s[i] for i in p)
            proj[idx[t], idx[s]] += (sign(p) if flips else 1) / len(perms)
    w = np.zeros((n, n))
    for s in st:
        a, b = [i for i in range(3) if s[i][0] == "u"]
        t = list(s)
        t[a], t[b] = (s[a][0], s[b][1]), (s[b][0], s[a][1])
        w[idx[tuple(t)], idx[s]] = 1
    rank = int(round(np.trace(proj)))
    return float(np.trace(proj @ w @ proj)) / rank, rank


def part_3():
    print()
    print("3. THE TABLE, WITH COLOR AND WITHOUT")
    print(f"   {'makeup':<26} {'measured':<12} {'with color':<14} without color")
    print(f"   {'':<26} {'1/2   3/2':<12} {'1/2   3/2':<14} 1/2   3/2")
    tot = {"m": [0, 0], "c": [0, 0], "n": [0, 0]}
    ok_c = True
    rows_n = {}
    for mk in MAKEUPS:
        c = ways(mk, False)
        n = ways(mk, True)
        rows_n[mk] = n
        m = (MEASURED_HALF[mk], MEASURED_3HALF[mk])
        ok_c = ok_c and c == m
        for key, v in (("m", m), ("c", c), ("n", n)):
            tot[key][0] += v[0]
            tot[key][1] += v[1]
        print(f"   {words(mk):<26} {m[0]}     {m[1]:<6} {c[0]}     {c[1]:<8} {n[0]}     {n[1]}")
    print(f"   {'in all':<26} {tot['m'][0]}     {tot['m'][1]:<6} {tot['c'][0]}     {tot['c'][1]:<8} "
          f"{tot['n'][0]}     {tot['n'][1]}")
    check("K4", ok_c and tot["c"] == [8, 10], "with color the count is the measured table, eight and ten")
    lined, r1 = two_ups(False)
    canc, r2 = two_ups(True)
    print()
    print(f"   Up, up, down, the two ups' spins swapped: with color every allowed state comes back times"
          f" {lined:+.0f}")
    print(f"   (lined up); without color, times {canc:+.0f} (cancelled).")
    three_alike_gone = all(rows_n[mk] == (0, 0) for mk in ("uuu", "ddd", "sss"))
    check("K5", three_alike_gone and tot["n"] == [8, 1] and abs(lined - 1) < 1e-9 and abs(canc + 1) < 1e-9,
          "without color: no three alike at all, one particle of 3/2, and the two ups cancelled")
    print("   So 'the two ups cancel' is what the exclusion rule gives for quarks with no color, the same")
    print("   as two electrons in one place. It makes the same eight light particles, with the magnets'")
    print("   signs wrong, and it makes one heavy particle where ten are measured, and no three ups.")
    print("   Three ups with spins lined up ARE measured (1,232 MeV). That particle is why print gave")
    print("   quarks a third label; with it, two of the same kind must be lined up, never cancelled.")
    print("   The rule is for the lightest particles, where the three sit in the same pattern of place.")
    print("   In heavier, stirred-up versions the place part can change sign and two alike may cancel")
    print("   (general knowledge, to verify).")


def main():
    part_1()
    part_2()
    part_3()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
