"""SANDBOX LOOK (20 November 2026; rule 16: exact, no chain, nothing random). Her words (verbatim in
sandbox/NOTEBOOK.md): "i was thinking in flat space, points and edges are free but they come only in full rows or
rows between 2 matching flaws."

T54's patches were square (k rows of k + 1 columns), so "16 k of uncurl" could not say whether the uncurl counts
rows or columns. Here the same exact patch (scripts/exact_t54_patch.helix_switch on the curled slab 4 x 12 x 12)
is made r rows deep and m switches long, the two changed separately. The toy's energy is 4 * uncurl + 4 (lambda -
1) * curl, so the energy at lambda = 1 and at lambda = 2 gives the uncurl made, U, and the curl changed, C.

WRITTEN BEFORE COMPUTING (ours):
  Z1. U counts rows, not length: U = 16 r for every length m up to L - 2. Each opened row has two ends, each end
      a flaw of 8 uncurl; the row's inside adds none.
  Z2. C is the opened columns' points: C = -4 r (m + 1).
  Z3. A row opened all the way round (m = L) has no ends and makes no uncurl at all: U = 0, C = -4 r L.
So at lambda = 1 an opened row of any length costs 64, its two end flaws, and a full row costs nothing.

Usage: python sandbox/rows_between_flaws_look.py    (writes sandbox/out/rows_between_flaws_look_2026-11-20.txt)
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
from graphity.cqg_d import hamiltonian, is_valid, torus          # noqa: E402
from exact_t54_patch import helix_switch                         # noqa: E402

L = 12
CASES = [(1, 1), (1, 2), (1, 3), (1, 6), (1, 10), (1, 11), (1, 12), (2, 5), (3, 1), (3, 5), (5, 2), (2, 12), (12, 12)]


def main():
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    out = Path(__file__).resolve().parent / "out" / "rows_between_flaws_look_2026-11-20.txt"
    if out.exists():
        raise SystemExit(f"{out} exists; results are append-only")

    adj0, _ = torus([4, L, L])
    e1, e2 = float(hamiltonian(adj0, 1.0)), float(hamiltonian(adj0, 2.0))
    say(f"the curled slab 4 x {L} x {L}: energy {e1} at lambda = 1, {e2} at lambda = 2 (its curl: {(e2 - e1) / 4:.0f})")
    say()
    say(f"{'rows r':<7} {'length m':<9} {'valid':<6} {'U (uncurl made)':<16} {'16 r':<6} {'C (curl changed)':<17} {'-4 r (m+1)':<11} {'cost at lambda = 1':<19} note")
    for r, m in CASES:
        adj = adj0.copy()
        for x in range(m):
            for y in range(r):
                helix_switch(adj, L, x, y)
        d1, d2 = float(hamiltonian(adj, 1.0)) - e1, float(hamiltonian(adj, 2.0)) - e2
        U, C = d1 / 4, (d2 - d1) / 4
        note = "all the way round" if m == L else ("one short of all the way round" if m == L - 1 else "")
        say(f"{r:<7} {m:<9} {str(bool(is_valid(adj))):<6} {U:<16.0f} {16 * r:<6} {C:<17.0f} {-4 * r * (m + 1):<11} {d1:<19.0f} {note}")

    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
