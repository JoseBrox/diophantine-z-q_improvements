#!/usr/bin/env python3
"""Independent exact reconstruction of the abc48 coefficient recipe."""

from collections import defaultdict
from functools import reduce
import hashlib
from itertools import product
import json
from math import gcd

from sympy import Poly, QQ, ZZ, expand, invert, symbols
from sympy.polys.rings import ring


NAMES = (
    'X S0 S1 T0 T1 A0 A1 H0 s0 s1 t0 t1 Y0 Y1 Z0 Z1 h0 h1 d0 d1 '
    'Lr0 Lr1 Pr0 Pr1 Qr0 Qr1 X2 X4 Ws0 Ws1 Tp P0 Q0 p0 q0 L0 U0 V0 Ds '
    'u M z rx ry sx sy F Hy'
).split()
RHO = symbols('rho')
MODULUS = Poly(RHO**2 - 2, RHO, domain=QQ)
CONTACTS = (1, 4, 7, 8)


def split(expression):
    reduced = Poly(expression, RHO).rem(MODULUS)
    return reduced.nth(0), reduced.nth(1)


def conjugate(expression):
    return expression.subs(RHO, -RHO)


def g(r, s):
    return s**2 - 130*r*s + 5073*s - 55120*r + 50176


def contact_product(w):
    return reduce(lambda a, b: a*b, (w**2 - r**2 for r in CONTACTS), 1)


def build(x):
    def field(name):
        return x[name + '0'] + RHO*x[name + '1']

    S, T, A, s, t, Y, Z, h, d, Ws = map(field, ('S', 'T', 'A', 's', 't', 'Y', 'Z', 'h', 'd', 'Ws'))
    L, P, Q = map(field, ('Lr', 'Pr', 'Qr'))
    X, X2, X4, H0, u, Tp, Ds, B, M, z = (x[n] for n in ('X', 'X2', 'X4', 'H0', 'u', 'Tp', 'Ds', 'B', 'M', 'z'))
    P0, Q0, p0, q0, L0, U0, V0 = (x[n] for n in ('P0', 'Q0', 'p0', 'q0', 'L0', 'U0', 'V0'))
    rx, ry, sx, sy, F, Hy = (x[n] for n in ('rx', 'ry', 'sx', 'sy', 'F', 'Hy'))
    a = 1 + RHO
    b = 4 - 2*RHO
    delta = a-b**2
    D = a*delta
    D_inverse = invert(Poly(D, RHO, domain=QQ), MODULUS).as_expr()
    assert split(D) == (11, -6)
    assert split((23 + 17*RHO)*delta) == (49, 0)
    assert split(D*conjugate(D)) == (49, 0)
    Br = A+S+T
    Er = -A-T-b
    Vr = S+A+b
    p = h+s+t
    J = Er*Y*D_inverse
    K = Er*Z*D_inverse
    field_rows = {
        'reference.product': A*Br-a,
        'reference.inverse': Er*Vr-delta,
        'joint.firstProduct': A*d-p*Y,
        'joint.secondProduct': Br*d-h*Z,
        'joint.secant': (23+17*RHO)*(delta*(Br*Y+A*Z)-(s-t)*h+t**2),
        'joint.scale': X4-d*(s-t)+delta*Y*Z,
        'receiver.P': u*P-(s-S)**2,
        'receiver.Q': u*Q-conjugate(t-T)**2,
        'receiver.L': D*(L-J-P**2),
        'receiver.W': 49*(u*Ws-u**2-u*L-3*conjugate(K)-Q**2),
    }
    rows = {f'{name}.{idx}': part for name, row in field_rows.items()
            for idx, part in enumerate(split(row))}
    norm_offset, norm_irrational = split((Ws-u)*(conjugate(Ws)-u))
    assert norm_irrational == 0
    rows.update({
        'height.halfTrace': H0-split(h*p)[0],
        'height.inputSquare': X2-X**2,
        'height.inputFourth': X4-X2**2,
        'sharedD': Ds*(Ws+conjugate(Ws))-norm_offset,
        'scaledGate': (Tp-u)*(u+Ds)-u,
        'projective.P': p0**2-7*u*P0,
        'projective.Z': q0**2-7*u*Q0,
        'projective.L': L0-1+P0*Q0,
        'projective.UV': U0*V0-Tp**2+7*u,
        'projective.ratio': (L0+P0-Q0)*U0-(L0-P0+Q0)*V0,
        'height.source': M-B-8*(X4**2+4*H0**2),
        'contact.rx': rx-(M+16-z)**2,
        'contact.ry': ry-(M+16+z)**2,
        'contact.sx': sx-rx**2,
        'contact.sy': sy-ry**2,
        'contact.F': u*F-g(rx, sx),
        'contact.Hy': Hy*sy-g(ry, sy),
        'contact.harmonic': F*Hy-Hy**2-3*u*F,
    })
    assert len(rows) == 38
    return rows


