# New Upper Bounds on Binary Linear Radius-2 Covering Codes for Codimensions $r = 12$ and $r = 14$ ($\ell_2(12, 2) \le 104$, $\ell_2(14, 2) \le 212$)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25232721.svg)](https://doi.org/10.5281/zenodo.25232721)

This release provides two explicit, exhaustively verified binary linear covering codes of covering radius $R = 2$ and minimum distance $d = 3$, equivalently minimal $1$-saturating sets in binary projective spaces $\mathrm{PG}(11, 2)$ and $\mathrm{PG}(13, 2)$:

- **Codimension $r = 12$ (`codes/cov2_r12_n104_H.txt`):** an explicit $[104, 92, 3]_2 2$ binary linear covering code establishing
  $$\ell_2(12, 2) = s_2(11, 1) \le 104, \qquad \mu(12, 2) \le \frac{5461}{4096} \approx 1.33325,$$
  improving the published upper bound $\ell_2(12, 2) \le 107$ ($\mu \le 5779/4096 \approx 1.41089$) of Davydov and Drozhzhina-Labinskaya (1994) and Davydov, Marcugini, Pambianco, and Wu (Oct. 2026, Table 1) by **$-3$** columns, and improving our earlier verified bound $\ell_2(12, 2) \le 105$ ($\mu \le 5566/4096 \approx 1.35889$, VerifyHash release `#140`) by **$-1$** column.
- **Codimension $r = 14$ (`codes/cov2_r14_n212_H.txt`):** an explicit $[212, 198, 3]_2 2$ binary linear covering code establishing
  $$\ell_2(14, 2) = s_2(13, 1) \le 212, \qquad \mu(14, 2) \le \frac{22579}{16384} \approx 1.37811,$$
  improving the published upper bound $\ell_2(14, 2) \le 215$ ($\mu \le 23221/16384 \approx 1.41730$) of Davydov and Drozhzhina-Labinskaya (1994) and Davydov, Marcugini, Pambianco, and Wu (Oct. 2026, Table 1) by **$-3$** columns.

Both codes are **minimal** (irreducible as $1$-saturating sets): deleting any single column from either parity-check matrix leaves strictly uncovered syndromes. No claim of global optimality is made; the sphere-covering lower bounds remain $\ell_2(12, 2) \ge 91$ and $\ell_2(14, 2) \ge 181$.

---

## Summary Table & Prior-Art Comparison

Let $\ell_2(r, 2)$ denote the smallest length $n$ of a binary linear $[n, n - r]_2 2$ code of codimension $r$ and covering radius $R = 2$, and let $s_2(r - 1, 1) = \ell_2(r, 2)$ denote the smallest cardinality of a $1$-saturating set in $\mathrm{PG}(r - 1, 2)$. The covering density is $\mu = \bigl(1 + n + \binom{n}{2}\bigr) / 2^r$.

| Code Artifact | $r$ | Projective Space | Parameters $[n, k, d]_2 R$ | $A_3$ | Covering Density $\mu$ (Exact) | Best Published $\ell_2(r, 2) \le$ (Ref.) | $\Delta$ vs. Literature | Sphere Lower Bound | Min Uncovered on Any Column Deletion |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| `cov2_r12_n104_H.txt` | 12 | $\mathrm{PG}(11, 2)$ | **$[104, 92, 3]_2 2$** | 26 | **1.33325** (`5461/4096`) | 107 ([1], [4] Table 1) *(105 in [5])* | **$-3$** *($-1$ vs. [5])* | 91 | 23 |
| `cov2_r14_n212_H.txt` | 14 | $\mathrm{PG}(13, 2)$ | **$[212, 198, 3]_2 2$** | 140 | **1.37811** (`22579/16384`) | 215 ([1], [4] Table 1) | **$-3$** | 181 | 4 |

All numerical metrics in the table above match `codes/index.json` and are independently recomputed by `verify_covering_codes.py`.

---

## Algebraic Structure of the Parity-Check Matrices

Each parity-check matrix $H \in \mathbb{F}_2^{r \times n}$ ($r = 2k + 4$, with $k = 4$ for $r = 12$ and $k = 5$ for $r = 14$) is represented as $n$ distinct nonzero column vectors in $\mathbb{F}_2^r \cong \mathbb{F}_2^4 \times \mathbb{F}_2^{2k}$:

