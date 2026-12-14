#!/usr/bin/env python3
"""Standalone zero-dependency exact verifier for Release 234:
Explicit 6-general sets in PG(11, 4), PG(9, 4), and PG(12, 3), their dual
distance-7 linear codes, shortened record codes, and linear strength-6 OAs.

Independently checks for every entry in codes/index.json:
  1. Matrix dimensions, valid field alphabet, full rank r of H, full rank k of G,
     and exact orthogonality G * H^T = 0.
  2. Exhaustive projective-span injectivity of S_{<=3}(H):
     all n + C(n,2)(q-1) + C(n,3)(q-1)^2 nonzero projective combinations of
     1, 2, or 3 columns of H are nonzero and pairwise distinct, proving d(C) >= 7
     (equivalently, every 6 columns of H are linearly independent and C^perp is
     a linear strength-6 orthogonal array OA(q^r, n, F_q, 6)).
  3. Exact weight-7 codeword witness c in ker(H) with max support index below the
     shortest derived code length, proving exact minimum distance d = 7 for the
     full code and every shortened prefix listed in codes/index.json.
  4. Fail-closed mutation control: introducing a single-column perturbation
     that creates a weight-<=6 linear dependency must fail verification.
"""
import json
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def gf_ops(q):
    if q == 3:
        add = [[(a + b) % 3 for b in range(3)] for a in range(3)]
        sub = [[(a - b) % 3 for b in range(3)] for a in range(3)]
        mul = [[(a * b) % 3 for b in range(3)] for a in range(3)]
        inv = [0, 1, 2]
        return add, sub, mul, inv
    if q == 4:
        M = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
        add = [[a ^ b for b in range(4)] for a in range(4)]
        sub = [[a ^ b for b in range(4)] for a in range(4)]
        inv = [0, 1, 3, 2]
        return add, sub, M, inv
    raise ValueError(f"Unsupported field size q={q}")


def load_mat(path):
    rows = []
    for line in path.read_text().splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        rows.append([int(x) for x in s.split()])
    return rows


