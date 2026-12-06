"""Check the emitted contact rows against the independently derived binary-form fixture."""
from fractions import Fraction as Q
from math import prod
from pathlib import Path
from runpy import run_path

from circuit import Chart
from contacts import contacts


FIXTURE = Path(__file__).resolve().parents[2] / 'papers/contact_heights/ordinary_contact_conic_20261206/check_implementation.py'


def check():
    reference = run_path(str(FIXTURE))
    add, multiply, scale = [reference[name] for name in ('add', 'multiply', 'scale')]
    D, base, branches = [reference[name] for name in ('D', 'BASE', 'BRANCH')]
    u, v = [1, base], [0, 1]
    factors = []
    for j in range(4):
        a, b = 1 + D*j*j, 2*j
        num = add(scale(u, a), scale(v, D*b))
        den = add(scale(u, b), scale(v, a))
        factors.extend(den if c is None else add(num, scale(den, -c)) for c in branches)
    midpoint = -sum(Q(c, d) for c, d in factors) / len(factors)
    c = Q(210, 192**2)
    g0, g1, g2 = -c, -2*c*base, c*(D-base**2)
    alpha = Q(210*3722, 192)
    assert alpha**2 == g2

    chart = Chart()
    t = chart.var('t')
    for intercept, tag in [(1, 'a'), (2, 'b')]:
        first = len(chart.rows)
        result = contacts(chart, t, tag)
        rows = [row for _, row in chart.rows[first:]]
        assert len(rows) == 8 and all(row.degree <= 2 for row in rows)
        # G(t)=(alpha*t+intercept)^2 on this rational fibre.
        slope = (intercept**2-g0)/(g1-2*alpha*intercept)
        reciprocal = 1/(slope-midpoint)
        weight = prod((slope+Q(c0, c1))/(slope-midpoint) for c0, c1 in factors)
        assert weight
        conic_rhs = prod((c0+c1*slope)*reciprocal for c0, c1 in factors)
        sqrt_g = (alpha*slope+intercept)*reciprocal
        conic_u = (conic_rhs+1)/2
        conic_v = (conic_rhs-1)/(2*sqrt_g)
        assert conic_u**2 - sqrt_g**2*conic_v**2 == conic_rhs
        values = {chart.names.index('t')+1: slope}

        def set_value(label, val):
            values[chart.names.index(tag+'.'+label)+1] = val

        def evaluate(poly):
            return sum(coeff * prod(values[i] for i in monomial)
                       for monomial, coeff in poly.terms.items())

        for label, val in [('reciprocal', reciprocal), ('power2', reciprocal**2),
                           ('power4', reciprocal**4), ('power5', reciprocal**5),
                           ('weight', weight), ('normU', conic_u), ('normV', conic_v),
                           ('scaledV', reciprocal*conic_v)]:
            set_value(label, val)
        set_value('squareRootPolynomial', 0)
        set_value('squareRootPolynomial', -evaluate(rows[4]))
        assert all(evaluate(row) == 0 for row in rows)
        assert evaluate(result) == weight and result.key in chart.guards
    assert len(chart.names) == 1+2*9 and len(chart.guards) == 2
    print('Two contact charts: 18 registers, 16 quadratic rows, two guards; exact rational fibres verified.')


if __name__ == '__main__':
    check()
