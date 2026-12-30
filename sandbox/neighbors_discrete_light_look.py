"""A look (rule 16): the published discrete rules that carry light, in THEIR math, beside our candidate arrow rule.

27 December 2026 (UTC). Sandbox: it can kill, it cannot crown; nothing here is registered. Written for her
instruction of this date: read the nearest published, lean on their definitions and math, and say where they do
not line up with what we see. The reading note is
`docs/reading/notes/2026-12-27_neighbors_discrete_light_rules.md`.

THE PUBLISHED RULES CODED HERE (each from the paper's body, read in full; equation numbers as printed):

  SCN   The symmetrical condensed node of the transmission-line method (Johns 1987), which is our rule on the
        six cube edges. Its closed dispersion relation, Trenkic's thesis (Nottingham 1995), eq. (7.22), also
        Krumpholz and Russer 1994:  4 cos^2(beat) = cos X cos Y + cos Y cos Z + cos Z cos X + 1,
        X, Y, Z the wave number's three parts times the cube edge; one tick is one link. Long-wave speed half a
        cube edge a tick (its eq. 7.23).
  WEYL  D'Ariano and Perinotti 2014, section IV: the two-number rule on the body-centered lattice, eight hops
        (+-1, +-1, +-1). Its eight printed 2 by 2 hop tables, its printed beat arccos(cx cy cz -+ sx sy sz) and
        its printed product form. Their unit: the cube edge here is their Planck length, "half of the side of
        the conventional BCC cell" (their section VII); their wave number k is ours times root 3.
  QCAL  Bisio, D'Ariano and Perinotti 2016, eq. (modified dispersion) in section VI: light as a pair of WEYL
        particles, beat = 2 |n at half the wave number| = 2 arccos(cx cy cz +- sx sy sz) at half angles. Two
        rules, A+ and A-. Long-wave speed one cube edge a tick.
  MB    Mlodinow and Brun 2021, "Quantum walk for bosons": a three-number walk on the cubic lattice, one tick
        = exp(i kz Jz) exp(i ky Jy) exp(i kx Jx) with their printed spin-one tables. Long-wave speed one cube
        edge a tick.

OURS: `graphity.arrow_web` (S = 2PE + 2PB - 1) on the cube, face, body (1,1,1) and box (1,1,2) webs, the pair
followed from long waves down.

THE MAPPING IS A CONVENTION (kind: convention, free to change): every rule is put on the same whole-number
points, a cube edge = 1, a tick = 1 of that rule's own ticks. Speeds are in cube edges a tick and are also given
as a fraction of the rule's own long-wave speed, which is the fair comparison (a tick may be rescaled).

EXPECTATIONS, WRITTEN BEFORE ANYTHING BELOW WAS COMPUTED (hand algebra only where a number is given):

  E0a (rule 2, reproduce first). Our tick on the CUBE web has exactly the beats of eq. (7.22): at random wave
      numbers, eight of its twelve beats satisfy 4 cos^2(beat) = cc + cc + cc + 1 to 1e-9 and the other four are
      0, 0, pi, pi. Along a cube edge the followed packet speed is exactly 0.5 at every wave length (no
      dispersion, "as noticed by Johns").
  E0b (rule 2). The eight printed WEYL hop tables with zeta = (1 +- i)/4 sum, each times its turn, to a lossless
      2 by 2 matrix at every wave number, with beats +- arccos(cx cy cz -+ sx sy sz), equal to the printed
      product form. The extra factor 1/4 printed in front of the Fourier form is expected to be a misprint
      (with it the matrix cannot be lossless).
  E0c (rule 2). WEYL's packet speed is 1 cube edge a tick for long waves and never above root 3 = 1.7321
      ("bounded by root 3 c", their section VII).
  E0d (rule 2, EXPECTED NOT TO REPRODUCE AS PRINTED). QCAL's printed first-order speed along (1,1,1) is
      1 +- k / root 3 (k their wave number). By hand from their own exact beat I get 1 -+ k / 9: the same form
      (proportional to kx ky kz / k^2, opposite signs for A+ and A-, nothing along an axis or in a coordinate
      plane) with a coefficient smaller by 3 root 3 = 5.196.
  E1. MB's beat is the same function as QCAL's in cube-edge units: trace of MB's tick = 4 d^2 - 1 with
      d = cos cos cos +- sin sin sin at half angles, the sign set by the order of the three factors.
  E2. MB's moves in one tick: the 8 long diagonals (1,1,1), the 12 face diagonals, and of the 6 cube edges only
      the two of the middle factor's axis; staying put is zero. 22 moves.
  E3. At her winding's advance, a wave of 4 root 3 cube edges, every published rule sends a packet FORWARD in all
      three directions. By hand: QCAL along (1,1,1) 0.775 (A+) and 1.135 (A-), along a cube edge exactly 1; SCN
      along (1,1,1) 0.480, along a cube edge exactly 0.5.
  E4. Where the published rules stall (packet speed zero): SCN and QCAL A+ along (1,1,1) at a wave of
      4 / root 3 = 2.3094 cube edges; QCAL A- not inside its zone; nothing along a cube edge or a face diagonal
      inside the zone.
  E5 (ours, by hand; not stated in either source). The two published families are tied exactly:
      cos(2 beat_SCN) = [cos(beat_A+) + cos(beat_A-)] / 2 at every wave number. Two SCN ticks are the even-handed
      blend of one tick of the right-handed and one of the left-handed QCAL rule. In a coordinate plane
      (one part of the wave number zero) beat_SCN is exactly half of beat_QCAL.
  E6. Ours on the box web along (1,1,1) stalls at 7.008 cube edges (the review's finding, our X1). A GUESS, not
      derived: on the face and body webs our rule, where it stalls along (1,1,1), stalls at a wave of between 2
      and 3 of that web's links, as on the cube web (2.309, published) and the box web (7.008 / root 6 = 2.861).
  E7. How the slowing starts for long waves along (1,1,1): QCAL in proportion to the wave number (power 1,
      because the rule is handed); SCN and ours on every web as its square (power 2, the rules have no hand).

CHANGED AFTER RUN 1 (the expectations above are as they stood; run 1 is kept in `sandbox/out/`):
  (i) E0c sampled only a quarter-size piece of the Weyl rule's zone (a slip of ours: the zone is
      |Ki +- Kj| <= pi in radians a cube edge, and run 1 used pi/2). Run 2 samples the whole zone.
  (ii) E0b's last clause FAILED as written in run 1: the matrix built from the printed tables with the printed
      turn exp(+i h.k) has the printed beat but is not the printed product form entry for entry. Run 2 adds the
      check of what it is instead: the product form with the two numbers relabeled by a half turn about y
      (sigma_y on both sides), the same +- label; a relabeling, so the same rule. Nothing else is changed.

Run: PYTHONPATH=src PYTHONIOENCODING=utf-8 python sandbox/neighbors_discrete_light_look.py
Uses two private helpers of the module (`_nearest_pair`, `_nearest_the_line`) to follow the pair past the wave
lengths of the table; a look may, a registered test would not.
"""
import itertools
import os
import sys

