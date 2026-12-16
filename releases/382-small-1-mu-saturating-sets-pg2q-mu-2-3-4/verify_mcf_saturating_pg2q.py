#!/usr/bin/env python3
"""Exact verification of small (1,mu)-saturating n-sets in PG(2,q), q prime, mu=2,3,4.

Definition (Bartoli-Davydov-Giulietti-Marcugini-Pambianco, arXiv:1506.00392, Sect. 3):
S subset of PG(2,q) is (1,mu)-saturating iff
  (M1) S spans PG(2,q);
  (M2) S is not all of PG(2,q);
  (M3) for every point Q not in S,  sum_{lines L through Q} C(|L cap S|, 2) >= mu.
S is minimal iff no (n-1)-subset of S is (1,mu)-saturating.

The plane and its full point/line incidence are rebuilt from scratch here; every
shipped set is checked for (M1)-(M3) and for minimality, is compared against the
trivial lower bound ceil(sqrt(2*mu*q)) and against the prior published upper bound,
and fail-closed mutation tests are run at the end.
"""
import sys, itertools

def inv(a, q): return pow(a % q, q - 2, q)

def point_list(q):
    pts = [(1, y, z) for y in range(q) for z in range(q)]
    pts += [(0, 1, z) for z in range(q)]
    pts.append((0, 0, 1))
    return pts

