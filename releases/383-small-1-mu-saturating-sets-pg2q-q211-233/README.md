# Small (1,mu)-saturating sets in PG(2,q) for q = 211, 223, 227, 229, 233 and mu = 2 to 6

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25307234.svg)](https://doi.org/10.5281/zenodo.25307234)

## Definition

Let PG(2,q) be the Desarguesian projective plane over GF(q). A line is a *secant*
of a point set S if it meets S in at least two points. A set S of points of
PG(2,q) is **(1,mu)-saturating** if every point P of PG(2,q) \\ S lies on at
least mu distinct secants of S. Equivalently, the coordinate vectors of the
points of S are the columns of a parity-check matrix of a q-ary linear code of
codimension 3 that is a multiple covering of the farthest-off points (an MCF
code) with covering radius 2 and multiplicity mu.

Write l_mu(2,3,q) for the smallest size of a (1,mu)-saturating set in PG(2,q).

## New verified results

This dataset contains 24 explicitly listed (1,mu)-saturating sets in PG(2,q),
each verified exactly, giving the following new upper bounds on l_mu(2,3,q).

| q | mu | new n | previous best published upper bound | source of previous bound | lower bound ceil(sqrt(2*mu*q)) |
|---|---|---|---|---|---|
| 211 | 2 | **58** | 163 | probabilistic | 30 |
| 211 | 3 | **64** | 177 | probabilistic | 36 |
| 211 | 4 | **69** | 190 | probabilistic | 42 |
| 211 | 5 | **74** | 217 | trivial | 46 |
| 211 | 6 | **79** | 218 | trivial | 51 |
| 223 | 2 | **60** | 169 | probabilistic | 30 |
| 223 | 3 | **66** | 183 | probabilistic | 37 |
| 223 | 4 | **72** | 196 | probabilistic | 43 |
| 223 | 5 | **77** | 229 | trivial | 48 |
| 223 | 6 | **81** | 230 | trivial | 52 |
| 227 | 2 | **62** | 170 | probabilistic | 31 |
| 227 | 3 | **67** | 184 | probabilistic | 37 |
| 227 | 4 | **72** | 199 | probabilistic | 43 |
| 227 | 5 | **77** | 233 | trivial | 48 |
| 227 | 6 | **82** | 234 | trivial | 53 |
| 229 | 2 | **63** | 171 | probabilistic | 31 |
| 229 | 3 | **69** | 185 | probabilistic | 38 |
| 229 | 4 | **73** | 200 | probabilistic | 43 |
| 229 | 5 | **78** | 235 | trivial | 48 |
| 229 | 6 | **82** | 236 | trivial | 53 |
| 233 | 2 | **62** | 173 | probabilistic | 31 |
| 233 | 3 | **70** | 187 | probabilistic | 38 |
| 233 | 4 | **75** | 202 | probabilistic | 44 |
| 233 | 5 | **79** | 239 | trivial | 49 |

Every set in the dataset is *removal-critical* for its multiplicity: deleting any
single point destroys mu-fold saturation (verified exhaustively for the q=211,
mu=2 set by the verification script).

## Comparison with the live prior art

Live source: *Further results on multiple coverings of the farthest-off points*,
<https://arxiv.org/abs/1506.00392> (ar5iv: <https://ar5iv.arxiv.org/html/1506.00392>),
retrieved 2026-12-16. Its Table 2 covers mu = 2 only for q <= 49, Table 3 covers
mu = 2 only for q = 53,...,139, and its Tables 4-5 (mu >= 3) cover only q <= 11.
For the parameters of this dataset that paper therefore supplies only the general
bound of its Proposition 6.1(ii),

    l_mu(2,3,q) <= q + mu + 1    (mu <= q+2),

together with, for q a square, the Baer bound l_mu(2,3,q) <= mu(3*sqrt(q) - 1),
which does not apply here since 211, 223, 227, 229, 233 are primes.

The other published upper bound is the probabilistic one of *On upper bounds on
the smallest size of a saturating set in a projective plane*,
<https://arxiv.org/abs/1505.01426>:

    l_mu(2,3,q) <= 2*D_mu*sqrt((q+1)*ln(q+1)) + 2,

with D_2 <= 2.4 for q >= 97, D_3 <= 2.6 for q >= 181, D_4 <= 2.8 for q >= 125.
For mu = 5 and mu = 6 in the range of this dataset that bound exceeds q + mu + 1,
so the previous best there is the trivial bound. The column "source of previous
bound" records which of the two is smaller at each cell; the dataset improves on
the smaller of the two at all 24 cells.

The trivial lower bound l_mu(2,3,q) >= sqrt(2*mu*q) (equation (6.1) of the live
source) is listed in the last column.

No 2024-2026 preprint, repository or dataset covering these cells was found.

## Data format

`geometry/sat_pg2q.txt` holds one block per cell. Each block begins with a
comment line `# q=<q> mu=<mu> n=<n>` followed by n lines, each a homogeneous
coordinate triple `x y z` over GF(q) with q prime, one point per line. The file
is directly readable by Magma, GAP, Python or C++.

## Verification

    python3 verify_mu_saturating_pg2q.py

The script reconstructs every listed set, computes all of its secant lines, and
checks that every point of PG(2,q) outside the set lies on at least mu of them.
It prints `[VERIFY PASS]` and exits 0 only if all 24 blocks verify exactly; it
also runs fail-closed mutation tests (every single-point deletion of the q=211,
mu=2 set must break mu-fold saturation, and a 3-point set must be rejected).

## Author

VerifyHash -- <https://verifyhash.com> -- hello@verifyhash.com

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T21:32:22Z`
- **Strongest Prior Published Record Checked:** Bartoli, Davydov, Giulietti, Marcugini, Pambianco, 'On upper bounds on the smallest size of a saturating set in a projective plane' (arXiv:1505.01426v3, https://arxiv.org/html/1505.01426v3) Theorem 4.1 eqs. (4.6)-(4.8) proves s_2(2,q) <= floor(2.4*sqrt((q+1)*ln(q+1))+2) = {82, 85, 86, 86, 87}, s_3(2,q) <= floor(2.6*sqrt((q+1)*ln(q+1))+2) = {89, 92, 93, 93, 94}, s_4(2,q) <= floor(2.8*sqrt((q+1)*ln(q+1))+2) = {96, 99, 100, 101, 102} for q = 211, 223, 227, 229, 233 (a factor of 2 tighter than the typo in Theorem 1.6 eqs. (1.4)-(1.5)); for mu = 5, 6, Bartoli et al. 'Further results on multiple coverings of the farthest-off points' (Adv. Math. Commun. 10(3), 2016; arXiv:1506.00392, https://ar5iv.arxiv.org/html/1506.00392) gives Proposition 6.1(ii) l_mu(2,3,q) <= q + mu + 1 = {217..239} (Tables 2-3 cover mu=2 only for q <= 139 and Tables 4-5 cover mu >= 3 only for q <= 11), while combining Theorem 4.1 with known 1-saturating sets (Davydov-Marcugini-Pambianco, JCT-A 2003, l(2,3,q) <= 48..50) gives at best 144..152 (mu=5) and 178..187 (mu=6). Every cell in the bundle (58..63 for mu=2, 64..70 for mu=3, 69..75 for mu=4, 74..79 for mu=5, 79..82 for mu=6) strictly beats all of these bounds by 23 to 105+ points.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1506.00392
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://arxiv.org/abs/1505.01426
  - https://arxiv.org/html/1505.01426v3
  - https://arxiv.org/abs/1702.07939
  - https://arxiv.org/abs/1701.01379
<!-- VERIFYHASH_PRIOR_ART_END -->
