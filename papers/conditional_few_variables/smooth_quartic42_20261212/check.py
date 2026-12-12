#!/usr/bin/env python3
"""Check the smooth 42-coordinate quartic in three illustrative fixtures.

Node exports the pinned compact-43 residuals. The replacement rows and the
zero chart are reconstructed symbolically with SymPy. The checks concern the
polynomial compiler and local algebra.
"""

import argparse
from collections import defaultdict
from functools import reduce
from itertools import product
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from random import Random
import subprocess
import tempfile

from sympy import Matrix, Poly, QQ, Rational, ZZ, cancel, expand, invert, isprime, symbols
from sympy.polys.rings import ring


CONTACTS = (1, 2, 4, 3)
FIXTURES = (
    dict(B=8, lambdaA=2, lambdaB=1, lambdaDen=10, q=29, qPrime=13, Tconst=9),
    dict(B=8, lambdaA=5, lambdaB=-1, lambdaDen=10, q=197, qPrime=61, Tconst=25),
    dict(B=8, lambdaA=7, lambdaB=-2, lambdaDen=10, q=421, qPrime=101, Tconst=49),
)
CHANGED = {
    'sharedD', 'projective.plus', 'projective.minus', 'projective.UV',
    'source.F', 'source.den', 'contact.T', 'contact.Q', 'contact.value',
}
R = 10
GAMMA = 1
X_P1 = 11
Y_P1 = 5-R-Rational(X_P1-R, 1+GAMMA*(X_P1-R))
C0 = prod((R-c)*(5-R-c) for c in CONTACTS)
RHO = symbols('rho')
FIELD = Poly(RHO**2 - 2, RHO, domain=QQ)
WIDTH = 42


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def chart_basis():
    """Rows in the order (X0Y0, X1Y0, X0Y1, X1Y1)."""
    return Matrix([
        [(5-R)*(GAMMA*R-1)-R, 1-GAMMA*(5-R), 1-GAMMA*R, GAMMA],
        [R*Y_P1, -Y_P1, -R, 1],
        [1, 0, 0, 0],
        [0, 1, 0, 0],
    ])


def bilinear_coordinates(F, z, T):
    return chart_basis().inv()*Matrix([1, F, z, T])


def contact_forms(m):
    m00, m10, m01, m11 = m
    return tuple(m11-c*(m10+m01)+c**2*m00 for c in CONTACTS)


def contact_rows(F, z, T, Q, u, q):
    m = bilinear_coordinates(F, z, T)
    m00, m10, m01, m11 = m
    L = 5*m00-m10-m01
    l1, l2, _, l4 = contact_forms(m)
    J = 3*l4+l1
    return L, {
        'contact.segre': m00*m11-m10*m01,
        'contact.Q': L*Q-l1*l2,
        'contact.value': L*u-5*q*C0*Q*(Q+J),
    }


def source_row(x, fixture):
    q, q_prime = fixture['q'], fixture['qPrime']
    F, X2 = x[39], x[26]
    h = x[16]+RHO*x[17]
    s = x[8]+RHO*x[9]
    t = x[10]+RHO*x[11]
    weight = (fixture['lambdaA']+RHO*fixture['lambdaB'])/fixture['lambdaDen']
    trace = 2*Poly(weight*h*(h+s+t), RHO).rem(FIELD).nth(0)
    scale = (q*q_prime)**2
    return q**2*q_prime*F-fixture['B']-8*(scale*X2**2+fixture['Tconst']*(trace+6*scale*X2))


def norm_row(W0, W1, u, Ds, q):
    return (W0-q*u)**2-2*W1**2+(q-q**2)*u**2-2*Ds*W0


def pole_rows(L, u, Tp, Pp, Qp, K, Up, Vp):
    return {
        'projective.plus': (L+Pp)*Up-(L+Qp)*K,
        'projective.minus': (L-Pp)*Vp-(L-Qp)*K,
        'projective.UV': Up*Vp-Tp**2+7*u*L,
    }


