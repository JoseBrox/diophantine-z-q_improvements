"""Check the norm-31 Gaussian ray example using exact integers."""
from math import gcd, isqrt


def prime_factors(n):
    factors = set()
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.add(divisor)
            n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        factors.add(n)
    return factors


def add(left, right, d, p):
    if left is None:
        return right
    if right is None:
        return left
    x, y = left
    u, v = right
    if x == u and (v + y) % p == 0:
        return None
    if x == u:
        slope = (3 * x * x - d * d) * pow(2 * y, -1, p)
    else:
        slope = (v - y) * pow(u - x, -1, p)
    z = (slope * slope - x - u) % p
    return z, (slope * (x - z) - y) % p


def multiply(point, n, d, p):
    result = None
    while n:
        if n % 2:
            result = add(result, point, d, p)
        point = add(point, point, d, p)
        n //= 2
    return result


def check():
    a, b = -540855, 12496
    p = a * a + b * b
    assert p == 292680281041 and prime_factors(p) == {p}
    for modulus, real, imag in [(16, 9, 0), (3 * 5 * 7 * 17, 0, 1), (31, 2, 3)]:
        assert (a % modulus, b % modulus) == (real, imag)
    minus = (a - 1) ** 2 + b * b
    plus = (a + 1) ** 2 + b * b
    assert (minus, plus) == (292681362752, 292679199332)
    assert gcd(minus, plus) == 4 and gcd(minus * plus, 3 * 5 * 7 * 17 * 31) == 1
    assert minus % 128 == 64 and plus % 8 == 4
    imag = -a * pow(b, -1, p) % p
    assert (imag * imag + 1) % p == 0

    def character(value):
        residue = pow(value, (p - 1) // 2, p)
        return -1 if residue == p - 1 else residue

    for radicand in [-210, -105, -70, -42, -30, 2 + 2 * imag]:
        assert character(radicand) == 1
    for r, sign, n, order in [(66400511299, -1, plus, 73169799833),
                              (226279769742, 1, minus, 18292585172)]:
        assert r * r % p == 2
        d = (9 + 5 * r) % p
        x, y = (7 - 5 * r) % p, (24 - 20 * r) % p
        assert (y * y - x ** 3 + d * d * x) % p == 0
        assert character(d) == sign
        assert all(character(t) == 1 for t in [x, x - d, x + d])
        assert multiply((x, y), order, d, p) is None
        assert all(multiply((x, y), order // ell, d, p) is not None
                   for ell in prime_factors(order))
        assert n % (4 * order) == 0
        radius = isqrt(4 * p)
        low, high = p + 1 - radius, p + 1 + radius
        assert low <= n <= high and n - order < low and n + order > high
    print('Gaussian ray, five characters, coprime quarter orders and both local doubles verified.')


if __name__ == '__main__':
    check()
