"""One cube removed, the hole closed with the colors matched: what is left behind? (sandbox look, 23 December 2026)

Asked for by the outside review of 22 and 23 December (docs/handoffs/, the review report, section 5): build the
move itself, with nothing supplied (no 1/d profile, no clock profile, no bending figure, no source term), and
read what it leaves from the pieces that meet round each link.

What is built. A block of unit cubes, (2R+1) a side, its points alternating two colors. Every cube is cut into
five pieces by the face diagonals of color 0: one piece on its four color-0 corners (all six sides face
diagonals) and four corner pieces (one color-1 corner and its three color-0 neighbours). The middle cube is taken
out. The six faces of the hole are joined in pairs by a map that sends corners to corners. Where two corners,
links or triangles are joined they become one.

What is read.
- "Fit": every triangle of the hole's surface has a partner (the two faces' diagonals agree); round every inside
  point the pieces close up like a ball's surface (their outer sides make a sphere); no link is joined to itself
  backwards; and whether the whole can be given one handedness (orientable).
- "Rigid closure": every link keeps its length (1 for a cube edge, root 2 for a face diagonal). Round each inside
  link, the angles of the pieces meeting there are added. Missing angle = 360 degrees - that sum. In Regge's
  bookkeeping (docs/reading/notes/regge_light_paths_2026-12-23.md) a positive missing angle is what a mass
  leaves; a negative one (extra angle) is the opposite sign.
- "Flexible closure": the lengths on the block's outer surface stay as they were; every inside length is free.
  Searched: the lengths that make the summed squares of all missing angles least (zero = flat inside).
- "What the outside sees": on the outer surface, the angle inside the block at each surface link, against its
  value in the unchanged block, each weighted by the link's length. Zero with unchanged surface lengths means
  the outside cannot tell that anything happened.

Expectations, written before the first run (ours; E2 and E3 partly known from the chat's glue.py, 22 December):
E0 (the tool's check). The unchanged block has no missing angle anywhere (1e-9 degrees), also after one inside
   point is moved by (0.13, -0.07, 0.21) and all lengths are taken from the new positions. Fails if not.
E1. A straight shift (no twist) does not fit: the two faces' diagonals disagree. The same quarter-turn screw on
   all three pairs of opposite faces fits, is orientable, and leaves 2 points, 4 classes of cube edge and
   3 classes of face diagonal on the hole. Fails if the straight shift fits or the screw closure does not.
E2. Rigid, same screw: -450 degrees (extra, not missing) on each of the four cube-edge classes; exactly 0 round
   each of the three joined face diagonals and round every other link; so every link of the color-0 web (face
   diagonals only) shows nothing, and the outer surface is unchanged in every angle. Fails if any face diagonal
   shows a missing or extra angle, or the total is not -1800 degrees.
E3. Over every way of pairing the six faces with colors matched: glue.py counted 106 closures that fit, in seven
   patterns, each totalling -1800 degrees. Expect the same 106 here by the separate test used here (the pieces
   round each point make a sphere). How many of them are orientable is not guessed. Fails if a fitting closure
   has a total other than -1800 degrees, or the count differs from 106 (then one of the two tests is wrong).
E4 (a guess, low confidence). Flexible: no flat inside is reached from the rigid start or from 20 random starts
   at R = 1 with every piece keeping a real shape; the least-curved closure keeps extra angle on balance (the
   length-weighted sum of missing angles stays negative). If a flat inside IS reached, one removal leaves no
   curvature at all and only the pattern of many removals could matter. Either way this is a description: the
   rule "least summed squared missing angle" is ours, and her picture does not yet say which lengths the
   closure takes.
E5 (a description, no pass or fail). The flexible answer at R = 1 and R = 2: do its sign and size change with
   the box? And the spread over random starts: if the starts land on different answers, flexibility permits
   many closures and a rule choosing among them is what is missing.

Run 1 (R = 1, 20 starts; out/one_cube_closure_look_2026-12-23.txt): E0 to E3 held. E4 FAILED as written: no
flat inside was reached (that half held), but the search crushed pieces flat (least sine 0.000) and stretched
inside lengths up to four times, and from the rigid start the length-weighted sum came out positive (+864),
against the guess. So "least summed squared missing angle" alone has no sound answer: it runs to pieces with
no thickness. The stage below was added after run 1 was read.

E6 (added after run 1; a description with one guess). Each inside length also prefers its old value, with a
   cost of weight mu on its squared fractional change (ours; a stand-in for whatever rule her picture will
   give). mu from 100 down to 0.001, from the rigid start, at R = 1 and R = 2. Reported for each: the largest
   fractional length change, the least sine (pieces real or not), the length-weighted sum of missing angles
   split into missing and extra, the outside read. Guess (ours, low confidence): while the largest length
   change stays under 50 % the balance stays extra (the sum is negative); no guess beyond that. Already seen in
   run 1, so not a prediction: the outside read is positive in the floppy answers. Fails if the sum is
   positive at any mu whose largest length change is under 50 %.

The stiff run (out/..._stiff.txt) was cut off by the time limit set for it after mu = 0.1 at R = 2, so it has
no verdict line; on every setting that finished with the largest change under 50 % (mu 100 and 10 at both
sizes) the balance was extra, as guessed.

Her answer, 23 December, to "do the links round the join keep their lengths or change, and what decides how
far?": "the links change length, they stretch to fill the gap". The two stages below were written after that
answer and before they were run.

E7 (exact; is the closed-up space ordinary space with a dent?). Counting the loops that cannot be shrunk
   (first homology, by whole-number elimination on the pieces). Expected: the unchanged block has none; the
   same-screw closure has exactly two kinds, each of which closes up when gone round twice (Z2 x Z2, the
   published count for the hypercubical manifold), and no free ones. If so the closed space is not ordinary
   space, however its links stretch: no stretching inside ordinary flat space can fill the gap and keep the
   color-matched join. Fails if the closure shows no such loops (then our "handle" reading is wrong).
E8 (her rule, in two readings of ours, since "to fill the gap" does not yet say which links). The room taken
   by all the pieces is brought back to what it was before the cube went (the gap filled), with the least
   total stretching (sum of squared fractional changes), the outer surface's lengths kept.
   Reading A, local: only links touching the two merged points may change. R = 1, 2, 3.
   Reading B, spread: every inside link may change. R = 1, 2.
   Reported: how far links stretch and which, the missing and extra angle left, what the outside reads.
   Known before the run, not a prediction: in reading A at R = 2 and 3 the outside reads exactly nothing,
   because no piece at the surface changes. Guesses (ours): (a) in both readings links stretch by a few percent
   only, the hole's own links most; (b) the balance stays EXTRA angle, the length-weighted sum between -1,900
   and -1,300 degrees in every case; (c) reading A gives the same numbers at R = 2 and R = 3 (the box does not
   matter), reading B does not. Fails if the sum is zero or positive anywhere with pieces of real shape
   (least sine above 0.3), or outside the range, or A differs between R = 2 and 3.

The fill run (out/..._fill.txt): E7 HELD (two kinds of loop that do not shrink, each closing after twice
round; none in the unchanged block). E8 FAILED as written, by 3 degrees: reading A gives -1,903 at R = 2 and 3
(the same at both, as guessed; the range guessed was -1,900 to -1,300); the substance of the guess held (links
stretch 1.4 to 6 %, the balance stays extra). The stage below was written after that run was read.

E9 (a description with one guess). Overfilling: the same least-stretch rule, but the room is brought to MORE
   than it was, by x cubes' worth, x = 0, 0.5, 1, 2, 3, 5, 8, at R = 2, both readings. Why: in Einstein's space
   round a mass the room inside a ring is larger than the ring implies (general knowledge, to verify), so
   "more than fills the gap" is the direction a mass's mark lies in. Guess (ours, low confidence): the sum of
   missing angle rises with x and crosses from extra to missing on balance at some x between 1 and 8 with
   pieces still of real shape (least sine above 0.3), in at least one reading. Fails if it does not.

The overfill run (out/..._overfill.txt): E9 FAILED. No crossing: reading A goes more to extra as room is
added; reading B rises by about 15 degrees a cube of added room, from -1,791.

Usage: python sandbox/one_cube_closure_look.py [nstarts=20] [Rmax=2]
       python sandbox/one_cube_closure_look.py overfill
       python sandbox/one_cube_closure_look.py stiff [Rmax=2]
       python sandbox/one_cube_closure_look.py fill
"""
import sys
import itertools as I
from collections import defaultdict, Counter
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

