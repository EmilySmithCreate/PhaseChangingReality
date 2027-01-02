"""The outside review of the packet of 31 December 2026: its arithmetic made again, and its proposed
rulebook set beside the record's exact closing rule.

A sandbox look, 31 December 2026 (UTC). Ours, unverified, not registered; it can kill and cannot crown.

WHY. The owner handed in two documents with no words of her own: "A. Independent review of the packet" and
"B. Proposed curl & twist rulebook", the reply of a fresh outside session to
docs/handoffs/REVIEW_PACKET_2026-12-31_message_1.md (kept as received:
docs/handoffs/REVIEW_REPORT_2026-12-31_A.md and _B.md). Rule 12 asks for a record of what a red-team pass
found and what it got wrong. This look makes the reviewer's numbers again, one by one, and then asks one
thing the reviewer could not: it was told the lattice geometry was not its to redo, so it did not have the
record's exact closing rule (sandbox/tape_closing_proof_look.py: round every loop that closes as tape the
path itself turns the tape by nothing, so the twists must add to a whole number of turns).

WHAT THIS DOES. Arithmetic only. Every measured number is one read earlier from the Particle Data Group
(its API, 29 to 31 December 2026; identifiers in the notebook) or the reviewer's own input, and says which.

  PART A  Document A.  The neutron's lead; the charge's share and the two quark costs, by the two ways the
          packet's wording can be read; the parts in MeV; counts of coils; spreading; the charged ball; the
          published pull and the length of tape; the magnetic moments by its three readings; how a
          proton's half spin is shared among its three quarks.
  PART B  Document B.  Its table of thirds left on a curl; its test of one number for the cost of lined-up
          spins; its sheet of worked particles against the exact closing rule; which of its rows need a
          charge kept apart from the twist's direction; the neutrino four ways; which groupings of quarks
          close as tape.

Checks written before the first run are in PART C; the number each expects is the reviewer's, copied from
its documents, or a hand count of ours where it says so.

Run:  python sandbox/review_packet_recheck_look.py     (under a second)

AFTER RUN 1 (kept as sandbox/out/review_packet_recheck_look_run1.txt): 21 of 22 held. V3 FAILED, on a number
of ours and not the reviewer's: a down quark's curl with both costs is 4.677 MeV, which the record and the
packet write as 4.67 (cut short; it rounds to 4.68). The check asked for 4.67 within 0.005 and is left as
written. The reviewer's own two numbers in V3 came back (2.170 and 4.643 against its 2.167 and 4.642).

RUN 2 adds one line to B5 and one check, V23, written before it ran: the fourth way of counting a neutrino
(each two thirds on half a curl of its own hand) tried on an electron. By hand: three like thirds on a curl
that is half of each hand cancel two against one half and add one to the other, 0 + 9 = 9 parts, not the
ladder's 1. So the fourth way is not a rule for every curl. Nothing else is changed; V3 fails as before.
"""
import itertools
import math
from fractions import Fraction as F

import numpy as np

ALPHA = 1 / 137.035999
HBARC = 197.3269804  # MeV fm
M_PLANCK = 1.220890e22  # MeV
ME = 0.51099895

# measured, Particle Data Group (API, edition 2026), MeV
MP, MN = 938.27208943, 939.5654219
LAMBDA = 1115.683
SIG_P, SIG_0, SIG_M = 1189.37, 1192.642, 1197.449
XI_0, XI_M = 1314.86, 1321.71
DELTA = 1232.0  # Breit-Wigner mass, mixed charges, 1230 to 1234
SIGS_P, SIGS_0, SIGS_M = 1382.83, 1383.8, 1387.2
XIS_0, XIS_M = 1531.80, 1535.0
NU_BOUND_EV = 0.8  # the record's figure for the neutrino's weight, an upper limit (to verify)
# measured magnetic moments, nuclear magnetons (the same source)
MOM = {"p": 2.7928473446, "n": -1.9130428, "lambda": -0.613, "sigma+": 2.458, "sigma-": -1.160,
       "xi0": -1.250, "xi-": -0.6507, "omega-": -2.02}

RESULTS = []


def held(name, ok):
    RESULTS.append((name, bool(ok)))
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


def near(a, b, tol):
    return abs(a - b) <= tol


