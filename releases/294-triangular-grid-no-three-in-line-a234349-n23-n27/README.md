# No three in line on the side-23, 25, 26 and 27 triangular grids: new lower bounds for OEIS A234349

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25221280.svg)](https://doi.org/10.5281/zenodo.25221280)

**Statement.** On the triangular grid of side n (points (i, j) in lattice coordinates with
i, j >= 0 and i + j <= n - 1), there are sets with no three collinear points of size
30 (n = 23), 33 (n = 25), 34 (n = 26) and 35 (n = 27). Hence a(23) >= 30, a(25) >= 33,
a(26) >= 34 and a(27) >= 35 for
OEIS A234349.

| n | live OEIS A234349 (retrieved 2026-12-15T02:10:34Z) | this dataset | upper bound |
|---|---|---|---|
| 23 | not listed (data ends at a(21) = 28) | a(23) >= 30 | 31 |
| 25 | not listed | a(25) >= 33 | 34 |
| 26 | not listed | a(26) >= 34 | 35 |
| 27 | not listed | a(27) >= 35 | 36 |

Live source: https://oeis.org/A234349 (data 1, 3, 4, ..., 27, 28 for n = 1..21).

**Upper bound column.** Write each point as (i, j, k) with i + j + k = n - 1. Points with equal i
lie on one grid line, so each value of i occurs at most twice; the same holds for j and k. For m
points each coordinate sum is therefore at least f(m) = 0 + 0 + 1 + 1 + 2 + 2 + ... (m terms),
and the three sums add up to m(n - 1), so 3 f(m) <= m(n - 1). The column lists the largest such m.

**Data.** `sets/nN_kK.txt`: one point "i j" per line, K points on the side-N grid. Each set is
symmetric under the reflection (i, j) -> (j, i).

**Verification.** `python3 verify_triangular_no_three_in_line.py` checks, for every data file,
the grid bounds, distinctness and all C(K,3) triples via the integer cross product, then checks
that three mutated sets (a point moved onto a line through two others, a duplicate point, a point
outside the triangle) are rejected. It prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T04:05:46Z`
- **Strongest Prior Published Record Checked:** OEIS A234349 (Heinrich Ludwig, 2013; a(17)-a(21) from Rob Pratt, 27 Jul 2015), https://oeis.org/A234349: exact values for n=1..21, ending at a(21)=28. No published value or lower bound was found for n=23, 25, 26 or 27. By grid inclusion, the best bound implied by the published data there is 28.
- **Live External Sources Checked:**
  - https://oeis.org/A234349 (data n=1..21 only, a(21)=28; no bounds for n>=22)
  - https://oeis.org/history?seq=A234349 (no draft terms or bounds for n>=22)
  - https://oeis.org/A234350 (configuration counts up to symmetry; main page read, b-file has 152 entries, no stated maxima for n>=22)
  - https://oeis.org/A194136 (counts of k-point placements; page states no maxima, b-file not read)
  - https://oeis.org/A007402 (No-3-in-line for equilateral triangle array, n=1..12 only; page does not define the quantity)
  - https://oeis.org/A007401 (agrees with A234349 to n=13; no no-three-in-line bound)
  - https://github.com/EigenOrbitLLC/research (A234351-A234354 counts for fixed k, not maxima)
  - https://arxiv.org/pdf/2606.26399 (Geometry-Aware MCTS; text search found no triangular grid content)
<!-- VERIFYHASH_PRIOR_ART_END -->
