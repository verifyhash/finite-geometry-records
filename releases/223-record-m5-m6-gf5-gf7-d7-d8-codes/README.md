# New Best-Known Linear Codes $[34, 24, 7]_5$ and $[25, 15, 8]_7$ (Record $6$-General Set in $\mathrm{PG}(9, 5)$ and $7$-General Set in $\mathrm{PG}(9, 7)$)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25178905.svg)](https://doi.org/10.5281/zenodo.25178905)

Explicit, exhaustively machine-verified parity-check matrices $H$ and generator matrices $G$ for **two new best-known linear codes** improving both Markus Grassl's **CodeTables.de** (`BKLC`) [1] and Rudolf Schürer & Wolfgang Ch. Schmid's **MinT** database [2] (live-verified December 14, 2026):

1. **`[34, 24, 7]_5`** ($H \in \mathbb{F}_5^{10 \times 34}$, $G \in \mathbb{F}_5^{24 \times 34}$):
   - A **$34$-point $6$-general set** in $\mathrm{PG}(9, 5)$, establishing **$m_5(\mathrm{PG}(9, 5)) \ge 34$** and an explicit linear orthogonal array **$\mathrm{OA}(5^{10}, 34, \mathbb{F}_5, 6)$**.
   - Strictly improves **CodeTables.de** (`[34, 24]_5`: minimum distance **`d: 6 -> 7`**, upper bound `8`; max length at `r = 10, d = 7`: **`33 -> 34`**) and **MinT** (best known linear $\mathrm{OA}(5^{10}, s, \mathbb{F}_5, 6)$: **`33 -> 34`**, previous record `33` via Edel's Construction $Y_1$ [2, 3]; LP upper bound `s <= 96`).
2. **`[25, 15, 8]_7`** ($H \in \mathbb{F}_7^{10 \times 25}$, $G \in \mathbb{F}_7^{15 \times 25}$):
   - A **$25$-point $7$-general set** in $\mathrm{PG}(9, 7)$, establishing **$m_6(\mathrm{PG}(9, 7)) \ge 25$** and an explicit linear orthogonal array **$\mathrm{OA}(7^{10}, 25, \mathbb{F}_7, 7)$**.
   - Strictly improves **CodeTables.de** (`[25, 15]_7`: minimum distance **`d: 7 -> 8`**, upper bound `9`; max length at `r = 10, d = 8`: **`24 -> 25`**) and **MinT** (best known linear $\mathrm{OA}(7^{10}, s, \mathbb{F}_7, 7)$: **`22 -> 25`**, `+3` columns; LP upper bound `s <= 104`).

---

## Comparison Against Live Published Tables (December 14, 2026)

Both records were checked live on December 14, 2026 against **CodeTables.de** [1] and **MinT** [2], as well as prior VerifyHash finite-geometry releases (`#189` covering $d = 6$, and `#209` covering $d = 7$ over $\mathbb{F}_7$ and $\mathbb{F}_8$ only — zero parameter overlap).

| Code Parameter | Projective Geometry / OA | CodeTables.de (`[n, k]_q` LB–UB) [1] | CodeTables.de Max $n$ at $(r, d)$ [1] | MinT Max $n$ (UB) [2] | **This Release** | Improvement |
|---|---|---:|---:|---:|---:|---|
| **`[34, 24, 7]_5`** | `PG(9, 5)` $6$-general set / `OA(5^10, 34, F_5, 6)` | `d = 6–8` | `33` | `33` (`UB=96`) | **`d = 7` (`n = 34`)** | **`+1` in $d$** (`6 -> 7`), **`+1` in $n$** vs. both CodeTables.de & MinT |
| **`[25, 15, 8]_7`** | `PG(9, 7)` $7$-general set / `OA(7^10, 25, F_7, 7)` | `d = 7–9` | `24` | `22` (`UB=104`) | **`d = 8` (`n = 25`)** | **`+1` in $d$** (`7 -> 8`), **`+1` in $n$** vs. CodeTables.de & **`+3` in $n$** vs. MinT |

> **Scope Note:** All parameters, ranks, projective-span cardinalities, and exact minimum distances are verified programmatically from `codes/index.json` and the explicit matrix files by `verify_codes.py`. No claim of global optimality is made; the theoretical upper bounds remain `d <= 8` (`n <= 96`) for `(q=5, r=10, d=7)` and `d <= 9` (`n <= 104`) for `(q=7, r=10, d=8)`.

---

## Intrinsic Algebraic & Geometric Structure

Recall that a linear $[n, n - r, d]_q$ code with $r \times n$ parity-check matrix $H$ of full rank $r$ corresponds bijectively to a multiset of $n$ points in $\mathrm{PG}(r - 1, q)$ such that every $d - 1$ points are linearly independent over $\mathbb{F}_q$ (a **$(d - 1)$-general set**, whose maximum size is denoted $m_{d - 2}(\mathrm{PG}(r - 1, q))$), and dually to a linear orthogonal array $\mathrm{OA}(q^r, n, \mathbb{F}_q, d - 1)$ of strength $d - 1$ [2, 4].

### 1. Hyperplane Decomposition

In both parity-check matrices $H \in \mathbb{F}_q^{10 \times n}$, the final row $x_9 \in \{0, 1\}$ partitions the columns into a projective hyperplane section $H_0 = \{p : x_9 = 0\} \subset \mathrm{PG}(8, q)$ and an affine complement $A = \{p : x_9 = 1\} \subset \mathrm{AG}(9, q)$:

- **`codes/H_gf5_n34_k24_d7.txt` (`[34, 24, 7]_5`):** `24` columns lie in the hyperplane $x_9 = 0$ (forming a $24$-point $6$-general set in $\mathrm{PG}(8, 5)$) and `10` columns lie in the affine space $x_9 = 1$.
- **`codes/H_gf7_n25_k15_d8.txt` (`[25, 15, 8]_7`):** `17` columns lie in the hyperplane $x_9 = 0$ (forming a $17$-point $7$-general set in $\mathrm{PG}(8, 7)$) and `8` columns lie in the affine space $x_9 = 1$.

### 2. Exhaustive Exact Minimum-Distance Certificates

For any $r \times n$ matrix $H$ over $\mathbb{F}_q$, let $\mathcal{S}_{\le 3}(H) \subset \mathrm{PG}(r - 1, q)$ denote the set of projectively normalized nonzero linear combinations of $1$, $2$, or $3$ distinct columns of $H$.

- **Exactness for $d \ge 7$:** Every linear dependency of weight $w \in \{1, \dots, 6\}$ splits into two subsets of sizes $\le 3$, so $d(C) \ge 7$ holds **if and only if** every combination of $1, 2, 3$ columns is nonzero and all $\binom{n}{1} + (q - 1)\binom{n}{2} + (q - 1)^2\binom{n}{3}$ normalized combinations are pairwise distinct in $\mathrm{PG}(r - 1, q)$.
  - For **`[34, 24, 7]_5`**: $|\mathcal{S}_{\le 3}(H)| = \mathbf{98,022}$ distinct projective points (zero collisions), certifying $d \ge 7$. The explicit weight-$7$ codeword $(c_{0}=3, c_{1}=3, c_{2}=3, c_{12}=4, c_{15}=1, c_{18}=2, c_{23}=2)$ satisfies $H c^\top = 0 \pmod{5}$, certifying **$d = 7$** exactly.
- **Exactness for $d \ge 8$:** Once $d(C) \ge 7$ is established, a linear dependency of weight $7$ exists **if and only if** some normalized linear combination of $4$ distinct columns of $H$ lies in $\mathcal{S}_{\le 3}(H)$ (or equals $0$).
  - For **`[25, 15, 8]_7`**: $|\mathcal{S}_{\le 3}(H)| = \mathbf{84,625}$ distinct projective points (zero collisions, certifying $d \ge 7$), and all $\binom{25}{4} \cdot 6^3 = 2,732,400$ normalized $4$-column linear combinations are nonzero and disjoint from $\mathcal{S}_{\le 3}(H)$, certifying $d \ge 8$. The explicit weight-$8$ codeword $(c_{0}=1, c_{1}=2, c_{2}=2, c_{3}=3, c_{7}=3, c_{13}=3, c_{22}=6, c_{24}=1)$ satisfies $H c^\top = 0 \pmod{7}$, certifying **$d = 8$** exactly.

---

## Verified Artifact Inventory (`codes/index.json`)

| Code | Parity-Check Matrix | Generator Matrix | Rank $(r, k)$ | Split $(x_9=0) + (x_9=1)$ | $|\mathcal{S}_{\le 3}(H)|$ | Exact $d$ |
|---|---|---|---:|---:|---:|---:|
| **`[34, 24, 7]_5`** | `codes/H_gf5_n34_k24_d7.txt` (`10 x 34`) | `codes/G_gf5_n34_k24_d7.txt` (`24 x 34`) | `(10, 24)` | `24 + 10` | `98,022` | **`7`** |
| **`[25, 15, 8]_7`** | `codes/H_gf7_n25_k15_d8.txt` (`10 x 25`) | `codes/G_gf7_n25_k15_d8.txt` (`15 x 25`) | `(10, 15)` | `17 + 8` | `84,625` | **`8`** |

---

## Independent Verification

Run the standalone zero-dependency Python 3 verifier (completes in ~2 seconds; checks `SHA256SUMS`, full ranks of $H$ and $G$, $G H^\top = 0$, exhaustive zero-symmetry exact $d \ge 7$ / $d \ge 8$ certification, explicit weight-$d$ codewords, metadata parity with `codes/index.json`, and fail-closed weight-$(d-1)$ mutation controls):

```bash
sha256sum -c SHA256SUMS
python3 verify_codes.py
```

An independent **Magma** script (`verify_magma.m`) is also included to compute `MinimumWeight(Dual(LinearCode(H)))` directly:

```bash
magma verify_magma.m
```

---

## References

1. M. Grassl, *Bounds on the Minimum Distance of Linear Codes and Quantum Codes*, online database at `https://www.codetables.de/` (checked live 2026-12-14: `BKLC.php?q=5&n=34&k=24` and `BKLC.php?q=7&n=25&k=15`).
2. R. Schürer and W. Ch. Schmid, *MinT — New Features and New Results*, Monte Carlo and Quasi-Monte Carlo Methods 2008, Springer, pp. 171–189; online database at `http://mint.sbg.ac.at/` (checked live 2026-12-14: `b=5, d=7, t=4` and `b=7, d=8, t=3`).
3. Y. Edel and J. Bierbrauer, *Recursive Constructions for Large Caps*, Bulletin of the Belgian Mathematical Society – Simon Stevin 6(2):249–258 (1999); J. Bierbrauer and Y. Edel, *Extending and Lengthening BCH-Codes*, Finite Fields and Their Applications 3(4):314–333 (1997).
4. J. W. P. Hirschfeld and L. Storme, *The Packing Problem in Statistics, Coding Theory and Finite Projective Spaces: Update 2001*, Finite Geometries, Developments in Mathematics Vol. 3, Springer (2001), pp. 201–246.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-14T06:15:16Z`
- **Strongest Prior Published Record Checked:** CodeTables.de (M. Grassl), checked live: [34,24]_5 has d LB=6 / UB=8 (via R. N. Daskalov's [62,53,6]_5/[46,37,6]_5 shortening and subcode chain), and [25,15]_7 has d LB=7 / UB=9 (cyclic [50,38,8]_7 → Construction B2 → shorten/puncture; Daskalov). I found no publication up to Dec 2026 (arXiv 2611.14433, 2108.08619, 2007.00604, the BKW new-codes list, or ML champion-code work) giving a [34,24,7]_5 or [25,15,8]_7 code.
- **Live External Sources Checked:**
  - https://www.codetables.de/BKLC/BKLC.php?q=5&n=34&k=24 (live: [34,24]_5 LB=6 via Daskalov shortening chain, UB=8)
  - https://www.codetables.de/BKLC/BKLC.php?q=7&n=25&k=15 (live: [25,15]_7 LB=7 via cyclic [50,38,8] + Construction B2 chain, UB=9)
  - https://arxiv.org/pdf/2611.14433 (New linear codes over GF(7), GF(8), GF(9) from QC codes and Construction X, Nov 2026: k=8 codes only, no overlap)
  - https://arxiv.org/pdf/2108.08619 (constacyclic code equivalence, new BKLCs e.g. [65,51,8]_5: no overlap)
  - https://arxiv.org/pdf/2007.00604 (quasi-twisted codes from long constacyclic codes, GF(7) tables: no overlap)
  - https://mathe2.uni-bayreuth.de/axel/new_linear_codes.html (Braun–Kohnert–Wassermann new linear codes list)
  - https://arxiv.org/abs/2512.13370 (ML-discovered champion codes, 2025/2026: toric codes, no overlap)
  - https://arxiv.org/abs/1212.5197 (Brown–Kasprzyk, Seven new champion linear codes: no q<=7 champions)
<!-- VERIFYHASH_PRIOR_ART_END -->