def share(m):
    """The packet's W2: a whole charge's share of the weight it sits on."""
    return (3 * ALPHA / (2 * math.pi)) * math.log(M_PLANCK / m)


S_E = share(ME)
U = ME / (1 + S_E)


# ----------------------------------------------------------------------------- part A
def part_a():
    print("PART A. Document A, made again")

    print("\nA1. The neutron's lead with the packet's rounded costs")
    lead = 4.67 - 2.18 - 0.80
    meas = MN - MP
    print(f"  4.67 - 2.18 - 0.80 = {lead:.2f} MeV; measured {meas:.7f}; miss {lead - meas:.4f} MeV, {100 * (lead - meas) / meas:.0f} in 100")

    print("\nA2. The charge's share, the part, and the two quark costs")
    print(f"  the electron's share {S_E:.4f}; one part as a markup on the base {U:.4f} MeV; as a share of the final weight {ME * (1 - S_E):.4f}")
    up_e = 4 * U * (1 + (F(4, 9) + 1) * S_E)
    dn_e = 9 * U * (1 + (F(1, 9) + 1) * S_E)

    def own(parts, q2):
        m = parts * U
        for _ in range(80):
            m = parts * U * (1 + (q2 + 1) * share(m))
        return m

    up_o, dn_o = own(4, 4 / 9), own(9, 1 / 9)
    r_edge = math.sqrt(5 / 3) * 0.84
    ball = 0.6 * ALPHA * HBARC / r_edge
    print(f"  with the electron's share on every curl (what the record's look does): up {up_e:.3f}, down {dn_e:.3f}")
    print(f"  with the share taken at the quark's own weight (the packet's words, read literally): up {up_o:.3f}, down {dn_o:.3f}; shares {share(up_o):.4f}, {share(dn_o):.4f}")
    print(f"  the neutron's lead the two ways, less the ball of {ball:.3f}: {dn_e - up_e - ball:.3f} and {dn_o - up_o - ball:.3f}; measured {meas:.4f}")

    print("\nA3. The parts in MeV at 0.433 a part")
    parts = {"three ups": 12, "up, up, down": 17, "up, down, down": 22, "three downs": 27}
    for k, v in parts.items():
        print(f"  {k}: {v} parts = {v * 0.433:.3f} MeV")

    print("\nA4. Counts of coils")
    n_p = (938.272089 - 9.83) / 6.93
    n_n = (939.565422 - 11.52) / 6.93
    gaps = {"delta+ less proton": (DELTA - MP) / 6.93, "delta0 less neutron": (DELTA - MN) / 6.93,
            "xi(1530)0 less xi0": (XIS_0 - XI_0) / 6.93, "sigma(1385)+ less sigma+": (SIGS_P - SIG_P) / 6.93}
    print(f"  fitted to the weights: proton {n_p:.4f}, neutron {n_n:.4f}")
    print(f"  at 134 coils: proton {134 * 6.93 + 9.83:.2f}, neutron {134 * 6.93 + 11.52:.2f}")
    for k, v in gaps.items():
        print(f"  {k}: {v:.3f} coils")

    print("\nA5. Spreading on curls that are already there")
    e_one, e_spread = (4 - 3) ** 2 + 16 + 16, 3 * (4 - 1) ** 2
    p_as, p_spread = 4 + 4 + 9 + 16 + 16, 5 * 9
    print(f"  three thirds on one curl beside two bare coils {e_one}; one third on each of three {e_spread}")
    print(f"  up, up, down beside two bare coils {p_as}; five single thirds on five curls {p_spread}")

    print("\nA6. The charged ball")
    print(f"  edge {r_edge:.3f} fm from an average radius of 0.84; cost {ball:.3f} MeV")

    print("\nA7. The published pull and the length of tape")
    sigma_exact = (1 / 2.34) ** 2 / (HBARC / 1000)  # GeV per fm
    sigma_rev = 0.183 / 0.1973
    length = 134 * 6.93 / (sigma_rev * 1000)
    print(f"  (1 / 2.34 per GeV) squared = {(1 / 2.34) ** 2:.4f} GeV squared; the pull {sigma_exact:.4f} GeV a fm ({sigma_rev:.3f} with the reviewer's rounding)")
    print(f"  134 coils of 6.93 MeV as tape under that pull: {length:.3f} fm, {length / 134:.4f} fm a coil; as a circle its radius is {length / (2 * math.pi):.3f} fm")
    worst = 0.0
    for a in (0.1, 1.0, 7.3):
        for s in (0.5, 0.927, 3.0):
            l_star = math.sqrt(a / s)
            worst = max(worst, abs(s * l_star - a / l_star))
            lo = min(s * x + a / x for x in (l_star * 0.99, l_star * 1.01))
            assert lo >= 2 * math.sqrt(s * a)
    print(f"  a pull times the size plus a push over the size rests where the two are equal (largest difference on nine trials {worst:.1e})")

    print("\nA8. The magnetic moments by the reviewer's three readings (its inputs: up 1.862, down -0.931, strange -0.6138)")
    q = {"u": 1.862, "d": -0.931, "s": -0.6138}
    rows = [("p", "u", "d"), ("n", "d", "u"), ("sigma+", "u", "s"), ("sigma-", "d", "s"), ("xi0", "s", "u"), ("xi-", "s", "d")]
    tab = {}
    for name, alike, odd in rows:
        a_, b_, c_ = q[odd], q[alike], (4 * q[alike] - q[odd]) / 3
        tab[name] = (a_, b_, c_)
        print(f"  {name:7s} measured {MOM[name]:+.4f} | odd one left {a_:+.3f} | one alike left {b_:+.3f} | pair lined up, odd against {c_:+.3f} (off {c_ - MOM[name]:+.3f})")
    omega = 3 * q["s"]
    print(f"  omega-  measured {MOM['omega-']:+.2f} | three alike lined up {omega:+.3f}")
    wrong_a = [n for n, _, _ in rows if tab[n][0] * MOM[n] < 0]
    print(f"  'odd one left' has the wrong sign for: {', '.join(wrong_a)}")
    print(f"  'one alike left' makes proton = sigma+ and xi0 = xi-; measured apart by {MOM['p'] - MOM['sigma+']:.3f} and {abs(MOM['xi0'] - MOM['xi-']):.4f}")
    worst_c = max(rows, key=lambda r: abs(tab[r[0]][2] - MOM[r[0]]))[0]
    print(f"  the third reading's worst miss: {worst_c}, {tab[worst_c][2] - MOM[worst_c]:+.3f}")

    print("\nA9. How a proton's half spin is shared (exact; the pair of alike quarks first, the odd one third)")
    sx = np.array([[0, 1], [1, 0]]) / 2
    sy = np.array([[0, -1j], [1j, 0]]) / 2
    sz = np.array([[1, 0], [0, -1]]) / 2
    eye = np.eye(2)

    def op(m, i):
        mats = [eye, eye, eye]
        mats[i] = m
        return np.kron(np.kron(mats[0], mats[1]), mats[2])

    def total(idx):
        return sum(sum(op(m, i) for i in idx) @ sum(op(m, i) for i in idx) for m in (sx, sy, sz))

    psi = np.zeros(8, dtype=complex)
    psi[0b001] = math.sqrt(2 / 3)   # up up down
    psi[0b010] = -math.sqrt(1 / 6)  # up down up
    psi[0b100] = -math.sqrt(1 / 6)  # down up up
    s2 = (psi.conj() @ total((0, 1, 2)) @ psi).real
    pair = (psi.conj() @ total((0, 1)) @ psi).real
    resid = np.linalg.norm(total((0, 1, 2)) @ psi - 0.75 * psi) + np.linalg.norm(total((0, 1)) @ psi - 2 * psi)
    w = [2 * (psi.conj() @ op(sz, i) @ psi).real for i in range(3)]
    against = abs(psi[0b001]) ** 2
    print(f"  the whole: S(S+1) = {s2:.4f} (a half spin is 0.75); the alike pair: {pair:.4f} (lined up is 2); residue {resid:.1e}")
    print(f"  each quark's share of the one half spin: {w[0]:+.4f}, {w[1]:+.4f}, {w[2]:+.4f}; they add to {sum(w):.4f}")
    print(f"  the odd one points against the pair in {against:.4f} of the versions, and with it in {1 - against:.4f}")
    print("  so in a proton the shares are the charges, 2/3, 2/3, -1/3; in a neutron the two downs get 2/3 each")
    print("  and the up -1/3, which are not its charges: the match is the proton's alone")
    return dict(lead=lead, meas=meas, up_e=up_e, dn_e=dn_e, up_o=up_o, dn_o=dn_o, ball=ball, r_edge=r_edge,
                parts=parts, n_p=n_p, n_n=n_n, gaps=gaps, e_one=e_one, e_spread=e_spread, p_as=p_as,
                p_spread=p_spread, sigma_exact=sigma_exact, sigma_rev=sigma_rev, length=length, worst=worst,
                tab=tab, omega=omega, wrong_a=wrong_a, worst_c=worst_c, s2=s2, pair=pair, resid=resid, w=w,
                against=against)


