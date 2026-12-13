# New Binary Linear Covering Codes of Radius 4 and 3-Saturating Sets in PG(r - 1, 2)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25157958.svg)](https://doi.org/10.5281/zenodo.25157958)

## Summary

For a binary linear $[n, n - r]_2$ code with covering radius $R = 4$, the **length function** $\ell_2(r, 4)$ denotes the smallest length $n$ of such a code of codimension (redundancy) $r$. Equivalently, in projective geometry over $\mathbb{F}_2$, $\ell_2(r, 4) = s_2(r - 1, 3)$, the smallest cardinality of a $3$-saturating set in $\mathrm{PG}(r - 1, 2)$ (a point set whose solids, planes, and lines cover every point of $\mathrm{PG}(r - 1, 2)$).

In Davydov, Marcugini, and Pambianco (*New upper bounds for binary linear covering codes*, `arXiv:2511.02542`, 2025; *IEEE Trans. Inform. Theory*, 2026, Theorem 9.2), the $[19, 8, 3]_2\,4$ code $C_{\mathrm{OK2}}$ of Östergård and Kaikkonen (1998, Table 2) was treated as a $[19, 8, 3]_2\,4, 1$ code with $p(H_{\mathrm{OK2}}, 1) \le 19$ and lifted via Construction $\mathrm{QM}_4^4$ ($m = 5$) to establish the record upper bound $\ell_2(31, 4) \le 690$ (improving the 1994 bound $701$ of Davydov and Drozhzhina-Labinskaya by $11$).

We prove by exhaustive verification over all $2^{11} = 2048$ syndromes in $\mathbb{F}_2^{11}$ that $C_{\mathrm{OK2}}$ is in fact a **$[19, 8, 3]_2\,4, 2$ code** ($\ell_0 = 2$) admitting an explicit **$(4, 2)$-partition $\mathcal{P}_{16}$ into $p(H_{\mathrm{OK2}}, 2) = 16 = 2^4$ nonempty subsets**. Applying Construction $\mathrm{QM}_1^4$ (Davydov 1990; Davydov and Drozhzhina-Labinskaya 1994, Theorem 5.1; Davydov, Marcugini, and Pambianco 2025/2026, Theorem 8.1) to $(H_{\mathrm{OK2}}, \mathcal{P}_{16})$ immediately yields:

1. An explicit **$[670, 639, 3]_2\,4, 3$ code** at codimension $r = 31$ ($m = 5$), proving
   $$\ell_2(31, 4) = s_2(30, 3) \le 670,$$
   which improves the 2025/2026 record $\ell_2(31, 4) \le 690$ by **$\Delta(31, 4) = 20$** (and the 1994 bound $701$ by **$31$**), with $p(H_{31}, 3) \le 50$.
2. An explicit **$[334, 307, 3]_2\,4, 3$ code** at codimension $r = 27$ ($m = 4$, unlocked directly by $p(H_{\mathrm{OK2}}, 2) = 16 = 2^4$), proving $\ell_2(27, 4) = s_2(26, 3) \le 334$ with $p(H_{27}, 3) \le 50$.
3. Via Construction $\mathrm{QM}_2^4$ ($m \in \{6, 7, 8, 9\}$) and Construction $\mathrm{QM}_3^4$ applied to the $[334, 307, 3]_2\,4, 3$ code ($m' \ge 6$, $2^{m'} \ge 64 \ge 50$), an infinite family of $[n, n - r, 3]_2\,4, 3$ codes for $r = 4t + 3 \ge 51$ with
   $$\ell_2(r, 4) = s_2(r - 1, 3) \le 335 \cdot 2^{(r - 27)/4} - 1, \qquad \overline{\mu}(4) = \frac{335^4}{24 \cdot 2^{27}} \approx 3.90983.$$

## Main Results and Comparison with Live Prior Art

All metrics below are generated programmatically from `codes/index.json` and independently verified by `verify_binary_r4_covering_codes.py`.