def build_plane(q):
    """Return (pts, index, inc) where inc[i] lists the indices of the q+1 points
    lying on the line whose dual coordinates are pts[i].  Incidence is the
    symmetric form a0*x0+a1*x1+a2*x2 = 0, so inc also lists, for each point,
    the q+1 lines through it (same index scheme)."""
    pts = point_list(q)
    index = {p: i for i, p in enumerate(pts)}
    N = len(pts)
    assert N == q * q + q + 1
    inc = []
    for L in pts:
        j = max(k for k in range(3) if L[k] % q)   # a nonzero dual coordinate
        others = [k for k in range(3) if k != j]
        ij = inv(L[j], q)
        row = []
        for (u, v) in [(1, t) for t in range(q)] + [(0, 1)]:
            c = [0, 0, 0]
            c[others[0]] = u; c[others[1]] = v
            c[j] = (-(L[others[0]] * u + L[others[1]] * v) * ij) % q
            # normalize
            k0 = min(k for k in range(3) if c[k] % q)
            t = inv(c[k0], q)
            row.append(index[tuple((x * t) % q for x in c)])
        assert len(set(row)) == q + 1
        inc.append(row)
    # incidence must be symmetric
    for i in range(0, N, max(1, N // 50)):
        for j in inc[i]:
            assert i in inc[j]
    return pts, index, inc

def spans(S, q):
    rows = [list(p) for p in S]; r = 0
    for c in range(3):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % q), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        t = inv(rows[r][c], q)
        rows[r] = [(x * t) % q for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % q:
                f = rows[i][c] % q
                rows[i] = [(rows[i][k] - f * rows[r][k]) % q for k in range(3)]
        r += 1
    return r == 3

def cover(q, inc, N, idxS):
    """cL[L] = |L cap S|; cov[Q] = sum_{L through Q} C(cL[L],2)."""
    cL = [0] * N
    inS = bytearray(N)
    for i in idxS: inS[i] = 1
    for L in range(N):
        c = 0
        for P in inc[L]:
            c += inS[P]
        cL[L] = c
    cov = [0] * N
    for Q in range(N):
        s = 0
        for L in inc[Q]:
            c = cL[L]; s += c * (c - 1) // 2
        cov[Q] = s
    return cL, cov, inS

def is_saturating(q, mu, S, plane):
    pts, index, inc = plane
    N = len(pts)
    if len(set(S)) != len(S) or len(S) >= N: return False      # (M2)
    if not spans(S, q): return False                           # (M1)
    idxS = [index[p] for p in S]
    cL, cov, inS = cover(q, inc, N, idxS)
    for Q in range(N):                                         # (M3)
        if not inS[Q] and cov[Q] < mu: return False
    return True

def minimal(q, mu, S, plane):
    """True iff deleting any single point destroys (M3) (hence S is minimal)."""
    pts, index, inc = plane
    N = len(pts)
    idxS = [index[p] for p in S]
    cL, cov, inS = cover(q, inc, N, idxS)
    for P in idxS:
        # cover profile of S \ {P}
        delta = {}
        for L in inc[P]:
            d = cL[L] - 1
            for Q in inc[L]:
                delta[Q] = delta.get(Q, 0) - d
        ok = True
        for Q in range(N):
            if Q == P:
                if cov[Q] + delta.get(Q, 0) < mu: ok = False; break   # P itself now outside
            elif not inS[Q]:
                if cov[Q] + delta.get(Q, 0) < mu: ok = False; break
        if ok:
            return False   # S minus P is still (1,mu)-saturating => S not minimal
    return True

def parse(path):
    blocks = []; cur = None
    for raw in open(path):
        s = raw.strip()
        if s.startswith('# BEGIN'):
            d = dict(kv.split('=') for kv in s[7:].split())
            cur = [int(d['q']), int(d['mu']), int(d['n']), []]
        elif s.startswith('# END'):
            blocks.append(tuple(cur)); cur = None
        elif s and not s.startswith('#'):
            cur[3].append(tuple(int(x) for x in s.split()))
    return blocks

# prior art, arXiv:1506.00392
TAB4 = {(3,3):6,(4,3):6,(5,3):8,(7,3):8,(8,3):10,(9,3):9,
        (3,4):7,(4,4):8,(5,4):9,(7,4):10,(8,4):10,(9,4):10}   # Table 4, mu=3,4 (only q<=9)
TAB2 = {5:6, 7:8}   # smallest minimal (1,2)-saturating sizes, Table 2
TAB3 = {53:31,59:33,61:35,67:37,71:39,73:41,79:39,81:45,83:45,89:49,97:53,
        101:55,103:55,107:57,109:59,113:61,125:67,127:67,131:69,139:73}  # Table 3, mu=2

def prior_bound(q, mu):
    if (q, mu) in TAB4: return TAB4[(q, mu)]
    if mu == 2:
        if q in TAB2: return TAB2[q]
        if q in TAB3: return TAB3[q]
        raise AssertionError("no verified prior bound on file for (q=%d, mu=2)" % q)
    return q + mu + 1   # trivial UB |S| <= q+mu+1 of 1506.00392, valid for mu <= q+2

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'geometry/sat_sets.txt'
    blocks = parse(path)
    assert blocks, "no data blocks found"
    planes = {}
    nbeat = 0
    for q, mu, n, S in blocks:
        assert len(S) == n, (q, mu, "declared size mismatch")
        for p in S:
            k0 = min(k for k in range(3) if p[k] % q)
            t = inv(p[k0], q)
            assert tuple((x * t) % q for x in p) == p, (q, "point not normalized", p)
        if q not in planes: planes[q] = build_plane(q)
        plane = planes[q]
        assert is_saturating(q, mu, S, plane), ("NOT (1,%d)-saturating" % mu, q)
        assert minimal(q, mu, S, plane), ("not minimal", q, mu)
        lb = 1
        while lb * lb < 2 * mu * q: lb += 1
        assert n >= lb, ("below lower bound", q, mu, n, lb)
        pb = prior_bound(q, mu)
        assert n <= pb, ("worse than prior art", q, mu, n, pb)
        if n < pb: nbeat += 1
        print("q=%-4d mu=%d  n=%-3d  LB=%-3d prior=%-3d %s" %
              (q, mu, n, lb, pb, "BEAT" if n < pb else "match"))
    # ---------- fail-closed mutation tests ----------
    q, mu, n, S = blocks[0]
    plane = planes[q]
    assert is_saturating(q, mu, S, plane)
    assert not is_saturating(q, mu, S[:-1], plane),      "mutation: truncated set accepted"
    assert not is_saturating(q, mu + 8, S, plane),       "mutation: inflated mu accepted"
    assert not is_saturating(q, mu, S[:2], plane),       "mutation: 2-point set accepted"
    assert not is_saturating(q, mu, [(1,0,0),(0,1,0),(0,0,1)], plane), "mutation: triangle accepted"
    full = point_list(q)
    assert not is_saturating(q, mu, full, plane),        "mutation: whole plane accepted (M2)"
    extra = next(p for p in full if p not in set(S))
    assert is_saturating(q, mu, S + [extra], plane)
    assert not minimal(q, mu, S + [extra], plane),       "mutation: non-minimal superset accepted"
    print("[VERIFY PASS] %d sets verified (1,mu)-saturating and minimal; %d strictly beat prior art" %
          (len(blocks), nbeat))
    return 0

if __name__ == '__main__':
    sys.exit(main())
