#!/usr/bin/env python3
"""Exact certificate for simultaneous prepared failures of fixed conic norms.

This verifies the advertised finite fixture; it is not a rational-point
search and does not establish a lower bound for a full defining polynomial.
"""

from fractions import Fraction
from math import gcd, isqrt, prod
import json


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def val(n, p):
    assert n != 0
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result


def legendre(a, p):
    assert prime(p) and p > 2 and a % p
    value = pow(a % p, (p - 1) // 2, p)
    assert value in (1, p - 1)
    return 1 if value == 1 else -1


def crt_pair(r, modulus, s, new_modulus):
    assert gcd(modulus, new_modulus) == 1
    k = (s - r) * pow(modulus, -1, new_modulus) % new_modulus
    new_r = r + k * modulus
    assert new_r % modulus == r % modulus
    assert new_r % new_modulus == s % new_modulus
    return new_r, modulus * new_modulus


def main():
    d = 23
    deltas = (-1, 2, 3, 5, 7)
    menu = [(delta, Fraction(1), Fraction(1)) for delta in deltas]
    menu += list(zip(deltas, map(Fraction, (3, -5, 7, "11/13", "17/19")),
                     map(Fraction, (2, 3, -1, "3/2", "5/4"))))
    prepared_primes = [p for p in range(2, 38) if prime(p)]
    depth = 8
    a = prod(prepared_primes) ** (depth // 2)
    numerator = 16 * d * a * a
    avoid = set(prepared_primes + [d])
    obstructions = []
    all_support = prod(abs(mu.numerator * mu.denominator * lam.numerator
                           * lam.denominator) for _, mu, lam in menu)
    for delta, mu, lam in menu:
        q = 3
        split_parameter = lam.numerator * lam.denominator * d
        while (q in avoid or not prime(q)
               or (2 * d * delta * a * all_support) % q == 0
               or legendre(split_parameter, q) != 1 or legendre(delta, q) != -1):
            q += 2
        avoid.add(q)
        def polynomial(r):
            return lam.denominator * r * r - lam.numerator * numerator
        root = next(r for r in range(1, q) if polynomial(r) % q == 0)
        # A simple root has exactly one lift which remains zero mod q^2.
        lifts = [root + k * q for k in range(q)]
        assert sum(polynomial(r) % (q * q) == 0 for r in lifts) == 1
        lift = next(r for r in lifts if polynomial(r) % (q * q))
        assert val(polynomial(lift), q) == 1
        obstructions.append((delta, mu, lam, q, lift))

    residue, step = 1, 2 * a * d
    for _, _, _, q, lift in obstructions:
        residue, step = crt_pair(residue, step, lift, q * q)
    # This explicit threshold gives e < 1 / 10^12 without floating point.
    threshold = isqrt(numerator * 10**12) + 1
    T = residue + max(0, (threshold - residue + step - 1) // step) * step

    def check_member(denominator_root):
        assert denominator_root > 0 and denominator_root % (2 * a * d) == 1
        assert gcd(numerator, denominator_root) == 1
        e = Fraction(numerator, denominator_root * denominator_root)
        assert e.denominator == denominator_root * denominator_root
        assert 0 < e < Fraction(1, 10**12)
        assert val(e.numerator, 2) >= 4
        assert val(e.numerator, 2) % 2 == 0
        odd_unit = e.numerator // (2 ** val(e.numerator, 2))
        # Odd squares and the odd square denominator are 1 mod 8.
        assert odd_unit % 8 == 7
        assert e.denominator % 8 == 1
        for p in prepared_primes:
            assert e.denominator % p != 0
            assert val(e.numerator, p) >= depth
        for delta, mu, lam, q, lift in obstructions:
            complement = mu * (1 - lam * e)
            assert denominator_root % (q * q) == lift
            assert complement.denominator % q != 0
            assert val(complement.numerator, q) == 1
            assert legendre(delta, q) == -1
            assert legendre(lam.numerator * lam.denominator * d, q) == 1
        return e

    e1, e2 = check_member(T), check_member(T + step)
    assert e2 < e1
    print(json.dumps({
        "status": "PASS",
        "scope": "exact prepared fixtures; no defining-variable reduction claimed",
        "d": d,
        "prepared_primes": prepared_primes,
        "minimum_preparation_depth": depth,
        "norm_obstructions": [
            {"delta": delta, "mu": str(mu), "lambda": str(lam),
             "prime": q, "root_mod_prime_squared": lift,
             "valuation_of_scaled_complement": 1}
            for delta, mu, lam, q, lift in obstructions
        ],
        "numerator": e1.numerator,
        "denominator_root": T,
        "progression_step": step,
        "checked_progression_members": 2,
    }, indent=2))


if __name__ == "__main__":
    main()