import numpy as np

from graphity import arrow_web as aw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "out")
R3 = np.sqrt(3.0)
LAMS = [32.0, 24.0, 16.0, 8.0, 7.2, 7.1, 7.05, 7.0, 4.0 * R3]
DIRS = {"x": np.array([1.0, 0.0, 0.0]), "xy": np.array([1.0, 1.0, 0.0]) / np.sqrt(2.0),
        "xyz": np.array([1.0, 1.0, 1.0]) / R3}
LINES = []


def say(s=""):
    print(s)
    LINES.append(s)


# ---------------------------------------------------------------- the published rules

def beat_scn(K):
    """Trenkic (7.26): the low branch of 4 cos^2(beat) = cc + cc + cc + 1. K in radians a cube edge."""
    c = np.cos(K)
    return float(np.arccos(np.clip(0.5 * np.sqrt(max(c[0] * c[1] + c[1] * c[2] + c[2] * c[0] + 1.0, 0.0)), -1, 1)))


def d_half(K, sign):
    return float(np.prod(np.cos(K / 2.0)) + sign * np.prod(np.sin(K / 2.0)))


def beat_qcal(K, sign):
    """Bisio, D'Ariano, Perinotti: beat = 2 arccos(cos cos cos + sign sin sin sin) at half angles."""
    return float(2.0 * np.arccos(np.clip(d_half(K, sign), -1, 1)))