# ----------------------------------------------------------------------------- part B
# The reviewer's sheet of worked particles (Document B, "Worked mass and existence worksheet"): for each
# site its curl's hand, the geometric twists on it and the charge labels on it; then the parts and the
# turning of the path ("g", in thirds, modulo 3) that it says the row needs.
SHEET = [
    ("electron", [(+1, (-1, -1, -1), (-1, -1, -1))], 1, 0),
    ("neutrino", [(+1, (-2, -2), (+2, -2))], 0, 1),
    ("muon", [(+1, (-1, -1, -1), (-1, -1, -1)), (+1, (-2, -2), (+2, -2))], 1, 1),
    ("proton", [(+1, (-2,), (+2,)), (+1, (-2,), (+2,)), (-1, (+1,), (-1,))], 17, 0),
    ("neutron", [(+1, (-2,), (+2,)), (-1, (+1,), (-1,)), (-1, (+1,), (-1,))], 22, 0),
    ("three ups", [(+1, (-2,), (+2,))] * 3, 12, 0),
    ("three downs", [(+1, (-1,), (-1,))] * 3, 27, 0),
    ("pion +", [(+1, (-2,), (+2,)), (-1, (+1,), (+1,))], 13, 1),
]


def parts_of(sites):
    return sum((4 * h + sum(t)) ** 2 for h, t, _ in sites)


