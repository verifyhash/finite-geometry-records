#!/usr/bin/env python3
"""Exact verifier for minimal (1,mu)-saturating sets in PG(2,q), q prime, mu in {3,4}.

For each geometry/sat_mu<mu>_q<q>_n<n>.txt the script checks over GF(q):
  (P1) the n rows are distinct, normalized, nonzero homogeneous coordinate triples
  (P2) S spans PG(2,q): not all points of S are collinear
  (P3) mu-fold saturation: every point Q of PG(2,q) \\ S satisfies
         sum_{L : Q in L} C(|L cap S|, 2) >= mu
       (equivalently: at least mu unordered pairs of points of S have their
        joining line passing through Q)
  (P4) minimality: for every P in S, the set S \\ {P} fails (P2) or (P3)
  (P5) |S| equals the n in the file name and the value in TABLE below
Prints [VERIFY PASS] and exits 0 only if all checks pass for all 50 files.
Zero dependencies (standard library only).
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
GEO = os.path.join(HERE, "geometry")

# (mu, q) -> claimed n
TABLE = {
 (3,13):12,(3,17):13,(3,19):14,(3,23):16,(3,29):19,(3,31):20,(3,37):22,(3,41):23,
 (3,43):24,(3,47):25,(3,53):27,(3,59):29,(3,61):30,(3,67):31,(3,71):33,(3,73):33,
 (3,79):35,(3,83):36,(3,89):38,(3,97):40,(3,101):41,(3,103):41,(3,107):42,(3,109):43,(3,113):44,
 (4,13):13,(4,17):15,(4,19):16,(4,23):18,(4,29):21,(4,31):21,(4,37):24,(4,41):26,
 (4,43):26,(4,47):28,(4,53):30,(4,59):32,(4,61):33,(4,67):34,(4,71):36,(4,73):36,
 (4,79):38,(4,83):39,(4,89):41,(4,97):43,(4,101):44,(4,103):45,(4,107):46,(4,109):46,(4,113):47,
}


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def build(q):
    """Point set and full incidence structure of PG(2,q), q prime (self-dual indexing)."""
    inv = [0] * q
    for a in range(1, q):
        for b in range(1, q):
            if a * b % q == 1:
                inv[a] = b
                break

    def nrm(t):
        for x in t:
            if x % q:
                iv = inv[x % q]
                return tuple((c * iv) % q for c in t)
        return None

    pts = []
    for a0 in range(q):
        for a1 in range(q):
            for a2 in range(q):
                t = (a0, a1, a2)
                if t == (0, 0, 0):
                    continue
                if nrm(t) == t:
                    pts.append(t)
    assert len(pts) == q * q + q + 1, (q, len(pts))
    pidx = {p: i for i, p in enumerate(pts)}
    v = len(pts)

    def pencil(T):
        """The q+1 normalized triples X with X.T = 0 over GF(q)."""
        k = 0
        while T[k] == 0:
            k += 1
        basis = []
        for j in range(3):
            if j == k:
                continue
            c = [0, 0, 0]
            c[j] = T[k] % q
            c[k] = (-T[j]) % q
            basis.append(tuple(c))
        b1, b2 = basis
        out = []
        for t in range(q):
            out.append(nrm(tuple((b1[r] + t * b2[r]) % q for r in range(3))))
        out.append(nrm(b2))
        assert len(set(out)) == q + 1
        for X in out:
            assert (X[0] * T[0] + X[1] * T[1] + X[2] * T[2]) % q == 0
        return out

    lines_thru = []
    for P in pts:
        lines_thru.append([pidx[X] for X in pencil(P)])
    pts_on_line = []
    for L in pts:
        pts_on_line.append([pidx[X] for X in pencil(L)])
    # cross-check incidence symmetry
    for pi in range(0, v, max(1, v // 50)):
        for li in lines_thru[pi]:
            assert pi in pts_on_line[li]
    return pts, pidx, lines_thru, pts_on_line


def check_set(mu, S, lines_thru, pts_on_line, v):
    """S = list of point indices. Returns (spans, saturates)."""
    inS = bytearray(v)
    for p in S:
        inS[p] = 1
    cnt = {}
    for p in S:
        for L in lines_thru[p]:
            cnt[L] = cnt.get(L, 0) + 1
    spans = all(c < len(S) for c in cnt.values())
    cov = [0] * v
    for L, c in cnt.items():
        if c >= 2:
            w = c * (c - 1) // 2
            for Q in pts_on_line[L]:
                cov[Q] += w
    for Q in range(v):
        if not inS[Q] and cov[Q] < mu:
            return spans, False
    return spans, True


def main():
    files = sorted(os.listdir(GEO))
    seen = set()
    cache = {}
    for fn in files:
        m = re.fullmatch(r"sat_mu(\d+)_q(\d+)_n(\d+)\.txt", fn)
        if not m:
            print("BAD FILE NAME", fn)
            return 1
        mu, q, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if not is_prime(q):
            print("NOT PRIME", q)
            return 1
        if TABLE.get((mu, q)) != n:
            print("TABLE MISMATCH", fn)
            return 1
        rows = []
        with open(os.path.join(GEO, fn)) as fh:
            for line in fh:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                t = tuple(int(x) for x in line.split())
                if len(t) != 3:
                    print("BAD ROW", fn, line)
                    return 1
                rows.append(t)
        if len(rows) != n:
            print("WRONG COUNT", fn, len(rows))
            return 1
        if len(set(rows)) != n:
            print("DUPLICATE POINTS", fn)
            return 1
        if q not in cache:
            cache[q] = build(q)
        pts, pidx, lines_thru, pts_on_line = cache[q]
        v = len(pts)
        S = []
        for t in rows:
            if any(x < 0 or x >= q for x in t):
                print("COORD RANGE", fn, t)
                return 1
            if t not in pidx:
                print("NOT NORMALIZED OR ZERO", fn, t)
                return 1
            S.append(pidx[t])
        spans, sat = check_set(mu, S, lines_thru, pts_on_line, v)
        if not spans:
            print("NOT SPANNING", fn)
            return 1
        if not sat:
            print("NOT MU-SATURATING", fn)
            return 1
        for i in range(len(S)):
            T = S[:i] + S[i + 1:]
            sp2, sa2 = check_set(mu, T, lines_thru, pts_on_line, v)
            if sp2 and sa2:
                print("NOT MINIMAL", fn, "removable point", rows[i])
                return 1
        seen.add((mu, q))
        print("  ok  mu=%d q=%-4d n=%d" % (mu, q, n))
    if seen != set(TABLE):
        print("MISSING CELLS", sorted(set(TABLE) - seen))
        return 1
    print("[VERIFY PASS]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
