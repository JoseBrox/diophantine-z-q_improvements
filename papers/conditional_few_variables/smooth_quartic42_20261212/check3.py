#!/usr/bin/env python3
"""Check the dimension-three smooth-quartic source and finite count bounds."""

import argparse
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
import json
from math import gcd, isqrt, lcm
from pathlib import Path
from random import Random
import tempfile

from sympy import QQ, Rational, ZZ, expand, isprime, symbols
from sympy.polys.rings import ring

from check import (
    FIXTURES, WIDTH, check_symbolic_identities, contact_rows, export_parent,
    modular_evaluation, norm_row, pole_rows, require, retained_rows,
    source_row as square_weight_source, square_sum, zero_chart_values,
)


SCALES = (5279, 72103, 255127)


def prime_scale_row(x, fixture, prime):
    """Build the new source using the rational component of lambda*h*p."""
    F, X2 = x[39], x[26]
    q, q_prime = fixture['q'], fixture['qPrime']
    k = (q*q_prime)**2
    h0, h1 = x[16:18]
    p0, p1 = h0+x[8]+x[10], h1+x[9]+x[11]
    hp0 = h0*p0+2*h1*p1
    hp1 = h0*p1+h1*p0
    trace = Rational(2, fixture['lambdaDen'])*(fixture['lambdaA']*hp0+2*fixture['lambdaB']*hp1)
    return expand(q**2*q_prime*F-fixture['B']-8*(k*prime**2*X2**2+prime*(trace+6*k*X2)))


def replay_fixture(compiler, fixture, prime, temporary):
    q, q_prime = fixture['q'], fixture['qPrime']
    require(isprime(prime) and prime % (q*q_prime) == 1, 'Prime scale congruence')
    generators = symbols(f'x1:{WIDTH+1}')
    x = (None, *generators)
    rows = retained_rows(export_parent(compiler, fixture, temporary), x)
    F, z, T, Q = x[39:43]
    u = x[38]
    L, contacts = contact_rows(F, z, T, Q, u, q)
    rows.update(contacts)
    rows.update(pole_rows(L, u, x[29], x[30], x[31], x[34], x[35], x[36]))
    rows['sharedD'] = norm_row(x[27], x[28], u, x[37], q)
    source = prime_scale_row(x, fixture, prime)
    # An independent substitution checks X'^2=prime*X2. In hp every
    # monomial has degree two in the scaled point coordinates h,s,t.
    scaled = {x[26]: prime*x[26]}
    scaled.update({x[i]: symbols('sqrt_scale')*x[i] for i in (8, 9, 10, 11, 16, 17)})
    substituted = expand(square_weight_source(x, dict(fixture, Tconst=1)).xreplace(scaled))
    require(source == substituted.subs(symbols('sqrt_scale')**2, prime), 'Scaled-input source identity')
    rows['source.F'] = source

    rational_ring, *_ = ring(generators, QQ)
    integer_ring, *_ = ring(generators, ZZ)
    quadrics = {}
    for name, row in rows.items():
        polynomial = rational_ring.from_expr(row)
        clearing = lcm(*(coefficient.denominator for coefficient in polynomial.values()))
        quadrics[name] = integer_ring.from_dict({m: int(c*clearing) for m, c in polynomial.items()})
    require(len(quadrics) == 32 and all(row and max(map(sum, row)) <= 2 for row in quadrics.values()),
            'Integral quadratic ledger')
    quartic = square_sum(quadrics.values())
    require(quartic == dict(sum((r**2 for r in quadrics.values()), integer_ring.zero)), 'Expansion cross-check')
    width = len({i for monomial in quartic for i, exponent in enumerate(monomial) if exponent})
    require(width == WIDTH and max(map(sum, quartic)) == 4, 'Quartic width and degree')
    require(quartic[(4,)+(0,)*(WIDTH-1)] == reduce(gcd, quartic.values(), 0) == 1, 'Input degree and content')

    zero_charts = 0
    for values in zero_chart_values(fixture):
        assignment = dict(zip(generators, values[1:], strict=True))
        for name, row in quadrics.items():
            require(row.as_expr().xreplace(assignment) == 0, f'Zero chart residual {name}')
        zero_charts += 1
    modular_checks = 0
    random = Random(prime)
    for p in (2, 3, q, q_prime, prime):
        for _ in range(5):
            values = [random.randrange(p) for _ in generators]
            require(modular_evaluation(quartic, values, p)
                    == sum(modular_evaluation(r, values, p)**2 for r in quadrics.values()) % p,
                    f'Expanded value over F_{p}')
            modular_checks += 1
    return dict(scale=prime, q=q, q_prime=q_prime, variables=width, quadrics=len(quadrics),
                degree=4, monomials=len(quartic), content=1, zero_charts=zero_charts,
                max_abs_coefficient=int(max(map(abs, quartic.values()))), modular_checks=modular_checks)


