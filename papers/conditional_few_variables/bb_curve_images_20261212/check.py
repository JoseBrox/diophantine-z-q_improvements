"""Finite regressions for the curve-image obstruction.  Python 3.12 stdlib."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt


def root(x):
    x = Q(x)
    assert x > 0
    y = Q(isqrt(x.numerator), isqrt(x.denominator))
    assert y * y == x
    return y


def qadd(d, P, Q_):
    """Add on y^2=x^3-d^2*x over Q."""
    if P is None or Q_ is None:
        return P or Q_
    x, y = P
    u, v = Q_
    if x == u and y == -v:
        return None
    r = (3*x*x-d*d)/(2*y) if x == u else (v-y)/(u-x)
    z = r*r-x-u
    w = r*(x-z)-y
    assert w*w == z*(z*z-d*d)
    return z, w


def branch_tests():
    # Order of the rows is the two s-factor supports, then the w supports.
    # An entry is a simple zero at each of the two indicated geometric roots.
    sp, sm, wp, wm = 1, 2, 4, 8
    for cols in ([sp | sm | wp | wm], [sp | wp, sm | wm], [sp, wp, sm | wm]):
        span = {0}
        for c in cols:
            span |= {z ^ c for z in span}
        assert len(span) == 2**len(cols)
    # Product cover of each parameter line. Riemann--Hurwitz.
    for degree in (2, 4):
        assert -2*degree + 4*(degree//2) == 0
    # Corollary 6.6, and the difference of a divisor and its conjugate.
    cp, cm = 4*5//2, 4*3//2
    assert (cp, cm) == (10, 6)
    assert (cp, cm) == (5-(-5), 3-(-3))


def bb_tests():
    # BB v2 Theorem 2.3's numerical points for j=7, k=113.
    R, T, D = Q(112), Q(15), Q(113)
    b = R/T**2
    assert b == 7*Q(4, 15)**2 and 1-b == 113*Q(1, 15)**2

    def parameters(n, P):
        n = Q(n)
        x, y = P
        assert y*y == x*(x*x-n*n)
        step = qadd(n, P, P)
        out = set()
        for _ in range(5):  # odd multipliers 1,3,5,7,9
            x, y = P
            u = root(x/b)
            root((x-n)/7)
            s = T*y/(u*(x-n))
            assert s*s == R*(x+n)/(x-n)
            root((s*s+R)/(2*R))
            root((s**4-R**2)/(R*n))
            out.add(s)
            P = qadd(n, P, step)
        assert len(out) == 5
        return out

    params = parameters(21, (Q(28), Q(98)))
    others = parameters(2373, (Q(23548), Q(3595130)))
    for s, w in product(params, others):
        A = root((s*s+R)*(w*w+R))
        B = root(D*(s*s-R)*(w*w-R))
        z = root((1-b)*((s/T)**4-b**2)*((w/T)**4-b**2))
        assert A*B == z*T**5
        assert (A*B)**2 == D*(s**4-R**2)*(w**4-R**2)
    return len(params)*len(others)


def scaling_tests():
    runs = 0
    for F, c, v, w, half in product(
            map(Q, (-5, -2, 1, 3)), (Q(2, 3), Q(5), Q(-7, 4)),
            (Q(4, 3), Q(-2)), (Q(2), Q(-1, 5)), (2, 4)):
        R = 7*c*F**(2*half)
        f = lambda u: (F**half/u)**4-R**2
        g = lambda u: 1-49*c*c*u**4
        assert f(v)*f(w) == g(v)*g(w)*(F**(4*half)/(v*w)**2)**2
        runs += 1
    return runs


def tangent_norm_tests():
    # P=(6,sqrt(66)), sigma P=-P on E_5.  div(x-6)=(P)+(-P)-2(O).
    # At Q'=[2]Q the tangent identity proves x([4]Q)-6 is a norm.
    d, a, R = Q(5), Q(6), Q(66)
    assert a**3 - d*d*a == R
    step = Q(25, 4), Q(75, 8)
    P = step
    for _ in range(15):
        P2 = qadd(d, P, P)
        x, y = P2
        m = (3*x*x-d*d)/(2*y)
        u, v = (m*(a-x)+y)/(x-a), 1/(x-a)
        assert qadd(d, P2, P2)[0] - a == u*u-R*v*v
        P = qadd(d, P, step)
    return 15


def order(p, rho):
    """Order of the actual generator in one split slot, by repeated addition."""
    d = (3-rho)**2 % p
    a, b = (1+rho) % p, (2*rho) % p
    assert d and (b*b-a*(a*a-d)) % p == 0
    x, y = a, b
    for n in range(2, 2*p+3):
        if x == a and (y+b) % p == 0:
            return n
        if x == a:
            m = (3*a*a-d)*pow(2*b, -1, p) % p
        else:
            m = (y-b)*pow(x-a, -1, p) % p
        x = (m*m-a-x) % p
        y = (m*(a-x)-b) % p
        assert (y*y-x*(x*x-d)) % p == 0
    raise AssertionError("exceeded Hasse bound")


def reduction_tests():
    slots = []
    for p in range(17, 2000, 8):
        if any(p % r == 0 for r in range(2, isqrt(p)+1)):
            continue
        rho = next(r for r in range(1, p) if (r*r-2) % p == 0)
        n, l = order(p, rho), order(p, -rho)
        if gcd(n, l) > 1 or 4 % n == 0 or 4 % l == 0:
            continue
        h = n*pow(n, -1, l)
        assert h % n == 0 and h % l == 1
        for m, k in product((-11, -3, 1, 6, 13), (1, 1+n*l, 1+2*n*l)):
            j = m*h
            assert j % n == 0 and (j-m) % l == 0
            moved = j+4*k
            assert moved % n != 0 and (moved-m) % l != 0
            assert (h-1) % n != 0 and h % l != 0
        slots.append((p, n, l))
    assert len(slots) >= 5
    return slots


if __name__ == "__main__":
    branch_tests()
    pairs = bb_tests()
    scalings = scaling_tests()
    norms = tangent_norm_tests()
    slots = reduction_tests()
    print("branch classes and divisor coefficients OK")
    print(f"{pairs} aligned BB pairs, {scalings} scalings, {norms} tangent norms")
    print(f"{len(slots)} split primes, {15*len(slots)} progression moves")
    print("first five (prime, slot orders)", slots[:5])
