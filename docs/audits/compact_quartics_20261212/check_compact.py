#!/usr/bin/env python3
"""Reconstruct the compact 43- and 44-coordinate quartic fixture systems.

Run with Python, SymPy and Node.js. The Node compilers export their residuals
in a temporary directory. The equations below are built from the proofs over
Q(sqrt(2)) and compared with each export up to rational row scaling.
"""

import argparse
import json
from functools import reduce
from math import gcd
from pathlib import Path
import subprocess
import tempfile

from sympy import Poly, QQ, Rational, expand, invert, isprime, symbols
from sympy.polys.rings import ring


COMPILERS = {
    43: 'compact_six_line_43_dimension_three_20261211',
    44: 'compact_six_line_44_20261211',
}
MONOMIAL_COUNTS = {43: 1077, 44: 1082}
FIXTURES = (
    dict(B=9, lambdaA=2, lambdaB=1, lambdaDen=10, q=29, aNum=3, bNum=4, rotDen=5),
    dict(B=17, lambdaA=5, lambdaB=-1, lambdaDen=10, q=197, aNum=5, bNum=12, rotDen=13),
    dict(B=25, lambdaA=7, lambdaB=-2, lambdaDen=10, q=421, aNum=-8, bNum=15, rotDen=17),
)
CORE = (
    'X S0 S1 Tr0 Tr1 Ac0 Ac1 s0 s1 t0 t1 Yc0 Yc1 Zc0 Zc1 '
    'h0 h1 d0 d1 Lr0 Lr1 Pr0 Pr1 Qr0 Qr1 X2 Ws0 Ws1 Tp '
    'Pp Qp pp qp K Up Vp Ds u'
).split()
CONTACTS = (2, 3, 4)
RHO = symbols('rho')
FIELD_MODULUS = Poly(RHO**2 - 2, RHO, domain=QQ)
CURVE_A = 1 + RHO
CURVE_B = 4 - 2 * RHO
DELTA = CURVE_A - CURVE_B**2
CURVE_D = (3 - RHO)**2
OMEGA = 2 + RHO


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def field_parts(expression):
    result = Poly(expression, RHO).rem(FIELD_MODULUS)
    return result.nth(0), result.nth(1)


def field_inverse(expression):
    return invert(Poly(expression, RHO, domain=QQ), FIELD_MODULUS).as_expr()


def conjugate(expression):
    return expression.subs(RHO, -RHO)


def trace(expression):
    constant, _ = field_parts(expression)
    return 2 * constant


def norm(expression):
    constant, irrational = field_parts(expression * conjugate(expression))
    require(irrational == 0, 'Norm has nonzero irrational part')
    return constant


def rotation(fixture):
    den = fixture['rotDen']
    return Rational(fixture['aNum'], den), Rational(fixture['bNum'], den)


def reconstruct(x, fixture):
    """Use the point chart, inert receiver, factored pole and six contacts."""
    def field(name):
        return x[name + '0'] + RHO * x[name + '1']

    S, Tr, Ac, s, t, Yc, Zc, h, d = map(field, ('S', 'Tr', 'Ac', 's', 't', 'Yc', 'Zc', 'h', 'd'))
    Lr, Pr, Qr, Ws = map(field, ('Lr', 'Pr', 'Qr', 'Ws'))
    B, q = fixture['B'], fixture['q']
    u, Tp, Ds, X2 = (x[name] for name in ('u', 'Tp', 'Ds', 'X2'))
    Br = Ac + S + Tr
    Er = -Ac - Tr - CURVE_B
    Vr = S + Ac + CURVE_B
    p = h + s + t
    rows = {}
    field_rows = {
        'reference.product': Ac * Br - CURVE_A,
        'reference.inverse': Er * Vr - DELTA,
        'joint.firstProduct': Ac * d - p * Yc,
        'joint.secondProduct': Br * d - h * Zc,
        'joint.secant': Br * Yc + Ac * Zc - field_inverse(DELTA) * ((s - t) * h - t**2),
        'joint.scale': X2**2 - d * (s - t) + DELTA * Yc * Zc,
        'receiver.P': u * Pr - (s - S)**2,
        'receiver.Q': u * Qr - conjugate(t - Tr)**2,
        'receiver.L': CURVE_D * (Lr - Pr**2) - OMEGA * Er * Yc,
        'receiver.W': u * Ws - u**2 - u * Lr - q**2 * Qr**2
        - 3 * OMEGA * conjugate(Er * Zc * field_inverse(CURVE_D)),
    }
    for name, expression in field_rows.items():
        for component, part in enumerate(field_parts(expression)):
            rows[f'{name}.{component}'] = part

    Pp, Qp, pp, qp, K, Up, Vp = (x[name] for name in ('Pp', 'Qp', 'pp', 'qp', 'K', 'Up', 'Vp'))
    F, D, A, T, Q = (x[name] for name in ('F', 'D', 'A', 'T', 'Q'))
    rows.update({
        'sharedD': norm(Ws - q * u) - Ds * trace(Ws),
        'scaledGate': (Tp - u) * (q * u + Ds) - u,
        'projective.P': pp**2 - 7 * u * Pp,
        'projective.Z': qp**2 - 7 * u * Qp,
        'projective.UV': Up * Vp - Tp**2 + 7 * u * D,
        'projective.plus': (D + Pp) * Up - (D + Qp) * K,
        'projective.minus': (D - Pp) * Vp - (D - Qp) * K,
    })

    source_input = x['X']
    source_scale = q
    if 'Yin' in x:
        source_input = x['Yin']
        source_scale = 1
        rows['source.preprocessed'] = source_input - 1 - q * x['X']**2
    weight = (fixture['lambdaA'] + RHO * fixture['lambdaB']) / fixture['lambdaDen']
    rows['source.effectiveSquare'] = X2 - source_input**2
    rows['source.F'] = source_scale * F - B - 8 * (X2**2 + 6 * X2 + trace(weight * h * p))
    rows['source.den'] = D - F**2 - 1

    a, b = rotation(fixture)
    N = a * (D - 2) + 2 * b * F
    c1, c2, c3 = CONTACTS
    rows['contact.T'] = D * T - A * (A - N)
    rows['contact.Q'] = D * Q - (T - c1 * N - c1**2 * D) * (T - c2 * N - c2**2 * D)
    rows['contact.value'] = D * u - 5 * q * Q * (T - c3 * N - c3**2 * D)
    return rows


