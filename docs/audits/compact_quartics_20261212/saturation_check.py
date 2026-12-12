"""Finite numerical details for the K=Q(sqrt(2)) saturation argument."""
from math import gcd


def reduced_order(p, rho):
    assert pow(rho, 2, p) == 2
    d = (3 - rho) % p
    assert (2 * d) % p
    return 1 + sum(
        (y * y - x ** 3 + d * d * x) % p == 0
        for x in range(p) for y in range(p)
    )


def main():
    orders = reduced_order(17, 6), reduced_order(23, 5)
    assert orders == (20, 24)
    assert gcd(*orders) == 4 and orders[0] % 23 and orders[1] % 17
    # 5 + 4 sqrt(2) < 11. Multiply the logarithmic inequality by 6.
    assert 4 ** 2 * 2 < 6 ** 2
    assert 11 ** 3 * 2 ** 58 < 7 ** 27
    print("Reduction orders", *orders)
    print("Torsion order 4 and strict saturation inequality verified.")


if __name__ == "__main__":
    main()
