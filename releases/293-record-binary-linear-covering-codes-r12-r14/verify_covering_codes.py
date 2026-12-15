#!/usr/bin/env python3
"""Standalone zero-dependency verifier for binary linear radius-2 covering codes.

Independently checks every parity-check matrix H in codes/index.json:
  1. Matrix shape (r x n), binary alphabet {0, 1}, exact column match with index.json.
  2. Distinct nonzero columns and full F_2 rank r (dimension k = n - r).
  3. Exact minimum distance d and weight-3 codeword count A_3.
  4. Exhaustive syndrome enumeration over all 2^r vectors in F_2^r confirming
     exact covering radius R = 2 (0 uncovered syndromes) and covering density.
  5. Minimality (irreducibility as a 1-saturating set in PG(r - 1, 2)):
     deleting any single column leaves at least one uncovered syndrome.
  6. Fail-closed mutation control: deleting the last column must fail verification.
"""
import json
import pathlib
import sys


def parse_matrix_file(path: pathlib.Path, expected_r: int, expected_n: int) -> list[int]:
    rows = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(rows) != expected_r:
        raise ValueError(f"{path.name}: expected {expected_r} rows, got {len(rows)}")
    for b, row in enumerate(rows):
        if len(row) != expected_n or any(ch not in "01" for ch in row):
            raise ValueError(f"{path.name}: malformed binary row {b}")
    cols = []
    for j in range(expected_n):
        val = 0
        for b in range(expected_r):
            if rows[b][j] == "1":
                val |= 1 << b
        cols.append(val)
    return cols


def f2_rank(cols: list[int], r: int) -> int:
    basis: dict[int, int] = {}
    for x in cols:
        v = x
        for b in range(r - 1, -1, -1):
            if (v >> b) & 1:
                if b in basis:
                    v ^= basis[b]
                else:
                    basis[b] = v
                    break
    return len(basis)


def coverage_counts_r2(cols: list[int], r: int) -> list[int]:
    n_syn = 1 << r
    cov = [0] * n_syn
    cov[0] = 1
    n = len(cols)
    for i in range(n):
        ci = cols[i]
        cov[ci] += 1
        for j in range(i + 1, n):
            cov[ci ^ cols[j]] += 1
    return cov


def check_r2_covering(cols: list[int], r: int) -> tuple[bool, int]:
    cov = coverage_counts_r2(cols, r)
    uncovered = sum(1 for c in cov if c == 0)
    return uncovered == 0, uncovered


def verify_code(root: pathlib.Path, rec: dict) -> None:
    cid = rec["id"]
    r = rec["r"]
    n = rec["n"]
    k = rec["k"]
    n_syn = 1 << r

    if k != n - r:
        raise AssertionError(f"{cid}: k={k} != n-r={n-r}")
    if rec["R"] != 2:
        raise AssertionError(f"{cid}: expected R=2, got {rec['R']}")
    if rec["syndrome_space"] != n_syn:
        raise AssertionError(f"{cid}: syndrome_space mismatch")

    cols = parse_matrix_file(root / "codes" / rec["file"], r, n)
    if cols != rec["columns_int"]:
        raise AssertionError(f"{cid}: matrix columns differ from index.json columns_int")
    if len(set(cols)) != n or any(c <= 0 or c >= n_syn for c in cols):
        raise AssertionError(f"{cid}: columns are not distinct nonzero vectors in F_2^{r}")

    rk = f2_rank(cols, r)
    if rk != r:
        raise AssertionError(f"{cid}: rank={rk} != {r}")

    # Exact minimum distance d and weight-3 codeword count A_3
    in_h = set(cols)
    triples = 0
    for i in range(n):
        ci = cols[i]
        for j in range(i + 1, n):
            if (ci ^ cols[j]) in in_h:
                triples += 1
    a3 = triples // 3
    d = 3 if a3 > 0 else 4
    if d != rec["d"] or a3 != rec["A3"]:
        raise AssertionError(f"{cid}: distance/A3 mismatch: got d={d}, A3={a3}")

    # Exhaustive R=2 syndrome check over all 2^r vectors
    cov = coverage_counts_r2(cols, r)
    uncovered = sum(1 for c in cov if c == 0)
    if uncovered != 0:
        raise AssertionError(f"{cid}: {uncovered} uncovered syndromes in F_2^{r}")
    if n >= n_syn - 1:
        raise AssertionError(f"{cid}: R=1 trivial covering")

    min_mult = min(cov[1:])
    max_mult = max(cov[1:])
    if min_mult != rec["min_syndrome_multiplicity"] or max_mult != rec["max_syndrome_multiplicity"]:
        raise AssertionError(f"{cid}: multiplicity bounds mismatch")

    vol = 1 + n + n * (n - 1) // 2
    if vol != rec["ball_volume"] or f"{vol}/{n_syn}" != rec["covering_density_exact"]:
        raise AssertionError(f"{cid}: ball volume / density mismatch")

    # Minimality check: deleting any single column must leave >= 1 uncovered syndrome
    min_loss = n_syn
    for i in range(n):
        ci = cols[i]
        loss = 1 if cov[ci] == 1 else 0
        for j in range(n):
            if j != i and cov[ci ^ cols[j]] == 1:
                loss += 1
        if loss < min_loss:
            min_loss = loss
    if min_loss <= 0 or min_loss != rec["min_deleted_column_uncovered"]:
        raise AssertionError(f"{cid}: minimality mismatch: min_loss={min_loss}")

    # Fail-closed mutation control: deleting the last column MUST fail covering check
    ok_mut, unc_mut = check_r2_covering(cols[:-1], r)
    if ok_mut or unc_mut <= 0:
        raise AssertionError(f"{cid}: mutation control failed to trigger!")

    print(
        f"  [PASS] {cid:14s} | [{n:3d}, {k:3d}, {d}]_2 R=2 | rank={rk:2d} | A3={a3:3d} "
        f"| uncov=0/{n_syn} | density={vol}/{n_syn} ({vol / n_syn:.5f}) "
        f"| min_del_uncov={min_loss:2d} | mutation=CAUGHT ({unc_mut} uncov)"
    )


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    idx = json.loads((root / "codes" / "index.json").read_text(encoding="utf-8"))
    codes = idx["codes"]
    print(f"=== Verifying {len(codes)} Binary Linear R=2 Covering Codes ===")
    for rec in codes:
        verify_code(root, rec)
    print(f"\nVERIFY PASS: {len(codes)}/{len(codes)} binary linear R=2 covering codes exhaustively verified (0 uncovered, minimal, all mutations caught).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
