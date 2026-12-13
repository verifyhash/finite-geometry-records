#!/usr/bin/env python3
"""Independent zero-dependency verifier for Release 189:
Explicit 5-General Sets in PG(7, 7), PG(7, 8), and PG(7, 9):
New Distance-6 Linear Codes (including 13 Exact Upper-Bound Closures) and Strength-5 Orthogonal Arrays.

Verifies from scratch (using only the Python 3 standard library):
  1. Exhaustive finite-field axioms for F_7, F_8 = F_2[a]/(a^3 + a + 1), and
     F_9 = F_3[w]/(w^2 + 2w + 2).
  2. Canonical projective normalization (first nonzero entry = 1) and
     distinctness of all n columns of each 8 x n parity-check matrix H.
  3. Full spanning rank rank(H) = 8 over F_q (for full codes and all shortened
     prefixes down to the shortest improved length).
  4. Exact zero-symmetry 5-generality certification (no 5 points linearly dependent,
     equivalently d(C) >= 6 and dual linear OA(q^8, n, q, 5)):
       (a) Exact disjointness of all C(n, 2)*(q - 1) secant-line points from S
           and from one another (certifying d(C) >= 5).
       (b) Exact disjointness of all C(n, 3)*(q - 1)^2 non-degenerate 3-point
           plane combinations p_i + c_1*p_j + c_2*p_k (i < j < k; c_1, c_2 in F_q*)
           from all nonzero scalar multiples of S union SEC(S). Since d(C) >= 5,
           zero collisions is mathematically equivalent to every one of the
           C(n, 5) quintuples of columns having rank 5 over F_q.
  5. Explicit weight-6 codeword in ker(H) supported strictly within the hyperplane
     prefix [0, hyperplane_size), proving exact minimum distance d(C) = 6 tightly
     across all 21 improved codetables.de entries.
  6. Systematic generator matrix G satisfying rank(G) = k and G * H^T = 0.
  7. Three fail-closed mutation controls:
       (A) dependent 5-tuple injection (rejected by the 5-generality plane check),
       (B) coplanar 4-tuple injection (rejected by the secant check),
       (C) duplicate-point injection (rejected by the distinctness check).
"""
import json
import math
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent


def build_and_verify_gf(q):
    add = [[0] * q for _ in range(q)]
    sub = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    if q == 7:
        for a in range(7):
            for b in range(7):
                add[a][b] = (a + b) % 7
                sub[a][b] = (a - b) % 7
                mul[a][b] = (a * b) % 7
    elif q == 8:
        # F_2[a]/(a^3 + a + 1), integer v = v_0 + 2*v_1 + 4*v_2
        for a in range(8):
            for b in range(8):
                add[a][b] = a ^ b
                sub[a][b] = a ^ b
                r = 0
                for i in range(3):
                    if (a >> i) & 1:
                        for j in range(3):
                            if (b >> j) & 1:
                                r ^= 1 << (i + j)
                for k in range(4, 2, -1):
                    if r & (1 << k):
                        r ^= 0b1011 << (k - 3)
                mul[a][b] = r
    elif q == 9:
        # F_3[w]/(w^2 + 2w + 2), i.e., w^2 = w + 1; integer v = v_0 + 3*v_1
        for a in range(9):
            a0, a1 = a % 3, a // 3
            for b in range(9):
                b0, b1 = b % 3, b // 3
                add[a][b] = ((a0 + b0) % 3) + 3 * ((a1 + b1) % 3)
                sub[a][b] = ((a0 - b0 + 3) % 3) + 3 * ((a1 - b1 + 3) % 3)
                c0 = (a0 * b0 + a1 * b1) % 3
                c1 = (a0 * b1 + a1 * b0 + a1 * b1) % 3
                mul[a][b] = c0 + 3 * c1
    else:
        raise ValueError(f"Unsupported field order q={q}")

    inv = [0] * q
    for a in range(1, q):
        invs = [b for b in range(1, q) if mul[a][b] == 1]
        assert len(invs) == 1, f"Missing/non-unique inverse for {a} in F_{q}"
        inv[a] = invs[0]

    for a in range(q):
        assert add[a][0] == a and mul[a][1] == a and mul[a][0] == 0
        for b in range(q):
            assert add[a][b] == add[b][a]
            assert mul[a][b] == mul[b][a]
            assert add[sub[a][b]][b] == a
            for c in range(q):
                assert add[add[a][b]][c] == add[a][add[b][c]]
                assert mul[mul[a][b]][c] == mul[a][mul[b][c]]
                assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
    return add, sub, mul, inv


def norm_vec(v, mul, inv):
    for x in v:
        if x != 0:
            iv = inv[x]
            if iv == 1:
                return tuple(v)
            mrow = mul[iv]
            return tuple(mrow[c] for c in v)
    return None


