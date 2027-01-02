"""Sandbox look, 29 December 2026 (UTC): test 11 of the energy ledger brief, as a look.

Brief: docs/design/energy_ledger_brief_2026-12-29.md, section 9, test 11 ("three targets, one layout,
and two of them need no ruler"). Nothing here is registered; a look can kill but not crown.

THE OBJECTS (all "ours", built from her words; her words are in sandbox/NOTEBOOK.md, 28 and 29 December)

* The ring of the proton's kind: five corners (three folds and two wide bends) joined by stretches of
  tight spiral, closing as tape, as sandbox/tape_rings_look.py counts them: rings made of stretches of
  one hand between corners, so none with a zigzag (the outside review of 30 December found such rings
  at 8 and 10 tight turns). Sizes read: 4, 10, 16 and 22 tight turns, and in run 3 also 28 and 34 (under
  six coils); nothing at 7 coils or more is touched.
* Weight: spread evenly along the tape (all of it coil; the quarks' own few parts are left out). The
  middle of a ring is then the average place of its tape.
* Three ways of placing the three quarks' charges:
    F  at the three folds (her words of 29 December: "where possible, the fold will occur on the
       twisted coil segment");
    S  each on one of the five stretches between corners, spread evenly along it (its squared distance
       is taken along whole steps and its 1/distance between the middles of steps; over whole steps (b)
       moves by up to 14.6 percent: sandbox/review_recheck_look.py);
    H  free to hop over the whole ring, each alike (her leaning of 29 December).
* A "version" is which of the three places holds the odd quark (the down in a proton, the up in a
  neutron). The same version is used for both unless said.

THE NUMBERS (pure shape: no ruler, no weight)

  rho  the proton's charge radius over the tape's length.  r_p^2 = (2/3)(like + like) - (1/3) odd,
       each term the average squared distance of that quark from the middle.
  (a)  the neutron's charge spread over the square of the proton's radius.
       Measured -0.1155 / 0.8407^2 = -0.163 +- 0.002 if the places of the charges are the whole of it;
       +0.016 +- 0.002 if Foldy's term (from the neutron's magnetic moment, -0.1266 fm^2) is taken off
       first. Which reading is right is a published argument (general knowledge, to verify), so both
       are shown.
  (b)  the charge part of the neutron's lead, by pairs, times the proton's radius, in units of
       alpha h-bar c. With the same version for both it is rho-free: r_p / (3 x distance of the like
       pair). The rule needs 0.70 (1.20 MeV); published values 0.34 to 0.76 at their centers.

EXPECTATIONS, written before run 1 (sizes 4, 10 and 16)

  S1 (exact) If every version counts equally, or the three hop alike over the whole ring, the three
     quarks have the same average and the neutron's spread from places is zero: (a) = 0 on every ring.
  S2 (exact bound, new today) The charge radius can be larger than the farthest charge, because the
     odd quark's charge has the other sign: r_p is at most 2/sqrt(3) times the farthest distance, so
     at most 0.2887 of the tape's length, where K9 of sandbox/curl_each_look.py used a quarter
     (0.25). Expect no ring and version above 0.2887; by hand I expect the largest between 0.17 and
     0.24, so none above the quarter either.
  S3 With the like pair on the two folds farthest apart (where like charges would go if nothing but
     electricity placed them), (a) is negative on more than half of the rings: the sign comes out
     right.
  S4 No ring, placement and version gives (a) within a tenth of -0.163 together with (b) at 0.70 or
     more. (From the plain reading: the two want the like pair far out and close together.)
  S5 The pull that the largest rho allows, if all a proton's weight past its quarks is coil at rest:
     between 0.19 and 0.27 GeV for each fm; the bound of S2 makes it at most 0.32, where the record
     says 0.28.

THE HELD-OUT SIZE (rule 14, in a look's small way). Run 1 reads sizes 4, 10 and 16. Before size 22 is
read, a line for it is written below from those three, and run 2 reads it.

  Written 29 December 2026 after run 1, before run 2:
  size 22: 2 to 8 different shapes; the largest rho at the folds 0.14 to 0.17; the tape's own average
  distance 0.10 to 0.12 of its length; the largest (b) of any placement 0.65 to 0.95 (it has risen
  0.50, 0.57, 0.70 with size, so the rule's 0.70 is probably reached by some placement at this
  size); placements within a tenth of (a) = -0.163 with (b) at 0.70 or more: none to three. No line
  for the sign of (a) with the like pair farthest apart: run 1 gave 1 of 1, 0 of 4, 2 of 3.

ADDED AFTER RUN 1 (no expectation written for it): the list of the placements nearest both targets at
once, and how many would be near both by chance. Run 1 failed S2 (second half), S3 and S5 as written;
the expectations above are left as they were.

RUN 2 (size 22 added). The held-out line: 10 shapes where 2 to 8 was written (missed); the other four
parts came inside their ranges (0.157; 0.106 to 0.114; 0.714; one). With size 22 in, S4 fails as
written: one placement is within a tenth of (a) with (b) at 0.70 or more.

ADDED AFTER RUN 2 (no expectation for the table itself): the five placements with (b) at 0.70 or more
are one family: the like pair on the ring's shortest stretch and the stretch beside it, the odd
quark on the stretch on the other side. A table of that family by size, and the stretch lengths of
every shape. Two more sizes, 28 and 34 tight turns (under six coils), with this line first:

  Written 29 December 2026 after run 2, before run 3, for sizes 28 and 34 each:
  the tape's own average distance 0.10 to 0.12 of its length; the largest rho at the folds 0.14 to
  0.17; the family's largest (b) 0.70 to 0.78; the family's (a), where its (b) is 0.68 or more,
  between -0.21 and -0.12. Over sizes 28 and 34 together, placements within a tenth of both targets:
  one to eight.

RUN 3 (sizes 28 and 34 added). Against the line: the tape's own 0.107 to 0.115 (inside); the largest
rho at the folds 0.150 and 0.156 (inside); the family's largest (b) 0.803 and 0.805 (missed, above);
the family's (a) -0.163 at 28 (inside) and -0.180 to -0.097 at 34 (missed); one placement within a
tenth of both (inside). With the line for size 22, seven of ten parts inside.
Over all six sizes: S1 held; S2's bound held and its guess failed (largest 0.161); S3 failed (12 of
39); S4 failed (5 found); S5 failed as written (0.178). The summary is in sandbox/LOG.md and in the
brief, section 9, "Test 11, run as a look".

Run:  python sandbox/shape_numbers_look.py            (sizes 4, 10, 16)
      python sandbox/shape_numbers_look.py 22         (adds size 22)
      python sandbox/shape_numbers_look.py 22 28 34   (adds 28 and 34; about a minute)
Output is printed; kept copies are sandbox/out/shape_numbers_look_run1.txt to _run3.txt (local).
"""
from __future__ import annotations