DEG = 180.0 / np.pi
col = lambda v: sum(v) % 2
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


class UF:
    def __init__(self):
        self.p = {}

    def f(self, x):
        p = self.p
        if x not in p:
            p[x] = x
            return x
        r = x
        while p[r] != r:
            r = p[r]
        while p[x] != r:
            p[x], x = r, p[x]
        return r

    def u(self, a, b):
        a, b = self.f(a), self.f(b)
        if a != b:
            self.p[a] = b


def face(ax, s):
    o = [i for i in range(3) if i != ax]
    r = []
    for p in ((0, 0), (1, 0), (1, 1), (0, 1)):
        v = [0] * 3
        v[ax] = s
        v[o[0]], v[o[1]] = p
        r.append(tuple(v))
    return r


FACES = [face(a, s) for a in range(3) for s in (0, 1)]


def isos(f, g):
    for r in range(4):
        for s in (1, -1):
            yield (r, s), {f[i]: g[(r + s * i) % 4] for i in range(4)}


def screw(ax, h):
    a, b = (ax + 1) % 3, (ax + 2) % 3
    m = {}
    for v in face(ax, 0):
        x, y = v[a], v[b]
        w = [0] * 3
        w[ax] = 1
        w[a], w[b] = ((1 - y, x) if h == 1 else (y, 1 - x))
        m[v] = tuple(w)
    return m


def cube_tets(c):
    vs = [tuple(c[i] + o[i] for i in range(3)) for o in I.product((0, 1), repeat=3)]
    ev = [v for v in vs if col(v) == 0]
    out = [tuple(ev)]
    for w in vs:
        if col(w) == 1:
            out.append((w,) + tuple(v for v in ev if sum(abs(a - b) for a, b in zip(v, w)) == 1))
    return out


