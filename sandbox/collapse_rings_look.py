"""A look (sandbox, rule 16), 22 December 2026: do her collapse rules, taken literally, give gravity's two halves
with the right signs?  (Run at her word the same day: "let's do whatever runs could most quickly disprove this
idea/set of rules we've defined".)

Her words (notebook, 22 December): the share of collapse at a distance follows 1/d; the three ways a removal can
close blend; "The links don't bend, they join at a different angle"; link lengths are flexible and can relax;
"Further out the effect is fewer new lines of space starting"; and, the same evening, "I don't think length has a
cost except time moves slower?"

What is done. One color's web (points with even coordinate sum, 12 face-diagonal links a point) in a box, the mass
at the center. The elementary collapse is the chat's: one face diagonal shrunk to a point (its "remove a square",
`sq.py`), so two points become one. Collapses are made at random with a share of points removed c/d at distance d
from the mass, in every direction alike (the blend). Then two things are read, each in her own objects:

  SPACE, by counting hops (a link is a link, whatever its length). N(n) points sit n hops from the mass; a flat
  web has 10 n^2 + 2. The ring's own radius is n_A = sqrt((N - 2) / 10); the EXCESS RADIUS is n - n_A. Einstein
  (and the measured Earth, +1.5 mm): the radius is LONGER than the ring implies, and outside a mass the excess
  grows as + M ln n; equivalently the ring's growth for each step outward is SHORT by the share M / n (her
  decision 10). Fitted here: excess = a + b ln n, so Einstein's sign is b > 0.

  CLOCKS, by her statement and option B (7 November): a point's time runs slow where its links are long. The
  points are laid in flat space (the merged point at the middle of the removed link; then every link pulled
  toward its old length, the chat's `relax.py` rule) and the mean link length is read against distance. Slow
  clocks near the mass is the measured sign; the shape must be 1/d.

Controls and a contrast: no collapse at all; and the reverse move, a point SPLIT in two with a new link between
(space added, share c/d), which is ours and not hers, to show what the other sign looks like.

EXPECTATIONS, written before computing:
  E1. Control: excess 0 at every n, mean link length exactly 1.
  E2. Collapse, space: b < 0. Rings come out LONG for their radius and grow by MORE than a flat ring for each
      step, by a share falling as 1/d. The same shape as Einstein's with the opposite sign.
  E3. Collapse, clocks: links longer near the mass, by a share falling as 1/d (share x d roughly constant):
      clocks slow near the mass. The right sign and the right shape for Newton's pull.
  E4. Splitting: both signs flip (b > 0, links shorter near the mass).
  E5. So in neither move do the two halves have Einstein's signs together. For the collapse the ratio of the
      space half to the clock half is negative; light's bending at the Sun's edge is (1 + ratio) / 2 of the
      measured 1.75 arcseconds, so less than half of it, and none at all if the ratio is -1.
      Nearest published model if E2 and E3 hold: Nordstrom's theory of 1913 (clocks and rulers changed by one
      number alike), set aside when light's bending was measured (general knowledge, to verify).

ADDED AFTER THE FIRST RUN (its output is kept as `out/collapse_rings_look_2026-12-22_run1.txt`). The first run read
"rings long" for the collapse AND for the splitting, so the ring count cannot tell the two moves apart. A third
case was added to test the reader itself: the same collapse made at ONE share everywhere (0.15), no mass at all.
By her decision 6 only the variation from place to place counts, so a sound reader must read nothing there.
  E6 (written after the first run, before the second). The even collapse also reads "rings long", with an excess
      growing in a straight line with n. If so the ring count is not a sound reader of the space half, and E2
      and E4 are unscored.
The share of points actually removed at each distance is now printed beside the links' extra length.

Stand-ins of ours: the square collapse as the elementary act (the cube move is not built); the spring rule for
"relax"; hop counting for distance; shells are the web's own 14-sided shape, so every reading is a ratio to the
flat web's.
"""
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import dijkstra

L = 30                    # half-side of the box, in coordinate steps
C = 2.0                   # share of points removed (or added) = C / d, d in link lengths
CAP = 0.30                # the share is capped here close to the mass
SEEDS = (1, 2, 3, 4)
STEPS = np.array([(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)])
R2 = np.sqrt(2.0)
OUT = Path(__file__).resolve().parent / "out" / "collapse_rings_look_2026-12-22.txt"
lines = []


def say(text=""):
    print(text, flush=True)
    lines.append(text)


def build():
    g = np.arange(-L, L + 1)
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    mask = (X + Y + Z) % 2 == 0
    idx = -np.ones(X.shape, int)
    idx[mask] = np.arange(mask.sum())
    pos = np.stack([X[mask], Y[mask], Z[mask]], 1).astype(float)
    n = 2 * L + 1
    a_all, b_all = [], []
    for s in STEPS:
        src = tuple(slice(max(0, -k), n - max(0, k)) for k in s)
        dst = tuple(slice(max(0, k), n - max(0, -k)) for k in s)
        a, b = idx[src].ravel(), idx[dst].ravel()
        ok = (a >= 0) & (b >= 0)
        a_all.append(a[ok])
        b_all.append(b[ok])
    return pos, np.concatenate(a_all), np.concatenate(b_all), int(idx[L, L, L])


