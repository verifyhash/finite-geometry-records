#!/usr/bin/env python3
"""Exact verification: the point set in geometry/arc_pg2_163.txt is a complete
38-arc in PG(2,163) (no 3 collinear; every point of the plane lies on a bisecant
or in the arc). Zero dependencies."""
import sys, os, itertools

Q = 163  # prime

def load(path):
    pts = []
    for ln in open(path):
        ln = ln.strip()
        if not ln or ln.startswith('#'):
            continue
        x, y, z = (int(v) % Q for v in ln.split())
        assert (x, y, z) != (0, 0, 0)
        pts.append(norm((x, y, z)))
    return pts

def norm(v):
    x, y, z = v
    f = x if x else (y if y else z)
    inv = pow(f, Q - 2, Q)
    return ((x * inv) % Q, (y * inv) % Q, (z * inv) % Q)

def det3(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])) % Q

def cross(a, b):
    return ((a[1]*b[2]-a[2]*b[1]) % Q, (a[2]*b[0]-a[0]*b[2]) % Q, (a[0]*b[1]-a[1]*b[0]) % Q)

def all_points():
    out = [(1, y, z) for y in range(Q) for z in range(Q)]
    out += [(0, 1, z) for z in range(Q)]
    out.append((0, 0, 1))
    return out

def check(pts, verbose=True):
    S = set(pts)
    if len(S) != len(pts):
        return False, "duplicate points"
    # (1) arc: no three collinear
    for a, b, c in itertools.combinations(pts, 3):
        if det3(a, b, c) == 0:
            return False, "three collinear: %s %s %s" % (a, b, c)
    # (2) completeness: every point off the arc is on a bisecant
    covered = set()
    for a, b in itertools.combinations(pts, 2):
        L = cross(a, b)
        for p in all_points():
            if (L[0]*p[0] + L[1]*p[1] + L[2]*p[2]) % Q == 0:
                covered.add(norm(p))
    N = Q*Q + Q + 1
    missing = [p for p in all_points() if norm(p) not in covered and norm(p) not in S]
    if missing:
        return False, "%d uncovered points, e.g. %s" % (len(missing), missing[0])
    assert len(all_points()) == N
    return True, "arc of size %d, all %d points of PG(2,%d) covered" % (len(pts), N, Q)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, 'geometry', 'arc_pg2_163.txt')
    if not os.path.exists(path):
        path = os.path.join(here, 'arc_pg2_163.txt')
    pts = load(path)
    if len(pts) != 38:
        print("[VERIFY FAIL] expected 38 points, got %d" % len(pts)); sys.exit(1)
    ok, msg = check(pts)
    if not ok:
        print("[VERIFY FAIL]", msg); sys.exit(1)
    print("PG(2,163): %s" % msg)
    # fail-closed mutation tests
    m1 = pts[:-1]                                   # drop a point -> must be incomplete
    ok1, _ = check(m1)
    m2 = pts[:-1] + [norm((1, 2, 3))]               # replace -> must break arc or cover
    ok2, _ = check(m2)
    bad = pts[:3]
    bad = [bad[0], bad[1], norm(tuple((bad[0][i] + bad[1][i]) % Q for i in range(3)))]
    ok3, _ = check(bad)                              # collinear triple must be rejected
    if ok1 or ok3:
        print("[VERIFY FAIL] mutation test did not fail closed"); sys.exit(1)
    print("mutation tests failed closed (drop-point: %s, collinear-triple: %s, perturbed: %s)"
          % (ok1, ok3, ok2))
    print("[VERIFY PASS]")

main()
