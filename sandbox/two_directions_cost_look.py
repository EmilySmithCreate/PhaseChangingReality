"""A look (sandbox, rule 16), 20 November 2026: does curling two directions cost the same as curling one?

Her words of 20 November 2026 (verbatim in sandbox/NOTEBOOK.md): "The two curls are always made together (curl and
anticurl, particles and antiparticles), and curling two directions costs the same as curling one (curl and uncurl."

Exact counting on the six-link wiring only (no state, no dynamics). For each wiring: points N, squares S, and for
every link the number of squares on it; curl = sum over links of (squares - 4) where above 4, uncurl = sum of
(4 - squares) where below 4 (flat six-link space has 4 on every link). The curling cost of the toy's energy is
4 (lambda - 1) curl + 4 uncurl.

Wirings, at sizes L = 6, 8, 10, 12 (L the open length):
  (a)  straight, one curled direction:   torus L x L x 4
  (a2) straight, two curled directions:  torus L x 4 x 4
  (b)  one curled direction glued one-sidedly, one open direction reversed (her plane of 20 November, our gluing)
  (c)  the same, both open directions reversed

EXPECTATIONS, written before computing:
  E1. (a) has curl 1 a point and no uncurl; (a2) has curl 2 a point and no uncurl. So straight, two directions
      cost twice one, at every size. (From the arithmetic in the design brief at L = 6.)
  E2. (b) has curl on 8 L links (48 at L = 6), so 2 / L a point; (c) on 16 links at every size, so 4 / L^2 a point.
  E3. None of the four has any uncurl.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from graphity.cqg_d import torus                                    # noqa: E402
from graphity.u1 import Field                                       # noqa: E402
from one_sided_slab_look import glued_slab                          # noqa: E402
from wilson_line_look import two_colour                             # noqa: E402


def count(adj, colour):
    field = Field(adj, colour)
    on_link = np.asarray(abs(field.B).sum(axis=0)).ravel().astype(int)
    curl = int(np.clip(on_link - 4, 0, None).sum())
    uncurl = int(np.clip(4 - on_link, 0, None).sum())
    return field.n, field.n_squares, int((on_link > 4).sum()), curl, int((on_link < 4).sum()), uncurl


def main():
    out = Path(__file__).resolve().parent / "out" / "two_directions_cost_look_2026-11-20.txt"
    if out.exists():
        raise SystemExit(f"{out} exists; results are append-only")
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    say(f"{'wiring':<40} {'L':<3} {'points':<7} {'squares':<8} {'links above 4':<14} {'curl':<6} "
        f"{'curl a point':<13} {'links below 4':<14} {'uncurl'}")
    for L in (6, 8, 10, 12):
        rows = []
        adj, col = torus([L, L, 4])
        rows.append(("(a) straight, one curled direction", count(adj, col)))
        adj, col = torus([L, 4, 4])
        rows.append(("(a2) straight, two curled directions", count(adj, col)))
        adj, _ = glued_slab(True, False, size=L)
        rows.append(("(b) one-sided, one direction reversed", count(adj, two_colour(adj))))
        adj, _ = glued_slab(True, True, size=L)
        rows.append(("(c) one-sided, both reversed", count(adj, two_colour(adj))))
        for name, (n, s, up, curl, down, uncurl) in rows:
            say(f"{name:<40} {L:<3} {n:<7} {s:<8} {up:<14} {curl:<6} {curl / n:<13.4f} {down:<14} {uncurl}")
        say()
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