def check_denominator_cases():
    counts = dict(prime_in_denominator=0, prime_outside_denominator=0)
    for prime, exponent, a, b0 in product((3, 5, 7, 11), range(5), range(1, 21), range(1, 21)):
        b = b0*prime**exponent
        if gcd(b, a) != 1:
            continue
        squared_input = Fraction(prime*a*a, b*b)
        multiplicative_height = max(squared_input.numerator, squared_input.denominator)
        if b % prime:
            require(multiplicative_height == max(prime*a*a, b*b), 'Coprime prime height formula')
            counts['prime_outside_denominator'] += 1
        else:
            require(multiplicative_height == max(a*a, b*b//prime), 'Prime denominator height formula')
            counts['prime_in_denominator'] += 1
        require(multiplicative_height >= prime, 'Discriminant height comparison')
        squarefree_part = squared_input.numerator*squared_input.denominator
        quotient = squarefree_part//prime
        require(squarefree_part == prime*quotient and isqrt(quotient)**2 == quotient,
                'Recovery of the unique prime squareclass')
    return counts


def check_pair_bound():
    profiles = 0
    for modulus, A, R in product(range(3, 24), range(3, 16), range(1, 8)):
        if R >= modulus:
            continue
        for c in range(1, modulus):
            if gcd(c, modulus) != 1:
                continue
            inverse = pow(c, -1, modulus)
            solutions = [(u, r) for u in range(1, A+1) if 1 <= (r := u*u*inverse % modulus) <= R]
            pair_counts = {}
            for (u1, r1), (u2, r2) in combinations(solutions, 2):
                n = u2*u2-u1*u1
                require(n > 0 and n % modulus == c*(r2-r1) % modulus, 'Paired congruence')
                pair_counts[n] = pair_counts.get(n, set()) | {u2-u1}
            require(sum(map(len, pair_counts.values())) == len(solutions)*(len(solutions)-1)//2,
                    'Difference and divisor recover each unordered pair')
            require(all(n % d == 0 for n, divisors in pair_counts.items() for d in divisors),
                    'Difference-of-squares divisor')
            profiles += 1
    return profiles


def check_count_exponents():
    """Replay the constants of the denominator-prime counting lemma exactly."""
    F = Fraction
    alpha, minimum_ratio, maximum_ratio = F(249, 100), F(17, 10), F(31, 10)
    d_nu, d_y, d_constant = alpha/5, -F(1, 10), -F(1, 5)
    depth_gap_coefficient = (alpha-2+d_nu)*minimum_ratio-F(1, 2)+d_y
    depth_gap_constant = -3+d_constant-(alpha-2+d_nu)
    require(depth_gap_coefficient > 0 and depth_gap_coefficient*5+depth_gap_constant > 0,
            'Modulus larger than r box for Y >= 5')
    require(d_nu-(alpha-2) > 0 and d_y+F(1, 2) > 0 and d_constant+3 > 0,
            'Second argument of the maximum is positive')
    count_nu = 1-(alpha-2)/2-d_nu/2
    count_y = F(1, 4)-d_y/2
    count_constant = F(5, 2)-d_constant/2
    require((count_nu, count_y, count_constant) == (F('0.506'), F('0.3'), F('2.6')),
            'Main paired factor exponents')
    paired_exponent = count_nu*maximum_ratio+count_y
    delta = F(1, 10000)
    divisor_factor = delta*maximum_ratio
    denominator_factor = 3*delta*9*maximum_ratio
    total = paired_exponent+divisor_factor+denominator_factor
    require((paired_exponent, divisor_factor, denominator_factor, total)
            == tuple(map(F, ('1.8686', '0.00031', '0.00837', '1.87728'))), 'Reported exact exponents')
    # Comparison with the threefold estimate eliminates the coprime case
    # and confines denominator candidates to the height-ratio window.
    require(alpha > F('2.001'), 'Strict coprime-denominator contradiction')
    require(F('1.7') <= F('4.5')/(5-alpha), 'Height-ratio lower bound')
    require(F('1.5')/(alpha-F('2.001')) <= F('3.1'), 'Height-ratio upper bound')
    # P = exp(2V), Lambda = exp(2y). Clear the count threshold to integers.
    require(200*alpha == 2*249 and 200*F(1, 2) == 2*50, 'Integer count threshold')
    require(20*F('3.1') == 2*31 and 20*(F('3.1')+1) == 2*41, 'Integer height box')
    output_exponent = F('1.94')
    require(total < output_exponent and output_exponent/2 == F('0.97') < 1,
            'Positive slack for polynomial bin factors and comparison with primes')
    # The one-pole canonical case has odd degree m >= 3, and
    # h(K) >= (4/3)h(X') >= (2/3)log(scale) beats the quadratic discriminant.
    require(3-F(5, 3) == F(4, 3) and (1-F(1, 4))*F(2, 3) == F(1, 2), 'Canonical exponent threshold')
    return dict(paired=str(paired_exponent), divisor=str(divisor_factor), denominator=str(denominator_factor),
                total_in_Y=str(total), output_in_M=str(output_exponent/2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[3])
    root = parser.parse_args().root.resolve()
    compiler = root / 'papers/conditional_few_variables/compact_six_line_43_dimension_three_20261211/check.mjs'
    with tempfile.TemporaryDirectory(prefix='quartic42-dimension3-') as name:
        fixtures = [replay_fixture(compiler, fixture, prime, Path(name))
                    for fixture, prime in zip(FIXTURES, SCALES, strict=True)]
    print(json.dumps(dict(status='PASS', fixtures=fixtures, projective_charts=check_symbolic_identities(),
                          denominator_cases=check_denominator_cases(), pair_profiles=check_pair_bound(),
                          exponents=check_count_exponents()), indent=2))


if __name__ == '__main__':
    main()
