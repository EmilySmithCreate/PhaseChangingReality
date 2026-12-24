"""A look (sandbox, rule 16), 23 December 2026: the six faces of the cube combining at once, and in two steps.

Her words (notebook, 23 December, later still), on our sentence "One color loses a point before the other
does": "I don't think so, the curl has an anticurl making a horseshoe shape. I'd expect the 6 faces with each
pair of same color points combining at once. into a single dot pair at once, at least on average. it may also be
5 faces combining if the process were to go in 2 steps, the first twist reduces 6 pairs to 1 pair and the second
removes that last one."

How it is read (ours): every face of the cube holds one pair of black points (the ends of its curl, the black
diagonal) and one pair of white points (the ends of its anti-curl). "Combining" = the two points of a pair
becoming one point. "A single dot pair" = one black dot and one white dot. Counting only; no lengths, no angles.

EXPECTATIONS, written before computing:
  A1. The six black pairs are the six ways of choosing two of the cube's four black corners, one for each face
      (and the same for white). So all six combining leaves ONE black dot and ONE white dot: 8 points become 2,
      three of each color gone, neither color first.
  A2. Five cannot combine without the sixth: of the 6 ways of leaving one face out, all 6 already leave one
      dot of that color. The same for any four faces (15 of 15). For three faces: 16 of the 20 choices already
      make one dot; the 4 that do not are the three faces round one corner of the other color.
  A3. In a block of the web: the black dot then holds 12 links to points outside the cube and the white dot 12,
      to 24 different points (12 white, 12 black), 4 beyond each face; the wiring is still two-colored (every
      link black to white).
  A4. Her second step, the last pair removed: 24 loose ends are left, 12 on white points and 12 on black. Joined
      STRAIGHT across the gap (each point beyond a face to the point beyond the opposite face on the same line)
      every one of the 12 new links joins black to white: with all eight points gone no twist is needed for the
      colors. (With the cube's faces glued to each other and the corners kept, the straight shift put black on
      white: `one_cube_closure_look.py`, 23 December.)

RUN 1 (output faces_at_once_look_2026-12-23.txt): A1 to A4 all HELD.

Added after run 1 and before it was computed, from her count of 22 December as the handoff gives it ("Twist and
shift the top 'so that black meets black and white meets white': 4 dark matter and 4 dark antimatter loops.
Collapse the square the same way: 1 more of each") beside today's "the first twist reduces 6 pairs to 1 pair and
the second removes that last one":
  A5. Two steps. Step 1, the top face brought down onto the bottom face: straight down, 0 of the 4 top points
      land on their own color; by a quarter turn either way, 4 of 4. After a quarter turn 8 points are 4 (2 black,
      2 white: one square). Of the six black pairs, 2 have become a single dot and the other 4 (the top's, the
      bottom's and two side faces') have become one and the same pair, the black pair of the square that is
      left; the same for white; and on every side face exactly one color's pair has become a dot (black on two
      side faces, white on the other two). So six pairs have become ONE pair, of each color. Step 2, that
      square's two pairs each becoming a dot: one black dot and one white dot, the same end as all six at once.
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


def merged_count(points, pairs):
    """Number of dots left when the two ends of every pair in `pairs` become one."""
    parent = {p: p for p in points}

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a

    for a, b in pairs:
        parent[find(a)] = find(b)
    return len({find(p) for p in points})


def main():
    corners = list(itertools.product((0, 1), repeat=3))
    faces = []
    for axis in range(3):
        for side in (0, 1):
            faces.append([p for p in corners if p[axis] == side])
    say("A look, 23 December 2026: the six faces combining at once, and in two steps (counting only)")
    say()
    ok = {}

    # A1
    res = {}
    for col, name in ((0, "black"), (1, "white")):
        pts = [p for p in corners if color(p) == col]
        pairs = [tuple(p for p in f if color(p) == col) for f in faces]
        all_pairs = {frozenset(c) for c in itertools.combinations(pts, 2)}
        res[name] = (pts, pairs, {frozenset(p) for p in pairs} == all_pairs, merged_count(pts, pairs))
        say("A1. %s: %d corners; the six faces hold %d different pairs of them; these are all the ways of choosing"
            " two: %s; all six combined leave %d dot" % (name, len(pts), len({frozenset(p) for p in pairs}),
                                                         res[name][2], res[name][3]))
    ok["A1"] = all(r[2] and r[3] == 1 and all(len(p) == 2 for p in r[1]) for r in res.values())
    say("A1 %s" % ("HELD" if ok["A1"] else "FAILED"))
    say()

    # A2
    pts, pairs = res["black"][0], res["black"][1]
    tally = {}
    not_one = []
    for k in (5, 4, 3, 2, 1):
        sets = list(itertools.combinations(range(6), k))
        one = [s for s in sets if merged_count(pts, [pairs[i] for i in s]) == 1]
        tally[k] = (len(one), len(sets))
        say("A2. %d faces combining: %d of the %d choices already leave one black dot" % (k, len(one), len(sets)))
        if k == 3:
            for s in sets:
                if s not in one:
                    common = set(corners)
                    for i in s:
                        common &= set(faces[i])
                    not_one.append((s, sorted(common)))
    say("    the choices of three that do not: %s"
        % "; ".join("faces %s, sharing the corner %s (%s)" % (s, c[0] if c else "-", "white" if c and color(c[0]) else "black")
                    for s, c in not_one))
    ok["A2"] = tally[5] == (6, 6) and tally[4] == (15, 15) and tally[3] == (16, 20) and \
        all(len(c) == 1 and color(c[0]) == 1 for _, c in not_one)
    say("A2 %s" % ("HELD" if ok["A2"] else "FAILED"))
    say()

    # A3
    steps = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    out = {0: [], 1: []}                                  # by the cube corner's color: the outside ends
    for p in corners:
        for d in steps:
            q = tuple(a + b for a, b in zip(p, d))
            if q not in corners:
                out[color(p)].append((p, q))
    ends = [q for c in (0, 1) for _, q in out[c]]
    two_colored = all(color(p) != color(q) for c in (0, 1) for p, q in out[c])
    per_face = {}
    for c in (0, 1):
        for p, q in out[c]:
            axis = [i for i in range(3) if p[i] != q[i]][0]
            per_face[(axis, q[axis])] = per_face.get((axis, q[axis]), 0) + 1
    say("A3. links from the black dot to outside points: %d; from the white dot: %d; different outside points: %d"
        " (%d white, %d black); beyond each face: %s; every link black to white: %s"
        % (len(out[0]), len(out[1]), len(set(ends)), sum(color(q) for q in set(ends)),
           sum(1 - color(q) for q in set(ends)), sorted(set(per_face.values())), two_colored))
    ok["A3"] = len(out[0]) == 12 and len(out[1]) == 12 and len(set(ends)) == 24 and two_colored and \
        set(per_face.values()) == {4} and sum(color(q) for q in set(ends)) == 12
    say("A3 %s" % ("HELD" if ok["A3"] else "FAILED"))
    say()

    # A4
    new = []
    for axis in range(3):
        for a in (0, 1):
            for b in (0, 1):
                lo, hi = [0, 0, 0], [0, 0, 0]
                others = [i for i in range(3) if i != axis]
                lo[others[0]] = hi[others[0]] = a
                lo[others[1]] = hi[others[1]] = b
                lo[axis], hi[axis] = -1, 2
                new.append((tuple(lo), tuple(hi)))
    used = [p for pair in new for p in pair]
    say("A4. the last pair removed: loose ends %d (on white points %d, on black %d); joined straight across: %d new"
        " links, each standing where 3 links in a row were; each uses two different loose ends: %s; black to"
        " white in %d of %d"
        % (len(ends), sum(color(q) for q in ends), sum(1 - color(q) for q in ends), len(new),
           sorted(used) == sorted(ends), sum(color(a) != color(b) for a, b in new), len(new)))
    ok["A4"] = len(new) == 12 and sorted(used) == sorted(ends) and all(color(a) != color(b) for a, b in new)
    say("A4 %s" % ("HELD" if ok["A4"] else "FAILED"))
    say()

    # A5: two steps
    top = [p for p in corners if p[2] == 1]
    turns = {
        "straight down": lambda p: (p[0], p[1], 0),
        "a quarter turn one way": lambda p: (p[1], 1 - p[0], 0),
        "a quarter turn the other way": lambda p: (1 - p[1], p[0], 0),
    }
    ok5 = True
    for name, f in turns.items():
        img = {p: f(p) for p in top}
        same = sum(color(p) == color(q) for p, q in img.items())
        say("A5. the top brought onto the bottom, %s: %d of 4 top points land on their own color" % (name, same))
        ok5 &= same == (0 if name == "straight down" else 4)
        if same != 4:
            continue
        where = {p: img.get(p, p) for p in corners}
        left = sorted(set(where.values()))
        nb, nw = sum(1 - color(p) for p in left), sum(color(p) for p in left)
        say("    points left: %d (%d black, %d white)" % (len(left), nb, nw))
        ok5 &= (len(left), nb, nw) == (4, 2, 2)
        for col, cname in ((0, "black"), (1, "white")):
            dots, kept, side_dot = 0, set(), 0
            for i, fc in enumerate(faces):
                a, b = [where[p] for p in fc if color(p) == col]
                if a == b:
                    dots += 1
                    side_dot += 1 if i < 4 else 0         # faces 0..3 are the four side faces
                else:
                    kept.add(frozenset((a, b)))
            say("    %s: of the six pairs %d have become a single dot (on side faces: %d) and the other %d have become"
                " %d pair" % (cname, dots, side_dot, 6 - dots, len(kept)))
            ok5 &= dots == 2 and side_dot == 2 and len(kept) == 1
        both = sum(1 for fc in faces[:4]
                   if len({where[p] for p in fc if color(p) == 0}) == 1 and len({where[p] for p in fc if color(p) == 1}) == 1)
        one = sum(1 for fc in faces[:4]
                  if (len({where[p] for p in fc if color(p) == 0}) == 1) != (len({where[p] for p in fc if color(p) == 1}) == 1))
        say("    side faces on which exactly one color's pair has become a dot: %d of 4 (both colors': %d)" % (one, both))
        ok5 &= one == 4 and both == 0
        # step 2: the square's two pairs each become a dot
        final = {}
        for p in left:
            final[p] = color(p)
        say("    step 2, the square's black pair and white pair each becoming a dot: %d dots (1 black, 1 white)"
            % len(set(final.values())))
        ok5 &= len(set(final.values())) == 2
    ok["A5"] = ok5
    say("A5 %s" % ("HELD" if ok5 else "FAILED"))

    base = Path(__file__).parent / "out" / "faces_at_once_look_2026-12-23"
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