1. **Four Pairwise-Complementary Affine Flats ($4 \cdot 2^k$ columns):** Four $k$-dimensional subspaces $V_0, V_1, V_2, V_3 \subset \mathbb{F}_2^{2k}$ satisfying $V_a \oplus V_b = \mathbb{F}_2^{2k}$ for all $a \neq b$ are placed at top $4$-bit coset tags $\{2, 4, 8, 15\}$ (`64` columns for $r = 12$; `128` columns for $r = 14$). Pairwise column sums across the four flats cover all six cross-tag cosets $\{6, 7, 10, 11, 12, 13\} \times \mathbb{F}_2^{2k}$ completely, while within-flat sums cover $V_0 \cup V_1 \cup V_2 \cup V_3$ inside tag $0$.
2. **Hyperplane Complement Block ($n - 4 \cdot 2^k$ columns):** The remaining columns (`40` columns for $r = 12$; `84` columns for $r = 14$) lie in the $(2k + 1)$-dimensional subspace $\{0, 1\} \times \mathbb{F}_2^{2k}$. They simultaneously cover every remaining syndrome in $\{0, 1\} \times \mathbb{F}_2^{2k}$ as a column or pairwise sum and intersect every coset of $V_0, V_1, V_2, V_3$ in $\{0, 1\} \times \mathbb{F}_2^{2k}$, thereby covering all eight remaining tags $\{2, 3, 4, 5, 8, 9, 14, 15\} \times \mathbb{F}_2^{2k}$ via sums with the four flats.
3. **Intrinsic Code Invariants:**
   - **$H_{12} \in \mathbb{F}_2^{12 \times 104}$:** full rank $12$, minimum distance $d = 3$ ($26$ codewords of weight $3$), syndrome representation multiplicity in $[1, 13]$ across all $4{,}095$ nonzero syndromes of $\mathbb{F}_2^{12}$, and deleting any single column leaves at least $23$ uncovered syndromes.
   - **$H_{14} \in \mathbb{F}_2^{14 \times 212}$:** full rank $14$, minimum distance $d = 3$ ($140$ codewords of weight $3$), syndrome representation multiplicity in $[1, 20]$ across all $16{,}383$ nonzero syndromes of $\mathbb{F}_2^{14}$, and deleting any single column leaves at least $4$ uncovered syndromes.

---

## File Format & Independent Verification

Each file `codes/cov2_r<r>_n<n>_H.txt` stores the explicit $r \times n$ binary parity-check matrix $H$ as $r$ lines of length $n$ over `{0, 1}`, where row $b \in \{0, \dots, r - 1\}$ holds bit $b$ of each column vector $h_j = \sum_{b=0}^{r-1} H_{b,j} 2^b$.

Run the standalone zero-dependency Python 3 verifier from the repository root:

```bash
sha256sum -c SHA256SUMS
python3 verify_covering_codes.py
```

The verifier independently parses every binary matrix file, checks consistency with `codes/index.json`, verifies full $\mathbb{F}_2$-rank, distinct nonzero columns, exact minimum distance $d$ and $A_3$, exhaustively enumerates all $2^r$ syndromes in $\mathbb{F}_2^r$ (`4,096` for $r = 12$ and `16,384` for $r = 14$), confirms minimality under every single-column deletion, and runs a fail-closed last-column deletion mutation control.

---

## References

1. A. A. Davydov and A. Yu. Drozhzhina-Labinskaya, *"Constructions, families, and tables of binary linear covering codes"*, IEEE Transactions on Information Theory **40**(4), 1270–1279 (1994), DOI: `10.1109/18.335937`.
2. G. Cohen, I. Honkala, S. Litsyn, and A. Lobstein, *Covering Codes*, North-Holland Mathematical Library, vol. 54, Elsevier, Amsterdam, 1997.
3. A. A. Davydov, S. Marcugini, and F. Pambianco, *"New upper bounds for binary linear covering codes"*, IEEE Transactions on Information Theory **72**(10), 7439–7454 (2026), arXiv:2511.02542 [math.CO], DOI: `10.1109/TIT.2026.3716379`.
4. A. A. Davydov, S. Marcugini, F. Pambianco, and S. Wu, *"Further results on binary linear covering codes and saturating sets in projective spaces"*, arXiv:2609.16078v2 [cs.IT] (Oct. 2026), Table 1.
5. VerifyHash release `#140`, *Record Binary Linear Covering Code for Codimension $r = 12$ ($[105, 93, 3]_2 2$)* (2026).

<!-- VERIFYHASH_PRIOR_ART_START -->
## Live Prior-Art Verification

