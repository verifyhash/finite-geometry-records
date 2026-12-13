#!/usr/bin/env python3
"""Standalone zero-dependency verifier for Release 174 binary radius-4 covering codes."""

import json
import math
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CODES = ROOT / "codes"


def load_matrix_cols(path: pathlib.Path) -> tuple[int, list[int]]:
    rows = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    r = len(rows)
    n = len(rows[0])
    assert all(len(row) == n and set(row) <= {"0", "1"} for row in rows)
    cols = []
    for j in range(n):
        v = 0
        for row in rows:
            v = (v << 1) | (1 if row[j] == "1" else 0)
        cols.append(v)
    return r, cols


def gf2_rank(cols: list[int]) -> int:
    basis = []
    for c in cols:
        x = c
        for b in basis:
            x = min(x, x ^ b)
        if x:
            basis.append(x)
    return len(basis)


def gf2_mul(a: int, b: int, m: int, poly: int) -> int:
    res = 0
    hi = 1 << m
    for _ in range(m):
        if b & 1:
            res ^= a
        a <<= 1
        if a & hi:
            a ^= poly
        b >>= 1
    return res


def gf2_inv(a: int, m: int, poly: int) -> int:
    assert a != 0
    # a^(2^m - 2)
    e = (1 << m) - 2
    res = 1
    base = a
    while e:
        if e & 1:
            res = gf2_mul(res, base, m, poly)
        base = gf2_mul(base, base, m, poly)
        e >>= 1
    assert gf2_mul(a, res, m, poly) == 1
    return res


def solve_vandermonde(betas: list[int], rhs: list[int], m: int, poly: int) -> list[int]:
    """Solve sum_{j=0}^{v-1} betas[j]^d * x_j = rhs[d] for d = 0..v-1 over F_{2^m}."""
    v = len(betas)
    A = [[1] * v for _ in range(v)]
    for d in range(1, v):
        for j in range(v):
            A[d][j] = gf2_mul(A[d - 1][j], betas[j], m, poly)
    M = [A[d][:] + [rhs[d]] for d in range(v)]
    for col in range(v):
        piv = next(r for r in range(col, v) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        inv_p = gf2_inv(M[col][col], m, poly)
        for j in range(col, v + 1):
            M[col][j] = gf2_mul(M[col][j], inv_p, m, poly)
        for r in range(v):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, v + 1):
                    M[r][j] ^= gf2_mul(fac, M[col][j], m, poly)
    return [M[r][v] for r in range(v)]


def check_partition_4_2_exhaustive(cols: list[int], r: int, part_of_col: list[int]) -> tuple[int, dict[int, tuple[int, ...]]]:
    """Exhaustively check (4, 2)-partition over all 2^r syndromes; return (uncovered_count, witness_map)."""
    n = len(cols)
    N = 1 << r
    witness: dict[int, tuple[int, ...]] = {}
    for i in range(n):
        pi = part_of_col[i]
        ci = cols[i]
        for j in range(i + 1, n):
            pj = part_of_col[j]
            if pj == pi:
                continue
            cij = ci ^ cols[j]
            if cij not in witness:
                witness[cij] = (i, j)
            for k in range(j + 1, n):
                pk = part_of_col[k]
                if pk == pi or pk == pj:
                    continue
                cijk = cij ^ cols[k]
                if cijk not in witness:
                    witness[cijk] = (i, j, k)
                for l in range(k + 1, n):
                    pl = part_of_col[l]
                    if pl == pi or pl == pj or pl == pk:
                        continue
                    s = cijk ^ cols[l]
                    if s not in witness:
                        witness[s] = (i, j, k, l)
    return N - len(witness), witness


def build_qm1_r4_expected(base_cols: list[int], part_of_col: list[int], m: int, poly: int) -> list[int]:
    q = 1 << m
    cols = []
    for w in range(1, q):
        cols.append(w << m)
    for w in range(1, q):
        cols.append(w)
    for h_j, beta in zip(base_cols, part_of_col):
        b2 = gf2_mul(beta, beta, m, poly)
        b3 = gf2_mul(b2, beta, m, poly)
        top = h_j << (4 * m)
        for xi in range(q):
            u1 = xi
            u2 = gf2_mul(beta, xi, m, poly)
            u3 = gf2_mul(b2, xi, m, poly)
            u4 = gf2_mul(b3, xi, m, poly)
            cols.append(top | (u1 << (3 * m)) | (u2 << (2 * m)) | (u3 << m) | u4)
    return cols


