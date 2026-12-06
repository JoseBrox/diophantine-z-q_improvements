"""Exact descent and generator check for y^2 = x^3 - (9+5 sqrt(2))^2 x."""
from itertools import product
from math import isqrt

ONE = (1, 0)
ZERO = (0, 0)
D = (9, 5)
P_X = (7, -5)
P_Y = (24, -20)
BASIS = [(-1, 0), (1, 1), (0, 1), D]


def mul(x, y):
    a, b = x
    c, e = y
    return a*c + 2*b*e, a*e + b*c


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[0], -x[1]


def conj(x):
    return x[0], -x[1]


def norm(x):
    return x[0]**2 - 2*x[1]**2


def sign(x):
    a, b = x
    if a >= 0 and b >= 0:
        return int(x != ZERO)
    if a <= 0 and b <= 0:
        return -1
    return 1 if (a*a > 2*b*b) == (a > 0) else -1


def signs(x):
    return sign(x), sign(conj(x))


def cubic(x):
    return mul(x, mul(add(x, neg(D)), add(x, D)))


def square_root(x):
    """Return an integral square root in Z[sqrt(2)] if one exists."""
    a, b = x
    n = norm(x)
    if n < 0 or a < 0:
        return None
    t = isqrt(n)
    if t*t != n:
        return None
    for m in {a+t, a-t}:
        if m < 0 or m % 2:
            continue
        h = isqrt(m//2)
        if 2*h*h != m:
            continue
        if h:
            if b % (2*h):
                continue
            j = b//(2*h)
        else:
            j = isqrt(a//2)
        if mul((h, j), (h, j)) == x:
            return h, j
    return None


def dyadic(x):
    """Class modulo local squares as valuation parity and a canonical unit."""
    assert x != ZERO
    a, b = x
    parity = 0
    while a % 2 == 0:
        a, b = b, a//2
        parity ^= 1
    c, e = mul((a, b), (3, 2))
    return parity, *min((a % 8, b % 4), (c % 8, e % 4))


def local_mul(u, v):
    prod = mul(u[1:], v[1:])
    return u[0] ^ v[0], *dyadic(prod)[1:]


def local_image():
    unit = dyadic(ONE)
    group = {(unit, unit)}
    generators = [(dyadic((-1, 0)), dyadic(neg(D))), (dyadic(D), unit)]
    for x in [(-4, 0), (3, 3)]:
        assert dyadic(cubic(x)) == unit
        generators.append((dyadic(x), dyadic(add(x, neg(D)))))
    for u, v in generators:
        group |= {(local_mul(g, u), local_mul(h, v)) for g, h in group}
    assert len(group) == 16
    return group


def global_classes():
    values = []
    for n in range(16):
        x = ONE
        for k, factor in enumerate(BASIS):
            if n & (1 << k):
                x = mul(x, factor)
        values.append(x)
    return values


def check_descent():
    values = global_classes()
    local2 = local_image()

    # At (d), the uniformizer is d and pi = 23 mod 31.
    def odd_class(n):
        a, b = values[n & 7]
        residue = (a + 23*b) % 31
        assert residue
        return n >> 3, int(pow(residue, 15, 31) != 1)

    odd_torsion = {(odd_class(i), odd_class(j)) for i, j in
                   [(0, 0), (1, 9), (8, 0), (9, 9)]}
    assert len(odd_torsion) == 4
    pairs = [(i, j) for i, j in product(range(16), repeat=2)
             if signs(values[i]) == signs(values[j])]
    assert len(pairs) == 64
    pairs = [(i, j) for i, j in pairs
             if (odd_class(i), odd_class(j)) in odd_torsion]
    assert len(pairs) == 32
    pairs = {(i, j) for i, j in pairs if (dyadic(values[i]), dyadic(values[j])) in local2}
    expected = {(0, 0), (1, 9), (2, 10), (3, 3),
                (8, 0), (9, 9), (10, 10), (11, 3)}
    assert pairs == expected
    eps = BASIS[1]
    assert mul(P_X, mul(eps, mul(eps, eps))) == (-1, 0)
    assert mul(P_X, mul((8, 5), (8, 5))) == add(P_X, neg(D))
    assert mul(P_Y, P_Y) == cubic(P_X)
    print("Full two-descent: 256 -> 64 -> 32 -> 8. Rank 1 and Sha[2] = 0.")


def check_torsion():
    for p, t, expected in [(7, 3, 8), (17, 6, 20)]:
        assert t*t % p == 2
        delta = (D[0] + D[1]*t) % p
        assert delta
        order = 1 + sum((y*y - x*(x-delta)*(x+delta)) % p == 0
                        for x, y in product(range(p), repeat=2))
        assert order == expected
    print("Good reduction orders 8 and 20. Torsion is (Z/2)^2.")


def absv(x):
    return x if sign(x) >= 0 else neg(x)


def max_one(x):
    u = absv(x)
    return ONE if sign(add(u, neg(ONE))) <= 0 else u


def check_primitivity():
    assert norm(add(ONE, mul(D, D))) == 1224
    assert 4**3 * 1224 < 44**3
    assert 31**6 * 44 < 16**9
    # H(a+b*pi)<32 gives |a|<1024 and |a^2-2b^2|<1024.
    # Test both real embeddings for the exact absolute multiplicative height.
    count = 0
    points = set()
    for a in range(-1023, 1024):
        low = max(0, (a*a - 1023 + 1)//2)
        high = (a*a + 1023)//2
        first = isqrt(low)
        if first*first < low:
            first += 1
        for b_abs in range(first, isqrt(high) + 1):
            for b in ({b_abs, -b_abs} if b_abs else {0}):
                x = (a, b)
                height_sq = mul(max_one(x), max_one(conj(x)))
                if sign(add(height_sq, (-1024, 0))) >= 0:
                    continue
                count += 1
                if square_root(cubic(x)) is not None:
                    points.add(x)
    assert count == 11471
    assert points == {neg(D), ZERO, D, P_X}
    print("Primitivity: 11,471 possible integral abscissas, only 0, +/-d, x(P) lift.")


if __name__ == "__main__":
    check_descent()
    check_torsion()
    check_primitivity()