| Codimension $r$ | Projective Space | Code Parameters | Prior Published Bound on $\ell_2(r, 4)$ | New Upper Bound | Gain $\Delta(r, 4)$ | Derivation |
|---:|---|---|---:|---:|---:|---|
| 31 | $\mathrm{PG}(30, 2)$ | $[670, 639, 3]_2\,4, 3$ | 690 | **670** | **-20** | Construction $\mathrm{QM}_1^4$ ($m = 5$) from $(H_{\mathrm{OK2}}, \mathcal{P}_{16})$ (`codes/r31_n670_H.txt`) |
| 27 | $\mathrm{PG}(26, 2)$ | $[334, 307, 3]_2\,4, 3$ | — | **334** | — | Construction $\mathrm{QM}_1^4$ ($m = 4$) from $(H_{\mathrm{OK2}}, \mathcal{P}_{16})$ (`codes/r27_n334_H.txt`) |
| 35 | $\mathrm{PG}(34, 2)$ | $[1341, 1306]_2\,4$ | — | **1341** | — | Construction $\mathrm{QM}_2^4$ ($m = 6$, $c + 1 = 23 \ge 16$) |
| 39 | $\mathrm{PG}(38, 2)$ | $[2685, 2646]_2\,4$ | — | **2685** | — | Construction $\mathrm{QM}_2^4$ ($m = 7$, $c + 1 = 44 \ge 16$) |
| 43 | $\mathrm{PG}(42, 2)$ | $[5373, 5330]_2\,4$ | — | **5373** | — | Construction $\mathrm{QM}_2^4$ ($m = 8$, $c + 1 = 87 \ge 16$) |
| 47 | $\mathrm{PG}(46, 2)$ | $[10749, 10702]_2\,4$ | — | **10749** | — | Construction $\mathrm{QM}_2^4$ ($m = 9$, $c + 1 = 172 \ge 16$) |
| $4t + 3 \ge 51$ | $\mathrm{PG}(r - 1, 2)$ | $[n, n - r, 3]_2\,4, 3$ | — | **$335 \cdot 2^{(r-27)/4} - 1$** | — | Construction $\mathrm{QM}_3^4$ ($m' \ge 6$) from $[334, 307, 3]_2\,4, 3$ (first: $r = 51, n = 21439$) |

### Prior-Art Attribution

- **$r = 31$ ($\ell_2(31, 4) \le 690$, previously $701$):**
  - A. A. Davydov and A. Yu. Drozhzhina-Labinskaya, *Constructions, families, and tables of binary linear covering codes*, IEEE Trans. Inform. Theory **40**(4) (1994), 1270–1279 ($\ell_2(31, 4) \le 701$).
  - A. A. Davydov, S. Marcugini, and F. Pambianco, *New upper bounds for binary linear covering codes*, `arXiv:2511.02542` (2025); published in IEEE Trans. Inform. Theory (2026), Theorem 9.2 ($\ell_2(31, 4) \le 690$, $\Delta = 11$, via Construction $\mathrm{QM}_4^4$ with $p(H_{\mathrm{OK2}}, 1) \le 19$).
- **Base code $C_{\mathrm{OK2}}$ ($[19, 8, 3]_2\,4$):**
  - P. R. J. Östergård and M. K. Kaikkonen, *New upper bounds for binary covering codes*, Discrete Math. **178**(1–3) (1998), 165–179, Table 2.

## Algebraic Structure and Proof

### 1. Explicit $16$-Subset $(4, 2)$-Partition of $H_{\mathrm{OK2}}$

Let $H_{\mathrm{OK2}} = [I_{11} \mid M_{\mathrm{OK2}}] = [h_1 \, h_2 \, \dots \, h_{19}] \in \mathbb{F}_2^{11 \times 19}$ (`codes/r11_n19_H_OK2.txt`), where $h_1, \dots, h_{11}$ are the MSB-first standard basis vectors $2^{10}, \dots, 2^0$ and $M_{\mathrm{OK2}} = [\mathrm{4EA, 771, 6, 86, 1CD, 3B4, 17E, 7AB}]$. The code $C_{\mathrm{OK2}}$ has full parity-check rank $11$, exact minimum distance $d = 3$ (since $h_9 + h_{10} + h_{14} = 0_{11}$), and exact covering radius $R = 4$ (with $1067$ syndromes uncovered at radius $3$).

The $19$ columns of $H_{\mathrm{OK2}}$ admit the explicit $(4, 2)$-partition $\mathcal{P}_{16}$ into $p(H_{\mathrm{OK2}}, 2; \mathcal{P}_{16}) = 16$ nonempty subsets (`codes/r11_n19_partition_4_2_p16.json`, 1-based column indices):

> {1,12}, {2,17}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10,15}, {11}, {13}, {14}, {16}, {18}, {19}

