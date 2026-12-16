# A complete 31-arc in PG(2,107)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25288613.svg)](https://doi.org/10.5281/zenodo.25288613)

## Problem

Let `PG(2,q)` be the Desarguesian projective plane of order `q`. A **k-arc** is a set of
`k` points, no three of which are collinear. An arc is **complete** (equivalently
**saturating**) if it is not contained in a larger arc; equivalently, every point of the
plane lies on a secant (a line joining two arc points). The quantity

    t_2(2,q) = smallest size of a complete arc in PG(2,q)

is a long-studied invariant; published tables list the smallest **known** such sizes.

## New result

    t_2(2,107) <= 31      (previous smallest known size: 32)

An explicit complete 31-arc of `PG(2,107)` is given in
[`geometry/complete_arc_pg2_107_size31.txt`](geometry/complete_arc_pg2_107_size31.txt),
one point per line as homogeneous coordinates `x y z` over `F_107`.

| q | smallest known size of a complete arc in PG(2,q) (live prior art) | this dataset |
|---|---|---|
| 107 | 32 | **31** |

Prior art (retrieved 2026-12-16): A. A. Davydov, G. Faina, S. Marcugini, F. Pambianco,
*Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane
PG(2,q) for all q <= 160001 and sporadic q in the interval [160801 ... 430007]*,
[arXiv:1312.2155](https://arxiv.org/abs/1312.2155), ancillary file `dataTable4.csv`,
entry `107, 32`.

Related earlier VerifyHash dataset — *A complete 30-arc in PG(2,103)*:
<https://github.com/verifyhash/complete-arc-pg2-103-size-30>,
doi [10.5281/zenodo.PENDING](https://doi.org/10.5281/zenodo.PENDING).

## Verification

```
python3 verify_complete_arc_pg2_107.py
```

Zero dependencies (Python 3 standard library only); runs in about one second. It checks,
with exact integer arithmetic modulo 107, that the 31 points are pairwise distinct points
of `PG(2,107)`, that no three of them are collinear (all 4495 triple determinants are
nonzero), and that all `107^2 + 107 + 1 = 11557` points of the plane lie on a secant of
the arc. It then runs four fail-closed mutation tests and prints `[VERIFY PASS]`, exiting
0, only if every check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T11:54:16Z`
- **Strongest Prior Published Record Checked:** t_2(2,107) <= 32 in D. Bartoli, A. A. Davydov, G. Faina, A. A. Kreshchuk, S. Marcugini, F. Pambianco, 'Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane PG(2,q) for all q <= 160001 and sporadic q in the interval [160801 ... 430007]', arXiv:1312.2155v3 (revised 2015-06-28), ancillary file dataTable4.csv (entry '107, 32') and HTML Table 4 (https://arxiv.org/abs/1312.2155, https://arxiv.org/src/1312.2155v3/anc/dataTable4.csv); companion FOP/lexiarc and random-arc tables give 39 (arXiv:1404.0469v3) and 35 (arXiv:1405.5862v1), with no subsequent improvement found through 2026.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1312.2155
  - https://arxiv.org/src/1312.2155v3/anc/dataTable4.csv
  - https://arxiv.org/src/1312.2155v3/anc/dataTable1.csv
  - https://arxiv.org/html/1312.2155v3
  - https://arxiv.org/abs/1404.0469
  - https://arxiv.org/src/1404.0469v3/anc/dataTable3.csv
  - https://arxiv.org/abs/1405.5862
  - https://arxiv.org/src/1405.5862v1/anc/dataTable1.csv
<!-- VERIFYHASH_PRIOR_ART_END -->
