# New Binary Linear Covering Codes of Radius 3 and 2-Saturating Sets in PG(r - 1, 2)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25155986.svg)](https://doi.org/10.5281/zenodo.25155986)

## Summary

For a binary linear $[n, n - r]_2$ code with covering radius $R = 3$, the **length function** $\ell_2(r, 3)$ denotes the smallest length $n$ of such a code of codimension (redundancy) $r$. Equivalently, in projective geometry over $\mathbb{F}_2$, $\ell_2(r, 3) = s_2(r - 1, 2)$, the smallest cardinality of a $2$-saturating set in $\mathrm{PG}(r - 1, 2)$ (a point set whose planes and lines cover every point of $\mathrm{PG}(r - 1, 2)$).

This release presents two explicit, locally optimal binary linear covering codes of radius $R = 3$ together with an explicit $(3, 0)$-partition into $17 = 2^4 + 1$ subsets of the codimension-$12$ parity-check matrix. Via the $q^m$-concatenating construction $\mathrm{QM}_2^3$ of Davydov and Drozhzhina-Labinskaya (1994), the $17$-subset $(3, 0)$-partition immediately yields two additional record codes at codimensions $r = 24$ and $r = 27$, improving four open upper bounds on $\ell_2(r, 3) = s_2(r - 1, 2)$ in the current tables of Davydov, Marcugini, Pambianco, and Wu (`arXiv:2609.16078`, 2026) and Cohen, Honkala, Litsyn, and Lobstein (1997).

## Main Results and Comparison with Live Prior Art

All numbers below are computed directly from `codes/index.json` and independently verified by `verify_binary_r3_covering_codes.py`.

| Codimension $r$ | Projective Space | Code Parameters | Prior Upper Bound on $\ell_2(r, 3)$ | New Upper Bound | Gain $\Delta(r, 3)$ | Prior Density | New Density | Derivation |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 12 | $\mathrm{PG}(11, 2)$ | $[36, 24, 4]_2\,3$ (LO) | 37 | **36** | **-1** | 2.06885 | **1.90601** | Explicit $12 \times 36$ parity-check matrix (`codes/r12_n36_H.txt`) |
| 13 | $\mathrm{PG}(12, 2)$ | $[50, 37, 3]_2\,3$ (LO) | 52 | **50** | **-2** | 2.86609 | **2.54834** | Explicit $13 \times 50$ parity-check matrix (`codes/r13_n50_H.txt`) |
| 24 | $\mathrm{PG}(23, 2)$ | $[591, 567, 3]_2\,3, 2$ | 618 | **591** | **-27** | 2.34477 | **2.05068** | Construction $\mathrm{QM}_2^3$ ($m = 4$) from $[36, 24, 4]_2\,3$ with $p(H_0, 0) \le 17$ |
| 27 | $\mathrm{PG}(26, 2)$ | $[1183, 1156, 3]_2\,3, 2$ | 1215 | **1183** | **-32** | 2.22726 | **2.05587** | Construction $\mathrm{QM}_2^3$ ($m = 5$) from $[36, 24, 4]_2\,3$ with $p(H_0, 0) \le 17$ |

### Prior-Art Attribution

- **$r = 12$ ($\ell_2(12, 3) \le 37$):** Lobstein and Pless, *The length function: A revised table*, LNCS 781 (1994), 51–55; Östergård and Kaikkonen, *New upper bounds for binary covering codes*, Discrete Math. 178(1–3) (1998), 165–179 (explicit $[37, 25, 4]_2\,3$ parity-check matrix); unchanged in Cohen, Honkala, Litsyn, and Lobstein, *Covering Codes* (1997) and Davydov, Marcugini, Pambianco, and Wu, `arXiv:2609.16078` (2026), Table 3 (where a $(3, 0)$-partition of the $37$-column matrix into $18$ subsets was given, one above the $2^4 + 1 = 17$ threshold for $m = 4$).
- **$r = 13$ ($\ell_2(13, 3) \le 52$):** Kaikkonen and Rosendahl, *New covering codes from an ADS-like construction*, IEEE Trans. Inform. Theory 49(7) (2003), 1809–1812; unchanged in Davydov, Marcugini, and Pambianco (`arXiv:2511.02542`, 2025; IEEE Trans. Inform. Theory 72(10), 2026) and Davydov, Marcugini, Pambianco, and Wu (`arXiv:2609.16078`, 2026), Table 3.
- **$r = 24$ ($\ell_2(24, 3) \le 618$) and $r = 27$ ($\ell_2(27, 3) \le 1215$):** Davydov and Drozhzhina-Labinskaya, *Constructions, families, and tables of binary linear covering codes*, IEEE Trans. Inform. Theory 40(4) (1994), 1270–1279; unchanged in Davydov, Marcugini, Pambianco, and Wu (`arXiv:2609.16078`, 2026), Table 3.

