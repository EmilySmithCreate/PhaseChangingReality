"""30 December 2026, late: "would that just be an electron with extra coil?" (hers).

A LOOK, not a result (rule 16): arithmetic on lines already in the record, set beside measured facts.
"That" is read (ours) as the particle of her question before it, "-1/3, -1/3, -1/3": three downs.

WHAT IT USES
  The ladder (her table, her chat assistant's wording, confirmed by her 29 December; HYPOTHESIS.md,
  "Her decisions of 29 December 2026"): a full curl is four thirds of twist; a twist cancels thirds of the
  curl it sits on; the weight of a curl is the square of the thirds left, in parts; the electron, three
  thirds on one curl, is 1 part; bare coil 16, down 9, up 4, electron 1, neutrino 0.
  "A curl for each quark -> but not in an electron" (hers, 29 December).
  "the twist spreads to separate coils when they exist" (hers, 29 December, a leaning).

  Measured, read today from the Particle Data Group's service (edition 2026), identifiers in brackets:
    electron 0.51099895 MeV [S003M]; charged pion 139.57039 MeV [S008M]; delta(1232) 1,230 to 1,234 MeV
    [B033M], width 114 to 120 MeV [B033W]; delta -> nucleon and pion 99.4 in 100 [B033.1];
    pi+ -> mu+ nu 99.98770 in 100 [S008.1]; pi+ -> e+ nu 1.230 in 10,000 [S008.2];
    proton mean life longer than 9e29 years, whatever it would end as [S016T]; a proton ending as a
    positron and a pion, longer than 24000, and a neutron ending as a neutrino and a pion, longer than
    1100 [S016.6, S016.10], in the table's unit, which is 10^30 years by its convention (to verify).
  Also from the record (HYPOTHESIS.md): "I think loop count is conserved, so if a coil is added to the net
  then we need an anticurl loop. If coil and twist added we can create a neutrino" (hers, 28 December, a
  leaning); her "Yes" to "a coil is light caught on an existing loop, weight and not count" and to "a
  neutrino loop opens into a neutron's ring"; and, of 29 December (ours, exact): "Spread over three curls,
  three like thirds are the thirds of three down quarks."
  General knowledge, to verify: the quark makeups (three downs for the delta of charge -1; anti-up and
  down for the negative pion; up, down, down for a neutron); the spins (electron 1/2, this delta 3/2,
  pion 0); a muon ends as an electron and two neutrinos; the negative pion ends as the positive one does,
  with every particle exchanged for its antiparticle.

CHECKS, written before the run. All four are arithmetic that could not have come out otherwise (a square
rule always makes the most even split the lightest); they guard the code, they test nothing of hers.
  W1  three thirds on one curl: 1 part.
  W2  three thirds on three curls, a third each: 27 parts.
  W3  on 2, 3, 4 and 5 curls the lightest placement is the most spread one.
  W4  thirds of twist and quarks-minus-antiquarks both balance in each measured end listed.
  W5  (part 4) with the count of loops kept, every end that is seen balances once a pion counts nothing.

RUN 1 counted curls only in part 4 and missed that the record already holds her own kept count (loops) and
her neutron as a neutrino that has caught coil. Part 4 was written again before anything was recorded from
it; run 1 is kept beside run 2 in sandbox/out.
"""
from itertools import combinations_with_replacement

E_MEV = 0.51099895069
DELTA_MEV = 1232.0
DELTA_WIDTH_MEV = 117.0
HBAR_MEV_S = 6.582119569e-22
CURL = 4  # thirds of twist to a full curl (hers: "4 thirds of twist is one anti-curl")

held = []


def check(name, ok, note):
    held.append(ok)
    print(f"  {name}: {'held' if ok else 'FAILED'}  ({note})")


def parts(split):
    return sum((CURL - t) ** 2 for t in split)


def splits(thirds, curls):
    out = set()
    for c in combinations_with_replacement(range(curls), thirds):
        s = [0] * curls
        for i in c:
            s[i] += 1
        if max(s) <= CURL:
            out.add(tuple(sorted(s, reverse=True)))
    return sorted(out, key=lambda s: (parts(s), s))