def net_twist(sites):
    return sum(sum(t) for _, t, _ in sites)


def part_b():
    print("\nPART B. Document B, its proposed rulebook")

    print("\nB1. Its table: thirds left on a full curl of the right hand, squared (0.433 MeV a part)")
    table = {t: (4 + t) ** 2 for t in range(-4, 5)}
    print("  " + "; ".join(f"T={t:+d}: {p} parts, {p * 0.433:.3f}" for t, p in table.items()))
    left = {t: (-4 + t) ** 2 for t in range(-4, 5)}
    mirror_ok = all(left[-t] == table[t] for t in table)
    print(f"  a left curl with every twist reversed gives the same parts: {mirror_ok}")

    print("\nB2. One number for the cost of lined-up spins")
    sums = {j: (j * (j + 1) - 3 * F(3, 4)) / 2 for j in (F(1, 2), F(3, 2))}
    kappa = (DELTA - MP) / 1.5
    print(f"  the sum over pairs of spin times spin: {sums[F(1, 2)]} at a half spin, {sums[F(3, 2)]} at 3/2; the gap is 3/2 of the number")
    print(f"  set by delta+ less proton, {DELTA - MP:.3f} MeV: {kappa:.3f} MeV; it then gives delta0 at {MN + 1.5 * kappa:.3f}")
    meas_gaps = {"sigma +": SIGS_P - SIG_P, "sigma 0": SIGS_0 - SIG_0, "sigma -": SIGS_M - SIG_M,
                 "xi 0": XIS_0 - XI_0, "xi -": XIS_M - XI_M}
    for k, v in meas_gaps.items():
        print(f"  {k}: measured gap {v:.2f} MeV; one number for every pair says {1.5 * kappa:.2f} (off {1.5 * kappa - v:+.0f})")
    # ours: the published form (general knowledge, to verify): the number is smaller for a pair with a strange in it
    k_us = meas_gaps["sigma 0"] / 1.5
    sl_pred, sl_meas = kappa - k_us, SIG_0 - LAMBDA
    xi_pred = 1.5 * k_us
    print("  ours, the published form (from memory, to verify): one number for a pair of up and down, a smaller one for a pair with a strange")
    print(f"    up or down with up or down {kappa:.1f} MeV (from the delta); with a strange {k_us:.1f} (from the neutral sigmas)")
    print(f"    then sigma0 less lambda = the difference = {sl_pred:.1f}; measured {sl_meas:.3f} (off {sl_pred - sl_meas:+.1f})")
    print(f"    and the xi gap = the sigma gap = {xi_pred:.1f}; measured {meas_gaps['xi 0']:.1f} and {meas_gaps['xi -']:.1f} (off {xi_pred - meas_gaps['xi 0']:+.1f}, {xi_pred - meas_gaps['xi -']:+.1f})")

    print("\nB3. Its sheet of worked particles, and the exact closing rule it was not given")
    print("  (the record: round a loop that closes as tape the path turns the tape by nothing, so the twists add to whole turns)")
    sheet = {}
    for name, sites, parts_rev, g_rev in SHEET:
        p, tw = parts_of(sites), net_twist(sites)
        g_need = (-tw) % 3
        closes = tw % 3 == 0
        charge = F(sum(sum(n) for _, _, n in sites), 3)
        sheet[name] = (p, tw, g_need, closes, charge)
        print(f"  {name:11s} parts {p:2d} (its sheet {parts_rev:2d}) | charge {str(charge):>4s} | twists add to {tw:+d} thirds | path must turn {g_need} (its sheet {g_rev}) | closes as tape: {'yes' if closes else 'NO'}")

    print("\nB4. Which rows need a charge kept apart from the twist's direction")
    need = []
    rewritten = {}
    for name, sites, _, _ in SHEET:
        new_sites, mixed = [], False
        for h, t, n in sites:
            rel = {(1 if a * b > 0 else -1) for a, b in zip(t, n)}
            if len(rel) > 1:
                mixed = True
                new_sites.append((h, t, n))
            elif rel == {1}:
                new_sites.append((-h, tuple(-x for x in t), n))  # the site's mirror image: same parts
            else:
                new_sites.append((h, t, n))
        if mixed:
            need.append(name)
        else:
            ok = all(a == -b for _, t, n in new_sites for a, b in zip(t, n))
            rewritten[name] = (parts_of(new_sites), net_twist(new_sites), ok, [h for h, _, _ in new_sites])
    print(f"  rows where one curl holds a twist that is its charge and a twist that is the opposite of its charge: {', '.join(need)}")
    for name, (p, tw, ok, hands) in rewritten.items():
        print(f"  {name:11s} with charge = minus the twist on every site: parts {p:2d}, twists add to {tw:+d}, closes {'yes' if tw % 3 == 0 else 'NO'}; hands {hands}")

    print("\nB5. The neutrino, 'two thirds each way', four ways")
    coil_mev = 16 * U
    ways = {
        "a twist cancels whichever way it turns (the ladder as written)": ((4 - 2 - 2) ** 2, 2 - 2),
        "a twist cancels only against its coil's hand; both on coil of one hand": ((4 - 2 + 2) ** 2, 2 - 2),
        "the reviewer's: both twists one way, the charges a separate label": ((4 - 2 - 2) ** 2, -2 - 2),
        "each two thirds on half a curl of its own hand (ours, a question for her)": ((2 - 2) ** 2 + (-2 + 2) ** 2, 2 - 2),
    }
    for k, (p, tw) in ways.items():
        print(f"  {k}: {p} parts = {p * U:.2f} MeV; twists add to {tw:+d}; closes {'yes' if tw % 3 == 0 else 'NO'}")
    e_halves = (2 - 2) ** 2 + (2 + 1) ** 2
    print(f"  the fourth way tried on an electron, three like thirds on a curl that is half of each hand: {e_halves} parts, against the ladder's 1")
    print(f"  a bare coil's {coil_mev:.2f} MeV is {coil_mev * 1e6 / NU_BOUND_EV:.1e} times the limit of {NU_BOUND_EV} eV on a neutrino's weight")

    print("\nB6. Which groupings of quarks close as tape when charge is the net twist")
    kinds = {"u": 2, "d": -1, "anti-u": -2, "anti-d": 1}
    seen, bad = {}, 0
    for size in range(1, 6):
        for combo in itertools.combinations_with_replacement(kinds, size):
            tw = sum(kinds[k] for k in combo)
            quarks = sum(1 for k in combo if not k.startswith("anti"))
            anti = size - quarks
            closes = tw % 3 == 0
            if closes != ((quarks - anti) % 3 == 0) or closes != (F(tw, 3).denominator == 1):
                bad += 1
            seen.setdefault((quarks, anti), closes)
    for (qk, an), c in sorted(seen.items(), key=lambda kv: (kv[0][0] + kv[0][1], -kv[0][0])):
        print(f"  {qk} quark(s), {an} antiquark(s): {'closes, whole charge' if c else 'does not close'}")
    print(f"  groupings to five pieces where closing, 'quarks less antiquarks a multiple of three' and 'whole charge' disagree: {bad}")
    return dict(table=table, mirror_ok=mirror_ok, sums=sums, kappa=kappa, meas_gaps=meas_gaps, k_us=k_us,
                sl_pred=sl_pred, sl_meas=sl_meas, xi_pred=xi_pred, sheet=sheet, need=need, rewritten=rewritten,
                ways=ways, seen=seen, bad=bad, e_halves=e_halves)


