# No three in line on the side-22 triangular grid: 29 points

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25221166.svg)](https://doi.org/10.5281/zenodo.25221166)

**Statement.** The triangular grid of side 22 (253 points, written in lattice coordinates
(i, j) with i, j >= 0 and i + j <= 21) contains 29 points with no three collinear.
Hence a(22) >= 29 for OEIS A234349.

| n | live OEIS A234349 (retrieved 2026-12-15T01:40:11Z) | this dataset |
|---|---|---|
| 22 | not listed (data ends at a(21) = 28; trivial a(22) >= 28) | a(22) >= 29 |

Upper bound context: summing the barycentric coordinates gives a(n) <= floor((4n+2)/3), so a(22) <= 30.

Live source: https://oeis.org/A234349 (data 1, 3, 4, ..., 27, 28 for n = 1..21).

**Data.** `sets/n22_k29.txt`: one point "i j" per line. The set is symmetric under the reflection (i, j) -> (j, i).

**Verification.** `python3 verify_triangular_no_three_in_line.py` checks bounds, distinctness and all
C(29,3) = 3654 triples via the integer cross product, then confirms that three mutated sets
(a point moved onto a line through two others, a duplicate point, a point outside the triangle)
are rejected. It prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T04:01:11Z`
- **Strongest Prior Published Record Checked:** OEIS A234349 (https://oeis.org/A234349): a(21)=28, from the a(17)-a(21) extension by Rob Pratt, 27 Jul 2015. No a(22) value or bound is listed, so the best implied prior bound is a(22) >= 28 by monotonicity. No published 29-point set for side 22 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A234349 (live entry, revision #22: data end at a(21)=28)
  - https://oeis.org/history?seq=A234349 (latest 10 revisions: last data extension is Rob Pratt, 27 Jul 2015; the Dec 2026 edit changed only the wording of the name)
  - https://oeis.org/A234349/b234349.txt (b-file ends at 21 28)
  - https://oeis.org/A194136 and https://oeis.org/A194136/b194136.txt (R. H. Hardin count table, 267 terms; largest index does not reach row 22 at k=29)
  - https://oeis.org/A234350 (non-equivalent arrangement counts, 152 terms)
  - https://oeis.org/A000769 (square grid; cross-references A194136 for the triangular grid)
  - https://arxiv.org/abs/2501.19385 (General Position Problem survey; search excerpt only, points to A194136 for the triangular grid)
  - https://arxiv.org/abs/2602.07751 (Prellberg, square grid; search excerpt only)
<!-- VERIFYHASH_PRIOR_ART_END -->
