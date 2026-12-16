# Small (1,2)-saturating sets in PG(2,q) for q = 19, 25, 27, 29, 32, 37, 41, 43, 47, 49

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25299369.svg)](https://doi.org/10.5281/zenodo.25299369)

A set `S` of points of `PG(2,q)` is **(1,mu)-saturating** (Bartoli, Davydov, Giulietti, Marcugini,
Pambianco, Definition 2.4 with rho = 1, N = 2) if

* **(M1)** `S` generates `PG(2,q)` (i.e. `S` is not contained in a line);
* **(M3)** every point `Q` of `PG(2,q)` not in `S` lies on lines spanned by points of `S` of total
  multiplicity at least `mu`, the multiplicity of a line `L` being `binom(|L ∩ S|, 2)`.

Equivalently, `S` is the set of parity-check columns of a q-ary linear `[n, n-3]_q 2` multiple
covering of the farthest-off points (MCF code) with multiplicity `mu`.

## New verified values (mu = 2)

| q | previous smallest known n | n here |
|---|---|---|
| 19 | 13 | 13 (tie) |
| 25 | 17 | **15** |
| 27 | 17 | **16** |
| 29 | 19 | **16** |
| 32 | 20 | **17** |
| 37 | 23 | **19** |
| 41 | 25 | **20** |
| 43 | 25 | **21** |
| 47 | 27 | **21** |
| 49 | 29 | **22** |

Live prior art (retrieved 2026-12-16): A. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini,
F. Pambianco, *Further results on multiple coverings of the farthest-off points*,
[arXiv:1506.00392](https://arxiv.org/abs/1506.00392), Table 2 ("The number of nonequivalent minimal
(1,2)-saturating n-sets in PG(2,q) and the spectrum of sizes n"), whose size spectra for these q
begin at 13, 17, 17, 19, 20, 23, 25, 25, 27, 29 respectively. The trivial lower bound of that paper
is `l_mu(2,3,q) >= sqrt(2*mu*q)`, i.e. 9, 10, 11, 11, 12, 13, 13, 14, 14, 14 for these q.

Every set here attains minimum outside-point weight exactly 2, hence is a *minimal*
(1,2)-saturating set: deleting any single point destroys (M3).

## Data

`geometry/pg2_<q>_mu2_n<n>.txt` — one normalized homogeneous point `(x0 x1 x2)` per line, with a
`#` header giving the field, `q`, `mu`, `n` and the previous best. Field elements of `GF(p^k)` are
encoded as integers `0..q-1` representing `sum a_i x^i` with the reduction polynomial stated in
`verify_saturating.py`; for prime `q` this is simply `Z_q`.

## Verification

```
python3 verify_saturating.py geometry
```

prints `[VERIFY PASS]` and exits 0. The script rebuilds `GF(q)`, all `q^2+q+1` points and lines of
`PG(2,q)` and the full incidence structure from scratch, checks (M1) and (M3) for every set, and
runs fail-closed mutation tests (point deletion, point replacement, stricter `mu`).

## License

MIT — Copyright (c) 2026 VerifyHash · <https://verifyhash.com> · hello@verifyhash.com

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T16:20:58Z`
- **Strongest Prior Published Record Checked:** D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco, 'Further results on multiple coverings of the farthest-off points', arXiv:1506.00392 (2015) / Adv. Math. Commun. 10(3):613-632 (2016), Table 2 (https://arxiv.org/abs/1506.00392, https://doi.org/10.3934/amc.2016030): smallest known minimal (1,2)-saturating n-set sizes in PG(2,q) are q=19: 13, q=25: 17, q=27: 17, q=29: 19, q=32: 20, q=37: 23, q=41: 25, q=43: 25, q=47: 27, q=49: 29. Citation and literature checks through 2026 found no subsequent improvements to these (1,2)-saturating set sizes in PG(2,q).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1506.00392
  - https://arxiv.org/src/1506.00392
  - https://doi.org/10.3934/amc.2016030
  - https://www.aimsciences.org/article/doi/10.3934/amc.2016030
  - https://doi.org/10.3934/amc.2015.9.63
  - https://arxiv.org/abs/1505.01426
  - https://arxiv.org/abs/1702.07939
  - https://arxiv.org/abs/1808.09301
<!-- VERIFYHASH_PRIOR_ART_END -->
