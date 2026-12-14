# Explicit 6-General Sets in PG(8, 7), PG(9, 7), PG(10, 7), and PG(10, 8): New Distance-7 Linear Codes and Strength-6 Orthogonal Arrays

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25174657.svg)](https://doi.org/10.5281/zenodo.25174657)

## Overview

A **$6$-general set** (or $m_5$-set) in the finite projective space $\mathrm{PG}(N, q)$ is a set $S$ of $n$ points spanning $\mathrm{PG}(N, q)$ such that **no six points of $S$ lie in a $4$-dimensional subspace** (equivalently, every $6$ points are linearly independent over $\mathbb{F}_q$). By standard coding-theoretic duality, an $n$-point $6$-general set in $\mathrm{PG}(N, q)$ ($r = N + 1$) is equivalent to:

1. The columns of an $r \times n$ parity-check matrix $H$ over $\mathbb{F}_q$ of a projective **$[n, n - r, \ge 7]_q$ linear code** $C = \ker(H)$, and
2. A linear **strength-$6$ orthogonal array** $\mathrm{OA}(q^r, n, q, 6)$ of index $q^{r - 6}$ formed by the codewords of the dual code $C^\perp = \mathrm{rowspan}(H)$.

This release provides four explicit, independently verified $6$-general sets in $\mathrm{PG}(8, 7)$, $\mathrm{PG}(9, 7)$, $\mathrm{PG}(10, 7)$, and $\mathrm{PG}(10, 8)$, strictly improving **13 live entries** in Markus Grassl's *Bounds on the Minimum Distance of Linear Codes* (`codetables.de`, snapshot `2026-12-14`):

- **$\mathrm{PG}(8, 7)$ ($n = 28$):** An explicit $28$-point $6$-general set partitioned into $7$ disjoint order-$4$ Frobenius orbits in $\mathbb{F}_{7^4}^2 \times \mathbb{F}_7$, yielding **`[28, 19, 7]_7`** and **`OA(7^9, 28, 7, 6)`**, establishing **$m_5(8, 7) \ge 28$** and improving the live `codetables.de` lower bound of `27` (last modified `2006-09-05`) by **`+1`**.
- **$\mathrm{PG}(9, 7)$ ($n = 42$):** An explicit $42$-point $6$-general set decomposing as $28$ points in the hyperplane $\{x_9 = 0\}$ (our $\mathrm{PG}(8, 7)$ set) plus $14$ affine points in $\{x_9 = 1\}$, yielding **`[42, 32, 7]_7`** and **`OA(7^10, 42, 7, 6)`**, establishing **$m_5(9, 7) \ge 42$** and improving the live `codetables.de` lower bound of `41` (last modified `2007-01-04`) by **`+1`**.
- **$\mathrm{PG}(10, 7)$ ($n = 60$):** An explicit $60$-point $6$-general set decomposing as $38$ points in the hyperplane $\{x_{10} = 0\}$ (two order-$19$ cyclic orbits in $\mathbb{F}_{7^3}^3 \times \mathbb{F}_7$) plus $22$ affine points in $\{x_{10} = 1\}$ ($e_{10}$ and $7$ order-$3$ Frobenius orbits), yielding **`[60, 49, 7]_7`** (plus $4$ shortened distance-$7$ codes down to `[56, 45, 7]_7`) and **`OA(7^11, 60, 7, 6)`**, establishing **$m_5(10, 7) \ge 60$** and improving the live `codetables.de` lower bound of `55` (last modified `2013-11-21`) by **`+5`**.
- **$\mathrm{PG}(10, 8)$ ($n = 81$):** An explicit $81$-point $6$-general set decomposing as $74$ points in the hyperplane $\{x_{10} = 0\}$ (an order-$73$ cyclic orbit in $\mathbb{F}_{8^3}^3 \times \mathbb{F}_8$ plus $e_9$) plus $7$ affine points in $\{x_{10} = 1\}$ ($e_{10}$ and $2$ order-$3$ Frobenius orbits), yielding **`[81, 70, 7]_8`** (plus $5$ shortened distance-$7$ codes down to `[76, 65, 7]_8`) and **`OA(8^11, 81, 8, 6)`**, establishing **$m_5(10, 8) \ge 81$** and improving the live `codetables.de` lower bound of `75` (last modified `2003-04-18`) by **`+6`**.

No claim of global optimality of the maximum $6$-general set size $m_5(N, q)$ or of the minimum distances at these parameters is made; upper bounds on both $m_5(N, q)$ and $d([n, k]_q)$ remain open across all four spaces.

## Verified Metrics and Live Prior-Art Comparison

All values below are generated programmatically from [`codes/index.json`](codes/index.json) and checked against live `codetables.de` bounds (accessed `2026-12-14`):

| Space | Linear Code | Strength-6 OA | This Release ($n$) | Live `codetables.de` LB ($d=7$) | Live `codetables.de` $d$ at $[n, n-r]_q$ | Rao Sphere-Packing UB ($n$) | $\Delta$ vs `codetables.de` | $\binom{n}{6}$ Sextuples Certified | $\le 3$-Span Points Verified |
|---|---|---|---:|---:|:---:|---:|---:|---:|---:|
| `PG(8, 7)` | `[28, 19, 7]_7` | `OA(7^9, 28, 7, 6)` | **28** | 27 | `6-8` | 104 | **+1** | 376,740 | 120,232 |
| `PG(9, 7)` | `[42, 32, 7]_7` | `OA(7^10, 42, 7, 6)` | **42** | 41 | `6-8` | 199 | **+1** | 5,245,786 | 418,488 |
| `PG(10, 7)` | `[60, 49, 7]_7` | `OA(7^11, 60, 7, 6)` | **60** | 55 | `6-9` | 380 | **+5** | 50,063,860 | 1,242,600 |
| `PG(10, 8)` | `[81, 70, 7]_8` | `OA(8^11, 81, 8, 6)` | **81** | 75 | `6-9` | 532 | **+6** | 324,540,216 | 4,203,441 |

*(Note: The column "Rao Sphere-Packing UB" gives the classical Rao / Hamming sphere-packing bound $1 + n(q - 1) + \binom{n}{2}(q - 1)^2 + \binom{n}{3}(q - 1)^3 \le q^r$ for strength-$6$ orthogonal arrays / $d = 7$ linear codes of redundancy $r$; see Hedayat, Sloane, and Stufken 1999, Theorem 2.1.)*

### Improved Full and Shortened Codes on `codetables.de` (13 Entries)

Deleting trailing columns of $H$ preserves redundancy $r$ and minimum distance $d \ge 7$. Because each explicit weight-$7$ codeword recorded in `codes/*.json` is supported strictly inside the shortest improved prefix (`max_support_index` $= 21 < 28$, $21 < 42$, $15 < 56$, and $29 < 76$), exact minimum distance $d = 7$ holds tightly for all 13 improved entries:

| Linear Codes | Derivation | Live `codetables.de` Bounds ($d$) | Verified $d$ (New Interval) |
|---|---|:---:|---|
| `[28, 19, 7]_7` (1 code) | Full `PG(8, 7)` parity-check matrix | `6–8` | **7** (`7–8`) |
| `[42, 32, 7]_7` (1 code) | Full `PG(9, 7)` parity-check matrix | `6–8` | **7** (`7–8`) |
| `[56, 45, 7]_7` .. `[60, 49, 7]_7` (5 codes) | Full `[60, 49, 7]_7` & trailing-column shortenings | `6–9` | **7** (`7–9`) |
| `[76, 65, 7]_8` .. `[81, 70, 7]_8` (6 codes) | Full `[81, 70, 7]_8` & trailing-column shortenings | `6–9` | **7** (`7–9`) |

## Field Conventions

- **$\mathbb{F}_7$:** Prime field $\mathbb{Z}/7\mathbb{Z}$ with elements $\{0, 1, 2, 3, 4, 5, 6\}$.
- **$\mathbb{F}_8$:** Constructed as $\mathbb{F}_2[a]/(a^3 + a + 1)$ (Conway polynomial, matching `codetables.de`). Integers $v \in \{0, \dots, 7\}$ encode $v = v_0 + 2v_1 + 4v_2 \leftrightarrow v_0 + v_1 a + v_2 a^2$ with $v_0, v_1, v_2 \in \mathbb{F}_2$.

## Independent Verification

### 1. Zero-Dependency Python Verifier

Run the standalone Python verifier (requires only the Python 3 standard library):

```bash
python3 verify_6general_codes.py
sha256sum -c SHA256SUMS
```

The verifier independently checks:
1. All finite-field axioms exhaustively for $\mathbb{F}_7$ and $\mathbb{F}_8 = \mathbb{F}_2[a]/(a^3 + a + 1)$.
2. Canonical projective normalization (leading nonzero coordinate $= 1$) and distinctness of all $n$ columns of $H$.
3. Full spanning rank $\mathrm{rank}_{\mathbb{F}_q}(H) = r$ for each full matrix and its shortest improved prefix (`n = 28, 42, 56, 76`).
4. **Zero-symmetry exact $6$-generality certification** ($d(C) \ge 7$): exact non-vanishing and pairwise distinctness of all $n + \binom{n}{2}(q - 1) + \binom{n}{3}(q - 1)^2$ normalized projective points generated by nonempty $\le 3$-column linear combinations (`120,232`, `418,488`, `1,242,600`, and `4,203,441` points), which is mathematically equivalent to every one of the `376,740`, `5,245,786`, `50,063,860`, and `324,540,216` column sextuples having rank $6$ over $\mathbb{F}_q$.
5. Explicit weight-$7$ codewords in $\ker(H)$ supported strictly inside the shortest improved prefixes (`max_support_index` $= 21, 21, 15, 29$), proving exact minimum distance $d(C) = 7$ tightly across all 13 improved full and shortened codes.
6. Systematic generator matrix $G$ satisfying $\mathrm{rank}(G) = k$ and $G H^T = 0$.
7. Three fail-closed mutation controls: (A) dependent $6$-tuple injection (`SPAN_COLLISION_LE6`), (B) dependent $4$-tuple injection (`SPAN_COLLISION_LE4`), and (C) duplicate-point injection (`DUPLICATE`).

### 2. Independent Magma Script

```bash
magma verify_magma.m
```

Constructs each linear code directly over `GF(7)` and `ext<GF(2) | x^3 + x + 1>` from the explicit $r \times n$ parity-check matrices and asserts `Length(C)`, `Dimension(C)`, and `MinimumDistance(C) eq 7` for both the full codes and the boundary shortened codes (`[56, 45, 7]_7` and `[76, 65, 7]_8`).

## Repository Contents

- [`codes/index.json`](codes/index.json) — Master index of parameters, exact verified counts, and live `codetables.de` baselines.
- [`codes/pg8_7_n28.json`](codes/pg8_7_n28.json) — Explicit $9 \times 28$ parity-check matrix and $28$-point $6$-general set in $\mathrm{PG}(8, 7)$.
- [`codes/pg9_7_n42.json`](codes/pg9_7_n42.json) — Explicit $10 \times 42$ parity-check matrix and $42$-point $6$-general set in $\mathrm{PG}(9, 7)$.
- [`codes/pg10_7_n60.json`](codes/pg10_7_n60.json) — Explicit $11 \times 60$ parity-check matrix and $60$-point $6$-general set in $\mathrm{PG}(10, 7)$.
- [`codes/pg10_8_n81.json`](codes/pg10_8_n81.json) — Explicit $11 \times 81$ parity-check matrix and $81$-point $6$-general set in $\mathrm{PG}(10, 8)$.
- [`verify_6general_codes.py`](verify_6general_codes.py) — Standalone zero-dependency Python verifier.
- [`verify_magma.m`](verify_magma.m) — Standalone Magma verification script.
- [`SHA256SUMS`](SHA256SUMS) — Cryptographic checksums for all bundle files.

## References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, online database at `https://www.codetables.de` (accessed `2026-12-14`). Live baseline and improved entries verified:
   - `[27, 18, 7]_7` (last modified `2006-09-05`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=27&k=18`
   - `[28, 19]_7` (live `d = 6..8`, last modified `2001-12-17`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=28&k=19`
   - `[41, 31, 7]_7` (last modified `2007-01-04`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=41&k=31`
   - `[42, 32]_7` (live `d = 6..8`, last modified `2001-12-17`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=42&k=32`
   - `[55, 44, 7]_7` (last modified `2013-11-21`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=55&k=44`
   - `[56, 45]_7` .. `[60, 49]_7` (live `d = 6..9`, last modified `2006-10-11`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=60&k=49`
   - `[75, 64, 7]_8` (last modified `2003-04-18`): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=75&k=64`
   - `[76, 65]_8` .. `[81, 70]_8` (live `d = 6..9`, last modified `2001-12-17`): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=81&k=70`
2. A. S. Hedayat, N. J. A. Sloane, and J. Stufken, *Orthogonal Arrays: Theory and Applications*, Springer Series in Statistics, Springer-Verlag, New York, 1999.
3. J. Bierbrauer and Y. Edel, *Extending and lengthening BCH-codes*, Finite Fields and Their Applications 3 (1997), 314–333.

## License

Released under the MIT License; see [`LICENSE`](LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T03:12:18Z`
- **Strongest Prior Published Record Checked:** Grassl's codetables.de (fetched live 2026-12-14) is the strongest comparable prior art: best known d=7 codes at these redundancies are [27,18,7]_7 (Daskalov, dual of quasi-twisted [27,9,13], 2006-09-05), [41,31,7]_7 (Grassl, 2007-01-04), [55,44,7]_7 (extended Goppa, 2013-11-21) and [75,64,7]_8 (Construction X on cyclic length-73 codes + extension, 2003-04-18). The live lower bound is d=6 at [28,19]_7, [29,20]_7, [42,32]_7, [43,33]_7, [56,45]_7, [60,49]_7, [61,50]_7, [76,65]_8, [81,70]_8, [82,71]_8, with upper bounds 8, 8, 8, 8, 9, 9, 9, 9, 9, 9. No published paper, preprint or repository found that ties or beats n=28, 42, 60, 81 for distance 7 at redundancy 9, 10, 11 (q=7) and 11 (q=8).
- **Live External Sources Checked:**
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=27&k=18 (live: d=7..8, last modified 2006-09-05)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=28&k=19 (live: d=6..8, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=29&k=20 (live: d=6..8)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=41&k=31 (live: d=7..9, 2007-01-04)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=42&k=32 (live: d=6..8, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=43&k=33 (live: d=6..8)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=55&k=44 (live: d=7..9, 2013-11-21, extended Goppa)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=56&k=45 (live: d=6..9, 2006-10-11)
<!-- VERIFYHASH_PRIOR_ART_END -->