import collections
import itertools
import math
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import curl_each_look as K  # noqa: E402  (measured values and the page's rule, one home)
import tape_rings_look as R  # noqa: E402  (the lattice, the turns, the tape's closing rule)

STEP2 = 6  # squared length of a step
A_PLAIN = K.R2_N / K.R_P**2
FOLDY = 1.5 * K.MU_N * (K.HBARC / K.MN) ** 2
A_FOLDY = (K.R2_N - FOLDY) / K.R_P**2
A_ERR = 0.0017 / K.R_P**2
B_NEED = None  # set in main from the ledger


def held(name, ok):
    print(f"  {name}: {'HELD' if ok else 'FAILED'}")
    return ok


# ----------------------------------------------------------------------------- the rings
def _chains(v0, k, cap):
    """k segments from step v0 (a stretch of tight turns of one hand, then one bend), depth first.

    Yields (end point, next step, net tight, net loose, folds, segments, tight turns used).
    A ring that closes as tape has net tight and net loose both zero, so neither hand can use more
    than half of cap.
    """
    half = cap // 2

    def go(d, v, s_t, s_l, nf, par, pos, neg, left):
        if left == 0:
            yield d, v, s_t, s_l, nf, par, pos + neg
            return
        for a in range(cap - pos - neg + 1):
            for h in (1,) if a == 0 else (1, -1):
                if (h > 0 and pos + a > half) or (h < 0 and neg + a > half):
                    continue
                if a:
                    r = R._TIGHT[(v, h)]
                    d1 = R.add(d, R._disp(r, v, a))
                    v1 = R._P[r][a % 3][v]
                else:
                    d1, v1 = d, v
                e = R.add(d1, v1)
                for b, kd, hb in R._BEND[v1]:
                    yield from go(
                        e, R.T[b][v1], s_t + h * a, s_l + hb, nf + (kd == "f"), par + ((a * h, b, kd),),
                        pos + (a if h > 0 else 0), neg + (a if h < 0 else 0), left - 1,
                    )

    yield from go((0, 0, 0), v0, 0, 0, 0, (), 0, 0, k)


