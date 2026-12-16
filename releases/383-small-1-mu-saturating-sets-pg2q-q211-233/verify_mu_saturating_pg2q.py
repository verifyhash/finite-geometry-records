#!/usr/bin/env python3
"""Exact verification of (1,mu)-saturating sets in PG(2,q).

A point set S in PG(2,q) is (1,mu)-saturating if every point P of PG(2,q) \\ S
lies on at least mu distinct SECANT lines of S (lines meeting S in >= 2 points).

Reads geometry/sat_pg2q.txt: blocks of the form
  # q=<q> mu=<mu> n=<n>
  <x> <y> <z>        (n lines, homogeneous coordinates over GF(q), q prime)

Prints [VERIFY PASS] and exits 0 only if every block is verified exactly, and
fail-closed mutation tests (deleting a point) all detect a violation.
"""
import sys, os

def norm(v, q):
    x, y, z = v[0] % q, v[1] % q, v[2] % q
    if x: iv = pow(x, q - 2, q); return (1, y * iv % q, z * iv % q)
    if y: iv = pow(y, q - 2, q); return (0, 1, z * iv % q)
    if z: return (0, 0, 1)
    return None

def all_points(q):
    pts = [(1, y, z) for y in range(q) for z in range(q)]
    pts += [(0, 1, z) for z in range(q)]
    pts.append((0, 0, 1))
    return pts

def join(p1, p2, q):
    (x1, y1, z1), (x2, y2, z2) = p1, p2
    return norm((y1 * z2 - z1 * y2, z1 * x2 - x1 * z2, x1 * y2 - y1 * x2), q)

def line_points(L, q):
    """All q+1 points of the line with coefficient triple L=(a,b,c)."""
    a, b, c = L
    out = []
    if c % q:
        ic = pow(c % q, q - 2, q)
        for y in range(q):
            out.append((1, y, (-(a + b * y)) % q * ic % q))
        out.append((0, 1, (-b) % q * ic % q))
    elif b % q:
        y = (-a) % q * pow(b % q, q - 2, q) % q
        for z in range(q):
            out.append((1, y, z))
        out.append((0, 0, 1))
    else:
        for z in range(q):
            out.append((0, 1, z))
        out.append((0, 0, 1))
    return out

def min_cover(S, q):
    """Return min over P not in S of #distinct secant lines of S through P."""
    Sset = set(S)
    secants = set()
    n = len(S)
    for i in range(n):
        for j in range(i + 1, n):
            secants.add(join(S[i], S[j], q))
    cov = {}
    for L in secants:
        for P in line_points(L, q):
            cov[P] = cov.get(P, 0) + 1
    worst = None
    for P in all_points(q):
        if P in Sset:
            continue
        c = cov.get(P, 0)
        if worst is None or c < worst:
            worst = c
    return worst

def is_prime(m):
    if m < 2: return False
    d = 2
    while d * d <= m:
        if m % d == 0: return False
        d += 1
    return True

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, 'geometry', 'sat_pg2q.txt')
    blocks = []
    cur = None
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            if line.startswith('#'):
                if 'q=' in line and 'mu=' in line:
                    d = dict(t.split('=') for t in line[1:].split() if '=' in t)
                    cur = (int(d['q']), int(d['mu']), int(d['n']), [])
                    blocks.append(cur)
                continue
            a, b, c = (int(t) for t in line.split())
            cur[3].append((a, b, c))
    if not blocks:
        print('no blocks'); return 1
    ok = True
    for (q, mu, n, pts) in blocks:
        if not is_prime(q):
            print('FAIL: q=%d not prime (verifier supports prime q)' % q); return 1
        if len(pts) != n:
            print('FAIL q=%d mu=%d: n mismatch %d vs %d' % (q, mu, len(pts), n)); return 1
        S = [norm(p, q) for p in pts]
        if None in S or len(set(S)) != n:
            print('FAIL q=%d mu=%d: bad/duplicate points' % (q, mu)); return 1
        w = min_cover(S, q)
        if w < mu:
            print('FAIL q=%d mu=%d: min coverage %d < %d' % (q, mu, w, mu)); ok = False
        else:
            print('OK q=%-4d mu=%d n=%-4d min_secant_cover=%d (>= mu)' % (q, mu, n, w))
    if not ok:
        return 1
    # fail-closed mutation tests: deleting any single point of the smallest block
    # must break mu-fold saturation (the sets are pruned to be removal-critical).
    q, mu, n, pts = min(blocks, key=lambda b: (b[0], b[1]))
    S = [norm(p, q) for p in pts]
    broke = 0
    for i in range(len(S)):
        T = S[:i] + S[i + 1:]
        if min_cover(T, q) < mu:
            broke += 1
    if broke != len(S):
        print('MUTATION TEST FAIL: only %d/%d deletions break saturation' % (broke, len(S)))
        return 1
    print('mutation test: all %d single-point deletions of the q=%d mu=%d set break '
          'mu-fold saturation (set is removal-critical)' % (len(S), q, mu))
    # fail-closed sanity: an obviously too-small set must be rejected
    if min_cover(S[:3], q) >= mu:
        print('MUTATION TEST FAIL: 3-point set accepted'); return 1
    print('[VERIFY PASS]')
    return 0

if __name__ == '__main__':
    sys.exit(main())