Every vector $\pi \in \mathbb{F}_2^{11}$, including the zero vector $0_{11}$, equals the sum of $v \in \{2, 3, 4\}$ columns of $H_{\mathrm{OK2}}$ drawn from $v$ pairwise distinct subsets of $\mathcal{P}_{16}$ (exhaustively verified across all $2048$ syndromes). Thus $C_{\mathrm{OK2}}$ is a $[19, 8, 3]_2\,4, 2$ code with $p(H_{\mathrm{OK2}}, 2) \le 16$.

### 2. Explicit Lifted Codes via Construction $\mathrm{QM}_1^4$ ($m = 4, 5$)

By Theorem 5.1 of Davydov and Drozhzhina-Labinskaya (1994) (Theorem 8.1 of Davydov, Marcugini, and Pambianco, `arXiv:2511.02542` / IEEE 2026), given any $[n_0, n_0 - r_0]_2\,4, 2$ code with parity-check matrix $H_0$ and $2^m \ge p(H_0, 2)$, Construction $\mathrm{QM}_1^4$ forms the $(r_0 + 4m) \times (2^m(n_0 + 2) - 2)$ parity-check matrix
$$H_C = \big[\,\mathcal{D}_2(4) \;\big|\; A(h_1, \beta_1) \;\big|\; \dots \;\big|\; A(h_{n_0}, \beta_{n_0})\,\big]$$
over $\mathbb{F}_{2^m}$, with distinct indicators $\beta_j \in \mathbb{F}_{2^m}$ for distinct subsets of $\mathcal{P}_{16}$, producing an $[n, n - r, 3]_2\,4, 3$ code with
$$r = r_0 + 4m, \qquad n = 2^m(n_0 + 2) - 2, \qquad p(H_C, 3) \le 3 p(H_0, 2) + 2 \text{ (for } m \ge 3\text{)}.$$

Applying Construction $\mathrm{QM}_1^4$ to $(H_{\mathrm{OK2}}, \mathcal{P}_{16})$:
- **$m = 4$** over $\mathbb{F}_{2^4} = \mathbb{F}_2[x]/(x^4 + x + 1)$ (`codes/r27_n334_H.txt`): yields the explicit $[334, 307, 3]_2\,4, 3$ code with $r = 27$, $p(H_{27}, 3) \le 50$, sphere-covering volume $V_3(334) = 6,210,230 < 2^{27} = 134,217,728$ (confirming $R = 4$ exact), and covering density $\mu(27, 4) \approx 3.84061$.
- **$m = 5$** over $\mathbb{F}_{2^5} = \mathbb{F}_2[x]/(x^5 + x^2 + 1)$ (`codes/r31_n670_H.txt`): yields the explicit $[670, 639, 3]_2\,4, 3$ code with $r = 31$, $p(H_{31}, 3) \le 50$, sphere-covering volume $V_3(670) = 50,127,726 < 2^{31} = 2,147,483,648$ (confirming $R = 4$ exact), and covering density $\mu(31, 4) \approx 3.89826$ (vs. $4.38535$ for $n = 690$).

### 3. Further Lifts via Constructions $\mathrm{QM}_2^4$ and $\mathrm{QM}_3^4$

- **Construction $\mathrm{QM}_2^4$** requires $\lfloor(2^m + 2)/3\rfloor + 1 \ge p(H_{\mathrm{OK2}}, 2) = 16$, which holds for all $m \ge 6$, yielding $[21 \cdot 2^m - 3, 21 \cdot 2^m - 3 - (11 + 4m)]_2\,4$ codes at $r = 35, 39, 43, 47$ ($n = 1341, 2685, 5373, 10749$).
- **Construction $\mathrm{QM}_3^4$** applied to the $[334, 307, 3]_2\,4, 3$ code ($p(H_{27}, 3) \le 50$) holds for all $m' \ge 6$ ($2^{m'} \ge 64 \ge 50$), yielding the infinite family of $[n, n - r, 3]_2\,4, 3$ codes for $r = 4t + 3 \ge 51$ with $n = 335 \cdot 2^{(r - 27)/4} - 1$.