def five_corner_rings(cap):
    """Every five-cornered ring made of stretches of one hand between corners (none with a zigzag) that
    closes as tape, with at most cap tight turns, as lists of segments."""
    u = (2, 1, 1)
    second = collections.defaultdict(list)
    for w in R.V:
        for d, v, s_t, s_l, nf, par, used in _chains(w, 2, cap):
            if v == u:
                second[(w, d, s_t, s_l)].append((nf, par, used))
    out = []
    for d, v, s_t, s_l, nf, par, used in _chains(u, 3, cap):
        for nf2, par2, used2 in second.get((v, (-d[0], -d[1], -d[2]), -s_t, -s_l), ()):
            if used + used2 > cap:
                continue
            full = par + par2
            steps = R._expand(u, [(a, b) for a, b, _ in full])
            if R._simple(steps):
                out.append((full, steps))
    return out


# ----------------------------------------------------------------------------- one ring's numbers
class Ring:
    def __init__(self, full, steps):
        n = len(steps)
        self.n = n
        self.tight = sum(abs(a) for a, _, _ in full)
        pts = [(0, 0, 0)]
        for v in steps:
            pts.append(R.add(pts[-1], v))
        assert pts[-1] == (0, 0, 0)
        pts = pts[:-1]
        mids = [(p[0] + v[0] / 2, p[1] + v[1] / 2, p[2] + v[2] / 2) for p, v in zip(pts, steps)]
        c = tuple(sum(m[i] for m in mids) / n for i in range(3))
        self.pts = [(p[0] - c[0], p[1] - c[1], p[2] - c[2]) for p in pts]
        self.mids = [(m[0] - c[0], m[1] - c[1], m[2] - c[2]) for m in mids]
        self.length = n * math.sqrt(STEP2)
        # the corner after segment j is the point after its last step
        self.corners, self.stretches = [], []
        i = 0
        for a, _b, kd in full:
            a = abs(a)
            self.stretches.append(list(range(i, i + a + 1)))
            i += a + 1
            self.corners.append((i % n, kd))
        assert i == n
        self.folds = [self.pts[j] for j, kd in self.corners if kd == "f"]
        self.wides = [self.pts[j] for j, kd in self.corners if kd == "l"]
        # average squared distance of the tape from the middle (exact for straight steps)
        self.ring_r2 = sum(_n2(m) + STEP2 / 12 for m in self.mids) / n
        self.far = max(math.sqrt(_n2(p)) for p in self.pts)

    def key(self):
        d2 = sorted(round(_n2(_sub(p, q)) * 4) for p, q in itertools.combinations(self.pts, 2))
        f = sorted(round(_n2(p) * 4 * self.n * self.n) for p in self.folds)
        w = sorted(round(_n2(p) * 4 * self.n * self.n) for p in self.wides)
        s = sorted(len(x) for x in self.stretches)
        return (self.n, tuple(d2), tuple(f), tuple(w), tuple(s))


