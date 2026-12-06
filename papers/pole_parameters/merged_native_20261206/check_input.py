"""Exhaust the local residue classes needed by both merged-pole constructions."""
from collections import Counter


def cubic(argument, modulus):
    source = (1 + argument * argument) % modulus
    y = (2401 + 105 * 2**20 * source * source) % modulus
    return y * (y - 1) * (32 * y + 343) % modulus


def squareclasses(prime, precision):
    modulus = prime**precision
    unit_modulus = 8 if prime == 2 else prime
    counts = Counter()
    for argument in range(modulus):
        value = 346 * 193 * cubic(argument, modulus) % modulus
        assert value, (prime, argument, "insufficient precision")
        valuation = 0
        while value % prime == 0:
            valuation += 1
            value //= prime
        assert prime**(precision - valuation) >= unit_modulus
        assert valuation % 2 == 0, (prime, argument, valuation)
        unit = value % unit_modulus
        if prime == 2:
            assert unit == 1, (prime, argument, unit)
        else:
            assert pow(unit, (prime - 1) // 2, prime) == 1, (prime, argument, unit)
        counts[valuation] += 1
    return dict(sorted(counts.items()))


def main():
    # Each residue of F is a polynomial in the residue of the original input.
    # The modulus retains the valuation and every unit digit affecting squareness.
    for prime, precision, depths in ((2, 9, {6}), (3, 3, {2}),
                                     (5, 5, {2, 4}), (7, 3, {2})):
        counts = squareclasses(prime, precision)
        assert set(counts) == depths
        print(f"p={prime}, all {prime**precision} inputs give squares; depth counts {counts}")

    p = 193
    e = 45441143 * pow(13824, -1, p) % p
    assert e == 109
    for x in range(p):
        r = cubic(x, p)
        assert r not in (0, e), (x, r)
    assert 346 % p != 0
    print("All 193 integral residue classes have r and r-e units; v_193(F)=1.")


if __name__ == "__main__":
    main()
