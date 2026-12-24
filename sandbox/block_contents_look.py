"""A look (sandbox, rule 16), 23 December 2026: what a block holds and what turn its closing asks for, for one
cube, a 1 x 1 x 2 body and a 2 x 2 x 2 cube. Counting only.

Her words (notebook, 23 December, later still): "what changes if a photon half curl moves through a 1x1x2 body
so that collapse would need a 2x2x2 cube to eliminate the bodies creating matter but that would create regular
photons which does not happen."

Her objects, as `HYPOTHESIS.md` has them: dark twist in halves on the FACE diagonals (1, 1, 0); light on the BODY
diagonals (1, 1, 1); matter twist in thirds on the BOX diagonals, "the 1 x 1 x 2 diagonals" (1, 1, 2). How the
message is read (ours): if the half curl rode a 1 x 1 x 2 body, the collapse that removes such bodies would have
to take a 2 x 2 x 2 cube, which holds matter's diagonals, so matter and antimatter would be made and would cancel
into ordinary photons; gravity is not seen to make light; so the block is the single cube.

EXPECTATIONS, written before computing:
  B1. Diagonals lying wholly inside each block (face / body / box):
        one cube       12 / 4 / 0      (face: 6 black, 6 white)
        1 x 1 x 2      22 / 8 / 4      (box: 2 black, 2 white)
        2 x 2 x 2      72 / 32 / 48    (box: 24 black, 24 white)
      So the single cube is the only one of the three whose collapse touches no diagonal of matter's; the
      smallest block that holds one is 1 x 1 x 2 and the smallest CUBE that holds one is 2 x 2 x 2.
  B2. The turn the colors ask for when a face is carried onto the opposite face (every point landing on its
      own color), among the ways of laying the face on its opposite without turning it over:
        one cube: straight no; quarter turn yes (both ways); half turn no.
        1 x 1 x 2, the long way (the square ends, 2 apart): straight yes; quarter turn no; half turn yes.
        1 x 1 x 2, the short ways (the 1 x 2 faces, 1 apart): straight no; half turn yes (a quarter turn does
        not lay a 1 x 2 face on itself).
        2 x 2 x 2: straight yes, and every turn yes.
      So the quarter turn is asked for by the single cube only; a 1 x 1 x 2 body asks for half turns, and a
      2 x 2 x 2 cube for none, which leaves it no hand.

RUN 1 (output block_contents_look_2026-12-23.txt): B1 and B2 HELD.

A CORRECTION OF OURS, the same day. From B1 we wrote, in the notebook and to her, that the single cube's
collapse "touches no diagonal of matter's". B1 counts only diagonals lying WHOLLY inside a block. A box diagonal
is 1 x 1 x 2 and always lies across two cubes, so some pass THROUGH a single cube without lying inside it.
B3, added after a scratch count had already shown the answer (so it is a record, not a prediction): 24 box
diagonals pass through one cube, each with exactly one end on a corner of it, 12 black and 12 white; they are
the four diagonals of each of the six 1 x 1 x 2 bodies the cube is half of.
"""
import itertools
import sys
from pathlib import Path

lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def color(p):
    return sum(p) % 2                                     # 0 black, 1 white


def diagonals(dims, kind):
    """Undirected diagonals of one kind lying wholly inside the block: list of (start, end)."""
    pts = set(itertools.product(*[range(d + 1) for d in dims]))
    steps = set()
    for perm in set(itertools.permutations(kind)):
        for signs in itertools.product((1, -1), repeat=3):
            steps.add(tuple(a * b for a, b in zip(perm, signs)))
    found = set()
    for p in pts:
        for d in steps:
            q = tuple(a + b for a, b in zip(p, d))
            if q in pts:
                found.add(frozenset((p, q)))
    return [tuple(sorted(f)) for f in found]


def face_maps(w, h):
    """The ways of laying a w x h face on itself without turning it over: name -> map on (u, v)."""
    maps = {"straight": lambda u, v: (u, v), "half turn": lambda u, v: (w - u, h - v)}
    if w == h:
        maps["quarter turn one way"] = lambda u, v: (v, w - u)
        maps["quarter turn the other way"] = lambda u, v: (h - v, u)
    return maps


def closing(dims, axis):
    """For the pair of faces across `axis`: which ways land every point of one face on its own color on the
    other."""
    others = [i for i in range(3) if i != axis]
    w, h = dims[others[0]], dims[others[1]]
    res = {}
    for name, f in face_maps(w, h).items():
        good = True
        for u in range(w + 1):
            for v in range(h + 1):
                p = [0, 0, 0]
                p[others[0]], p[others[1]], p[axis] = u, v, dims[axis]
                uu, vv = f(u, v)
                q = [0, 0, 0]
                q[others[0]], q[others[1]], q[axis] = uu, vv, 0
                good &= color(p) == color(q)
        res[name] = good
    return res