## Algebraic Structure and Corollaries

### 1. The Locally Optimal $[36, 24, 4]_2\,3$ Code and Its $17$-Subset $(3, 0)$-Partition

The $12 \times 36$ binary parity-check matrix $H_{12}$ (`codes/r12_n36_H.txt`) has full rank $12$, $36$ distinct nonzero columns, exact minimum distance $d = 4$ (no three columns sum to zero, and weight-$4$ dependencies exist), exact covering radius $R = 3$ (all $2^{12} = 4096$ syndromes are sums of at most $3$ columns, while $3461$ syndromes require $3$ columns), and is locally optimal (deleting any single column strictly increases the covering radius). Its covering density is
$$\mu(12, 3) = \frac{1 + 36 + \binom{36}{2} + \binom{36}{3}}{2^{12}} = \frac{7807}{4096} \approx 1.90601.$$

Its $36$ columns (numbered $1, \dots, 36$ in file order) admit the following explicit $(3, 0)$-partition $\mathcal{P}_0$ into $p(H_{12}, 0; \mathcal{P}_0) = 17$ nonempty subsets (`codes/r12_n36_partition_p17.json`):

> {8,14}, {29}, {2,4,13}, {5,26}, {10}, {9,33}, {11,15,21,22}, {3,35}, {30,32}, {12,23,24}, {7,28,36}, {19}, {34}, {20,27}, {6,17,25}, {18,31}, {1,16}

Every syndrome in $\mathbb{F}_2^{12}$ is a sum of at most $3$ columns of $H_{12}$ drawn from pairwise distinct subsets of $\mathcal{P}_0$ (exhaustively verified over all $4096$ vectors).

### 2. Lifted Codes at $r = 24$ and $r = 27$ via Construction $\mathrm{QM}_2^3$

By Theorem 4.1 (equations (4.4) and (4.8)) of Davydov and Drozhzhina-Labinskaya (1994) (restated as Construction $\mathrm{QM}_2^3$ in Davydov, Marcugini, Pambianco, and Wu, `arXiv:2609.16078`, 2026), any $[n_0, n_0 - r_0]_2\,3, \ell_0$ code with parity-check matrix $H_0$ satisfying $n_0 \ge 2^m + 1 \ge p(H_0, \ell_0)$ yields a binary linear $[n, n - r]_2\,3, 2$ code for $m \ge 2$ with
$$r = r_0 + 3m, \qquad n = 2^m(n_0 + 1) - 1, \qquad p(H_C, \ell_0) \le 2^{m+1} + 3.$$

Applying Construction $\mathrm{QM}_2^3$ to $H_{12}$ ($r_0 = 12$, $n_0 = 36$, $p(H_{12}, 0) \le 17$):
- **$m = 4$** ($36 \ge 2^4 + 1 = 17 \ge 17$): yields a $[591, 567, 3]_2\,3, 2$ code with $r = 24$, $\mu(24, 3) = 34404672/16777216 \approx 2.05068$, and $p(H_C, 0) \le 35$, establishing $\ell_2(24, 3) = s_2(23, 2) \le 591$ ($-27$ vs. $618$).
- **$m = 5$** ($36 \ge 2^5 + 1 = 33 \ge 17$, obtained by refining $\mathcal{P}_0$ into $33$ nonempty subsets): yields a $[1183, 1156, 3]_2\,3, 2$ code with $r = 27$, $\mu(27, 3) = 275933568/134217728 \approx 2.05587$, and $p(H_C, 0) \le 67$, establishing $\ell_2(27, 3) = s_2(26, 2) \le 1183$ ($-32$ vs. $1215$).

### 3. The Locally Optimal $[50, 37, 3]_2\,3$ Code