def beat_weyl(K, sign):
    """D'Ariano, Perinotti: arccos(cx cy cz - sign sx sy sz), angles = K (their k / root 3)."""
    return float(np.arccos(np.clip(np.prod(np.cos(K)) - sign * np.prod(np.sin(K)), -1, 1)))


def slope(f, k, nhat, dk=1e-5):
    return (f((k + dk) * nhat) - f((k - dk) * nhat)) / (2 * dk)


def grad(f, K, dk=1e-5):
    g = np.zeros(3)
    for a in range(3):
        e = np.zeros(3)
        e[a] = dk
        g[a] = (f(K + e) - f(K - e)) / (2 * dk)
    return g


SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def su2(theta, sig):
    return np.cos(theta) * np.eye(2) - 1j * np.sin(theta) * sig


def weyl_from_tables(K, pm):
    """Sum over the eight printed hop tables, each times exp(i h . k). K a cube edge = their k / root 3."""
    z = (1 + pm * 1j) / 4.0
    zc = np.conj(z)
    h = [np.array(v, dtype=float) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    plus = [np.array([[zc, 0], [zc, 0]]), np.array([[0, zc], [0, zc]]),
            np.array([[0, -zc], [0, zc]]), np.array([[zc, 0], [-zc, 0]])]
    minus = [np.array([[0, -z], [0, z]]), np.array([[z, 0], [-z, 0]]),
             np.array([[z, 0], [z, 0]]), np.array([[0, z], [0, z]])]
    A = np.zeros((2, 2), dtype=complex)
    for hi, Ap, Am in zip(h, plus, minus):
        A += np.exp(1j * (hi @ K)) * Ap + np.exp(-1j * (hi @ K)) * Am
    return A


JX = np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]])
JY = np.array([[0, 0, 1j], [0, 0, 0], [-1j, 0, 0]])
JZ = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]])


def rot(theta, J):
    return np.eye(3) + 1j * np.sin(theta) * J + (np.cos(theta) - 1.0) * (J @ J)


def mb_tick(K, order="zyx"):
    m = {"x": rot(K[0], JX), "y": rot(K[1], JY), "z": rot(K[2], JZ)}
    return m[order[0]] @ m[order[1]] @ m[order[2]]


# ---------------------------------------------------------------- our rule, followed

class Follower:
    """The crosswise pair of our rule followed from a long wave down along one direction, kept as it goes."""

    def __init__(self, H, S, nhat, start=0.05, step=0.002):
        self.H, self.S, self.nhat, self.step = H, S, nhat, step
        w, V = aw._nearest_the_line(H, S, start * nhat)
        self.Q, _ = np.linalg.qr(V)
        self.k, self.w, self.least = start, float(np.mean(w)), 1.0
        self.track = [(self.k, self.w)]
        self.lost = False

    def to(self, k_target):
        h = self.step
        while self.k < k_target - 1e-12 and not self.lost:
            nxt = min(self.k + h, k_target)
            w, Q, alike = aw._nearest_pair(self.H, self.S, nxt * self.nhat, self.Q)
            if alike < 0.98:
                if nxt - self.k < 1e-6:
                    self.lost = True
                    break
                h = (nxt - self.k) / 2.0
                continue
            self.k, self.w, self.Q = nxt, float(np.mean(w)), Q
            self.least = min(self.least, alike)
            self.track.append((self.k, self.w))
            h = min(self.step, 2.0 * h)
        return self.w


def first_stall(track):
    """The first wave number at which the mean beat stops rising (packet speed through zero), or None."""
    ks = np.array([t[0] for t in track])
    ws = np.array([t[1] for t in track])
    v = np.diff(ws) / np.diff(ks)
    km = 0.5 * (ks[1:] + ks[:-1])
    for i in range(1, len(v)):
        if v[i - 1] > 0.0 >= v[i]:
            return float(km[i - 1] + (km[i] - km[i - 1]) * v[i - 1] / (v[i - 1] - v[i]))
    return None


def stall_of(f, nhat, kmax, n=20000):
    ks = np.linspace(1e-3, kmax, n)
    ws = np.array([f(k * nhat) for k in ks])
    v = np.diff(ws) / np.diff(ks)
    km = 0.5 * (ks[1:] + ks[:-1])
    for i in range(1, len(v)):
        if v[i - 1] > 0.0 >= v[i]:
            return float(km[i - 1] + (km[i] - km[i - 1]) * v[i - 1] / (v[i - 1] - v[i]))
    return None