## Independent Verification

Run the zero-dependency Python 3 verifier (completes in under 1 second):

```bash
python3 verify_binary_r4_covering_codes.py
```

The verifier performs:
1. Canonical bit-for-bit verification of $H_{\mathrm{OK2}}$ ($11 \times 19$), rank $11$, $d = 3$, strict $R = 4$, and exhaustive verification over all $2^{11} = 2048$ syndromes that $\mathcal{P}_{16}$ is a valid $16$-subset $(4, 2)$-partition.
2. Exact reconstruction and bit-for-bit verification of `codes/r27_n334_H.txt` ($27 \times 334$) and `codes/r31_n670_H.txt` ($31 \times 670$), full rank, distinct nonzero columns, exact $d = 3$, sphere-covering lower bound $V_3(n) < 2^r$ (proving $R = 4$ exact), and constructive Vandermonde syndrome decoding of $2048$ test syndromes in each code.
3. Programmatic consistency checks against `codes/index.json` and fail-closed negative mutation controls.

A standalone Magma cross-check script (`verify_magma.m`) is also included.

## Files

- `codes/r11_n19_H_OK2.txt` — canonical $11 \times 19$ parity-check matrix of $C_{\mathrm{OK2}}$ ($[19, 8, 3]_2\,4, 2$)
- `codes/r11_n19_partition_4_2_p16.json` — explicit $16$-subset $(4, 2)$-partition $\mathcal{P}_{16}$ of $H_{\mathrm{OK2}}$
- `codes/r27_n334_H.txt` — explicit $27 \times 334$ parity-check matrix of $[334, 307, 3]_2\,4, 3$
- `codes/r31_n670_H.txt` — explicit $31 \times 670$ parity-check matrix of $[670, 639, 3]_2\,4, 3$ (new record $\ell_2(31, 4) \le 670$)
- `codes/index.json` — machine-readable parameters, densities, and prior-art attribution
- `verify_binary_r4_covering_codes.py` — standalone zero-dependency Python 3 verifier
- `verify_magma.m` — standalone Magma cross-check script
- `SHA256SUMS` — SHA-256 checksums for all files

## License

MIT License — see `LICENSE`.

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-13T15:05:28Z`
- **Strongest Prior Published Record Checked:** l2(31,4) <= 690, from Davydov, Marcugini, Pambianco, arXiv:2511.02542 (2025) / IEEE Trans. Inform. Theory 2026, Theorem 9.2. They built it with Construction QM_4^4 (m=5) from C_OK2, treated as a [19,8,3]_2 4,1 code with p(H,1)<=19 (https://arxiv.org/abs/2511.02542). That paper improved the 1994 bound of 701 by Davydov & Drozhzhina-Labinskaya (IEEE TIT 40(4), 1994). Neither 2511.02542 nor 2609.16078 states C_OK2 is a (4,2) object or gives any r=31 radius-4 bound below 690. They also give no r=4t+3 family.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2511.02542 (Davydov–Marcugini–Pambianco, New upper bounds for binary linear covering codes; Thm 2.2/9.2: l2(31,4)<=690, prior 701; Thm 8.1 QM_1^4..QM_3^4 statements; C_OK2 treated only as a (4,1) code with p<=19)
  - https://arxiv.org/html/2511.02542v1
  - https://arxiv.org/abs/2609.16078 (Davydov–Marcugini–Pambianco–Wu 2026, Further results on binary linear covering codes and saturating sets; R=2,3 only, no radius-4 bound for r=27/31)
  - https://manuscript.isc.ac/Inventory/49/1205883.htm (Davydov & Drozhzhina-Labinskaya 1994 IEEE TIT 40(4), tables r<=64, R<=4; DOI 10.1109/18.335937)
  - https://link.springer.com/article/10.1007/s10623-019-00649-2 (DMP, covering codes of radius R codimension tR and tR+R/2)
  - https://arxiv.org/abs/1712.07078 (Davydov et al., tables of short covering codes, R=3)
<!-- VERIFYHASH_PRIOR_ART_END -->
