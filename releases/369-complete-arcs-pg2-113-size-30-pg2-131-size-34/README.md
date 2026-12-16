# Complete arcs of size 30 in PG(2,113) and size 34 in PG(2,131)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25289463.svg)](https://doi.org/10.5281/zenodo.25289463)

## Problem

A **k-arc** in the Desarguesian projective plane PG(2,q) is a set of k points no
three of which are collinear. An arc is **complete** (equivalently, *saturating*)
if it is maximal, i.e. every point of PG(2,q) lies on a secant — a line joining
two points of the arc. Let

> t_2(2,q) = the smallest size of a complete arc in PG(2,q).

Exact values of t_2(2,q) are known only for small q; for larger q the literature
records the smallest *known* size, an upper bound on t_2(2,q).

## New values

| q | smallest known size, live prior art | this dataset | improvement |
|---|---|---|---|
| 113 | 33 | **30** | −3 |
| 131 | 36 | **34** | −2 |

Hence

* t_2(2,113) ≤ 30
* t_2(2,131) ≤ 34

## Prior art (retrieved live 2026-12-16)

D. Bartoli, A. A. Davydov, G. Faina, S. Marcugini, F. Pambianco,
*Tables, bounds and graphics of the smallest known sizes of complete arcs in the
plane PG(2,q) for all q ≤ 160001 and sporadic q in the interval
[160801 … 430007]*, [arXiv:1312.2155](https://arxiv.org/abs/1312.2155),
ancillary file
[`anc/dataTable4.csv`](https://arxiv.org/src/1312.2155/anc/dataTable4.csv),
which lists `113, 33` and `131, 36`.

Companion fixed-order-of-points tables:
[arXiv:1404.0469](https://arxiv.org/abs/1404.0469).

Earlier datasets in this series:
* t_2(2,103) ≤ 30 — https://github.com/verifyhash/complete-arc-pg2-103-size-30
* t_2(2,107) ≤ 31 — https://github.com/verifyhash/complete-arc-pg2-107-size-31

## Data

`geometry/complete_arc_pg2_113_size30.txt` — 30 points of PG(2,113)
`geometry/complete_arc_pg2_131_size34.txt` — 34 points of PG(2,131)

One point per line, homogeneous coordinates `x y z` over F_q with
0 ≤ x,y,z < q, `#` comment header.

## Verification

```
python3 verify_complete_arcs.py
```

Exact integer arithmetic modulo q only; no dependencies. The script checks that
each point set consists of distinct points of PG(2,q), that no three of them are
collinear (3×3 determinants), and that all q²+q+1 points of PG(2,q) lie on a
secant, and runs two fail-closed mutation tests. It prints `[VERIFY PASS]` and
exits 0 only if every check succeeds.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T12:10:17Z`
- **Strongest Prior Published Record Checked:** t_2(2,113) <= 33 and t_2(2,131) <= 36 in D. Bartoli, A. A. Davydov, G. Faina, A. A. Kreshchuk, S. Marcugini, F. Pambianco, 'Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane PG(2,q) for all q <= 160001 and sporadic q in the interval [160801...430007]', arXiv:1312.2155v3 (2015), Table 4 (https://arxiv.org/src/1312.2155/anc/dataTable4.csv); companion FOP lexiarc table gives 40 and 41 (https://arxiv.org/src/1404.0469v3/anc/dataTable3.csv) and random complete arc table gives 38 and 41 (https://arxiv.org/src/1405.5862v1/anc/dataTable1.csv).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1312.2155
  - https://arxiv.org/src/1312.2155/anc/dataTable4.csv
  - https://arxiv.org/src/1312.2155v3/anc/dataTable1.csv
  - https://arxiv.org/abs/1404.0469
  - https://arxiv.org/src/1404.0469v3/anc/dataTable3.csv
  - https://arxiv.org/abs/1405.5862
  - https://arxiv.org/src/1405.5862v1/anc/dataTable1.csv
  - https://zenodo.org/api/records?q=%22complete+arc%22+%22PG(2%22&size=20
<!-- VERIFYHASH_PRIOR_ART_END -->
