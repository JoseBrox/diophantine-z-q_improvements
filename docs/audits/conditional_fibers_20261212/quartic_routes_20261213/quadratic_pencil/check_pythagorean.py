#!/usr/bin/env python3
"""Check the signed conic interpolation and the aligned-class terminal."""

import json
from itertools import product

import sympy as sp

A, B, s, t, u, v, slope, a = sp.symbols("A B s t u v slope a", nonzero=True)
h, k, c, x, y = sp.symbols("h k c x y")
checks = 0


def equal(left, right=0):
    global checks
    assert sp.cancel(left-right) == 0, (left, right)
    checks += 1


def terminal():
    zeta = A*B
    U2 = (s*s+zeta)*(t*t+zeta)
    V, W = zeta-s*t, zeta+s*t
    p, q = B*(s+t), B*(s-t)
    equal(U2-V**2, A/B*p**2)
    equal(U2-W**2, A/B*q**2)
    equal(V**2+W**2-U2, (s*s-zeta)*(t*t-zeta))
    equal(U2.subs({s: 0, t: 0}), zeta**2)


def nodes():
    # Coordinates are U,V,W,p,q. Check both choices at each sign pair.
    grid = []
    count = 0
    for i, j in product((1, -1), repeat=2):
        for z in (1, -1):
            V, W = (z, 0) if i == j else (0, z)
            q, p = i*V/a, i*W/a
            equal(V, i*a*q)
            equal(W, i*a*p)
            equal(V, j*a*q)
            equal(W, -j*a*p)
            equal(1, V*V+W*W)
            count += 1
            if z == 1:
                grid.append([1, V, W, p, q])
    mat = sp.Matrix(grid)
    assert mat.rank() == 4
    assert mat*sp.Matrix([1, -1, -1, 0, 0]) == sp.zeros(4, 1)
    return dict(pairwise_intersections=count, grid_rank=mat.rank())


def conic(z):
    l, m = z+1, z-1
    U = h*l**2+k*m**2+c*l*m
    V = h*l**2+c*l*m
    W = k*m**2+c*l*m
    equal(U**2-V**2-W**2, (2*h*k-c**2)*l**2*m**2)
    equal(U-V-W, -c*l*m)
    return U, V, W


def interpolate():
    f = (s*s-u)*(t*t-v)
    df = sp.diff(f, u)+slope*sp.diff(f, v)
    equal(df.subs({s**2: u, t**2: v*y**2}), -v*(y*y-1))
    equal(df.subs({t**2: v, s**2: u*x**2}), -u*slope*(x*x-1))
    V = (h+c)*(x*x+y*y)-2*c+2*h*x*y
    W = (k+c)*(x*x+y*y)-2*c-2*k*x*y
    aq = (h+c)*(x*y*y+x*x*y)+(h-c)*(x+y)
    ap = (k+c)*(x*y*y-x*x*y)+(k-c)*(x-y)
    U = V+W-c*(x*x+y*y-2)
    for i in (1, -1):
        for var, other, sign in ((x, y, i), (y, x, -i)):
            U0, V0, W0 = conic(i*other)
            for form, value in zip([U, V, W, aq, ap], [U0, V0, W0, i*V0, sign*W0]):
                equal(form.subs(var, i), value)


def rank_and_constants():
    polynomials = [sp.S.One, s*s+t*t, s*s*t*t, s*t, s*t*t+s*s*t, s+t,
                   s*t*t-s*s*t, s-t]
    monomials = [s**i*t**j for i, j in product(range(3), repeat=2)]
    matrix = sp.Matrix([[sp.Poly(p, s, t).coeff_monomial(m)
                         for m in monomials] for p in polynomials])
    assert matrix.rank() == 8
    lam, mu = sp.symbols("lam mu")
    variants = []
    for z in (lam, mu):
        ratio = (u+z)/(u-z)
        equal(u*(ratio-1), z*(ratio+1))
        variants.append([ratio, sp.S.NegativeOne])
    limits = []
    for i, j in product(*variants):
        val = sp.limit(i*j, u, sp.oo)
        assert val in (-1, 1) and val != sp.Rational(1, 2)
        limits.append(int(val))
    return dict(sum_dimension=matrix.rank(), limits_at_infinity=limits)


if __name__ == "__main__":
    terminal()
    incidence = nodes()
    interpolate()
    dimensions = rank_and_constants()
    print(json.dumps(dict(identities=checks, **incidence, **dimensions), indent=2))
