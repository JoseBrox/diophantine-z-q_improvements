#!/usr/bin/env python3
"""Independent exact coefficient and gate checks for the balanced quartic 41."""

from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, lcm, prod
from random import Random

from sympy import Matrix, Poly, Rational as R, ZZ, cancel, expand, isprime, symbols


FIXTURES = (
    (29, 13, 5279, 2, 1, 10),
    (197, 61, 72103, 5, -1, 10),
    (421, 101, 255127, 7, -2, 10),
)
CONTACTS = (1, 2, 4, 3)
C = 3024**2
X, X2 = symbols('X X2')
field_names = ('S', 'T', 'A', 's', 't', 'h', 'w', 'a', 'z')
field_coordinates = tuple(symbols(f'{name}0 {name}1') for name in field_names)
F, Zc, Tc, Q, u = contact = symbols('F Zc Tc Q u')
M, Rg, Y0, Y1, B0, B1, G1, G, Tp = gate = symbols('M R Y0 Y1 B0 B1 G1 G Tp')
Pp, Qp, pp, qp, Kp, Up, Vp = pole = symbols('Pp Qp pp qp Kp Up Vp')
coordinates = (X, X2, *(x for pair in field_coordinates for x in pair), *contact, *gate, *pole)


def add(*pairs):
    return tuple(map(sum, zip(*pairs, strict=True)))


def scale(k, value):
    return tuple(k*v for v in value)


def multiply(left, right):
    a, b = left
    c, d = right
    return a*c+2*b*d, a*d+b*c


def norm(value):
    a, b = value
    return a*a-2*b*b


def trace(value):
    return 2*value[0]


def inverse(value):
    a, b = value
    return R(a, norm(value)), R(-b, norm(value))


def chart_coordinates(m):
    m00, m10, m01, m11 = m
    return m11+6*m10-9*m01-55*m00, m11+R(11, 2)*m10-10*m01-55*m00, m00, m10


def chart_plane(values):
    f, z, t = values
    m01 = 1-f-t/2
    return z, t, m01, 1-6*t+9*m01+55*z


def contact_forms(m):
    m00, m10, m01, m11 = m
    return [m11-c*(m10+m01)+c*c*m00 for c in CONTACTS]


a0 = (1, 1)
b = (4, -2)
D = (11, -6)


def constants(fixture, base=8):
    q, auxiliary, prime, weight0, weight1, denominator = fixture
    return q, auxiliary, prime, (R(weight0, denominator), R(weight1, denominator)), base


def equations(fixture, base=8):
    q, aux, prime, lam, base = constants(fixture, base)
    S, T, A, s, t, h, w, a, z = field_coordinates
    B = add(A, S, T)
    E = scale(-1, add(A, T, b))
    V = add(S, A, b)
    p = add(h, s, t)
    s_minus_t = add(s, scale(-1, t))
    reference = add(multiply(A, B), scale(-1, a0))
    inverse_reference = add(multiply(E, V), multiply(b, b), scale(-1, a0))
    first_secant = add(a, scale(-1, multiply(h, p)))
    chord = add(multiply(D, multiply(add(h, p), w)),
                scale(-1, multiply(s_minus_t, h)), multiply(t, t))
    reciprocal = add(z, scale(-1, multiply(w, add(s_minus_t, scale(-1, multiply(D, w))))))
    secant_scale = add(multiply(a, z), (-X2**2, 0))
    k = (q*aux)**2
    source = q*q*aux*F-base-8*(k*prime*prime*X2**2
                             + prime*(trace(multiply(lam, add(a, scale(-1, multiply(D, z)))))+6*k*X2))
    m00, m10, m01, m11 = m = chart_plane((F, Zc, Tc))
    L = 5*m00-m10-m01
    l1, l2, _, l4 = contact_forms(m)
    d0, d1 = add(s, h, scale(-1, add(A, B, b)))
    return (
        X2-X**2, *reference, *inverse_reference, *first_secant, *chord, *reciprocal, *secant_scale,
        source, m00*m11-m10*m01, L*Q-l1*l2, L*u-5*q*C*Q*(Q+3*l4+l1),
        u*M-norm(E), Rg-M-norm(A)-2*norm(B), u*Y0-d0*d0, u*Y1-d1*d1,
        B0-Y0-Rg*Rg, B1-Y1-trace(add(p, scale(-1, B)))**2, G1-B1*B1,
        G-B0*B0-u*G1-2*u*u, (Tp-u)*G-1,
        pp*pp-7*u*Pp, qp*qp-7*u*Qp, (L+Pp)*Up-(L+Qp)*Kp,
        (L-Pp)*Vp-(L-Qp)*Kp, Up*Vp-Tp*Tp+7*u*L,
    )


