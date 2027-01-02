"""31 December 2026 (UTC): the sign of a charge by the twist's own direction (hers)

A LOOK, not a result (rule 16): arithmetic on the makeups in thirds, and a count on eight example rings.

HER WORDS (31 December 2026, UTC; she quoted our sentence and answered): "Your mirror-image antiparticle
fits if charge goes by the twist's own direction. yes this makes sense."

HOW IT IS READ (ours, hers to correct). The sign of a charge is the direction the twist itself turns, a
third of a charge for each third of twist. A mirror reverses every twist and the hand of every coil
(exact; the record's). So the mirror image of a particle has every charge reversed, which is what she
said "yes" to on 30 December: an antiparticle is the mirror image of its particle.

WHAT IT USES
  Her ladder for the thirds on each curl: an up two one way, a down one the other way, an electron three,
  a neutrino two each way on one curl. A strange quark is not in her picture: one third, as print's
  charge of a third, is ours (marked s).
  The closing rule (exact; `tape_closing_proof_look.py`): a loop closes as tape only with both nets zero,
  and then its twists add to a whole number of turns, three thirds to a turn.
  Print (general knowledge, to verify): the neutral pion is its own antiparticle; the neutron, the lambda
  and the neutral delta are not; whether a neutrino is its own antiparticle is not known.
  Measured, read 31 December 2026 from the Particle Data Group's service (edition 2026): an electron's and
  a positron's charges add to less than 4e-08 of a charge [S003DQ].
  The eight example rings of `docs/handoffs/geometry_handover_2026-12-31/geometry.json`.

CHECKS, written before the run
  M1  With the sign by the twist's own direction, a mirror gives each particle of the table the opposite
      charge, and the charges of the table are the measured ones. (Arithmetic; the mirror part cannot
      fail, the table part can.)
  M2  Of the neutral particles of the table, the ones whose makeup in signed thirds comes back the same
      under a mirror are the neutrino and the neutral pion, and no other. (Could fail: the table decides.
      Set beside print: the neutral pion is its own antiparticle, the neutron, lambda and neutral delta
      are not, the neutrino is open.)
  M3  By the twist's own direction every set of twists that lets a loop close carries a whole charge. By
      the twist's direction relative to the hand of the coil it sits on, some sets that close carry a
      charge that is not whole. (The first is an identity; the second could fail: counted on two and
      three sites, one to four thirds each, either way, hands of both kinds.)
  M4  No guess, a count: how many of the handover's eight example rings are, as paths, their own mirror
      image. Counted two ways: "on the lattice" (the mirrored path brought back onto the path by one of
      the cube's 24 rotations, a shift along the ring, and going round either way), and "in space" (by
      any rotation at all: every distance between two points the same, and every box on three points
      from the first of the same signed volume). The first is the stricter.
"""
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

# signed thirds of twist, one tuple for each curl that holds twist ("s": a strange quark, ours)
MAKEUP = {
    "electron": [(-3,)],
    "neutrino": [(2, -2)],
    "proton": [(2,), (2,), (-1,)],
    "neutron": [(2,), (-1,), (-1,)],
    "lambda": [(2,), (-1,), ("s", -1)],
    "delta ++": [(2,), (2,), (2,)],
    "delta +": [(2,), (2,), (-1,)],
    "delta 0": [(2,), (-1,), (-1,)],
    "delta -": [(-1,), (-1,), (-1,)],
    "omega -": [("s", -1), ("s", -1), ("s", -1)],
    "pion +": [(2,), (1,)],
    "pion 0": [(2,), (-2,)],
    "pion -": [(-2,), (-1,)],
    "kaon -": [(-2,), ("s", -1)],
    "rho -": [(-2,), (-1,)],
}
MEASURED_CHARGE = {
    "electron": -1, "neutrino": 0, "proton": 1, "neutron": 0, "lambda": 0, "delta ++": 2, "delta +": 1,
    "delta 0": 0, "delta -": -1, "omega -": -1, "pion +": 1, "pion 0": 0, "pion -": -1, "kaon -": -1,
    "rho -": -1,
}


def thirds(curl):
    return [t for t in curl if t != "s"]


def charge(makeup):
    return F(sum(sum(thirds(c)) for c in makeup), 3)


def mirror(makeup):
    return [tuple(("s" if t == "s" else -t) for t in c) for c in makeup]


def canon(makeup):
    return sorted(tuple(sorted(c, key=str)) for c in makeup)


results = []


def held(name, ok):
    results.append((name, ok))
    print(f"  {name}: {'held' if ok else 'FAILED'}")