def part_1():
    print("1. THREE THIRDS OF ONE DIRECTION ON ONE, TWO, THREE ... CURLS (the ladder; parts; MeV at the")
    print("   electron as the unit)")
    best = {}
    for k in range(1, 6):
        for s in splits(3, k):
            charges = ", ".join(f"-{t}/3" if t else "0" for t in s)
            print(f"   {k} curl{'s' if k > 1 else ' '}  thirds {s!s:<16} charges {charges:<28}"
                  f" {parts(s):>3} parts  {parts(s) * E_MEV:6.2f} MeV")
        best[k] = splits(3, k)[0]
    print()
    check("W1", parts((3,)) == 1, "the electron, the unit")
    check("W2", parts((1, 1, 1)) == 27, "9 + 9 + 9, the ladder's down three times")
    check("W3", all(max(best[k]) - min(x for x in best[k][:3]) <= 1 and best[k][:min(k, 3)].count(0) == 0
                    for k in range(2, 6)),
          "an identity of the square rule")
    print()
    print("   So, by the ladder alone: an electron is never lighter for taking on a curl (1, then 13, then")
    print("   27 parts), and once the curls are there the three thirds are lightest a third to each. That")
    print("   is her leaning, 'the twist spreads to separate coils when they exist', as arithmetic; it was")
    print("   built in by the square and is not a test of it.")
    print(f"   Three downs' 27 parts are {27 * E_MEV:.1f} MeV of the measured {DELTA_MEV:,.0f}:"
          f" {100 * 27 * E_MEV / DELTA_MEV:.1f} in 100.")
    print(f"   The measured weight is {DELTA_MEV / E_MEV:,.0f} electrons; what the three quarks' lines leave"
          f" over, {DELTA_MEV / E_MEV - 27:,.0f} parts,")
    print("   is the coil's in the record. So in weight it is nearly all coil.")


def part_2():
    print()
    print("2. THE SAME CHARGE THREE WAYS, IN MEASURED PARTICLES (general knowledge, to verify)")
    rows = [
        ("electron", "no parts seen", "-1", "1/2", f"{E_MEV:.3f}"),
        ("negative pion", "anti-up -2/3, down -1/3", "-1", "0", "139.570"),
        ("three downs", "-1/3, -1/3, -1/3", "-1", "3/2", "1,232"),
    ]
    for name, makeup, q, spin, mev in rows:
        print(f"   {name:<14} {makeup:<26} charge {q}  spin {spin:<4} {mev:>8} MeV")
    print("   The splits of part 1 on one, two and three curls carry these same charges (3; 2 and 1;")
    print("   1, 1 and 1). Reading an anti-up as 'two thirds of the electron's direction on a curl' is")
    print("   ours and is not in her words: what an antiquark is in her picture is open tonight.")
    print("   Spin: three downs are found only with spin 3/2, never 1/2 (no three-down particle at the")
    print("   proton's weight). An electron's is 1/2.")


def part_3():
    print()
    print("3. WHAT EACH ENDS AS (measured), WITH TWO COUNTS: thirds of charge, and quarks minus antiquarks")
    # name: (thirds of charge, quarks minus antiquarks)
    P = {"three downs": (-3, 3), "neutron": (0, 3), "proton": (3, 3), "pi-": (-3, 0), "mu-": (-3, 0),
         "e-": (-3, 0), "e+": (3, 0), "neutrino": (0, 0), "antineutrino": (0, 0), "light": (0, 0)}
    seen = [
        ("three downs", ["neutron", "pi-"], "99.4 in 100 of this family's ends are a nucleon and a pion"),
        ("pi-", ["mu-", "antineutrino"], "99.98770 in 100"),
        ("pi-", ["e-", "antineutrino"], "1.230 in 10,000"),
        ("mu-", ["e-", "antineutrino", "neutrino"], "nearly always (to verify)"),
        ("neutron", ["proton", "e-", "antineutrino"], "always (to verify)"),
    ]
    ok = True
    for a, bs, note in seen:
        t = sum(P[b][0] for b in bs) == P[a][0]
        q = sum(P[b][1] for b in bs) == P[a][1]
        ok = ok and t and q
        print(f"   seen      {a:<12} -> {' + '.join(bs):<36} thirds {'balance' if t else 'DO NOT'};"
              f" quarks {'balance' if q else 'DO NOT'}   ({note})")
    never = [
        ("three downs", ["e-", "light"], "never seen"),
        ("proton", ["e+", "light"], "never seen: a proton lasts longer than 9e29 years"),
    ]
    for a, bs, note in never:
        t = sum(P[b][0] for b in bs) == P[a][0]
        q = sum(P[b][1] for b in bs) == P[a][1]
        ok = ok and t and not q
        print(f"   not seen  {a:<12} -> {' + '.join(bs):<36} thirds {'balance' if t else 'DO NOT'};"
              f" quarks {'balance' if q else 'DO NOT'}   ({note})")
    print()
    check("W4", ok, "both counts balance in every end that is seen; in the two that are not, the thirds")
    print("        balance and the count of quarks does not")
    life = HBAR_MEV_S / DELTA_WIDTH_MEV
    print()
    print(f"   Three downs last about {life:.1e} s (from the measured width of 114 to 120 MeV).")
    print("   Read in her words (ours): the electron's worth of twist does leave three downs, as a pion")
    print("   that ends as an electron and neutrinos. What stays behind is a neutron, three quarks still,")
    print("   and not bare coil. A proton's net twist is a positron's, and no proton has ever ended as")
    print("   one (a proton ending as a positron and a pion: longer than 2.4e34 years). So the coil is not")
    print("   'extra' in the sense of something that can be let go: three quarks never become none. Her")
    print("   picture needs a rule that keeps them, and that rule is what would tell three downs from an")
    print("   electron.")


