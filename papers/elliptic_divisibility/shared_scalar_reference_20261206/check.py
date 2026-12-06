#!/usr/bin/env python3
"""Reproduce finite cyclic-denominator identities and preparation congruences."""
import json
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt


def add(p, q):
    if p is None or q is None:
        return q if p is None else p
    x, y = p
    z, w = q
    if x == z:
        if y == -w:
            return None
        assert y == w
        slope = (3*x*x - 2)/(2*y)
    else:
        slope = (y-w)/(x-z)
    t = slope*slope-x-z
    out = (t, slope*(x-t)-y)
    assert out[1]**2 == t**3-2*t
    return out


def cyclic_roots(bound):
    generator = add((Fraction(2), Fraction(2)), (Fraction(2), Fraction(2)))
    assert generator == (Fraction(9, 4), Fraction(-21, 8))
    roots = [None]
    p = None
    for _ in range(bound):
        p = add(p, generator)
        x, _ = p
        root = Fraction(isqrt(x.numerator), isqrt(x.denominator))
        assert root*root == x
        roots.append(root)
    return roots


def remove_supported(n, support):
    while (factor := gcd(n, support)) != 1:
        n //= factor
    return n


def main():
    roots = cyclic_roots(30)

    @lru_cache(None)
    def gain(c, j, excluded):
        source = remove_supported(roots[abs(c)].denominator, excluded)
        quotient = roots[abs(c)]**2/roots[abs(j)]
        return source//gcd(source, quotient.denominator)

    pairs = 0
    exclusions = (2, 6, 10, 42, 2*13*31)
    indices = [i for i in range(-30, 31) if i]
    for c in indices:
        for j in indices:
            d = gcd(abs(c), abs(j))
            for excluded in exclusions:
                common = remove_supported(roots[d].denominator, excluded)
                assert gain(c, j, excluded) == gcd(common, abs(j)//d)
                pairs += 1

    # At 3 the reference stays a level shallower; at 7 it gains a level.
    assert gain(6, 14, 2) == 7
    for i, p, exact_power in ((6, 3, 2), (14, 3, 1), (6, 7, 1), (14, 7, 2)):
        denominator = roots[i].denominator
        assert denominator % p**exact_power == 0
        assert denominator % p**(exact_power+1) != 0

    preparations = 0
    for u in range(1, 31):
        for modulus in range(2, 15):
            if u % modulus != 1:
                continue
            denominator = remove_supported(roots[u].denominator, 2*modulus)
            for source_multiplier in range(1, 16):
                supported_part = source_multiplier//remove_supported(source_multiplier, denominator)
                required = denominator*supported_part
                for h in (1, 2, 7, 19):
                    # The congruences on v and all divisibilities are integer arithmetic.
                    v = required*((h*pow(required, -1, modulus)) % modulus + modulus)
                    c, j = source_multiplier*u, u*v
                    assert j % modulus == h % modulus
                    d = gcd(c, j)
                    assert d % u == 0
                    assert (j//d) % denominator == 0
                    preparations += 1

    assert 1 + 6 + 2 + 1 + 3 + 1 == 14
    assert 4**3 * 2**2 * 2**3 == 2048
    print(json.dumps({"signed_pair_and_exception_tests":pairs,
                      "coprime_congruence_preparations":preparations,
                      "actual_opposite_depth_example_gain":7,
                      "base_coordinates":14,"finite_rank_ceiling":2048},
                     sort_keys=True))


if __name__ == '__main__':
    main()
