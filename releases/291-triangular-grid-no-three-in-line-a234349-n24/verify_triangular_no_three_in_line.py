#!/usr/bin/env python3
"""Exhaustive verifier: points (i, j) of the side-n triangular grid
{(i, j) : i >= 0, j >= 0, i + j <= n - 1} (barycentric/lattice coordinates),
no three collinear. Collinearity of a, b, c in the triangular lattice is the
vanishing of the integer cross product (b - a) x (c - a) in lattice coordinates."""
import os, sys
from itertools import combinations

N, PRIOR = 24, 28  # side n; largest count previously known anywhere in A234349 is a(21) = 28 (no a(22..24) listed)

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

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    pts = []
    with open(os.path.join(here, "sets", "n24_k32.txt")) as f:
        for line in f:
            if line.strip():
                i, j = map(int, line.split())
                pts.append((i, j))
    err = check(pts, N)
    assert err is None, err
    assert len(pts) > PRIOR, len(pts)
    print("n = %d: %d points, all C(%d,3) = %d triples non-collinear"
          % (N, len(pts), len(pts), len(pts)*(len(pts)-1)*(len(pts)-2)//6))
    # upper bound: coordinate i (likewise j and n-1-i-j) takes each value at most twice
    # (equal coordinate = common grid line), so each coordinate sum is >= f(k), the sum of the
    # k smallest entries of 0,0,1,1,2,2,...; the three sums add up to k(n-1).
    def f(k):
        return sum(t // 2 for t in range(k))
    ub = max(k for k in range(1, 3*N) if 3*f(k) <= k*(N - 1))
    assert ub == len(pts), (ub, len(pts))
    print("upper bound: 3 f(k) <= k (n-1) forces k <= %d; attained, so a(%d) = %d" % (ub, N, ub))
    # fail-closed mutation tests
    a, b = pts[0], pts[1]
    d0, d1 = b[0]-a[0], b[1]-a[1]
    moved = None
    for t in range(-2*N, 2*N + 1):
        q = (a[0] + t*d0, a[1] + t*d1)
        if t not in (0, 1) and q[0] >= 0 and q[1] >= 0 and q[0] + q[1] <= N - 1 and q not in pts:
            moved = q; break
    assert moved is not None
    m1 = [moved] + pts[1:2] + pts[0:1] + pts[3:]  # replace pts[2] by a point on line(pts[0], pts[1])
    m2 = pts[:-1] + [pts[0]]
    m3 = pts[:-1] + [(N, 0)]
    for name, m in (("collinear move", m1), ("duplicate", m2), ("outside", m3)):
        e = check(m, N)
        assert e is not None, name
        print("mutation rejected (%s): %s" % (name, e))
    print("[VERIFY PASS]")

if __name__ == "__main__":
    sys.exit(main())
