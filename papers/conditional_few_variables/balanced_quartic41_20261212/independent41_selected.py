#!/usr/bin/env python3
"""Join actual smooth contact values to exact reference-point comparison lifts."""

import json

from sympy import Rational as R, symbols

from check_balanced import K, genuine, reference, rho, root, slots, vp

from independent41 import (C, CONTACTS, D, FIXTURES, add, b, chart_coordinates,
                           constants, contact_forms, coordinates, equations,
                           multiply, norm, scale, trace)


def rational_coordinates(values):
    return tuple((R(value.a), R(value.b)) for value in values)


def depth(value, prime):
    return vp(R(value), prime)


def chart_for_input(fixture, n, a, z, prime):
    q, auxiliary, scale_prime, weight, base = constants(fixture)
    k = (q*auxiliary)**2
    f = R(base+8*(k*scale_prime**2*n**4+scale_prime*(
        trace(multiply(weight, add(a, scale(-1, multiply(D, z)))))+6*k*n*n)), q*q*auxiliary)
    if depth(f, prime) < 0:
        return None
    ym = symbols('y')
    for c in CONTACTS:
        for step in (1, 2):
            x = R(c+step*prime)
            g_y, n_y, _, _ = chart_coordinates((1, x, ym, x*ym))
            y_linear = (n_y-f*g_y).expand()
            if not y_linear.coeff(ym):
                continue
            y = -y_linear.subs(ym, 0)/y_linear.coeff(ym)
            g, N, zc, tc = chart_coordinates((1, x, y, x*y))
            if not g or depth(g, prime) or depth(y, prime) < 0:
                continue
            m = tuple(value/g for value in (1, x, y, x*y))
            L = (5-x-y)/g
            if not L or depth(L, prime):
                continue
            l1, l2, l3, l4 = contact_forms(m)
            Q = l1*l2/L
            u = 5*q*C*l1*l2*l3*l4/L**3
            if depth(u, prime) != 1:
                continue
            assert f == N/g and depth(7*u*L, prime) == 1
            return (f, zc/g, tc/g, Q, u), L
    return None


def selected_lift(fixture, prime, label, n):
    points = reference(label)
    H, V_ref, S, T, A, B, E = points
    d_i = slots(E, prime)
    assert d_i[0] == d_i[1] > 0
    d = d_i[0]
    if n:
        carrier = genuine(n, H, V_ref, False)
    else:
        lifted_square_root = root(prime)
        slot2_idempotent = (1-rho/lifted_square_root)/2
        W0 = A+B+(4-2*rho)
        ps = (1-slot2_idempotent)*(W0-1)+slot2_idempotent/(W0-1)
        hs = 1/ps
        carrier = ps+1, -hs-1, hs, K(0), K(1), K(0)
    A, B, E = rational_coordinates((A, B, E))
    s, t, h, w, a, z = rational_coordinates(carrier)
    result = chart_for_input(fixture, n, a, z, prime)
    if result is None:
        return None
    chart, L = result
    u = chart[-1]
    ps = add(h, s, t)
    c0, c1 = add(s, h, scale(-1, add(A, B, b)))
    j = trace(add(ps, scale(-1, B)))
    mv = norm(E)/u
    rr = mv+norm(A)+2*norm(B)
    y0, y1 = c0*c0/u, c1*c1/u
    b0, b1 = y0+rr*rr, y1+j*j
    gv = b0*b0+u*b1*b1+2*u*u
    assert gv != 0
    tp = u+1/gv
    e = 7*u*L/tp**2
    assert min(depth(c0, prime), depth(c1, prime)) >= d
    assert min(depth(j, prime), depth(rr, prime), depth(gv, prime)) >= 0
    assert depth(tp, prime) <= 0 and depth(e, prime) == 1+2*depth(gv, prime)
    field_values = tuple(v for value in rational_coordinates((S, T, points[4], *carrier)) for v in value)
    values = (n, n*n, *field_values, *chart, mv, rr, y0, y1, b0, b1, b1*b1, gv, tp)
    assigned = dict(zip(coordinates[:len(values)], values, strict=True))
    assert all(row.xreplace(assigned) == 0 for row in equations(fixture)[:-5])
    return dict(q=fixture[0], Lambda=fixture[2], contact_prime=prime, reference_label=label,
                input=n, formal_depth=d, score_depth=depth(e, prime), rows=26)


def main():
    results = []
    unavailable = []
    for fixture in FIXTURES:
        for prime, label in ((41, 13), (313, 18)):
            for n in (-1, 0, 1):
                result = selected_lift(fixture, prime, label, n)
                if result:
                    results.append(result)
                else:
                    unavailable.append((fixture[2], prime, n))
    assert len(results) >= 15
    assert {r['Lambda'] for r in results if r['input'] == 0} == {f[2] for f in FIXTURES}
    print(json.dumps(dict(status='PASS', tests=results, unavailable_charts=unavailable), indent=2))


if __name__ == '__main__':
    main()
