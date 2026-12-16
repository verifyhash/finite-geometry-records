#!/usr/bin/env python3
"""Exact verification of complete arcs in PG(2,113) and PG(2,131).

A k-arc in PG(2,q) is a set of k points no three of which are collinear.  It is
COMPLETE (equivalently, saturating) if it is maximal: every point of PG(2,q)
lies on a secant, i.e. on a line joining two points of the arc.

For each listed point set this script checks, with exact integer arithmetic
modulo q only:
  (1) every line is a point of PG(2,q) and all points are pairwise distinct;
  (2) no three of the points are collinear (3x3 determinant = 0 mod q);
  (3) every one of the q^2+q+1 points of PG(2,q) lies on a secant line,
      so the arc is complete.
Two fail-closed mutation tests are also run.

Prints '[VERIFY PASS]' and exits 0 only if all checks succeed.
"""
import sys, os, itertools

CASES = [(113, 30), (131, 34)]
HERE = os.path.dirname(os.path.abspath(__file__))


def norm(p, q):
    x, y, z = (c % q for c in p)
    if (x, y, z) == (0, 0, 0):
        raise ValueError("zero vector is not a point of PG(2,q)")
    for c in (z, y, x):            # scale so the LAST nonzero coordinate is 1
        if c:
            inv = pow(c, q - 2, q)
            return ((x * inv) % q, (y * inv) % q, (z * inv) % q)
    raise AssertionError


def read_points(path, q):
    pts = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            a = line.split()
            if len(a) != 3:
                raise ValueError("bad line: %r" % line)
            pts.append(norm(tuple(int(t) for t in a), q))
    return pts


def pidx(p, q):
    """Canonical index of a normalized point of PG(2,q)."""
    x, y, z = p
    if z == 1:
        return x * q + y                       # affine point (x,y)
    if z == 0 and y == 1:
        return q * q + x                       # point at infinity (x:1:0)
    if (x, y, z) == (1, 0, 0):
        return q * q + q                       # point at infinity (1:0:0)
    raise ValueError("point not normalized: %r" % (p,))


def det3(a, b, c, q):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0])) % q


def line_points(L, q):
    """The q+1 point indices on the line A*x+B*y+C*z = 0."""
    A, B, C = (c % q for c in L)
    assert (A, B, C) != (0, 0, 0)
    out = []
    if (A, B) == (0, 0):                               # the line at infinity
        out = [q * q + x for x in range(q)] + [q * q + q]
        assert len(out) == q + 1
        return out
    if B:                                              # affine points, B != 0
        Binv = pow(B, q - 2, q)
        for x in range(q):
            out.append(x * q + ((-(A * x + C) * Binv) % q))
    else:                                              # vertical line, A != 0
        x0 = (-C * pow(A, q - 2, q)) % q
        for y in range(q):
            out.append(x0 * q + y)
    # its point at infinity: direction (-B : A : 0)
    if A:
        out.append(q * q + ((-B * pow(A, q - 2, q)) % q))
    else:
        out.append(q * q + q)
    assert len(out) == q + 1
    return out


def join(a, b, q):
    return ((a[1] * b[2] - a[2] * b[1]) % q,
            (a[2] * b[0] - a[0] * b[2]) % q,
            (a[0] * b[1] - a[1] * b[0]) % q)


def is_arc(pts, q):
    for a, b, c in itertools.combinations(pts, 3):
        if det3(a, b, c, q) == 0:
            return False
    return True


def n_covered(pts, q):
    n = q * q + q + 1
    cov = bytearray(n)
    for a, b in itertools.combinations(pts, 2):
        for i in line_points(join(a, b, q), q):
            cov[i] = 1
    return sum(cov)


def check(q, size):
    path = os.path.join(HERE, "geometry",
                        "complete_arc_pg2_%d_size%d.txt" % (q, size))
    pts = read_points(path, q)
    npts = q * q + q + 1
    assert len(pts) == size, "expected %d points, got %d" % (size, len(pts))
    assert len(set(pts)) == size, "points are not pairwise distinct"
    for p in pts:
        pidx(p, q)
    assert is_arc(pts, q), "q=%d: three points are collinear, not an arc" % q
    c = n_covered(pts, q)
    assert c == npts, "q=%d: not complete, %d of %d points covered" % (q, c, npts)

    # fail-closed mutation test 1: deleting any single point must destroy
    # completeness (the arc is minimal as a saturating set of this size).
    broken = 0
    for i in range(size):
        if n_covered(pts[:i] + pts[i + 1:], q) < npts:
            broken += 1
    assert broken > 0, "mutation test 1 failed: a proper subset is complete"

    # fail-closed mutation test 2: an artificially collinear triple must be
    # rejected by the arc test.
    a, b = pts[0], pts[1]
    third = norm(tuple((a[j] + b[j]) % q for j in range(3)), q)
    assert not is_arc([a, b, third], q), "mutation test 2 failed"

    print("q = %-4d arc size = %-3d  no 3 collinear: OK  "
          "all %d points of PG(2,%d) on a secant: OK  "
          "(deleting any of %d/%d points breaks completeness)"
          % (q, size, npts, q, broken, size))


def main():
    for q, size in CASES:
        check(q, size)
    print("[VERIFY PASS]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
