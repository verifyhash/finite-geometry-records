# Explicit 5-General Sets in PG(7, 7), PG(7, 8), and PG(7, 9): New Distance-6 Linear Codes and Strength-5 Orthogonal Arrays

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25168102.svg)](https://doi.org/10.5281/zenodo.25168102)

## Overview

A **$5$-general set** (or $m_4$-set) in the finite projective space $\mathrm{PG}(N, q)$ is a set $S$ of $n$ points spanning $\mathrm{PG}(N, q)$ such that **no five points of $S$ lie in a $3$-dimensional subspace** (equivalently, every $5$ points are linearly independent over $\mathbb{F}_q$). By standard coding-theoretic duality, an $n$-point $5$-general set in $\mathrm{PG}(7, q)$ is equivalent to:

1. The columns of an $8 \times n$ parity-check matrix $H$ over $\mathbb{F}_q$ of a projective **$[n, n - 8, \ge 6]_q$ linear code** $C = \ker(H)$, and
2. A linear **strength-$5$ orthogonal array** $\mathrm{OA}(q^8, n, q, 5)$ of index $q^3$ formed by the codewords of the dual code $C^\perp = \mathrm{rowspan}(H)$.

This release provides three explicit, independently verified $5$-general sets in $\mathrm{PG}(7, 7)$, $\mathrm{PG}(7, 8)$, and $\mathrm{PG}(7, 9)$, strictly improving **21 live entries** in Markus Grassl's *Bounds on the Minimum Distance of Linear Codes* (`codetables.de`, snapshot `2026-12-13`), including **13 exact upper-bound closures** (closing the live `codetables.de` minimum-distance interval `5–6` to exact optimal $d = 6$):

- **$\mathrm{PG}(7, 7)$ ($n = 57$):** An explicit $57$-point $5$-general set decomposing as $43$ points in the hyperplane $\{x_7 = 0\}$ plus $14$ affine points in $\{x_7 = 1\}$, yielding **`[57, 49, 6]_7`** (plus 6 shortened distance-$6$ codes down to `[51, 43, 6]_7`) and **`OA(7^8, 57, 7, 5)`**, establishing **$m_4(7, 7) \ge 57$**, improving the live `codetables.de` lower bound of 50 (last modified `2006-04-25`) by **$+7$**, and closing **2 upper bounds** (`[56, 48, 6]_7`, `[57, 49, 6]_7`).
- **$\mathrm{PG}(7, 8)$ ($n = 72$):** An explicit $72$-point $5$-general set decomposing as $57$ points in $\{x_7 = 0\}$ plus $15$ affine points in $\{x_7 = 1\}$, yielding **`[72, 64, 6]_8`** (plus 7 shortened distance-$6$ codes down to `[65, 57, 6]_8`) and **`OA(8^8, 72, 8, 5)`**, establishing **$m_4(7, 8) \ge 72$**, improving the live `codetables.de` lower bound of 64 (last modified `2006-08-24`) by **$+8$**, and closing **5 upper bounds** (`[68, 60, 6]_8` .. `[72, 64, 6]_8`, open since `2001-12-17`).
- **$\mathrm{PG}(7, 9)$ ($n = 89$):** An explicit $89$-point $5$-general set decomposing as $73$ points in $\{x_7 = 0\}$ plus $16$ affine points in $\{x_7 = 1\}$, yielding **`[89, 81, 6]_9`** (plus 5 shortened distance-$6$ codes down to `[84, 76, 6]_9`) and **`OA(9^8, 89, 9, 5)`**, establishing **$m_4(7, 9) \ge 89$**, improving the live `codetables.de` lower bound of 83 (last modified `2006-05-03`) by **$+6$**, and closing **all 6 upper bounds** (`[84, 76, 6]_9` .. `[89, 81, 6]_9`, open since `2001-12-17`).

For all 13 entries with live `codetables.de` upper bound $6$, these explicit codes establish exact optimal minimum distance $d = 6$ for those $[n, k]_q$ parameters. No claim of global optimality of the maximum $5$-general set size $m_4(7, q)$ is made; upper bounds on $m_4(7, q)$ remain open for all three fields.

## Verified Metrics and Live Prior-Art Comparison

All values below are generated programmatically from [`codes/index.json`](codes/index.json) and checked against live `codetables.de` bounds (accessed `2026-12-13`):

| Space | Linear Code | Strength-5 OA | This Release ($n$) | Live `codetables.de` LB ($d=6$) | Live `codetables.de` $d$ at $[n, n-8]_q$ | Rao Sphere-Packing UB ($n$) | $\Delta$ vs `codetables.de` | $\binom{n}{5}$ Quintuples Certified | $\binom{n}{3}(q-1)^2$ Plane Combos Verified |
|---|---|---|---:|---:|:---:|---:|---:|---:|---:|
| `PG(7, 7)` | `[57, 49, 6]_7` | `OA(7^8, 57, 7, 5)` | **57** | 50 | `5-6` (UB closure) | 215 | **+7** (2 UB closures) | 4,187,106 | 1,053,360 |
| `PG(7, 8)` | `[72, 64, 6]_8` | `OA(8^8, 72, 8, 5)` | **72** | 64 | `5-6` (UB closure) | 293 | **+8** (5 UB closures) | 13,991,544 | 2,922,360 |
| `PG(7, 9)` | `[89, 81, 6]_9` | `OA(9^8, 89, 9, 5)` | **89** | 83 | `5-6` (UB closure) | 387 | **+6** (6 UB closures) | 41,507,642 | 7,268,096 |

*(Note: The column "Rao Sphere-Packing UB" gives the classical Rao bound $1 + n(q-1) + \binom{n}{2}(q-1)^2 + \binom{n-1}{2}(q-1)^3 \le q^8$ for strength-$5$ orthogonal arrays / $d = 6$ at redundancy $r = 8$; see Hedayat, Sloane, and Stufken 1999, Theorem 2.1.)*

### Improved Full and Shortened Codes on `codetables.de` (21 Entries, 13 Exact UB Closures)

Deleting trailing columns of $H$ preserves redundancy $r = 8$ and $d \ge 6$. Because each explicit weight-$6$ codeword recorded in `codes/*.json` is supported strictly inside the hyperplane prefix (`max_support_index` $= 20 < 43$, $30 < 57$, and $65 < 73$), exact minimum distance $d = 6$ holds tightly for all 21 improved entries:

| Linear Codes | Derivation | Live `codetables.de` Bounds ($d$) | Verified $d$ (New Interval) |
|---|---|:---:|---|
| `[51, 43, 6]_7` .. `[55, 47, 6]_7` (5 codes) | Shortening of `[57, 49, 6]_7` (trailing columns) | `5–7` | **6** (`6–7`) |
| `[56, 48, 6]_7` .. `[57, 49, 6]_7` (2 codes) | Full `[57, 49, 6]_7` & trailing-column shortenings | `5–6` | **6** (**UB closure — exact optimum**) |
| `[65, 57, 6]_8` .. `[67, 59, 6]_8` (3 codes) | Shortening of `[72, 64, 6]_8` (trailing columns) | `5–7` | **6** (`6–7`) |
| `[68, 60, 6]_8` .. `[72, 64, 6]_8` (5 codes) | Full `[72, 64, 6]_8` & trailing-column shortenings | `5–6` | **6** (**UB closure — exact optimum**) |
| `[84, 76, 6]_9` .. `[89, 81, 6]_9` (6 codes) | Full `[89, 81, 6]_9` & trailing-column shortenings | `5–6` | **6** (**UB closure — exact optimum**) |

## Field Conventions

- **$\mathbb{F}_7$:** Prime field $\mathbb{Z}/7\mathbb{Z}$ with elements $\{0, 1, 2, 3, 4, 5, 6\}$.
- **$\mathbb{F}_8$:** Constructed as $\mathbb{F}_2[a]/(a^3 + a + 1)$ (Conway polynomial). Integers $v \in \{0, \dots, 7\}$ encode $v = v_0 + 2v_1 + 4v_2 \leftrightarrow v_0 + v_1 a + v_2 a^2$ with $v_0, v_1, v_2 \in \mathbb{F}_2$.
- **$\mathbb{F}_9$:** Constructed as $\mathbb{F}_3[w]/(w^2 + 2w + 2)$ (Conway polynomial, so $w^2 = w + 1$, matching `codetables.de`). Integers $v \in \{0, \dots, 8\}$ encode $v = v_0 + 3v_1 \leftrightarrow v_0 + v_1 w$ with $v_0, v_1 \in \mathbb{F}_3$.

## Independent Verification

### 1. Zero-Dependency Python Verifier

Run the standalone Python verifier (requires only the Python 3 standard library; completes in `< 3s`):

```bash
python3 verify_5general_pg7_codes.py
```

The verifier independently checks:
1. All finite-field axioms exhaustively for $\mathbb{F}_7$, $\mathbb{F}_8 = \mathbb{F}_2[a]/(a^3 + a + 1)$, and $\mathbb{F}_9 = \mathbb{F}_3[w]/(w^2 + 2w + 2)$.
2. Canonical projective normalization (leading nonzero coordinate $= 1$) and distinctness of all $n$ columns of $H$.
3. Full spanning rank $\mathrm{rank}_{\mathbb{F}_q}(H) = 8$ for each full matrix and its shortest improved prefix (`n = 51, 65, 84`).
4. **Zero-symmetry exact $5$-generality certification** ($d(C) \ge 6$):
   - Disjointness of all $\binom{n}{2}(q - 1)$ normalized secant-line points (`9,576`, `17,892`, and `31,328`) from $S$ and from one another (certifying $d(C) \ge 5$).
   - Exact disjointness of all $\binom{n}{3}(q - 1)^2$ non-degenerate $3$-point plane combinations (`1,053,360`, `2,922,360`, and `7,268,096`) from all nonzero scalar multiples of $S \cup \mathrm{SEC}(S)$, which is mathematically equivalent to every one of the `4,187,106`, `13,991,544`, and `41,507,642` column quintuples having rank $5$ over $\mathbb{F}_q$.
5. Explicit weight-$6$ codewords in $\ker(H)$ supported strictly inside the hyperplane prefixes (`max_support_index` $= 20, 30, 65$), proving exact minimum distance $d(C) = 6$ tightly for all 21 improved full and shortened codes.
6. Systematic generator matrix $G$ satisfying $\mathrm{rank}(G) = k$ and $G H^T = 0$.
7. Three fail-closed mutation controls: (A) dependent $5$-tuple injection caught specifically by `PLANE_COLLISION`, (B) coplanar $4$-tuple injection caught by `SECANT_COLLISION`, and (C) duplicate-point injection caught by `DUPLICATE`.

### 2. Independent Magma Script

```bash
magma verify_magma.m
```

Constructs each linear code directly over `GF(7)`, `ext<GF(2) | x^3 + x + 1>`, and `ext<GF(3) | x^2 + 2*x + 2>` from the explicit $8 \times n$ parity-check matrices and asserts `Length(C)`, `Dimension(C)`, and `MinimumDistance(C) eq 6` for both the full codes and the boundary shortened codes (`[51, 43, 6]_7`, `[65, 57, 6]_8`, and `[84, 76, 6]_9`, which by monotonicity of shortening certifies $d = 6$ for all intermediate lengths).

## Repository Contents

- [`codes/index.json`](codes/index.json) — Master index of parameters, exact verified counts, and live `codetables.de` baselines.
- [`codes/pg7_7_n57.json`](codes/pg7_7_n57.json) — Explicit $8 \times 57$ parity-check matrix and $57$-point $5$-general set in $\mathrm{PG}(7, 7)$.
- [`codes/pg7_8_n72.json`](codes/pg7_8_n72.json) — Explicit $8 \times 72$ parity-check matrix and $72$-point $5$-general set in $\mathrm{PG}(7, 8)$.
- [`codes/pg7_9_n89.json`](codes/pg7_9_n89.json) — Explicit $8 \times 89$ parity-check matrix and $89$-point $5$-general set in $\mathrm{PG}(7, 9)$.
- [`verify_5general_pg7_codes.py`](verify_5general_pg7_codes.py) — Standalone zero-dependency Python verifier.
- [`verify_magma.m`](verify_magma.m) — Standalone Magma verification script.
- [`SHA256SUMS`](SHA256SUMS) — Cryptographic checksums for all bundle files.

## References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, online database at `https://www.codetables.de` (accessed `2026-12-13`). Live baseline and improved entries verified:
   - `[50, 42, 6]_7` (last modified `2006-04-25`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=50&k=42`
   - `[51, 43]_7` .. `[55, 47]_7` (live `d = 5..7`) and `[56, 48]_7` .. `[57, 49]_7` (live `d = 5..6`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=57&k=49`
   - `[64, 56, 6]_8` (last modified `2006-08-24`): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=64&k=56`
   - `[65, 57]_8` .. `[67, 59]_8` (live `d = 5..7`) and `[68, 60]_8` .. `[72, 64]_8` (live `d = 5..6`): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=72&k=64`
   - `[83, 75, 6]_9` (last modified `2006-05-03`): `https://www.codetables.de/BKLC/BKLC.php?q=9&n=83&k=75`
   - `[84, 76]_9` .. `[89, 81]_9` (live `d = 5..6`): `https://www.codetables.de/BKLC/BKLC.php?q=9&n=89&k=81`
2. A. S. Hedayat, N. J. A. Sloane, and J. Stufken, *Orthogonal Arrays: Theory and Applications*, Springer Series in Statistics, Springer-Verlag, New York, 1999.
3. J. Bierbrauer and Y. Edel, *Extending and lengthening BCH-codes*, Finite Fields and Their Applications 3 (1997), 314–333.

## License

Released under the MIT License; see [`LICENSE`](LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T22:28:41Z`
- **Strongest Prior Published Record Checked:** Grassl's codetables.de (fetched live 2026-12-13): the longest redundancy-8 distance-6 codes listed are [50,42,6]_7 (2006-04-25), [64,56,6]_8 (2006-08-24) and [83,75,6]_9 (2006-05-03). The claimed top entries [57,49]_7, [72,64]_8, [89,81]_9 are all listed as d = 5-6, and the lower endpoints [51,43]_7 and [65,57]_8 as d = 5-7. No paper, preprint or database entry found in the searches ties or beats n = 57 / 72 / 89 for [n, n-8, 6]_q.
- **Live External Sources Checked:**
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=57&k=49 (live: d 5-6, last modified 2007-02-05)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=51&k=43 (live: d 5-7, 2005-04-08)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=50&k=42 (live: d 6-7, 2006-04-25, Grassl inverse shortening, ref MPa)
  - https://www.codetables.de/BKLC/BKLC.php?q=8&n=72&k=64 (live: d 5-6, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=8&n=65&k=57 (live: d 5-7, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=8&n=64&k=56 (live: d 6-7, 2006-08-24)
  - https://www.codetables.de/BKLC/BKLC.php?q=9&n=89&k=81 (live: d 5-6, 2001-12-17, ref Ed2)
  - https://www.codetables.de/BKLC/BKLC.php?q=9&n=84&k=76 (live: d 5-6, 2001-12-17)
<!-- VERIFYHASH_PRIOR_ART_END -->
