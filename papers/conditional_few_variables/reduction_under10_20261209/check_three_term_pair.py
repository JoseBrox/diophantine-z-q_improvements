#!/usr/bin/env python3
"""Exact checks for the three-term paired detector and degree 30,465.

No numerical coefficient anchor, expanded determinant, or new defining
variable count is certified. The arithmetic existence inputs are inherited.
"""

from fractions import Fraction as F
from itertools import product
from math import inf


def k(a=0, b=0):
    return F(a), F(b)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(a, s):
    return a[0] * s, a[1] * s


def mul(a, b):
    return a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def power(a, n):
    out = k(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def norm(a):
    return a[0] ** 2 - 2 * a[1] ** 2


def conj(a):
    return a[0], -a[1]


def div(a, b):
    assert norm(b)
    return scale(mul(a, conj(b)), 1 / norm(b))


def field_clearing():
    for r in range(1, 13):
        X, P, Q = F(r, 3), F(r + 2), F(r * r + 3)
        b, c = 1 + X * X, P / Q
        fH, fU = k(r + 2, F(1, r + 1)), k(r + 3, F(1, r + 2))
        E1 = k() if r == 1 else k(F(r - 2, 5), F(1, 7))
        A2, B2 = k(r - 2, F(1, 7)), k(r + 1, 1)
        A3 = k() if r == 2 else k(r - 3, F(2, 9))
        B3 = k(r + 2, 1)
        J1 = scale(mul(fH, fU), b * b / (X * X))
        J2, E2 = div(A2, B2), div(A3, B3)
        F1 = add(add(k(1), scale(J1, c)), scale(power(E1, 4), c * c))
        W = mul(mul(F1, add(k(1), scale(J2, c))),
                add(k(1), scale(power(E2, 2), c)))
        N1 = add(add(k(X * X * Q * Q), scale(mul(fH, fU), P * Q * b * b)),
                 scale(power(E1, 4), P * P * X * X))
        L1 = k(X * X * Q * Q)
        N = mul(mul(N1, add(scale(B2, Q), scale(A2, P))),
                add(scale(power(B3, 2), Q), scale(power(A3, 2), P)))
        L = mul(mul(L1, scale(B2, Q)), scale(power(B3, 2), Q))
        assert div(N1, L1) == F1
        assert div(N, L) == W
        J = (norm(N) + norm(L)) * (P * b**6 + Q)
        T = 2 * mul(N, conj(L))[0]
        K = Q * J + P * P * b**6 * T
        G = 1 + 1 / (c * b**6)
        assert J and norm(W) + 1
        t = 1 + c * 2 * W[0] / (G * (norm(W) + 1))
        assert t == K / (Q * J)
        v, w, d = F(r - 2, 5), F(3 - r, 7), 7 * P / Q
        radicand = ((K * K - 7 * P * Q * J * J)
                    * (Q * Q - 49 * P * P * v**4)
                    * (Q * Q - 49 * P * P * w**4))
        physical = (t * t - d) * (1 - d * d * v**4) * (1 - d * d * w**4)
        assert radicand == (Q**3 * J) ** 2 * physical
    print("PASS: 12 exact Q(sqrt(2)) clearings and terminal square multipliers")


def vp(x, p):
    if not x:
        return inf
    x = F(x)
    out = 0
    num, den = abs(x.numerator), x.denominator
    while num % p == 0:
        num //= p
        out += 1
    while den % p == 0:
        den //= p
        out -= 1
    return out


def local_checks():
    checked = 0
    for p, mu, j, e, unit in product(
        (3, 5, 7), (-7, -3, -1, 1, 3, 7), range(-8, 9, 2),
        [None] + list(range(-4, 5)), (1, 2)
    ):
        c, J = unit * F(p) ** (-mu), (p + 1) * F(p) ** j
        E = F(0) if e is None else (p + 2) * F(p) ** e
        detector = 1 + c * J + c * c * E**4
        expected = min(0, -mu + j, inf if e is None else -2 * mu + 4 * e)
        actual = vp(detector, p)
        assert actual == expected and actual <= 0
        if actual == 0:
            assert vp(detector - 1, p) > 0
        if mu > 0 and 2 * actual > -mu:
            assert 2 * j > mu
            assert e is None or 8 * e > 3 * mu
        checked += 1
    print(f"PASS: {checked} exact valuation fixtures, both signs and zero errors")


def chord(s, t):
    return (2*s + 2*t, 2*max(s, t)), (s+t+max(s, t), 2*max(s, t))


def root_weight(corner):
    a, h, u = corner[:2], corner[2:4], corner[4:]
    P, Q = 12, 14
    num, den = [], []
    for i, j in ((0, 1), (1, 0)):
        j1 = (4 + 2*h[i] + 2*u[i], 2)
        e1_squared = 2 * max(1 + u[i], h[i])
        # Directly from X^2 Q^2 + P Q b^2 fH fU + P^2 X^2 E1^4.
        first_n = max(2 + 2*Q, P + Q + j1[0], 2*P + 2 + 2*e1_squared)
        first_d = 2 + 2*Q
        fhr, shr = chord(h[j], 0)
        fua, sua = chord(u[j], a[j])
        j2 = (4 + fhr[0] + fua[0], 2 + fhr[1] + fua[1])
        e2_squared = (2*max(1+sua[0]+shr[1], shr[0]+sua[1]),
                      2*(sua[1]+shr[1]))
        num.append(first_n + sum(max(Q+d, P+n) for n, d in (j2, e2_squared)))
        den.append(first_d + sum(Q+d for _, d in (j2, e2_squared)))
    norm_weight = max(sum(num), sum(den))
    trace_weight = max(num[0] + den[1], num[1] + den[0])
    J = norm_weight + max(P+12, Q)
    K = max(Q+J, 2*P+12+trace_weight)
    return F(max(2*K, P+Q+2*J), 2) + max(2*Q, 2*P+4)


def degree_checks():
    n1, l1 = max(2+28, 12+14+8, 24+2+8), 2+28
    N, L = n1 + 24 + 28, l1 + 22 + 26
    nw, tw = max(2*N, 2*L), N+L
    J, K = nw + 24, max(14+nw+24, 24+12+tw)
    rad = max(2*K, 12+14+2*J) + 2*28
    assert (n1, l1, N, L, J, K, rad) == (34, 30, 86, 78, 196, 210, 476)
    corners = list(product((0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)))
    assert len(corners) == 64
    residual = max(root_weight(c) - 2*sum(c) for c in corners)
    max_root = max(root_weight(c) for c in corners)
    assert max_root == 238 and residual == 222
    separator_degree = residual + 16
    assert separator_degree == 238
    final_degree = 1 + 128 * max(separator_degree, 39)
    assert final_degree == 30465
    print("PASS: full polynomial-clearing degree ledger; root weight 238")
    print("PASS: all 64 slope-depth corners; separator residual 222")
    print("PASS: eleven-variable degree ceiling 30,465; no width reduction claimed")


if __name__ == "__main__":
    field_clearing()
    local_checks()
    degree_checks()
