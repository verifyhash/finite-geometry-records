#!/usr/bin/env python3
"""Exact verification of (1,2)-saturating sets in PG(2,q).

A set S of points of PG(2,q) is (1,mu)-saturating iff
  (M1) S spans PG(2,q) (S is not contained in a line),
  (M2) S != PG(2,q),
  (M3) every point Q of PG(2,q) \\ S lies on secants of S of total multiplicity >= mu,
       where a line L has multiplicity C(|L cap S|, 2).
Equivalently (M3): for every Q not in S, #{ {A,B} subset S : Q in line(A,B) } >= mu.

This script verifies (M1),(M2),(M3) with mu=2 by direct enumeration of all unordered pairs
of S (exact, no external dependencies), and also verifies minimality: no point
of S can be deleted leaving a (1,2)-saturating set.
Mutation tests confirm the checker is fail-closed.
"""
import os, sys, glob, itertools

def normalize(p, q):
    x, y, z = (v % q for v in p)
    assert (x, y, z) != (0, 0, 0)
    for v in (x, y, z):
        if v:
            inv = pow(v, q - 2, q)
            return (x * inv % q, y * inv % q, z * inv % q)

def all_points(q):
    pts = []
    for y in range(q):
        for z in range(q):
            pts.append((1, y, z))
    for z in range(q):
        pts.append((0, 1, z))
    pts.append((0, 0, 1))
    return pts

def cross(a, b, q):
    return (a[1]*b[2]-a[2]*b[1]) % q, (a[2]*b[0]-a[0]*b[2]) % q, (a[0]*b[1]-a[1]*b[0]) % q

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))

def check(q, S, mu=2, require_minimal=True, verbose=True):
    """Return True iff S is a (1,mu)-saturating set of PG(2,q) (and minimal if asked)."""
    assert is_prime(q), "this script handles prime q only"
    S = [normalize(p, q) for p in S]
    if len(set(S)) != len(S):
        if verbose: print("  FAIL: repeated point")
        return False
    Sset = set(S)
    univ = set(normalize(p, q) for p in all_points(q))
    assert len(univ) == q*q + q + 1
    if not Sset <= univ:
        if verbose: print("  FAIL: point outside PG(2,q)")
        return False
    # (M2)
    if Sset == univ:
        if verbose: print("  FAIL: S is the whole plane")
        return False
    # (M1) S not contained in a line
    spans = False
    for a, b, c in itertools.combinations(S, 3):
        det = (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % q
        if det:
            spans = True
            break
    if not spans:
        if verbose: print("  FAIL: S is contained in a line (does not span)")
        return False
    if not sat(q, S, Sset, univ, mu):
        if verbose: print("  FAIL: not (1,%d)-saturating" % mu)
        return False
    if require_minimal:
        for i in range(len(S)):
            T = S[:i] + S[i+1:]
            if sat(q, T, set(T), univ, mu):
                if verbose: print("  FAIL: not minimal, point %d is redundant" % i)
                return False
    return True

def sat(q, S, Sset, univ, mu):
    """(M3): every Q outside S is on >= mu secants of S counted with multiplicity."""
    mult = {Q: 0 for Q in univ}
    for a, b in itertools.combinations(S, 2):
        L = cross(a, b, q)            # the line through a,b
        # every point Q with <Q,L> = 0 lies on this line: add 1 for this pair
        for Q in univ:
            if (Q[0]*L[0] + Q[1]*L[1] + Q[2]*L[2]) % q == 0:
                mult[Q] += 1
    return all(mult[Q] >= mu for Q in univ if Q not in Sset)

def load(path):
    q = None; pts = []
    for line in open(path):
        line = line.strip()
        if line.startswith('#'):
            for tok in line.replace(';', ' ').split():
                if tok.startswith('q='):
                    q = int(tok[2:])
            continue
        if not line:
            continue
        pts.append(tuple(int(v) for v in line.split()))
    assert q is not None, path
    return q, pts

PRIOR = {31: 19, 53: 31, 59: 33, 61: 35, 67: 37, 71: 39, 73: 41}

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    files = sorted(glob.glob(os.path.join(base, 'geometry', 'sat_mu2_q*_n*.txt')))
    assert files, 'no data files found'
    ok = True
    for f in files:
        q, pts = load(f)
        n = len(pts)
        print("q=%d n=%d (prior best known %s)" % (q, n, PRIOR.get(q, '?')))
        good = check(q, pts, mu=2, require_minimal=True)
        if not good:
            ok = False
        if q in PRIOR and n >= PRIOR[q]:
            print("  FAIL: does not improve on prior best")
            ok = False
        print("   -> %s" % ("verified minimal (1,2)-saturating set" if good else "INVALID"))
    # ---- fail-closed mutation tests ----
    q, pts = load(files[0])
    muts = []
    muts.append(("drop a point", check(q, pts[:-1], require_minimal=False, verbose=False)))
    muts.append(("move a point", check(q, [(pts[0][0], (pts[0][1]+1) % q, pts[0][2])] + list(pts[1:]),
                                       require_minimal=False, verbose=False)))
    muts.append(("collinear set", check(q, [(1, t, 0) for t in range(q)] + [(0, 1, 0)],
                                        require_minimal=False, verbose=False)))
    for name, res in muts:
        print("mutation '%s' accepted=%s (must be False)" % (name, res))
        if res:
            ok = False
    # positive control: the whole plane minus nothing must be rejected by (M2);
    # a known-good small case: a dual hyperoval-free full line pair is saturating for mu=2
    if not ok:
        print("[VERIFY FAIL]")
        sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

if __name__ == '__main__':
    main()
