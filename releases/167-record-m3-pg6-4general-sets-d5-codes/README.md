# Explicit Complete 4-General Sets in PG(6, 7), PG(6, 8), and PG(6, 9): New Distance-5 Linear Codes and Strength-4 Orthogonal Arrays

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25154894.svg)](https://doi.org/10.5281/zenodo.25154894)

## Overview

A **$4$-general set** (or $m_3$-cap) in the finite projective space $\mathrm{PG}(N, q)$ is a set $S$ of $n$ points spanning $\mathrm{PG}(N, q)$ such that **no four points of $S$ are coplanar**. By standard coding-theoretic duality, an $n$-point $4$-general set in $\mathrm{PG}(6, q)$ is equivalent to:

1. The columns of a $7 \times n$ parity-check matrix $H$ over $\mathbb{F}_q$ of a projective **$[n, n - 7, \ge 5]_q$ linear code** $C = \ker(H)$, and
2. A linear **strength-$4$ orthogonal array** $\mathrm{OA}(q^7, n, q, 4)$ of index $q^3$ formed by the codewords of the dual code $C^\perp = \mathrm{rowspan}(H)$.

This release provides three explicit, independently verified complete $4$-general sets in $\mathrm{PG}(6, 7)$, $\mathrm{PG}(6, 8)$, and $\mathrm{PG}(6, 9)$, improving **22 live entries** in Markus Grassl's *Bounds on the Minimum Distance of Linear Codes* (`codetables.de`, snapshot 2026-12-13):

- **$\mathrm{PG}(6, 7)$ ($n = 76$):** An explicit $76$-point complete $4$-general set yielding a **`[76, 69, 5]_7`** linear code (plus 5 shortened distance-$5$ codes down to `[71, 64, 5]_7`) and **`OA(7^7, 76, 7, 4)`**, establishing **$m_3(6, 7) \ge 76$** and improving the live `codetables.de` lower bound of $70$ (`Ed`, last modified 2008-01-21) by **$+6$**.
- **$\mathrm{PG}(6, 8)$ ($n = 88$):** An explicit $88$-point complete $4$-general set yielding a **`[88, 81, 5]_8`** linear code (plus 6 shortened distance-$5$ codes down to `[82, 75, 5]_8`) and **`OA(8^7, 88, 8, 4)`**, establishing **$m_3(6, 8) \ge 88$** and improving the live `codetables.de` lower bound of $81$ (`Gra`, last modified 2007-05-02) by **$+7$**.
- **$\mathrm{PG}(6, 9)$ ($n = 105$):** An explicit $105$-point complete $4$-general set yielding a **`[105, 98, 5]_9`** linear code (plus 8 shortened distance-$5$ codes down to `[97, 90, 5]_9`) and **`OA(9^7, 105, 9, 4)`**, establishing **$m_3(6, 9) \ge 105$** and improving the live `codetables.de` lower bound of $96$ (`Ed2`, last modified 2003-10-27) by **$+9$**.

No claim of global optimality is made; upper bounds on $m_3(6, q)$ remain open for all three fields.

## Verified Metrics and Live Prior-Art Comparison

All values below are generated programmatically from [`codes/index.json`](codes/index.json) and checked against live `codetables.de` bounds (accessed 2026-12-13):

| Space | Linear Code | Strength-4 OA | This Release ($n$) | Live `codetables.de` LB ($d=5$) | Live `codetables.de` $d$ at $[n, n-7]_q$ | Rao Sphere-Packing UB ($n$) | $\Delta$ vs `codetables.de` | $\binom{n}{4}$ Certified | Completeness in $\mathrm{PG}(6, q)$ |
|---|---|---|---:|---:|:---:|---:|---:|---:|---|
| `PG(6, 7)` | `[76, 69, 5]_7` | `OA(7^7, 76, 7, 4)` | **76** | 70 | 4-6 | 214 | **+6** | 1,282,975 | Complete (0/137,257 uncovered) |
| `PG(6, 8)` | `[88, 81, 5]_8` | `OA(8^7, 88, 8, 4)` | **88** | 81 | 4-6 | 292 | **+7** | 2,331,890 | Complete (0/299,593 uncovered) |
| `PG(6, 9)` | `[105, 98, 5]_9` | `OA(9^7, 105, 9, 4)` | **105** | 96 | 4-6 | 386 | **+9** | 4,780,230 | Complete (0/597,871 uncovered) |

*(Note: On `codetables.de`, the linear-code tables terminate at $n = 100$ for $\mathbb{F}_7$ and $n = 130$ for $\mathbb{F}_8, \mathbb{F}_9$, where the listed upper bound on $d$ is still $\ge 5$; the column "Rao Sphere-Packing UB" gives the classical bound $1 + n(q-1) + \binom{n}{2}(q-1)^2 \le q^7$ for $d = 5$ at redundancy $r = 7$.)*

### Induced Shortened Code Improvements on `codetables.de`

For each space, deleting trailing coordinates from $C$ preserves redundancy $r = 7$ and $d \ge 5$. Moreover, each explicit weight-$5$ codeword recorded in `codes/*.json` is supported strictly within the shortest improved prefix, proving exact minimum distance $d = 5$ tightly across all 22 improved entries:

| Shortened Codes | Derivation | Live `codetables.de` Bounds ($d$) | Verified $d$ (New Interval) |
|---|---|:---:|---|
| `[71, 64, 5]_7` .. `[75, 68, 5]_7` (5 codes) | Shortening of `[76, 69, 5]_7` (trailing columns) | `4–6` | **5** (`5–6`) |
| `[82, 75, 5]_8` .. `[87, 80, 5]_8` (6 codes) | Shortening of `[88, 81, 5]_8` (trailing columns) | `4–6` | **5** (`5–6`) |
| `[97, 90, 5]_9` .. `[104, 97, 5]_9` (8 codes) | Shortening of `[105, 98, 5]_9` (trailing columns) | `4–6` | **5** (`5–6`) |

## Field Conventions

- **$\mathbb{F}_7$:** Prime field $\mathbb{Z}/7\mathbb{Z}$ with elements $\{0, 1, 2, 3, 4, 5, 6\}$.
- **$\mathbb{F}_8$:** Constructed as $\mathbb{F}_2[a]/(a^3 + a + 1)$ (Conway polynomial). Integers $v \in \{0, \dots, 7\}$ encode $v = v_0 + 2v_1 + 4v_2 \leftrightarrow v_0 + v_1 a + v_2 a^2$ with $v_0, v_1, v_2 \in \mathbb{F}_2$.
- **$\mathbb{F}_9$:** Constructed as $\mathbb{F}_3[w]/(w^2 + 2w + 2)$ (Conway polynomial, so $w^2 = w + 1$, matching `codetables.de`). Integers $v \in \{0, \dots, 8\}$ encode $v = v_0 + 3v_1 \leftrightarrow v_0 + v_1 w$ with $v_0, v_1 \in \mathbb{F}_3$.

## Independent Verification

### 1. Zero-Dependency Python Verifier

Run the standalone Python verifier (requires only the Python 3 standard library):

```bash
python3 verify_4general_codes.py
```

The verifier independently checks:
1. All finite-field axioms exhaustively for $\mathbb{F}_7$, $\mathbb{F}_8 = \mathbb{F}_2[a]/(a^3 + a + 1)$, and $\mathbb{F}_9 = \mathbb{F}_3[w]/(w^2 + 2w + 2)$.
2. Canonical projective normalization (leading nonzero coordinate $= 1$) and distinctness of all $n$ columns of $H$.
3. Full spanning rank $\mathrm{rank}_{\mathbb{F}_q}(H) = 7$.
4. **Exact $4$-generality certification** across all $\binom{n}{2}(q - 1)$ secant-line points ($17,100$, $26,796$, and $43,680$ disjoint secants, mathematically equivalent to all $1,282,975$, $2,331,890$, and $4,780,230$ quadruples having rank $4$; pass `--exhaustive-quads` to additionally run direct $4 \times 7$ Gaussian elimination over every quadruple).
5. Explicit weight-$5$ codewords in $\ker(H)$ supported inside the shortest improved prefixes, proving $d(C) = 5$ tightly for all 22 full and shortened codes.
6. Systematic generator matrix $G$ satisfying $\mathrm{rank}(G) = k$ and $G H^T = 0$.
7. **Exact completeness** across all $(q^7 - 1)/(q - 1)$ points of $\mathrm{PG}(6, q)$ ($137,257$, $299,593$, and $597,871$ points respectively; $0$ uncovered points in all three spaces).
8. Three fail-closed mutation controls (coplanar $4$-tuple injection, duplicate-point injection, and single-point deletion breaking completeness), verifying all three are rejected.

### 2. Independent Magma Script

```bash
magma verify_magma.m
```

Constructs each linear code directly over `GF(7)`, `ext<GF(2) | x^3 + x + 1>`, and `ext<GF(3) | x^2 + 2*x + 2>` from the explicit $7 \times n$ parity-check matrices and asserts `Length(C)`, `Dimension(C)`, and `MinimumDistance(C) eq 5` for both the full codes and the boundary shortened codes (`[71, 64, 5]_7`, `[82, 75, 5]_8`, and `[97, 90, 5]_9`, which by monotonicity of shortening certifies $d = 5$ for all intermediate lengths).

## Repository Contents

- [`codes/index.json`](codes/index.json) — Master index of parameters, exact verified counts, and live `codetables.de` baselines.
- [`codes/pg6_7_n76.json`](codes/pg6_7_n76.json) — Explicit $7 \times 76$ parity-check matrix and $76$-point complete $4$-general set in $\mathrm{PG}(6, 7)$.
- [`codes/pg6_8_n88.json`](codes/pg6_8_n88.json) — Explicit $7 \times 88$ parity-check matrix and $88$-point complete $4$-general set in $\mathrm{PG}(6, 8)$.
- [`codes/pg6_9_n105.json`](codes/pg6_9_n105.json) — Explicit $7 \times 105$ parity-check matrix and $105$-point complete $4$-general set in $\mathrm{PG}(6, 9)$.
- [`verify_4general_codes.py`](verify_4general_codes.py) — Standalone zero-dependency Python verifier.
- [`verify_magma.m`](verify_magma.m) — Standalone Magma verification script.
- [`SHA256SUMS`](SHA256SUMS) — Cryptographic checksums for all bundle files.

## References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, online database at `https://www.codetables.de` (accessed 2026-12-13). Live baseline entries verified:
   - `[70, 63, 5]_7` (`Ed`, last modified 2008-01-21): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=70&k=63`
   - `[76, 69]_7` (live `d = 4..6`): `https://www.codetables.de/BKLC/BKLC.php?q=7&n=76&k=69`
   - `[81, 74, 5]_8` (`Gra`, last modified 2007-05-02): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=81&k=74`
   - `[88, 81]_8` (live `d = 4..6`): `https://www.codetables.de/BKLC/BKLC.php?q=8&n=88&k=81`
   - `[96, 89, 5]_9` (`Ed2`, last modified 2003-10-27): `https://www.codetables.de/BKLC/BKLC.php?q=9&n=96&k=89`
   - `[105, 98]_9` (live `d = 4..6`): `https://www.codetables.de/BKLC/BKLC.php?q=9&n=105&k=98`
2. Y. Edel, *Extending and lengthening BCH-codes*, preprint 971007 (`Ed2` citation in `codetables.de`); see also J. Bierbrauer and Y. Edel, *Extending and lengthening BCH-codes*, Finite Fields and Their Applications 3 (1997), 314–333.
3. F. Pavese, *On 4-general sets in finite projective spaces*, Journal of Algebraic Combinatorics 61 (2025), arXiv:2305.13838.
4. L. Lu, R. Yang, Q. Fu, and H. Song, *The climb problem for 4-general sets in $\mathrm{PG}(n, 4)$*, arXiv:2610.03272 (2026).

## License

Released under the MIT License; see [`LICENSE`](LICENSE).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T12:57:52Z`
- **Strongest Prior Published Record Checked:** The best prior results are the live codetables.de lower bounds for d=5 at redundancy 7. For F_7 the best was [70,63,5]_7 (Edel, 'Ed', modified 2008-01-21). For F_8 it was [81,74,5]_8 (Grassl, 'Gra', 2007-05-02). For F_9 it was [96,89,5]_9 (Edel, 'Ed2', preprint 971007 / Bierbrauer-Edel FFA 1997, modified 2003-10-27). At the claimed lengths [71..76]_7, [82..88]_8 and [97..105]_9 the live entries show d=4..6. I fetched all nine boundary pages and confirmed each. In the 4-general-set literature (Pavese 2025; the PG(n,4) climb paper, 2026; (r,s)-sets in PG(13,q)) I found no explicit PG(6,q) construction for q=7,8,9 at or above 76/88/105.
- **Live External Sources Checked:**
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=70&k=63 (LB d=5, 'Ed', 2008-01-21); also q=7 n=71 k=64 and n=76 k=69 (d=4..6)
  - https://www.codetables.de/BKLC/BKLC.php?q=8&n=81&k=74 (LB d=5, 'Gra', 2007-05-02); also q=8 n=82 k=75 and n=88 k=81 (d=4..6)
  - https://www.codetables.de/BKLC/BKLC.php?q=9&n=96&k=89 (LB d=5, 'Ed2', 2003-10-27); also q=9 n=97 k=90 and n=105 k=98 (d=4..6)
  - https://arxiv.org/pdf/2305.13838 (F. Pavese, On 4-general sets in finite projective spaces, J. Algebraic Combin. 2025)
  - https://arxiv.org/pdf/2610.03272 (The climb problem for 4-general sets in PG(n,4), 2026)
  - https://mathi.uni-heidelberg.de/%7eyves/Papers/BCH.pdf (Bierbrauer-Edel, Extending and lengthening BCH-codes, FFA 3 (1997))
  - https://arxiv.org/pdf/2605.22289 ((r,s)-sets from Desarguesian ovoids: 4-general sets in PG(13,q), not comparable)
  - https://arxiv.org/pdf/2611.14433 (New linear codes over GF(7), GF(8), GF(9) from quasi-cyclic codes: high-d codes, not d=5/r=7)
<!-- VERIFYHASH_PRIOR_ART_END -->