def main():
    held = {}
    rng = np.random.default_rng(20261227)

    # ---- E0a
    say("E0a. Our tick on the cube web against the published SCN dispersion relation, Trenkic eq. (7.22)")
    H, _ = aw.steps("cube")
    S, _, _ = aw.node(H)
    worst, others_ok = 0.0, True
    for _ in range(200):
        K = rng.uniform(-np.pi, np.pi, 3)
        w, _ = aw._modes(H, S, K)
        c = np.cos(K)
        rhs = c[0] * c[1] + c[1] * c[2] + c[2] * c[0] + 1.0
        miss = np.abs(4.0 * np.cos(w) ** 2 - rhs)
        order = np.argsort(miss)
        worst = max(worst, float(miss[order[:8]].max()))
        rest = np.sort(np.abs(np.cos(w[order[8:]])))
        others_ok = others_ok and bool(np.allclose(rest, 1.0, atol=1e-9))
    say(f"   200 random wave numbers: eight beats miss (7.22) by at most {worst:.2e}; the other four are 0 or pi: {others_ok}")
    vx = [aw.followed_group_speed(H, S, (2 * np.pi / lam) * DIRS["x"]) for lam in LAMS]
    say("   followed packet speed along a cube edge at the nine wave lengths: " + ", ".join(f"{v:.6f}" for v in vx))
    ok = worst < 1e-9 and others_ok and max(abs(v - 0.5) for v in vx) < 1e-6
    held["E0a"] = ok
    say(f"   E0a: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E0b
    say("E0b. The Weyl rule from its eight printed hop tables (D'Ariano and Perinotti, section IV)")
    ok = True
    for pm in (1, -1):
        un, bt, pr, pr_other, quarter, relabeled = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
        for _ in range(200):
            K = rng.uniform(-np.pi / 2, np.pi / 2, 3)
            relabeled = max(relabeled, float(np.abs(
                weyl_from_tables(K, pm) - SY @ su2(K[0], SX) @ su2(pm * K[1], SY) @ su2(K[2], SZ) @ SY).max()))
            A = weyl_from_tables(K, pm)
            un = max(un, float(np.abs(A.conj().T @ A - np.eye(2)).max()))
            quarter = max(quarter, float(np.abs((A / 4).conj().T @ (A / 4) - np.eye(2)).max()))
            cosw = float(np.real(np.trace(A)) / 2.0)
            bt = max(bt, abs(cosw - (np.prod(np.cos(K)) - pm * np.prod(np.sin(K)))))
            P = su2(K[0], SX) @ su2(pm * K[1], SY) @ su2(K[2], SZ)
            Po = su2(K[0], SX) @ su2(-pm * K[1], SY) @ su2(K[2], SZ)
            pr = max(pr, float(np.abs(A - P).max()))
            pr_other = max(pr_other, float(np.abs(A - Po).max()))
        say(f"   zeta = (1 {'+' if pm > 0 else '-'} i)/4: lossless to {un:.1e}; cos(beat) = cx cy cz {'-' if pm > 0 else '+'} sx sy sz to {bt:.1e};")
        say(f"      equals the printed product form to {pr:.1e} (with the other sign on the middle factor: {pr_other:.2f});")
        say(f"      (added after run 1) equals sigma_y (printed product form) sigma_y, the two numbers relabeled, to {relabeled:.1e};")
        held[f"E0b_relabeled_{pm}"] = relabeled < 1e-12
        say(f"      with the printed extra factor 1/4 it misses losslessness by {quarter:.2f}")
        ok = ok and un < 1e-12 and bt < 1e-12 and quarter > 0.5
        held[f"E0b_product_{pm}"] = pr < 1e-12
    held["E0b"] = ok
    say(f"   E0b (lossless, the printed beat, the 1/4 a misprint): {'HELD' if ok else 'FAILED'};"
        f" the printed product form as printed: {'reproduced' if held['E0b_product_1'] and held['E0b_product_-1'] else 'NOT reproduced entry for entry (see the lines above)'};"
        f" up to the relabeling: {'reproduced' if held['E0b_relabeled_1'] and held['E0b_relabeled_-1'] else 'NOT reproduced'}")
    say()

    # ---- E0c
    say("E0c. The Weyl rule's packet speed: long waves, and the largest anywhere in its zone")
    vmax, vlong = 0.0, []
    for sign in (1, -1):
        f = lambda K, s=sign: beat_weyl(K, s)
        for n in DIRS.values():
            vlong.append(slope(f, 1e-3, n))
        for _ in range(40000):
            K = rng.uniform(-np.pi, np.pi, 3)
            if abs(K[0]) + abs(K[1]) > np.pi or abs(K[1]) + abs(K[2]) > np.pi or abs(K[0]) + abs(K[2]) > np.pi:
                continue
            if np.sin(beat_weyl(K, sign)) < 1e-3:
                continue
            vmax = max(vmax, float(np.linalg.norm(grad(f, K))))
    say(f"   long waves, three directions, both rules: {min(vlong):.6f} to {max(vlong):.6f} cube edges a tick")
    say(f"   largest packet speed met on 80,000 random wave numbers in the zone: {vmax:.4f} (root 3 = {R3:.4f})")
    ok = abs(min(vlong) - 1) < 1e-3 and abs(max(vlong) - 1) < 1e-3 and vmax <= R3 + 1e-6
    held["E0c"] = ok
    say(f"   E0c: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E0d
    say("E0d. The printed first-order speed of QCA light, 1 +- k / root 3 along (1,1,1), against its own exact beat")
    say("     (k is THEIR wave number = root 3 times radians a cube edge; speed in cube edges a tick)")
    coef = {}
    for sign, name in ((1, "A+"), (-1, "A-")):
        f = lambda K, s=sign: beat_qcal(K, s)
        row = []
        for kth in (0.02, 0.05, 0.1):
            v = slope(f, kth / R3, DIRS["xyz"])
            row.append((kth, v, (v - 1.0) / kth))
        coef[name] = row[0][2]
        say(f"   {name}: " + "; ".join(f"k = {k:.2f}: speed {v:.6f}, (speed - 1)/k = {c:+.4f}" for k, v, c in row))
    say(f"   printed coefficient 1/root 3 = {1 / R3:.4f} in size; computed {abs(coef['A+']):.4f} = 1/{1 / abs(coef['A+']):.2f}; printed/computed = {1 / R3 / abs(coef['A+']):.3f} (3 root 3 = {3 * R3:.3f})")
    gen = np.array([0.03, 0.05, 0.02])
    gform = []
    for sign in (1, -1):
        f = lambda K, s=sign: beat_qcal(K, s)
        gform.append(float(np.linalg.norm(grad(f, gen / R3, dk=1e-6))) - 1.0)
    shape = float(np.prod(gen) / (gen @ gen))
    say(f"   a general direction, their k = (0.03, 0.05, 0.02): |packet velocity| - 1 = {gform[0]:+.6f} (A+), {gform[1]:+.6f} (A-);")
    say(f"      kx ky kz / k^2 = {shape:.6f}: the ratio is {gform[0] / shape:+.3f} and {gform[1] / shape:+.3f} (printed: 3 in size; by hand 1/root 3 = {1 / R3:.3f})")
    z = []
    for n in (DIRS["x"], DIRS["xy"]):
        for sign in (1, -1):
            z.append(slope(lambda K, s=sign: beat_qcal(K, s), 0.1 / R3, n) - 1.0)
    say(f"   along a cube edge and a face diagonal at k = 0.1: speed - 1 = " + ", ".join(f"{v:+.2e}" for v in z) + " (no first-order term)")
    as_expected = abs(abs(coef["A+"]) - 1 / 9) < 2e-3 and coef["A+"] < 0 < coef["A-"]
    reproduced = abs(abs(coef["A+"]) - 1 / R3) < 0.05
    held["E0d"] = as_expected
    say(f"   the printed coefficient as printed: {'reproduced' if reproduced else 'NOT REPRODUCED'}; the form and the signs: {'reproduced' if coef['A+'] < 0 < coef['A-'] else 'not reproduced'}")
    say(f"   E0d (our hand expectation, 1 -+ k/9): {'HELD' if as_expected else 'FAILED'}")
    say()

    # ---- E1
    say("E1. Mlodinow and Brun's boson walk against QCA light, same wave number in radians a cube edge")
    res = {}
    for order in ("zyx", "xyz"):
        for sign in (1, -1):
            m = 0.0
            for _ in range(300):
                K = rng.uniform(-np.pi, np.pi, 3)
                U = mb_tick(K, order)
                m = max(m, abs(float(np.real(np.trace(U))) - (4.0 * d_half(K, sign) ** 2 - 1.0)))
            res[(order, sign)] = m
    for order, label in (("zyx", "as printed in the wave-number form (z, y, x)"), ("xyz", "as printed in the position form (x, y, z)")):
        say(f"   factors {label}: trace - (4 d^2 - 1) at most {res[(order, 1)]:.1e} with + sin sin sin, {res[(order, -1)]:.1e} with -")
    U = mb_tick(np.array([0.3, -0.7, 1.1]))
    say(f"   the tick is a real turn of a 3-arrow: largest imaginary part {np.abs(U.imag).max():.1e}, U U^T - 1 at most {np.abs(U @ U.T - np.eye(3)).max():.1e}")
    ok = min(res[("zyx", 1)], res[("zyx", -1)]) < 1e-12 and min(res[("xyz", 1)], res[("xyz", -1)]) < 1e-12
    held["E1"] = ok
    say(f"   E1: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E2
    say("E2. Mlodinow and Brun's moves in one tick (position form, factors x then y then z as printed)")
    Jm = {"x": JX, "y": JY, "z": JZ}
    P = {a: {1: (Jm[a] @ Jm[a] + Jm[a]) / 2, -1: (Jm[a] @ Jm[a] - Jm[a]) / 2, 0: np.eye(3) - Jm[a] @ Jm[a]} for a in "xyz"}
    kinds = {0: [], 1: [], 2: [], 3: []}
    for mv in itertools.product((-1, 0, 1), repeat=3):
        size = float(np.abs(P["x"][mv[0]] @ P["y"][mv[1]] @ P["z"][mv[2]]).max())
        if size > 1e-12:
            kinds[sum(1 for a in mv if a != 0)].append(mv)
    say(f"   staying put: {len(kinds[0])}; cube edges: {len(kinds[1])} {kinds[1]}; face diagonals: {len(kinds[2])}; long diagonals (1,1,1): {len(kinds[3])}")
    ok = (len(kinds[0]), len(kinds[1]), len(kinds[2]), len(kinds[3])) == (0, 2, 12, 8) and all(m[1] != 0 for m in kinds[1])
    held["E2"] = ok
    say(f"   E2: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E5 (before the tables, it ties their columns)
    say("E5. The tie between the two published families: cos(2 beat_SCN) = [cos(beat_A+) + cos(beat_A-)] / 2")
    m, mplane = 0.0, 0.0
    for _ in range(2000):
        K = rng.uniform(-np.pi / 2, np.pi / 2, 3)
        m = max(m, abs(np.cos(2 * beat_scn(K)) - 0.5 * (np.cos(beat_qcal(K, 1)) + np.cos(beat_qcal(K, -1)))))
        Kp = K.copy()
        Kp[rng.integers(3)] = 0.0
        mplane = max(mplane, abs(beat_scn(Kp) - 0.5 * beat_qcal(Kp, 1)), abs(beat_scn(Kp) - 0.5 * beat_qcal(Kp, -1)))
    say(f"   2,000 random wave numbers: the two sides differ by at most {m:.1e}")
    say(f"   in a coordinate plane: beat_SCN - beat_QCAL / 2 at most {mplane:.1e}")
    ok = m < 1e-12 and mplane < 1e-7
    held["E5"] = ok
    say(f"   E5: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- the tables
    pub = {"SCN (cube edges, 12 numbers)": (beat_scn, 0.5),
           "QCA light A+ (hops (1,1,1))": (lambda K: beat_qcal(K, 1), 1.0),
           "QCA light A- (hops (1,1,1))": (lambda K: beat_qcal(K, -1), 1.0)}
    ours = {}
    for kind in ("cube", "face", "body", "box"):
        Hk, _ = aw.steps(kind)
        Sk, _, _ = aw.node(Hk)
        ours[kind] = (Hk, Sk, float(np.linalg.norm(Hk[0])) / 2.0)

    say("TABLE. Packet speed in cube edges a tick (in brackets: as a fraction of the rule's own long-wave speed)")
    say("       wave lengths in cube edges; 6.928 = 4 root 3, her winding's advance")
    table = {}
    for dname, n in DIRS.items():
        say(f"   along {dname}:")
        say("      " + "rule".ljust(30) + "".join(f"{lam:>15.3f}" for lam in LAMS))
        for name, (f, v0) in pub.items():
            vs = [slope(f, 2 * np.pi / lam, n) for lam in LAMS]
            table[(name, dname)] = vs
            say("      " + name.ljust(30) + "".join(f"{v:>+8.4f}({v / v0:>+5.2f})" for v in vs))
        for kind, (Hk, Sk, v0) in ours.items():
            vs = [aw.followed_group_speed(Hk, Sk, (2 * np.pi / lam) * n) for lam in LAMS]
            table[(kind, dname)] = vs
            say("      " + f"ours, {kind} web".ljust(30) + "".join(f"{v:>+8.4f}({v / v0:>+5.2f})" for v in vs))
    say()

    # ---- E3
    say("E3. At 4 root 3 the published rules go forward in all three directions")
    last = {k: v[-1] for k, v in table.items()}
    a_p, a_m = last[("QCA light A+ (hops (1,1,1))", "xyz")], last[("QCA light A- (hops (1,1,1))", "xyz")]
    s_d, s_x = last[("SCN (cube edges, 12 numbers)", "xyz")], last[("SCN (cube edges, 12 numbers)", "x")]
    q_x = last[("QCA light A+ (hops (1,1,1))", "x")]
    say(f"   QCA light along (1,1,1): {a_p:.4f} (A+), {a_m:.4f} (A-); along a cube edge {q_x:.6f}")
    say(f"   SCN along (1,1,1): {s_d:.4f}; along a cube edge {s_x:.6f}")
    allfwd = all(last[(name, d)] > 0 for name in pub for d in DIRS)
    ok = allfwd and abs(a_p - 0.775) < 2e-3 and abs(a_m - 1.135) < 2e-3 and abs(s_d - 0.480) < 2e-3 and abs(q_x - 1) < 1e-6 and abs(s_x - 0.5) < 1e-6
    held["E3"] = ok
    say(f"   E3: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E4
    say("E4. Where the published rules stall (first wave number at which the packet speed is zero), inside each zone")
    zone = {"SCN (cube edges, 12 numbers)": {"x": np.pi, "xy": np.pi * np.sqrt(2), "xyz": np.pi * R3},
            "QCA light A+ (hops (1,1,1))": {"x": np.pi, "xy": np.pi / np.sqrt(2), "xyz": np.pi * R3 / 2},
            "QCA light A- (hops (1,1,1))": {"x": np.pi, "xy": np.pi / np.sqrt(2), "xyz": np.pi * R3 / 2}}
    stalls = {}
    for name, (f, _) in pub.items():
        for dname, n in DIRS.items():
            kz = zone[name][dname]
            ks = stall_of(f, n, kz * (1 + 1e-9) if name.startswith("SCN") and dname == "xyz" else kz)
            stalls[(name, dname)] = ks
            edge = 2 * np.pi / kz
            say(f"   {name:<30} along {dname:<3}: " + (f"stalls at a wave of {2 * np.pi / ks:.4f} cube edges" if ks else "no stall") + f" (zone edge at {edge:.4f})")
    say("   (for SCN the scan along (1,1,1) runs over its whole zone; the published 'physical' half ends at 4/root 3)")
    f_ap = pub["QCA light A+ (hops (1,1,1))"][0]
    v_edge = slope(f_ap, np.pi * R3 / 2 - 1e-4, DIRS["xyz"], dk=1e-6)
    say(f"   QCA light A+ along (1,1,1), just inside its zone edge (4/root 3 = {4 / R3:.4f}): packet speed {v_edge:+.5f}")
    s_scn = stalls[("SCN (cube edges, 12 numbers)", "xyz")]
    ok = (s_scn is not None and abs(2 * np.pi / s_scn - 4 / R3) < 2e-3 and abs(v_edge) < 1e-3
          and stalls[("QCA light A- (hops (1,1,1))", "xyz")] is None
          and all(stalls[(name, d)] is None for name in pub for d in ("x", "xy")))
    held["E4"] = ok
    say(f"   E4: {'HELD' if ok else 'FAILED'}")
    say()

    # ---- E6
    say("E6. Where OUR rule stalls, web by web (the pair followed from long waves down to a wave of 2 cube edges)")
    our_stall = {}
    for kind, (Hk, Sk, v0) in ours.items():
        link = 2 * v0
        for dname, n in DIRS.items():
            fo = Follower(Hk, Sk, n)
            fo.to(np.pi)
            ks = first_stall(fo.track)
            our_stall[(kind, dname)] = ks
            reach = 2 * np.pi / fo.k
            if ks:
                txt = f"stalls at a wave of {2 * np.pi / ks:.4f} cube edges = {2 * np.pi / ks / link:.3f} links"
            else:
                txt = "no stall"
            say(f"   ours, {kind:<4} web (link {link:.3f}) along {dname:<3}: {txt}; followed down to {reach:.3f} cube edges"
                + (" (the pair could not be followed further)" if fo.lost else "") + f", least likeness {fo.least:.4f}")
    b = our_stall[("box", "xyz")]
    c = our_stall[("cube", "xyz")]
    ok_known = b is not None and abs(2 * np.pi / b - 7.008) < 5e-3 and c is not None and abs(2 * np.pi / c - 4 / R3) < 5e-3
    guess = []
    for kind in ("face", "body"):
        ks = our_stall[(kind, "xyz")]
        if ks:
            guess.append(2.0 <= 2 * np.pi / ks / (2 * ours[kind][2]) <= 3.0)
    held["E6"] = ok_known
    held["E6_guess"] = bool(guess) and all(guess)
    say(f"   E6 (box 7.008, cube 2.309): {'HELD' if ok_known else 'FAILED'}; the guess for the face and body webs (2 to 3 links): "
        + ("HELD" if held["E6_guess"] else "FAILED or does not apply (see the lines above)"))
    say()

    # ---- E7
    say("E7. How the slowing starts along (1,1,1): power = log2 of [slowing at wave number 0.2] / [slowing at 0.1]")
    pw = {}
    for name, (f, v0) in pub.items():
        a, b2 = slope(f, 0.1, DIRS["xyz"]) - v0, slope(f, 0.2, DIRS["xyz"]) - v0
        pw[name] = float(np.log2(abs(b2 / a)))
        say(f"   {name:<30}: speed - long-wave speed = {a:+.3e} at 0.1, {b2:+.3e} at 0.2: power {pw[name]:.2f}")
    for kind, (Hk, Sk, v0) in ours.items():
        a = aw.followed_group_speed(Hk, Sk, 0.1 * DIRS["xyz"]) - v0
        b2 = aw.followed_group_speed(Hk, Sk, 0.2 * DIRS["xyz"]) - v0
        pw[kind] = float(np.log2(abs(b2 / a)))
        say(f"   {'ours, ' + kind + ' web':<30}: speed - long-wave speed = {a:+.3e} at 0.1, {b2:+.3e} at 0.2: power {pw[kind]:.2f}")
    ok = (abs(pw["QCA light A+ (hops (1,1,1))"] - 1) < 0.15 and abs(pw["QCA light A- (hops (1,1,1))"] - 1) < 0.15
          and abs(pw["SCN (cube edges, 12 numbers)"] - 2) < 0.1 and all(abs(pw[k] - 2) < 0.1 for k in ours))
    held["E7"] = ok
    say(f"   E7: {'HELD' if ok else 'FAILED'}")
    say()

    say("SUMMARY: " + ", ".join(f"{k} {'held' if v else 'FAILED'}" for k, v in held.items() if not k.startswith("E0b_"))
        + "; E0b's last clause (the product form entry for entry) "
        + ("held" if held["E0b_product_1"] and held["E0b_product_-1"] else "FAILED as written (it holds up to a relabeling of the two numbers)"))

    os.makedirs(OUT_DIR, exist_ok=True)
    n = 1
    while os.path.exists(os.path.join(OUT_DIR, f"neighbors_discrete_light_look_run{n}.txt")):
        n += 1
    path = os.path.join(OUT_DIR, f"neighbors_discrete_light_look_run{n}.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(LINES) + "\n")
    print("saved", path)


if __name__ == "__main__":
    sys.exit(main())
