# No three in line on the side-25 triangular grid: a(25) = 33

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25225562.svg)](https://doi.org/10.5281/zenodo.25225562)

**Statement.** The triangular grid of side 25 (325 points, written in lattice coordinates (i, j)
with i, j >= 0 and i + j <= 24) contains 33 points with no three collinear, and no 34 such points
exist. Hence a(25) = 33 for OEIS A234349.

| n | live OEIS A234349 (retrieved 2026-12-15T02:25:45Z) | this dataset |
|---|---|---|
| 25 | not listed (data ends at a(21) = 28) | a(25) = 33 (exact) |

Live source: https://oeis.org/A234349 (data 1, 3, 4, ..., 27, 28 for n = 1..21).
The 33-point set was released earlier by VerifyHash as the bound a(25) >= 33
(triangular-grid-no-three-in-line-a234349-n23-n27); the new part here is the upper bound.

**Upper bound.** Write each point as (i, j, k) with i + j + k = 24. Points with equal i lie on one
grid line, so each value of i occurs at most twice; the same holds for j and k. Suppose 34 points
exist. Each coordinate sum is at least 2(0 + 1 + ... + 16) = 272, and the three sums total
34 * 24 = 816 = 3 * 272. So equality holds throughout: every one of the 51 lines i = v, j = v,
k = v with v = 0..16 carries exactly two points, and no coordinate exceeds 16. The 217 admissible
points form a regular hexagon with 9 points per side, whose 12 symmetries preserve the problem.
Each side carries exactly two points. By symmetry the side i = 0 may be assumed to have the
smallest pair pattern (up to reversal) among the six sides. All completions are enumerated for
each of the 20 patterns, and there are none. This is a computer-assisted proof; the enumeration
is part of the verifier and is repeated in full on every run.

**Controls.** For n = 3r + 1 the same argument forces the same structure at 4r + 2 points. The
enumeration code is also run for n = 4, 7, 10, 13, 16, 22. It finds sets for n = 4, 7, 16 and none
for n = 10, 13, 22, in agreement with a(4) = 6, a(7) = 10, a(10) = 13, a(13) = 17, a(16) = 22 (OEIS)
and a(22) = 29 (VerifyHash, triangular-grid-no-three-in-line-a234349-n22-exact). For n <= 16 the
sets found, expanded under the symmetries, equal those of a plain enumeration without symmetry.

**Data.** `sets/n25_k33.txt`: one point "i j" per line.

**Verification.** `python3 verify_triangular_no_three_in_line.py` (Python 3.10 or later, three
worker processes, several minutes) checks the 33 points and all C(33,3) = 5456 triples, confirms
that three mutated sets (a point moved onto a line through two others, a duplicate point, a point
outside the triangle) are rejected, runs the controls, and then runs the full enumeration for
n = 25. It prints `[VERIFY PASS]`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T06:28:52Z`
- **Strongest Prior Published Record Checked:** OEIS A234349 (https://oeis.org/A234349) lists exact values only for n=1..21, with a(17)-a(21) by Rob Pratt, 2015. For n=25 the only prior result found is VerifyHash's own lower bound a(25)>=33 (https://doi.org/10.5281/zenodo.25221280, 2026-12-15), which the README discloses. No published exact value or upper bound of 33 for n=25 was found.
- **Live External Sources Checked:**
  - https://oeis.org/A234349 (data a(1)..a(21), ends at 28; no value or bound for n>=22; keyword 'more')
  - https://oeis.org/A194136 (counts of k-point arrangements; no n=25 value)
  - https://oeis.org/A007401 (no n=25 triangular-grid statement)
  - https://zenodo.org/api/records?q=A234349 (4 records, all by VerifyHash: a(22)>=29, a(22)=29, a(23)/a(25)/a(26)/a(27) lower bounds, a(24)=32)
  - https://arxiv.org/pdf/2606.26399 (Geometry-Aware MCTS; text search for triangular grid/lattice, hexagonal, A234349 gave no hits)
  - https://arxiv.org/pdf/2311.13183 (No-Three-in-a-Theta; same text search gave no hits)
  - https://arxiv.org/abs/2609.25133 (cube and plane no-three-in-line; abstract only)
  - https://arxiv.org/html/2606.02843v1 (extensible no-(k(n)+1)-in-line, square grid; partly read)
<!-- VERIFYHASH_PRIOR_ART_END -->
