#!/usr/bin/env python3
"""Exact finite regressions; no abc or BB realization is tested."""
from fractions import Fraction as Q
from math import isqrt
import json

G = (Q(2), Q(2))

def on(P, c):
    return P is None or P[1]**2 == P[0]**3 + c

def plus(P, R, c):
    if P is None:
        return R
    if R is None:
        return P
    x, y = P
    u, v = R
    if x == u and y == -v:
        return None
    m = 3*x*x/(2*y) if x == u else (v-y)/(u-x)
    X = m*m-x-u
    S = (X, m*(x-X)-y)
    assert on(S, c)
    return S

def phi(P):
    if P is None:
        return None
    x, y = P
    return x-16/x**2, y*(1+32/x**3)

def val(a, p):
    if not a:
        return float("inf")
    n, d = a.numerator, a.denominator
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    while d % p == 0:
        d //= p
        e -= 1
    return e

def dyad(a):
    n, d = a.numerator, a.denominator
    while n % 2 == 0:
        n //= 2
    while d % 2 == 0:
        d //= 2
    return val(a, 2) % 2, n*d % 8

def scalar(a, b, l):
    u = b-16/b**2
    return l/(a*(1+u*u)**2)

def main():
    P, Pp = [None], [None]
    for h in range(1, 25):
        P.append(plus(P[-1], G, -4))
        Pp.append(plus(Pp[-1], phi(G), 108))
        assert phi(P[h]) == Pp[h]
        assert on(Pp[h], 108)
    menu = [Q(256*r, 11**4) for r in (1, 2, 3, 6, 7, 14, 21, 42)]
    assert len({dyad(l) for l in menu}) == 8
    prepared = clearing = local = margins = 0
    for h in range(1, 9):
        a = P[h][0]
        for m in range(1, 4):
            b = P[h*m][0]
            ls = [l for l in menu if dyad(scalar(a, b, l)) == (0, 7)]
            assert len(ls) == 1
            l = ls[0]
            e = scalar(a, b, l)
            assert 0 < e < 1 and val(e, 2) >= 4
            assert isqrt(e.denominator)**2 == e.denominator
            prepared += 1
            T = b**4+(b**3-16)**2
            N, D = l*b**8, a*T*T
            assert e == N/D
            v, w = Q(h+1,m+1), Q(m-1,h+2)
            R = D*(D-N)*(D*D*v**4-N*N)*(D*D*w**4-N*N)
            assert R == D**6*(1-e)*(v**4-e*e)*(w**4-e*e)
            clearing += 1
    primes = (5,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
    for h in range(1, 13):
        for j in range(1, 13):
            a, b = P[h][0], P[j][0]
            e = scalar(a,b,menu[0])
            for p in primes:
                d = val(a,p)
                if d > 0 and d % 2 == 1 and val(Pp[j][0],p) >= 0:
                    assert val(e,p) < 0 and val(e,p) % 2 == 1
                    local += 1
    assert local > 0
    for h in range(2, 201):
        for g in range(1, h//2+1):
            assert 5*h*h > 12*g*g
            margins += 1
    print(json.dumps(dict(isogeny_multiples=24, prepared_divisible_pairs=prepared,
                          terminal_clearings=clearing, local_rejection_profiles=local,
                          strict_margin_profiles=margins), sort_keys=True))

if __name__ == "__main__":
    main()