def verify_qm1_decoder(cols_lifted: list[int], r0: int, m: int, poly: int,
                       part_of_col: list[int], witness_base: dict[int, tuple[int, ...]],
                       n_trials: int = 2048) -> None:
    """Constructively decode 2048 syndromes in F_2^{r0+4m} as exact sums of <= 4 columns of cols_lifted."""
    q = 1 << m
    mask_m = q - 1
    d_offset = 2 * (q - 1)
    rng = random.Random(20261213 + m)
    # Include zero syndrome, all 2^r0 top-part cases paired with random bottom parts
    for t in range(n_trials):
        pi = 0 if t == 0 else (t % (1 << r0))
        u1 = 0 if t == 0 else rng.randrange(q)
        u2 = 0 if t == 0 else rng.randrange(q)
        u3 = 0 if t == 0 else rng.randrange(q)
        u4 = 0 if t == 0 else rng.randrange(q)
        target = (pi << (4 * m)) | (u1 << (3 * m)) | (u2 << (2 * m)) | (u3 << m) | u4

        idxs = witness_base[pi]
        v = len(idxs)
        assert 2 <= v <= 4
        betas = [part_of_col[j] for j in idxs]
        assert len(set(betas)) == v
        rhs = [u1, u2, u3, u4][:v]
        xis = solve_vandermonde(betas, rhs, m, poly)

        chosen_cols = [d_offset + j * q + xi for j, xi in zip(idxs, xis)]
        rem = target
        for ci in chosen_cols:
            rem ^= cols_lifted[ci]
        # Any remaining nonzero u3 or u4 is canceled by D_2(4)
        rem_u3 = (rem >> m) & mask_m
        rem_u4 = rem & mask_m
        assert (rem >> (2 * m)) == 0, "Top r0+2m bits must match exactly"
        if rem_u3:
            chosen_cols.append(rem_u3 - 1)
            rem ^= cols_lifted[rem_u3 - 1]
        if rem_u4:
            chosen_cols.append((q - 1) + (rem_u4 - 1))
            rem ^= cols_lifted[(q - 1) + (rem_u4 - 1)]
        assert rem == 0, "Decoded columns failed to sum to target syndrome"
        assert 2 <= len(chosen_cols) <= 4 and len(set(chosen_cols)) == len(chosen_cols)


