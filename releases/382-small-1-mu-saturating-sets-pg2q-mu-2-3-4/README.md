# Small (1,mu)-saturating sets in PG(2,q) for mu = 2, 3, 4

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25306601.svg)](https://doi.org/10.5281/zenodo.25306601)

A set S of points of the projective plane PG(2,q) is **(1,mu)-saturating** if

* (M1) S spans PG(2,q);
* (M2) S is not the whole plane;
* (M3) for every point Q of PG(2,q) not in S, the number of secants of S through Q,
  counted with multiplicity, is at least mu, where a line L has multiplicity
  C(|L cap S|, 2).

S is **minimal** if no (n-1)-subset of S is (1,mu)-saturating. A (1,mu)-saturating
n-set in PG(2,q) is equivalent to a linear [n, n-3]_q 2 code that is a
(2,mu)-multiple covering of the farthest-off points (MCF code).

This dataset contains **73 explicitly listed minimal (1,mu)-saturating n-sets**
in PG(2,q) for prime q, mu = 2, 3, 4. **67 of them are strictly smaller than the
best size previously recorded in the literature**; the remaining 6 reproduce the
known exact optimum (q = 5 and q = 7, all three mu), which calibrates the data.

## Prior art

D. Bartoli, A. A. Davydov, M. Giulietti, S. Marcugini, F. Pambianco,
*Further results on multiple coverings of the farthest-off points*,
Adv. Math. Commun. 10 (2016) 613-632; arXiv:[1506.00392](https://arxiv.org/abs/1506.00392)
(live table retrieved 2026-12-16 from https://ar5iv.arxiv.org/html/1506.00392).

* Table 4 of that paper classifies minimal (1,mu)-saturating sets for mu = 3, ..., 10
  only for q <= 9. For mu = 3, 4 and q >= 11 the only size bound previously on
  record is the general upper bound |S| <= q + mu + 1 (valid for mu <= q + 2).
* Table 3 of that paper lists sizes of small (1,2)-saturating sets for
  53 <= q <= 139.

The "prior best known" column below is Table 4 where it applies, Table 3 for mu = 2,
and otherwise the general bound q + mu + 1.

## New values, mu = 3

| q | new n | lower bound ceil(sqrt(2*mu*q)) | prior best known |
|---|---|---|---|
| 5 | **8** | 6 | 8 |
| 7 | **8** | 7 | 8 |
| 11 | **11** | 9 | 15 |
| 13 | **12** | 9 | 17 |
| 17 | **14** | 11 | 21 |
| 19 | **15** | 11 | 23 |
| 23 | **17** | 12 | 27 |
| 29 | **19** | 14 | 33 |
| 31 | **20** | 14 | 35 |
| 37 | **22** | 15 | 41 |
| 41 | **24** | 16 | 45 |
| 43 | **25** | 17 | 47 |
| 47 | **26** | 17 | 51 |
| 53 | **28** | 18 | 57 |
| 59 | **30** | 19 | 63 |
| 61 | **31** | 20 | 65 |
| 67 | **33** | 21 | 71 |
| 71 | **34** | 21 | 75 |
| 73 | **35** | 21 | 77 |
| 79 | **36** | 22 | 83 |
| 83 | **37** | 23 | 87 |
| 89 | **38** | 24 | 93 |
| 97 | **41** | 25 | 101 |
| 101 | **42** | 25 | 105 |
| 103 | **42** | 25 | 107 |
| 107 | **43** | 26 | 111 |
| 109 | **44** | 26 | 113 |
| 113 | **45** | 27 | 117 |

## New values, mu = 4

| q | new n | lower bound ceil(sqrt(2*mu*q)) | prior best known |
|---|---|---|---|
| 5 | **9** | 7 | 9 |
| 7 | **10** | 8 | 10 |
| 11 | **12** | 10 | 16 |
| 13 | **14** | 11 | 18 |
| 17 | **16** | 12 | 22 |
| 19 | **17** | 13 | 24 |
| 23 | **18** | 14 | 28 |
| 29 | **21** | 16 | 34 |
| 31 | **22** | 16 | 36 |
| 37 | **23** | 18 | 42 |
| 41 | **27** | 19 | 46 |
| 43 | **27** | 19 | 48 |
| 47 | **29** | 20 | 52 |
| 53 | **31** | 21 | 58 |
| 59 | **33** | 22 | 64 |
| 61 | **34** | 23 | 66 |
| 67 | **36** | 24 | 72 |
| 71 | **36** | 24 | 76 |
| 73 | **38** | 25 | 78 |
| 79 | **39** | 26 | 84 |
| 83 | **41** | 26 | 88 |
| 89 | **42** | 27 | 94 |
| 97 | **44** | 28 | 102 |
| 101 | **45** | 29 | 106 |
| 103 | **46** | 29 | 108 |
| 107 | **47** | 30 | 112 |
| 109 | **48** | 30 | 114 |
| 113 | **48** | 31 | 118 |

## New values, mu = 2

| q | new n | lower bound ceil(sqrt(2*mu*q)) | prior best known |
|---|---|---|---|
| 5 | **6** | 5 | 6 |
| 7 | **8** | 6 | 8 |
| 53 | **25** | 15 | 31 |
| 59 | **27** | 16 | 33 |
| 61 | **28** | 16 | 35 |
| 67 | **29** | 17 | 37 |
| 71 | **30** | 17 | 39 |
| 73 | **31** | 18 | 41 |
| 79 | **32** | 18 | 39 |
| 83 | **33** | 19 | 45 |
| 89 | **35** | 19 | 49 |
| 97 | **37** | 20 | 53 |
| 101 | **37** | 21 | 55 |
| 103 | **38** | 21 | 55 |
| 107 | **39** | 21 | 57 |
| 109 | **39** | 21 | 59 |
| 113 | **40** | 22 | 61 |

## Data format

`geometry/sat_sets.txt` holds one block per (q, mu) pair:

```
# BEGIN q=113 mu=3 n=45
<x> <y> <z>      <- homogeneous coordinates over F_q, one point per line
...
# END
```

Coordinates are normalized so that the first nonzero entry equals 1.

## Verification

```
python3 verify_mcf_saturating_pg2q.py geometry/sat_sets.txt
```

The script rebuilds PG(2,q) and its full point/line incidence from scratch, checks
(M1)-(M3) and minimality for every shipped set, checks each size against the trivial
lower bound ceil(sqrt(2*mu*q)) and against the prior bound on file, and runs
fail-closed mutation tests. It prints `[VERIFY PASS]` and exits 0 only if every
check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T20:54:30Z`
- **Strongest Prior Published Record Checked:** Bartoli, Davydov, Giulietti, Marcugini, Pambianco, 'Further results on multiple coverings of the farthest-off points', Adv. Math. Commun. 10 (2016) 613-632 (https://arxiv.org/abs/1506.00392, live HTML https://ar5iv.arxiv.org/html/1506.00392): Table 2 gives exact minima for mu=2, q=5 (6) and q=7 (8); Table 3 gives smallest known (1,2)-saturating sizes for prime q in [53,113] ranging from 31 (q=53) to 61 (q=113); Table 4 classifies mu=3,4 only for q<=9 (q=5: 8,9; q=7: 8,10), with general upper bound q+mu+1 (Prop. 6.1(ii)) and disjoint-union bound ell_mu(2,3,q) <= mu*ell(2,3,q) (Remark 3.4), which combined with complete-arc sizes in arXiv:1312.2155 (https://ar5iv.arxiv.org/html/1312.2155) and Table 2-3 implies derived upper bounds down to 25 (q=23, mu=3) through 94 (q=113, mu=3) and 78 (q=79, mu=4); probabilistic upper bounds in Bartoli et al. arXiv:1505.01426 (https://ar5iv.arxiv.org/html/1505.01426, Thm. 1.6) exceed q+mu+1 for all q<=113. Every one of the 67 new sets strictly beats all published and derived upper bounds.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1506.00392
  - https://ar5iv.arxiv.org/html/1506.00392
  - https://ar5iv.arxiv.org/html/1505.01426
  - https://ar5iv.arxiv.org/html/1702.07939
  - https://ar5iv.arxiv.org/html/1701.01379
  - https://ar5iv.arxiv.org/html/1312.2155
  - https://arxiv.org/abs/1909.00207
  - https://arxiv.org/abs/2101.12722
<!-- VERIFYHASH_PRIOR_ART_END -->