def _n2(p):
    return p[0] * p[0] + p[1] * p[1] + p[2] * p[2]


def _sub(p, q):
    return (p[0] - q[0], p[1] - q[1], p[2] - q[2])


def _dist(p, q):
    return math.sqrt(_n2(_sub(p, q)))


def versions(r2, inv):
    """For three places with average squared distances r2[i] and average inverse distances inv[i][j].

    Returns one row for each version (the odd quark at place i):
    (i, r_p squared, r_n squared, pair energy of the proton, of the neutron), energies in units of
    alpha h-bar c over the lattice unit.
    """
    rows = []
    for i in range(3):
        j, k = [x for x in range(3) if x != i]
        rp2 = (2 / 3) * (r2[j] + r2[k]) - (1 / 3) * r2[i]
        rn2 = (2 / 3) * r2[i] - (1 / 3) * (r2[j] + r2[k])
        cross = inv[i][j] + inv[i][k]
        ep = (4 / 9) * inv[j][k] - (2 / 9) * cross
        en = (1 / 9) * inv[j][k] - (2 / 9) * cross
        rows.append((i, rp2, rn2, ep, en))
    return rows


def read_versions(rows, length):
    """(a), (b) and rho for each version alone; None where the proton's radius squared is not positive."""
    out = []
    for i, rp2, rn2, ep, en in rows:
        if rp2 <= 0:
            out.append(None)
            continue
        rp = math.sqrt(rp2)
        out.append((rn2 / rp2, (ep - en) * rp, rp / length))
    return out


def place_folds(ring):
    f = ring.folds
    r2 = [_n2(p) for p in f]
    inv = [[0.0 if i == j else 1 / _dist(f[i], f[j]) for j in range(3)] for i in range(3)]
    return r2, inv


def place_stretches(ring, trio):
    sets = [[ring.mids[i] for i in ring.stretches[s]] for s in trio]
    r2 = [sum(_n2(m) + STEP2 / 12 for m in st) / len(st) for st in sets]
    inv = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i != j:
                inv[i][j] = sum(1 / _dist(p, q) for p in sets[i] for q in sets[j]) / (len(sets[i]) * len(sets[j]))
    return r2, inv