def main():
    index = json.loads((CODES / "index.json").read_text())
    part_doc = json.loads((CODES / "r11_n19_partition_4_2_p16.json").read_text())

    # 1. Verify base code H_OK2
    r0, cols0 = load_matrix_cols(CODES / "r11_n19_H_OK2.txt")
    assert r0 == 11 and len(cols0) == 19
    expected_m = [0x4EA, 0x771, 0x6, 0x86, 0x1CD, 0x3B4, 0x17E, 0x7AB]
    expected_h0 = [1 << (10 - i) for i in range(11)] + expected_m
    assert cols0 == expected_h0, "H_OK2 does not match canonical [I_11 | M_OK2]"
    assert len(set(cols0)) == 19 and 0 not in cols0
    assert gf2_rank(cols0) == 11
    assert (cols0[8] ^ cols0[9] ^ cols0[13]) == 0, "Expected weight-3 codeword h_9 + h_10 + h_14 = 0"

    # Strict R > 3 check on H_OK2
    cov3 = bytearray(1 << 11)
    cov3[0] = 1
    for i in range(19):
        cov3[cols0[i]] = 1
        for j in range(i + 1, 19):
            cov3[cols0[i] ^ cols0[j]] = 1
            for k in range(j + 1, 19):
                cov3[cols0[i] ^ cols0[j] ^ cols0[k]] = 1
    r3_uncov = (1 << 11) - sum(cov3)
    assert r3_uncov > 0

    # 2. Exhaustively verify the 16-subset (4, 2)-partition over all 2048 syndromes
    subsets = part_doc["subsets_1based"]
    part_of_col = part_doc["column_to_subset_0based"]
    assert len(subsets) == 16 and len(part_of_col) == 19
    assert sorted(x for grp in subsets for x in grp) == list(range(1, 20))
    for pid, grp in enumerate(subsets):
        for col1 in grp:
            assert part_of_col[col1 - 1] == pid
    uncov_p16, witness_base = check_partition_4_2_exhaustive(cols0, 11, part_of_col)
    assert uncov_p16 == 0, f"(4, 2)-partition left {uncov_p16} syndromes uncovered!"
    print(f"[PASS] Base [19, 8, 3]_2 4, 2 code H_OK2: rank=11, d=3, R=4 (R<=3 uncov={r3_uncov}), exhaustive 16-subset (4,2)-partition verified over all 2048 syndromes.")

    # 3. Verify explicit lifted codes H_27 ([334, 307, 3]_2 4, 3) and H_31 ([670, 639, 3]_2 4, 3)
    for cfg in [(27, 334, 4, 0x13, "r27_n334_H.txt"), (31, 670, 5, 0x25, "r31_n670_H.txt")]:
        r, n, m, poly, fname = cfg
        rf, cols = load_matrix_cols(CODES / fname)
        assert rf == r and len(cols) == n
        assert len(set(cols)) == n and 0 not in cols
        assert gf2_rank(cols) == r
        expected_cols = build_qm1_r4_expected(cols0, part_of_col, m, poly)
        assert cols == expected_cols, f"{fname} does not match Construction QM_1^4 (m={m})"
        # Check exact d = 3 (distinct nonzero columns => d >= 3; h_9, h_10, h_14 at xi=0 sum to 0)
        d_off = 2 * ((1 << m) - 1)
        q = 1 << m
        assert (cols[d_off + 8 * q] ^ cols[d_off + 9 * q] ^ cols[d_off + 13 * q]) == 0
        # Sphere-covering proof that R >= 4
        v3 = sum(math.comb(n, i) for i in range(4))
        assert v3 < (1 << r), f"Expected V_3({n}) < 2^{r}"
        # Constructive Vandermonde decoder check over 2048 syndromes
        verify_qm1_decoder(cols, 11, m, poly, part_of_col, witness_base, n_trials=2048)
        print(f"[PASS] Lifted [{n}, {n-r}, 3]_2 4, 3 code ({fname}): rank={r}, d=3, V_3={v3} < 2^{r} (R=4 exact), 2048/2048 syndromes constructively decoded.")

    # 4. Verify index.json consistency
    by_r = {c["r"]: c for c in index["codes"]}
    assert by_r[11]["n"] == 19 and by_r[11]["p_upper_bound"] == 16 and by_r[11]["r3_uncovered_syndromes"] == r3_uncov
    assert by_r[27]["n"] == 334 and by_r[27]["p_upper_bound"] == 50
    assert by_r[31]["n"] == 670 and by_r[31]["prior_n"] == 690 and by_r[31]["delta"] == 20
    for c in index["codes"]:
        v4 = sum(math.comb(c["n"], i) for i in range(5))
        v3 = sum(math.comb(c["n"], i) for i in range(4))
        assert c["ball_volume_R4"] == v4 and c["ball_volume_R3"] == v3
        assert c["syndrome_space"] == (1 << c["r"])
        assert abs(c["density"] - v4 / (1 << c["r"])) < 1e-5
    print("[PASS] codes/index.json metrics verified programmatically.")

    # 5. Fail-closed mutation controls
    # Mutation A: collapse all parts of P_16 to a single part (must fail exhaustive (4,2)-partition check)
    bad_part = [0] * 19
    bad_uncov, _ = check_partition_4_2_exhaustive(cols0, 11, bad_part)
    assert bad_uncov > 0, "Mutation control A failed!"
    # Mutation B: flip bit 0 of the last column of H_31 (must fail QM_1^4 check)
    _, cols31 = load_matrix_cols(CODES / "r31_n670_H.txt")
    mut_cols31 = cols31[:]
    mut_cols31[-1] ^= 1
    assert mut_cols31 != build_qm1_r4_expected(cols0, part_of_col, 5, 0x25), "Mutation control B failed!"
    print("[PASS] Fail-closed mutation controls verified.")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