def check_symbolic_identities():
    x, y, q, W0, W1, Dg = symbols('x y q W0 W1 Dg')
    basis = chart_basis()
    require(basis.det() and C0 == prod((R-c)**2 for c in CONTACTS) and C0 > 0, 'Chart basis and square C0')
    G, N, _, _ = basis*Matrix([1, x, y, x*y])
    require(expand(G-((y+R-5)*(1+GAMMA*(x-R))+(x-R))) == 0, 'Bilinear G')
    require(expand(N-(x-R)*(y-Y_P1)) == 0, 'Bilinear N')
    require(G.subs({x: R, y: 5-R}) == G.subs({x: X_P1, y: Y_P1}) == 0, 'Pencil base points')
    require(G.diff(x).subs({x: R, y: 5-R}) == G.diff(y).subs({x: R, y: 5-R}) == 1, 'Tangency at P')
    require(expand(G.subs(y, 5-x)+GAMMA*(x-R)**2) == 0, 'Double contact with L0')
    for i, j in product(CONTACTS, repeat=2):
        require(G.subs({x: i, y: j}) != 0, f'Grid avoidance at {(i, j)}')
    m = Matrix(symbols('m00 m10 m01 m11'))
    L = 5*m[0]-m[1]-m[2]
    l1, l2, l3, l4 = contact_forms(m)
    J = 3*l4+l1
    require(expand(l3-l1-3*L) == expand(l4-l2-L) == 0, 'Paired linear shifts')
    require(expand(l3*l4-l1*l2-L*J) == 0, 'Two-product identity')

    points = 0
    for X, Y in (((1, 0), (1, 1)), ((0, 1), (1, 3)), ((1, 1), (0, 1)), ((0, 1), (0, 1))):
        X0, X1 = X
        Y0, Y1 = Y
        frame = Matrix([X0*Y0, X1*Y0, X0*Y1, X1*Y1])
        coordinates = basis*frame
        require(coordinates[0] != 0, 'Point fixture lies off G')
        F, z, T = (coordinate/coordinates[0] for coordinate in coordinates[1:])
        require(bilinear_coordinates(F, z, T) == frame/coordinates[0], 'Homogeneous chart reconstruction')
        points += 1

    L0 = 5-x-y
    P8 = prod((x-c)*(y-c) for c in CONTACTS)
    L_physical = L0/G
    local_contacts = [(x-c)*(y-c)/G for c in CONTACTS]
    Q = local_contacts[0]*local_contacts[1]/L_physical
    J_physical = 3*local_contacts[3]+local_contacts[0]
    u = 5*q*C0*Q*(Q+J_physical)/L_physical
    require(cancel(u-5*q*C0*P8/(G*L0**3)) == 0, 'Physical contact parameter')
    require(cancel(7*u*L_physical-35*q*C0*P8/(G**2*L0**2)) == 0, 'Physical pole scale')
    require(cancel(7*L_physical/u-7*L0**4/(5*q*C0*P8)) == 0, 'Reciprocal pole scale')
    require(expand(norm_row(W0, W1, 1, Dg, q)
                   -(W0**2-2*W1**2+q-2*(q+Dg)*W0)) == 0, 'Normalized norm identity')

    Pp, Qp, Tp, K, Up, Vp = symbols('Pp Qp Tp K Up Vp')
    rows = pole_rows(L, symbols('u'), Tp, Pp, Qp, K, Up, Vp)
    elimination = (L-Qp)*rows['projective.plus']-(L+Qp)*rows['projective.minus']
    projected = (L+Pp)*(L-Qp)*Up-(L-Pp)*(L+Qp)*Vp
    require(expand(elimination-projected) == 0, 'Factored pole projection')

    return points


def check_local_depths():
    # The source constant and quartic have square leading residues at q and
    # q'. They never tie. If the even-depth trace ties the smaller term,
    # its nonsquare leading unit and the square class of -1 exclude cancellation.
    source_profiles = 0
    for input_depth in range(-20, 21):
        dominant_square = min(0, 2+4*input_depth)
        for trace_depth, square_weight_depth in product(range(-40, 41, 2), range(0, 9, 2)):
            require(2+4*input_depth != 0 and dominant_square < 2+2*input_depth+square_weight_depth,
                    'Source square minimum')
            minimum = min(dominant_square, trace_depth+2*input_depth+square_weight_depth)
            require(minimum % 2 == 0 and minimum <= 0, 'Even numerator depth')
            depth_q, depth_auxiliary = minimum-2, minimum-1
            require(depth_q < 0 and depth_q % 2 == 0, 'Even pole at q')
            require(depth_auxiliary < 0 and depth_auxiliary % 2 == 1, 'Odd pole at q prime')
            source_profiles += 1

    # At inert q the ratio Tr W/(q+Nm W) always has nonnegative depth.
    # Contact order j=0 or j=k distinguishes the two excluded pole charts.
    inert_profiles = 0
    for k in range(2, 42, 2):
        for j in (0, k):
            u_depth = 1+j-k
            pole_depth = 1+j-2*k
            for w in range(-20, 21):
                for trace_loss in range(8):
                    ratio_depth = w+trace_loss-min(2*w, 1)
                    require(ratio_depth >= 0, 'Inert gate bound')
                    require(2*min(u_depth, ratio_depth) > pole_depth and pole_depth % 2,
                            'Inert odd-depth obstruction')
                    inert_profiles += 1

    # If both ordinary split slots are polar, the norm dominates q.
    # At the selected primes the canonical passing slot is a unit and
    # the opposite one polar, so the ratio is a unit as needed for a lift.
    split_profiles = 0
    for w1, w2 in product(range(-20, 1), range(-20, 0)):
        ratio_lower_bound = min(w1, w2)-(w1+w2)
        if w1 < 0:
            require(2*min(1, ratio_lower_bound) > 1, 'Ordinary simple-contact implication')
        else:
            require(ratio_lower_bound == 0 and w1 != w2, 'Canonical selected lift')
        split_profiles += 1
    return dict(source=source_profiles, inert=inert_profiles, ordinary=split_profiles)


