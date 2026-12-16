# A complete arc of size 58 in PG(2,281)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25295809.svg)](https://doi.org/10.5281/zenodo.25295809)

An **arc** in the Desarguesian projective plane PG(2,q) is a set of points no
three of which are collinear. An arc is **complete** (equivalently *saturating*)
if it is contained in no larger arc; equivalently, every point of the plane lies
on a secant (bisecant) of the arc. The quantity t_2(2,q) denotes the smallest
size of a complete arc in PG(2,q).

## New verified value

| q | complete arc size (this dataset) | previously published smallest known |
|---|---|---|
| 281 | **58** | 59 |

The explicit 58-point complete arc is given in
`geometry/complete_arc_pg2_281_size58.txt` as homogeneous coordinates
`X Y Z` over F_281, one point per line.

## Prior art (live, retrieved 2026-12-16)

D. Bartoli, A. A. Davydov, G. Faina, A. A. Kreshchuk, S. Marcugini,
F. Pambianco, *Tables of sizes of small complete arcs in the plane PG(2,q)*,
[arXiv:1312.2155](https://arxiv.org/abs/1312.2155), Table 4
(entry q = 281: 59). The value 58 given here is strictly smaller, improving the
published upper bound on t_2(2,281).

## Verification

```
python3 verify_complete_arcs_pg2q.py --selftest geometry/*.txt
```

Zero-dependency Python 3. Over F_281 with exact integer arithmetic it checks
that the 58 points are distinct points of PG(2,281), that no three of them are
collinear (3x3 determinant over every triple), and that each of the
q^2 + q + 1 = 79243 points of the plane lies on a secant of the set. With
`--selftest` it also runs fail-closed mutation tests (point deletion,
duplication, substitution), each of which must be rejected. It prints
`[VERIFY PASS]` and exits 0 only if every check passes.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-16T14:34:24Z`
- **Strongest Prior Published Record Checked:** t_2(2,281) <= 59, Table 4 (Table4_q_2_10000.tex and anc/dataTable4.csv) of D. Bartoli, A. A. Davydov, G. Faina, A. A. Kreshchuk, S. Marcugini, F. Pambianco, 'Tables, bounds and graphics of the smallest known sizes of complete arcs in the plane PG(2,q) for all q<=160001 and sporadic q in the interval [160801...430007]', arXiv:1312.2155v3 (2015), https://arxiv.org/abs/1312.2155 (companion to J. Geom. 107(1):89-117, 2016, https://doi.org/10.1007/s00022-015-0277-z).
- **Live External Sources Checked:**
  - https://arxiv.org/abs/1312.2155
  - https://arxiv.org/e-print/1312.2155
  - https://arxiv.org/abs/1404.0469
  - https://arxiv.org/e-print/1404.0469
  - https://arxiv.org/abs/1405.5862
  - https://arxiv.org/e-print/1405.5862
  - https://doi.org/10.1007/s00022-015-0277-z
  - https://arxiv.org/abs/2007.00911
<!-- VERIFYHASH_PRIOR_ART_END -->
