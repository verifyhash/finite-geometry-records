# No three in line on the side-22 triangular grid: a(22) = 29

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25221397.svg)](https://doi.org/10.5281/zenodo.25221397)

**Statement.** The triangular grid of side 22 (253 points, written in lattice coordinates (i, j)
with i, j >= 0 and i + j <= 21) contains 29 points with no three collinear, and no 30 such points
exist. Hence a(22) = 29 for OEIS A234349.

| n | live OEIS A234349 (retrieved 2026-12-15T02:17:50Z) | this dataset |
|---|---|---|
| 22 | not listed (data ends at a(21) = 28) | a(22) = 29 (exact) |

Live source: https://oeis.org/A234349 (data 1, 3, 4, ..., 27, 28 for n = 1..21).
The 29-point set was released earlier by VerifyHash as the bound a(22) >= 29
(triangular-grid-no-three-in-line-max-points-a234349); the new part here is the upper bound.

**Upper bound.** Write each point as (i, j, k) with i + j + k = 21. Points with equal i lie on one
grid line, so each value of i occurs at most twice; the same holds for j and k. Suppose 30 points
exist. Each coordinate sum is at least 2(0 + 1 + ... + 14) = 210, and the three sums total
30 * 21 = 630 = 3 * 210. So equality holds throughout: every one of the 45 lines i = v, j = v,
k = v with v = 0..14 carries exactly two points, and no coordinate exceeds 14. The points on
i = 0, j = 0 and k = 0 are fixed first, one representative per class under the six permutations of
the coordinates, and all completions are enumerated. There are none. This is a computer-assisted
proof; the enumeration is part of the verifier and is repeated in full on every run.

**Controls.** For n = 3r + 1 the same argument forces the same structure at 4r + 2 points. The
enumeration code is also run for n = 4, 7, 10, 13, 16. It finds sets for n = 4, 7, 16 and none for
n = 10, 13, in agreement with the listed values a(4) = 6, a(7) = 10, a(10) = 13, a(13) = 17,
a(16) = 22. The number found for n = 7 (6 sets, symmetric copies counted separately) equals the
last entry of row 7 of OEIS A194136.

**Data.** `sets/n22_k29.txt`: one point "i j" per line.

**Verification.** `python3 verify_triangular_no_three_in_line.py` (Python 3.10 or later, three
worker processes, several minutes) checks the 29 points and all C(29,3) = 3654 triples, confirms that three
mutated sets (a point moved onto a line through two others, a duplicate point, a point outside the
triangle) are rejected, runs the controls, and then runs the full enumeration for n = 22. It prints
`[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T04:12:23Z`
- **Strongest Prior Published Record Checked:** OEIS A234349 (https://oeis.org/A234349) lists exact values only up to a(21)=28 (Rob Pratt, 2015). For n=22 the strongest published result found is VerifyHash's own lower bound a(22) >= 29 (https://zenodo.org/records/25221166, DOI 10.5281/zenodo.25221166), which the README discloses. No published upper bound a(22) <= 29 or exact value of a(22) was found.
- **Live External Sources Checked:**
  - https://oeis.org/A234349 (live text and revision history to #22, 2026-12-06: data ends at a(21)=28; a(17)-a(21) by Rob Pratt, 2015)
  - https://oeis.org/A194136 (table and b-file: index 127, i.e. T(7,10), is 6; index 143, i.e. T(7,11), is 0)
  - https://oeis.org/A234350 (non-equivalent arrangements; metadata only)
  - https://arxiv.org/abs/2501.19385 (General Position Problem survey; text searched, its triangular-grid mention only points to A194136)
  - https://zenodo.org/records/25221166 (VerifyHash, earlier 29-point set, a(22) >= 29)
  - https://zenodo.org/records/25221280 (VerifyHash, lower bounds for n = 23, 25, 26, 27)
  - https://github.com/verifyhash/finite-geometry-records (v1.8.0 file tree contains the earlier release cited in the README)
  - https://arxiv.org/abs/2612.12629 (abstract only: square grid, asymptotic lower bound)
<!-- VERIFYHASH_PRIOR_ART_END -->