def export_parent(path, fixture, temporary):
    parameters = temporary / 'parameters.json'
    exported = temporary / 'parent.json'
    base_parameters = {key: fixture[key] for key in ('B', 'lambdaA', 'lambdaB', 'lambdaDen', 'q')}
    parameters.write_text(json.dumps(base_parameters))
    run = subprocess.run(['node', str(path), '--parameters', str(parameters), str(exported)],
                         check=False, capture_output=True, text=True)
    require(run.returncode == 0, f'Compact-43 compiler failed:\n{run.stdout}{run.stderr}')
    system = json.loads(exported.read_text())
    require(system['variables'] == 43 and system['input'] == 1, 'Compact-43 parent ledger')
    require(len(system['residuals']) == 33, 'Compact-43 parent row count')
    return system['residuals']


def retained_rows(parent, x):
    rows = {}
    for row in parent:
        name = row['name']
        if name in CHANGED:
            continue
        polynomial = 0
        for term in row['terms']:
            monomial = term['monomial']
            require(term['parameterPower'] == 0 and 40 not in monomial, f'Deleted register in {name}')
            polynomial += int(term['coefficient'])*prod(x[i-int(i > 40)] for i in monomial)
        rows[name] = polynomial
    require(len(rows) == 24, 'Unchanged parent row count')
    return rows


def zero_chart_values(fixture):
    a_E, b_E, d0 = 1+RHO, 4-2*RHO, 3-RHO
    inverse = invert(Poly(b_E, RHO, domain=QQ), FIELD).as_expr()
    A = (-a_E+d0)*inverse
    B_r = (-a_E-d0)*inverse
    Tr = B_r-A
    values = [0]*(WIDTH+1)
    for index, value in ((4, Tr), (6, A), (10, Tr), (16, -Tr)):
        reduced = Poly(value, RHO, domain=QQ).rem(FIELD)
        values[index:index+2] = [reduced.nth(0), reduced.nth(1)]
    F = Rational(fixture['B'], fixture['q']**2*fixture['qPrime'])
    basis = chart_basis()
    # Fix either contact coordinate and solve the remaining homogeneous
    # linear pencil equation. The rank-one frame also allows infinity.
    for projection, c in product(range(2), CONTACTS):
        frame_at_zero = Matrix([1, c, 0, 0] if projection == 0 else [1, 0, c, 0])
        frame_at_infinity = Matrix([0, 0, 1, c] if projection == 0 else [0, 1, 0, c])
        pencil = basis.row(1)-F*basis.row(0)
        coefficient_0 = (pencil*frame_at_zero)[0]
        coefficient_1 = (pencil*frame_at_infinity)[0]
        require(coefficient_0 or coefficient_1, 'Zero-chart pencil component')
        frame = coefficient_1*frame_at_zero-coefficient_0*frame_at_infinity
        coordinates = basis*frame
        require(coordinates[0] != 0, 'Zero-chart pencil base point')
        normalized = frame/coordinates[0]
        z, T = (coordinate/coordinates[0] for coordinate in coordinates[2:])
        L = 5*normalized[0]-normalized[1]-normalized[2]
        require(L != 0, 'Zero-chart grid point')
        l1, l2, _, _ = contact_forms(normalized)
        values[39:] = F, z, T, l1*l2/L
        yield values