def check_identities():
    S, T, A, s, t, h, w, a, z = field_coordinates
    p = add(h, s, t)
    r = scale(-1, add(h, t, multiply(D, w)))
    a_delta = add(a, scale(-1, multiply(h, p)))
    z_delta = add(z, scale(-1, multiply(w, add(s, scale(-1, add(t, multiply(D, w)))))))
    chord = equations(FIXTURES[0])[7:9]
    for value in add(multiply(r, r), scale(-1, a), multiply(D, z),
                     a_delta, scale(-1, multiply(D, z_delta)), scale(-1, chord)):
        assert expand(value) == 0

    m = symbols('m00 m10 m01 m11')
    l1, l2, l3, l4 = contact_forms(m)
    L = 5*m[0]-m[1]-m[2]
    assert expand(l3*l4-l1*l2-L*(3*l4+l1)) == 0
    assert chart_coordinates(chart_plane((F, Zc, Tc))) == (1, F, Zc, Tc)
    x, y = symbols('x y')
    g, n, _, _ = chart_coordinates((1, x, y, x*y))
    assert expand(g.subs(y, 5-x)+(x-10)**2) == 0
    assert n.subs({x: 10, y: -5}) == g.subs({x: 10, y: -5}) == 0
    assert n.subs({x: 11, y: -R(11, 2)}) == g.subs({x: 11, y: -R(11, 2)}) == 0
    assert C == prod((10-c)*(-5-c) for c in CONTACTS)
    t0 = 5-x-y
    product8 = prod((x-c)*(y-c) for c in CONTACTS)
    Q0 = (x-1)*(y-1)*(x-2)*(y-2)/(g*t0)
    l1, _, _, l4 = contact_forms((1/g, x/g, y/g, x*y/g))
    u0 = 5*Q0*(Q0+3*l4+l1)*g/t0
    assert cancel(u0-5*product8/(g*t0**3)) == 0


def polynomial_data(fixture):
    integer_rows = []
    combined = defaultdict(int)
    quartic = 0
    for expression in equations(fixture):
        scale_factor, polynomial = Poly(expression, *coordinates).clear_denoms(convert=True)
        terms = polynomial.as_dict()
        assert scale_factor == lcm(*(c.q for c in Poly(expression, *coordinates).coeffs()))
        assert polynomial.total_degree() <= 2 and terms
        integer_rows.append(polynomial)
        quartic += polynomial*polynomial
        for (m1, c1), (m2, c2) in product(terms.items(), repeat=2):
            combined[tuple(a+b for a, b in zip(m1, m2, strict=True))] += c1*c2
    combined = {m: int(c) for m, c in combined.items() if c}
    assert len(integer_rows) == 31 and quartic.total_degree() == 4
    assert combined == quartic.as_dict()
    assert len(coordinates) == 41 and len({i for m in combined for i, e in enumerate(m) if e}) == 41
    assert combined[(4,)+(0,)*40] == gcd(*combined.values()) == 1
    assert all(row.degree(X) == 0 for row in integer_rows[1:])
    q, auxiliary, prime, *_ = fixture
    rng = Random(prime)
    for mod, _ in product((2, 3, q, auxiliary, prime), range(5)):
        assignment = tuple(rng.randrange(mod) for _ in coordinates)
        def evaluate(terms):
            return sum(c*prod(pow(x, e, mod) for x, e in zip(assignment, m, strict=True) if e)
                       for m, c in terms.items()) % mod
        assert evaluate(combined) == sum(evaluate(row.as_dict())**2 for row in integer_rows) % mod
    encoding = json.dumps(sorted(combined.items()), separators=(',', ':')).encode()
    return dict(variable_count=41, quadrics=31, degree=4, monomials=len(combined),
                largest_absolute_coefficient=max(map(abs, combined.values())), modular_checks=25,
                sha256_terms=sha256(encoding).hexdigest())


def zero_contact(fixture):
    q, auxiliary, prime, weight, base = constants(fixture)
    f = R(base+8*prime*trace(weight), q*q*auxiliary)
    x, y = symbols('x y')
    g, n, _, _ = chart_coordinates((1, x, y, x*y))
    y0 = (n-f*g).subs(y, 0)
    y1 = expand(n-f*g).coeff(y)
    y_on_fiber = cancel(-y0/y1)
    assert y_on_fiber.diff(x) != 0
    values = [R(1, c-10) for c in CONTACTS]
    for c in CONTACTS:
        polynomial = Poly(y0+c*y1, x)
        assert polynomial.degree() == 1 and (root := -polynomial.nth(0)/polynomial.nth(1)) != 10
        values.append(1/(root-10))
    assert len(set(values)) == 8
    assert all(g.subs({x: c, y: cc}) != 0 for c, cc in product(CONTACTS, repeat=2))
    return f, y_on_fiber, values


