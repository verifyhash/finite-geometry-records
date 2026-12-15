#!/usr/bin/env python3
"""Verifier for a(25) = 33 (OEIS A234349). Python 3.10+ standard library only.

Points (i, j, k), i, j, k >= 0, i + j + k = n - 1. Three points are collinear iff the integer
cross product of their differences in (i, j) vanishes.

1. Lower bound: the 33 points in sets/n25_k33.txt are checked directly (all triples).
2. Upper bound: let n = 3r + 1, T = 2r + 1. Equal i means a common grid line, so each value of i
   (likewise j, k) occurs at most twice. 2T points therefore have each coordinate sum
   >= 2(0 + ... + T-1) = T(T-1), and the three sums total 2T(n-1) = 3T(T-1). Equality holds, so
   each of the 3T lines i = v, j = v, k = v (0 <= v < T) carries exactly two points and no
   coordinate exceeds T - 1 = 2r. The points left form a regular hexagon with the six sides
   i, j, k = 0, 2r (r + 1 points each). Its 12 symmetries permute the 3T lines and preserve
   collinearity. Each side carries exactly two points; call the unordered pair of their positions
   0 <= a < b <= r, up to reversal (a, b) -> (r-b, r-a), the type of the side. Some side has the
   smallest type (types are ordered lexicographically by the representative with a + b <= r);
   a symmetry moves it to i = 0 with the representative itself. So it suffices to run over all
   types t, put the pair t on i = 0, and demand that every other side has type >= t.
   The exhaustive case analysis finds no set for n = 25, T = 17: 34 points are impossible.
   The same code is run first for n = 4, 7, 10, 13, 16, 22, where the answers are known, and for
   n <= 16 the orbits of the sets found are expanded and compared with a plain search that uses
   no symmetry.

Usage: python3 verify_triangular_no_three_in_line.py    (3 worker processes, several minutes)"""
import os, sys, time
from itertools import combinations
from multiprocessing import Pool

N, K = 25, 33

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

def types(r):
    return [(a, b) for a in range(r+1) for b in range(a+1, r+1) if a + b <= r]

