#!/usr/bin/env python3
"""Exhaustive verifier: point sets (i, j) on the side-n triangular grid
{(i, j) : i >= 0, j >= 0, i + j <= n - 1} (lattice coordinates) with no three
collinear. Collinearity of a, b, c is the vanishing of the integer cross product
(b - a) x (c - a) in lattice coordinates."""
import os, re, sys
from itertools import combinations

PRIOR = 28  # largest value listed in OEIS A234349 (a(21) = 28; no a(n) listed for n >= 22)

def check(pts, n):
    if len(set(pts)) != len(pts):
        return "duplicate point"
    for i, j in pts:
        if not (i >= 0 and j >= 0 and i + j <= n - 1):
            return "point outside triangle: %r" % ((i, j),)
    for a, b, c in combinations(pts, 3):
        if (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0:
            return "collinear triple %r %r %r" % (a, b, c)
    return None

def f(k):
    return sum(t // 2 for t in range(k))

def upper_bound(n):
    # each of the coordinates i, j, n-1-i-j takes each value at most twice (equal value = common
    # grid line), so each coordinate sum is >= f(k); the three sums add up to k(n-1).
    return max(k for k in range(1, 3*n) if 3*f(k) <= k*(n - 1))

def mutations(pts, n):
    a, b = pts[0], pts[1]
    d0, d1 = b[0]-a[0], b[1]-a[1]
    moved = None
    for t in range(-2*n, 2*n + 1):
        q = (a[0] + t*d0, a[1] + t*d1)
        if t not in (0, 1) and q[0] >= 0 and q[1] >= 0 and q[0] + q[1] <= n - 1 and q not in pts:
            moved = q; break
    assert moved is not None
    m1 = pts[0:2] + [moved] + pts[3:]  # replace pts[2] by a point on line(pts[0], pts[1])
    m2 = pts[:-1] + [pts[0]]
    m3 = pts[:-1] + [(n, 0)]
    return (("collinear move", m1), ("duplicate", m2), ("outside", m3))

def main():
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sets")
    files = sorted(x for x in os.listdir(here) if re.match(r"n\d+_k\d+\.txt$", x))
    assert files, "no data files"
    for fn in files:
        n, k = map(int, re.findall(r"\d+", fn))
        pts = []
        with open(os.path.join(here, fn)) as fh:
            for line in fh:
                if line.strip():
                    i, j = map(int, line.split())
                    pts.append((i, j))
        assert len(pts) == k, (fn, len(pts))
        err = check(pts, n)
        assert err is None, (fn, err)
        assert k > PRIOR, (fn, k)
        ub = upper_bound(n)
        assert k <= ub, (fn, k, ub)
        print("n = %d: %d points, all %d triples non-collinear; %d <= a(%d) <= %d%s"
              % (n, k, k*(k-1)*(k-2)//6, k, n, ub, "  (exact)" if k == ub else ""))
        for name, m in mutations(pts, n):
            e = check(m, n)
            assert e is not None, (fn, name)
            print("  mutation rejected (%s): %s" % (name, e))
    print("[VERIFY PASS]")

if __name__ == "__main__":
    sys.exit(main())