def zero_upstream(fixture, x, y, p_value, base=8, include_square_pole=False):
    q, aux, prime, lam, base = constants(fixture, base)
    g, n, zc, tc = chart_coordinates((1, x, y, x*y))
    f = n/g
    assert f == R(base+8*prime*trace(lam), q*q*aux)
    m = tuple(value/g for value in (1, x, y, x*y))
    L = (5-x-y)/g
    l1, l2, l3, l4 = contact_forms(m)
    Qv = l1*l2/L
    uv = 5*q*C*l1*l2*l3*l4/L**3
    assert g and L and uv
    # The reference solution S=0, T=-2-rho/2, A=-rho/2.
    Sv, Tv, Av = (0, 0), (-2, -R(1, 2)), (0, -R(1, 2))
    Bv = add(Sv, Tv, Av)
    Ev = scale(-1, add(Av, Tv, b))
    hv = inverse(p_value)
    sv = add(p_value, (1, 0))
    tv = scale(-1, add(hv, (1, 0)))
    d0, d1 = add(sv, hv, scale(-1, add(Av, Bv, b)))
    j = trace(add(p_value, scale(-1, Bv)))
    mv = norm(Ev)/uv
    rg = mv+norm(Av)+2*norm(Bv)
    y0, y1 = d0*d0/uv, d1*d1/uv
    b0, b1 = y0+rg*rg, y1+j*j
    gv = b0*b0+uv*b1*b1+2*uv*uv
    tp = uv+1/gv
    reference_secant = tuple(v for value in (Sv, Tv, Av, sv, tv, hv, (0, 0), (1, 0), (0, 0)) for v in value)
    test = (0, 0, *reference_secant, f, zc/g, tc/g, Qv, uv, mv, rg, y0, y1, b0, b1, b1*b1, gv, tp)
    rows = equations(fixture, base)
    if include_square_pole:
        scale_value = 7*uv*L
        square_root = R(isqrt(int(scale_value.p)), isqrt(int(scale_value.q)))
        assert scale_value > 0 and square_root**2 == scale_value
        test += (L, L, square_root, square_root, 1, 1, tp*tp-scale_value)
    else:
        rows = rows[:-5]
    assignment = dict(zip(coordinates[:len(test)], test, strict=True))
    assert all(row.xreplace(assignment) == 0 for row in rows)
    return len(rows)


def profile_checks():
    simple = 0
    inert = 0
    for r, j, c0, c1 in product(range(-6, 7), repeat=4):
        # The four power terms of G have distinct residues modulo four:
        # B0² contributes classes 0,2 and uB1² contributes classes 1,3.
        orders = (4*r, 4*j+1, 4*c0-2, 4*c1-1)
        assert len({v % 4 for v in orders}) == 4
        assert (min(orders) >= 0) == (min(r, j) >= 0 and min(c0, c1) > 0)
        simple += 1
        for k in range(2, 31, 2):
            for i in (0, k):
                mu = 1+i-k
                pole_depth = 1+i-2*k
                assert mu % 2 == pole_depth % 2 == 1
                if mu < 0:
                    assert -2*mu > mu and 2*mu > pole_depth
                elif r <= 0:
                    assert min(4*r, 4*j+mu, 4*c0-2*mu, 4*c1-mu) <= 0
                inert += 1
    nonsquares = 0
    for q in (29, 197, 421):
        assert q % 8 == 5
        squares = {i*i % q for i in range(q)}
        assert 2 not in squares and q-2 not in squares
        assert all((n-2*pow(n, -1, q)) % q for n in range(1, q))
        nonsquares += q-1
    return dict(simple_depth_profiles=simple, inert_depth_profiles=inert, inert_residues=nonsquares)


def main():
    check_identities()
    receipts = []
    # These separate solvable fixtures use a squared physical scale. They
    # supplement checks at the original coefficients, whose last five rows
    # require the ordered Sun and Bhargava–Burungale lift in the proof.
    square_scale_points = ((-R(55, 3), -R(58, 3)), (-R(10), -R(194)), (-R(393, 7), R(262, 3)))
    for fixture, (square_x, square_y) in zip(FIXTURES, square_scale_points, strict=True):
        q, auxiliary, prime, weight, _ = constants(fixture)
        assert all(isprime(p) for p in (q, auxiliary, prime)) and prime % (q*auxiliary) == 1
        result = polynomial_data(fixture)
        f0, y_func, roots = zero_contact(fixture)
        upstream_cases = 0
        for t, p_value in product((10,20,50), ((R(1), R(0)), (R(5, 7), R(3, 5)), (R(-3), R(0)))):
            x = 10+R(1, t)
            y = y_func.subs(symbols('x'), x)
            assert zero_upstream(fixture, x, y, p_value) == 26
            upstream_cases += 1
        g, n, _, _ = chart_coordinates((1, square_x, square_y, square_x*square_y))
        adjusted_base = q*q*auxiliary*n/g-8*prime*trace(weight)
        assert zero_upstream(fixture, square_x, square_y, (R(2), R(1)), adjusted_base, True) == 31
        receipts.append(dict(q=q, q_prime=auxiliary, Lambda=prime, **result,
                             base8_zero_F=str(f0), base8_zero_distinct_contacts=len(roots),
                             base8_zero_upstream_cases=upstream_cases, adjusted_base_full_zeros=1))
    print(json.dumps(dict(status='PASS', fixtures=receipts, **profile_checks()), indent=2))


if __name__ == '__main__':
    main()