class Grid:
    def __init__(self, n):
        assert n % 3 == 1
        self.n, self.r = n, (n - 1)//3
        r = self.r
        T = self.T = 2*r + 1
        self.P = [(i, j, n-1-i-j) for i in range(T) for j in range(T) if 0 <= n-1-i-j < T]
        self.ix = {p: t for t, p in enumerate(self.P)}
        # lines ordered from the middle outwards (only the order of the case analysis depends on it)
        order = sorted(((d, v) for d in range(3) for v in range(T)), key=lambda x: abs(x[1] - r))
        self.lines = [sum(1 << t for t, p in enumerate(self.P) if p[d] == v) for d, v in order]
        # through[p][q]: all points on the line pq (p and q included)
        self.through = []
        for p in self.P:
            row = []
            for q in self.P:
                dx, dy = q[0]-p[0], q[1]-p[1]
                row.append(sum(1 << t for t, z in enumerate(self.P)
                               if dx*(z[1]-p[1]) == dy*(z[0]-p[0])) if p != q else 0)
            self.through.append(row)

    def low_partners(self, t):
        """For each point p: the points q on a common hexagon side such that {p, q} has type < t."""
        r = self.r
        out = [0]*len(self.P)
        for d in range(3):
            for e in (0, 2*r):
                side = sorted((p for p in self.P if p[d] == e), key=lambda p: p[(d+1) % 3])
                assert len(side) == r + 1
                for a, b in combinations(range(r + 1), 2):
                    if min((a, b), (r-b, r-a)) < t:
                        x, y = self.ix[side[a]], self.ix[side[b]]
                        out[x] |= 1 << y
                        out[y] |= 1 << x
        return out

    def start(self, t):
        side = sorted((p for p in self.P if p[0] == 0), key=lambda p: p[1])
        return [self.ix[side[t[0]]], self.ix[side[t[1]]]]

    def complete(self, t, part=None):
        """All sets with exactly two points on each of the 3T lines, the pair t on i = 0 and no
        side of type < t. With part = (m, s) only every m-th subcase of depth 4 is followed.
        t = None: no start and no side condition (plain search)."""
        through, low = self.through, self.low_partners(t) if t else [0]*len(self.P)
        sols, nodes, sub = [], 0, 0
        def rec(free, chosen, todo):
            # todo: list of (mask, need) for the lines that are not finished
            nonlocal nodes, sub
            if part and len(chosen) == 4:
                sub += 1
                if sub % part[0] != part[1]:
                    return
            nodes += 1
            if not todo:
                sols.append(chosen)
                return
            best = 1 << 30
            for m, r in todo:
                c = (free & m).bit_count() - r
                if c < best:
                    if c < 0:
                        return
                    best, bm, br = c, m, r
            while True:
                cand = free & bm
                if cand.bit_count() < br:
                    return
                one = cand & -cand
                free ^= one               # later branches: this point is not used
                p = one.bit_length() - 1
                f, row = free & ~low[p], through[p]
                for q in chosen:
                    f &= ~row[q]
                nt = []
                for x in todo:
                    if x[0] & one:
                        if x[1] == 2:
                            nt.append((x[0], 1))
                    else:
                        nt.append(x)
                rec(f, chosen + [p], nt)
        free, todo, chosen = (1 << len(self.P)) - 1, [(m, 2) for m in self.lines], []
        if t:
            chosen = self.start(t)
            a, b = chosen
            free &= ~(1 << a | 1 << b | through[a][b] | low[a] | low[b])
            todo = [(m, 2 - (m >> a & 1) - (m >> b & 1)) for m in self.lines]
            todo = [x for x in todo if x[1]]
        rec(free, chosen, todo)
        return sols, nodes

    def orbit(self, pts):
        r = self.r
        out = set()
        for g in ((0,1,2), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (2,1,0)):
            im = [tuple(p[s] for s in g) for p in pts]
            out.add(frozenset(im))
            out.add(frozenset(tuple(2*r - x for x in p) for p in im))
        return out

G = None
def init(n):
    global G
    G = Grid(n)

def job(a):
    sols, nodes = G.complete(*a)
    sets = []
    for x in sols:
        pts = [G.P[t] for t in x]
        assert len(pts) == 2*G.T and check([p[:2] for p in pts], G.n) is None
        sets.append(pts)
    return sets, nodes

def tight(n, split):
    """Every set of 2T points on side n with no three collinear, up to the 12 symmetries."""
    g = Grid(n)
    jobs = [(t, (split, s)) for t in types(g.r) for s in range(split)]
    found, nodes, done, t0 = set(), 0, 0, time.time()
    with Pool(3, init, (n,)) as pool:
        for sets, c in pool.imap_unordered(job, jobs):
            nodes += c
            done += 1
            for x in sets:
                found |= g.orbit(x)
            if done % 200 == 0:
                print("  n = %d: %d of %d jobs, %d s" % (n, done, len(jobs), time.time() - t0),
                      file=sys.stderr, flush=True)
    assert done == len(jobs)
    print("n = %d: sets of %d points with no three collinear: %d (%d cases)"
          % (n, 2*g.T, len(found), nodes), flush=True)
    return found

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "sets", "n25_k33.txt")) as f:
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
    # controls: a(4)=6, a(7)=10, a(16)=22 attain 2T; a(10)=13, a(13)=17, a(22)=29 do not
    for n, attained in ((4, True), (7, True), (10, False), (13, False), (16, True)):
        found = tight(n, 1)
        g = Grid(n)
        plain = {frozenset(g.P[t] for t in x) for x in g.complete(None)[0]}
        assert found == plain and (len(found) > 0) == attained, n
    assert not tight(22, 20)
    assert not tight(N, 60)
    print("no 34-point set exists for n = 25, so a(25) = 33")
    print("[VERIFY PASS]")

if __name__ == "__main__":
    if sys.flags.optimize:
        sys.exit("run without -O")
    main()
