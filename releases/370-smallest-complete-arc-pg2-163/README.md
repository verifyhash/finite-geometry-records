# A complete 38-arc in the projective plane PG(2,163)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25291016.svg)](https://doi.org/10.5281/zenodo.25291016)

An **arc** in the Desarguesian projective plane `PG(2,q)` is a set of points no three
of which are collinear. An arc is **complete** if it is not contained in a larger arc,
equivalently if every point of the plane either belongs to the arc or lies on a
bisecant (a line meeting the arc in exactly two points). `t_2(2,q)` denotes the
smallest size of a complete arc in `PG(2,q)`.

## Result

A complete arc of size **38** in `PG(2,163)` (field `GF(163)`; the plane has
`163^2+163+1 = 26733` points), given explicitly in `geometry/arc_pg2_163.txt`.

| q | smallest known size (live prior art) | this dataset |
|---|---|---|
| 163 | 41 | **38** |

Prior art (retrieved 2026-12-16): Table 4 (ancillary file `dataTable4.csv`) of
*Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane
PG(2,q) for all q <= 160001 and sporadic q in the interval [160801...430007]*,
<https://arxiv.org/pdf/1312.2155>, lists the smallest known size 41 for `q = 163`.
No smaller complete arc for `q = 163` appears in the published literature or in
public datasets as of 2026-12-16. Hence `t_2(2,163) <= 38`.

## Data format

`geometry/arc_pg2_163.txt`: one point per line, three space-separated homogeneous
coordinates `x y z` over `GF(163)`, first nonzero coordinate normalised to 1.
Lines beginning with `#` are comments.

## Verification

```
python3 verify_complete_arc_pg2_163.py
```

The script recomputes everything exactly over `GF(163)`: it tests all 8436 point
triples for collinearity, then verifies that every one of the 26733 points of the
plane lies in the arc or on a bisecant. It also runs fail-closed mutation tests
(dropping a point, perturbing a point, and a deliberately collinear triple must all
be rejected). It prints `[VERIFY PASS]` and exits 0 only on full exact success.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T12:34:19Z`
- **Strongest Prior Published Record Checked:** t_2(2,163) <= 41 in Table 4 (ancillary dataTable4.csv) of Bartoli, Davydov, Faina, Kreshchuk, Marcugini, and Pambianco, 'Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane PG(2,q) for all q <= 160001 and sporadic q in the interval [160801...430007]', arXiv:1312.2155v3 (2015), https://arxiv.org/abs/1312.2155v3 and https://arxiv.org/src/1312.2155v3/anc/dataTable4.csv (entry: '163, 41').
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1312.2155v3
  - https://arxiv.org/src/1312.2155v3/anc/dataTable4.csv
  - https://arxiv.org/abs/1404.0469v3
  - https://arxiv.org/src/1404.0469v3/anc/dataTable3.csv
  - https://arxiv.org/abs/2611.20167v1
  - https://arxiv.org/abs/2007.00911
  - https://api.github.com/repos/verifyhash/smallest-complete-arc-pg2-163
<!-- VERIFYHASH_PRIOR_ART_END -->
