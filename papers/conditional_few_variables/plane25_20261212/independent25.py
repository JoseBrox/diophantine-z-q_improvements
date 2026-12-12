#!/usr/bin/env python3
"""Independent exact reconstruction and leading-residue enumeration for plane25."""

import argparse
from collections import Counter
from functools import reduce
from hashlib import sha256
from itertools import product
import json
from math import gcd, lcm, prod

from sympy import Poly, QQ, factorint, sqrt, symbols
from sympy.polys.matrices import DomainMatrix

NAMES = ('X Br0 Br1 Vr0 Vr1 ell0 ell1 p0 p1 r0 r1 g0 g1 '
         'zc tc a Rstar B0 B1 L Up Vp Wp pp qp')
COORDS = symbols(NAMES)
FIXTURES = ((1, 1, 1, 13, 29), (2, 3, 5, 17, 197), (3, 2, 7, 23, 421))
PAIRS = ((0, 1, 2), (2, 3, 5), (3, 13, 19))
rho = symbols('rho')


def components(expression):
    residue = Poly(expression, rho).rem(Poly(rho * rho - 2, rho))
    return residue.nth(0), residue.nth(1)


def tr(expression):
    return 2 * components(expression)[0]


def norm(expression):
    return components(expression * expression.subs(rho, -rho))[0]


def equations(params):
    lam, gamma, Lambda, bsum, qline = params
    X = COORDS[0]
    B, V, ell, p, r, g = (v + rho * w for v, w in zip(COORDS[1:13:2], COORDS[2:13:2]))
    zc, tc, a, R, B0, B1, L, Up, Vp, Wp, pp, qp = COORDS[13:]
    b = a + 1
    a0 = 24 - 16 * rho
    b0 = -2 + 7 * rho / 2
    D = -4 * (3 - rho)**2
    # The V≠0 chord recovers x(H)=BV, x(H−R1)=a0 V/B.
    Br_row = (a0 + B**2 + 2 * b0 * B - B * V) * V + (a0 - b0**2) * B
    As = r**2 + X * g
    # Eliminate h from h p = As, keeping the p=0 chart equation.
    secant_row = p * (ell**2 - As) - (p**2 + As) * (ell + r)
    source_row = g * As - D * X**3
    rows = [component for equation in (Br_row, secant_row, source_row)
            for component in components(equation)]
    N = tc - lam * zc
    F = bsum + Lambda * tr(r * r * (3 + rho) / 28)
    first, second = [prod(zc - slope * tc - beta[j] for slope, *beta in PAIRS)
                     for j in (0, 1)]
    W = V - b0
    Y = tr(V)
    Z = tr(V + B) - 1
    J = tr(rho * (W - 4 * B + p))
    C0 = tr((1 + rho) * (ell - W))
    C1 = tr(rho * (ell - W) + (2 - rho) * (p - B))
    xi = (2 - rho) * (b0 - r)
    rows += [(1 + gamma * N) * F - N, a * second - b * first,
             a * R * Y - a - b * Z**2,
             a * b * B0 - b * R**2 - a * C0**2,
             b * (B1 - norm(C1 - xi)) - a * (J**2 + R**2),
             a * b * L - b * B0**2 - a * B1**2,
             b * (Vp * Wp - a**2) + QQ(7, qline) * a * L**2,
             b * (Up - Vp) * (Up + Vp) - QQ(7, qline) * a * pp**2,
             b * (Up - Wp) * (Up + Wp) - QQ(7, qline) * a * qp**2]
    return rows


def expansion(params):
    rows = [Poly(e, *COORDS, domain=QQ) for e in equations(params)]
    terms = []
    scales = []
    for row in rows:
        scale = lcm(*(c.q for c in row.coeffs()))
        scales.append(scale)
        terms.append([(m, int(c * scale)) for m, c in row.terms()])
    result = Counter()
    for row in terms:
        for m, c in row:
            for n, d in row:
                result[tuple(map(sum, zip(m, n)))] += c * d
    support = sorted((m, c) for m, c in result.items() if c)
    digest = sha256(json.dumps(support, separators=(',', ':')).encode()).hexdigest()
    active = {j for m, _ in support for j, k in enumerate(m) if k}
    special = tuple(4 if j == 7 else 2 if j == 5 else 0 for j in range(len(COORDS)))
    content = reduce(gcd, (c for _, c in support), 0)
    assert len(rows) == 15 and len(active) == len(COORDS) == 25
    assert max(map(Poly.total_degree, rows)) == 3
    assert max(sum(m) for m, _ in support) == 6 and dict(support)[special] == content == 1
    return dict(params=params, variables=len(active), rows=len(rows), degree=6, content=content,
                terms=len(support), digest=digest, row_denominators=scales,
                row_terms=[len(row) for row in terms], max_bits=max(abs(c).bit_length() for _, c in support))


def flags():
    K = QQ.algebraic_field(sqrt(2))
    roots = (K.unit, -K.unit)
    pairs = ((1, 1), (1, 0), (0, 1))
    rejected = {2, 3}
    singular = []
    for pattern in product(range(3), repeat=4):
        columns = []
        for i, current in enumerate(pattern):
            v, w = pairs[current]
            s = roots[i % 2]
            if i < 2:
                columns.append((v + w, s * (v - 4 * w), -(1 + s) * v, -s * v - (2 - s) * w))
            else:
                columns.append((0, s * w, (1 + s) * v, s * v + (2 - s) * w))
        matrix = DomainMatrix([[K.convert(x) for x in row] for row in zip(*columns)],
                              (4, 4), K)
        det = matrix.det()
        if det:
            rejected.update(factorint(abs(int((K.to_sympy(det) * K.to_sympy(det).subs(sqrt(2), -sqrt(2))).expand()))))
            continue
        reduced, pivots = matrix.rref()
        null = matrix.nullspace().to_list()
        assert len(pivots) == 3 and len(null) == 1 and all(null[0])
        kernel = [K.to_sympy(v / null[0][-1]).expand() for v in null[0]]
        assert all(kernel)
        if pattern[-1] != 2:
            assert kernel[:2] == kernel[2:]
        # Exclude support of one explicit 3×3 minor so rank stays 3 on reduction.
        for omitted in range(4):
            minor = matrix.extract([i for i in range(4) if i != omitted], list(pivots)).det()
            if minor:
                e = K.to_sympy(minor)
                rejected.update(factorint(abs(int((e * e.subs(sqrt(2), -sqrt(2))).expand()))))
                break
        singular.append((pattern, list(map(str, kernel))))
    assert [entry[0] for entry in singular] == [(0, 1, 0, 1), (1, 0, 1, 0), (2, 2, 2, 2)]
    return dict(determinants=81, singular=singular, excluded_primes=sorted(rejected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', help='JSONL emitted by the other implementation')
    args = parser.parse_args()
    actual = [expansion(params) for params in FIXTURES]
    if args.compare:
        with open(args.compare) as source:
            expected = [entry for line in source if '"digest"' in line for entry in [json.loads(line)]]
        assert len(expected) == len(actual)
        for got, want in zip(actual, expected):
            assert list(got['params']) == want['params']
            for key in ('variables', 'rows', 'degree', 'content', 'terms', 'digest'):
                assert got[key] == want[key], (key, got[key], want[key])
    print(json.dumps(dict(flags=flags(), fixtures=actual, compared=bool(args.compare)), indent=2))


if __name__ == '__main__':
    main()
