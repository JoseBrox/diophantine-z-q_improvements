"""Finite checks for the eight-line input-scaled degree 13,825 variant."""
from fractions import Fraction as F
from itertools import product
from math import prod


def compare():
    pairs = count = 0
    possibilities = set()
    for d, e in product(range(-16, 17), repeat=2):
        # If both slope terms have the same maximum pole depth, permit
        # cancellation up through positive error depth.
        pole = max(abs(d), abs(e))
        errors = range(-pole, 4) if abs(d) == abs(e) else (-pole,)
        for err in errors:
            vals = (0, 2*(d+e)-2, 2*err-1)
            w = min(vals)
            assert vals.count(w) == 1
            if w >= -1:
                assert d > 0 and e > 0 and err >= 0
            if w == 0:
                assert err > 0
            pairs += 1
            possibilities.add((w, d > 0, e > 0))
    ww = set()
    for left, right in product(possibilities, repeat=2):
        ww.add((left[0]+right[0], left[1], right[1]))
    for (a, h1, r2), (b, h2, r1) in product(ww, repeat=2):
        if (h1 and r1) or (h2 and r2) or a == 0 or b == 0:
            continue
        x, y = a+1, b+1
        assert x+y < 0 and min(x, y)-(x+y) >= 0
        count += 1
    for v in range(-150, 151):
        assert min(1, 2*v) <= v and 2*v != 1
    for v in range(3, 150):
        assert min(0, v-3) == 0
    print(f"Local: {pairs} pair fixtures and {count} double failures")


def add(p, r):
    # y^2 = x^3 - 25*x
    x, y = p
    a, b = r
    slope = (3*x*x-25)/(2*y) if p == r else (y-b)/(x-a)
    u = slope**2-x-a
    return (u, slope*(x-u)-y)


def difference(p, r):
    return add(p, (r[0], -r[1]))


def s(p):
    return p[1]/p[0]


def f(p):
    return 1/p[0]


def chord(p, t, X, k):
    y = X*s(p)
    g = X**2*f(p)
    ell = k*s(t)
    h = k**2*f(t)
    assert (50*g+y*y)**2 == y**4+100*X**4
    bp, bm = k*y+X*ell, k*y-X*ell
    c = 50*g*h+g*ell**2+h*y**2-2*X**2*k**2
    i = -y*ell*bp-50*(X*y*h+k*ell*g)
    assert bp and bm
    assert f(difference(p, t)) == c/bp**2
    assert s(difference(p, t)) == i/(bp*bm)
    return bp, bm, c, i


def terminal():
    p = (F(25, 4), F(75, 8))
    pts = [p]
    for _ in range(7):
        pts.append(add(pts[-1], p))
    assert all(y*y == x**3-25*x for x, y in pts)
    q = 29
    P0 = F(5, q)
    runs = 0
    for X, Q, anchor in product((F(1), F(-2, 3), F(7, 5)), (3, 5), (1, 6)):
        c = P0/Q
        slots = []
        for j in (0, 1):
            R, A, H, U = (pts[i+j] for i in (0, 2, 4, 6))
            lam = 5+j
            r = 1/(s(A)-lam)
            assert r*s(A) == 1+lam*r
            hp, hm, hc, hi = chord(H, R, 1, 1)
            up, um, uc, ui = chord(U, A, X, r)
            g = X**2*f(U)
            Y = X*s(U)
            N1 = Q**2+P0**2*f(H)*g+P0*Q*(Y-s(H))**2
            B2 = hp*hm*up*um
            A2 = X*ui*hp*hm-hi*up*um
            L2 = Q**2*B2**2
            N2 = L2+P0**2*hc*uc*(hm*um)**2+P0*Q*A2**2
            W1 = 1+c**2*X**2*f(H)*f(U)+c*(X*s(U)-s(H))**2
            V, T = difference(U, A), difference(H, R)
            W2 = 1+c**2*f(V)*f(T)+c*(X*s(V)-s(T))**2
            assert W1*Q**2 == N1 and W2*L2 == N2
            slots.append((N1, N2, B2, W1, W2))
        aa, dd, bb = [], [], []
        for i in (0, 1):
            n1, _, _, w1, _ = slots[i]
            _, n2, b2, _, w2 = slots[1-i]
            L = Q**4*b2**2
            D = P0*Q**3*b2**2
            A0 = L-n1*n2
            B = (1-w1*w2)/c
            assert B*D == A0 and D == c*L
            aa.append(A0)
            dd.append(D)
            bb.append(B)
        J = prod(aa)+q*prod(dd)
        K = J-q*(aa[0]*dd[1]+aa[1]*dd[0])
        t = 1-q*sum(bb)/(q+prod(bb))
        assert K == J*t
        for v, w in product((F(0), F(2), F(-3, 5)), repeat=2):
            left = Q*(Q*K**2-7*P0*anchor**8*J**2)*prod(
                Q**2-49*P0**2*x**4 for x in (v, w))
            right = (Q**3*J)**2*(t**2-7*c*anchor**8)*prod(
                1-49*c**2*x**4 for x in (v, w))
            assert left == right
            runs += 1
    print(f"Chord and terminal: {runs} two-slot identities using actual curve points")


def depth(v, ds):
    terms = []
    for a, h, u in ds:
        assert a <= 2*v and h <= v and u <= v
        # Scaled first chord, second chord and common denominator.
        bu = max(a+u, u+a)
        cu = max(2*u+2*a, 2*a+2*u)
        iu = max(u+a+bu, u+u+2*a, a+a+2*u)
        b2 = 2*h+2*bu
        a2 = max(v+iu+2*h, 2*h+2*bu)
        # Common Q^2 term is excluded in diff1,diff2.
        diff1 = max(2*h+2*u, 8*v+2*max(h, u))
        diff2 = max(2*h+cu+2*(h+bu), 8*v+2*a2)
        assert diff1 <= 10*v and diff2 <= 10*v+4*(a+h+u)
        terms.append((diff1, diff2, b2))
    aa, dd = [], []
    for i in (0, 1):
        diff1 = terms[i][0]
        _, diff2, b2 = terms[1-i]
        # N1*diff2 + diff1*L2, with opposite embeddings.
        aa.append(max(max(16*v, diff1)+diff2, diff1+16*v+2*b2))
        dd.append(24*v+2*b2)
    j = max(sum(aa), sum(dd))
    k = max(j, aa[0]+dd[1], aa[1]+dd[0])
    ztwice = 8*v+max(8*v+2*k, 8*v+2*j)+2*max(16*v, 4*v)
    z = F(ztwice, 2)
    d = sum(map(sum, ds))
    assert z <= 76*v+4*d <= 92*v+2*d
    return z, z-2*d


def weights():
    fixtures = []
    for v in (0, 1, 3):
        slots = product(range(2*v+1), range(v+1), (-10**7, -47, -1, 0, v))
        for ds in product(slots, repeat=2):
            z, m = depth(v, ds)
            if v == 1:
                fixtures.append((z, m))
    zmax, mmax = map(max, zip(*fixtures))
    assert (zmax, mmax) == (108, 92)
    weight = max(zmax, mmax+16, 1+29)
    degree = 1+2*4**3*weight
    assert degree == 13825
    print(f"Signed depths through -10^7, maximum weight {weight}, degree {degree}")


if __name__ == "__main__":
    compare()
    terminal()
    weights()