def rank_gf(rows, sub, mul, inv):
    M = [list(r) for r in rows]
    nr, nc = len(M), len(M[0])
    rk = 0
    for col in range(nc):
        piv = -1
        for r in range(rk, nr):
            if M[r][col] != 0:
                piv = r
                break
        if piv < 0:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = inv[M[rk][col]]
        M[rk] = [mul[x][iv] for x in M[rk]]
        for r in range(rk + 1, nr):
            f = M[r][col]
            if f:
                M[r] = [sub[M[r][c]][mul[f][M[rk][c]]] for c in range(nc)]
        rk += 1
    return rk


def compute_nullspace_basis(H, sub, mul, inv):
    """Return a (n - r) x n generator matrix G with G * H^T = 0 and rank(G) = n - r."""
    r = len(H)
    n = len(H[0])
    M = [list(row) for row in H]
    piv_cols = []
    rk = 0
    for col in range(n):
        piv = -1
        for row in range(rk, r):
            if M[row][col] != 0:
                piv = row
                break
        if piv < 0:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = inv[M[rk][col]]
        M[rk] = [mul[x][iv] for x in M[rk]]
        for row in range(r):
            if row != rk and M[row][col] != 0:
                f = M[row][col]
                M[row] = [sub[M[row][c]][mul[f][M[rk][c]]] for c in range(n)]
        piv_cols.append(col)
        rk += 1
    free_cols = [c for c in range(n) if c not in piv_cols]
    G = []
    for fc in free_cols:
        cw = [0] * n
        cw[fc] = 1
        for i, pc in enumerate(piv_cols):
            cw[pc] = sub[0][M[i][fc]]
        G.append(cw)
    return G


def build_add_tables(q, add):
    """Precompute 2-coordinate and 3-coordinate addition tables over F_q (for q=7, 9)."""
    q2 = q * q
    q3 = q2 * q
    add2 = [[0] * q2 for _ in range(q2)]
    for a in range(q2):
        a0, a1 = divmod(a, q)
        for b in range(q2):
            b0, b1 = divmod(b, q)
            add2[a][b] = add[a0][b0] * q + add[a1][b1]
    add3 = [[0] * q3 for _ in range(q3)]
    for a in range(q3):
        a0, r0 = divmod(a, q2)
        for b in range(q3):
            b0, r1 = divmod(b, q2)
            add3[a][b] = add[a0][b0] * q2 + add2[r0][r1]
    return add2, add3


