#!/usr/bin/env python3
"""Independent zero-dependency verifier for Release 167:
Explicit Complete 4-General Sets in PG(6, 7), PG(6, 8), and PG(6, 9):
New Distance-5 Linear Codes and Strength-4 Orthogonal Arrays.

Verifies from scratch (using only the Python 3 standard library):
  1. Exact finite field axioms for F_7, F_8 = F_2[a]/(a^3 + a + 1), and
     F_9 = F_3[w]/(w^2 + 2w + 2).
  2. Canonical projective normalization (first nonzero entry = 1) and
     distinctness of all n columns of each parity-check matrix H.
  3. Full spanning rank rank(H) = 7 over F_q.
  4. Exact 4-generality (no 4 points coplanar, equivalently d(C) >= 5 and dual
     linear OA(q^7, n, q, 4)):
       - Default mode checks exact disjointness of all C(n, 2)*(q - 1) secant-line
         points from S and from one another. Four distinct points p_i, p_j, p_k, p_l
         are linearly dependent iff either 3 are collinear (some secant point lands
         in S or on two secants sharing an endpoint) or two disjoint secants
         <p_i, p_j> and <p_k, p_l> intersect; hence zero collisions is mathematically
         equivalent to all C(n, 4) quadruples having rank 4.
       - Pass --exhaustive-quads to additionally run direct 4x7 Gaussian elimination
         over all C(n, 4) quadruples.
  5. Explicit weight-5 codeword in ker(H) supported within the shortest improved
     prefix [0, n_min), proving d = 5 tightly for every full and shortened code.
  6. Systematic generator matrix G with rank(G) = k and G * H^T = 0.
  7. Exact completeness across all (q^7 - 1)/(q - 1) points of PG(6, q)
     (137,257 for q=7; 299,593 for q=8; 597,871 for q=9).
  8. Three fail-closed mutation controls:
       (A) coplanar 4-tuple injection (must fail 4-generality),
       (B) duplicate-point injection (must fail distinctness/4-generality),
       (C) single-point deletion (must fail completeness with >= 1 uncovered point).
"""
import argparse
import json
import math
import pathlib
import sys
from itertools import combinations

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

    # Exhaustive finite-field axiom check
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


def check_4general_secant(pts, q, add, mul, inv):
    """Exact 4-generality test via pairwise secant-point disjointness.

    Returns (ok, secant_count, first_witness_or_none).
    Mathematical equivalence:
      - All n points are canonically normalized and distinct (no 2-dependency).
      - Every secant point norm(p_i + c*p_j) (i < j, c in F_q*) is distinct from
        every p_k in S (no 3-dependency) and from every other secant point
        norm(p_a + d*p_b) for {a, b} != {i, j} (no 3-dependency if pairs share an
        endpoint, and no 4-dependency if pairs are disjoint).
      - Conversely, any dependent 4-tuple with no collinear triple satisfies
        a*p_i + b*p_j = -(c*p_k + d*p_l) with a,b,c,d != 0, yielding a collision
        between secants <p_i, p_j> and <p_k, p_l>.
    """
    r = len(pts[0])
    seen = {}
    for idx, p in enumerate(pts):
        nz = [x for x in p if x != 0]
        if not nz or nz[0] != 1:
            return False, 0, ("NON_CANONICAL", idx, p)
        t = tuple(p)
        if t in seen:
            return False, 0, ("DUPLICATE", idx, seen[t])
        seen[t] = ("POINT", idx)

    n = len(pts)
    sec_cnt = 0
    for i in range(n):
        pi = pts[i]
        for j in range(i + 1, n):
            pj = pts[j]
            for c in range(1, q):
                mc = mul[c]
                v = [add[pi[t]][mc[pj[t]]] for t in range(r)]
                vn = norm_vec(v, mul, inv)
                if vn is None:
                    return False, sec_cnt, ("COLLINEAR_ZERO", i, j, c)
                if vn in seen:
                    return False, sec_cnt, ("COLLISION", (i, j, c), seen[vn])
                seen[vn] = ("SECANT", i, j, c)
                sec_cnt += 1
    return True, sec_cnt, None


def check_4general_exhaustive_quads(pts, sub, mul, inv):
    """Direct exhaustive rank-4 check across every C(n, 4) quadruple."""
    cnt = 0
    for quad in combinations(range(len(pts)), 4):
        cnt += 1
        if rank_gf([pts[i] for i in quad], sub, mul, inv) < 4:
            return False, cnt, quad
    return True, cnt, None


