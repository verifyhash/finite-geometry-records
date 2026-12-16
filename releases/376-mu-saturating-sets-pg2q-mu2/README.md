# Small minimal (1,2)-saturating sets in PG(2,q), q = 31, 53, 59, 61, 67, 71, 73

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25298374.svg)](https://doi.org/10.5281/zenodo.25298374)

## Definition

Let `S` be a set of points of the Desarguesian projective plane `PG(2,q)`.
For a line `L`, its secant multiplicity with respect to `S` is `C(|L ∩ S|, 2)`.
`S` is a **(1,μ)-saturating set** if

* (M1) `S` spans `PG(2,q)` (it is not contained in a line);
* (M2) `S ≠ PG(2,q)`;
* (M3) every point `Q ∈ PG(2,q) \ S` lies on secants of `S` of total multiplicity at least `μ`,
  i.e. `#{ {A,B} ⊆ S : Q ∈ AB } ≥ μ`.

`S` is **minimal** if no proper subset of `S` is (1,μ)-saturating.
`ℓ_μ(2,3,q)` denotes the smallest size of a (1,μ)-saturating set in `PG(2,q)`.
Via the standard correspondence, the columns of the parity-check matrix of a
`(2,μ)`-MCF code (multiple covering of the farthest-off points) of codimension 3
form a (1,μ)-saturating set, so each set below gives a `[n, n-3, d]_q 2` code that is
a (2,2)-MCF code.

## New values (μ = 2)

All sets below are verified minimal (1,2)-saturating sets. Each strictly improves the
smallest size recorded in the live prior-art table.

| q  | prior best known n | **new n** | improvement | trivial lower bound ⌈√(2μq)⌉ = ⌈2√q⌉ |
|----|-----|-----|-----|-----|
| 31 | 19  | **17** | −2 | 12 |
| 53 | 31  | **24** | −7 | 15 |
| 59 | 33  | **26** | −7 | 16 |
| 61 | 35  | **27** | −8 | 16 |
| 67 | 37  | **28** | −9 | 17 |
| 71 | 39  | **29** | −10 | 17 |
| 73 | 41  | **30** | −11 | 18 |

Hence `ℓ_2(2,3,q) ≤ n` for each `q` above, in particular
`ℓ_2(2,3,73) ≤ 30` and `ℓ_2(2,3,53) ≤ 24`.

## Prior art

* D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco,
  *Further results on multiple coverings of the farthest-off points*,
  arXiv:1506.00392, <https://arxiv.org/abs/1506.00392>
  (retrieved 2026-12-16 from <https://ar5iv.arxiv.org/html/1506.00392>).
  Table 2 gives, for `q = 31`, the spectrum of sizes of minimal (1,2)-saturating sets
  found there, starting at `n = 19`; Table 3 gives the sizes of the small
  (1,2)-saturating `n`-sets found there for `q ≥ 53`:
  `q = 53 : 31`, `59 : 33`, `61 : 35`, `67 : 37`, `71 : 39`, `73 : 41`.
* A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco et al.,
  *On upper bounds on the smallest size of a saturating set in a projective plane*,
  arXiv:1505.01426, gives the probabilistic bound
  `ℓ_μ(2,3,q) ≤ 2(μ+1)√((q+1) ln(q+1)) + 2`, which is weaker than the values above
  for every `q` listed.

No later published or online value for these cells was found (searched 2026-12-16).

## Data

`geometry/sat_mu2_q<q>_n<n>.txt` — one projective point per line, homogeneous
coordinates `x y z` over `GF(q)`, normalized so that the leading nonzero coordinate is 1.
A `#` header records the field and parameters.

## Verification

```
python3 verify_mu_saturating_pg2q.py
```

Prints `[VERIFY PASS]` and exits 0 only if, for every data file, the point set is a
genuine minimal (1,2)-saturating set of `PG(2,q)` — checked by brute-force enumeration
of all `C(n,2)` secants against all `q²+q+1` points, together with (M1) and (M2) — and
strictly smaller than the prior best known size. Fail-closed mutation tests are included.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T15:48:12Z`
- **Strongest Prior Published Record Checked:** D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco, 'Further results on multiple coverings of the farthest-off points', arXiv:1506.00392 (https://ar5iv.arxiv.org/html/1506.00392) / Advances in Mathematics of Communications 10(3):613-632, 2016 (https://doi.org/10.3934/amc.2016030), Table 2 (q=31: n=19) and Table 3 (q=53: n=31, q=59: n=33, q=61: n=35, q=67: n=37, q=71: n=39, q=73: n=41); probabilistic bound in arXiv:1505.01426 (https://ar5iv.arxiv.org/html/1505.01426) is strictly weaker across all seven q.
- **Live External Sources Checked:**
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://arxiv.org/abs/1506.00392
  - https://www.aimsciences.org/article/doi/10.3934/amc.2016030
  - https://ar5iv.arxiv.org/html/1505.01426
  - https://ar5iv.arxiv.org/html/1702.07939
  - https://arxiv.org/abs/1701.01379
  - https://api.opencitations.net/index/v2/citations/doi:10.3934/amc.2016030
  - https://api.opencitations.net/index/v2/citations/doi:10.3934/amc.2015.9.63
<!-- VERIFYHASH_PRIOR_ART_END -->
