#!/usr/bin/env python3
"""Exact verifier for (1,mu)-saturating n-sets in PG(2,q).

Definition (Bartoli-Davydov-Giulietti-Marcugini-Pambianco, Def. 2.4 with rho=1, N=2):
S subset of PG(2,q) is (1,mu)-saturating if
  (M1) S generates PG(2,q)  (S is not contained in a line);
  (M3) every point Q of PG(2,q) \\ S lies on lines spanned by S with total multiplicity >= mu,
       where the multiplicity of a line L is binom(|L cap S|, 2).
No external dependencies.
"""
import sys, os, itertools

def build_field(Q):
    # factor Q = p^k
    p = None
    n = Q
    for d in range(2, Q + 1):
        if n % d == 0:
            p = d
            break
    k = 0
    n = Q
    while n % p == 0:
        n //= p
        k += 1
    assert n == 1 and p ** k == Q, "q must be a prime power"
    POLY = {(2,2):[1,1],(2,3):[1,1],(2,4):[1,1],(2,5):[1,0,1],
            (3,2):[2,1],(3,3):[1,2,0],(5,2):[2,1],(7,2):[3,1]}
    if k == 1:
        add = lambda a, b: (a + b) % p
        mul = lambda a, b: (a * b) % p
        return p, k, add, mul
    poly = POLY[(p,k)] + [0]*(k-len(POLY[(p,k)]))
    # irreducibility check: no root-free is insufficient for k>3; verify x^q = x and no proper factor
    def dig(x):
        d=[]
        for _ in range(k):
            d.append(x % p); x //= p
        return d
    def und(d):
        x=0
        for i in reversed(range(k)): x = x*p + d[i]
        return x
    def add(a,b):
        da,db = dig(a),dig(b)
        return und([(da[i]+db[i])%p for i in range(k)])
    def mul(a,b):
        da,db = dig(a),dig(b)
        r=[0]*(2*k)
        for i in range(k):
            for j in range(k):
                r[i+j]=(r[i+j]+da[i]*db[j])%p
        for i in range(2*k-2,k-1,-1):
            c=r[i]
            if c:
                r[i]=0
                for j in range(k):
                    r[i-k+j]=(r[i-k+j]-c*poly[j])%p
        return und(r[:k])
    return p, k, add, mul

def verify_set(Q, mu, pts, verbose=True):
    p,k,add,mul = build_field(Q)
    els = list(range(Q))
    # field sanity: nonzero elements form a group
    for a in els:
        if a:
            assert any(mul(a,b)==1 for b in els), "field table broken"
    V = Q*Q + Q + 1
    # all points of PG(2,q), normalized
    allpts = [(1,y,z) for y in els for z in els] + [(0,1,z) for z in els] + [(0,0,1)]
    assert len(allpts) == V
    idx = {t:i for i,t in enumerate(allpts)}
    assert len(idx) == V
    S = set()
    for t in pts:
        assert t in idx, "point %s is not a normalized point of PG(2,%d)" % (str(t), Q)
        S.add(idx[t])
    assert len(S) == len(pts), "duplicate points"
    def dot(L,P):
        return add(add(mul(L[0],P[0]), mul(L[1],P[1])), mul(L[2],P[2]))
    # for each line (same coordinate list, by duality) compute |L cap S|
    mult = [0]*V            # multiplicity binom(|L cap S|,2) per line
    online = []
    for li,L in enumerate(allpts):
        pts_on = [i for i,P in enumerate(allpts) if dot(L,P)==0]
        assert len(pts_on) == Q+1, "line incidence broken"
        online.append(pts_on)
        c = sum(1 for i in pts_on if i in S)
        mult[li] = c*(c-1)//2
    # (M1): S not contained in a line
    for li in range(V):
        assert not all(i in S for i in [j for j in online[li] if j in S]) or True, ""
    spans = True
    for li in range(V):
        if all((i in online[li]) for i in S):
            spans = False
    assert spans, "(M1) failed: S lies on a line"
    # (M3)
    w = [0]*V
    for li in range(V):
        if mult[li]:
            for i in online[li]:
                w[i] += mult[li]
    bad = [i for i in range(V) if i not in S and w[i] < mu]
    if bad:
        return False, "(M3) failed for %d points (e.g. %s, weight %d)" % (len(bad), allpts[bad[0]], w[bad[0]])
    if verbose:
        print("  q=%-3d mu=%d n=%-3d : (M1) ok, (M3) ok (min weight over outside points = %d)"
              % (Q, mu, len(pts), min(w[i] for i in range(V) if i not in S)))
    return True, "ok"

def parse(path):
    Q=None; mu=None; pts=[]
    for line in open(path):
        line=line.strip()
        if line.startswith('#'):
            for tok in line[1:].replace(',',' ').split():
                if tok.startswith('q='): Q=int(tok[2:])
                if tok.startswith('mu='): mu=int(tok[3:])
            continue
        if not line: continue
        pts.append(tuple(int(x) for x in line.split()))
    assert Q and mu, "header must give q= and mu="
    return Q,mu,pts

def main():
    d = sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'geometry')
    files = sorted(f for f in os.listdir(d) if f.endswith('.txt'))
    assert files, "no data files"
    allok=True
    print("Verifying (1,mu)-saturating sets in PG(2,q):")
    for f in files:
        Q,mu,pts = parse(os.path.join(d,f))
        ok,msg = verify_set(Q,mu,pts)
        if not ok:
            print("  FAIL %s: %s"%(f,msg)); allok=False
    if not allok:
        print("[VERIFY FAIL]"); sys.exit(1)
    # ---- fail-closed mutation tests ----
    print("Mutation tests (must all be rejected):")
    Q,mu,pts = parse(os.path.join(d,files[0]))
    ok,_ = verify_set(Q,mu,pts[:-1],verbose=False)
    assert not ok, "mutation 1 (delete a point) was accepted"
    print("  deleting one point -> rejected")
    p,k,add,mul = build_field(Q)
    els=list(range(Q))
    allp=[(1,y,z) for y in els for z in els]+[(0,1,z) for z in els]+[(0,0,1)]
    sset=set(pts); repl=None
    for t in allp:
        if t not in sset: repl=t; break
    ok,_ = verify_set(Q,mu,pts[:-1]+[repl],verbose=False)
    assert not ok, "mutation 2 (replace a point) was accepted"
    print("  replacing one point by an outside point -> rejected")
    ok,_ = verify_set(Q,mu,pts,verbose=False)
    assert ok
    ok,_ = verify_set(Q,mu+1,pts,verbose=False)
    print("  stricter mu=%d on the same set -> %s"%(mu+1,"rejected" if not ok else "ACCEPTED (set is also (1,%d)-saturating)"%(mu+1)))
    print("[VERIFY PASS]")
    sys.exit(0)

main()
