#!/usr/bin/env python3
"""Standalone zero-dependency verifier for VerifyHash Release 223:
New Best-Known Linear Codes [34, 24, 7]_5 and [25, 15, 8]_7.

Performs exhaustive zero-symmetry verification of:
1. SHA256SUMS integrity (when present).
2. Matrix dimensions, prime-field entries, full rank of H (rank = r) and G (rank = k = n - r),
   and exact orthogonality G * H^T = 0 (mod q).
3. Exhaustive zero-symmetry proof of d >= 7 (all projective linear combinations of <= 3
   columns of H are nonzero and pairwise distinct) and, for d = 8, exhaustive check that
   no normalized 4-column linear combination lies in the <= 3-column projective span.
4. Exact minimum-distance upper witness: verifies H * c^T = 0 for an explicit weight-d codeword,
   certifying d(C) == d exactly.
5. Exact parity with codes/index.json metadata.
6. Fail-closed mutation control: replacing the last column of H with a linear combination of
   d - 1 earlier columns must be rejected by the exact distance verifier.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent


def load_matrix(path: pathlib.Path, q: int):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        row = [int(x) for x in line.split()]
        for x in row:
            if not (0 <= x < q):
                raise ValueError(f"Entry {x} out of range for GF({q}) in {path}")
        rows.append(row)
    return rows


def gf_inv(q: int):
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if (a * b) % q == 1:
                inv[a] = b
    return inv


def matrix_rank(rows, q: int) -> int:
    inv = gf_inv(q)
    M = [r[:] for r in rows]
    nrows, ncols = len(M), len(M[0])
    rank = 0
    for col in range(ncols):
        piv = None
        for i in range(rank, nrows):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        iv = inv[M[rank][col]]
        M[rank] = [(x * iv) % q for x in M[rank]]
        for i in range(nrows):
            if i != rank and M[i][col] != 0:
                f = M[i][col]
                M[i] = [(M[i][j] - f * M[rank][j]) % q for j in range(ncols)]
        rank += 1
    return rank


def check_min_distance_ge(cols, q: int, r: int, d: int):
    """Exact zero-symmetry meet-in-the-middle check that every <= (d-1) columns are
    linearly independent over GF(q) (supports d = 7 and d = 8)."""
    n = len(cols)
    inv = gf_inv(q)
    add = [[(a + b) % q for b in range(q)] for a in range(q)]
    mul = [[(a * b) % q for b in range(q)] for a in range(q)]

    def canon(v):
        for i in range(r):
            if v[i]:
                iv = inv[v[i]]
                acc = i + 1
                mi = mul[iv]
                for j in range(i + 1, r):
                    acc = acc * q + mi[v[j]]
                return acc
        return 0

    cov3 = set()
    # Weight 1
    for i in range(n):
        c = canon(cols[i])
        if c == 0 or c in cov3:
            return False, f"dependency of weight <= 2 at col {i}"
        cov3.add(c)
    # Weight 2
    for i in range(n):
        vi = cols[i]
        for j in range(i + 1, n):
            vj = cols[j]
            for a in range(1, q):
                ma = mul[a]
                w = [add[vi[t]][ma[vj[t]]] for t in range(r)]
                c = canon(w)
                if c == 0 or c in cov3:
                    return False, f"dependency of weight <= 4 at cols ({i},{j})"
                cov3.add(c)
    # Weight 3
    for i in range(n):
        vi = cols[i]
        for j in range(i + 1, n):
            vj = cols[j]
            for a in range(1, q):
                ma = mul[a]
                vij = [add[vi[t]][ma[vj[t]]] for t in range(r)]
                for k in range(j + 1, n):
                    vk = cols[k]
                    for b in range(1, q):
                        mb = mul[b]
                        w = [add[vij[t]][mb[vk[t]]] for t in range(r)]
                        c = canon(w)
                        if c == 0 or c in cov3:
                            return False, f"dependency of weight <= 6 at cols ({i},{j},{k})"
                        cov3.add(c)

    if d == 7:
        return True, len(cov3)

    if d == 8:
        for i in range(n - 3):
            vi = cols[i]
            for j in range(i + 1, n - 2):
                vj = cols[j]
                for a in range(1, q):
                    ma = mul[a]
                    vij = [add[vi[t]][ma[vj[t]]] for t in range(r)]
                    for k in range(j + 1, n - 1):
                        vk = cols[k]
                        for b in range(1, q):
                            mb = mul[b]
                            vijk = [add[vij[t]][mb[vk[t]]] for t in range(r)]
                            for l in range(k + 1, n):
                                vl = cols[l]
                                for c in range(1, q):
                                    mc = mul[c]
                                    w = [add[vijk[t]][mc[vl[t]]] for t in range(r)]
                                    key = canon(w)
                                    if key == 0 or key in cov3:
                                        return False, f"dependency of weight 7 at cols ({i},{j},{k},{l})"
        return True, len(cov3)

    raise ValueError(f"Unsupported d={d}")


def check_sha256sums():
    sums = ROOT / "SHA256SUMS"
    if not sums.exists():
        print("[SKIP] SHA256SUMS not present")
        return
    checked = 0
    for line in sums.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        expected, rel = line.split(None, 1)
        target = ROOT / rel.strip()
        actual = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"SHA256 mismatch for {rel}: expected {expected}, got {actual}")
        checked += 1
    print(f"[PASS] SHA256SUMS verified ({checked} files)")


def main():
    t_all = time.time()
    check_sha256sums()
    idx = json.loads((ROOT / "codes" / "index.json").read_text(encoding="utf-8"))
    for rec in idx["codes"]:
        t0 = time.time()
        q, n, k, r, d = rec["q"], rec["n"], rec["k"], rec["r"], rec["d"]
        H = load_matrix(ROOT / rec["h_file"], q)
        G = load_matrix(ROOT / rec["g_file"], q)
        assert len(H) == r and all(len(row) == n for row in H), "H shape mismatch"
        assert len(G) == k and all(len(row) == n for row in G), "G shape mismatch"
        assert r + k == n, "r + k != n"
        assert matrix_rank(H, q) == r, "H not full rank"
        assert matrix_rank(G, q) == k, "G not full rank"

        # Check G * H^T = 0
        for g in G:
            for h in H:
                if sum(g[j] * h[j] for j in range(n)) % q != 0:
                    raise AssertionError(f"G * H^T != 0 for {rec['name']}")

        cols = [[H[row][col] for row in range(r)] for col in range(n)]
        h0_cnt = sum(1 for c in cols if c[r - 1] == 0)
        aff_cnt = sum(1 for c in cols if c[r - 1] != 0)
        assert h0_cnt == rec["hyperplane_x_last_eq_0"]
        assert aff_cnt == rec["affine_x_last_ne_0"]

        ok, info = check_min_distance_ge(cols, q, r, d)
        if not ok:
            raise AssertionError(f"Exact distance check failed for {rec['name']}: {info}")
        assert info == rec["cov3_projective_points"], f"cov3 mismatch: {info} vs {rec['cov3_projective_points']}"

        # Verify exact weight-d witness codeword
        witness = rec["min_weight_witness"]
        assert len(witness) == d
        seen = set()
        for col_idx, cf in witness:
            assert 0 <= col_idx < n and 1 <= cf < q and col_idx not in seen
            seen.add(col_idx)
        for row in range(r):
            if sum(cf * H[row][col_idx] for col_idx, cf in witness) % q != 0:
                raise AssertionError(f"Witness codeword does not satisfy H*c^T=0 for {rec['name']}")

        # Fail-closed mutation control: replace last column with sum of first (d - 2) columns
        # creating an explicit weight-(d - 1) linear dependency
        mut_cols = [c[:] for c in cols]
        mut_cols[-1] = [sum(cols[j][t] for j in range(d - 2)) % q for t in range(r)]
        mut_ok, mut_reason = check_min_distance_ge(mut_cols, q, r, d)
        if mut_ok:
            raise AssertionError(f"Mutation control FAILED to reject weight-{d-1} dependency for {rec['name']}")

        print(
            f"[PASS] {rec['name']}: [{n}, {k}, {d}]_{q} | rank(H)={r} rank(G)={k} "
            f"| G*H^T=0 | |cov3|={info} | exact d={d} witness OK | mut(w={d-1})=REJECTED ({time.time()-t0:.2f}s)"
        )

    print(f"\nALL {len(idx['codes'])}/{len(idx['codes'])} LINEAR CODES EXHAUSTIVELY VERIFIED ({time.time()-t_all:.2f}s).")


if __name__ == "__main__":
    main()
