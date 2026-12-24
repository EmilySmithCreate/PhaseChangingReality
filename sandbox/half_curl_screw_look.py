"""A look (sandbox, rule 16), 23 December 2026: the path in her drawing IMG_3433 ("1/2 curl = dark photon", "faces").

Her words (notebook, 23 December, later): "the dark photon contains a half curl that moves around the faces of the
1x1x4 space section"; "im imacining the body diagonals as the traveling lane with the thing traveling being a half
curl moving along at the speed of light by bending the diagonal that it is riding".

The drawing, as read from the positions (ours; hers to confirm): a column of cubes one cube wide; a shaded leaf on
the front face of the first cube from its lower left corner (circled) up to the right; one on the right face of the
next cube; one on the back face of the next; one on the left face of the fourth, ending at a circled corner straight
above the first. An arrow up the side. So: a screw of face diagonals, one face a cube, round the column.

Units: a cube edge is 1. Light's published rule on the body diagonals moves one body diagonal (length sqrt 3) each
tick and its waves travel at 1 cube edge a tick in every direction (checked 22 December, the rule search's stage 0:
"speed 1.0000 in units where a step is 1.732 long").

EXPECTATIONS, written before computing:
  E1. The drawn path is 4 face-diagonal steps, every point on it the same color, ending on the starting corner's
      own vertical edge 4 cubes up. It has a mirror twin of the other hand; the two wind opposite ways.
  E2. If a hop takes ONE TICK whatever the diagonal, the screw climbs exactly 1 cube edge a tick: light's speed.
  E3. If a hop takes time in proportion to the diagonal's length (her rule of 22 December), the screw climbs at
      sqrt(3/2) = 1.2247 of light's speed.
  E4. Other lanes on the face web, one tick a hop: straight along a face diagonal, 1.4142 of light's speed; a
      3-step screw round a body diagonal, 2/sqrt(3) = 1.1547. Only the 4-step screw round a cube edge's direction
      gives exactly 1.
Kinds: exact arithmetic on positions. A single path is not a wave; nothing here says a wave of such paths has one
speed in every direction.
"""
import itertools
import math
from pathlib import Path

OUT = Path(__file__).parent / "out" / "half_curl_screw_look_2026-12-23.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def walk(steps, start=(0, 0, 0)):
    p, pts = start, [start]
    for s in steps:
        p = tuple(a + b for a, b in zip(p, s))
        pts.append(p)
    return pts


def length(v):
    return math.sqrt(sum(x * x for x in v))


FACE = [s for s in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in s) == 2]
LIGHT = 1.0                               # cube edges a tick, the published body-diagonal rule's wave speed
BODY = math.sqrt(3)

say("A look, 23 December 2026: the half curl's path in her drawing")
say()
drawn = [(1, 0, 1), (0, 1, 1), (-1, 0, 1), (0, -1, 1)]          # front, right, back, left faces; one cube each
twin = [(0, 1, 1), (1, 0, 1), (0, -1, 1), (-1, 0, 1)]           # the mirror hand from the same corner
for name, st in [("as drawn", drawn), ("mirror twin", twin)]:
    pts = walk(st)
    colors = {sum(p) % 2 for p in pts}
    # which side face each step lies on: the coordinate that does not change, and its value
    faces = []
    for a, b in zip(pts, pts[1:]):
        k = [i for i in range(2) if a[i] == b[i]][0]
        faces.append(("x" if k == 0 else "y") + "=%d" % a[k])
    # sense of winding: sign of the turn of the horizontal position about the column's axis (1/2, 1/2)
    turn = 0.0
    for a, b in zip(pts, pts[1:]):
        ax, ay, bx, by = a[0] - .5, a[1] - .5, b[0] - .5, b[1] - .5
        turn += math.atan2(ax * by - ay * bx, ax * bx + ay * by)
    say("%-11s points %s" % (name, pts))
    say("            faces %s; one color: %s; ends at %s; turns %+.0f degrees while climbing %d"
        % (faces, len(colors) == 1, pts[-1], math.degrees(turn), pts[-1][2]))
e1 = walk(drawn)[-1] == (0, 0, 4) and all(s in FACE for s in drawn)
say("E1 %s" % ("HELD" if e1 else "FAILED"))
say()


def lane(name, steps):
    adv = length(walk(steps)[-1])
    n = len(steps)
    path = sum(length(s) for s in steps)
    one_tick = adv / n / LIGHT                                  # every hop one tick
    by_len = (adv / path) / (LIGHT / BODY)                      # hop time = length; light's hop then takes sqrt 3
    say("    %-44s %d hops, advance %.4f, path %.4f: one tick a hop %.4f of light; time by length %.4f of light"
        % (name, n, adv, path, one_tick, by_len))
    return one_tick, by_len


say("Lanes on the face web against light (1 cube edge a tick):")
a, b = lane("4-step screw round a cube edge's direction (drawn)", drawn)
c, _ = lane("straight along a face diagonal", [(1, 1, 0)])
d, _ = lane("3-step screw round a body diagonal", [(1, 1, 0), (0, 1, 1), (1, 0, 1)])
say("E2 %s (%.6f)   E3 %s (%.6f against %.6f)   E4 %s"
    % ("HELD" if abs(a - 1) < 1e-12 else "FAILED", a,
       "HELD" if abs(b - math.sqrt(1.5)) < 1e-12 else "FAILED", b, math.sqrt(1.5),
       "HELD" if abs(c - math.sqrt(2)) < 1e-12 and abs(d - 2 / math.sqrt(3)) < 1e-12 else "FAILED"))

OUT.parent.mkdir(exist_ok=True)
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written:", OUT)
