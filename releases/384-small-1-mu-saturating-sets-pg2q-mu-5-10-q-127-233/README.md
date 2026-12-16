# Small (1,mu)-saturating sets in PG(2,q), mu = 5..10, 127 <= q <= 233

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25307505.svg)](https://doi.org/10.5281/zenodo.25307505)

## Definition

Let PG(2,q) be the projective plane over the field with q elements. A point set
S of PG(2,q) is **(1,mu)-saturating** if for every point P of PG(2,q) there are at
least mu distinct pairs {A,B} of points of S such that P lies on the line AB.
Equivalently, for every P not in S,

    cover(P) = sum over lines L through P of  C(|S intersect L|, 2)   >=  mu,

while for P in S the pairs {P,B} already supply |S|-1 such pairs. The smallest
size of a (1,mu)-saturating set in PG(2,q) is denoted l_mu(2,3,q); it equals the
length of a shortest linear [n, n-3] multiple covering of the farthest-off points
(MCF code) with multiplicity mu.

## New verified values

This dataset contains 116 explicit (1,mu)-saturating sets, one per cell below.
Each entry is the size n of the set given in `geometry/sat_q<q>_mu<mu>.txt`.
The only upper bound available in the prior art for these cells is the trivial
l_mu(2,3,q) <= q + mu + 1; every value below is strictly smaller.

| q | mu=5 | mu=6 | mu=7 | mu=8 | mu=9 | mu=10 |
|---|---|---|---|---|---|---|
| 127 | 56 | 58 | 62 | 65 | 68 | 71 |
| 131 | 57 | 60 | 63 | 66 | 70 | 71 |
| 137 | 58 | 62 | 66 | 67 | 71 | 72 |
| 139 | 59 | 62 | 65 | 68 | 71 | 72 |
| 149 | 62 | 64 | 68 | 71 | 74 | 72 |
| 151 | 62 | 65 | 69 | 72 | 75 | 78 |
| 157 | 63 | 67 | 70 | 74 | 76 | 80 |
| 163 | 65 | 69 | 72 | 72 | 78 | 82 |
| 167 | 65 | 69 | 74 | 76 | 80 | 83 |
| 173 | 67 | 71 | 75 | 78 | 82 | 84 |
| 179 | 68 | 73 | 76 | 79 | 83 | 86 |
| 181 | 69 | 73 | 72 | 80 | 84 | 86 |
| 191 | 72 | 75 | 79 | 83 | 86 | 90 |
| 193 | 72 | 76 | 80 | 83 | 86 | 90 |
| 197 | 72 | 77 | 81 | 84 | 88 | 91 |
| 199 | 73 | 77 | 80 | 84 | 88 | 91 |
| 211 | - | - | 84 | 87 | 91 | 95 |
| 223 | - | - | 86 | 90 | 93 | 97 |
| 227 | - | - | 86 | 92 | 94 | 98 |
| 229 | - | - | 88 | 91 | 96 | 99 |
| 233 | - | - | 89 | 93 | 97 | 100 |

For comparison, the trivial lower bound of the live source is
l_mu(2,3,q) >= sqrt(2 mu q) (e.g. 65.0 for q=211, mu=10).

## Live prior art

Live source, retrieved 2026-12-16: D. Bartoli, A. A. Davydov, M. Giulietti,
S. Marcugini, F. Pambianco, *Further results on multiple coverings of the
farthest-off points*, <https://arxiv.org/abs/1506.00392>
(HTML: <https://ar5iv.arxiv.org/html/1506.00392>), Adv. Math. Commun.,
<https://doi.org/10.3934/amc.2016030>.

In that source, explicit sizes of small (1,mu)-saturating sets in PG(2,q) are
listed for mu = 2 up to q = 139, and for mu >= 3 only for q <= 9. For every
(q,mu) cell in the table above the source's only stated upper bound is
l_mu(2,3,q) <= q + mu + 1 (Proposition 6.1), and its probabilistic bound
66 sqrt(mu q ln q) (equation (6.2)) is weaker than q + mu + 1 throughout this range.

## Data format

`geometry/sat_q<q>_mu<mu>.txt` — one point of PG(2,q) per line as three
space-separated homogeneous coordinates `x y z` in {0,...,q-1}, each point given
in its normalised representative (leading nonzero coordinate equal to 1).
A `#` header line records q, mu and n. Files are directly ingestible by
Magma, GAP, Sage, Python or C++.

## Verification

```
python3 -I verify_mu_saturating_pg2q.py geometry
```

The script recomputes, from the raw coordinates and for every one of the
q^2+q+1 points of each plane, the exact number of point pairs of S whose line
passes through it, and confirms it is at least mu; it also confirms that each
n is strictly below q+mu+1. It has no external dependencies and includes
fail-closed mutation tests (point deletion, absurd multiplicity, repeated
point). It prints `[VERIFY PASS]` and exits 0 only if all 116 configurations
verify exactly.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T21:45:21Z`
- **Strongest Prior Published Record Checked:** D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco, 'Further results on multiple coverings of the farthest-off points', Adv. Math. Commun. 10(3):613-632 (2016), https://arxiv.org/abs/1506.00392 (DOI: https://doi.org/10.3934/amc.2016030): Proposition 5.7 gives an oval of size n = q + 1 that is (1, (q-1)/2)-saturating for odd q (hence l_mu(2,3,q) <= q + 1 for all mu <= (q-1)/2, tightening Prop. 6.1's q + mu + 1); explicit tables cover mu >= 3 only for q <= 9 (Table 4) and mu = 2 up to q = 139 (Table 3: n = 67, 69, 73 for q = 127, 131, 139). Probabilistic bounds in Bartoli et al. (2015), https://arxiv.org/abs/1505.01426 Theorem 1.6 (2*(mu+1)*sqrt((q+1)*ln(q+1)) + 2 for mu >= 5) and eq. (6.2) of arXiv:1506.00392 (66*sqrt(mu*q*ln(q))) are weaker than q + 1 throughout this parameter range. All 116 submitted sets have sizes n in [56, 100], strictly beating q + 1 in [128, 234] across every cell.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1506.00392
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://doi.org/10.3934/amc.2016030
  - https://doi.org/10.3934/amc.2015.9.63
  - https://arxiv.org/abs/1505.01426
  - https://ar5iv.arxiv.org/html/1505.01426
  - https://arxiv.org/abs/1701.01379
  - https://arxiv.org/abs/1702.07939
<!-- VERIFYHASH_PRIOR_ART_END -->
