# Small (1,3)- and (1,4)-saturating sets in PG(2,q), prime q = 13..113

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25300986.svg)](https://doi.org/10.5281/zenodo.25300986)

## Definition

Let PG(2,q) be the Desarguesian projective plane over GF(q) and let mu >= 1.
A point set S subset of PG(2,q) is a **(1,mu)-saturating set** if S spans the plane
(i.e. the points of S are not all collinear) and every point Q of PG(2,q) \ S
satisfies

```
sum_{ L a line with Q in L }  C( |L cap S| , 2 )  >=  mu ,
```

that is, at least mu unordered pairs of distinct points of S have their joining
line passing through Q. The set is **minimal** if no proper subset of S is a
(1,mu)-saturating set. Minimal (1,mu)-saturating n-sets in PG(2,q) are exactly
the parity-check configurations of (2,mu)-MCF codes (multiple coverings of the
farthest-off points) of codimension 3, length n and covering radius 2.

Write ell(2,3,q;mu) for the smallest size of a (1,mu)-saturating set in PG(2,q),
and ell-bar(2,3,q) for the smallest known size of a (1,1)-saturating set.

## New verified values

All 50 point sets below are verified to be **minimal (1,mu)-saturating sets** of
the stated size (spanning + mu-fold saturation + minimality, exact arithmetic
over GF(q)).

For mu >= 3 and q >= 13 no explicit sizes are recorded in the live prior art;
the available upper bound there is the mu-fold union bound
`ell(2,3,q;mu) <= mu * ell-bar(2,3,q)`. The "prior" columns give that bound,
using ell-bar(2,3,q) from Table 2 of the live source for q <= 47, and for
q >= 53 the value `floor(n_2(q)/2) + 1`, which is a *lower* bound for
ell-bar(2,3,q) implied by the live source's statement that the Table 3 sizes
n_2(q) are smaller than 2*ell-bar(2,3,q) (so the prior columns for q >= 53 are
conservative, i.e. no larger than the true prior bound).

| q | ell-bar(2,3,q) | prior 3*ell-bar | **new n (mu=3)** | prior 4*ell-bar | **new n (mu=4)** |
|---|---|---|---|---|---|
| 13 | 8 | 24 | **12** | 32 | **13** |
| 17 | 10 | 30 | **13** | 40 | **15** |
| 19 | 10 | 30 | **14** | 40 | **16** |
| 23 | 10 | 30 | **16** | 40 | **18** |
| 29 | 13 | 39 | **19** | 52 | **21** |
| 31 | 14 | 42 | **20** | 56 | **21** |
| 37 | 15 | 45 | **22** | 60 | **24** |
| 41 | 16 | 48 | **23** | 64 | **26** |
| 43 | 16 | 48 | **24** | 64 | **26** |
| 47 | 18 | 54 | **25** | 72 | **28** |
| 53 | 16 | 48 | **27** | 64 | **30** |
| 59 | 17 | 51 | **29** | 68 | **32** |
| 61 | 18 | 54 | **30** | 72 | **33** |
| 67 | 19 | 57 | **31** | 76 | **34** |
| 71 | 20 | 60 | **33** | 80 | **36** |
| 73 | 21 | 63 | **33** | 84 | **36** |
| 79 | 20 | 60 | **35** | 80 | **38** |
| 83 | 23 | 69 | **36** | 92 | **39** |
| 89 | 25 | 75 | **38** | 100 | **41** |
| 97 | 27 | 81 | **40** | 108 | **43** |
| 101 | 28 | 84 | **41** | 112 | **44** |
| 103 | 28 | 84 | **41** | 112 | **45** |
| 107 | 29 | 87 | **42** | 116 | **46** |
| 109 | 30 | 90 | **43** | 120 | **46** |
| 113 | 31 | 93 | **44** | 124 | **47** |

Every one of the 50 cells is strictly smaller than the corresponding prior bound.

## Live prior art

- Live source (retrieved 2026-12-16): *Further results on multiple coverings of
  the farthest-off points*, arXiv:1506.00392,
  <https://ar5iv.arxiv.org/html/1506.00392>.
  Table 2 (column `ell-bar(2,3,q)`): q = 3..49.
  Table 3 (sizes of small (1,2)-saturating n-sets): q = 53..139, n = 31..73.
  Table 4 classifies minimal (1,mu)-saturating sets only for mu = 3..10 with
  q <= 11; Table 5 lists optimal (1,mu)-saturating sets only for q <= 11.
  Hence no mu = 3, 4 sizes are listed for any q >= 13.
- Related earlier VerifyHash datasets for the same problem family:
  (1,2)-saturating sets, <https://github.com/verifyhash/mu-saturating-sets-pg2q-mu2>;
  (1,2)-saturating sets q = 79..139, <https://github.com/verifyhash/mu-saturating-sets-pg2q-mu2-q79-139>;
  (1,3)/(1,4)-saturating sets for square q = 16..169,
  <https://github.com/verifyhash/mu-saturating-sets-pg2q-mu-3-4-square-q-16-169>.

## Data format

`geometry/sat_mu<mu>_q<q>_n<n>.txt` — one point per line, three space-separated
homogeneous coordinates over GF(q) (integers in 0..q-1, leading nonzero entry
normalized to 1), preceded by a single `#` header line giving mu, q and n.
Directly ingestible by Magma, GAP, Sage, Python or C++.

## Verification

```
python3 verify_mu34_saturating_pg2q.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every one of the 50 files, the
n listed points are distinct normalized points of PG(2,q), span the plane,
mu-fold saturate every outside point, and the set is minimal (removing any
single point destroys spanning or mu-fold saturation), and the size matches the
table above.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T17:15:39Z`
- **Strongest Prior Published Record Checked:** D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco, 'Further results on multiple coverings of the farthest-off points', Advances in Mathematics of Communications 10(3), 613-632 (2016) / arXiv:1506.00392 (https://ar5iv.arxiv.org/html/1506.00392, https://doi.org/10.3934/amc.2016030): no explicit (1,3)- or (1,4)-saturating set sizes are tabulated for q >= 13 (Table 4 covers q <= 9, Table 5 covers q <= 5); the strongest derivable prior upper bounds for odd prime q = 13..113 are min(q+1, n_2(q)+ell-bar(2,3,q), 3*ell-bar(2,3,q)) for mu=3 (ranging from 14 at q=13 to 92 at q=113) and min(q+1, 2*n_2(q), 4*ell-bar(2,3,q)) for mu=4 (ranging from 14 at q=13 to 114 at q=113), from Proposition 5.7 (ovals of size q+1 with mu=(q-1)/2), Remark 3.4, and Tables 2-3; probabilistic upper bound 2*(mu+1)*sqrt((q+1)*ln(q+1))+2 from arXiv:1505.01426 (https://arxiv.org/abs/1505.01426) is much larger (>50 at q=13, >188 at q=113). Every one of the 50 claimed sizes strictly beats all of these prior bounds.
- **Live External Sources Checked:**
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://arxiv.org/abs/1506.00392
  - https://doi.org/10.3934/amc.2016030
  - https://arxiv.org/abs/1505.01426
  - https://doi.org/10.3934/amc.2015.9.63
  - https://api.semanticscholar.org/graph/v1/paper/ARXIV:1506.00392/citations
  - https://api.semanticscholar.org/graph/v1/paper/DOI:10.3934/amc.2015.9.63/citations
  - https://export.arxiv.org/api/query?search_query=all:%22farthest-off%22
<!-- VERIFYHASH_PRIOR_ART_END -->
