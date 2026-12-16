#!/usr/bin/env python3
"""Zero-dependency exact verifier for complete arcs in PG(2,q), q prime.

For each data file: parses the point set, checks
  (1) all points distinct and lie in PG(2,q);
  (2) NO 3 points are collinear  (arc condition), by exact 3x3 determinants over F_q;
  (3) COMPLETENESS: every one of the q^2+q+1 points of the plane lies on a
      secant (bisecant) line of the set;
  (4) the claimed size matches the number of points and beats the stated prior bound.
Prints [VERIFY PASS] and exits 0 only if every check passes for every file.
"""
import sys, os, itertools

def parse(path):
    q=None; claimed=None; prior=None; pts=[]
    for raw in open(path):
        s=raw.strip()
        if s.startswith('#'):
            t=s.lstrip('#').strip()
            for key,setter in (('q=', 'q'), ('size=', 'size'), ('prior=', 'prior')):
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
    if q < 2: raise ValueError("bad q")
    for d in range(2,int(q**0.5)+1):
        if q%d==0: raise ValueError("q=%d is not prime; this verifier handles prime q only"%q)
    pts=[normalize(p,q) for p in raw]
    n=len(pts)
    if len(set(pts))!=n: raise ValueError("duplicate points in %s"%path)
    if claimed is not None and claimed!=n:
        raise ValueError("claimed size %d != %d points"%(claimed,n))
    # (2) arc condition: no 3 collinear
    for a,b,c in itertools.combinations(pts,3):
        if det3(a,b,c,q)==0:
            raise ValueError("collinear triple %s %s %s in %s"%(a,b,c,path))
    # (3) completeness: build set of all plane points, mark those on secants
    allpts=set()
    for x in range(q):
        for y in range(q):
            allpts.add((1,x,y))
    for y in range(q):
        allpts.add((0,1,y))
    allpts.add((0,0,1))
    assert len(allpts)==q*q+q+1
    ptl=[normalize(p,q) for p in allpts]
    covered=set()
    for a,b in itertools.combinations(pts,2):
        # line through a,b = cross product coefficients
        L=((a[1]*b[2]-a[2]*b[1])%q,(a[2]*b[0]-a[0]*b[2])%q,(a[0]*b[1]-a[1]*b[0])%q)
        if L==(0,0,0): raise ValueError("coincident points")
        for p in ptl:
            if (L[0]*p[0]+L[1]*p[1]+L[2]*p[2])%q==0:
                covered.add(p)
    missing=set(ptl)-covered
    if missing:
        raise ValueError("NOT complete: %d points uncovered in %s (e.g. %s)"%(len(missing),path,sorted(missing)[0]))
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
            print("  q=%-5d complete arc of size %d  (live prior best known %s)  OK"%(q,n,prior))
        except Exception as e:
            print("  FAIL %s: %s"%(f,e)); ok=False
    if not ok:
        print("[VERIFY FAIL]"); sys.exit(1)
    print("[VERIFY PASS]")
    sys.exit(0)


def _selftest():
    """Fail-closed mutation tests: the checker MUST reject tampered inputs."""
    import tempfile, glob
    base = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'geometry','*.txt')))
    if not base: raise SystemExit("selftest: no data files")
    for path in base:
        q, claimed, prior, pts = parse(path)
        # (a) drop a point -> completeness or size must fail
        for mut, label in ((pts[:-1], 'drop-point'),
                           (pts[:-1]+[pts[0]], 'duplicate-point'),
                           (pts[:-1]+[(0,0,1) if normalize(pts[0],q)!=(0,0,1) else (1,0,0)], 'replace-point')):
            fd, tmp = tempfile.mkstemp(suffix='.txt'); os.close(fd)
            with open(tmp,'w') as f:
                f.write('# q=%d size=%d prior=%d\n'%(q,claimed,prior))
                for p in mut: f.write('%d %d %d\n'%tuple(p))
            ok=True
            try: check(tmp)
            except Exception: ok=False
            os.unlink(tmp)
            if ok: raise SystemExit("selftest FAILED: mutation %s accepted for %s"%(label,path))
    print("  mutation tests: all tampered inputs correctly rejected")

if __name__=='__main__':
    main_rc = None
    if '--selftest' in sys.argv:
        sys.argv=[a for a in sys.argv if a!='--selftest']
        _selftest()
    main()