def main():
    say("A look, 23 December 2026: what a block holds and what turn its closing asks for (counting only)")
    say()
    kinds = (("face", (1, 1, 0)), ("body", (1, 1, 1)), ("box", (1, 1, 2)))
    blocks = (("one cube", (1, 1, 1)), ("1 x 1 x 2", (1, 1, 2)), ("2 x 2 x 2", (2, 2, 2)))
    want = {"one cube": (12, 4, 0), "1 x 1 x 2": (22, 8, 4), "2 x 2 x 2": (72, 32, 48)}
    ok1 = True
    say("B1. Diagonals wholly inside each block")
    for name, dims in blocks:
        got = []
        parts = []
        for kname, k in kinds:
            ds = diagonals(dims, k)
            bb = sum(1 for a, b in ds if color(a) == 0 and color(b) == 0)
            ww = sum(1 for a, b in ds if color(a) == 1 and color(b) == 1)
            bw = len(ds) - bb - ww
            got.append(len(ds))
            parts.append("%s %d (black to black %d, white to white %d, black to white %d)" % (kname, len(ds), bb, ww, bw))
            if kname in ("face", "box"):
                ok1 &= bb == ww and bw == 0
            else:
                ok1 &= bb == 0 and ww == 0
        say("    %-10s %s" % (name, "; ".join(parts)))
        ok1 &= tuple(got) == want[name]
    say("B1 %s" % ("HELD" if ok1 else "FAILED"))
    say()

    say("B2. Carrying a face onto the opposite face: does every point land on its own color?")
    exp = {
        ("one cube", 0): {"straight": False, "half turn": False, "quarter turn one way": True, "quarter turn the other way": True},
        ("1 x 1 x 2", 2): {"straight": True, "half turn": True, "quarter turn one way": False, "quarter turn the other way": False},
        ("1 x 1 x 2", 0): {"straight": False, "half turn": True},
        ("1 x 1 x 2", 1): {"straight": False, "half turn": True},
        ("2 x 2 x 2", 0): {"straight": True, "half turn": True, "quarter turn one way": True, "quarter turn the other way": True},
    }
    ok2 = True
    for name, dims in blocks:
        for axis in range(3):
            res = closing(dims, axis)
            others = [dims[i] for i in range(3) if i != axis]
            say("    %-10s faces %d x %d, %d apart: %s"
                % (name, others[0], others[1], dims[axis], "; ".join("%s %s" % (k, "yes" if v else "no") for k, v in res.items())))
            key = (name, axis) if (name, axis) in exp else (name, 0)
            ok2 &= res == exp[key]
    say("B2 %s" % ("HELD" if ok2 else "FAILED"))
    say()

    # B3: box diagonals passing through one cube
    import numpy as np
    corners = set(itertools.product((0, 1), repeat=3))
    steps = set()
    for perm in set(itertools.permutations((1, 1, 2))):
        for signs in itertools.product((1, -1), repeat=3):
            steps.add(tuple(a * b for a, b in zip(perm, signs)))
    ts = np.linspace(0, 1, 2001)[1:-1]
    through = set()
    for p in itertools.product(range(-3, 5), repeat=3):
        for h in steps:
            pts = np.array(p)[None, :] + ts[:, None] * np.array(h)[None, :]
            if np.all((pts > 1e-9) & (pts < 1 - 1e-9), axis=1).any():
                through.add(frozenset((p, tuple(a + b for a, b in zip(p, h)))))
    ends = sorted({len(k & corners) for k in through})
    blacks = sum(1 for k in through if color(next(iter(k))) == 0)
    say("B3. box diagonals passing through one cube: %d; ends on the cube's corners: %s of 2; black %d, white %d"
        % (len(through), ends, blacks, len(through) - blacks))
    say("B3 %s" % ("as the scratch count" if (len(through), ends, blacks) == (24, [1], 12) else "DIFFERS from the scratch count"))

    base = Path(__file__).parent / "out" / "block_contents_look_2026-12-23"
    out_path = Path(str(base) + ".txt")
    k = 2
    while out_path.exists():                              # results are append-only: never overwrite an output
        out_path = Path(str(base) + "_run%d.txt" % k)
        k += 1
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print("written:", out_path)


if __name__ == "__main__":
    sys.exit(main())