class Complex:
    """The block with (maps given) or without (maps None) the middle cube removed and its faces joined."""

    def __init__(self, R, maps, pos=None):
        self.R = R
        lo, hi = -R, R + 1
        cubes = [c for c in I.product(range(-R, R + 1), repeat=3) if maps is None or c != (0, 0, 0)]
        self.tets = [t for c in cubes for t in cube_tets(c)]
        gtri = Counter()
        for t in self.tets:
            for tr in I.combinations(t, 3):
                gtri[frozenset(tr)] += 1
        self.gtri = gtri
        V, E, T, EE, TC = UF(), UF(), UF(), UF(), UF()
        self.nofit = 0
        self.glued = []
        for m in (maps or []):
            k = list(m)
            for a in k:
                V.u(a, m[a])
            ev = [a for a in k if col(a) == 0]
            od = [a for a in k if col(a) == 1]
            edges = [(k[i], k[(i + 1) % 4]) for i in range(4)] + [tuple(ev)]
            for a, b in edges:
                e1, e2 = frozenset((a, b)), frozenset((m[a], m[b]))
                E.u(e1, e2)
                EE.u((e1, a), (e2, m[a]))
                EE.u((e1, b), (e2, m[b]))
            for w in od:
                t1 = frozenset(ev + [w])
                t2 = frozenset(m[a] for a in t1)
                if t1 not in gtri or t2 not in gtri:
                    self.nofit += 1
                    continue
                T.u(t1, t2)
                for a in t1:
                    TC.u((t1, a), (t2, m[a]))
                self.glued.append((tuple(t1), tuple(m[a] for a in tuple(t1))))
        self.V, self.E, self.T, self.EE, self.TC = V, E, T, EE, TC
        onb = lambda pts: any(all(p[i] == lo for p in pts) or all(p[i] == hi for p in pts) for i in range(3))
        # edge classes, lengths, tables
        self.eid = {}
        self.elen = []
        self.ebdy = []
        self.ekind = []
        self.len_clash = 0
        position = (lambda v: np.array(pos.get(v, v), float)) if pos else (lambda v: np.array(v, float))
        for t in self.tets:
            for a, b in I.combinations(t, 2):
                g = frozenset((a, b))
                r = E.f(g)
                L = float(np.linalg.norm(position(a) - position(b)))
                if r not in self.eid:
                    self.eid[r] = len(self.elen)
                    self.elen.append(L)
                    self.ebdy.append(False)
                    self.ekind.append('edge' if col(a) != col(b) else 'diag')
                i = self.eid[r]
                if abs(self.elen[i] - L) > 1e-9:
                    self.len_clash += 1
                if onb((a, b)):
                    self.ebdy[i] = True
        self.elen = np.array(self.elen)
        self.ebdy = np.array(self.ebdy)
        ec = lambda a, b: self.eid[E.f(frozenset((a, b)))]
        rows = []
        for t in self.tets:
            for i, j in PAIRS:
                k, l = [x for x in range(4) if x not in (i, j)]
                a, b, p, q = t[i], t[j], t[k], t[l]
                rows.append([ec(a, b), ec(a, p), ec(a, q), ec(b, p), ec(b, q), ec(p, q)])
        self.rows = np.array(rows)
        self.hole_edge = np.zeros(len(self.elen), bool)
        if maps is not None:
            hv = set(I.product((0, 1), repeat=3))
            for t in self.tets:
                for a, b in I.combinations(t, 2):
                    if a in hv and b in hv:
                        self.hole_edge[ec(a, b)] = True
        self.inside_vertex = lambda v: all(lo < x < hi for x in v)

    # ---- combinatorial checks -------------------------------------------------------------------------
    def fit(self):
        """(fits, orientable, n point classes on the hole, notes)."""
        notes = []
        if self.nofit:
            return False, None, None, ['%d hole triangles have no partner (the faces\' diagonals disagree)' % self.nofit]
        lo, hi = -self.R, self.R + 1
        onb = lambda pts: any(all(p[i] == lo for p in pts) or all(p[i] == hi for p in pts) for i in range(3))
        cnt = Counter()
        bd = set()
        for g, n in self.gtri.items():
            r = self.T.f(g)
            cnt[r] += n
            if onb(tuple(g)):
                bd.add(r)
        bad = sum(1 for r, n in cnt.items() if n != (1 if r in bd else 2))
        if bad:
            notes.append('%d triangles without exactly two pieces' % bad)
        for t in self.tets:
            for a, b in I.combinations(t, 2):
                g = frozenset((a, b))
                if self.EE.f((g, a)) == self.EE.f((g, b)):
                    notes.append('a link joined to itself backwards')
                    return False, None, None, notes
        # the pieces round each inside point
        link = defaultdict(list)
        for t in self.tets:
            for v in t:
                if self.inside_vertex(v):
                    o = [w for w in t if w != v]
                    lv = [self.EE.f((frozenset((v, w)), v)) for w in o]
                    le = [self.TC.f((frozenset((v, w1, w2)), v)) for w1, w2 in I.combinations(o, 2)]
                    link[self.V.f(v)].append((lv, le))
        spheres = True
        for X, tris in link.items():
            lv = {x for a, _ in tris for x in a}
            lec = Counter(x for _, b in tris for x in b)
            if any(n != 2 for n in lec.values()):
                spheres = False
                continue
            u = UF()
            for i, (_, b) in enumerate(tris):
                for x in b:
                    u.u(('t', i), ('e', x))
            comps = len({u.f(('t', i)) for i in range(len(tris))})
            if len(lv) - len(lec) + len(tris) != 2 or comps != 1:
                spheres = False
        if not spheres:
            notes.append('the pieces round some inside point do not make a sphere')
        orient = True
        apex = {}
        for t in self.tets:
            for tr in I.combinations(t, 3):
                apex.setdefault(frozenset(tr), []).append([w for w in t if w not in tr][0])
        for t1, t2 in self.glued:
            p, q = apex[frozenset(t1)][0], apex[frozenset(t2)][0]
            d1 = np.linalg.det(np.array([np.subtract(t1[1], t1[0]), np.subtract(t1[2], t1[0]), np.subtract(p, t1[0])], float))
            d2 = np.linalg.det(np.array([np.subtract(t2[1], t2[0]), np.subtract(t2[2], t2[0]), np.subtract(q, t2[0])], float))
            if d1 * d2 > 0:
                orient = False
        hv = {self.V.f(v) for v in I.product((0, 1), repeat=3)}
        return (not bad) and spheres, orient, len(hv), notes

    # ---- angles ---------------------------------------------------------------------------------------
    def angle_sums(self, L):
        r = self.rows
        ab, ap, aq, bp, bq, pq = (L[r[:, i]] ** 2 for i in range(6))
        dp = (ab + ap - bp) / 2
        dq = (ab + aq - bq) / 2
        x = (ap + aq - pq) / 2
        n1 = ap - dp * dp / ab
        n2 = aq - dq * dq / ab
        if (n1 <= 0).any() or (n2 <= 0).any():
            return None, None
        c = (x - dp * dq / ab) / np.sqrt(n1 * n2)
        if (np.abs(c) >= 1).any():
            return None, None
        th = np.arccos(c)
        tot = np.zeros(len(L))
        np.add.at(tot, r[:, 0], th)
        return tot, float(np.sqrt(1 - c * c).min())

    def missing(self, L):
        tot, s = self.angle_sums(L)
        if tot is None:
            return None, None, None
        return np.where(self.ebdy, 0.0, 2 * np.pi - tot), tot, s


