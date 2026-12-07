#!/usr/bin/env python3
"""Exact scalar examples for the many-contact substitution, not an arithmetic theorem test."""
from fractions import Fraction as Q
from math import gcd, prod

P = (2, 3, 7, 17, 67, 113, 233)
K = prod(P)**8
T = (1224 * (67**2 + 1))**2


def v(x, p):
    x = Q(x)
    assert x
    def vp(n):
        n = abs(n)
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        return e
    return vp(x.numerator) - vp(x.denominator)


def old(x):
    X = prod(x-i for i in range(466))
    tau = 1+X*X
    beta = 1632*tau+845
    q = T*beta*(beta-1)/((beta-2401)*(32*beta+343))
    return tau, q


def rho(q):
    return Q(49, 81)*102**2*67**3*7*q/(1+7*q)**2


def lin(x, sign, i):
    return 1+K*(i+sign*x)


def main():
    polar = fixed = transforms = 0
    for p in (19,47,1009):
        assert K*T % p and 1632*32 % p
        for e in (1,2,4):
            x = Q(1,p**e)
            tau,q = old(x)
            assert v(q,p) == 0 and v(tau,p) == -932*e
            for m in (1,2,4):
                for sign in (-1,1):
                    qm = q*tau*prod(lin(x,sign,i) for i in range(1,4*m+2))
                    assert v(qm,p) == -(933+4*m)*e
                    assert v(rho(qm),p) == (933+4*m)*e
                    polar += 1
    for x in map(Q,(-1,0,466)):
        tau,q = old(x)
        sign = 1 if x >= 0 else -1
        for m in (1,2,4):
            mul = tau*prod(lin(x,sign,i) for i in range(1,4*m+2))
            assert mul >= 1
            for p in P:
                assert mul == 1 or v(mul-1,p) >= (3 if p==2 else 2)
                fixed += 1
    for x in (Q(1,19),Q(-2,47),Q(9,4)):
        for sign in (-1,1):
            for i in (1,5,9,13):
                w = -sign*x-i-Q(1,K)
                assert w and all(w-j for j in range(4))
                value = prod(lin(x,sign,i+j) for j in range(4))
                assert value == K**4*prod(w-j for j in range(4))
                u = -6/w
                assert 36*prod(w-j for j in range(4))/w**4 == (u+6)*(u+3)*(u+2)
                assert gcd(x.numerator,x.denominator)==1
                transforms += 1
    print(f'PASS: {polar} polar-depth cases, {fixed} fixed-place congruences, {transforms} twist transformations')


if __name__ == '__main__':
    main()
