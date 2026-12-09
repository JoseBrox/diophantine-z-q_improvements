#!/usr/bin/env python3
"""Exact arithmetic supporting low_degree_sections.md.

This does not enumerate bounded rational curves, select the successful
multiple n, or verify a Diophantine receiver.
"""

from fractions import Fraction as Q


def point_count(p, roots):
    assert len({r % p for r in roots}) == 3
    values = []
    for x in range(p):
        value = 1
        for root in roots:
            value = value * (x - root) % p
        values.append(value)
    pairs = 1 + sum(y * y % p == z for z in values for y in range(p))
    euler = 1 + sum(1 if z == 0 else 2 if pow(z, (p - 1) // 2, p) == 1 else 0 for z in values)
    assert pairs == euler
    return pairs


def add(a, b):
    out = dict(a)
    for k, coefficient in b.items():
        out[k] = out.get(k, 0) + coefficient
    return {k: c for k, c in out.items() if c}


def mul(a, b):
    out = {}
    for k, c in a.items():
        for l, d in b.items():
            out[k + l] = out.get(k + l, 0) + c * d
    return {k: c for k, c in out.items() if c}


def scale(a, scalar):
    return {k: scalar * c for k, c in a.items() if scalar * c}


def evaluate(a, x):
    return sum(c * x**k for k, c in a.items())


def curve_fixture(a, b, point, expected_double, expected_short_x):
    s, t = map(Q, point)
    assert t * t == s * (s - a) * (s - b)
    a2, a4 = -(a + b), a * b
    slope = (3 * s * s + 2 * a2 * s + a4) / (2 * t)
    x2 = slope * slope - a2 - 2 * s
    y2 = -t + slope * (s - x2)
    assert (x2, y2) == expected_double
    assert y2 * y2 == x2**3 + a2 * x2**2 + a4 * x2
    assert 9 * x2 + 3 * a2 == expected_short_x
    assert expected_short_x.denominator > 1
    short_a = 81 * a4 - 27 * a2 * a2
    short_b = 54 * a2**3 - 243 * a2 * a4
    assert (27 * y2)**2 == expected_short_x**3 + short_a * expected_short_x + short_b

    # X(1+sX)(1+(s-a)X)(1+(s-b)X)/t^2.
    quartic = {1: Q(1)}
    for coefficient in (s, s - a, s - b):
        quartic = mul(quartic, {0: Q(1), 1: coefficient})
    quartic = scale(quartic, 1 / (t * t))
    assert quartic[4] == 1
    roots = (Q(0), -1 / s, -1 / (s - a), -1 / (s - b))
    assert len(set(roots)) == 4
    assert all(evaluate(quartic, root) == 0 for root in roots)

    # Substitute u=s+1/X into u(u-a)(u-b); this is Laurent arithmetic.
    u = {0: s, -1: Q(1)}
    cubic = mul(mul(u, add(u, {0: -a})), add(u, {0: -b}))
    transformed = scale(mul({4: Q(1)}, cubic), 1 / (t * t))
    assert transformed == quartic
    return quartic


def main():
    # Pairing on rho^*L,K_V has matrix diag(4,-4); F=L-K_V.
    L2, LK, K2 = 4, 0, -4
    F2 = L2 - 2 * LK + K2
    KF = LK - K2
    relative2 = 4 * L2 - 4 * LK + K2
    assert (F2, KF, relative2) == (0, 4, 12)
    assert 1 + (F2 + KF) // 2 == 3
    for e in (1, 2):
        for singular_fibers in range(1, 18):
            upper_exclusive = (15 * singular_fibers - 13) * e - 10
            assert upper_exclusive <= 474
    assert (15 * 17 - 13) * 2 - 10 - 1 == 473

    curve_fixture(4, 6, (8, 8), (Q(25, 4), Q(-15, 8)), Q(105, 4))
    curve_fixture(4, -10, (8, 24), (Q(169, 36), Q(-1495, 216)), Q(241, 4))
    counts = (point_count(23, (0, 4, 6)), point_count(23, (0, 4, -10)))
    assert counts == (24, 32)
    traces = tuple(24 - n for n in counts)
    assert traces == (0, -8)
    assert traces[0] % 23 == 0 and traces[1] % 23 != 0

    print("PASS: relative-canonical intersections, genus three, and uniform Tan cutoff 473")
    print("PASS: both exact doubles and integral short-model nontorsion certificates")
    print("PASS: both monic split-quartic changes by formal Laurent arithmetic")
    print("PASS: independent point counts at p=23 distinguish supersingular and ordinary reductions")
    print("Scope: no bounded-curve enumeration, successful n, new supplier, or variable count computed.")


if __name__ == '__main__':
    main()
