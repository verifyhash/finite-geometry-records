#!/usr/bin/env python3
"""Verifier for a(22) = 29 (OEIS A234349). Python 3.10+ standard library only.

Points (i, j, k), i, j, k >= 0, i + j + k = n - 1. Three points are collinear iff the integer
cross product of their differences in (i, j) vanishes.

1. Lower bound: the 29 points in sets/n22_k29.txt are checked directly (all triples).
2. Upper bound: let n = 3r + 1, T = 2r + 1. Equal i means a common grid line, so each value of i
   (likewise j, k) occurs at most twice. 2T points therefore have each coordinate sum
   >= 2(0 + ... + T-1) = T(T-1), and the three sums total 2T(n-1) = 3T(T-1). Equality holds, so
   each of the 3T lines i = v, j = v, k = v (0 <= v < T) carries exactly two points and no
   coordinate exceeds T - 1. An exhaustive case analysis over such sets finds none for n = 22,
   T = 15, so 30 points are impossible; hence also any larger number.
   The same code is run first for n = 4, 7, 10, 13, 16, where the answers are known.

Usage: python3 verify_triangular_no_three_in_line.py      (3 worker processes, several minutes)"""
import os, sys
from itertools import combinations
from multiprocessing import Pool

N, K = 22, 29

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

class Grid:
    def __init__(self, n):
        assert n % 3 == 1
        self.n, self.T = n, 2*((n - 1)//3) + 1
        T = self.T
        self.P = [(i, j, n-1-i-j) for i in range(T) for j in range(T) if 0 <= n-1-i-j < T]
        self.ix = {p: t for t, p in enumerate(self.P)}
        self.line = [sum(1 << t for t, p in enumerate(self.P) if p[d] == v)
                     for d in range(3) for v in range(T)]
        self.on = [tuple(d*T + p[d] for d in range(3)) for p in self.P]
        # through[p][q]: all points on the line pq (p and q included)
        self.through = []
        for p in self.P:
            row = []
            for q in self.P:
                dx, dy = q[0]-p[0], q[1]-p[1]
                row.append(sum(1 << t for t, z in enumerate(self.P)
                               if dx*(z[1]-p[1]) == dy*(z[0]-p[0])) if p != q else 0)
            self.through.append(row)

    def starts(self):
        """Choices of the two points on each of the lines i=0, j=0, k=0, one representative per
        class under the 6 coordinate permutations, with class size."""
        sides = [list(combinations([p for p in self.P if p[d] == 0], 2)) for d in range(3)]
        perms = [(0,1,2), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)]
        out = []
        for a in sides[0]:
            for b in sides[1]:
                for c in sides[2]:
                    six = tuple(sorted(a + b + c))
                    ims = {tuple(sorted(tuple(p[s] for s in g) for p in six)) for g in perms}
                    if six == min(ims) and check([p[:2] for p in six], self.n) is None:
                        out.append(([self.ix[p] for p in six], len(ims)))
        return out

    def complete(self, start):
        """All completions of the start to sets with exactly two points on each of the 3T lines."""
        free, need, sols, nodes = (1 << len(self.P)) - 1, [2]*(3*self.T), [], 0
        through, on, line = self.through, self.on, self.line
        for a, b in combinations(start, 2):
            free &= ~through[a][b]
        for p in start:
            for l in on[p]:
                need[l] -= 1
        def rec(free, chosen, todo):
            # todo: list of (mask, need) for unfinished lines
            nonlocal nodes
            nodes += 1
            if not todo:
                sols.append(chosen); return
            best = 1 << 30
            for m, r in todo:
                c = (free & m).bit_count()
                if r == 2:
                    c = c*(c - 1) >> 1
                if c < best:
                    if c == 0:
                        return
                    best, bm, br = c, m, r
            while True:
                cand = free & bm
                if cand.bit_count() < br:
                    return
                low = cand & -cand
                free ^= low               # later branches: this point is not used
                p = low.bit_length() - 1
                f, row = free, through[p]
                for q in chosen:
                    f &= ~row[q]
                nt = []
                for m, r in todo:
                    if m & low:
                        r -= 1
                        if not r:
                            continue
                    nt.append((m, r))
                rec(f, chosen + [p], nt)
        todo = [(line[l], need[l]) for l in range(3*self.T) if need[l]]
        rec(free, list(start), todo)
        return sols, nodes

G = None
def init(n):
    global G
    G = Grid(n)

def job(s):
    sols, nodes = G.complete(s[0])
    for x in sols:
        pts = [G.P[t][:2] for t in x]
        assert len(pts) == 2*G.T and check(pts, G.n) is None
    return len(sols)*s[1], nodes

def tight(n, workers=3, part=None):
    starts = Grid(n).starts()
    if part:
        starts = starts[part[1]::part[0]]
    with Pool(workers, init, (n,)) as pool:
        tot = nodes = done = 0
        for s, c in pool.imap_unordered(job, starts, 4):
            tot += s; nodes += c; done += 1
    assert done == len(starts)
    print("n = %d: sets of %d points with no three collinear: %d (%d starts, %d cases)"
          % (n, 2*(2*((n-1)//3)+1), tot, len(starts), nodes), flush=True)
    return tot

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "sets", "n22_k29.txt")) as f:
        pts = [tuple(map(int, l.split())) for l in f if l.strip()]
    err = check(pts, N)
    assert err is None, err
    assert len(pts) == K
    print("lower bound: %d points on side %d, no three collinear" % (K, N))
    a, b = pts[0], pts[1]
    moved = next(q for q in ((a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])) for t in range(-2*N, 2*N+1))
                 if q not in pts and q[0] >= 0 and q[1] >= 0 and q[0]+q[1] <= N-1)
    for name, m in (("collinear move", pts[:2] + [moved] + pts[3:]),
                    ("duplicate", pts[:-1] + [pts[0]]), ("outside", pts[:-1] + [(N, 0)])):
        e = check(m, N)
        assert e is not None, name
        print("mutation rejected (%s): %s" % (name, e))
    # controls: a(4)=6, a(7)=10, a(16)=22 attain 2T (so sets must be found); a(10)=13, a(13)=17 do not
    for n, attained in ((4, True), (7, True), (10, False), (13, False), (16, True)):
        assert (tight(n) > 0) == attained, n
    assert tight(N) == 0
    print("no 30-point set exists for n = 22, so a(22) = 29")
    print("[VERIFY PASS]")

if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("run without -O")
    main()
