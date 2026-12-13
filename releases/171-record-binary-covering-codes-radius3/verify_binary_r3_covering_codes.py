#!/usr/bin/env python3
"""Independent zero-dependency verifier for Release 171 binary linear covering codes (R = 3)."""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CODES = ROOT / "codes"


def load_matrix_cols(path: pathlib.Path) -> tuple[int, int, list[int]]:
    rows = [
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    r = len(rows)
    assert r > 0
    n = len(rows[0])
    assert all(len(row) == n and set(row) <= {"0", "1"} for row in rows)
    cols = []
    for j in range(n):
        v = 0
        for i in range(r):
            if rows[i][j] == "1":
                v |= 1 << i
        cols.append(v)
    return r, n, cols


def gf2_rank(cols: list[int]) -> int:
    basis = []
    for c in cols:
        x = c
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)


def check_r3_covering(cols: list[int], r: int) -> tuple[bool, list[int], int]:
    n = len(cols)
    N = 1 << r
    cnt = [0] * N
    cnt[0] = 1
    for i in range(n):
        ci = cols[i]
        cnt[ci] += 1
        for j in range(i + 1, n):
            cij = ci ^ cols[j]
            cnt[cij] += 1
            for k in range(j + 1, n):
                cnt[cij ^ cols[k]] += 1
    uncov = sum(1 for v in cnt if v == 0)
    return uncov == 0, cnt, uncov


def check_r2_uncovered(cols: list[int], r: int) -> int:
    n = len(cols)
    N = 1 << r
    cov = bytearray(N)
    cov[0] = 1
    for i in range(n):
        cov[cols[i]] = 1
        for j in range(i + 1, n):
            cov[cols[i] ^ cols[j]] = 1
    return N - sum(cov)


def check_exact_dmin(cols: list[int]) -> int:
    n = len(cols)
    if 0 in cols:
        return 1
    if len(set(cols)) < n:
        return 2
    col_set = set(cols)
    for i in range(n):
        for j in range(i + 1, n):
            if (cols[i] ^ cols[j]) in col_set:
                return 3
    pairs = set()
    for i in range(n):
        for j in range(i + 1, n):
            x = cols[i] ^ cols[j]
            if x in pairs:
                return 4
            pairs.add(x)
    return 5


def check_locally_optimal(cols: list[int], cnt: list[int]) -> bool:
    n = len(cols)
    for i in range(n):
        ci = cols[i]
        lost = cnt[ci] == 1
        if not lost:
            for j in range(n):
                if j != i and cnt[ci ^ cols[j]] == 1:
                    lost = True
                    break
        if not lost:
            for j in range(n):
                if j == i:
                    continue
                cij = ci ^ cols[j]
                for k in range(j + 1, n):
                    if k != i and cnt[cij ^ cols[k]] == 1:
                        lost = True
                        break
                if lost:
                    break
        if not lost:
            return False
    return True


def check_3_0_partition(cols: list[int], r: int, part: list[int], p: int) -> tuple[bool, int]:
    n = len(cols)
    N = 1 << r
    if len(part) != n or set(part) != set(range(p)):
        return False, N
    cov = bytearray(N)
    cov[0] = 1
    for i in range(n):
        cov[cols[i]] = 1
        for j in range(i + 1, n):
            if part[i] != part[j]:
                cov[cols[i] ^ cols[j]] = 1
                for k in range(j + 1, n):
                    if part[k] != part[i] and part[k] != part[j]:
                        cov[cols[i] ^ cols[j] ^ cols[k]] = 1
    uncov = N - sum(cov)
    return uncov == 0, uncov


def gf_mul(a: int, b: int, m: int, poly: int) -> int:
    res = 0
    hi = 1 << m
    for _ in range(m):
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & hi:
            a ^= poly
    return res


def build_and_verify_qm2_3(h0: list[int], r0: int, part0: list[int], p0: int, m: int, expected_n: int):
    """Explicitly construct H_C via Construction QM_2^3 (DDL 1994 Thm 4.1) and verify rank, distinctness, d=3."""
    n0 = len(h0)
    num_ind = (1 << m) + 1
    assert n0 >= num_ind >= p0, f"QM_2^3 hypothesis failed: n0={n0}, 2^m+1={num_ind}, p0={p0}"

    # Refine part0 into exactly 2^m + 1 nonempty subsets (refining preserves the (3,0)-partition property)
    subsets = [[] for _ in range(p0)]
    for idx, cid in enumerate(part0):
        subsets[cid].append(idx)
    while len(subsets) < num_ind:
        for s in subsets:
            if len(s) > 1:
                subsets.append([s.pop()])
                break
    assert len(subsets) == num_ind and all(len(s) >= 1 for s in subsets)

    # Verify refined partition is still a valid (3,0)-partition
    ref_part = [0] * n0
    for cid, s in enumerate(subsets):
        for idx in s:
            ref_part[idx] = cid
    ok_ref, uncov_ref = check_3_0_partition(h0, r0, ref_part, num_ind)
    assert ok_ref and uncov_ref == 0

    # Irreducible polynomials over GF(2): m=4 -> x^4+x+1 (0x13), m=5 -> x^5+x^2+1 (0x25)
    prim = {4: 0x13, 5: 0x25}[m]
    # Assign indicators beta in GF(2^m) U {*}: subset 0..2^m-1 -> beta=0..2^m-1, subset 2^m -> beta='*'
    cols_c = []
    # Submatrix D_2: [0_{r0+m}; W_m; 0_m]^T (2^m - 1 columns: nonzero elements of GF(2^m) in middle block)
    for w in range(1, 1 << m):
        col = w << (r0 + m)
        cols_c.append(col)
    # Blocks A(h_j, beta_j)
    for j in range(n0):
        cid = ref_part[j]
        hj = h0[j]
        if cid < (1 << m):
            beta = cid
            beta2 = gf_mul(beta, beta, m, prim)
            for xi in range(1 << m):
                b1 = xi
                b2 = gf_mul(beta, xi, m, prim)
                b3 = gf_mul(beta2, xi, m, prim)
                col = hj | (b1 << r0) | (b2 << (r0 + m)) | (b3 << (r0 + 2 * m))
                cols_c.append(col)
        else:
            # beta = '*'
            for xi in range(1 << m):
                col = hj | (xi << (r0 + 2 * m))
                cols_c.append(col)

    r_c = r0 + 3 * m
    assert len(cols_c) == expected_n
    assert 0 not in cols_c and len(set(cols_c)) == expected_n
    assert gf2_rank(cols_c) == r_c
    # Verify d = 3 (distinct nonzero columns => d >= 3; W_m has 1 ^ 2 ^ 3 = 0 => d = 3)
    assert (cols_c[0] ^ cols_c[1] ^ cols_c[2]) == 0
    return r_c, len(cols_c)


