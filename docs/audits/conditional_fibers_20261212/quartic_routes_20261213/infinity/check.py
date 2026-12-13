#!/usr/bin/env python3
"""Elementary computations from the six-witness local-points argument."""

from fractions import Fraction
from itertools import combinations_with_replacement
import json

import sympy as sp


def elimination():
    L, M, N, u, v, h, z = sp.symbols("L M N u v h z")
    z0 = 2*L*u-N
    disc = z*z-N*N+4*h*L*M
    assert sp.expand(disc.subs(z, z0)-4*L*(u*(L*u+M*v-N)-M*(u*v-h))) == 0
    u0, v0 = (N+z)/(2*L), (N-z)/(2*M)
    assert sp.cancel(L*u0+M*v0-N) == 0
    assert sp.cancel(u0*v0-h+disc/(4*L*M)) == 0
    t, r, s, D, Z, u, v = sp.symbols("t r s D Z u v")
    rows = (r*s-D, r**2+s**2-D*Z-t, u*v-t, (D-Z)*(u-v)+4*(u+v))
    ans = sp.Matrix(rows).jacobian([D, Z, u, v]).det()
    assert sp.expand(ans-D*((4-D+Z)*v-(4+D-Z)*u)) == 0
    return 4


def degree_lists():
    items = [(d, m) for d in range(2, 5) for m in range(2, 5)]
    out = [v for k in (1, 2) for v in combinations_with_replacement(items, k)
           if sum(d*m for d, m in v) == 8]
    assert out == [((2, 4),), ((4, 2),), ((2, 2), (2, 2))]
    assert all(m % 2 == 0 for x in out for d, m in x)
    return out


def examples(precision=32):
    count = 0
    for p in sp.primerange(3, 300):
        for exact in (True, False):
            t = (1+p)**2-1 if exact else p
            assert t % p == 0 and t % (p*p) != 0
            if exact:
                v = p+1
            else:
                v = 1
                for d in range(1, precision):
                    v = (v-(v*v-1-t)*pow(2*v, -1, p**(d+1))) % p**(d+1)
            u = Fraction(t, v)
            r, s = 1, Fraction(t-1, 4+8*t)
            L = r*s
            Z = (r*r+s*s-t)/L
            assert L-Z == 4+8*t
            residuals = [r*s-L, r*r+s*s-L*Z-t, u*v-t, (L-Z)*(u-v)+4*(u+v)]
            for error in residuals:
                if exact:
                    assert error == 0
                else:
                    assert error.numerator % p**precision == 0 and error.denominator % p
            determinant = L*((4-L+Z)*v-(4+L-Z)*u)
            assert determinant.denominator % p and determinant.numerator % p**2 != 0
            count += 1
    return dict(pairs=count//2, precision=precision)


if __name__ == "__main__":
    print(json.dumps(dict(identities=elimination(), divisors=degree_lists(),
                          examples=examples()), indent=2))