def check_5general(pts, q, add, mul, inv, tbl_cache):
    """Exact zero-symmetry 5-generality certification (d(C) >= 6) in PG(7, q).

    Returns (ok, secant_count, plane_combo_count, witness_or_none).
    """
    r = len(pts[0])
    assert r == 8
    n = len(pts)

    # Step 1: Canonical normalization, distinctness, and secant disjointness (d >= 5)
    seen = {}
    for idx, p in enumerate(pts):
        nz = [x for x in p if x != 0]
        if not nz or nz[0] != 1:
            return False, 0, 0, ("NON_CANONICAL", idx, p)
        t = tuple(p)
        if t in seen:
            return False, 0, 0, ("DUPLICATE", idx, seen[t])
        seen[t] = ("POINT", idx)

    sec_pts = []
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            for c in range(1, q):
                mc = mul[c]
                v = [add[pi[t]][mc[pj[t]]] for t in range(r)]
                vn = norm_vec(v, mul, inv)
                if vn is None:
                    return False, len(sec_pts), 0, ("COLLINEAR_ZERO", i, j, c)
                if vn in seen:
                    return False, len(sec_pts), 0, ("SECANT_COLLISION", (i, j, c), seen[vn])
                seen[vn] = ("SECANT", i, j, c)
                sec_pts.append(vn)

    sec_cnt = len(sec_pts)

    # Step 2: Exact 5-generality check over all C(n, 3)*(q - 1)^2 plane combinations
    if q == 8:
        def pack8(v):
            return (
                ((((((v[0] << 3) | v[1]) << 3 | v[2]) << 3 | v[3]) << 3 | v[4]) << 3 | v[5]) << 3 | v[6]
            ) << 3 | v[7]

        sec_all = {0}
        for v in pts:
            for s in range(1, 8):
                ms = mul[s]
                sec_all.add(pack8([ms[x] for x in v]))
        for v in sec_pts:
            for s in range(1, 8):
                ms = mul[s]
                sec_all.add(pack8([ms[x] for x in v]))

        scaled = [[pack8([mul[c][x] for x in p]) for c in range(1, 8)] for p in pts]
        p_raw = [pack8(p) for p in pts]
        plane_cnt = 0
        for i in range(n):
            pi = p_raw[i]
            for j in range(i + 1, n):
                ab_list = [pi ^ x for x in scaled[j]]
                for k in range(j + 1, n):
                    sk = scaled[k]
                    for ab in ab_list:
                        for bk in sk:
                            if (ab ^ bk) in sec_all:
                                return False, sec_cnt, plane_cnt, ("PLANE_COLLISION", i, j, k)
                            plane_cnt += 1
        return True, sec_cnt, plane_cnt, None

    # q = 7 or 9: pack 8 coordinates as (3, 3, 2) blocks into a single integer key
    if q not in tbl_cache:
        tbl_cache[q] = build_add_tables(q, add)
    add2, add3 = tbl_cache[q]
    q2 = q * q
    q3 = q2 * q
    SH1 = 10  # >= ceil(log2(q^3)) since 9^3 = 729 < 1024
    SH2 = 20

    def pack_blocks(v):
        b0 = (v[0] * q + v[1]) * q + v[2]
        b1 = (v[3] * q + v[4]) * q + v[5]
        b2 = v[6] * q + v[7]
        return b0, b1, b2

    sec_all = {0}
    for v in pts:
        for s in range(1, q):
            ms = mul[s]
            b0, b1, b2 = pack_blocks([ms[x] for x in v])
            sec_all.add((b0 << SH2) | (b1 << SH1) | b2)
    for v in sec_pts:
        for s in range(1, q):
            ms = mul[s]
            b0, b1, b2 = pack_blocks([ms[x] for x in v])
            sec_all.add((b0 << SH2) | (b1 << SH1) | b2)

    p_blk = [pack_blocks(p) for p in pts]
    scaled = [[pack_blocks([mul[c][x] for x in p]) for c in range(1, q)] for p in pts]
    plane_cnt = 0
    for i in range(n):
        i0, i1, i2 = p_blk[i]
        a3_i0 = add3[i0]
        a3_i1 = add3[i1]
        a2_i2 = add2[i2]
        for j in range(i + 1, n):
            ab_list = [(a3_i0[b0], a3_i1[b1], a2_i2[b2]) for (b0, b1, b2) in scaled[j]]
            for k in range(j + 1, n):
                sk = scaled[k]
                for ab0, ab1, ab2 in ab_list:
                    r0 = add3[ab0]
                    r1 = add3[ab1]
                    r2 = add2[ab2]
                    for c0, c1, c2 in sk:
                        key = (r0[c0] << SH2) | (r1[c1] << SH1) | r2[c2]
                        if key in sec_all:
                            return False, sec_cnt, plane_cnt, ("PLANE_COLLISION", i, j, k)
                        plane_cnt += 1
    return True, sec_cnt, plane_cnt, None