print("M1  a mirror and the charge, by the twist's own direction")
ok1 = True
for name, mk in MAKEUP.items():
    q, qm = charge(mk), charge(mirror(mk))
    ok1 &= (qm == -q) and (q == MEASURED_CHARGE[name])
    print(f"  {name:9s} thirds {str(mk):34s} charge {str(q):>3s}  mirror image {str(qm):>3s}  "
          f"measured {MEASURED_CHARGE[name]:>2d}")
held("M1", ok1)

print("M2  neutral particles that come back the same under a mirror, by makeup alone")
same = [n for n, mk in MAKEUP.items() if charge(mk) == 0 and canon(mirror(mk)) == canon(mk)]
other = [n for n, mk in MAKEUP.items() if charge(mk) == 0 and canon(mirror(mk)) != canon(mk)]
print("  the same:", same)
print("  not the same:", other)
held("M2", sorted(same) == ["neutrino", "pion 0"])

print("M3  whole charge on a loop that closes")
sizes = [t for t in range(-4, 5) if t != 0]
for n in (2, 3):
    closing = own_frac = rel_frac = rel_sets = 0
    for ts in itertools.product(sizes, repeat=n):
        if sum(ts) % 3:
            continue
        closing += 1
        own_frac += (sum(ts) % 3 != 0)
        for hs in itertools.product((1, -1), repeat=n):
            rel_sets += 1
            rel_frac += (sum(h * t for h, t in zip(hs, ts)) % 3 != 0)
    print(f"  {n} sites: {closing} sets of twists close; by own direction {own_frac} carry a charge that "
          f"is not whole; relative to the coil's hand {rel_frac} of {rel_sets} (set and hands) do")
    if n == 2:
        ok3 = own_frac == 0 and rel_frac > 0
    else:
        ok3 &= own_frac == 0 and rel_frac > 0
print("  an example: one third on a right-handed stretch and two thirds the same way on a left-handed one")
print("  close (three thirds); by own direction the charge is 1, relative to the hands it is -1/3.")
held("M3", ok3)

print("M4  the eight example rings and their mirror images (a count, no guess)")


def rotations():
    out = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            m = [[0] * 3 for _ in range(3)]
            for i in range(3):
                m[i][perm[i]] = signs[i]
            det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                   - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                   + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            if det == 1:
                out.append(m)
    return out


ROTS = rotations()
assert len(ROTS) == 24


def apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def same_path(a, b):
    """True if the closed run of steps b is a, started anywhere, going round either way."""
    n = len(a)
    if len(b) != n:
        return False
    back = [tuple(-x for x in v) for v in reversed(b)]
    for seq in (b, back):
        for k in range(n):
            if all(a[i] == seq[(i + k) % n] for i in range(n)):
                return True
    return False


def points(steps):
    out, p = [], (0, 0, 0)
    for v in steps:
        out.append(p)
        p = tuple(a + b for a, b in zip(p, v))
    assert p == (0, 0, 0)
    return out


def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def shape(pts):
    """Dot products and signed volumes from the first point: equal for two runs of points exactly when
    one is the other turned by a rotation and shifted."""
    r = [tuple(a - b for a, b in zip(p, pts[0])) for p in pts[1:]]
    gram = tuple(sum(a * b for a, b in zip(u, v)) for u in r for v in r)
    vols = tuple(det3(u, v, w) for u, v, w in itertools.combinations(r, 3))
    return gram, vols


def own_in_space(steps):
    pts = points(steps)
    mir = [(-p[0], p[1], p[2]) for p in pts]
    n = len(pts)
    target = shape(pts)
    for seq in (mir, mir[::-1]):
        for k in range(n):
            if shape(seq[k:] + seq[:k]) == target:
                return True
    return False


geo = json.loads((Path(__file__).resolve().parent.parent / "docs" / "handoffs"
                  / "geometry_handover_2026-12-31" / "geometry.json").read_bytes().decode("utf-8"))
own = own_space = 0
for ring in geo["example_rings"]:
    steps = [tuple(v) for v in ring["steps"]]
    mirrored = [(-v[0], v[1], v[2]) for v in steps]
    is_own = any(same_path(steps, [apply(m, v) for v in mirrored]) for m in ROTS)
    # a path is always itself under some rotation: the identity
    assert any(same_path(steps, [apply(m, v) for v in steps]) for m in ROTS)
    in_space = own_in_space(steps)
    assert in_space or not is_own
    own += is_own
    own_space += in_space
    print(f"  {ring['id']:5s} {len(steps):3d} steps  its own mirror image on the lattice: "
          f"{'yes' if is_own else 'no ':3s}  in space: {'yes' if in_space else 'no ':3s}  ({ring['note'][:58]})")
print(f"  {own} of {len(geo['example_rings'])} are their own mirror image on the lattice, "
      f"{own_space} in space")

print()
n_held = sum(ok for _, ok in results)
print(f"{n_held} of {len(results)} checks held; M4 is a count. A look: it can kill, not crown.")
