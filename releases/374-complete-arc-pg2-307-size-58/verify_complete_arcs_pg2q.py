#!/usr/bin/env python3
"""Zero-dependency exact verifier for complete arcs in PG(2,q), q prime.

For each data file in ./geometry it checks:
  (1) q is prime; all rows are valid, pairwise distinct points of PG(2,q);
  (2) ARC: no 3 of the points are collinear (exact 3x3 determinants over F_q);
  (3) COMPLETE: every one of the q^2+q+1 points of PG(2,q) lies on a secant
      (bisecant) line of the point set -- i.e. the arc cannot be extended;
  (4) the number of points equals the claimed size and is strictly smaller
      than the stated prior published bound.
Prints [VERIFY PASS] and exits 0 only if every check passes for every file.
Run with --selftest to additionally run fail-closed mutation tests.
"""
import sys, os, itertools

def parse(path):
    q=None; claimed=None; prior=None; pts=[]
    for raw in open(path):
        s=raw.strip()
        if s.startswith('#'):
            t=s.lstrip('#').strip()
            for key in ('q=','size=','prior='):
                if key in t:
                    v=int(t.split(key)[1].split()[0])
                    if key=='q=': q=v
                    elif key=='size=': claimed=v
                    else: prior=v
            continue
        if not s: continue
        f=s.split()
        if len(f)!=3: raise ValueError("bad row %r in %s"%(s,path))
        pts.append(tuple(int(x) for x in f))
    if q is None: raise ValueError("no q= header in %s"%path)
    return q, claimed, prior, pts

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

def normalize(p,q):
    x,y,z=[v%q for v in p]
    if (x,y,z)==(0,0,0): raise ValueError("zero vector is not a point")
    for v in (x,y,z):
        if v!=0:
            inv=pow(v,q-2,q)
            return (x*inv%q, y*inv%q, z*inv%q)

def det3(a,b,c,q):
    return ( a[0]*(b[1]*c[2]-b[2]*c[1])
           - a[1]*(b[0]*c[2]-b[2]*c[0])
           + a[2]*(b[0]*c[1]-b[1]*c[0]) ) % q

def check(path):
    q, claimed, prior, raw = parse(path)
    if not is_prime(q): raise ValueError("q=%s is not prime; this verifier handles prime q only"%q)
    pts=[normalize(p,q) for p in raw]
    n=len(pts)
    if len(set(pts))!=n: raise ValueError("duplicate points in %s"%path)
    if claimed is not None and claimed!=n:
        raise ValueError("claimed size %d != %d points"%(claimed,n))
    if n<3: raise ValueError("degenerate point set")
    # (2) arc condition
    for a,b,c in itertools.combinations(pts,3):
        if det3(a,b,c,q)==0:
            raise ValueError("collinear triple %s %s %s in %s"%(a,b,c,path))
    # (3) completeness: cover every plane point by some secant
    covered=set()
    for a,b in itertools.combinations(pts,2):
        covered.add(a); covered.add(b)
        for t in range(q):                      # points a + t*b, plus b itself
            p=((a[0]+t*b[0])%q,(a[1]+t*b[1])%q,(a[2]+t*b[2])%q)
            covered.add(normalize(p,q))
    total=q*q+q+1
    if len(covered)!=total:
        raise ValueError("NOT complete: only %d of %d plane points covered in %s"%(len(covered),total,path))
    # (4) record check
    if prior is not None and not (n < prior):
        raise ValueError("size %d does not beat prior bound %d"%(n,prior))
    return q,n,prior

def main():
    base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'geometry')
    files=sorted(f for f in os.listdir(base) if f.endswith('.txt'))
    if not files:
        print("no data files"); sys.exit(1)
    ok=True
    for f in files:
        try:
            q,n,prior=check(os.path.join(base,f))
            print("  q=%-6d complete arc of size %d  (live prior smallest known %s)  OK"%(q,n,prior))
        except Exception as e:
            print("  FAIL %s: %s"%(f,e)); ok=False
    if not ok:
        print("[VERIFY FAIL]"); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)

def _selftest():
    import tempfile, glob
    base = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'geometry','*.txt')))
    if not base: raise SystemExit("selftest: no data files")
    for path in base:
        q, claimed, prior, pts = parse(path)
        muts=((pts[:-1], 'drop-point'),
              (pts[:-1]+[pts[0]], 'duplicate-point'),
              (pts[:-1]+[(0,0,1)], 'replace-point'),
              (pts, 'size-mismatch'))
        for mut,label in muts:
            fd, tmp = tempfile.mkstemp(suffix='.txt'); os.close(fd)
            size = claimed if label!='size-mismatch' else claimed+1
            with open(tmp,'w') as f:
                f.write('# q=%d size=%d prior=%d\n'%(q,size,prior))
                for p in mut: f.write('%d %d %d\n'%tuple(p))
            ok=True
            try: check(tmp)
            except Exception: ok=False
            os.unlink(tmp)
            if ok: raise SystemExit("selftest FAILED: mutation %s accepted for %s"%(label,path))
    print("  mutation tests: all tampered inputs correctly rejected")

if __name__=='__main__':
    if '--selftest' in sys.argv:
        sys.argv=[a for a in sys.argv if a!='--selftest']
        _selftest()
    main()
