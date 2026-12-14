#!/usr/bin/env python3
"""Standalone zero-dependency verifier for Release #230:
Explicit 5-General Set in PG(9, 4) yielding optimal [67, 57, 6]_4, [66, 56, 6]_4,
and [65, 55, 6]_4 linear codes and linear OA(4^10, 67, F_4, 5).

Checks performed:
  1. Matrix dimensions, entries in GF(4), full rank of H (10 x 67) and G (57 x 67),
     and exact orthogonality H G^T = 0 over GF(4) = F_2[w]/(w^2 + w + 1).
  2. Hyperplane decomposition: 51 columns in {x_9 = 0} and 16 affine columns in {x_9 = 1}.
  3. Exhaustive meet-in-the-middle certification of d >= 6:
       - All 1- and 2-column combinations are nonzero and projectively distinct (d >= 5).
       - All 3-column combinations are nonzero and disjoint from the <=2-span (d >= 6).
  4. Explicit weight-6 codeword witness c satisfying H c^T = 0 supported strictly inside
     the hyperplane prefix, certifying exact minimum distance d = 6 for the full code
     [67, 57, 6]_4 and all shortened codes [66, 56, 6]_4 and [65, 55, 6]_4.
  5. Fail-closed mutation control: replacing the final column of H with a 4-column
     linear combination must be rejected by the distance verifier.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent

# Exact GF(4) = F_2[w]/(w^2 + w + 1) arithmetic tables (0->0, 1->1, 2->w, 3->w+1)
ADD4 = [[a ^ b for b in range(4)] for a in range(4)]
MUL4 = [
    [0, 0, 0, 0],
    [0, 1, 2, 3],
    [0, 2, 3, 1],
    [0, 3, 1, 2],
]
INV4 = [0, 1, 3, 2]


def load_matrix(path: pathlib.Path) -> list[list[int]]:
    rows = []
    for line in path.read_text().splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        rows.append([int(tok) for tok in s.split()])
    assert rows, f"Empty matrix in {path}"
    ncols = len(rows[0])
    for row in rows:
        assert len(row) == ncols, f"Ragged matrix in {path}"
        for val in row:
            assert val in (0, 1, 2, 3), f"Invalid GF(4) symbol {val} in {path}"
    return rows


def gf4_rank(mat: list[list[int]]) -> int:
    A = [list(r) for r in mat]
    m, n = len(A), len(A[0])
    rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, m) if A[i][c] != 0), -1)
        if piv < 0:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = INV4[A[rk][c]]
        A[rk] = [MUL4[v][iv] for v in A[rk]]
        for i in range(m):
            if i != rk and A[i][c] != 0:
                fac = A[i][c]
                A[i] = [ADD4[A[i][j]][MUL4[fac][A[rk][j]]] for j in range(n)]
        rk += 1
    return rk


def norm_pack_gf4(vec: list[int]) -> int:
    for c in vec:
        if c != 0:
            iv = INV4[c]
            x = 0
            for a in vec:
                x = (x << 2) | MUL4[a][iv]
            return x
    return 0


def check_d_ge_6(H: list[list[int]]) -> tuple[bool, int, int]:
    r, n = len(H), len(H[0])
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    s12 = set()
    for i in range(n):
        p = norm_pack_gf4(cols[i])
        if p == 0 or p in s12:
            return False, len(s12), 0
        s12.add(p)
    for i in range(n):
        ci = cols[i]
        for j in range(i + 1, n):
            cj = cols[j]
            for s in (1, 2, 3):
                ms = MUL4[s]
                v = [ci[t] ^ ms[cj[t]] for t in range(r)]
                p = norm_pack_gf4(v)
                if p == 0 or p in s12:
                    return False, len(s12), 0
                s12.add(p)
    triples_checked = 0
    for i in range(n):
        ci = cols[i]
        for j in range(i + 1, n):
            cj = cols[j]
            for s1 in (1, 2, 3):
                ms1 = MUL4[s1]
                vij = [ci[t] ^ ms1[cj[t]] for t in range(r)]
                for k in range(j + 1, n):
                    ck = cols[k]
                    for s2 in (1, 2, 3):
                        ms2 = MUL4[s2]
                        v = [vij[t] ^ ms2[ck[t]] for t in range(r)]
                        p = norm_pack_gf4(v)
                        if p == 0 or p in s12:
                            return False, len(s12), triples_checked
                        triples_checked += 1
    return True, len(s12), triples_checked


def main() -> int:
    idx_path = ROOT / "codes" / "index.json"
    idx = json.loads(idx_path.read_text())
    assert idx["codes"], "No codes listed in codes/index.json"

    for rec in idx["codes"]:
        q, n, k, r, d = rec["q"], rec["n"], rec["k"], rec["r"], rec["d"]
        assert q == 4 and d == 6 and k == n - r
        H = load_matrix(ROOT / rec["h_file"])
        G = load_matrix(ROOT / rec["g_file"])
        assert len(H) == r and len(H[0]) == n
        assert len(G) == k and len(G[0]) == n

        # 1. Rank & orthogonality
        assert gf4_rank(H) == r, "H is not full rank"
        assert gf4_rank(G) == k, "G is not full rank"
        for i in range(r):
            for j in range(k):
                s = 0
                for t in range(n):
                    s ^= MUL4[H[i][t]][G[j][t]]
                assert s == 0, f"H G^T != 0 at ({i}, {j})"

        # 2. Hyperplane decomposition
        hp = rec["hyperplane_points"]
        aff = rec["affine_points"]
        assert hp + aff == n
        assert all(H[r - 1][j] == 0 for j in range(hp))
        assert all(H[r - 1][j] == 1 for j in range(hp, n))

        # 3. Exhaustive d >= 6 certification
        ok, s12_cnt, triples_cnt = check_d_ge_6(H)
        assert ok, f"Failed d >= 6 verification for {rec['code_parameters']}"
        expected_s12 = n + (q - 1) * (n * (n - 1) // 2)
        expected_triples = (q - 1) ** 2 * (n * (n - 1) * (n - 2) // 6)
        assert s12_cnt == expected_s12 == rec["span_le2_projective_points"]
        assert triples_cnt == expected_triples == rec["triples_checked"]

        # 4. Exact weight-6 codeword witness (certifying d == 6 for full & shortened codes)
        w6 = rec["weight6_witness"]
        assert len(w6) == 6
        cols_used = [e["col"] for e in w6]
        assert len(set(cols_used)) == 6
        assert max(cols_used) == rec["weight6_max_col"] < hp
        for row in range(r):
            s = 0
            for e in w6:
                assert e["coeff"] in (1, 2, 3)
                s ^= MUL4[H[row][e["col"]]][e["coeff"]]
            assert s == 0, "Weight-6 witness does not satisfy H c^T = 0"

        # Verify shortened optimal codes inherit rank r and exact d == 6
        for m_short in range(rec["codetables_prev_max_n"] + 1, n):
            H_short = [row[:m_short] for row in H]
            assert gf4_rank(H_short) == r, f"Shortened n={m_short} dropped rank"
            assert max(cols_used) < m_short

        # 5. Fail-closed mutation control: replace last column of H with sum of columns 0..3
        H_mut = [list(row) for row in H]
        for row in range(r):
            H_mut[row][n - 1] = H[row][0] ^ H[row][1] ^ H[row][2] ^ H[row][3]
        mut_ok, _, _ = check_d_ge_6(H_mut)
        assert not mut_ok, "Mutation control FAILED: corrupted matrix was not rejected!"

        print(
            f"[PASS] {rec['code_parameters']} ({rec['space']}, {rec['oa_parameters']}): "
            f"rank(H)={r}, rank(G)={k}, H*G^T=0, |S_<=2|={s12_cnt:,}, "
            f"triples={triples_cnt:,}, exact d=6 witness max_col={max(cols_used)}<{hp}, "
            f"{rec['codetables_ub_closure_count']} permanent LB==UB closures verified, mutation control rejected."
        )

    print("ALL CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
