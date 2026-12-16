# A complete arc of size 58 in PG(2,307)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25296037.svg)](https://doi.org/10.5281/zenodo.25296037)

## Problem

For a prime power `q`, an **arc** in the projective plane `PG(2,q)` is a set of points
no three of which are collinear. An arc is **complete** (equivalently, **saturating**)
if it is not contained in a larger arc, i.e. every one of the `q^2+q+1` points of the
plane lies on a secant (bisecant) line of the set. Let `t_2(2,q)` denote the smallest
size of a complete arc in `PG(2,q)`.

## Result

This dataset contains an explicit complete arc of size **58** in `PG(2,307)`, giving

```
t_2(2,307) <= 58.
```

| q   | prior smallest known size | this dataset |
|-----|---------------------------|--------------|
| 307 | 62                        | **58**       |

Prior art (live, retrieved 2026-12-16): A.A. Davydov, G. Faina, S. Marcugini,
F. Pambianco, *Tables, bounds and graphics of the smallest known sizes of complete arcs
in the plane PG(2,q) for all q <= 160001 and sporadic q in the interval [160801 ... 430007]*,
<https://arxiv.org/abs/1312.2155>, Table 4 (`q = 307`, entry `62`).

## Data

`geometry/complete_arc_pg2_307_size58.txt` — one point per line, homogeneous coordinates
`X Y Z` over `GF(307)`; a `#` header records the field, the size and the prior bound.

## Verification

```
python3 verify_complete_arcs_pg2q.py --selftest
```

The verifier is zero-dependency Python 3. It checks exactly, over `GF(307)`, that the
307-plane coordinates are valid and pairwise distinct points, that no three of the 58
points are collinear (all `C(58,3)` exact `3x3` determinants), that the `C(58,2)` secant
lines together cover all `307^2+307+1 = 94557` points of the plane (so the arc is
complete), and that the size is strictly below the published prior bound. The
`--selftest` flag additionally runs fail-closed mutation tests: tampered copies of the
data (dropped, duplicated, replaced points, mismatched claimed size) must all be rejected.
It prints `[VERIFY PASS]` and exits 0 only if every check passes.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T14:42:17Z`
- **Strongest Prior Published Record Checked:** t_2(2,307) <= 62 in D. Bartoli, A.A. Davydov, G. Faina, A.A. Kreshchuk, S. Marcugini, F. Pambianco, 'Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane PG(2,q) for all q<=160001 and sporadic q in the interval [160801...430007]' (arXiv:1312.2155v3, Table 4 & anc/dataTable4.csv, https://arxiv.org/abs/1312.2155; journal version J. Geom. 107(1):89-117, 2016, https://doi.org/10.1007/s00022-015-0277-z) and D. Bartoli's live complete-arc table (https://cage.ugent.be/~dbartoli/Tabella.html and https://cage.ugent.be/~dbartoli/307.html, listing t_2(307)=62).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1312.2155
  - https://arxiv.org/e-print/1312.2155
  - https://cage.ugent.be/~dbartoli/Tabella.html
  - https://cage.ugent.be/~dbartoli/307.html
  - https://arxiv.org/abs/1404.0469
  - https://arxiv.org/abs/1405.5862
  - https://doi.org/10.1007/s00022-015-0277-z
  - https://arxiv.org/abs/1609.05657
<!-- VERIFYHASH_PRIOR_ART_END -->
