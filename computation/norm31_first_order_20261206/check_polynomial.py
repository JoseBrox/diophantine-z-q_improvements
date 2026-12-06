"""Independently expand every emitted quadratic row and verify the primitive quartic census."""
from argparse import ArgumentParser
from collections import defaultdict
from functools import reduce
from hashlib import sha256
from itertools import product
import json
from math import gcd, lcm
from pathlib import Path

import build


HERE = Path(__file__).resolve().parent


def primitive_quadratic(expr, variables):
    terms = expr.terms
    assert terms and all(value and monomial == tuple(sorted(monomial)) and len(monomial) <= 2
                         and all(1 <= i <= variables for i in monomial)
                         for monomial, value in terms.items())
    # Giving the first coefficient value 1 first removes arbitrary rational row scaling.
    # The least common denominator of the resulting ratios yields a primitive integer row.
    pivot = terms[min(terms)]
    ratios = {monomial: coefficient / pivot for monomial, coefficient in terms.items()}
    denominator = reduce(lcm, (ratio.denominator for ratio in ratios.values()), 1)
    row = {}
    for monomial, ratio in ratios.items():
        value = ratio * denominator
        assert value.denominator == 1
        row[monomial] = value.numerator
    assert row[min(row)] > 0 and reduce(gcd, row.values(), 0) == 1
    return row


def ordered_expansion(rows):
    total = defaultdict(int)
    for row in rows:
        for (left, a), (right, b) in product(row.items(), repeat=2):
            total[tuple(sorted(left + right))] += a * b
    total = {monomial: c for monomial, c in total.items() if c}
    divisor = reduce(gcd, total.values(), 0)
    assert divisor > 0
    answer = {monomial: c // divisor for monomial, c in total.items()}
    assert reduce(gcd, answer.values(), 0) == 1
    return answer


def digest(terms):
    # Stream the canonical JSON syntax. Only the small variable indices are decimal.
    h = sha256(b'[')
    for i, (monomial, coefficient) in enumerate(sorted(terms.items())):
        if i:
            h.update(b',')
        indices = b','.join(str(v).encode('ascii') for v in monomial)
        digits = hex(abs(coefficient))[2:].encode('ascii')
        h.update(b'[[' + indices + b'],"' + (b'-' if coefficient < 0 else b'') + digits + b'"]')
    h.update(b']')
    return h.hexdigest()


def frequencies(entries):
    counts = defaultdict(int)
    for item in entries:
        counts[item] += 1
    return dict(counts)


def check(chart, census):
    variables = len(chart.names)
    assert chart.names[0] == 'input' and len(set(chart.names)) == variables
    rows = [primitive_quadratic(expr, variables) for _, expr in chart.rows]
    producer_rows = [build.integer_row(expr) for _, expr in chart.rows]
    assert rows == producer_rows, 'primitive quadratic rows differ'
    quartic = ordered_expansion(rows)
    assert quartic == build.polynomial(producer_rows), 'expanded coefficients differ'
    assert max(map(len, quartic)) == 4
    assert set(i for m in quartic for i in m) == set(range(1, variables + 1))
    fingerprint = digest(quartic)
    observed = {
        'input': 1, 'variables': variables, 'quadratic_rows': len(rows),
        'monomials': len(quartic),
        'maximum_coefficient_bits': max(c.bit_length() for c in quartic.values()),
        'sha256_primitive_quartic_hex_json': fingerprint,
        'variables_by_section': frequencies(chart.kinds),
        'rows_by_section': frequencies(section for section, _ in chart.rows),
    }
    for key, value in observed.items():
        assert census[key] == value, f'fixture mismatch at {key}'
    return observed


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--source', choices=('affine', 'translated', 'both'), default='both',
                        help='validate one source or both independently stored fixtures')
    args = parser.parse_args()
    sources = ('affine', 'translated') if args.source == 'both' else (args.source,)
    for source in sources:
        filename = 'affine-census.json' if source == 'affine' else 'census.json'
        fixture = json.loads((HERE / filename).read_text())
        assert fixture.get('source', source) == source
        chart = build.assemble(fixture['exponent'], source=source)
        result = check(chart, fixture)
        print(f"{source}: {result['quadratic_rows']} primitive rows, {result['monomials']} "
              f"quartic coefficients, {result['variables']} variables; "
              f"SHA-256 {result['sha256_primitive_quartic_hex_json']}.")