def read_export(path, polynomial_ring, width):
    system = json.loads(path.read_text())
    require(system['variables'] == width and system['input'] == 1, 'Exported coordinate ledger')
    require(system['parameter'] is None, 'Unexpected free parameter in the export')
    rows = {}
    for row in system['residuals']:
        name = row['name']
        require(name not in rows, f'Duplicate row {name}')
        terms = {}
        for term in row['terms']:
            monomial = term['monomial']
            require(term['parameterPower'] == 0, f'Parameter power in {name}')
            require(len(monomial) <= 2 and all(1 <= i <= width for i in monomial), f'Monomial in {name}')
            exponents = tuple(monomial.count(index) for index in range(1, width + 1))
            coefficient = int(term['coefficient'])
            require(coefficient and exponents not in terms, f'Noncanonical term in {name}')
            terms[exponents] = coefficient
        rows[name] = polynomial_ring.from_dict(terms)
    return rows


def check_zero_chart(x, exported, fixture):
    """Check the explicit compact-43 zero chart over each of the six contact roots."""
    inv_b = field_inverse(CURVE_B)
    Ac = (-CURVE_A + 3 - RHO) * inv_b
    Br = (-CURVE_A - 3 + RHO) * inv_b
    Tr = Br - Ac
    F = Rational(fixture['B'], fixture['q'])
    D = F**2 + 1
    a, b = rotation(fixture)
    N = a * (D - 2) + 2 * b * F
    c1, c2, _ = CONTACTS
    values = dict.fromkeys(x, 0)
    for name, expression in (('Ac', Ac), ('Tr', Tr), ('t', Tr), ('h', -Tr)):
        for component, part in enumerate(field_parts(expression)):
            values[f'{name}{component}'] = part
    values.update(F=F, D=D)
    for root in (*(-c for c in CONTACTS), *(N / D + c for c in CONTACTS)):
        A = D * root
        T = A * (A - N) / D
        Q = (T - c1 * N - c1**2 * D) * (T - c2 * N - c2**2 * D) / D
        values.update(A=A, T=T, Q=Q)
        substitution = {x[name]: value for name, value in values.items()}
        for name, row in exported.items():
            require(row.as_expr().xreplace(substitution) == 0, f'Zero chart root {root}, row {name}')
    return 2 * len(CONTACTS)


