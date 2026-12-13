#!/usr/bin/env python3
"""Exact identities in the two-root argument. See README.md for the proof."""
import json
import sympy as sp

a, b, r, c, d, l = sp.symbols("a b r c d l")
j, k = sp.symbols("j k")
checked = 0


def equal(left, right):
    global checked
    difference = sp.cancel(left - right)
    assert difference == 0, difference
    checked += 1


def specialize(forms, change):
    return [sp.cancel(f.subs(change)) for f in forms]


def interpolation(even):
    if even:
        h = l
        horizontal = (h, h)
        vertical = (h, h)
        p = h * a * (r + b**2) / r
        q = h * b * (r + a**2) / r
        U = h * (a**2 + b**2)
    else:
        horizontal = (a*(c+d), a*(c-d))
        vertical = (b*(d+c), b*(d-c))
        h = sp.sqrt(r*(c**2-d**2))
        p = c*(a**2+b**2) + 2*d*a*b
        q = d*(a**2+b**2) + 2*c*a*b
        U = c*a*(r+b**2) + d*b*(r+a**2)
    V = (h if even else sp.I*h) * (a**2-r)
    W = h * (b**2-r)
    for is_horizontal in (True, False):
        slot = a if is_horizontal else b
        other = b if is_horizontal else a
        pair = horizontal if is_horizontal else vertical
        X = specialize((U,V,W,p,q),{r:slot**2})
        u,v,w,P,Q = X
        equal(u, slot*(P if is_horizontal else Q))
        for sign, weight in zip((1,-1),pair):
            left = u + sign*slot*(Q if is_horizontal else P)
            equal(left,weight*(other + sign*slot)**2)
        equal(u*u - v*v, slot**2*P*P)
        equal(u*u - w*w, slot**2*Q*Q)
        equal(v*w, 0)
    for sb in (1, -1):
        for sa in (1, -1):
            t = sp.Symbol("t", nonzero=True)
            u,v,w,P,Q = specialize((U,V,W,p,q),{a:sa*t,b:sb*t,r:t*t})
            equal(v*v+w*w,0)
            equal(u,sa*t*P)
            equal(u,sb*t*Q)
            coeff = horizontal[0 if sa==sb else 1].subs(a,sa*t)
            equal(u,2*t*t*coeff)


def rank(forms):
    basis = [(i,j) for i in range(3) for j in range(3)]
    def coefficients(expr):
        polynomial = sp.Poly(sp.cancel(expr),a,b)
        assert set(polynomial.monoms()) <= set(basis)
        return [polynomial.coeff_monomial(m) for m in basis]
    return sp.Matrix([coefficients(f) for f in forms]).rank()


def main():
    equal(a*a*b*b-r*(a*a+b*b)+r*r,(a*a-r)*(b*b-r))
    for sign in (-1,1):
        image = (a*a*b*b, -(a*a+b*b), sp.S.One)
        for f in image:
            equal(f, f.subs({a:sign*b, b:sign*a},simultaneous=True))
            equal(f.subs(b,-sign*a),f.subs(b,-sign*a).subs(a,-a))
    # Write j = lambda_+(-a)/lambda_+(a), k = lambda_-(-a)/lambda_-(a).
    # The two product equalities give j*k = 1 and j = k.
    assert set(sp.solve_poly_system([j*k-1,j-k], j, k)) == {(1,1),(-1,-1)}
    for even in (True,False):
        interpolation(even)
    plane = [sp.S.One,a*a+b*b,a*a*b*b]
    rectangle = plane + [a*a-b*b]
    bases = [a*(b*b-i) for i in (1,2)] + [b*(a*a-i) for i in (1,2)]
    calc = {
        'two_nonconstant_coefficients': rank(plane + bases),
        'one_nonconstant_coefficient': rank(rectangle + bases[:2]),
        'even': rank(rectangle + [a*(b*b+i) for i in (1,2)]
                     + [b*(a*a+i) for i in (1,2)]),
        'odd_first_projection': rank(rectangle + [a*b] + [a*(b*b+i) for i in (1,2)]),
        'odd_second_projection': rank(rectangle + [a*b] + [b*(a*a+i) for i in (1,2)]),
    }
    assert tuple(calc.values()) == (7,6,8,7,7)
    print(json.dumps({'identities':checked, 'dimensions':calc}, indent=2))


if __name__ == "__main__":
    main()