def check_completeness_pg6(q, pts, add, mul):
    """Exact completeness check across all (q^7 - 1)/(q - 1) projective points of PG(6, q).

    A projective point x in PG(6, q) is covered by the union of all 3-point planes
    <p_i, p_j, p_k> iff x in S union SEC (secant points), or there exist p_k in S
    and c in F_q* such that x + c*p_k is a nonzero scalar multiple of a point in
    S union SEC.
    """
    r = 7
    P = (q ** r - 1) // (q - 1)
    q2 = q * q
    q3 = q2 * q
    q4 = q2 * q2
    sec_all = bytearray(q ** r)

    # Mark all nonzero scalar multiples of S and all secant points p_i + c*p_j
    for p in pts:
        p0, p1, p2, p3, p4, p5, p6 = p
        for s in range(1, q):
            ms = mul[s]
            idx = (((((ms[p0] * q + ms[p1]) * q + ms[p2]) * q + ms[p3]) * q + ms[p4]) * q + ms[p5]) * q + ms[p6]
            sec_all[idx] = 1

    n = len(pts)
    for i in range(n):
        a0, a1, a2, a3, a4, a5, a6 = pts[i]
        for j in range(i + 1, n):
            b0, b1, b2, b3, b4, b5, b6 = pts[j]
            for c in range(1, q):
                mc = mul[c]
                v0 = add[a0][mc[b0]]
                v1 = add[a1][mc[b1]]
                v2 = add[a2][mc[b2]]
                v3 = add[a3][mc[b3]]
                v4 = add[a4][mc[b4]]
                v5 = add[a5][mc[b5]]
                v6 = add[a6][mc[b6]]
                for s in range(1, q):
                    ms = mul[s]
                    idx = (((((ms[v0] * q + ms[v1]) * q + ms[v2]) * q + ms[v3]) * q + ms[v4]) * q + ms[v5]) * q + ms[v6]
                    sec_all[idx] = 1

    shifts = []
    for p in pts:
        for c in range(1, q):
            mc = mul[c]
            shifts.append((mc[p[0]], mc[p[1]], mc[p[2]], mc[p[3]], mc[p[4]], mc[p[5]], mc[p[6]]))

    uncovered = 0
    if q == 8:
        shift_ints = [
            ((((((s[0] << 3) | s[1]) << 3 | s[2]) << 3 | s[3]) << 3 | s[4]) << 3 | s[5]) << 3 | s[6]
            for s in shifts
        ]
        for lead in range(r):
            base = 1 << (3 * (r - 1 - lead))
            for rem in range(base):
                x = base | rem
                if sec_all[x]:
                    continue
                hit = False
                for si in shift_ints:
                    if sec_all[x ^ si]:
                        hit = True
                        break
                if not hit:
                    uncovered += 1
        return P, uncovered

    # Characteristic p > 2 (q = 7, 9): precompute 3-coord and 2-coord vector addition tables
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

    shift_rows = [
        (add3[(s[0] * q + s[1]) * q + s[2]], add2[s[3] * q + s[4]], add2[s[5] * q + s[6]])
        for s in shifts
    ]
    for lead in range(r):
        base = q ** (r - 1 - lead)
        for rem in range(base):
            x = base + rem
            if sec_all[x]:
                continue
            hi, rem2 = divmod(x, q4)
            mid, lo = divmod(rem2, q2)
            hit = False
            for r_h, r_m, r_l in shift_rows:
                if sec_all[(r_h[hi] * q2 + r_m[mid]) * q2 + r_l[lo]]:
                    hit = True
                    break
            if not hit:
                uncovered += 1
    return P, uncovered


