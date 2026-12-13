#!/usr/bin/env python3
"""Verify the alternate terminal and the unscaled carrier identities."""

import json
from fractions import Fraction

from sympy import Matrix, Rational, expand, factor, groebner, hessian, simplify, symbols


def verify_terminal():
    m, l, n, p, j = symbols("m l n p j")
    relation = groebner([2*m*m-l*l-j, 2*n*n-p*p-j], l, p, m, n, j)

    def zero(value):
        assert relation.reduce(expand(value))[1] == 0

    x, y = n+l, p-m
    t, u, z = m*p-j, l*n+j, m*n+l*p
    f = (m*m-l*l)*(n*n-p*p)
    zero(t*t-j*y*y-2*f)
    zero(u*u-j*x*x-2*f)
    zero(z*z-(t+u)**2-f)
    for sign in (-1, 1):
        assert expand(z+sign*(t+u)-(m+sign*l)*(n+sign*p)) == 0

    X, Y, Z, T, U, c, d = symbols("X Y Z T U c d")
    s = Z*Z-(T+U)**2
    q0, q1 = T*T-j*Y*Y-2*s, U*U-j*X*X-2*s
    det = factor((hessian(c*q0+d*q1, (X, Y, Z, T, U))/2).det())
    assert det == -2*c*d*j*j*(c+d)*(c+2*d)*(2*c+d)
    basepoint_det = simplify(Matrix([[2*m/l, 1], [-1, -2*l/m]]).det())
    assert basepoint_det == -3

    tq, sq, uq, vq = 2*m*n-l*p, m*p-n*l, 2*m*n+l*p, m*p+n*l
    zero(tq*tq-2*sq*sq-j*j)
    zero(uq*uq-2*vq*vq-j*j)
    zero((3*tq-uq-4*sq)*(3*tq-uq+4*sq)-16*f)
    zero((tq+j)*(uq+j)-2*j*(m+n)**2)

    fixtures = []
    for m, l, n, p, a, b, d in (
        (2, 1, 2, 1, Rational(14), Rational(1, 2), Rational(3, 5)),
        (2, 1, 4, 5, Rational(7, 3), Rational(3), Rational(1, 2)),
        (3, 1, 3, -1, Rational(17), Rational(1), Rational(2)),
    ):
        j = a*b
        assert 2*m*m-l*l == 2*n*n-p*p == j
        f = (m*m-l*l)*(n*n-p*p)
        h = f*d*d
        x, y, xp, yp = [d*k*s for k in (b, a) for s in (n+l, p-m)]
        t, u, z = (d*k for k in (m*p-j, l*n+j, m*n+l*p))
        assert b*xp == a*x and b*yp == a*y
        assert t*t-y*yp == u*u-x*xp == 2*h
        assert z*z-(t+u)**2 == h
        fixtures.append([str(j),str(h)])

    a, b, t, s, y = Fraction(1, 7), 1, -3, 2, -28
    x, u = t+b, y-b
    score = Fraction((3*t-u-4*s)*(3*t-u+4*s), 16)
    assert t*t-2*s*s == b*b and x*y == 2*(b/a)*4
    assert score == 21 and score % 7 == 0 and score % 49 != 0
    assert (a*b).denominator == 7
    return {
        "pencil_determinant": str(det),
        "basepoint_jacobian": int(basepoint_det),
        "exact_fixtures_zeta_H": fixtures,
        "quotient_leak": {"A":str(a),"B":b,"t":t,"s":s,"y":y,"u":u,"F":int(score)},
    }


def verify_carrier():
    r, e, w, W, s, t, L, j, theta = symbols("r e w W s t L j theta")
    D, u, v, ell, z = w+r/2, s+t, s-t, 2*L+w+r, w*w-r*r/2
    f0, f1 = r*e-2*j*W**2, 4*w*w-r*r-e*e/j
    ms, mt = theta*s*s-L*(L+r), theta*t*t-L*(L+2*D)-r*D
    assert expand(theta*(u*u+v*v)+w*w-ell*ell-2*(ms+mt)) == 0
    assert expand(theta*u*v+ell*w-z-(ms-mt)) == 0
    assert expand(z*z-w**4+j*W**4 + r*r*f1/4 + (r*e+2*j*W*W)*f0/(4*j)) == 0
    x, S = r*D/W**2, r/W
    assert expand(W**4*(x*(x-S*S)-j) - r*r*f1/4 - (r*e+2*j*W*W)*f0/(4*j)) == 0
    assert simplify((2*x-S*S)/S-2*w/W) == 0
    return {"symbolic_identities": 5}


if __name__ == "__main__":
    print(json.dumps({"terminal":verify_terminal(),"carrier":verify_carrier()},indent=2))