def describe(K, L, tot0=None):
    d, tot, s = K.missing(L)
    inside = ~K.ebdy
    out = {
        'sumsq_deg2': float(((d[inside] * DEG) ** 2).sum()),
        'max_abs_deg': float(np.abs(d[inside]).max() * DEG),
        'sum_L_delta_deg': float((L[inside] * d[inside]).sum() * DEG),
        'pos_part_deg': float((L[inside] * np.clip(d[inside], 0, None)).sum() * DEG),
        'neg_part_deg': float((L[inside] * np.clip(d[inside], None, 0)).sum() * DEG),
        'least_sine': s,
    }
    if tot0 is not None:
        out['outside_read_deg'] = float((L[K.ebdy] * (tot[K.ebdy] - tot0[K.ebdy])).sum() * DEG)
    return out, d


def flexible(K, x0=None, seed=None, jitter=0.0):
    L0 = K.elen.copy()
    free = np.where(~K.ebdy)[0]
    rng = np.random.default_rng(seed)
    start = L0[free] if x0 is None else x0
    for _ in range(50):
        s = start * np.exp(jitter * rng.standard_normal(len(free))) if jitter else start.copy()
        L = L0.copy()
        L[free] = s
        if K.missing(L)[0] is not None:
            break
    else:
        return None

    def fun(x):
        L = L0.copy()
        L[free] = x
        d = K.missing(L)[0]
        if d is None:
            return np.full(len(free), 10.0)
        return d[free]

    res = least_squares(fun, s, bounds=(0.05, 10.0), method='trf', xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
    L = L0.copy()
    L[free] = res.x
    return L


def stiff_closure(K, mu):
    L0 = K.elen.copy()
    free = np.where(~K.ebdy)[0]
    w = np.sqrt(mu)
    last = [np.full(2 * len(free), 10.0)]

    def fun(x):
        L = L0.copy()
        L[free] = x
        d = K.missing(L)[0]
        if d is None:
            return last[0] * 2
        last[0] = np.concatenate([d[free], w * (x / L0[free] - 1)])
        return last[0]

    res = least_squares(fun, L0[free], bounds=(0.05, 10.0), method='trf', xtol=1e-12, ftol=1e-12, gtol=1e-12, max_nfev=300)
    L = L0.copy()
    L[free] = res.x
    return L


def main_stiff():
    Rmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    out = Path(__file__).parent / 'out' / 'one_cube_closure_look_2026-12-23_stiff.txt'
    n = 2
    while out.exists():
        out = out.with_name('one_cube_closure_look_2026-12-23_stiff_run%d.txt' % n)
        n += 1
    lines = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        print(s, flush=True)
        lines.append(s)
        out.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))

    say('E6: one cube removed, same quarter-turn screw on all three pairs; each inside length prefers its old value with weight mu')
    verdict = True
    for R in range(1, Rmax + 1):
        K = Complex(R, [screw(i, 1) for i in range(3)])
        t0 = K.angle_sums(K.elen)[0]
        hc = np.where(K.hole_edge)[0]
        say('R=%d: %d pieces, %d inside lengths free' % (R, len(K.tets), int((~K.ebdy).sum())))
        for mu in (100.0, 10.0, 1.0, 0.1, 0.01, 0.001):
            L = stiff_closure(K, mu)
            inf, dd = describe(K, L, t0)
            ch = np.abs(L / K.elen - 1).max()
            say('  mu %7.3f: largest length change %5.1f %%, least sine %.3f, length-weighted sum %+9.2f deg (missing %+9.2f, extra %+9.2f), outside read %+9.2f deg, largest single %6.1f deg, hole links (kind, length, missing angle) %s'
                % (mu, ch * 100, inf['least_sine'], inf['sum_L_delta_deg'], inf['pos_part_deg'], inf['neg_part_deg'], inf['outside_read_deg'], inf['max_abs_deg'],
                   sorted({(K.ekind[i][0], round(float(L[i]), 3), round(float(dd[i] * DEG), 1)) for i in hc})))
            if ch < 0.5 and inf['sum_L_delta_deg'] > 0:
                verdict = False
    say('E6', 'HELD' if verdict else 'FAILED', '(the balance stays extra while the largest length change is under 50 %)')
    say('written', out.name)