# ----------------------------------------------------------------------------- the look
def look(cap_sizes, weight_coil):
    ok_s1 = ok_s2 = True
    biggest_rho = 0.0
    biggest_any = 0.0
    sign_right = sign_all = 0
    joint = []
    nearest_plain = (9.0, None)
    nearest_foldy = (9.0, None)
    best_b = (0.0, None)
    per_size = {}
    family = {}
    cap = max(cap_sizes)
    found = five_corner_rings(cap)
    rings = {}
    walks = collections.Counter()
    for full, steps in found:
        rg = Ring(full, steps)
        if len(rg.folds) != 3 or len(rg.wides) != 2:
            print("  a ring without three folds and two wide bends:", [(a, kd) for a, _, kd in full])
            continue
        walks[rg.tight] += 1
        rings.setdefault(rg.key(), rg)
    by_size = collections.defaultdict(list)
    for rg in rings.values():
        by_size[rg.tight].append(rg)
    print(f"\nFive-cornered rings closing as tape, up to {cap} tight turns")
    for t in sorted(by_size):
        print(f"  {t:2d} tight turns ({t + 5} steps): {walks[t]} walks found, {len(by_size[t])} different shapes")
    extra = sorted(set(by_size) - set(cap_sizes))
    if extra:
        print("  sizes not asked for and left unread:", extra)

    small = min(by_size)
    eg = by_size[small][0]
    print(f"\n  One ring of the smallest size, read from its points (middle at 0; lengths in lattice units, a step is {math.sqrt(STEP2):.3f}):")
    for j, p in enumerate(eg.pts):
        tag = dict(eg.corners).get(j)
        print(f"    point {j}: ({p[0]:+.2f}, {p[1]:+.2f}, {p[2]:+.2f})  {_n2(p) ** 0.5:.2f} from the middle" + ("  <- fold" if tag == "f" else "  <- wide bend" if tag == "l" else ""))

    for t in cap_sizes:
        rs = by_size.get(t, [])
        if not rs:
            print(f"\nSIZE {t}: no rings")
            continue
        print(f"\nSIZE {t} tight turns: {len(rs)} shapes")
        ring_rho = [math.sqrt(r.ring_r2) / r.length for r in rs]
        far = [r.far / r.length for r in rs]
        print(f"  the tape itself: average distance from the middle over its length {min(ring_rho):.3f} to {max(ring_rho):.3f} (a circle: 0.159);")
        print(f"    its farthest point {min(far):.3f} to {max(far):.3f} of its length (bound 0.250)")

        # --- F: at the folds
        a_all, b_all, rho_all = [], [], []
        a_far, b_far, rho_far = [], [], []
        a_low, b_low = [], []
        eq_b, eq_rho = [], []
        for r in rs:
            r2, inv = place_folds(r)
            rows = versions(r2, inv)
            got = read_versions(rows, r.length)
            # S1: all versions equal
            mean_rn2 = sum(row[2] for row in rows) / 3
            ok_s1 = ok_s1 and abs(mean_rn2) < 1e-9
            mean_rp2 = sum(r2) / 3
            eq_rho.append(math.sqrt(mean_rp2) / r.length)
            eq_b.append(math.sqrt(mean_rp2) * sum(inv[j][k] for j, k in ((1, 2), (0, 2), (0, 1))) / 9)
            for vi, g in enumerate(got):
                if g:
                    a_all.append(g[0]); b_all.append(g[1]); rho_all.append(g[2])
                    joint.append((g[0], g[1], g[2], "F", t, f"shape {rs.index(r)}, odd quark at the {['first', 'second', 'third'][vi]} fold"))
            # like pair on the two folds farthest apart
            like_inv = {0: inv[1][2], 1: inv[0][2], 2: inv[0][1]}  # odd quark at i: the like pair is the other two
            i_far = min(range(3), key=lambda i: like_inv[i])
            if got[i_far]:
                a_far.append(got[i_far][0]); b_far.append(got[i_far][1]); rho_far.append(got[i_far][2])
            # lowest electric energy for each of the two, separately
            ip = min(rows, key=lambda row: row[3])
            in_ = min(rows, key=lambda row: row[4])
            if ip[1] > 0:
                a_low.append(in_[2] / ip[1])
                b_low.append((ip[3] - in_[4]) * math.sqrt(ip[1]))
        print("  F, charges at the three folds:")
        print(f"    each version alone ({len(a_all)} of {3 * len(rs)} with a positive radius squared): (a) from {min(a_all):+.3f} to {max(a_all):+.3f}; (b) from {min(b_all):.3f} to {max(b_all):.3f}; rho from {min(rho_all):.3f} to {max(rho_all):.3f}")
        print(f"    every version counted equally: (a) = 0 on every ring; rho {min(eq_rho):.3f} to {max(eq_rho):.3f}; (b) {min(eq_b):.3f} to {max(eq_b):.3f}")
        neg = sum(1 for x in a_far if x < 0)
        print(f"    like pair on the two folds farthest apart: (a) negative on {neg} of {len(a_far)} rings; (a) median {statistics.median(a_far):+.3f}, from {min(a_far):+.3f} to {max(a_far):+.3f}; (b) median {statistics.median(b_far):.3f}, largest {max(b_far):.3f}")
        print(f"    each of the two taking its own lowest electric energy: (a) median {statistics.median(a_low):+.3f}, from {min(a_low):+.3f} to {max(a_low):+.3f}; (b) median {statistics.median(b_low):.3f}, from {min(b_low):.3f} to {max(b_low):.3f}")
        sign_right += neg
        sign_all += len(a_far)
        biggest_rho = max(biggest_rho, max(rho_all))

        # --- S: on three of the five stretches
        a_s, b_s, rho_s = [], [], []
        fam = []
        for r in rs:
            ls = [len(x) for x in r.stretches]
            short = [s for s in range(5) if ls[s] == min(ls)]
            for trio in itertools.combinations(range(5), 3):
                r2, inv = place_stretches(r, trio)
                rows = versions(r2, inv)
                ok_s1 = ok_s1 and abs(sum(row[2] for row in rows)) < 1e-9
                for vi, g in enumerate(read_versions(rows, r.length)):
                    if g:
                        a_s.append(g[0]); b_s.append(g[1]); rho_s.append(g[2])
                        lens = [len(r.stretches[s]) for s in trio]
                        joint.append((g[0], g[1], g[2], "S", t, f"shape {rs.index(r)}, stretches {trio} of {lens} steps (all five: {[len(x) for x in r.stretches]}), odd quark on the {['first', 'second', 'third'][vi]}"))
                        if any(set(trio) == {(s - 1) % 5, s, (s + 1) % 5} and trio[vi] != s for s in short):
                            fam.append(g)
        print(f"  S, each charge spread along one of the five stretches ({len(a_s)} placements and versions):")
        print(f"    (a) from {min(a_s):+.3f} to {max(a_s):+.3f}; (b) from {min(b_s):.3f} to {max(b_s):.3f}; rho from {min(rho_s):.3f} to {max(rho_s):.3f}")

        shapes_txt = collections.Counter(tuple(sorted(len(x) for x in r.stretches)) for r in rs)
        print("    stretch lengths in steps, by shape: " + "; ".join(f"{list(k)} x{v}" for k, v in sorted(shapes_txt.items())))
        if fam:
            hi = [g for g in fam if g[1] >= 0.68]
            print(f"    the family (like pair on the shortest stretch and one neighbor, odd quark on the other neighbor), {len(fam)} placements:")
            print(f"      (a) from {min(g[0] for g in fam):+.3f} to {max(g[0] for g in fam):+.3f}; (b) from {min(g[1] for g in fam):.3f} to {max(g[1] for g in fam):.3f}; rho from {min(g[2] for g in fam):.3f} to {max(g[2] for g in fam):.3f}"
                  + (f"; where (b) is 0.68 or more ({len(hi)}): (a) from {min(g[0] for g in hi):+.3f} to {max(g[0] for g in hi):+.3f}" if hi else "; none with (b) at 0.68 or more"))
        family[t] = fam

        # --- H: hopping alike over the whole ring
        print(f"  H, all three hopping alike over the whole ring: (a) = 0 exactly; rho {min(ring_rho):.3f} to {max(ring_rho):.3f};")
        print("    (b) has no value without a width for the curl (two charges on one line: the sum grows without limit)")
        biggest_any = max(biggest_any, max(rho_all), max(rho_s), max(ring_rho))
        ok_s2 = ok_s2 and max(max(rho_all), max(rho_s)) <= 1 / (2 * math.sqrt(3)) + 1e-12
        per_size[t] = dict(
            shapes=len(rs), rho_fold_max=max(rho_all), rho_fold_med=statistics.median(rho_all), rho_any_max=max(max(rho_all), max(rho_s)),
            a_far_med=statistics.median(a_far), neg_share=neg / len(a_far), b_max=max(max(b_all), max(b_s)),
        )

    # ---------------------------------------------------------------- targets
    print("\nAGAINST THE TARGETS (every size read, placements F and S, each version alone)")
    print(f"  (a) measured: {A_PLAIN:+.4f} +- {A_ERR:.4f} read plainly; {A_FOLDY:+.4f} with Foldy's term ({FOLDY:+.4f} fm^2) taken off first")
    print(f"  (b) needed by the rule: {B_NEED:.3f}")
    n = len(joint)
    for label, target in (("plain", A_PLAIN), ("Foldy's term off", A_FOLDY)):
        within_err = [x for x in joint if abs(x[0] - target) <= A_ERR]
        within_tenth = [x for x in joint if abs(x[0] - target) <= abs(A_PLAIN) / 10]
        near = min(joint, key=lambda x: abs(x[0] - target))
        print(f"  (a), {label}: {len(within_err)} of {n} inside the measured range, {len(within_tenth)} within {abs(A_PLAIN) / 10:.3f}; nearest {near[0]:+.4f} (placement {near[3]}, size {near[4]}, its (b) {near[1]:.3f})")
        if within_tenth:
            bs = [x[1] for x in within_tenth]
            print(f"      of those within {abs(A_PLAIN) / 10:.3f}: (b) from {min(bs):.3f} to {max(bs):.3f}, median {statistics.median(bs):.3f}; with (b) at {B_NEED:.2f} or more: {sum(1 for b in bs if b >= B_NEED)}")
        if label == "plain":
            both_plain = [x for x in within_tenth if x[1] >= B_NEED]
    big_b = [x for x in joint if x[1] >= B_NEED]
    print(f"  (b) at {B_NEED:.2f} or more: {len(big_b)} of {n}" + (f"; their (a) from {min(x[0] for x in big_b):+.3f} to {max(x[0] for x in big_b):+.3f}" if big_b else ""))
    lo_pub, hi_pub = 0.58 * K.R_P / K.AHC, 1.30 * K.R_P / K.AHC
    pub = [x for x in joint if lo_pub <= x[1] <= hi_pub]
    print(f"  (b) inside the published central values (0.58 to 1.30 MeV, which is {lo_pub:.3f} to {hi_pub:.3f}): {len(pub)} of {n}")

    # added after run 1: the placements nearest both targets at once, and the count chance would give
    tol_a, tol_b = abs(A_PLAIN) / 10, B_NEED / 10
    near_a = [x for x in joint if abs(x[0] - A_PLAIN) <= tol_a]
    near_b = [x for x in joint if abs(x[1] - B_NEED) <= tol_b]
    near_both = [x for x in near_a if abs(x[1] - B_NEED) <= tol_b]
    print(f"\n  Near both at once (within a tenth of each: (a) -0.163 +- {tol_a:.3f}, (b) {B_NEED:.3f} +- {tol_b:.3f}):")
    print(f"    near (a): {len(near_a)} of {n}; near (b): {len(near_b)} of {n}; near both: {len(near_both)}; if the two were unrelated: {len(near_a) * len(near_b) / n:.1f}")
    ranked = sorted(joint, key=lambda x: max(abs(x[0] - A_PLAIN) / tol_a, abs(x[1] - B_NEED) / tol_b))
    for x in ranked[:5]:
        print(f"    (a) {x[0]:+.4f}, (b) {x[1]:.3f}, rho {x[2]:.3f}: placement {x[3]}, size {x[4]}, {x[5]}")
    near_af = [x for x in joint if abs(x[0] - A_FOLDY) <= tol_a]
    near_bothf = [x for x in near_af if abs(x[1] - B_NEED) <= tol_b]
    print(f"    with Foldy's term off: near (a) {len(near_af)}; near both {len(near_bothf)}; if unrelated {len(near_af) * len(near_b) / n:.1f}")

    late = [x for x in joint if x[4] in (28, 34)]
    if late:
        lb = [x for x in late if abs(x[0] - A_PLAIN) <= tol_a and abs(x[1] - B_NEED) <= tol_b]
        la = [x for x in late if abs(x[0] - A_PLAIN) <= tol_a]
        lbb = [x for x in late if abs(x[1] - B_NEED) <= tol_b]
        print(f"    sizes 28 and 34 alone: near (a) {len(la)} of {len(late)}; near (b) {len(lbb)}; near both {len(lb)}; if unrelated {len(la) * len(lbb) / len(late):.1f}")

    # ---------------------------------------------------------------- the ruler
    print("\nWITH A RULER (test 12's arithmetic, on the shapes read)")
    print(f"  a proton's weight past its quarks and its ball: {weight_coil:.1f} MeV. If all of it is coil at rest along the tape,")
    print("  the pull is that weight over the tape's length, and the tape's length is 0.8407 fm over rho.")
    for label, rho in (("largest rho at the folds", biggest_rho), ("largest rho of any placement read", biggest_any), ("the exact bound, 1/(2 sqrt 3)", 1 / (2 * math.sqrt(3))), ("the quarter used in K9", 0.25)):
        pull = weight_coil * rho / K.R_P
        print(f"    {label}: rho {rho:.4f} -> tape {K.R_P / rho:.2f} fm, pull {pull / 1000:.3f} GeV for each fm ({pull / 2000:.3f} if half the weight is swing)")
    print("  published pull: 0.79 to 1.00 GeV for each fm (one strand); a ring's two strands would each carry half.")
    for t_pub in K.TENSIONS:
        tape = weight_coil / t_pub
        print(f"    at {t_pub / 1000:.2f}: tape {tape:.2f} fm -> largest charge radius {tape / (2 * math.sqrt(3)):.3f} fm by the bound (short {K.R_P / (tape / (2 * math.sqrt(3))):.2f} times); two strands {2 * tape / (2 * math.sqrt(3)):.3f} (short {K.R_P / (2 * tape / (2 * math.sqrt(3))):.2f})")

    # ---------------------------------------------------------------- expectations
    print("\nEXPECTATIONS")
    ok = []
    ok.append(held("S1 every version counted equally gives (a) = 0 on every ring", ok_s1))
    ok.append(held(f"S2 no charge radius above 0.2887 of the tape (largest read {biggest_any:.4f}), and the largest at the folds between 0.17 and 0.24 ({biggest_rho:.4f})", ok_s2 and 0.17 <= biggest_rho <= 0.24))
    ok.append(held(f"S3 like pair farthest apart: (a) negative on more than half ({sign_right} of {sign_all})", sign_right > sign_all / 2))
    ok.append(held(f"S4 none within a tenth of -0.163 with (b) at {B_NEED:.2f} or more ({len(both_plain)} found)", not both_plain))
    pull = weight_coil * biggest_rho / K.R_P / 1000
    ok.append(held(f"S5 the pull the largest rho at the folds allows is 0.19 to 0.27 GeV for each fm ({pull:.3f})", 0.19 <= pull <= 0.27))
    return ok, per_size


