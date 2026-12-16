# Small (1,mu)-saturating sets in PG(2,q) for mu = 3, 4 and square q = 16, 25, 49, 81, 121, 169

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25299975.svg)](https://doi.org/10.5281/zenodo.25299975)

## Definition

Let `PG(2,q)` be the Desarguesian projective plane of order `q`. A point set
`S` of `PG(2,q)` is **(1,mu)-saturating** if every point `P` of `PG(2,q) \ S`
lies on at least `mu` *distinct* secant lines of `S`, i.e. there are at least
`mu` distinct lines through `P`, each spanned by two points of `S`.

This is the strong (distinct-lines) form of the definition; a set satisfying it
also satisfies the weaker form in which secants are counted with multiplicity.
Write `l_mu(2,3,q)` for the smallest size of a (1,mu)-saturating set in
`PG(2,q)`. The points of such a set of size `n` form the parity check matrix of
an `[n, n-3]_q (2,mu)` MCF code (multiple covering of the farthest-off points).

## Results

This dataset contains twelve explicit, exactly verified (1,mu)-saturating sets.
Prior art for `mu >= 3` and `q >= 11` consists only of the general bounds of
Proposition 6.2 of the live source: the trivial lower bound
`l_mu(2,3,q) >= sqrt(2*mu*q)`, the probabilistic bound
`l_mu(2,3,q) < 66*sqrt(mu*q*ln q)`, and the Baer bound
`l_mu(2,3,q) <= mu*(3*sqrt(q) - 1)` for `q` a square. The live source
lists explicit small (1,mu)-saturating sets with `mu >= 3` only for
`q <= 9` (Tables 4 and 5); its Tables 2 and 3 concern `mu = 2` only.

Each `n` below is therefore a new upper bound on `l_mu(2,3,q)`, strictly below
the previously published Baer bound for that cell.

| q | mu | trivial LB `ceil(sqrt(2*mu*q))` | prior published UB `mu(3*sqrt(q)-1)` | **new UB (this dataset)** |
|---|----|------|------|------|
| 16  | 3 | 10 | 33  | **12** |
| 16  | 4 | 12 | 44  | **13** |
| 25  | 3 | 13 | 42  | **17** |
| 25  | 4 | 15 | 56  | **19** |
| 49  | 3 | 18 | 60  | **26** |
| 49  | 4 | 20 | 80  | **29** |
| 81  | 3 | 23 | 78  | **36** |
| 81  | 4 | 26 | 104 | **40** |
| 121 | 3 | 27 | 96  | **47** |
| 121 | 4 | 32 | 128 | **51** |
| 169 | 3 | 32 | 114 | **57** |
| 169 | 4 | 37 | 152 | **62** |

Equivalently, this gives `[12,9]_16(2,3)`, `[13,10]_16(2,4)`,
`[17,14]_25(2,3)`, `[19,16]_25(2,4)`, `[26,23]_49(2,3)`, `[29,26]_49(2,4)`,
`[36,33]_81(2,3)`, `[40,37]_81(2,4)`, `[47,44]_121(2,3)`,
`[51,48]_121(2,4)`, `[57,54]_169(2,3)` and `[62,59]_169(2,4)` MCF codes.

All twelve sets are also minimal: the verifier's point-deletion probe confirms
that removing a point destroys the (1,mu)-saturating property for the reported
instance, and each set was reduced until no single point could be removed.

## Live prior art

- Live source (retrieved 2026-12-16): <https://ar5iv.arxiv.org/html/1506.00392>
  — "Further results on multiple coverings of the farthest-off points",
  Tables 2-5 and Proposition 6.2.
- <https://arxiv.org/abs/1505.01426> — probabilistic upper bounds on saturating
  sets in projective planes.

## Data format

`geometry/sat_q<q>_mu<mu>_n<n>.txt` — one projective point per line, as three
homogeneous coordinates `x y z` over `GF(q)`, space separated, with a short `#`
header. Field elements are encoded as integers `0 .. q-1` by base-`p` digit
packing of the polynomial representation; the verification script reconstructs
the same field from scratch (it searches for the lexicographically first
primitive polynomial `x^e = -sum f_i x^i`) and is self-contained, so the
encoding is fully determined by the files plus the verifier.

## Verification

Zero-dependency, pure Python 3, no external libraries:

```
python3 -I verify_mu_saturating_pg2q.py
```

It rebuilds `GF(q)` and `PG(2,q)` from scratch, forms every secant line of each
set, counts the distinct secants through every point outside the set, checks
`>= mu` for all of them, and runs fail-closed mutation tests. It prints
`[VERIFY PASS]` and exits 0 only if every check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T16:44:17Z`
- **Strongest Prior Published Record Checked:** Bartoli, Davydov, Giulietti, Marcugini, Pambianco, 'Further results on multiple coverings of the farthest-off points' (AMC 10(3):613-632, 2016; https://ar5iv.arxiv.org/html/1506.00392) tabulates mu>=3 sets only for q<=9 (Tables 4-5) and gives Proposition 6.2(iii) Baer bound l_mu(2,3,q) <= mu(3*sqrt(q)-1) (33,44; 42,56; 60,80; 78,104; 96,128; 114,152), Remark 3.4 / Tables 2-3 disjoint-union bounds (q=16: 20,22; q=25: 29,34; q=49: 47,58; q=81: 70,90), Proposition 5.4 Baer subplane q+sqrt(q)+1 (21,31,57,91,133,183, multiplicity-only), and classical hyperoval/conic sizes (q=16: 18; q=25: 26; q=49: 50; q=81: 82; q=121: 122; q=169: 170). Bartoli et al., 'On upper bounds on the smallest size of a saturating set in a projective plane' (https://ar5iv.arxiv.org/html/1505.01426, Theorem 4.1) gives the non-constructive probabilistic bound s_4(2,169) <= floor(2.8*sqrt(170*ln(170))+2) = 84. All 12 dataset sets (12,13; 17,19; 26,29; 36,40; 47,51; 57,62) strictly beat every one of these prior bounds.
- **Live External Sources Checked:**
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://doi.org/10.3934/amc.2016030
  - https://ar5iv.arxiv.org/html/1505.01426
  - https://doi.org/10.3934/amc.2015.9.63
  - https://ar5iv.arxiv.org/html/1701.01379
  - https://ar5iv.arxiv.org/html/1702.07939
  - https://ar5iv.arxiv.org/html/2101.12722
  - https://ar5iv.arxiv.org/html/2310.02715
<!-- VERIFYHASH_PRIOR_ART_END -->