# ----------------------------------------------------------------------------- part C
def part_c(a, b):
    print("\nPART C. Checks (written before the first run; the expected numbers are the reviewer's unless marked ours)")
    held("V1  the neutron's lead 1.69 and the miss 0.3967 MeV", near(a["lead"], 1.69, 0.005) and near(a["lead"] - a["meas"], 0.3967, 0.0005))
    held("V2  the electron's share 0.1795; a part 0.4332 as a markup, 0.4193 as a share of the final", near(S_E, 0.1795, 0.0002) and near(U, 0.4332, 0.0002) and near(ME * (1 - S_E), 0.4193, 0.0002))
    held("V3  quark costs: 2.167 and 4.642 at the quark's own weight; 2.18 and 4.67 at the electron's share", near(a["up_o"], 2.167, 0.005) and near(a["dn_o"], 4.642, 0.005) and near(a["up_e"], 2.18, 0.005) and near(a["dn_e"], 4.67, 0.005))
    held("V4  12, 17, 22, 27 parts are 5.196, 7.361, 9.526, 11.691 MeV", all(near(v * 0.433, w, 0.0005) for v, w in zip(a["parts"].values(), (5.196, 7.361, 9.526, 11.691))))
    held("V5  fitted counts 133.9743 and 133.9171; gaps of 42.385, 42.199 and 31.30 coils", near(a["n_p"], 133.9743, 0.0002) and near(a["n_n"], 133.9171, 0.0002) and near(a["gaps"]["delta+ less proton"], 42.385, 0.002) and near(a["gaps"]["delta0 less neutron"], 42.199, 0.002) and near(a["gaps"]["xi(1530)0 less xi0"], 31.30, 0.01))
    held("V6  spreading: 33 against 27, and 49 against 45", (a["e_one"], a["e_spread"], a["p_as"], a["p_spread"]) == (33, 27, 49, 45))
    held("V7  the ball: edge 1.084 fm, 0.797 MeV", near(a["r_edge"], 1.084, 0.001) and near(a["ball"], 0.797, 0.001))
    held("V8  the pull 0.927 GeV a fm; tape 1.00 fm; 0.0075 fm a coil; circle 0.159 fm", near(a["sigma_rev"], 0.927, 0.001) and near(a["sigma_exact"], 0.927, 0.003) and near(a["length"], 1.00, 0.005) and near(a["length"] / 134, 0.0075, 0.0001) and near(a["length"] / (2 * math.pi), 0.159, 0.001))
    held("V9  at rest the pull's share and the push's share are equal", a["worst"] < 1e-9)
    rev_c = {"n": -1.862, "sigma+": 2.687, "sigma-": -1.037, "xi0": -1.439, "xi-": -0.508}
    held("V10 its third column of moments, and omega- at -1.841", all(near(a["tab"][k][2], v, 0.001) for k, v in rev_c.items()) and near(a["omega"], -1.841, 0.001))
    held("V11 'odd one left' has the wrong sign for exactly p, n, sigma+, xi0; 'one alike left' equalities miss by 0.335 and 0.5993; worst miss of the third reading +0.229 at sigma+", a["wrong_a"] == ["p", "n", "sigma+", "xi0"] and near(MOM["p"] - MOM["sigma+"], 0.335, 0.001) and near(abs(MOM["xi0"] - MOM["xi-"]), 0.5993, 0.0001) and a["worst_c"] == "sigma+" and near(a["tab"]["sigma+"][2] - MOM["sigma+"], 0.229, 0.001))
    held("V12 the shares of a half spin are 2/3, 2/3, -1/3, with the pair lined up and the whole a half spin", near(a["s2"], 0.75, 1e-9) and near(a["pair"], 2.0, 1e-9) and a["resid"] < 1e-9 and all(near(x, y, 1e-9) for x, y in zip(a["w"], (2 / 3, 2 / 3, -1 / 3))) and near(a["against"], 2 / 3, 1e-9))
    held("V13 its table of parts: 0, 1, 4, 9, 16, 25, 36, 49, 64; mirror image the same", list(b["table"].values()) == [0, 1, 4, 9, 16, 25, 36, 49, 64] and b["mirror_ok"])
    held("V14 spin sums -3/4 and +3/4; the number 195.819 MeV; delta0 at 1233.293", b["sums"][F(1, 2)] == F(-3, 4) and b["sums"][F(3, 2)] == F(3, 4) and near(b["kappa"], 195.819, 0.001) and near(MN + 1.5 * b["kappa"], 1233.293, 0.001))
    held("V15 one number for every pair misses the sigma and xi gaps (it says about 190 and 215 against 294)", all(70 < 1.5 * b["kappa"] - v < 110 for v in b["meas_gaps"].values()) and 185 < min(b["meas_gaps"].values()) < 195 and 210 < max(b["meas_gaps"].values()) < 220)
    held("V16 its sheet's parts and the turning each row needs are as it wrote them", all(b["sheet"][n][0] == p and b["sheet"][n][2] == g for n, _, p, g in SHEET))
    closes = [n for n in b["sheet"] if b["sheet"][n][3]]
    held("V17 ours: with the exact closing rule its electron, proton, neutron, three ups and three downs close; its neutrino, muon and pion do not", closes == ["electron", "proton", "neutron", "three ups", "three downs"])
    held("V18 ours: only its neutrino and its muon need a charge apart from the twist's direction", b["need"] == ["neutrino", "muon"])
    held("V19 ours: the other six rows, written with charge = minus the twist, keep their parts and all close", len(b["rewritten"]) == 6 and all(ok and tw % 3 == 0 and p == dict((n, pr) for n, _, pr, _ in SHEET)[name] for name, (p, tw, ok, _) in b["rewritten"].items()))
    w = list(b["ways"].values())
    held("V20 ours: the neutrino four ways: 0 parts and closes; 16 parts; 0 parts and does not close; 0 parts and closes", w[0] == (0, 0) and w[1] == (16, 0) and w[2][0] == 0 and w[2][1] % 3 != 0 and w[3] == (0, 0))
    held("V21 ours: closing in thirds is the same as quarks less antiquarks being a multiple of three, and as whole charge", b["bad"] == 0 and b["seen"][(3, 0)] and b["seen"][(1, 1)] and b["seen"][(2, 2)] and b["seen"][(4, 1)] and not b["seen"][(1, 0)] and not b["seen"][(2, 0)] and not b["seen"][(4, 0)])
    held("V22 ours, by hand first: with two numbers, sigma0 less lambda comes to 68.4 (measured 76.96) and the xi gap to 191.2 (measured 216.9, 213.3)", near(b["sl_pred"], 68.4, 0.1) and near(b["sl_meas"], 76.959, 0.001) and near(b["xi_pred"], 191.2, 0.1))
    held("V23 ours, by hand first (run 2): the fourth way gives an electron 9 parts, not 1", b["e_halves"] == 9)
    n_ok = sum(1 for _, ok in RESULTS if ok)
    print(f"\n{n_ok} of {len(RESULTS)} checks held.")


if __name__ == "__main__":
    A = part_a()
    B = part_b()
    part_c(A, B)