def mat_rank(M, q):
    _, sub, mul, inv = gf_ops(q)
    r = len(M)
    c = len(M[0])
    A = [list(row) for row in M]
    rk = 0
    for col in range(c):
        if rk >= r:
            break
        piv = next((i for i in range(rk, r) if A[i][col] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = inv[A[rk][col]]
        A[rk] = [mul[x][iv] for x in A[rk]]
        for i in range(rk + 1, r):
            f = A[i][col]
            if f:
                A[i] = [sub[A[i][j]][mul[f][A[rk][j]]] for j in range(c)]
        rk += 1
    return rk


def check_s_le_3_injective(H, q):
    """Exact exhaustive check that all projective spans of <=3 columns of H are nonzero & distinct."""
    add, _, mul, inv = gf_ops(q)
    r = len(H)
    n = len(H[0])
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    expected = n + math.comb(n, 2) * (q - 1) + math.comb(n, 3) * ((q - 1) ** 2)

    # Precompute scaled columns as packed base-4/base-3 integers? Even faster:
    # Pack length-r vectors over GF(q) (q in {3,4}) into a Python int using 2 bits per coordinate!
    # Wait: for GF(4), addition is XOR on packed 2-bit integers! For GF(3), tuple/int arithmetic.
    seen = set()

    if q == 4:
        # 2 bits per coord: addition is bitwise XOR!
        # Precompute scalar multiples c * col as packed ints AND lookup normalization.
        def pack(vec):
            x = 0
            for v in vec:
                x = (x << 2) | v
            return x

        def norm_int(x):
            if x == 0:
                return 0
            # leading 2-bit digit
            bl = x.bit_length()
            shift = ((bl - 1) // 2) * 2
            lead = (x >> shift) & 3
            if lead == 1:
                return x
            iv = inv[lead]
            # multiply each 2-bit lane by iv (iv in {2, 3})
            # In GF(4): *2 maps (0->0, 1->2, 2->3, 3->1); *3 maps (0->0, 1->3, 2->1, 3->2)
            lo = x & 0x55555555
            hi = (x >> 1) & 0x55555555
            if iv == 2:
                # (hi, lo) -> (hi ^ lo, hi)
                return ((hi ^ lo) << 1) | hi
            else:
                # iv == 3: (hi, lo) -> (lo, hi ^ lo)
                return (lo << 1) | (hi ^ lo)

        c1 = [pack(col) for col in cols]
        c2 = [pack([mul[2][v] for v in col]) for col in cols]
        c3 = [pack([mul[3][v] for v in col]) for col in cols]
        sc = (None, c1, c2, c3)

        # Size 1
        for i in range(n):
            k = norm_int(c1[i])
            if k == 0 or k in seen:
                return False, len(seen), expected
            seen.add(k)
        # Size 2
        for i in range(n):
            ci = c1[i]
            for j in range(i + 1, n):
                for a in (1, 2, 3):
                    k = norm_int(ci ^ sc[a][j])
                    if k == 0 or k in seen:
                        return False, len(seen), expected
                    seen.add(k)
        # Size 3
        for i in range(n):
            ci = c1[i]
            for j in range(i + 1, n):
                for a in (1, 2, 3):
                    cij = ci ^ sc[a][j]
                    for l in range(j + 1, n):
                        v1 = norm_int(cij ^ c1[l])
                        v2 = norm_int(cij ^ c2[l])
                        v3 = norm_int(cij ^ c3[l])
                        if v1 == 0 or v2 == 0 or v3 == 0:
                            return False, len(seen), expected
                        if v1 in seen or v2 in seen or v3 in seen:
                            return False, len(seen), expected
                        seen.add(v1)
                        seen.add(v2)
                        seen.add(v3)
        return len(seen) == expected, len(seen), expected

    else:
        # GF(3): represent each vector as a tuple and pack in base 3 (or 2-bit chunks)
        def norm_vec(vec):
            lead = 0
            for v in vec:
                if v:
                    lead = v
                    break
            if lead == 0:
                return 0
            x = 0
            if lead == 1:
                for v in vec:
                    x = (x << 2) | v
            else:
                for v in vec:
                    x = (x << 2) | ((v * 2) % 3)
            return x

        cols2 = [[(v * 2) % 3 for v in col] for col in cols]
        # Size 1
        for i in range(n):
            k = norm_vec(cols[i])
            if k == 0 or k in seen:
                return False, len(seen), expected
            seen.add(k)
        # Size 2
        for i in range(n):
            ci = cols[i]
            for j in range(i + 1, n):
                for cj in (cols[j], cols2[j]):
                    k = norm_vec([(ci[t] + cj[t]) % 3 for t in range(r)])
                    if k == 0 or k in seen:
                        return False, len(seen), expected
                    seen.add(k)
        # Size 3
        for i in range(n):
            ci = cols[i]
            for j in range(i + 1, n):
                for cj in (cols[j], cols2[j]):
                    vij = [(ci[t] + cj[t]) % 3 for t in range(r)]
                    for l in range(j + 1, n):
                        cl1 = cols[l]
                        cl2 = cols2[l]
                        k1 = norm_vec([(vij[t] + cl1[t]) % 3 for t in range(r)])
                        k2 = norm_vec([(vij[t] + cl2[t]) % 3 for t in range(r)])
                        if k1 == 0 or k2 == 0 or k1 in seen or k2 in seen:
                            return False, len(seen), expected
                        seen.add(k1)
                        seen.add(k2)
        return len(seen) == expected, len(seen), expected


def verify_all():
    idx = json.loads((ROOT / "codes" / "index.json").read_text())
    entries = idx["codes"]
    assert len(entries) == idx["total_general_sets"]
    total_improved = 0

    for e in entries:
        q, r, n, k, d = e["q"], e["r"], e["n"], e["k"], e["d"]
        add, _, mul, _ = gf_ops(q)
        H = load_mat(ROOT / e["h_file"])
        G = load_mat(ROOT / e["g_file"])

        # 1. Dimensions, alphabet, ranks, orthogonality
        assert len(H) == r and all(len(row) == n for row in H), f"H shape mismatch for {e['id']}"
        assert len(G) == k and all(len(row) == n for row in G), f"G shape mismatch for {e['id']}"
        assert all(0 <= x < q for row in H for x in row), f"H alphabet error for {e['id']}"
        assert all(0 <= x < q for row in G for x in row), f"G alphabet error for {e['id']}"
        assert mat_rank(H, q) == r, f"H not full rank for {e['id']}"
        assert mat_rank(G, q) == k, f"G not full rank for {e['id']}"
        for gr in G:
            for hr in H:
                acc = 0
                for a, b in zip(gr, hr):
                    acc = add[acc][mul[a][b]]
                assert acc == 0, f"G*H^T != 0 for {e['id']}"

        # 2. Hyperplane-plus-affine decomposition check
        n0 = e["hyperplane_points"]
        assert n0 + e["affine_points"] == n
        assert all(H[r - 1][j] == 0 for j in range(n0))
        assert all(H[r - 1][j] == 1 for j in range(n0, n))

        # 3. Exhaustive S_{<=3}(H) injectivity check -> exact proof that d(C) >= 7
        ok, distinct_cnt, expected_cnt = check_s_le_3_injective(H, q)
        assert ok and distinct_cnt == expected_cnt == e["S_le_3_distinct"], (
            f"S_<=3 injectivity failed for {e['id']}: ok={ok}, {distinct_cnt} vs {expected_cnt}"
        )

        # 4. Explicit weight-7 codeword witness check -> exact proof that d(C) == 7
        w7 = e["w7_witness"]
        assert len(w7) == 7, f"Expected weight-7 witness for {e['id']}"
        cols_used = [pair[0] for pair in w7]
        assert len(set(cols_used)) == 7 and max(cols_used) == e["w7_max_col"]
        for ci, cv in w7:
            assert 0 <= ci < n and 1 <= cv < q
        for row in H:
            acc = 0
            for ci, cv in w7:
                acc = add[acc][mul[cv][row[ci]]]
            assert acc == 0, f"Weight-7 witness not in ker(H) for {e['id']}"

        # 5. Shortened prefix rank & exact d = 7 check for every derived record code
        for rc in e["record_codes"]:
            rn, rk_code, rd = rc["n"], rc["k"], rc["d"]
            assert rn - rk_code == r and rd == 7
            assert e["w7_max_col"] < rn, f"Witness exceeds prefix length {rn}"
            H_pref = [row[:rn] for row in H]
            assert mat_rank(H_pref, q) == r, f"Shortened prefix rank < {r} at n={rn}"
            total_improved += 1

        # 6. Fail-closed mutation control: replace last column of H with sum of columns 0 and 1
        #    (creating a weight-3 linear dependency, which MUST fail S_{<=3} injectivity!)
        H_mut = [list(row) for row in H]
        for i in range(r):
            H_mut[i][n - 1] = add[H_mut[i][0]][H_mut[i][1]]
        mut_ok, _, _ = check_s_le_3_injective(H_mut, q)
        assert not mut_ok, f"Mutation control FAILED to reject invalid H for {e['id']}!"

        print(
            f"[PASS] {e['space']} [{n},{k},7]_{q} | OA({q}^{r}, {n}, F_{q}, 6) | "
            f"rank={r} | |S_<=3|={distinct_cnt:,}=={expected_cnt:,} | "
            f"w7_max_idx={e['w7_max_col']} | mutation=REJECTED"
        )

    assert total_improved == idx["total_improved_codes"]
    print(
        f"\nALL CHECKS PASSED: {len(entries)} explicit 6-general sets, "
        f"{total_improved} improved distance-7 linear codes, and 3 fail-closed mutation controls verified."
    )


if __name__ == "__main__":
    verify_all()