- **Verified (UTC):** `2026-12-15T10:21:30Z`
- **Strongest Prior Published Record Checked:** Best directly comparable published results: l_2(12,2) <= 107 (density 5779/4096 ~ 1.41089) and l_2(14,2) <= 215 (density 23221/16384 ~ 1.41730). Both come from the family phi(r) = 27*2^(r/2-4)-1 (valid r=2t>=8) of A. A. Davydov and A. Yu. Drozhzhina-Labinskaya, "Constructions, families, and tables of binary linear covering codes", IEEE Trans. Inform. Theory 40(4), 1270-1279 (1994), DOI 10.1109/18.335937, and are tabulated as the best known values in Table 5.1 (rows "12 | phi(12) | 107 | [13] | 1.41089" and "14 | phi(14) | 215 | [13] | 1.41730", read verbatim) of Davydov, Marcugini, Pambianco & Wu, arXiv:2609.16078v2 (Oct 2026). Neither row carries the asterisk (exact value) nor the bold/star (new result) marking. Every newer general family explicitly excludes r=12 and r=14 from its stated validity range: arXiv:2511.02542 Thm 2.1 (26*2^(r/2-4)-1, r=10,18,20, r>=28) and Thm 2.2 (r=22,24,26); arXiv:2609.16078v2 Thm 2.1 (51*2^(r/2-5)-1, r=2t>=28 and r=10,18,20) and Thm 2.2 (r=22,24,26); and Wu arXiv:2608.27494 (l_2(10,2)<=50) states verbatim "The scope excludes r in {12,14,16,22,24,26,28,42,44}". No published explicit gate-level/netlist-equivalent artifact (explicit parity-check matrix) for PG(11,2) or PG(13,2) 1-saturating sets of size 104 or 212 exists in any source checked. Sphere-covering/ball lower bounds: 90 (plain ball bound) tightened to 91 for r=12, and 181 for r=14.
- **Live External Sources Checked:**
  - https://arxiv.org/abs/2609.16078 — Davydov, Marcugini, Pambianco, Wu, 'Further results on binary linear covering codes and saturating sets in projective spaces', arXiv:2609.16078v2 (Oct 2026). Obtained Table 5.1 VERBATIM: r=12 row is '12 | phi(12) | 107 | [13] | 1.41089' and r=14 row is '14 | phi(14) | 215 | [13] | 1.41730', with no asterisk (not exact values), no bold and no star (not new results) — i.e. 107 and 215 are the tabulated best-known upper bounds. Caption verbatim: 'The parameters of the best binary linear [n,n-r]2 2 covering codes, r<=32, such that l2(r,2)=s2(r-1,1)<=n'. Its new R=2 family (Thm 2.1, eq. 2.1) is verbatim restricted to 'R=2, r=2t>=28 and r=10,18,20, t=5,9,10, and t>=14', so the value 51*2^(r/2-5)-1 (=101 at r=12, =203 at r=14) is NOT claimed for r=12 or r=14. Thm 2.2 (52*2^(r/2-5)-3) is verbatim restricted to 'r=22,24,26'.
  - https://arxiv.org/abs/2511.02542 — Davydov, Marcugini, Pambianco, 'New upper bounds for binary linear covering codes', IEEE Trans. Inform. Theory 2026, vol. 72, issue 10 (confirmed via IEEE Xplore author profile). Thm 2.1 verbatim: 'R=2, r=2t, r=10,18,20, and r>=28, n=26*2^(t-4)-1' — would give 103 at r=12 and 207 at r=14 but both are OUTSIDE the stated validity range. Thm 2.2 verbatim restricted to 'r=22,24,26'. The known family quoted verbatim in Sec. 2 is 'R=2, r=2t>=8, n=27*2^(t-4)-1', which evaluates to exactly 107 at r=12 and 215 at r=14. Paper claims no improvement at r=12 or r=14.
  - https://arxiv.org/abs/2608.27494 — S. Wu, 'Covering 1024 syndromes with 50 columns' (26 Aug 2026). Abstract verbatim: 'a binary linear [50,40]_2 code of covering radius 2, so l_2(10,2)<=50, one column below the Kaikkonen--Rosendahl length 51 that has stood since 2003.' Explicitly excludes our codimensions, verbatim: 'The scope excludes r in {12,14,16,22,24,26,28,42,44}' and 'This iteration leaves r=12,14,16,22,24,26,28,42,44.' Its construction (eq. 2) requires 2^m >= p(H_0)=10, which rules out m=1 (r=12) and m=2 (r=14). Associated repo https://github.com/wustep/maths — no r=12/r=14 artifact.
  - https://doi.org/10.1109/18.335937 — A. A. Davydov and A. Yu. Drozhzhina-Labinskaya, 'Constructions, families, and tables of binary linear covering codes', IEEE Trans. Inform. Theory 40(4), 1270-1279 (July 1994). Bibliographic details in README reference [1] (volume 40, issue 4, pages 1270-1279, year 1994, DOI 10.1109/18.335937) independently confirmed. This is the origin of the phi(r)=27*2^(r/2-4)-1 family that yields the 107/215 baselines.
  - https://arxiv.org/pdf/1802.04214 — 'Classification of minimal 1-saturating sets in PG(v,2), 2 <= v <= 6'. Exhaustive classification reaches only v <= 6 (and k <= 20 for v=6), so it provides no competing value for PG(11,2) or PG(13,2).
  - https://arxiv.org/pdf/0811.1322 — '1-Saturating Sets, Caps and Round Sets in Binary Spaces'. Concerns the LARGEST minimal 1-saturating sets in PG(r-1,2) (bound 2^(r-1)) and characterizations above (11/36)*2^r+3; gives no smallest-size value for r=12 or r=14.
  - https://old.sztaki.hu/~keri/codes/index.htm and https://old.sztaki.hu/~keri/codes/2_tables.pdf — Keri's tables of bounds on covering codes. These tabulate K_q(n,R) (minimum cardinality, n <= 33), not the linear length function l_2(r,2); no competing r=12/r=14 entry.
  - https://www.eng.tau.ac.il/~litsyn/tablecr/index.html — Litsyn 'Table of covering codes'. Checked for a competing l_2(r,2) entry; nothing covering r=12/r=14 linear R=2 lengths below 107/215.
<!-- VERIFYHASH_PRIOR_ART_END -->