def main():
    t_start = time.time()
    idx_path = ROOT / "codes" / "index.json"
    idx = json.loads(idx_path.read_text())
    constructions = idx["constructions"]
    assert len(constructions) == 3, f"Expected 3 constructions, got {len(constructions)}"

    gf_cache = {}
    tbl_cache = {}
    total_improved = 0
    total_closures = 0

    for entry in constructions:
        cpath = ROOT / entry["file"]
        obj = json.loads(cpath.read_text())
        q = obj["q"]
        r = obj["r"]
        n = obj["n"]
        k = obj["k"]
        assert r == 8 and obj["N"] == 7 and k == n - r and obj["d"] == 6

        if q not in gf_cache:
            gf_cache[q] = build_and_verify_gf(q)
        add, sub, mul, inv = gf_cache[q]

        pts = obj["points"]
        H = obj["parity_check_matrix_H"]
        assert len(pts) == n and len(H) == r and all(len(row) == n for row in H)
        for j in range(n):
            for row in range(r):
                assert H[row][j] == pts[j][row], f"H/points mismatch at ({row},{j})"

        # Check index.json consistency
        assert entry["n"] == n and entry["k"] == k and entry["r"] == r and entry["q"] == q
        assert entry["quintuples_certified"] == math.comb(n, 5)
        assert entry["secant_points_distinct"] == math.comb(n, 2) * (q - 1)
        assert entry["plane_combinations_verified"] == math.comb(n, 3) * (q - 1) ** 2

        # Full spanning rank for full matrix and shortest improved prefix
        min_sn = obj["codetables_live_2026_12_13"]["previous_max_n_for_d6"] + 1
        rk_full = rank_gf(pts, sub, mul, inv)
        rk_min = rank_gf(pts[:min_sn], sub, mul, inv)
        assert rk_full == r and rk_min == r, f"Rank mismatch: {rk_full}, {rk_min}"

        # Exact zero-symmetry 5-generality certification (d >= 6)
        ok, sec_cnt, plane_cnt, wit = check_5general(pts, q, add, mul, inv, tbl_cache)
        assert ok, f"5-generality FAILED for {obj['key']}: {wit}"
        assert sec_cnt == math.comb(n, 2) * (q - 1)
        assert plane_cnt == math.comb(n, 3) * (q - 1) ** 2

        # Explicit weight-6 codeword witness in ker(H), supported inside hyperplane prefix
        w6 = obj["explicit_weight6_codeword"]
        supp = w6["support_0based"]
        coeffs = w6["coefficients"]
        assert len(supp) == 6 and len(set(supp)) == 6 and all(1 <= c < q for c in coeffs)
        assert max(supp) < obj["hyperplane_size"] < min_sn
        for row in range(r):
            acc = 0
            for col_i, cf in zip(supp, coeffs):
                acc = add[acc][mul[cf][H[row][col_i]]]
            assert acc == 0, f"Weight-6 witness failed H*c=0 at row {row}"

        # Systematic generator matrix G: rank(G) = k and G * H^T = 0
        G = compute_nullspace_basis(H, sub, mul, inv)
        assert len(G) == k and rank_gf(G, sub, mul, inv) == k
        for cw in G:
            for row in range(r):
                acc = 0
                for j in range(n):
                    if cw[j] and H[row][j]:
                        acc = add[acc][mul[cw[j]][H[row][j]]]
                assert acc == 0

        total_improved += obj["codetables_live_2026_12_13"]["delta_over_codetables"]
        total_closures += obj["codetables_live_2026_12_13"]["ub_closures_count"]
        print(
            f"[PASS] {obj['space']:8s} | [{n:2d}, {k:2d}, 6]_{q} | {obj['oa_parameters']:17s} | "
            f"rk={rk_full}/{r} | {sec_cnt:,} secants | {plane_cnt:,} planes | "
            f"{math.comb(n, 5):,} quintuples | w6 max_idx={max(supp)} | "
            f"+{obj['codetables_live_2026_12_13']['delta_over_codetables']} ct "
            f"({obj['codetables_live_2026_12_13']['ub_closures_count']} UB closures)"
        )

    assert total_improved == idx["total_codetables_entries_improved"] == 21
    assert total_closures == idx["total_ub_closures"] == 13

    # Fail-closed mutation controls on PG(7, 7)
    obj7 = json.loads((ROOT / "codes" / "pg7_7_n57.json").read_text())
    add7, sub7, mul7, inv7 = gf_cache[7]
    pts7 = [list(p) for p in obj7["points"]]

    # Control A: Replace last point with a nontrivial 4-point linear combination not on any secant -> dependent 5-tuple
    mutA = [list(p) for p in pts7]
    witA = None
    for c1 in range(1, 7):
        for c2 in range(1, 7):
            comb4 = [
                add7[add7[pts7[0][t]][mul7[c1][pts7[1][t]]]][add7[mul7[c2][pts7[2][t]]][pts7[3][t]]]
                for t in range(8)
            ]
            mutA[-1] = list(norm_vec(comb4, mul7, inv7))
            okA, _, _, w = check_5general(mutA, 7, add7, mul7, inv7, tbl_cache)
            if not okA and w[0] == "PLANE_COLLISION":
                witA = w
                break
        if witA is not None:
            break
    assert witA is not None and witA[0] == "PLANE_COLLISION", f"Mutation A not caught by PLANE_COLLISION: {witA}"

    # Control B: Replace last point with a 3-point linear combination -> coplanar 4-tuple
    mutB = [list(p) for p in pts7]
    comb3 = [add7[add7[pts7[0][t]][pts7[1][t]]][pts7[2][t]] for t in range(8)]
    mutB[-1] = list(norm_vec(comb3, mul7, inv7))
    okB, _, _, witB = check_5general(mutB, 7, add7, mul7, inv7, tbl_cache)
    assert not okB and witB[0] == "SECANT_COLLISION", f"Mutation B not caught: {witB}"

    # Control C: Duplicate point injection
    mutC = [list(p) for p in pts7]
    mutC[-1] = list(pts7[0])
    okC, _, _, witC = check_5general(mutC, 7, add7, mul7, inv7, tbl_cache)
    assert not okC and witC[0] == "DUPLICATE", f"Mutation C not caught: {witC}"

    print(
        f"[PASS] 3/3 fail-closed mutation controls rejected: "
        f"A={witA[0]}, B={witB[0]}, C={witC[0]}"
    )
    print(
        f"ALL 3/3 PG(7, q) 5-GENERAL SETS (21 LIVE CODETABLES IMPROVEMENTS, 13 UB CLOSURES) "
        f"VERIFIED IN {time.time() - t_start:.2f}s"
    )


if __name__ == "__main__":
    main()
