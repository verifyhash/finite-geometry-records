# Small (1,2)-saturating sets in PG(2,q) for q = 23, 81, 121, 125, 169

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25300417.svg)](https://doi.org/10.5281/zenodo.25300417)

A set `S` of points of the projective plane `PG(2,q)` is **(1,mu)-saturating** if

* (M1) `S` generates `PG(2,q)` (it is not contained in a line);
* (M2) some point of `PG(2,q)` is not in `S`;
* (M3) every point `Q` of `PG(2,q) \ S` lies on lines spanned by points of `S` of total
  multiplicity at least `mu`, where a line `L` carries multiplicity `m_L = C(|L ∩ S|, 2)`
  (the number of unordered pairs of distinct points of `S` spanning `L`).

Equivalently for (M3): for every `Q` not in `S`,
`#{ {A,B} ⊆ S : A ≠ B, Q ∈ AB } ≥ mu`.

Such sets are the geometric counterpart of `(2,mu)`-MCF codes (multiple coverings of the
farthest-off points). `S` is **minimal** if no proper subset is `(1,mu)`-saturating.

## New verified configurations (mu = 2)

| q | new size (this dataset) | smallest size previously published | trivial lower bound `⌈2√q⌉` |
|---|---|---|---|
| 23 | **14** | 15 | 10 |
| 81 | **32** | 45 | 18 |
| 121 | **41** | 64 | 22 |
| 125 | **41** | 67 | 23 |
| 169 | **49** | 76 | 26 |

All five sets are verified minimal `(1,2)`-saturating sets.

### Prior art (live values retrieved 2026-12-16)

* D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco,
  *Further results on multiple coverings of the farthest-off points*,
  [arXiv:1506.00392](https://arxiv.org/abs/1506.00392) —
  Table 2 (size spectrum of minimal `(1,2)`-saturating sets, `q ≤ 49`) gives smallest
  listed size 15 for `q = 23`; Table 3 gives 45 for `q = 81` and 67 for `q = 125`.
* For square `q` not listed in those tables (`q = 121, 169`) the quoted previous value is the
  Baer-subplane bound `mu(3√q − 1)` of the same paper: 64 for `q = 121`, 76 for `q = 169`.

## Data

`geometry/pg2_<q>_mu2_n<n>.txt` — one point per line, three homogeneous coordinates
`x y z` given as `GF(q)` element codes. A code `0 ≤ a < q` encodes the polynomial
`sum_i digit_i(a, base p) · x^i` in `GF(q) = GF(p)[x]/(f)`, where `f` is fixed by the rule
stated in each file header (and rebuilt independently by the verification script):
`x^h = sum_i c_i x^i` for the smallest coefficient code `c` making `x` a primitive element.
For prime `q` the codes are ordinary residues mod `q`.

## Verification

```
python3 verify_mu2_saturating_pg2q.py
```

Exact finite-field verification of (M1), (M2), (M3) with `mu = 2` and of minimality, plus
fail-closed mutation tests. Prints `[VERIFY PASS]` and exits 0 only if every set verifies.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T17:00:23Z`
- **Strongest Prior Published Record Checked:** Explicit published records in Bartoli, Davydov, Giulietti, Marcugini, Pambianco, 'Further results on multiple coverings of the farthest-off points', Adv. Math. Commun. 10(3):613-632 (2016), https://arxiv.org/abs/1506.00392 (https://ar5iv.arxiv.org/html/1506.00392): q=23 -> 15 (Table 2), q=81 -> 45 (Table 3), q=125 -> 67 (Table 3), plus Baer bound mu*(3*sqrt(q)-1) giving q=121 -> 64 and q=169 -> 76 (Prop. 6.2(iii)). Stronger derived/probabilistic upper bounds from Bartoli et al. (2015) https://arxiv.org/abs/1505.01426 Thm. 4.1 (non-constructive: q=121 -> 60, q=125 -> 61, q=169 -> 72) and doubling complete arcs from https://arxiv.org/abs/1312.2155 via Remark 3.4 of 1506.00392 (q=121 -> 60, q=125 -> 60) are all strictly beaten by the new explicit sizes 14, 32, 41, 41, 49.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1506.00392
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://arxiv.org/abs/1505.01426
  - https://ar5iv.arxiv.org/html/1505.01426
  - https://arxiv.org/abs/1312.2155
  - https://ar5iv.arxiv.org/html/1312.2155
  - https://arxiv.org/abs/0904.3835
  - https://ar5iv.arxiv.org/html/0904.3835
<!-- VERIFYHASH_PRIOR_ART_END -->
