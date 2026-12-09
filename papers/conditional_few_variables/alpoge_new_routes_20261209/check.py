"""Exact certificates for rational sharpness of the triple-polar estimate.

Only Python's standard library is needed. This checks finite integer and
module-count assertions. It does not evaluate the Riemann--Roch function or
verify the conditional infinite-orbit height theorem.
"""

from fractions import Fraction
from math import isqrt, prod


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add(a, b):
    return trim([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def scale(a, scalar):
    return trim([scalar * value for value in a])


def mul(a, b):
    if not a or not b:
        return []
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return trim(result)


def power(a, exponent):
    result = [1]
    for _ in range(exponent):
        result = mul(result, a)
    return result


def divmod_poly(a, b):
    remainder = [Fraction(value) for value in a]
    quotient = [Fraction(0)] * max(0, len(a) - len(b) + 1)
    while remainder and len(remainder) >= len(b):
        shift = len(remainder) - len(b)
        coefficient = remainder[-1] / b[-1]
        quotient[shift] += coefficient
        for i, bi in enumerate(b):
            remainder[shift + i] -= coefficient * bi
        trim(remainder)
    return trim(quotient), remainder


def gcd_poly(a, b):
    while b:
        _, remainder = divmod_poly(a, b)
        a, b = b, remainder
    return scale(a, Fraction(1, a[-1]))


def check_five_torsion():
    # y^2=J, psi_3, and psi_4=4y*K on y^2=x^3-x.
    x = [0, 1]
    J = [0, -1, 0, 1]
    K = [1, 0, -5, 0, -5, 0, 1]
    psi3 = [-1, 0, -6, 0, 3]
    psi5 = add(scale(mul(power(J, 2), K), 32), scale(power(psi3, 3), -1))
    B = [1, 0, -2, 0, 5]
    C = [1, 0, 52, 0, -26, 0, -12, 0, 1]
    assert psi5 == mul(B, C)
    assert gcd_poly(B, C) == [1]
    assert gcd_poly(B, J) == [1]
    assert gcd_poly(B, [i * B[i] for i in range(1, len(B))]) == [1]

    # psi_6=2y*psi_3*(psi_5-4K^2), x([5]P)=x-psi_4*psi_6/psi_5^2.
    R = add(
        mul(x, power(psi5, 2)),
        scale(mul(mul(mul(J, K), psi3), add(psi5, scale(power(K, 2), -4))), -8),
    )
    # F_5=-16xy/(5B), so numerator(F_5^2+x([5]P)) is this S.
    S = add(scale(R, 25), scale(mul(mul(power(x, 2), J), power(C, 2)), 256))
    quotient, remainder = divmod_poly(S, B)
    assert remainder == []
    assert gcd_poly(quotient, B) == [1]
    assert gcd_poly(quotient, C) == [1]
    print("PASS: exact N=5 division-polynomial and pole-cancellation identities")


def primes_by_sieve(limit):
    marked = bytearray(b"\x01") * (limit + 1)
    marked[:2] = b"\x00\x00"
    for candidate in range(2, isqrt(limit) + 1):
        if marked[candidate]:
            start = candidate * candidate
            marked[start : limit + 1 : candidate] = b"\x00" * (
                (limit - start) // candidate + 1
            )
    return [p for p in range(2, limit + 1) if marked[p]]


def primes_by_trial_division(limit):
    return [
        candidate
        for candidate in range(2, limit + 1)
        if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1))
    ]


def main():
    check_five_torsion()
    all_primes = primes_by_sieve(8009)
    assert all_primes == primes_by_trial_division(8009)
    split = [p for p in all_primes if p % 4 == 1]
    assert len(split) == 500 and split[-1] == 8009

    # On F_p x F_p the two annihilator components agree exactly when both
    # coordinates are zero or both are nonzero. Check the claimed count by
    # literal enumeration, independently of the product calculation below.
    for p in split[:10]:
        symmetric = sum((a == 0) == (b == 0) for a in range(p) for b in range(p))
        assert symmetric == p * p - 2 * p + 2
        nonsymmetric = p * p - symmetric
        assert nonsymmetric == 2 * (p - 1)

    N = prod(split)
    n = N * N
    omitted = prod(p * p - 2 * p + 2 for p in split)
    e = n - omitted
    assert N.bit_length() == 5664
    assert 5 * omitted < n
    assert 5 * (omitted // (8009**2 - 2 * 8009 + 2)) >= n // 8009**2

    # Exact comparisons only; the decimal printed below is illustrative.
    degree_ratio = Fraction(2 * n + e, e)
    assert Fraction(3) < degree_ratio < Fraction(7, 2)
    height_ratio = Fraction(e, 2 * n + e)
    assert Fraction(2, 7) < height_ratio < Fraction(1, 3)
    probability = prod((Fraction(p * p - 2 * p + 2, p * p) for p in split))
    assert probability == Fraction(omitted, n)
    assert degree_ratio == 1 + 2 / (1 - probability)

    print("PASS: two prime enumerations, 500 split primes through 8009")
    print("PASS: 10 exact torsion-stratum enumerations")
    print("PASS: first cutoff with 5*omitted < N^2; N has 5664 bits")
    print("PASS: rational polar ratio is strictly between 3 and 7/2")
    print("Illustrative polar ratio:", float(degree_ratio))
    print("Illustrative reciprocal height ratio:", float(height_ratio))


if __name__ == "__main__":
    main()