def graph(a, b, n):
    m = sp.coo_matrix((np.ones(len(a)), (a, b)), shape=(n, n)).tocsr()
    m = m + m.T
    m.data[:] = 1.0
    return m


def collapse(pos, a, b, center, rng, even=None):
    """Shrink links to points: share of points removed C/d (or `even` everywhere), any direction alike."""
    mid = (pos[a] + pos[b]) / 2
    d = np.linalg.norm(mid, axis=1) / R2
    q = (np.minimum(C / np.maximum(d, 1e-9), CAP) if even is None else np.full(len(a), even)) / 6.0
    cand = np.flatnonzero((rng.random(len(a)) < q) & (a != center) & (b != center))
    rng.shuffle(cand)
    used = np.zeros(len(pos), bool)
    keep = []
    for k in cand:
        if not used[a[k]] and not used[b[k]]:
            used[a[k]] = used[b[k]] = True
            keep.append(k)
    keep = np.array(keep)
    label = np.arange(len(pos))
    label[b[keep]] = a[keep]
    P = pos.copy()
    P[a[keep]] = mid[keep]
    la, lb = label[a], label[b]
    ok = la != lb
    pairs = np.unique(np.sort(np.stack([la[ok], lb[ok]], 1), axis=1), axis=0)
    alive = np.ones(len(pos), bool)
    alive[b[keep]] = False
    return P, pairs[:, 0], pairs[:, 1], alive, len(keep)


def split(pos, a, b, center, rng, g0):
    """The reverse move: a point becomes two with a new link between; share of points added C/d."""
    n = len(pos)
    d = np.linalg.norm(pos, axis=1) / R2
    f = np.minimum(C / np.maximum(d, 1e-9), CAP)
    cand = np.flatnonzero(rng.random(n) < f)
    cand = cand[cand != center]
    rng.shuffle(cand)
    blocked = np.zeros(n, bool)
    chosen = []
    for v in cand:
        if not blocked[v]:
            chosen.append(v)
            blocked[v] = True
            blocked[g0.indices[g0.indptr[v]:g0.indptr[v + 1]]] = True
    chosen = np.array(chosen)
    new_id = -np.ones(n, int)
    new_id[chosen] = n + np.arange(len(chosen))
    su = np.zeros((n, 3))
    su[chosen] = STEPS[rng.integers(0, 6, len(chosen))] * rng.choice((-1, 1), len(chosen))[:, None]
    P = np.vstack([pos, pos[chosen] + 0.25 * su[chosen]])
    P[chosen] = pos[chosen] - 0.25 * su[chosen]
    ea, eb = [a.copy()], [b.copy()]
    for x, y in ((a, b), (b, a)):                       # x the split end, y the other end
        isx = new_id[x] >= 0
        t = np.einsum("ij,ij->i", pos[y] - pos[x], su[x])
        move = isx & (t > 0)
        both = isx & (t == 0)
        ea.append(new_id[x[both]])
        eb.append(y[both])
        if x is a:
            ea[0][move] = new_id[a[move]]
        else:
            eb[0][move] = new_id[b[move]]
    ea.append(chosen)
    eb.append(new_id[chosen])
    return P, np.concatenate(ea), np.concatenate(eb), np.ones(len(P), bool), len(chosen)


def relax(P, a, b, fixed, sweeps=150):
    """Every link pulls toward its old length (the chat's `relax.py` rule); the box's outer points are held."""
    P = P.copy()
    n = len(P)
    for _ in range(sweeps):
        dv = P[a] - P[b]
        ln = np.linalg.norm(dv, axis=1)
        f = ((ln - R2) / np.maximum(ln, 1e-9))[:, None] * dv
        gsum = np.stack([np.bincount(a, f[:, k], n) - np.bincount(b, f[:, k], n) for k in range(3)], 1)
        gsum[fixed] = 0
        P -= 0.08 * gsum
    return P


def read_space(a, b, n, center, edge_nodes):
    dist = dijkstra(graph(a, b, n), unweighted=True, indices=center)
    reach = int(np.min(dist[edge_nodes])) - 1
    top = min(18, reach)
    shells = np.bincount(dist[np.isfinite(dist)].astype(int))
    ns = np.arange(1, top + 1)
    N = shells[1:top + 1].astype(float)
    nA = np.sqrt((N - 2) / 10)
    excess = ns - nA
    sel = ns >= 5
    bfit, afit = np.polyfit(np.log(ns[sel]), excess[sel], 1)
    growth = (N[1:] - N[:-1]) / (20 * nA[:-1] + 10) - 1
    gn = float(np.mean((growth * ns[:-1])[ns[:-1] >= 5]))
    return dict(top=top, excess={int(k): float(excess[k - 1]) for k in (4, 8, 12, 16) if k <= top}, b=float(bfit),
                growth_x_n=gn)