def part_4():
    print()
    print("4. WHAT COUNT, IN HER WORDS, COULD KEEP THREE QUARKS FROM BECOMING NONE? (ours; arithmetic)")
    print("   (a) Her leaning of 28 December: 'I think loop count is conserved'. One for each closed")
    print("       loop, minus one for an antiparticle's loop (the minus one is ours); a pion is tried at")
    print("       nothing and at one.")
    print("   (b) A count of curls (ours, not hers): her lines give a curl to each quark, one to an")
    print("       electron, and to a neutrino one curl fully cancelled; minus one for an antiparticle.")
    print("       A muon is tried at one curl and at two (her six-cornered ring reads as two).")
    Q = {"three downs": -3, "neutron": 0, "proton": 3, "pi-": -3, "pi0": 0, "mu-": -3, "e-": -3, "e+": 3,
         "neutrino": 0, "antineutrino": 0, "light": 0}

    def loops(pion):
        return {"three downs": 1, "neutron": 1, "proton": 1, "pi-": pion, "pi0": pion, "mu-": 1, "e-": 1,
                "e+": -1, "neutrino": 1, "antineutrino": -1, "light": 0}

    def curls(muon):
        return {"three downs": 3, "neutron": 3, "proton": 3, "pi-": 0, "pi0": 0, "mu-": muon, "e-": 1,
                "e+": -1, "neutrino": 1, "antineutrino": -1, "light": 0}

    counts = [("loops, pion 0", loops(0)), ("loops, pion 1", loops(1)),
              ("curls, muon 1", curls(1)), ("curls, muon 2", curls(2))]
    cases = [
        ("seen", "three downs", ["neutron", "pi-"]),
        ("seen", "pi-", ["mu-", "antineutrino"]),
        ("seen", "pi-", ["e-", "antineutrino"]),
        ("seen", "mu-", ["e-", "antineutrino", "neutrino"]),
        ("seen", "neutron", ["proton", "e-", "antineutrino"]),
        ("not seen", "three downs", ["e-", "light"]),
        ("not seen", "proton", ["e+", "pi0"]),
        ("not seen", "neutron", ["neutrino", "pi0"]),
        ("not seen", "neutron", ["neutrino", "neutrino", "neutrino"]),
        ("not seen", "proton", ["e+", "neutrino", "neutrino"]),
    ]
    print()
    print(f"   {'':<9} {'':<50} " + "  ".join(f"{n:<13}" for n, _ in counts))
    table = {}
    for kind, a, bs in cases:
        assert sum(Q[b] for b in bs) == Q[a], (a, bs)
        row = []
        for n, c in counts:
            ok = sum(c[b] for b in bs) == c[a]
            table[(kind, a, tuple(bs), n)] = ok
            row.append(f"{'balances' if ok else 'does not':<13}")
        print(f"   {kind:<9} {(a + ' -> ' + ' + '.join(bs)):<50} " + "  ".join(row))
    print("   (the charge balances in all ten)")
    print()
    seen_ok = all(v for (kind, a, bs, n), v in table.items() if kind == "seen" and n == "loops, pion 0")
    check("W5", seen_ok, "her count of loops balances every end that is seen, with a pion at nothing")
    print()
    print("   (a) HER COUNT OF LOOPS. Every end that is seen balances, and only with a pion counting")
    print("       nothing. It forbids a proton ending as a positron and a pion. It ALLOWS three downs to")
    print("       end as an electron and light, a neutron to end as a neutrino and a pion, and a proton")
    print("       as a positron and two neutrinos. None is seen: for the neutron, not in more than")
    print("       1.1e33 years. The second of these is her neutron's birth run backwards (a neutrino")
    print("       loop that caught coil lets it go again). So with loops as the only kept count, three")
    print("       downs is just an electron with extra coil, a neutron is just a neutrino with extra")
    print("       coil, and measurement says the coil is never let go.")
    print("   (b) A COUNT OF CURLS. It forbids all of those but one: it would let a neutron end as three")
    print("       neutrinos. It also forbids her neutron's birth (one curl in the neutrino, three in the")
    print("       neutron), it is against her line that a coil is light caught, weight and not count,")
    print("       and with her muon at two curls the muon's own ends do not balance. Not hers, and not")
    print("       a way out as it stands.")
    print("   Print keeps two counts, each alone: quarks, and the electron's family. The record already")
    print("   lists this under what her picture must face (the proton's long life; a neutrino loop")
    print("   opening into a neutron). What tells a quark's coil from caught light that can leave again")
    print("   is hers to say.")


def main():
    part_1()
    part_2()
    part_3()
    part_4()
    print()
    print(f"CHECKS: {sum(held)} of {len(held)} held")


if __name__ == "__main__":
    main()
