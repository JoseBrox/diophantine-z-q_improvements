"""Deterministic finite checks accompanying the research notes. Uses only Python's standard library."""
from fractions import Fraction as Q
from itertools import product
import math


def valuation(n, p):
    if n == 0:
        return math.inf
    if isinstance(n, Q):
        return valuation(n.numerator, p) - valuation(n.denominator, p)
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def check_contact_constants():
    epsilon = Q(1, 100)
    ax = Q(2, 5) * (6 - 2*epsilon) - Q(3, 5) * (1 + epsilon) - Q(7, 5)
    ay = Q(3, 5) * (4 - 2*epsilon) - Q(2, 5) * (1 + epsilon) - Q(8, 5)
    assert (ax, ay) == (Q(193, 500), Q(48, 125))
    kappa = Q(1001, 1000)
    coefficient = 1/(4/kappa - 3)
    assert coefficient == Q(1001, 997)
    assert 3 * min(ax, ay) > coefficient
    assert Q(93, 500) - Q(24, 5)*epsilon/(1 - 3*epsilon) == Q(93, 500) - Q(24, 485) > 0


def degree_bounds(p, q, raw, prefix, guard, rescale):
    # raw contains numerator, denominator weights after the indicated test powers.
    factors = tuple(max(p + n, q + d) for n, d in raw)
    n = sum(factors)
    l = 4*q + sum(d for _, d in raw)
    norm = 2*max(n, l)
    trace = n + l
    j = norm + max(p + 12, q)
    k = max(q + j, 2*p + 12 + trace)
    term = max(2*q, 2*p+4) if rescale else max(2*q+4, 2*p)
    rad = max(2*k, p+q+2*j) + 2*term
    root = 2*((rad + 3)//4)
    omega = root + prefix
    return factors, (n, l, norm, trace, j, k, term, rad, root, omega, 1 + 128*max(omega, 1 + guard))


def check_degrees():
    old = [(8, 2), (10, 6), (4, 0), (12, 8)]
    factors, bounds = degree_bounds(16, 22, old, 18, 46, False)
    assert factors == (24, 28, 22, 30) and bounds[-1] == 41473
    signed = [(8, 2), (12, 8), (4, 0), (16, 12)]
    factors, bounds = degree_bounds(12, 14, signed, 24, 38, True)
    assert factors == (20, 24, 16, 28) and bounds == (88, 78, 176, 166, 200, 214, 28, 484, 242, 266, 34049)
    ordinary = [(8, 2), (10, 6), (6, 0), (14, 10)]
    factors, bounds = degree_bounds(32, 38, ordinary, 18, 78, True)
    assert factors == (40, 44, 38, 48) and bounds == (170, 170, 340, 340, 384, 422, 76, 996, 498, 516, 66049)


def odd_congruence_profiles():
    # A profile consists of type, reciprocal-abscissa valuation and slope valuation.
    points = [('F', 2*d, -d) for d in range(1, 8)]
    points += [('T', -2*d, -d) for d in range(1, 8)]
    points += [('U', 0, v) for v in [0, 1, 2, 3, 4, 5, 6, math.inf]]
    tested = passed = 0
    for a, b, e, mu in product(points, points, range(-6, 7), range(1, 16, 2)):
        typ_a, fa, sa = a
        typ_b, fb, sb = b
        for g in ([-2*abs(e)] if e else range(0, 10, 2)):
            if 2*g >= mu or 2*(g+fa+fb) <= mu:
                continue
            first = e+sb
            if first == sa and first != math.inf:
                errors = [*range(int(first), 20), math.inf]
            else:
                errors = [min(first, sa)]
            for err in errors:
                tested += 1
                if 2*(2*err-fa) <= mu:
                    continue
                passed += 1
                assert typ_a == typ_b == 'F'
                # err - sb is v(X - S_H/S_U); -sa and -sb are the depths.
                assert err - sb >= 1-sa-sb >= 3
    assert tested > passed > 0
    return tested, passed


def add(left, right, d):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    xx, yy = right
    if x == xx and y == -yy:
        return None
    if left == right:
        slope = (3*x*x - d)/(2*y)
    else:
        slope = (yy-y)/(xx-x)
    x3 = slope*slope-x-xx
    return x3, slope*(x-x3)-y


def multiply(point, n, d):
    acc = None
    while n:
        if n & 1:
            acc = add(acc, point, d)
        point = add(point, point, d)
        n >>= 1
    return acc


def actual_formal_ratios():
    count = 0
    nonintegral = 0
    for p in (7, 11, 13):
        # Smooth at p and P has parameter of depth one. The curve is y²=x³-dx.
        d = -(2+p**4)
        base = Q(1, p*p), Q(1+p**4, p**3)
        assert base[1]**2 == base[0]**3-d*base[0]
        ns = [1, 2, p, p+1, 2*p]
        ps = {n: multiply(base, n, d) for n in ns}
        slopes = {n: y/x for n, (x, y) in ps.items()}
        for h, j in product(ns, repeat=2):
            x = Q(j, h)
            ratio = slopes[h]/slopes[j]
            depth = min(-valuation(slopes[h], p), -valuation(slopes[j], p))
            assert depth >= 1
            assert valuation(Q(h, j)*ratio-1, p) >= 4*depth
            assert valuation(h*ratio-j, p) >= 4*depth + valuation(j, p)
            count += 1
            nonintegral += valuation(x, p) < 0
    return count, nonintegral


def parameterized_quadratic_cover():
    count = 0
    for d, j in product([7, 15, 23, 31, 39], range(1, 7)):
        k = Q(1, (2*3*5*7*d)**j)
        t = (k*k - 3*d)/(2*k)
        b = d/t**2
        y = (k*k + 3*d)/(2*k*t)
        assert y*y == 1+3*b and 0 < b < 1
        assert math.isqrt(b.denominator)**2 == b.denominator
        assert valuation(b, 2) >= 4 and valuation(b, 2)%2 == 0
        unit = b / 2**valuation(b, 2)
        assert unit.numerator * pow(unit.denominator, -1, 8) % 8 == 7
        count += 1
    return count


if __name__ == '__main__':
    check_contact_constants()
    check_degrees()
    tested, passed = odd_congruence_profiles()
    count, nonintegral = actual_formal_ratios()
    cover = parameterized_quadratic_cover()
    print('Exact degree ceilings 41473, 34049, 66049')
    print(f'{tested} finite error-valuation profiles checked, {passed} passing profiles')
    print(f'{count} exact elliptic slope ratios including {nonintegral} nonintegral j/h')
    print(f'{cover} prepared quadratic-cover parameters checked')