def read_clock(P, a, b):
    ln = np.linalg.norm(P[a] - P[b], axis=1) / R2
    d = np.linalg.norm((P[a] + P[b]) / 2, axis=1) / R2
    out = {}
    for lo, hi in ((4, 6), (6, 9), (9, 13), (13, 18)):
        m = (d >= lo) & (d < hi)
        out[(lo, hi)] = (float(ln[m].mean() - 1), float((ln[m].mean() - 1) * d[m].mean()))
    return out


pos, A0, B0, center = build()
n0 = len(pos)
edge = np.flatnonzero(np.abs(pos).max(1) >= L)
fixed0 = np.abs(pos).max(1) >= L - 1
g0 = graph(A0, B0, n0)
say(f"web: {n0} points, {len(A0)} links, box half-side {L}; share of points removed or added = {C}/d, capped at {CAP}")
say()
r = read_space(A0, B0, n0, center, edge)
ck = read_clock(pos, A0, B0)
say(f"CONTROL (no collapse): excess radius {r['excess']}; b = {r['b']:+.4f}; mean link length - 1: "
    f"{[round(v[0], 6) for v in ck.values()]}")

summary = {}
for name in ("COLLAPSE (her move, blended)", "SPLITTING (the reverse move, ours)",
             "EVEN COLLAPSE (share 0.15 everywhere, no mass: the reader's own test)"):
    rows = []
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        if name.startswith("COLLAPSE") or name.startswith("EVEN"):
            P, a, b, alive, k = collapse(pos, A0, B0, center, rng, even=0.15 if name.startswith("EVEN") else None)
            fixed = fixed0.copy()
        else:
            P, a, b, alive, k = split(pos, A0, B0, center, rng, g0)
            fixed = np.concatenate([fixed0, np.zeros(len(P) - n0, bool)])
        sp_read = read_space(a, b, len(P), center, edge)
        c_mid = read_clock(P, a, b)
        c_rel = read_clock(relax(P, a, b, fixed), a, b)
        d0 = np.linalg.norm(pos, axis=1) / R2
        share = {key: float(1 - alive[:n0][(d0 >= key[0]) & (d0 < key[1])].mean()) if len(P) == n0
                 else float((len(P) - n0) and np.mean(np.isin(np.flatnonzero((d0 >= key[0]) & (d0 < key[1])),
                                                              a[-k:]))) for key in c_mid}
        rows.append((k, sp_read, c_mid, c_rel, share))
    say()
    say(name)
    say(f"    moves made: {[r_[0] for r_ in rows]}; shells read out to n = {[r_[1]['top'] for r_ in rows]}")
    bs = np.array([r_[1]["b"] for r_ in rows])
    gs = np.array([r_[1]["growth_x_n"] for r_ in rows])
    for kk in (4, 8, 12, 16):
        vals = [r_[1]["excess"].get(kk) for r_ in rows]
        if all(v is not None for v in vals):
            say(f"    SPACE  excess radius at n = {kk:>2}: {np.mean(vals):+.3f} hops (seeds {np.round(vals, 3).tolist()})")
    say(f"    SPACE  b (excess = a + b ln n): {bs.mean():+.3f}  (seeds {np.round(bs, 3).tolist()})   "
        f"Einstein's sign is +")
    say(f"    SPACE  ring's growth for each step, share x n: {gs.mean():+.3f}  (seeds {np.round(gs, 3).tolist()})   "
        f"Einstein's sign is - (short)")
    clock_xd = []
    for key in rows[0][2]:
        mid = np.mean([r_[2][key][0] for r_ in rows])
        rel = np.mean([r_[3][key][0] for r_ in rows])
        relxd = np.mean([r_[3][key][1] for r_ in rows])
        clock_xd.append(relxd)
        made = np.mean([r_[4][key] for r_ in rows])
        say(f"    CLOCK  links at d = {key[0]:>2} to {key[1]:>2}: longer by {mid:+.4f} (middle only), {rel:+.4f} "
            f"(after the pull toward old lengths); share x d = {relxd:+.3f}; points removed or added there "
            f"{made:.3f}; extra length for each unit of that share {rel / made if made else float('nan'):+.2f}")
    summary[name] = (bs.mean(), float(np.mean(clock_xd)))

say()
say("SUMMARY (space half = b, in hops; clock half = links' extra length x d, in link lengths; Einstein has both +)")
for name, (bsp, bcl) in summary.items():
    ratio = bsp / bcl if bcl else float("nan")
    say(f"    {name}: space {bsp:+.3f}, clock {bcl:+.3f}, ratio {ratio:+.2f}; "
        + (f"light's bending (1 + ratio) / 2 = {(1 + ratio) / 2:+.2f} of the measured value" if bcl > 0
           else "clocks run FAST near the mass, so nothing falls toward it"))

OUT.parent.mkdir(exist_ok=True)
OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
print(f"\nwritten: {OUT}", file=sys.stderr)
