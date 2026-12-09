#!/usr/bin/env python3
"""Exact finite checks for contact_followup.md; no third-party packages.

The geometric and Vojta arguments are proved in the note.  This program
checks a finite relaxation of their pole-count bookkeeping, the uniform
margin, two polynomial substitutions, and rational height fixtures.
"""

from fractions import Fraction
from math import gcd


def profile_check():
    checked = 0
    sharp = 0
    for n in range(1, 7):
        profiles = [
            (d, e, a, b)
            for d in range(2 * n + 4)
            for e in range(min(d, n) + 1)
            for a in range(e + 1)
            for b in range(a + 1)
        ]
        for d1, e1, a1, b1 in profiles:
            for d2, e2, a2, b2 in profiles:
                if e2 and d1 < e1 + a1:
                    continue
                if e1 and d2 < e2 + a2:
                    continue
                if b2 and d1 < 2 * n + a1:
                    continue
                if b1 and d2 < 2 * n + a2:
                    continue
                # The least permitted l_i gives the worst lower bound.
                l1 = max(0, n - d1) if e2 else 0
                l2 = max(0, n - d2) if e1 else 0
                if l1 > n - e1 or l2 > n - e2:
                    continue
                lower = (
                    3 * (d1 + d2)
                    - e1 - a1 - b1 + l1
                    - e2 - a2 - b2 + l2
                )
                assert lower >= 2 * (d1 + d2)
                checked += 1
                sharp += lower == 2 * (d1 + d2) and d1 + d2 > 0
    assert sharp > 0
    return checked, sharp


def margin_check():
    checked = 0
    for p in range(1, 151):
        for q in range(p + 1):
            v = p - q
            for d in range(v // 2 + 1):
                if 2 * q > p + d:
                    continue
                assert 20 * v - 25 * d >= 3 * p
                # epsilon=1/100: the quadratic coefficient is >=7p/25.
                assert (
                    2 * (1 - Fraction(1, 100)) * p
                    - 2 * q - Fraction(5, 2) * d
                    >= Fraction(7, 25) * p
                )
                checked += 1
    assert checked > 0
    return checked


# Sparse polynomials in two variables, with integer coefficients.
def add(a, b):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = out.get(monomial, 0) + coefficient
        if not out[monomial]:
            del out[monomial]
    return out


def scale(a, scalar):
    return {m: scalar * c for m, c in a.items() if scalar * c}


def multiply(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            monomial = (i + k, j + l)
            out[monomial] = out.get(monomial, 0) + c * d
    return {m: c for m, c in out.items() if c}


def blowup_check():
    one = {(0, 0): 1}
    b = {(1, 0): 1}
    t = {(0, 1): 1}
    a = multiply(b, t)
    numerator = add(add(a, b), scale(multiply(a, b), -32))
    denominator = scale(multiply(a, b), 2)
    first_num = add(add(t, one), scale(multiply(b, t), -32))
    first_den = scale(multiply(b, t), 2)
    assert numerator == multiply(b, first_num)
    assert denominator == multiply(b, first_den)

    v = t
    t_second = add(scale(one, -1), multiply(b, v))
    num_second_uncancelled = add(
        add(t_second, one), scale(multiply(b, t_second), -32)
    )
    den_second_uncancelled = scale(multiply(b, t_second), 2)
    second_num = add(add(v, scale(one, 32)), scale(multiply(b, v), -32))
    second_den = scale(t_second, 2)
    assert num_second_uncancelled == multiply(b, second_num)
    assert den_second_uncancelled == multiply(b, second_den)

    # On the second exceptional divisor b=0, the denominator is -2,
    # hence the two pencil coordinates cannot vanish simultaneously.
    assert {m: c for m, c in second_den.items() if m[0] == 0} == {(0, 0): -2}
    return 5


def rational_height_check():
    checked = 0
    for a in range(1, 81):
        for b in range(1, 81):
            if gcd(a, b) != 1:
                continue
            s = Fraction(a, b)
            for B in (1, 9, 65, 257, 65537):
                M = B + 8 * s
                assert M.denominator == (8 * s).denominator
                assert b % M.denominator == 0
                assert gcd(B * b + 8 * a, b) <= 8
                assert 8 * max(M.numerator, M.denominator) >= max(a, b)
                checked += 1
    return checked


def main():
    profiles, sharp = profile_check()
    margins = margin_check()
    substitutions = blowup_check()
    heights = rational_height_check()
    print(f"PASS: {profiles} feasible pole profiles; {sharp} attain the relaxed factor two")
    print(f"PASS: {margins} integer degree triples satisfy the exact strict margin")
    print(f"PASS: {substitutions} formal blowup chart identities and guards")
    print(f"PASS: {heights} rational denominator and positive-height fixtures")
    print("Scope: finite exact checks; universal geometry and conditional heights are proved in the note.")


if __name__ == "__main__":
    main()
