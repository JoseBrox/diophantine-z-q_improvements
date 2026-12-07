"""Exact four-list norm chart and its quadratic circuit. Standard-library Python."""
from fractions import Fraction as Q
from math import lcm


D = 13213266721
BASE = -101509
BRANCH = [None, -115537, -114961, 1267439, -121711]
LABELS = [-210, -105, -70, -42, -30]
POWERS = [0, 1, 2, 4, 5]


def add(p, q):
    return [a + b for a, b in zip(p + [0] * max(0, len(q) - len(p)),
                                   q + [0] * max(0, len(p) - len(q)))]


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def scale(p, a):
    return [a * b for b in p]


def at(p, t):
    out = 0
    for a in reversed(p):
        out = out * t + a
    return out


def square_test(q):
    from math import isqrt
    q = Q(q)
    return q > 0 and isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator


def circle(a, b):
    """Multiply polynomials written as a+b*sqrt(D) modulo the quadratic relation."""
    r, s = a
    u, v = b
    return r * u + D * s * v, r * v + s * u


def field_power(a, n):
    out = (1, 0)
    for _ in range(n):
        out = circle(a, out)
    return out


def field_at(p, x):
    r, s = 0, 0
    for a in reversed(p):
        r, s = circle((r, s), x)
        r += a
    return r, s


def square_root_at_infinity(poly):
    n = (len(poly) - 1) // 2
    leading = poly[-1]
    root = [Q(0)] * n + [Q(1)]
    for k in range(1, n + 1):
        deg = 2 * n - k
        root[n - k] = (Q(poly[deg], leading) - multiply(root, root)[deg]) / 2
    remainder = add(poly, scale(multiply(root, root), -leading))
    assert not any(remainder[n:])
    return root, remainder[:n]


def as_quadratic(poly):
    q = {}
    for n, coeff in enumerate(poly):
        i, j = next((i, j) for i in POWERS for j in POWERS if i <= j and i + j == n)
        if coeff:
            q[i, j] = coeff
    return q


def expand_quadratic(q):
    out = [0] * (max(i + j for i, j in q) + 1)
    for (i, j), c in q.items():
        out[i + j] += c
    return out


def check():
    assert [576 * y - 115537 for y in [0, 1, 2401, Q(-343, 32)]] == BRANCH[1:]
    assert 576 * Q(1169, 48) - 115537 == BASE
    assert D - BASE ** 2 == 210 * 3722 ** 2
    U, V = [1, BASE], [0, 1]
    G = scale(add(scale(multiply(V, V), D), scale(multiply(U, U), -1)), Q(210, 192**2))
    assert square_test(G[-1])
    B, positions = [1], set()
    for j in range(4):
        a, b = 1 + D * j * j, 2 * j
        assert a * a - D * b * b == (1 - D * j * j) ** 2
        n = add(scale(U, a), scale(V, D * b))
        d = add(scale(U, b), scale(V, a))
        for branch, label in zip(BRANCH, LABELS):
            factor = d if branch is None else add(n, scale(d, -branch))
            t0 = -Q(factor[0], factor[1])
            assert t0 not in positions and square_test(at(G, t0) / label)
            positions.add(t0)
            B = multiply(B, factor)
    assert len(positions) == 20 and len(B) == 21
    # t=(theta-BASE)^(-1), theta^2=D, is a root of G.
    rt = (Q(BASE, D - BASE**2), Q(1, D - BASE**2))
    assert field_at(G, rt) == (0, 0)
    f = (1, 0)
    for c in BRANCH[1:]:
        f = circle(f, (-c, 1))
    half = circle(field_power(rt, 10), field_power(f, 2))
    for j in range(4):
        half = circle(half, field_power((1, j), 5))
    assert half != (0, 0) and circle(half, half) == field_at(B, rt)
    # The inverse-centred slope produces the normalized weight directly.
    m = sum(positions, Q(0)) / 20
    assert m not in positions
    variance = sum((root - m) ** 2 for root in positions) / 2
    weight = [Q(1)]
    for root in positions:
        weight = multiply(weight, [Q(1), m - root])
    assert len(weight) == 21 and weight[-1] and weight[:3] == [1, 0, -variance]
    assert variance > 0 and max(positions) - min(positions) < Q(1, 10000)
    # Clearing the denominators after t=m+1/w gives exact polynomial identities.
    from math import comb
    def reversed_shift(poly):
        degree = len(poly) - 1
        out = [Q(0)] * (degree + 1)
        for i, coefficient in enumerate(poly):
            for j in range(i + 1):
                out[degree-j] += coefficient * comb(i, j) * m ** (i-j)
        return out
    assert reversed_shift(B) == scale(weight, B[-1])
    Grec = reversed_shift(G)
    assert Grec[0] == G[-1] and len(Grec) == 3
    wroot, wrem = square_root_at_infinity(weight)
    assert expand_quadratic(as_quadratic(wroot)) == wroot
    assert expand_quadratic(as_quadratic(wrem)) == wrem
    assert add(scale(multiply(wroot, wroot), weight[-1]), wrem) == weight
    root, rem = square_root_at_infinity(B)
    qrow, remrow = as_quadratic(root), as_quadratic(rem)
    assert expand_quadratic(qrow) == root and expand_quadratic(remrow) == rem
    assert add(scale(multiply(root, root), B[-1]), rem) == B
    # True integer rows follow by clearing nonzero constant denominators.
    def cleared(coefficients):
        den = lcm(*(Q(c).denominator for c in coefficients))
        return [int(den * c) for c in coefficients]
    root_int = cleared([1, *qrow.values()])
    conic_int = cleared([1, *G, B[-1], *remrow.values()])
    max_bits = max(abs(c).bit_length() for c in root_int + conic_int)
    print(f'20 distinct labelled positions; quadratic-root square identity; degree 20; '
          f'7 coordinates, 6 quadratic rows, at most {max_bits} coefficient bits before centring. '
          'Reciprocal midpoint weight and shared leading coefficient verified.')


if __name__ == '__main__':
    check()