def main() -> int:
    idx = json.loads((CODES / "index.json").read_text())

    # 1. Verify direct codes exhaustively
    loaded = {}
    for entry in idx["direct_codes"]:
        path = ROOT / entry["matrix_file"]
        r, n, cols = load_matrix_cols(path)
        assert r == entry["r"] and n == entry["n"]
        assert 0 not in cols and len(set(cols)) == n
        assert gf2_rank(cols) == r
        assert [f"{c:03X}" if r == 12 else f"{c:04X}" for c in cols] == entry["columns_hex"]

        ok, cnt, uncov = check_r3_covering(cols, r)
        assert ok and uncov == 0, f"{entry['name']} failed R=3 covering: uncov={uncov}"
        r2_uncov = check_r2_uncovered(cols, r)
        assert r2_uncov == entry["r2_uncovered_syndromes"] and r2_uncov > 0
        dmin = check_exact_dmin(cols)
        assert dmin == entry["d"]
        lo = check_locally_optimal(cols, cnt)
        assert lo == entry["locally_optimal"] and lo is True

        vol = 1 + n + n * (n - 1) // 2 + n * (n - 1) * (n - 2) // 6
        assert vol == entry["ball_volume"]
        assert round(vol / (1 << r), 5) == entry["density"]

        # Fail-closed mutation control: removing the last column MUST fail R=3 covering
        ok_mut, _, uncov_mut = check_r3_covering(cols[:-1], r)
        assert not ok_mut and uncov_mut > 0, f"Mutation control failed for {entry['name']}"

        loaded[entry["name"]] = (r, n, cols)
        print(
            f"[PASS DIRECT] {entry['name']}: [{n}, {n-r}, {dmin}]_2 R=3 "
            f"(LO={lo}, R2_uncov={r2_uncov}, dens={vol/(1<<r):.5f}, mut_uncov={uncov_mut})"
        )

    # 2. Verify explicit (3,0)-partition of r12_n36 and QM_2^3 corollaries
    part_doc = json.loads((CODES / "r12_n36_partition_p17.json").read_text())
    r12, n12, h12 = loaded["r12_n36"]
    part = part_doc["column_to_subset_0based"]
    p = part_doc["num_subsets"]
    assert p == 17 and part_doc["r"] == r12 and part_doc["n"] == n12

    # Cross-check 1-based subsets representation
    rebuilt = [None] * n12
    for cid, subset in enumerate(part_doc["subsets_1based"]):
        for col1 in subset:
            rebuilt[col1 - 1] = cid
    assert rebuilt == part

    ok_p, uncov_p = check_3_0_partition(h12, r12, part, p)
    assert ok_p and uncov_p == 0, f"(3,0)-partition failed: uncov={uncov_p}"

    # Fail-closed mutation control on partition: collapsing all columns into 1 subset MUST fail
    bad_part = [0] * n12
    ok_bad_p, uncov_bad_p = check_3_0_partition(h12, r12, bad_part, 1)
    assert not ok_bad_p and uncov_bad_p > 0
    # Also flipping last column's LSB MUST break (3,0)-partition or alter syndrome space check
    h12_corrupt = h12[:-1] + [h12[-1] ^ 1]
    ok_corrupt, _ = check_3_0_partition(h12_corrupt, r12, part, p)
    assert not ok_corrupt, "Corrupted column mutation control unexpectedly passed!"
    print(f"[PASS PARTITION] r12_n36 (3,0)-partition p={p} verified exhaustively over 2^12=4096 syndromes (mut_fail=OK)")

    for cor in idx["qm2_3_corollaries"]:
        r_c, n_c = build_and_verify_qm2_3(h12, r12, part, p, cor["m"], cor["n"])
        vol = 1 + n_c + n_c * (n_c - 1) // 2 + n_c * (n_c - 1) * (n_c - 2) // 6
        assert r_c == cor["r"] and vol == cor["ball_volume"]
        assert round(vol / (1 << r_c), 5) == cor["density"]
        print(
            f"[PASS QM_2^3] m={cor['m']}: [{n_c}, {n_c-r_c}, 3]_2 R=3, ell=2 "
            f"(rank={r_c}, dens={vol/(1<<r_c):.5f}, prior={cor['prior_n']}, delta=-{cor['delta']})"
        )

    print("[VERIFY PASS] All direct codes, (3,0)-partition, QM_2^3 lifted matrices, and fail-closed mutation controls verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