The $13 \times 50$ binary parity-check matrix $H_{13}$ (`codes/r13_n50_H.txt`) has full rank $13$, $50$ distinct nonzero columns, exact minimum distance $d = 3$, exact covering radius $R = 3$ (all $2^{13} = 8192$ syndromes are sums of at most $3$ columns, while $7061$ syndromes require $3$ columns), and is locally optimal. Its covering density is
$$\mu(13, 3) = \frac{1 + 50 + \binom{50}{2} + \binom{50}{3}}{2^{13}} = \frac{20876}{8192} \approx 2.54834.$$

## Independent Verification

Run the zero-dependency Python 3 verifier (completes in under 1 second):

```bash
python3 verify_binary_r3_covering_codes.py
```

The verifier exhaustively checks over all $2^r$ syndromes:
1. Full rank, distinct nonzero columns, exact covering radius $R = 3$ (and strictness $R > 2$), exact minimum distance $d$, local optimality (removing any column increases $R$), and exact covering densities for both $H_{12}$ and $H_{13}$.
2. Exhaustive validity of the $17$-subset $(3, 0)$-partition of $H_{12}$ over all $2^{12} = 4096$ syndromes and of its $33$-subset refinement, plus explicit construction and rank/distinctness/$d = 3$ verification of the lifted $\mathrm{QM}_2^3$ parity-check matrices for $r = 24$ ($n = 591$) and $r = 27$ ($n = 1183$).
3. Fail-closed mutation controls confirming that deleting a column from either direct code or corrupting/collapsing the $(3, 0)$-partition is detected and rejected.

An independent Magma verification script (`verify_magma.m`) is also provided for direct cross-checking of `[36, 24, 4]_2 3` and `[50, 37, 3]_2 3` using Magma's built-in `MinimumWeight` and `CoveringRadius` functions.

## Files

- `codes/r12_n36_H.txt` — explicit $12 \times 36$ parity-check matrix of $[36, 24, 4]_2\,3$
- `codes/r12_n36_partition_p17.json` — explicit $17$-subset $(3, 0)$-partition of `r12_n36_H.txt`
- `codes/r13_n50_H.txt` — explicit $13 \times 50$ parity-check matrix of $[50, 37, 3]_2\,3$
- `codes/index.json` — machine-readable parameters, densities, and prior-art deltas
- `verify_binary_r3_covering_codes.py` — standalone zero-dependency Python 3 verifier
- `verify_magma.m` — standalone Magma cross-check script
- `SHA256SUMS` — SHA-256 checksums for all files

## License

MIT License — see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T13:40:44Z`
- **Strongest Prior Published Record Checked:** Davydov, Marcugini, Pambianco, Wu, arXiv:2609.16078v2 (Oct 2026), Table 7.1 (R=3). It lists ℓ2(12,3) ≤ 37 (density 2.06885, (3,0)-partition with p(0)=18), ℓ2(13,3) ≤ 52 (density 2.86609, Kaikkonen–Rosendahl 2003), ℓ2(24,3) ≤ 618 (density 2.34477) and ℓ2(27,3) ≤ 1215 (density 2.22726), both from Davydov–Drozhzhina-Labinskaya 1994. No public source I found reaches n ≤ 36, 51, 617 or 1214 at these codimensions.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2609.16078 (Davydov, Marcugini, Pambianco, Wu, 'Further results on binary linear covering codes and saturating sets in projective spaces', v2 Oct 2026; Table 7.1 R=3: r=12 n=37 p(0)=18, r=13 n=52, r=24 n=618, r=27 n=1215)
  - https://arxiv.org/html/2609.16078v2
  - https://arxiv.org/abs/2511.02542 (Davydov, Marcugini, Pambianco, 'New upper bounds for binary linear covering codes', 2025)
  - https://arxiv.org/abs/2305.11955 (New bounds for covering codes of radius 3 and codimension 3t+1)
  - https://arxiv.org/abs/2310.02715 (Further results on covering codes with radius R and codimension tR+1)
  - https://arxiv.org/abs/1712.07078 (Bartoli, Davydov, Marcugini, Pambianco, tables for R=3 codim 4,5, q-ary)
<!-- VERIFYHASH_PRIOR_ART_END -->