def volumes(K, L):
    r = K.rows[0::6]
    d = [L[r[:, i]] ** 2 for i in range(6)]          # 01 02 03 12 13 23
    M = np.ones((len(r), 5, 5))
    for i in range(5):
        M[:, i, i] = 0
    for (i, j), x in zip(((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)), d):
        M[:, i, j] = x
        M[:, j, i] = x
    return np.sqrt(np.clip(np.linalg.det(M), 0, None) / 288.0)


def diagonal_form(A):
    """Whole-number row and column moves until only a diagonal is left; returns its entries."""
    A = A.astype(object).copy()
    m, n = A.shape
    out = []
    t = 0
    while t < min(m, n):
        sub = A[t:, t:]
        nz = np.argwhere(sub != 0)
        if len(nz) == 0:
            break
        k = min(range(len(nz)), key=lambda q: abs(sub[nz[q][0], nz[q][1]]))
        i, j = nz[k][0] + t, nz[k][1] + t
        A[[t, i], :] = A[[i, t], :]
        A[:, [t, j]] = A[:, [j, t]]
        while True:
            pv = A[t, t]
            col = A[t + 1:, t]
            if (col != 0).any():
                q = np.array([c // pv for c in col], dtype=object)
                A[t + 1:, :] = A[t + 1:, :] - np.outer(q, A[t, :])
                col = A[t + 1:, t]
                if (col != 0).any():
                    i = t + 1 + min((x for x in range(len(col)) if col[x] != 0), key=lambda x: abs(col[x]))
                    A[[t, i], :] = A[[i, t], :]
                    continue
            row = A[t, t + 1:]
            if (row != 0).any():
                q = np.array([c // pv for c in row], dtype=object)
                A[:, t + 1:] = A[:, t + 1:] - np.outer(A[:, t], q)
                row = A[t, t + 1:]
                if (row != 0).any():
                    j = t + 1 + min((x for x in range(len(row)) if row[x] != 0), key=lambda x: abs(row[x]))
                    A[:, [t, j]] = A[:, [j, t]]
                    continue
            break
        out.append(abs(int(A[t, t])))
        t += 1
    return out


def loops_that_do_not_shrink(K):
    """First homology of the complex: (number of free loops, list of 'closes after n times' numbers)."""
    vid = {}
    for t in K.tets:
        for v in t:
            vid.setdefault(K.V.f(v), len(vid))
    tail = {r: K.EE.f((r, min(r))) for r in K.eid}
    ne = len(K.eid)

    def directed(a, b):
        g = frozenset((a, b))
        r = K.E.f(g)
        return K.eid[r], (1 if K.EE.f((g, a)) == tail[r] else -1)

    d1 = np.zeros((len(vid), ne), dtype=object)
    seen = set()
    for t in K.tets:
        for a, b in I.combinations(t, 2):
            e, sg = directed(a, b)
            if e in seen:
                continue
            seen.add(e)
            ta, hb = (a, b) if sg == 1 else (b, a)
            d1[vid[K.V.f(hb)], e] += 1
            d1[vid[K.V.f(ta)], e] -= 1
    tid = {}
    cols = []
    for t in K.tets:
        for tr in I.combinations(t, 3):
            r = K.T.f(frozenset(tr))
            if r in tid:
                continue
            tid[r] = len(cols)
            c = np.zeros(ne, dtype=object)
            a, b, cc = tr
            for x, y in ((a, b), (b, cc), (cc, a)):
                e, sg = directed(x, y)
                c[e] += sg
            cols.append(c)
    d2 = np.array(cols, dtype=object).T
    assert not (d1.dot(d2) != 0).any(), 'boundary of a boundary is not zero'
    r1 = len([x for x in diagonal_form(d1) if x != 0])
    dg = [x for x in diagonal_form(d2) if x != 0]
    return ne - r1 - len(dg), sorted(x for x in dg if x > 1), (len(vid), ne, len(cols))


def fill_closure(K, V0, free, W=300.0):
    L0 = K.elen.copy()
    last = [np.full(len(free) + 1, 10.0)]

    def fun(x):
        L = L0.copy()
        L[free] = x
        if K.missing(L)[0] is None:
            return last[0] * 2
        last[0] = np.concatenate([x / L0[free] - 1, [W * (volumes(K, L).sum() - V0)]])
        return last[0]

    res = least_squares(fun, L0[free], bounds=(0.05, 10.0), method='trf', xtol=1e-13, ftol=1e-13, gtol=1e-13, max_nfev=200)
    L = L0.copy()
    L[free] = res.x
    return L


def main_fill():
    out = Path(__file__).parent / 'out' / 'one_cube_closure_look_2026-12-23_fill.txt'
    n = 2
    while out.exists():
        out = out.with_name('one_cube_closure_look_2026-12-23_fill_run%d.txt' % n)
        n += 1
    lines = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        print(s, flush=True)
        lines.append(s)
        out.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))

    say('her answer, 23 December: "the links change length, they stretch to fill the gap"')
    # E7
    K0 = Complex(1, None)
    f0, t0, n0 = loops_that_do_not_shrink(K0)
    say('E7 unchanged block: points, links, triangles', n0, ': free loops', f0, '; loops that close after n times round:', t0)
    res7 = {}
    for h in ((1, 1, 1), (-1, -1, -1)):
        K = Complex(1, [screw(i, h[i]) for i in range(3)])
        f, t, nn = loops_that_do_not_shrink(K)
        res7[h] = (f, t)
        say('E7 screws', h, ': points, links, triangles', nn, ': free loops', f, '; loops that close after n times round:', t)
    ok7 = f0 == 0 and t0 == [] and all(v == (0, [2, 2]) for v in res7.values())
    say('E7', 'HELD' if ok7 else 'FAILED')

    # E8
    ok8 = True
    resA = {}
    hv = set(I.product((0, 1), repeat=3))
    for reading, sizes in (('A local', (1, 2, 3)), ('B spread', (1, 2))):
        for R in sizes:
            K = Complex(R, [screw(i, 1) for i in range(3)])
            touch = np.zeros(len(K.elen), bool)
            for t in K.tets:
                for a, b in I.combinations(t, 2):
                    if a in hv or b in hv:
                        touch[K.eid[K.E.f(frozenset((a, b)))]] = True
            free = np.where(~K.ebdy & (touch if reading[0] == 'A' else True))[0]
            V0 = float((2 * R + 1) ** 3)
            Vr = float(volumes(K, K.elen).sum())
            L = fill_closure(K, V0, free)
            tot0 = K.angle_sums(K.elen)[0]
            inf, dd = describe(K, L, tot0)
            ch = L / K.elen - 1
            hc = np.where(K.hole_edge)[0]
            spokes = np.where(touch & ~K.hole_edge & ~K.ebdy)[0]
            rest = np.where(~touch & ~K.ebdy)[0]
            say('E8 reading %s, R=%d: %d lengths free; room %.4f before the move, %.4f after it with lengths kept, %.4f after stretching'
                % (reading, R, len(free), V0, Vr, float(volumes(K, L).sum())))
            say('   stretch: the hole\'s own links %+.2f %% to %+.2f %%; links from the merged points outward %+.2f %% to %+.2f %%; all other inside links %s'
                % (ch[hc].min() * 100, ch[hc].max() * 100, ch[spokes].min() * 100, ch[spokes].max() * 100,
                   ('%+.3f %% to %+.3f %%' % (ch[rest].min() * 100, ch[rest].max() * 100)) if len(rest) else 'none'))
            say('   length-weighted sum of missing angle %+.2f deg (missing %+.2f, extra %+.2f); largest single %.1f deg; least sine %.3f; outside read %+.4f deg'
                % (inf['sum_L_delta_deg'], inf['pos_part_deg'], inf['neg_part_deg'], inf['max_abs_deg'], inf['least_sine'], inf['outside_read_deg']))
            say('   hole links (kind, length, missing angle):', sorted({(K.ekind[i][0], round(float(L[i]), 4), round(float(dd[i] * DEG), 2)) for i in hc}))
            if inf['least_sine'] > 0.3 and not (-1900 <= inf['sum_L_delta_deg'] <= -1300):
                ok8 = False
            if reading[0] == 'A':
                resA[R] = inf['sum_L_delta_deg']
    same = abs(resA[2] - resA[3]) < 1e-3
    say('E8 reading A, R = 2 against R = 3: sums %+.4f and %+.4f deg -> %s' % (resA[2], resA[3], 'the same' if same else 'differ'))
    say('E8', 'HELD' if (ok8 and same) else 'FAILED')
    say('written', out.name)


def main_overfill():
    out = Path(__file__).parent / 'out' / 'one_cube_closure_look_2026-12-23_overfill.txt'
    n = 2
    while out.exists():
        out = out.with_name('one_cube_closure_look_2026-12-23_overfill_run%d.txt' % n)
        n += 1
    lines = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        print(s, flush=True)
        lines.append(s)
        out.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))

    say('E9 overfilling: least stretching with the room brought to (what it was) + x cubes; R = 2')
    hv = set(I.product((0, 1), repeat=3))
    R = 2
    crossed = False
    for reading in ('A local', 'B spread'):
        K = Complex(R, [screw(i, 1) for i in range(3)])
        touch = np.zeros(len(K.elen), bool)
        for t in K.tets:
            for a, b in I.combinations(t, 2):
                if a in hv or b in hv:
                    touch[K.eid[K.E.f(frozenset((a, b)))]] = True
        free = np.where(~K.ebdy & (touch if reading[0] == 'A' else True))[0]
        tot0 = K.angle_sums(K.elen)[0]
        hc = np.where(K.hole_edge)[0]
        prev = None
        for x in (0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 8.0):
            V0 = float((2 * R + 1) ** 3) + x
            L = fill_closure(K, V0, free)
            inf, dd = describe(K, L, tot0)
            ch = L / K.elen - 1
            got = float(volumes(K, L).sum())
            say('  reading %s, x = %3.1f: room reached %.4f (asked %.1f); largest stretch %+.1f %%; least sine %.3f; sum %+9.2f deg (missing %+.2f, extra %+.2f); outside read %+.3f deg; hole links %s'
                % (reading, x, got, V0, ch.max() * 100, inf['least_sine'], inf['sum_L_delta_deg'], inf['pos_part_deg'], inf['neg_part_deg'], inf['outside_read_deg'],
                   sorted({(K.ekind[i][0], round(float(L[i]), 3), round(float(dd[i] * DEG), 1)) for i in hc})))
            if inf['least_sine'] > 0.3 and abs(got - V0) < 1e-3 and inf['sum_L_delta_deg'] > 0 and x >= 1:
                crossed = True
    say('E9', 'HELD' if crossed else 'FAILED', '(the balance crosses to missing angle for some overfill between 1 and 8 cubes with pieces of real shape)')
    say('written', out.name)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == 'overfill':
        return main_overfill()
    if len(sys.argv) > 1 and sys.argv[1] == 'stiff':
        return main_stiff()
    if len(sys.argv) > 1 and sys.argv[1] == 'fill':
        return main_fill()
    nstarts = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    Rmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    out = Path(__file__).parent / 'out' / 'one_cube_closure_look_2026-12-23.txt'
    n = 2
    while out.exists():
        out = out.with_name('one_cube_closure_look_2026-12-23_run%d.txt' % n)
        n += 1
    lines = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        print(s, flush=True)
        lines.append(s)
        out.write_bytes(('\n'.join(lines) + '\n').encode('utf-8'))

    say('one cube removed, hole closed with colors matched; nstarts', nstarts, 'Rmax', Rmax)
    # E0
    K0 = Complex(1, None)
    d0 = K0.missing(K0.elen)[0]
    moved = {(0, 0, 0): (0.13, -0.07, 0.21)}
    K0m = Complex(1, None, pos=moved)
    d0m = K0m.missing(K0m.elen)[0]
    e0 = max(np.abs(d0).max(), np.abs(d0m).max()) * DEG
    say('E0 unchanged block (R=1, %d pieces, %d links): largest missing angle %.2e deg; one inside point moved: %.2e deg'
        % (len(K0.tets), len(K0.elen), np.abs(d0).max() * DEG, np.abs(d0m).max() * DEG))
    say('E0', 'HELD' if e0 < 1e-9 else 'FAILED')

    # E1
    shift = [{v: tuple(1 if i == ax else x for i, x in enumerate(v)) for v in face(ax, 0)} for ax in range(3)]
    Ks = Complex(1, shift)
    fs = Ks.fit()
    say('E1 straight shift (no twist): fits', fs[0], '|', '; '.join(fs[3]))
    res1 = {}
    for h in ((1, 1, 1), (-1, -1, -1), (1, 1, -1)):
        K = Complex(1, [screw(i, h[i]) for i in range(3)])
        f = K.fit()
        he = K.hole_edge
        ne = int(sum(1 for i in np.where(he)[0] if K.ekind[i] == 'edge'))
        nd = int(sum(1 for i in np.where(he)[0] if K.ekind[i] == 'diag'))
        res1[h] = (K, f, ne, nd)
        say('E1 quarter-turn screws', h, ': fits', f[0], 'orientable', f[1], 'points on the hole', f[2],
            'cube-edge classes', ne, 'face-diagonal classes', nd, 'length clashes', K.len_clash, '|', '; '.join(f[3]))
    K, f, ne, nd = res1[(1, 1, 1)]
    ok1 = (not fs[0]) and f[0] and f[1] and f[2] == 2 and ne == 4 and nd == 3
    say('E1', 'HELD' if ok1 else 'FAILED')

    # E2
    info, d = describe(K, K.elen, K.angle_sums(K.elen)[0])
    he = np.where(K.hole_edge)[0]
    say('E2 rigid, screws (1,1,1): missing angle by hole link (deg):',
        [(K.ekind[i], round(float(d[i] * DEG), 6)) for i in he])
    other = np.abs(np.delete(d, he)).max() * DEG
    diag_max = max([abs(d[i]) for i in range(len(d)) if K.ekind[i] == 'diag']) * DEG
    say('   largest missing angle on any other link %.2e deg; on any face diagonal %.2e deg' % (other, diag_max))
    say('   total of missing angles %.6f deg; length-weighted %.6f deg (= %.4f pi)'
        % (d.sum() * DEG, info['sum_L_delta_deg'], info['sum_L_delta_deg'] / 180))
    # what the outside sees, rigid: surface angle sums against the unchanged block (compared by position)
    tot = K.angle_sums(K.elen)[0]
    tot0 = K0.angle_sums(K0.elen)[0]
    diff = 0.0
    for r, i in K.eid.items():
        if K.ebdy[i]:
            diff = max(diff, abs(tot[i] - tot0[K0.eid[K0.E.f(r)]]))
    say('   outer surface: largest change of the inside angle at any surface link %.2e deg' % (diff * DEG))
    # solid angle at the two merged points
    sol = defaultdict(float)
    r6 = K.rows
    L = K.elen
    ab, ap, aq, bp, bq, pq = (L[r6[:, i]] ** 2 for i in range(6))
    dp = (ab + ap - bp) / 2
    dq = (ab + aq - bq) / 2
    x = (ap + aq - pq) / 2
    th = np.arccos((x - dp * dq / ab) / np.sqrt((ap - dp * dp / ab) * (aq - dq * dq / ab))).reshape(-1, 6)
    for ti, t in enumerate(K.tets):
        for vi, v in enumerate(t):
            if v in set(I.product((0, 1), repeat=3)):
                s = sum(th[ti, pi] for pi, (i, j) in enumerate(PAIRS) if vi in (i, j)) - np.pi
                sol[(K.V.f(v), col(v))] += s
    say('   solid angle round each merged point, in units of a full sphere (4 pi):',
        sorted((c, round(s / (4 * np.pi), 6)) for (_, c), s in sol.items()))
    ok2 = sorted(round(float(d[i] * DEG), 6) for i in he) == [-450.0] * 4 + [0.0] * 3 and other < 1e-9 \
        and diag_max < 1e-9 and abs(d.sum() * DEG + 1800) < 1e-6 and diff * DEG < 1e-9
    say('E2', 'HELD' if ok2 else 'FAILED')

    # E3: every color-matched pairing of the six faces
    def pairings(l):
        if not l:
            yield []
            return
        for i in range(1, len(l)):
            for r in pairings(l[1:i] + l[i + 1:]):
                yield [(l[0], l[i])] + r
    tally = Counter()
    total_tried = 0
    reps = {}
    for p in pairings(list(range(6))):
        ops = [[m for _, m in isos(FACES[a], FACES[b]) if all(col(x) == col(y) for x, y in m.items())] for a, b in p]
        opp = sum(a // 2 == b // 2 for a, b in p)
        for ms in I.product(*ops):
            total_tried += 1
            Kc = Complex(1, list(ms))
            fc = Kc.fit()
            if not fc[0]:
                tally[('does not fit',)] += 1
                continue
            dd = Kc.missing(Kc.elen)[0]
            hc = np.where(Kc.hole_edge)[0]
            pat = tuple(sorted((Kc.ekind[i], int(round(float(dd[i] * DEG)))) for i in hc))
            rest = float(np.abs(np.delete(dd, hc)).max() * DEG)
            key = ('fits', 'orientable' if fc[1] else 'one-sided', opp, fc[2], pat, int(round(float(dd.sum() * DEG))), rest < 1e-9)
            tally[key] += 1
            reps.setdefault(key, list(ms))
    say('E3 color-matched closures tried:', total_tried)
    nfit = 0
    tot_ok = True
    for key, c in sorted(tally.items(), key=lambda t: str(t[0])):
        say('   ', c, 'x', key)
        if key[0] == 'fits':
            nfit += c
            tot_ok &= (key[5] == -1800)
    say('   closures that fit:', nfit, '; orientable among them:',
        sum(c for k, c in tally.items() if k[0] == 'fits' and k[1] == 'orientable'))
    say('E3', 'HELD' if (nfit == 106 and tot_ok) else 'FAILED')

    # E4 / E5: flexible
    say('E4/E5 flexible closure: outer-surface lengths fixed, inside lengths free, least summed squared missing angle')
    summary = {}
    for R in range(1, Rmax + 1):
        KR = Complex(R, [screw(i, 1) for i in range(3)])
        K0R = Complex(R, None)
        t0 = KR.angle_sums(KR.elen)[0]
        nfree = int((~KR.ebdy).sum())
        say('  R=%d: %d pieces, %d inside lengths free' % (R, len(KR.tets), nfree))
        runs = []
        for s in range(nstarts + 1 if R == 1 else min(nstarts, 5) + 1):
            L = flexible(KR, seed=1000 * R + s, jitter=0.0 if s == 0 else 0.08)
            if L is None:
                say('    start', s, ': no valid start')
                continue
            inf, dd = describe(KR, L, t0)
            ratio = L / KR.elen
            hc = np.where(KR.hole_edge)[0]
            runs.append(inf)
            say('    start %2d%s: sum sq %.3e deg^2, largest %.3e deg, length-weighted sum %+.3f deg (missing %+.3f, extra %+.3f), outside read %+.3f deg, lengths x%.2f..x%.2f, least sine %.3f, hole links %s'
                % (s, ' (rigid)' if s == 0 else '', inf['sumsq_deg2'], inf['max_abs_deg'], inf['sum_L_delta_deg'], inf['pos_part_deg'], inf['neg_part_deg'],
                   inf['outside_read_deg'], ratio.min(), ratio.max(), inf['least_sine'],
                   [(KR.ekind[i][0], round(float(L[i]), 3), round(float(dd[i] * DEG), 2)) for i in hc]))
        summary[R] = runs
    r1 = summary.get(1, [])
    flat = [r for r in r1 if r['max_abs_deg'] < 1e-6]
    say('E4 at R=1: starts that reached a flat inside (largest missing angle < 1e-6 deg): %d of %d' % (len(flat), len(r1)))
    if r1:
        sums = [r['sum_L_delta_deg'] for r in r1]
        say('   length-weighted sum of missing angles over the starts: least %+.3f, greatest %+.3f deg' % (min(sums), max(sums)))
        outs = [r['outside_read_deg'] for r in r1]
        say('   outside read over the starts: least %+.3f, greatest %+.3f deg' % (min(outs), max(outs)))
        say('E4', 'HELD' if (not flat and max(sums) < 0) else 'FAILED')
    say('written', out.name)


if __name__ == '__main__':
    main()