def check_identities():
    A, N, D, F, a, b, c = symbols('A N D F a b c')
    pair = A * (A - N) - c * N * D - c**2 * D**2
    require(expand(pair - (A + c * D) * (A - N - c * D)) == 0, 'Homogeneous contact pair')
    square_twist = ((a*a + b*b) * D**2 - (a * (D - 2) + 2 * b * F)**2
                    - (b * (D - 2) - 2 * a * F)**2)
    require(expand(square_twist.subs(D, F**2 + 1)) == 0, 'Compact square twist')
    w0, w1, q = symbols('w0 w1 q')
    W = w0 + RHO * w1
    require(expand(norm(W - q) + q * trace(W) - norm(W) - q**2) == 0, 'Norm offset')

    # Each lift uses one nonzero K coefficient even when the other is zero.
    for a0, D0, T0, Pp, Qp, pp, qp, Up, Vp in (
        (1, 4, 2, 0, 4, 0, 2, 3, 0),
        (-1, 4, 0, -4, -4, 2, 2, 1, 4),
    ):
        plus, minus = D0 + Qp, D0 - Qp
        K = Rational((D0 + Pp) * Up, plus) if plus else Rational((D0 - Pp) * Vp, minus)
        require(pp**2 == a0 * Pp and qp**2 == a0 * Qp, 'Factored pole square rows')
        require(Up * Vp == T0**2 - a0 * D0, 'Factored pole product row')
        require((D0 + Pp) * Up == plus * K and (D0 - Pp) * Vp == minus * K, 'Singular pole lift')


def check_fixture(compiler, width, fixture, fixture_index, temporary):
    parameters = temporary / 'parameters.json'
    output = temporary / 'system.json'
    parameters.write_text(json.dumps(fixture))
    process = subprocess.run(
        ['node', str(compiler), '--parameters', str(parameters), str(output)],
        check=False, capture_output=True, text=True,
    )
    require(process.returncode == 0, f'{compiler}:\n{process.stdout}{process.stderr}')
    compiler_count = json.loads(process.stdout)[fixture_index]
    q = fixture['q']
    a, b = rotation(fixture)
    require(isprime(q) and q % 8 == 5 and q % 7 == 1, 'Guard-prime fixture')
    require(a**2 + b**2 == 1 and b != 0, 'Rational rotation fixture')

    names = CORE + (['Yin'] if width == 44 else []) + ['F', 'D', 'A', 'T', 'Q']
    polynomial_ring, *generators = ring(names, QQ)
    x = dict(zip(names, (g.as_expr() for g in generators), strict=True))
    exported = read_export(output, polynomial_ring, width)
    mathematical = reconstruct(x, fixture)
    require(len(exported) == width - 10 and exported.keys() == mathematical.keys(), 'Residual ledger')
    reconstructed = {}
    for name, expression in mathematical.items():
        row = polynomial_ring.from_expr(expression)
        candidate = exported[name]
        require(row and candidate, f'Zero polynomial in {name}')
        scale = candidate.LC / row.LC
        require(candidate == scale * row, f'Residual mismatch in {name}')
        reconstructed[name] = scale * row

    input_rows = [name for name, row in reconstructed.items() if row.degree(generators[0]) > 0]
    expected_input_row = 'source.preprocessed' if width == 44 else 'source.effectiveSquare'
    require(input_rows == [expected_input_row], 'Literal input row')
    quartic = sum((row**2 for row in reconstructed.values()), polynomial_ring.zero)
    require(quartic == sum((row**2 for row in exported.values()), polynomial_ring.zero), 'Expanded quartic mismatch')
    require(all(coefficient.denominator == 1 for coefficient in quartic.values()), 'Integral expansion')
    degree = max(map(sum, quartic))
    content = reduce(gcd, (int(coefficient) for coefficient in quartic.values()), 0)
    variables = sum(d > 0 for d in quartic.degrees())
    require(quartic.get((4,) + (0,) * (width - 1)) == (q**2 if width == 44 else 1), 'Literal quartic coefficient')
    census = dict(variables=variables, quadrics=len(reconstructed), degree=degree,
                  monomials=len(quartic), content=str(content))
    require(census == dict(variables=width, quadrics=width-10, degree=4,
                           monomials=MONOMIAL_COUNTS[width], content='1'), 'Independent coefficient census')
    require(all(compiler_count[key] == value for key, value in census.items()), 'Compiler coefficient census')
    zero_charts = check_zero_chart(x, exported, fixture) if width == 43 else 0
    return dict(census, fixture=fixture_index + 1, zero_charts=zero_charts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[3],
                        help='Repository root, inferred from the audit directory by default')
    args = parser.parse_args()
    root = args.root.resolve()
    check_identities()
    results = []
    with tempfile.TemporaryDirectory(prefix='compact-quartic-check-') as directory:
        for width, package in COMPILERS.items():
            compiler = root / 'papers' / 'conditional_few_variables' / package / 'check.mjs'
            for index, fixture in enumerate(FIXTURES):
                results.append(check_fixture(compiler, width, fixture, index, Path(directory)))
    print(json.dumps({
        'status': 'PASS',
        'fixtures': results,
        'scope': 'Exact residuals, coefficient expansion, symbolic identities and zero-input charts.',
    }, indent=2))


if __name__ == '__main__':
    main()