def sparse_sum(rows):
    coefficients = defaultdict(int)
    for row in rows:
        terms = list(row.items())
        for left, right in product(terms, repeat=2):
            monomial = tuple(a+b for a, b in zip(left[0], right[0], strict=True))
            coefficients[monomial] += left[1]*right[1]
    return {key: value for key, value in coefficients.items() if value}


def census(terms):
    used_coordinates = {i for monomial in terms for i, exponent in enumerate(monomial[:-1]) if exponent}
    coordinate_terms = {monomial[:-1] for monomial in terms}
    return dict(
        terms=len(terms), coordinate_profiles=len(coordinate_terms), variables=len(used_coordinates),
        coordinate_degree=max(sum(monomial[:-1]) for monomial in terms),
        content=reduce(gcd, (int(coefficient) for coefficient in terms.values()), 0),
        max_abs_coefficient=max(abs(int(coefficient)) for coefficient in terms.values()),
        exponent_coefficient_sha256=hashlib.sha256(json.dumps(
            sorted((key, int(value)) for key, value in terms.items()), separators=(',', ':'),
        ).encode()).hexdigest(),
    )


def main():
    domain, *coordinates = ring(NAMES+['B'], ZZ)
    x = dict(zip(NAMES+['B'], (v.as_expr() for v in coordinates), strict=True))
    polynomials = {name: domain.from_expr(expression) for name, expression in build(x).items()}
    assert len(NAMES) == 48
    for name, row in polynomials.items():
        assert row and max(sum(monomial[:-1]) for monomial in row) <= 2, name
    assert [name for name, row in polynomials.items() if row.degree(coordinates[0]) > 0] == ['height.inputSquare']
    first = sparse_sum(polynomials.values())
    assert first == dict(sum((row**2 for row in polynomials.values()), domain.zero))
    assert first[(4,)+(0,)*48] == 1
    assert max(monomial[-1] for monomial in first) == 2
    fixtures = []
    for anchor in (1, 9, 65):
        evaluation = defaultdict(int)
        for monomial, coefficient in first.items():
            no_parameter = monomial[:-1]+(0,)
            evaluation[no_parameter] += coefficient*anchor**monomial[-1]
        fixtures.append(dict(B=anchor, **census({m: c for m, c in evaluation.items() if c})))
    w = symbols('w')
    assert expand(contact_product(w)-g(w**2, w**4)) == 0
    # The numerator of c is G(y)^2+3 y^8 G(x), whose leading z coefficient is 4.
    a_star, z = symbols('a_star z')
    numerator = Poly(contact_product(a_star+z)**2+3*(a_star+z)**8*contact_product(a_star-z), z)
    assert numerator.degree() == 16 and numerator.LC() == 4
    print(json.dumps(dict(status='PASS', rows=len(polynomials), parametric=census(first), fixtures=fixtures), indent=2))


if __name__ == '__main__':
    main()