def square_sum(rows):
    coefficients = defaultdict(int)
    for row in rows:
        for (left, a), (right, b) in product(row.items(), repeat=2):
            monomial = tuple(i+j for i, j in zip(left, right, strict=True))
            coefficients[monomial] += a*b
    return {monomial: coefficient for monomial, coefficient in coefficients.items() if coefficient}


def modular_evaluation(polynomial, values, p):
    return sum(int(c)*prod(pow(v, e, p) for v, e in zip(values, m, strict=True) if e)
               for m, c in polynomial.items()) % p


def check_fixture(path, fixture, temporary):
    q = fixture['q']
    q_prime = fixture['qPrime']
    require(q != q_prime and all(isprime(p) and p % 8 == 5 for p in (q, q_prime)), 'Inert fixture primes')
    require(q % 7 == 1 and gcd(q*q_prime, 2*C0) == 1, 'Fixture prime support')
    Tconst = fixture['Tconst']
    require(Tconst > 0 and isqrt(Tconst)**2 == Tconst, 'Square source parameter')
    generators = symbols(f'x1:{WIDTH+1}')
    x = (None, *generators)
    parent = export_parent(path, fixture, temporary)
    rows = retained_rows(parent, x)
    F, z, T, Q = x[39:43]
    u = x[38]
    L, contact = contact_rows(F, z, T, Q, u, q)
    rows.update(contact)
    rows['source.F'] = source_row(x, fixture)
    rows.update(pole_rows(L, u, x[29], x[30], x[31], x[34], x[35], x[36]))
    rows['sharedD'] = norm_row(x[27], x[28], u, x[37], q)

    rational_ring, *_ = ring(generators, QQ)
    integer_ring, *integer_generators = ring(generators, ZZ)
    compiled = {}
    for name, row in rows.items():
        rational_poly = rational_ring.from_expr(row)
        scale = lcm(*(c.denominator for c in rational_poly.values()))
        compiled[name] = integer_ring.from_dict({m: int(c*scale) for m, c in rational_poly.items()})
    require(len(compiled) == 32, '42-coordinate row count')
    require(all(poly and max(map(sum, poly)) <= 2 for poly in compiled.values()), 'Integral quadratic rows')
    require([name for name, row in compiled.items() if row.degree(integer_generators[0]) > 0]
            == ['source.effectiveSquare'], 'Literal input row')
    quartic = square_sum(compiled.values())
    require(quartic == dict(sum((p**2 for p in compiled.values()), integer_ring.zero)), 'Expansion cross-check')
    variables = {i for m in quartic for i, e in enumerate(m) if e}
    require(len(variables) == WIDTH and max(map(sum, quartic)) == 4, 'Quartic width and degree')
    require(quartic[(4,)+(0,)*(WIDTH-1)] == 1, 'Coefficient of the fourth power of the literal input')
    content = reduce(gcd, quartic.values(), 0)
    require(content == 1, 'Integral content')

    zero_charts = 0
    for values in zero_chart_values(fixture):
        assignment = dict(zip(generators, values[1:], strict=True))
        for name, poly in compiled.items():
            require(poly.as_expr().xreplace(assignment) == 0, f'Zero chart residual {name}')
        zero_charts += 1

    modular_checks = 0
    random = Random(q)
    for p in (2, 3, 5, q, q_prime):
        for _ in range(5):
            values = [random.randrange(p) for _ in generators]
            evaluated = modular_evaluation(quartic, values, p)
            squared = sum(modular_evaluation(row, values, p)**2 for row in compiled.values()) % p
            require(evaluated == squared, f'Modular evaluation at {p}')
            modular_checks += 1
    return dict(B=fixture['B'], q=q, q_prime=q_prime, Tconst=fixture['Tconst'],
                variables=len(variables), quadrics=len(compiled),
                degree=4, monomials=len(quartic), content=content, zero_charts=zero_charts,
                max_abs_coefficient=int(max(map(abs, quartic.values()))), modular_checks=modular_checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[3],
                        help='Repository containing the compact-43 compiler')
    root = parser.parse_args().root.resolve()
    parent = root / 'papers/conditional_few_variables/compact_six_line_43_dimension_three_20261211/check.mjs'
    charts = check_symbolic_identities()
    valuation_profiles = check_local_depths()
    with tempfile.TemporaryDirectory(prefix='quartic42-') as name:
        fixtures = [check_fixture(parent, fixture, Path(name)) for fixture in FIXTURES]
    print(json.dumps(dict(status='PASS', C0=C0, projective_charts=charts,
                          valuation_profiles=valuation_profiles, fixtures=fixtures), indent=2))


if __name__ == '__main__':
    main()
