#!/usr/bin/env python3
"""Exact checks for arbitrary fixed paired-comparison precision.

No finite run proves the infinite-tail estimate or inherited point/pole
existence theorems. No smaller degree or variable count is certified.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, inf


def vp(value, p):
    value = Q(value)
    if not value:
        return inf
    a, b = abs(value.numerator), value.denominator
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    while b % p == 0:
        b //= p
        out -= 1
    return out


def prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5)+1))


def next_prime(n):
    n += 1
    while not prime(n):
        n += 1
    return n


def jet(N):
    a = [Q(comb(2*k, k), 4**k) for k in range(N+1)]
    c = [Q(1)]
    for n in range(1, N+1):
        c.append(a[n] - sum(a[k]*c[n-k]/(4*k+1) for k in range(1, n+1)))
    return c


def convolution(a, b, limit):
    return [sum(a[k]*b[n-k] for k in range(max(0, n-len(b)+1), min(n+1, len(a))))
            for n in range(limit+1)]


def series_checks():
    checked = 0
    assert jet(1) == [Q(1), Q(2, 5)]
    assert jet(2) == [Q(1), Q(2, 5), Q(22, 75)]
    for N in range(9):
        limit = 3*N + 12
        a = [Q(comb(2*k, k), 4**k) for k in range(limit+1)]
        b = [a[k]/(4*k+1) for k in range(limit+1)]
        c = jet(N)
        bc = convolution(b, c, limit)
        assert bc[:N+1] == a[:N+1]
        # Denominators of every retained coefficient have only allowed primes.
        for coefficient in c:
            denominator = coefficient.denominator
            for p in range(2, 4*N+2):
                if prime(p):
                    while denominator % p == 0:
                        denominator //= p
            assert denominator == 1
        p = next_prime(4*N+5)
        for n in range(N+1, limit+1):
            err = bc[n] - a[n]
            for d in (1, 2, 5):
                assert err == 0 or 4*n*d + vp(err, p) >= 4*(N+1)*d
                checked += 1
        for s in range(1, 101):
            assert p**(s+1) > 4*N+4*s+5
            assert vp(4*N+4*s+5, p) <= s
    print(f"PASS: jets N=0..8, coefficient supports, {checked} finite tail fixtures")


def parity_checks():
    checked = passing = 0
    for p, mu, fh, fu, unit in product(
            (3, 7, 11), (-9, -5, -3, -1, 1, 3, 5, 9),
            range(-8, 13, 2), range(-8, 13, 2), (1, 2)):
        c = unit * Q(p)**(-mu)
        FH, FU = Q(p)**fh, (p+2)*Q(p)**fu
        detector = 1 + c*FH + c*c*FU*FU
        expected = min(0, -mu+fh, -2*mu+2*fu)
        actual = vp(detector, p)
        assert actual == expected and actual <= 0
        if actual == 0:
            assert vp(detector-1, p) > 0
        if mu > 0 and 2*actual > -mu:
            assert 2*fh > mu and 4*fu > 3*mu
            assert fh > 0 and fu > 0
            passing += 1
        checked += 1
    assert passing
    print(f"PASS: {checked} exact parity fixtures, {passing} successful formality cases")


def depth_checks():
    checked = 0
    for N, mu, a, b in product(range(9), (1, 3, 5, 9, 15), range(1, 9), range(1, 9)):
        e = (2*N+1)*(a+b) + mu//4 + 1
        assert 4*(e-(2*N+1)*(a+b)) > mu
        assert e+b >= 4*N+4
        d = a
        assert 2*(4*N+3)*d - 4*(2*N+1)*d == 2*d
        checked += 1
    print(f"PASS: {checked} all-depth rounding and canonical precision profiles")


def ec_add(P, T):
    if P is None:
        return T
    if T is None:
        return P
    x, y = P
    u, v = T
    if x == u and y == -v:
        return None
    slope = (3*x*x-2)/(2*y) if P == T else (v-y)/(u-x)
    z = slope*slope-x-u
    return z, -y+slope*(x-z)


def ec_mul(P, n):
    if n < 0:
        return ec_mul((P[0], -P[1]), -n)
    out = None
    while n:
        if n & 1:
            out = ec_add(out, P)
        P = ec_add(P, P)
        n >>= 1
    return out


def mod_add(P, T, p):
    if P is None:
        return T
    if T is None:
        return P
    x, y = P
    u, v = T
    if x == u and (y+v) % p == 0:
        return None
    slope = ((3*x*x-2)*pow(2*y, -1, p) if P == T
             else (v-y)*pow(u-x, -1, p)) % p
    z = (slope*slope-x-u) % p
    return z, (-y+slope*(x-z)) % p


def evaluate_jet(P, N):
    x, y = P
    w = 2/(x*x)
    value = Q(0)
    for coefficient in reversed(jet(N)):
        value = value*w + coefficient
    return (y/x)*value


def actual_points():
    P = (Q(9, 4), Q(-21, 8))
    checked = 0
    for N, p in ((0, 7), (1, 11), (2, 17), (3, 19), (4, 23)):
        assert p > 4*N+5
        modP = tuple(x.numerator*pow(x.denominator, -1, p) % p for x in P)
        order, modH = 0, None
        while True:
            order += 1
            modH = mod_add(modH, modP, p)
            if modH is None:
                break
            assert order <= 4*p
        H = ec_mul(P, order)
        assert H is not None and H[1]**2 == H[0]**3-2*H[0]
        d = -vp(H[0], p)//2
        assert d >= 1 and vp(H[0], p) == -2*d
        LH = evaluate_jet(H, N)
        assert vp(LH, p) == -d
        for m in (-3, -2, -1, 1, 2, 3):
            U = ec_mul(H, m)
            assert U is not None and U[1]**2 == U[0]**3-2*U[0]
            LU = evaluate_jet(U, N)
            assert vp(U[0], p) == -2*d and vp(LU, p) == -d
            assert vp(LH/LU-m, p) >= (4*N+4)*d
            for X in (Q(m), Q(m) + Q(p**((4*N+4)*d), p+1)):
                E = X*LU-LH
                C = E*E*(H[0]*U[0])**(2*N+1)
                c = Q(1, p)
                detector = 1+c/H[0]+c*c/(U[0]*U[0])
                assert vp(detector-1, p) > 0
                assert vp(E, p) >= (4*N+3)*d
                assert vp(C, p) >= 2*d
                assert vp(c*C, p) > 0
                assert vp(X-LH/LU, p) >= 4*N+4
                assert vp(order*X-order*m, p) >= 4*N+4
                checked += 1
    print(f"PASS: {checked} exact elliptic fixtures, N=0..4 at five good primes")


if __name__ == '__main__':
    series_checks()
    parity_checks()
    depth_checks()
    actual_points()
