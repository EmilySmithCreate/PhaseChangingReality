"""SANDBOX LOOK (20 November 2026; rule 16: a look, arithmetic on registered numbers already read; no new run).
The first step named in docs/design/bag_in_the_toy_2026-11-20.md: read T54's completed-patch energies against
"points" and "edge".

THE NUMBERS. T54 (registered, read; verdict in RESULTS.md; O118: its numbers are completed-patch energies): the
exact energy dH(k) of the curled slab 4 x L x L with its curled direction opened over a k x k patch of switches
(k + 1 columns by k rows), at five values of lambda, L = 8 and 12. Read from the ARCHIVE, read-only:
../RecreationalPhysics/results/t54_patch_stage1.csv (the untied rows only; the tie is withdrawn).

THE READING. The toy's energy is exactly 4 * uncurl + 4 (lambda - 1) * curl (TOY.md). So at each (L, k) the five
lambdas give two whole numbers: U, the uncurl the patch makes, and C, the curl it changes:
    dH(lambda) = 4 U + 4 (lambda - 1) C.
The question for the brief: does U go as the patch's edge or its inside, and C?

WRITTEN after reading the file's first rows (k = 1 and 2 at L = 8) and before the rest (ours):
  Y1. dH is exactly a straight line in lambda at every (L, k), and U and C are whole numbers.
  Y2. U = 16 k: the uncurl sits on the patch's seam and goes as its EDGE. C = -4 k (k + 1): the curl removed is
      the opened columns' points and goes as its INSIDE. Both hold for every k and both L, until the patch meets
      itself round the slab.
  Y3. So at lambda = 1, where curl is free, the patch costs its edge alone: 64 k.

Usage: python sandbox/t54_points_edge_look.py     (writes sandbox/out/t54_points_edge_look_2026-11-20.txt)
"""
import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / "RecreationalPhysics" / "results" / "t54_patch_stage1.csv"


def main():
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    out = Path(__file__).resolve().parent / "out" / "t54_points_edge_look_2026-11-20.txt"
    if out.exists():
        raise SystemExit(f"{out} exists; results are append-only")

    rows = defaultdict(dict)
    with open(SOURCE, newline="") as f:
        for r in csv.DictReader(f):
            if r["tie"] == "none":
                rows[(int(r["L"]), int(r["k"]))][Fraction(r["lam"])] = Fraction(r["dH"])
    say(f"source: {SOURCE.name} (archive), untied rows: {sum(len(v) for v in rows.values())} over {len(rows)} patches")
    say()
    say(f"{'L':<4} {'k':<4} {'U (uncurl made)':<17} {'16 k':<6} {'C (curl changed)':<18} {'-4 k (k+1)':<11} {'straight in lambda':<19} {'cost at lambda = 1':<19} {'64 k':<6}")
    all_line = all_u = all_c = True
    breaks = []
    for (L, k), by_lam in sorted(rows.items()):
        lams = sorted(by_lam)
        slope = (by_lam[lams[-1]] - by_lam[lams[0]]) / (lams[-1] - lams[0])
        C = slope / 4
        U = (by_lam[lams[0]] - 4 * (lams[0] - 1) * C) / 4
        straight = all(abs(by_lam[x] - (4 * U + 4 * (x - 1) * C)) < Fraction(1, 10 ** 9) for x in lams)
        u_ok, c_ok = U == 16 * k, C == -4 * k * (k + 1)
        all_line &= straight
        if not (u_ok and c_ok):
            breaks.append((L, k))
        say(f"{L:<4} {k:<4} {str(U):<17} {16 * k:<6} {str(C):<18} {-4 * k * (k + 1):<11} {str(straight):<19} {str(4 * U):<19} {64 * k:<6}"
            + ("" if u_ok and c_ok else "   <- differs"))
    say()
    say(f"straight in lambda at every patch: {all_line}")
    say(f"patches where U = 16 k and C = -4 k (k + 1) both hold: {len(rows) - len(breaks)} of {len(rows)}; the others: {breaks}")

    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
