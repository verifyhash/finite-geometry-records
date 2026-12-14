# Explicit 6-General Sets in PG(11, 4), PG(9, 4), and PG(12, 3): Five Improved Distance-7 Classical Linear Codes and Linear Strength-6 Orthogonal Arrays

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25183897.svg)](https://doi.org/10.5281/zenodo.25183897)

## Overview

A **$6$-general set** (or $m_5$-set) in the finite projective space $\mathrm{PG}(r - 1, q)$ is a set $S$ of $n$ points spanning $\mathrm{PG}(r - 1, q)$ such that **every $6$ points of $S$ are linearly independent over $\mathbb{F}_q$** (equivalently, no $6$ points lie in a $4$-dimensional projective subspace). By classical coding-theoretic duality [3, 4], an $n$-point $6$-general set in $\mathrm{PG}(r - 1, q)$ is equivalent to:

1. The columns of a full-rank $r \times n$ parity-check matrix $H$ over $\mathbb{F}_q$ of a projective **$[n, n - r, \ge 7]_q$ linear code** $C = \ker(H)$, and
2. A linear **strength-$6$ orthogonal array** $\mathrm{OA}(q^r, n, \mathbb{F}_q, 6)$ formed by the codewords of the dual code $C^\perp = \mathrm{rowspan}(H)$.

This release provides **three explicit, independently verified $6$-general sets** over $\mathbb{F}_4$ and $\mathbb{F}_3$, yielding **five improved distance-$7$ classical linear codes** whose lower bounds on Markus Grassl's *CodeTables.de* [1] had remained unchanged since `2001-12-17`, and improving both *CodeTables.de* [1] and *MinT* [2] (verified live `2026-12-14`):

- **`PG(11, 4)` (`codes/H_gf4_n49_k37_d7.txt`, dual `codes/G_gf4_n49_k37_d7.txt`)**: explicit **49-point $6$-general set** establishing **$m_5(\mathrm{PG}(11, 4)) \ge 49$**, an explicit linear **$\mathrm{OA}(4^{12}, 49, \mathbb{F}_4, 6)$**, and raising the maximum known length at redundancy $r = 12, d = 7$ over $\mathbb{F}_4$ from **46** to **49** (**`+3`** over *CodeTables.de* [1], **`+14`** over *MinT* [2]). Shortening trailing affine columns yields three improved quaternary linear codes: **`[47, 35, 7]_4`**, **`[48, 36, 7]_4`**, and **`[49, 37, 7]_4`**.
- **`PG(9, 4)` (`codes/H_gf4_n27_k17_d7.txt`, dual `codes/G_gf4_n27_k17_d7.txt`)**: explicit **27-point $6$-general set** establishing **$m_5(\mathrm{PG}(9, 4)) \ge 27$**, an explicit linear **$\mathrm{OA}(4^{10}, 27, \mathbb{F}_4, 6)$**, and the improved quaternary code **`[27, 17, 7]_4`** (raising max length from **26** to **27**, **`+1`** over both *CodeTables.de* [1] and *MinT* [2]).
- **`PG(12, 3)` (`codes/H_gf3_n43_k30_d7.txt`, dual `codes/G_gf3_n43_k30_d7.txt`)**: explicit **43-point $6$-general set** establishing **$m_5(\mathrm{PG}(12, 3)) \ge 43$**, an explicit linear **$\mathrm{OA}(3^{13}, 43, \mathbb{F}_3, 6)$**, and the improved ternary code **`[43, 30, 7]_3`** (raising max length from **42** to **43**, **`+1`** over both *CodeTables.de* [1] and *MinT* [2]).

> **Scope Note:** All matrix dimensions, ranks, orthogonality identities, exhaustive projective-span cardinalities $|\mathcal{S}_{\le 3}(H)|$, and explicit weight-$7$ codeword witnesses are derived programmatically from [`codes/index.json`](codes/index.json) and independently certified by [`verify_codes.py`](verify_codes.py). No claim of global optimality for $m_5(\mathrm{PG}(r - 1, q))$ or for the minimum distances of these five linear codes is made; the upper bounds listed on *CodeTables.de* and the Rao sphere-packing bounds remain open.

---

## Verified Metrics and Live Prior-Art Comparison

All values below are generated programmatically from [`codes/index.json`](codes/index.json) and checked live on `2026-12-14` against *CodeTables.de* [1] and *MinT* [2]:

| Space | Linear Code | Strength-6 OA | This Release ($n$) | CodeTables.de Prev Max $n$ [1] | MinT Prev Max $n$ [2] | Rao Sphere-Packing UB ($n$) | Improvement | $|\mathcal{S}_{\le 3}(H)|$ Distinct | $3$-Combos Checked |
|---|---|---|---:|---:|---:|---:|---|---:|---:|
| `PG(11, 4)` | **`[49, 37, 7]_4`** | **`OA(4^12, 49, F_4, 6)`** | **49** | 46 | 35 | 155 | **`+3`** (CT) / **`+14`** (MinT) | 169,393 | 165,816 |
| `PG(9, 4)` | **`[27, 17, 7]_4`** | **`OA(4^10, 27, F_4, 6)`** | **27** | 26 | 26 | 62 | **`+1`** (CT) / **`+1`** (MinT) | 27,405 | 26,325 |
| `PG(12, 3)` | **`[43, 30, 7]_3`** | **`OA(3^13, 43, F_3, 6)`** | **43** | 42 | 42 | 106 | **`+1`** (CT) / **`+1`** (MinT) | 51,213 | 49,364 |

### Five Improved Distance-7 Linear Codes on Live `codetables.de`

Deleting trailing affine columns from $H$ preserves full rank $r$ and $d \ge 7$. Because the explicit weight-$7$ codeword witnesses in [`codes/index.json`](codes/index.json) have maximum support indices `18` (`< 47`), `9` (`< 27`), and `10` (`< 43`), exact minimum distance $d = 7$ holds simultaneously for all five codes below:

| Linear Code | Linear OA | Derivation | Live `codetables.de` Prior Interval [1] | Verified Result |
|---|---|---|---|---|
| **`[47, 35, 7]_4`** | `OA(4^12, 47, F_4, 6)` | `Shortened by 2` | `6-9` (open since `2001-12-17`) | **`d = 7` (new lower bound, `+1`)** |
| **`[48, 36, 7]_4`** | `OA(4^12, 48, F_4, 6)` | `Shortened by 1` | `6-8` (open since `2001-12-17`) | **`d = 7` (new lower bound, `+1`)** |
| **`[49, 37, 7]_4`** | `OA(4^12, 49, F_4, 6)` | `Full code` | `6-8` (open since `2001-12-17`) | **`d = 7` (new lower bound, `+1`)** |
| **`[27, 17, 7]_4`** | `OA(4^10, 27, F_4, 6)` | `Full code` | `6-8` (open since `2001-12-17`) | **`d = 7` (new lower bound, `+1`)** |
| **`[43, 30, 7]_3`** | `OA(3^13, 43, F_3, 6)` | `Full code` | `6-8` (open since `2001-12-17`) | **`d = 7` (new lower bound, `+1`)** |

---

## Intrinsic Algebraic & Geometric Structure

### 1. Field Convention and Matrix Files

- Over $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$, integer entries encode `0 -> 0`, `1 -> 1`, `2 -> w`, `3 -> w + 1`.
- Over $\mathbb{F}_3 = \mathbb{Z}/3\mathbb{Z}$, integer entries encode `0, 1, 2`.
- Each parity-check matrix `codes/H_*.txt` has $r$ rows and $n$ columns; each dual generator matrix `codes/G_*.txt` has $k = n - r$ rows and $n$ columns satisfying $G H^T = 0$ over $\mathbb{F}_q$.

### 2. Hyperplane-Plus-Affine Point Decomposition

Every point set $S \subset \mathrm{PG}(r - 1, q)$ in this release decomposes cleanly with respect to the hyperplane $\Pi_0 = \{x_{r-1} = 0\}$ into a hyperplane $6$-general subset $H_0 = S \cap \Pi_0$ and an affine complement $A = S \setminus \Pi_0 \subset \{x_{r-1} = 1\}$:

- **`PG(11, 4)` (`n = 49`)**: $|H_0| = 42$ points in $\mathrm{PG}(10, 4)$ plus $|A| = 7$ affine points in $\mathrm{AG}(11, 4)$.
- **`PG(9, 4)` (`n = 27`)**: $|H_0| = 21$ points in $\mathrm{PG}(8, 4)$ plus $|A| = 6$ affine points in $\mathrm{AG}(9, 4)$.
- **`PG(12, 3)` (`n = 43`)**: $|H_0| = 34$ points in $\mathrm{PG}(11, 3)$ plus $|A| = 9$ affine points in $\mathrm{AG}(12, 3)$.

### 3. Exhaustive Projective-Span Injectivity Criterion ($d \ge 7$)

A full-rank $r \times n$ matrix $H$ over $\mathbb{F}_q$ defines a code $C = \ker(H)$ of minimum distance $d(C) \ge 7$ if and only if no $6$ columns of $H$ are linearly dependent. Equivalently, all projective points spanned by $1$, $2$, or $3$ distinct columns of $H$ must be nonzero and pairwise distinct, giving the exact cardinality:

$$|\mathcal{S}_{\le 3}(H)| = n + \binom{n}{2}(q - 1) + \binom{n}{3}(q - 1)^2.$$

All three matrices achieve exact equality $|\mathcal{S}_{\le 3}(H)| = n + \binom{n}{2}(q-1) + \binom{n}{3}(q-1)^2$, and each contains an explicit weight-$7$ codeword witness $c \in \ker(H)$ confirming $d(C) = 7$ exact.

---

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (completes in `< 1s`):

```bash
python3 verify_codes.py
sha256sum -c SHA256SUMS
```

Or verify independently in Magma:

```bash
magma verify_magma.m
```

---

## References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, online database at `https://www.codetables.de/` (checked live `2026-12-14`: `[47,35]_4`, `[48,36]_4`, `[49,37]_4`, `[27,17]_4`, and `[43,30]_3` all open since `2001-12-17`).
2. R. Schürer and W. Ch. Schmid, *MinT — New Features and New Results*, Monte Carlo and Quasi-Monte Carlo Methods 2008, Springer, pp. 171–189; online database at `http://mint.sbg.ac.at/` (checked live `2026-12-14`: `query.php?i=c&de=1&b=4&d=7&t=6` prior max length `35`, `query.php?i=c&de=1&b=4&d=7&t=4` prior max length `26`, and `query.php?i=c&de=1&b=3&d=7&t=7` prior max length `42`).
3. F. J. MacWilliams and N. J. A. Sloane, *The Theory of Error-Correcting Codes*, North-Holland, Amsterdam, 1977.
4. A. S. Hedayat, N. J. A. Sloane, and J. Stufken, *Orthogonal Arrays: Theory and Applications*, Springer, New York, 1999.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T08:51:57Z`
- **Strongest Prior Published Record Checked:** CodeTables.de (M. Grassl), checked live 2026-12-14: the best known lower bound is d=6 (upper bound 8 or 9) for [47,35]_4, [48,36]_4, [49,37]_4, [27,17]_4 and [43,30]_3. Each comes from a subcode of a shortened extended BCH code or a Bierbrauer–Edel code, and the pages were last modified 2001-12-17. The strongest prior distance-7 codes at the same redundancy are [46,34,7]_4 (GraQC quasi-cyclic, 2006-01-09) and [42,29,7]_3 (Edel–Bierbrauer EB3). That means the previous maximum lengths were 46 at r=12 over F4 and 42 at r=13 over F3. The page for [27,17]_4 implies 26 at r=10 over F4. These match the README.
- **Live External Sources Checked:**
  - https://www.codetables.de/BKLC/BKLC.php?q=4&n=49&k=37 (live: d bounds 6-8, last modified 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=4&n=48&k=36 (live: 6-8, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=4&n=47&k=35 (live: 6-9, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=4&n=27&k=17 (live: 6-8, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=3&n=43&k=30 (live: 6-8, 2001-12-17)
  - https://www.codetables.de/BKLC/BKLC.php?q=4&n=46&k=34 (prior record d=7, GraQC quasi-cyclic, 2006-01-09)
  - https://www.codetables.de/BKLC/BKLC.php?q=3&n=42&k=29 (prior record d=7, Edel-Bierbrauer EB3)
  - https://mathe2.uni-bayreuth.de/axel/new_linear_codes.html (Braun-Kohnert-Wassermann new linear codes list)
<!-- VERIFYHASH_PRIOR_ART_END -->
