# No three in line on the side-24 triangular grid: a(24) = 32

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25221967.svg)](https://doi.org/10.5281/zenodo.25221967)

**Statement.** The triangular grid of side 24 (300 points, written in lattice coordinates
(i, j) with i, j >= 0 and i + j <= 23) contains 32 points with no three collinear, and no
33 such points exist. Hence a(24) = 32 for OEIS A234349.

| n | live OEIS A234349 (retrieved 2026-12-15T01:51:42Z) | this dataset |
|---|---|---|
| 24 | not listed (data ends at a(21) = 28) | a(24) = 32 (exact) |

Live source: https://oeis.org/A234349 (data 1, 3, 4, ..., 27, 28 for n = 1..21).

**Upper bound.** Write each point as (i, j, k) with i + j + k = n - 1. Points with equal i lie
on one grid line, so each value of i occurs at most twice; the same holds for j and k. For m
points each coordinate sum is therefore at least f(m) = 0 + 0 + 1 + 1 + 2 + 2 + ... (m terms),
and the three sums add up to m(n - 1). So 3 f(m) <= m(n - 1). For n = 24, m = 33 gives
3 * 256 = 768 > 759 = 33 * 23, hence a(24) <= 32. (This bound equals the known a(n) for
every n <= 21 except n = 10, 13, 19.)

**Data.** `sets/n24_k32.txt`: one point "i j" per line. The set is symmetric under the
reflection (i, j) -> (j, i).

**Verification.** `python3 verify_triangular_no_three_in_line.py` checks bounds, distinctness and
all C(32,3) = 4960 triples via the integer cross product, evaluates the upper-bound inequality,
then confirms that three mutated sets (a point moved onto a line through two others, a duplicate
point, a point outside the triangle) are rejected. It prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T04:37:10Z`
- **Strongest Prior Published Record Checked:** OEIS A234349 (Heinrich Ludwig, 2013; a(17)-a(21) by Rob Pratt, Jul 27 2015), https://oeis.org/A234349: exact values for n=1..21, ending a(21)=28. No published value, bound or configuration for n=24 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A234349 (entry: 21 terms ending 27, 28; fetched via a web-fetch subagent)
  - https://oeis.org/A234349/b234349.txt (n=1..21 only)
  - https://oeis.org/history?seq=A234349 (December 2026 edits are wording only; last data edit 2015)
  - https://oeis.org/draft/A234349 (no pending changes)
  - https://oeis.org/A194136 (placement counts, nothing for n>=22)
  - https://oeis.org/A234350 (counts by orbit, nothing for n>=16)
  - https://github.com/EigenOrbitLLC/research (counts of k-point placements on triangular grids, A234351-A234354; not maxima)
  - https://github.com/iwasborninbali (profile and one repo read; cube and square grid work; other repos not opened)
<!-- VERIFYHASH_PRIOR_ART_END -->
