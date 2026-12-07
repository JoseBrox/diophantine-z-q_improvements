#!/usr/bin/env python3
"""Exact arithmetic in the quadratic-twist count and the small-support constant."""
from fractions import Fraction

from itertools import combinations, product
from math import lcm, prod


def elementary_checks():
    S = (2, 3, 5, 7, 11, 13, 17, 37, 41, 2399)
    B = prod(S)
    CN = 2**68 * 3**16 * 5**16 * 7**4
    c0 = Fraction(74_712_001, 10**6)
    assert B == 1_857_890_364_330
    # e^29 > (27/10)^29 > B, as the first six terms of exp(1) exceed 2.7.
    assert sum((Fraction(1, d) for d in (1, 1, 2, 6, 24, 120))) > Fraction(27, 10)
    assert Fraction(27, 10)**29 > B
    euler_S = prod(Fraction(p+1, p) for p in S)
    assert c0 * CN * B**2 * euler_S * 29 < 2**237

    primes = (19, 23, 31, 43, 47)
    tested = 0
    for w in range(len(primes)+1):
        for support in combinations(primes, w):
            M = prod(support)
            quotient = prod((Fraction(p+1, p) for p in support), start=Fraction(1))
            assert quotient <= 2**w <= M
            assert 1152 * B*M * 2**w < (B*M)**2
            for exponents in product(range(3), repeat=w):
                level = prod(p**k for p,k in zip(support, exponents))
                elevated = lcm(level, M**2)
                assert elevated == M**2
                for s in (1, 2, 4, 8, 64):
                    phi = 1 if s == 1 else s//2
                    assert Fraction(2*s, phi*2**w) <= Fraction(4, 2**w)
                tested += 1
    return tested


if __name__ == '__main__':
    print(f'{elementary_checks()} support/level profiles; exact 237-bit bound passed.')