def main(argv):
    global B_NEED
    sizes = [4, 10, 16] + sorted(int(x) for x in argv if x.isdigit())
    up = 4 * K.U * (1 + (4 / 9) * K.S_E + K.S_E)
    down = 9 * K.U * (1 + (1 / 9) * K.S_E + K.S_E)
    needed = (down - up) - (K.MN - K.MP)
    B_NEED = needed * K.R_P / K.AHC
    ball = 0.6 * K.AHC / (K.R_P * math.sqrt(5 / 3))
    weight_coil = K.MP - (2 * up + down) - ball
    print("SHAPE NUMBERS OF THE PROTON'S RING (test 11 of the energy ledger brief, as a sandbox look)")
    print(f"sizes read: {sizes}; the charge part the rule needs: {needed:.3f} MeV, so (b) = {B_NEED:.3f}")
    ok, per_size = look(sizes, weight_coil)
    print("\nBY SIZE (for the held-out line)")
    for t, d in per_size.items():
        print(f"  size {t}: " + ", ".join(f"{k} {v:.3f}" if isinstance(v, float) else f"{k} {v}" for k, v in d.items()))
    print(f"\n{sum(ok)} of {len(ok)} expectations held.")
    print("What this does not show: which ring, if any, is a proton (a proton would have about 134 coils and these have")
    print("under six); that the charges sit at folds or on stretches; anything about the swing, which is in none of these")
    print("numbers; the proton's own small term from its magnetic moment, left out. Sizes 7 to 14 coils are not touched.")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
