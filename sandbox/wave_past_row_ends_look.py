"""A LOOK (sandbox; no registration; can kill, cannot crown). 24 December 2026, late night.

Her question (notebook, the same night): "have we factored the flaws into this equation? ... the pair type and
other types mechanically would handle an incoming wave or particle?"

What is looked at: the wiring alone. A flat square web of points and links; from one column on, k extra rows
are slipped in (k = 1: one row that ends partway, which breaks the black and white coloring round its end;
k = 2: her pair, which keeps it). Nothing else changes: no lengths, no energy, no pull. The ordinary wave
rule runs on the links (each point's height moves toward its neighbors' heights, the same rule as T113's
"wave"), and a flat wave front is sent in, once ALONG the rows (so the extra rows open up ahead of it) and
once ACROSS the rows (so part of the front has k more rows to cross than the rest).

What is read: at a line of points a little past the row ends, the share of the passing wave that is still
one flat front, in step along the whole line ("straight-through share"; 1 = untouched, 0 = the two parts
of the front exactly out of step). A web with no extra rows is run beside each as the control.

EXPECTATIONS, written before the first run (ours):
  W1  Control: the straight-through share is 1.00 to within 0.01 at every wavelength, both directions.
  W2  ALONG the rows, neither flaw blocks or much disturbs the wave: share at least 0.95 at every wavelength,
      for the single row and for the pair.
  W3  ACROSS the rows, the part of the front that crosses the extra rows falls k links behind the rest, and
      by hand the share is cos^2(pi * k * f / wavelength) with f the fraction... no: with the row ends at
      mid-width, half the front lags by k links, so the share is cos^2(pi * k / wavelength):
          wavelength   4      8      16     32
          single k=1   0.50   0.85   0.96   0.99
          pair   k=2   0.00   0.50   0.85   0.96
      Expected within 0.10 of these (the step heals a little by spreading before the line is reached, which
      can only raise the share).
  W4  So nothing here is blocked, at any wavelength; what a row end does to a wave that crosses the rows is
      put the two sides out of step by k links, which matters only when the wave is a few links long.

Not looked at, and not shown by this: lengths, a pull, the three-dimensional web of face diagonals, a
particle (a loop) meeting a row end, or anything about how space grows.

CORRECTION, 27 December 2026 (the outside review of that date, 1.21; docs/handoffs/REVIEW_RESPONSE_2026-12-27.md):
the header claimed, in W4, "nothing here is blocked", and in W3 that spreading "can only raise the share".
Neither is shown. The number read (`run`, the last four lines of its loop) is the square of the line's mean
over the mean of its squares: it says how nearly the points of the line move together, and it does not
change if every value on the line is made a million times smaller. A wave almost wholly stopped could read
1. So this look shows that a row end puts the two sides of a crossing wave out of step by k links, in this
one-number wave rule on a flat square web; it does not measure how much of the wave gets through, how much
is sent back, or anything about a particle or a wave of gravity. And "can only raise" is wrong by the
look's own output: across the rows the pair reads 0.4982, 0.8523, 0.9616 against 0.500, 0.854, 0.962 by
hand, all three below (only the first, 0.0195 against 0, is above). Checked by reading the code and the
saved output; nothing was rerun, and the code is as run.

Usage:  PYTHONPATH=src python sandbox/wave_past_row_ends_look.py   (writes sandbox/out/..._run1.txt; refuses
to overwrite)
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy import sparse

C2 = 0.25           # the wave rule's coupling (speed squared, links per tick squared); stable below 0.5
CYCLES = 8          # length of the wave train sent in
WAVELENGTHS = (4, 8, 16, 32)


def build(n_left_cols, n_right_cols, n_rows, k, y0):
    """Left block: n_left_cols x n_rows. Right block: n_right_cols x (n_rows + k). Left row y joins right row y
    below y0 and right row y + k from y0 up; the k right rows y0 .. y0 + k - 1 have no link to the left."""
    hl, hr = n_rows, n_rows + k

    def left(x, y):
        return x * hl + y

    def right(x, y):
        return n_left_cols * hl + x * hr + y

    n = n_left_cols * hl + n_right_cols * hr
    rows, cols = [], []

    def link(a, b):
        rows.extend((a, b))
        cols.extend((b, a))

    for x in range(n_left_cols):
        for y in range(hl):
            if y + 1 < hl:
                link(left(x, y), left(x, y + 1))
            if x + 1 < n_left_cols:
                link(left(x, y), left(x + 1, y))
    for x in range(n_right_cols):
        for y in range(hr):
            if y + 1 < hr:
                link(right(x, y), right(x, y + 1))
            if x + 1 < n_right_cols:
                link(right(x, y), right(x + 1, y))
    for y in range(hl):
        link(left(n_left_cols - 1, y), right(0, y if y < y0 else y + k))
    a = sparse.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
    deg = np.asarray(a.sum(axis=1)).ravel()
    return a, deg, left, right


def run(a, deg, source_nodes, probe_nodes, wavelength, ticks):
    q = 2 * math.pi / wavelength
    omega = 2 * math.asin(math.sqrt(C2) * math.sin(q / 2))   # the web's own pitch for this wavelength
    period = 2 * math.pi / omega
    t_src = CYCLES * period
    u_prev = np.zeros(a.shape[0])
    u = np.zeros(a.shape[0])
    num = 0.0
    den = 0.0
    for t in range(ticks):
        u_next = 2 * u - u_prev + C2 * (a @ u - deg * u)
        if t < t_src:
            u_next[source_nodes] = math.sin(omega * t) * math.sin(math.pi * t / t_src) ** 2
        u_prev, u = u, u_next
        line = u[probe_nodes]
        num += line.mean() ** 2 * line.size
        den += float(line @ line)
    return num / den


def along(k, wavelength):
    n_left, n_right, h, y0, past = 200, 300, 240, 120, 40
    a, deg, left, right = build(n_left, n_right, h, k, y0)
    src = np.array([left(0, y) for y in range(h)])
    probe = np.array([right(past, y) for y in range(h + k)])
    return run(a, deg, src, probe, wavelength, 1300)


def across(k, wavelength):
    n_left, n_right, h, y0, past = 120, 120, 400, 150, 40
    a, deg, left, right = build(n_left, n_right, h, k, y0)
    src = np.array([left(x, 0) for x in range(n_left)] + [right(x, 0) for x in range(n_right)])
    yp = y0 + past
    probe = np.array([left(x, yp) for x in range(n_left)] + [right(x, yp + k) for x in range(n_right)])
    return run(a, deg, src, probe, wavelength, 1100)


def main():
    out = Path("sandbox/out/wave_past_row_ends_look_run1.txt")
    if out.exists():
        sys.exit(f"{out} exists; results are append-only, write a new run number")
    lines = ["wave_past_row_ends_look, run 1. Straight-through share at a line 40 links past the row ends.",
             f"coupling {C2}, {CYCLES}-cycle train, flat front; control k = 0, single k = 1, pair k = 2", ""]
    hand = {k: {w: math.cos(math.pi * k / w) ** 2 for w in WAVELENGTHS} for k in (1, 2)}
    results = {}
    for name, fn in (("ALONG the rows", along), ("ACROSS the rows", across)):
        lines.append(name)
        lines.append("  wavelength   control   single (k=1)   pair (k=2)" +
                     ("   by hand k=1   by hand k=2" if fn is across else ""))
        for w in WAVELENGTHS:
            r = [fn(k, w) for k in (0, 1, 2)]
            results[(name, w)] = r
            row = f"  {w:10d}   {r[0]:7.4f}   {r[1]:12.4f}   {r[2]:10.4f}"
            if fn is across:
                row += f"   {hand[1][w]:11.3f}   {hand[2][w]:11.3f}"
            lines.append(row)
            print(row, flush=True)
        lines.append("")
    w1 = all(abs(results[key][0] - 1) <= 0.01 for key in results)
    w2 = all(min(results[("ALONG the rows", w)][1:]) >= 0.95 for w in WAVELENGTHS)
    w3 = all(abs(results[("ACROSS the rows", w)][k] - hand[k][w]) <= 0.10 for w in WAVELENGTHS for k in (1, 2))
    lines += [f"W1 control is 1.00 within 0.01 everywhere: {'HELD' if w1 else 'FAILED'}",
              f"W2 along the rows the share is at least 0.95: {'HELD' if w2 else 'FAILED'}",
              f"W3 across the rows the share is cos^2(pi k / wavelength) within 0.10: {'HELD' if w3 else 'FAILED'}",
              "W4 is a reading of W2 and W3 together and is written in the notebook, not here."]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(lines[-4:]))


if __name__ == "__main__":
    main()
