#!/usr/bin/env python3
"""Exact verification of (1,mu)-saturating sets in PG(2,q), q prime.

S subset of PG(2,q) is (1,mu)-saturating iff for every point P of PG(2,q) there are
at least mu distinct pairs {A,B} of points of S with P on the line AB.
For P not in S this equals  cover(P) = sum_{L through P} C(|S cap L|,2) >= mu.
For P in S the pairs {P,B}, B in S\\{P}, already give |S|-1 such pairs, so |S| >= mu+1 suffices.
Both conditions are checked exactly below.  No external dependencies.
"""
import sys, os, glob

def inv_table(q):
    t=[0]*q
    for a in range(1,q): t[a]=pow(a,q-2,q)
    return t

def build(q):
    it=inv_table(q)
    def norm(a,b,c):
        if a: v=it[a%q]; return (1,(b*v)%q,(c*v)%q)
        if b: v=it[b%q]; return (0,1,(c*v)%q)
        return (0,0,1)
    def idx(t):
        a,b,c=t
        if a: return b*q+c
        if b: return q*q+c
        return q*q+q
    return norm,idx

def cover_vector(q,S):
    norm,idx=build(q)
    N=q*q+q+1
    pts=[idx(p) for p in S]
    assert len(set(pts))==len(pts), "repeated point"
    cnt={}
    n=len(S)
    for i in range(n):
        a1,b1,c1=S[i]
        for j in range(i+1,n):
            a2,b2,c2=S[j]
            k=norm((b1*c2-c1*b2)%q,(c1*a2-a1*c2)%q,(a1*b2-b1*a2)%q)
            cnt[k]=cnt.get(k,0)+1
    cov=[0]*N
    for (a,b,c),cc in cnt.items():
        if a:
            u=((-b)%q,1,0); v=((-c)%q,0,1)
        elif b:
            u=(1,0,0); v=(0,(-c)%q,1)
        else:
            u=(1,0,0); v=(0,1,0)
        u0,u1,u2=u; v0,v1,v2=v
        for t in range(q):
            cov[idx(norm((u0+t*v0)%q,(u1+t*v1)%q,(u2+t*v2)%q))]+=cc
        cov[idx(norm(v0,v1,v2))]+=cc
    return cov,set(pts)

def check(q,mu,S):
    """True iff S is (1,mu)-saturating in PG(2,q)."""
    cov,ins=cover_vector(q,S)
    if len(S)-1 < mu: return False
    for p in range(q*q+q+1):
        if p in ins: continue
        if cov[p] < mu: return False
    return True

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

def read(fn):
    q=mu=None; pts=[]
    for ln in open(fn):
        if ln.startswith('#'):
            if 'saturating set in PG' in ln:
                mu=int(ln.split('(1,')[1].split(')')[0])
                q=int(ln.split('PG(2,')[1].split(')')[0])
            continue
        s=ln.split()
        if len(s)==3: pts.append(tuple(int(x) for x in s))
    return q,mu,pts

def main():
    d=sys.argv[1] if len(sys.argv)>1 else 'geometry'
    files=sorted(glob.glob(os.path.join(d,'sat_q*_mu*.txt')))
    assert files, "no data files found"
    ok=0
    for fn in files:
        q,mu,S=read(fn)
        assert q is not None and mu is not None, fn
        assert is_prime(q), "q must be prime: %d"%q
        for (a,b,c) in S:
            assert 0<=a<q and 0<=b<q and 0<=c<q and (a or b or c), "bad point in "+fn
        if not check(q,mu,S):
            print("FAIL saturation: %s"%fn); sys.exit(1)
        if len(S)>=q+mu+1:
            print("FAIL not better than trivial bound q+mu+1: %s"%fn); sys.exit(1)
        ok+=1
        print("  ok q=%d mu=%d n=%d (trivial bound q+mu+1=%d)"%(q,mu,len(S),q+mu+1))
    # fail-closed mutation tests on the smallest instance
    q,mu,S=read(files[0])
    if check(q,mu,S[:-1]):
        print("MUTATION FAIL: deleting a point still saturating"); sys.exit(1)
    if check(q,mu+10**6,S):
        print("MUTATION FAIL: absurd mu accepted"); sys.exit(1)
    Sb=list(S); Sb[0]=Sb[1]
    try:
        bad=check(q,mu,Sb); dup_caught=False
    except AssertionError:
        dup_caught=True
    if not dup_caught:
        print("MUTATION FAIL: duplicate point not caught"); sys.exit(1)
    print("verified %d configurations; mutation tests fail-closed"%ok)
    print("[VERIFY PASS]")

main()