def main():
    parser = argparse.ArgumentParser(description="Verify Release 167 4-general sets and distance-5 codes.")
    parser.add_argument(
        "--exhaustive-quads",
        action="store_true",
        help="Also run direct 4x7 Gaussian elimination across all C(n, 4) quadruples (slower).",
    )
    args = parser.parse_args()

    idx = json.loads((ROOT / "codes" / "index.json").read_text())
    gf_cache = {}
    total_improved = 0

    print("=== Independent Verification of Release 167: PG(6, 7), PG(6, 8), PG(6, 9) 4-General Sets ===")
    for entry in idx["constructions"]:
        data = json.loads((ROOT / entry["file"]).read_text())
        N, q, n, k, r = data["N"], data["q"], data["n"], data["k"], data["r"]
        assert N == 6 and r == 7 and k == n - r and data["d"] == 5
        assert entry["n"] == n and entry["k"] == k and entry["r"] == r

        if q not in gf_cache:
            gf_cache[q] = build_and_verify_gf(q)
        add, sub, mul, inv = gf_cache[q]

        pts = data["points"]
        H = data["parity_check_matrix_H"]
        assert len(pts) == n
        assert len(H) == r and all(len(row) == n for row in H)
        for j in range(n):
            assert [H[row][j] for row in range(r)] == pts[j], "H columns must match points"

        # 1. Full spanning rank
        rk = rank_gf(pts, sub, mul, inv)
        assert rk == r == data["full_rank"]

        # 2. Exact 4-generality via secant-line disjointness (equivalent to all C(n, 4) having rank 4)
        ok4, sec_cnt, bad4 = check_4general_secant(pts, q, add, mul, inv)
        assert ok4, f"4-general secant check FAILED on {entry['key']}: {bad4}"
        expected_sec = math.comb(n, 2) * (q - 1)
        expected_quads = math.comb(n, 4)
        assert sec_cnt == expected_sec == data["secant_points_distinct"] == entry["secant_points_distinct"]
        assert expected_quads == data["quadruples_verified"] == entry["quadruples_verified"]

        if args.exhaustive_quads:
            okq, cntq, badq = check_4general_exhaustive_quads(pts, sub, mul, inv)
            assert okq and cntq == expected_quads, f"Exhaustive quad check FAILED: {badq}"

        # 3. Verify explicit weight-5 codeword in ker(H) (proving d == 5 tightly)
        w5 = data["explicit_weight5_codeword"]
        supp = w5["support_0based"]
        coeffs = w5["coefficients"]
        assert len(supp) == 5 and len(set(supp)) == 5
        assert all(0 <= idx_c < n for idx_c in supp)
        assert all(1 <= cf < q for cf in coeffs)
        for row in range(r):
            acc = 0
            for idx_col, cf in zip(supp, coeffs):
                acc = add[acc][mul[cf][H[row][idx_col]]]
            assert acc == 0, f"Weight-5 codeword syndrome nonzero at row {row}"

        # 4. Verify generator matrix G satisfies G * H^T = 0 and rank(G) = k
        G = compute_nullspace_basis(H, sub, mul, inv)
        assert len(G) == k and rank_gf(G, sub, mul, inv) == k
        for cw in G:
            for row in range(r):
                acc = 0
                for j in range(n):
                    acc = add[acc][mul[cw[j]][H[row][j]]]
                assert acc == 0, "G * H^T != 0"

        # 5. Verify all listed shortened codes have full rank r, d >= 5, and d <= 5 (same weight-5 codeword)
        for sh in data["shortened_codes"]:
            sn = sh["n"]
            assert sh["k"] == sn - r and sh["d"] == 5
            sub_pts = pts[:sn]
            assert rank_gf(sub_pts, sub, mul, inv) == r
            ok_sh, _, bad_sh = check_4general_secant(sub_pts, q, add, mul, inv)
            assert ok_sh, f"Shortened [{sn},{sn - r},5]_{q} failed: {bad_sh}"
            assert max(supp) < sn, f"Weight-5 codeword not contained in shortened prefix [0,{sn})"

        total_improved += 1 + len(data["shortened_codes"])

        # 6. Verify exact completeness across all (q^7 - 1)/(q - 1) points of PG(6, q)
        P, uncov = check_completeness_pg6(q, pts, add, mul)
        assert P == data["projective_space_size"] == entry["projective_space_size"]
        assert uncov == data["uncovered_external_points"] == entry["uncovered_external_points"] == 0
        assert data["is_complete_4general"] is True and entry["is_complete_4general"] is True

        # 7. Fail-closed mutation controls (ALL 3 MUST FAIL)
        # Mutation A: replace last point with canonical(pts[0] + pts[1] + pts[2]) -> forced coplanar 4-tuple
        mut_coplanar = [list(p) for p in pts]
        comb = [add[add[pts[0][c]][pts[1][c]]][pts[2][c]] for c in range(r)]
        mut_coplanar[-1] = list(norm_vec(comb, mul, inv))
        ok_mut_a, _, _ = check_4general_secant(mut_coplanar, q, add, mul, inv)
        assert not ok_mut_a, "Mutation control A (coplanar injection) failed to reject!"

        # Mutation B: duplicate first point onto last slot -> forced duplicate rejection
        mut_dup = [list(p) for p in pts]
        mut_dup[-1] = list(pts[0])
        ok_mut_b, _, _ = check_4general_secant(mut_dup, q, add, mul, inv)
        assert not ok_mut_b, "Mutation control B (duplicate point) failed to reject!"

        # Mutation C: delete last point -> completeness check MUST detect >= 1 uncovered point
        _, uncov_del = check_completeness_pg6(q, pts[:-1], add, mul)
        assert uncov_del >= 1, "Mutation control C (point deletion) failed to detect uncovered point!"

        print(
            f"[PASS] {entry['space']} -> {entry['code_parameters']} ({entry['oa_parameters']}): "
            f"rank={rk}, {sec_cnt:,} disjoint secants (== {expected_quads:,} rank-4 quads), "
            f"explicit w=5 in [0,{max(supp)}], {len(data['shortened_codes'])} shortened d=5 codes, "
            f"complete (0/{P:,} uncovered), 3/3 mutation controls rejected"
        )

    assert total_improved == idx["total_codetables_entries_improved"]
    print(f"ALL VERIFICATIONS PASSED ({total_improved} improved codetables.de entries verified).")


if __name__ == "__main__":
    main()
