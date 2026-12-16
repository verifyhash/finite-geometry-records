#!/usr/bin/env python3
"""Exact verification: the listed 31 points form a COMPLETE arc in PG(2,107).

Checks, with exact integer arithmetic mod q=107 only:
  (1) all 31 points are pairwise distinct points of PG(2,107);
  (2) no 3 of them are collinear (arc property), via 3x3 determinants;
  (3) every one of the q^2+q+1 = 11557 points of PG(2,107) lies on a secant
      (a line joining two arc points) -> the arc is complete / saturating.
Prints '[VERIFY PASS]' and exits 0 only if all checks succeed.
"""
import sys, os, itertools

Q = 107
SIZE = 31
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                    "geometry", "complete_arc_pg2_107_size31.txt")

def read_points(path):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            a = line.split()
            if len(a) != 3:
                raise ValueError("bad line: %r" % line)
            pts.append(tuple(int(x) % Q for x in a))
    return pts

def normalize(p):
    for k in range(3):
        if p[k] % Q:
            inv = pow(p[k], Q - 2, Q)
            return tuple((x * inv) % Q for x in p)
    return None  # zero vector is not a point

def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0])) % Q

def all_points():
    pts = []
    for x in range(1):
        pass
    # canonical representatives: (1,y,z), (0,1,z), (0,0,1)
    for y in range(Q):
        for z in range(Q):
            pts.append((1, y, z))
    for z in range(Q):
        pts.append((0, 1, z))
    pts.append((0, 0, 1))
    return pts

def check(arc_raw, verbose=True):
    if len(arc_raw) != SIZE:
        return False, "expected %d points, got %d" % (SIZE, len(arc_raw))
    arc = []
    for p in arc_raw:
        n = normalize(p)
        if n is None:
            return False, "zero vector is not a projective point: %r" % (p,)
        arc.append(n)
    if len(set(arc)) != SIZE:
        return False, "points are not pairwise distinct"
    # (2) arc property
    for a, b, c in itertools.combinations(arc, 3):
        if det3(a, b, c) == 0:
            return False, "collinear triple %s %s %s" % (a, b, c)
    # (3) completeness: cover every point of the plane
    univ = all_points()
    assert len(univ) == Q*Q + Q + 1
    covered = set()
    for a, b in itertools.combinations(arc, 2):
        # line through a,b has coefficients = cross product
        L = ((a[1]*b[2]-a[2]*b[1]) % Q,
             (a[2]*b[0]-a[0]*b[2]) % Q,
             (a[0]*b[1]-a[1]*b[0]) % Q)
        if L == (0, 0, 0):
            return False, "degenerate line"
        for p in univ:
            if (L[0]*p[0] + L[1]*p[1] + L[2]*p[2]) % Q == 0:
                covered.add(p)
    missing = len(univ) - len(covered)
    if missing:
        return False, "%d point(s) of PG(2,%d) not covered by any secant" % (missing, Q)
    return True, "arc of size %d in PG(2,%d): no 3 collinear, all %d points covered" % (
        SIZE, Q, len(univ))

def main():
    arc = read_points(DATA)
    ok, msg = check(arc)
    if not ok:
        print("[VERIFY FAIL] " + msg)
        sys.exit(1)
    print(msg)

    # ---- fail-closed mutation tests: each must be rejected ----
    muts = []
    # (a) drop a point -> wrong size
    muts.append(("drop one point", arc[:-1]))
    # (b) replace a point by a third point on an existing secant -> collinear triple
    a, b = arc[0], arc[1]
    third = None
    for lam in range(1, Q):
        cand = normalize(tuple((a[i] + lam * b[i]) % Q for i in range(3)))
        if cand not in arc:
            third = cand
            break
    muts.append(("inject collinear point", arc[:-1] + [third]))
    # (c) duplicate a point
    muts.append(("duplicate a point", arc[:-1] + [arc[0]]))
    for name, m in muts:
        ok2, _ = check(m)
        if ok2:
            print("[VERIFY FAIL] mutation '%s' was wrongly accepted" % name)
            sys.exit(1)
    # (d) a proper subset of 30 points must NOT be complete (confirms the covering
    #     check has real teeth, not that it is vacuously true)
    sub = arc[:-1]
    univ = all_points()
    covered = set()
    for u, v in itertools.combinations([normalize(p) for p in sub], 2):
        L = ((u[1]*v[2]-u[2]*v[1]) % Q, (u[2]*v[0]-u[0]*v[2]) % Q, (u[0]*v[1]-u[1]*v[0]) % Q)
        for p in univ:
            if (L[0]*p[0] + L[1]*p[1] + L[2]*p[2]) % Q == 0:
                covered.add(p)
    if len(covered) == len(univ):
        print("[VERIFY FAIL] covering check is vacuous (30-subset already covers)")
        sys.exit(1)
    print("mutation tests: all 4 rejected as expected")
    print("[VERIFY PASS]")
    sys.exit(0)

if __name__ == "__main__":
    main()
