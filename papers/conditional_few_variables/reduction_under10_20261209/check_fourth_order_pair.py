#!/usr/bin/env python3
"""Exact local checks for the two-abscissa p^4 paired comparison.

The finite checks do not certify the inherited global existence inputs,
coefficient choices, a lower variable count, or a smaller degree.
"""

from fractions import Fraction as Q
from itertools import product
from math import inf


def vp(value, p):
    value = Q(value)
    if not value:
        return inf
    a, b = abs(value.numerator), value.denominator
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    while b % p == 0:
        b //= p
        out -= 1
    return out


def mixed_profiles():
    checked = 0
    for mu, e, a, b, unit_slope in product(
            (1, 3, 5, 9), range(-6, 7), range(1, 9),
            range(1, 9), range(0, 5)):
        # For unit X permit every nonnegative even valuation of g below mu/2.
        guard_values = (-2 * abs(e),) if e else range(0, (mu + 3) // 2, 2)
        for vg in guard_values:
            if 2 * vg >= mu:
                continue
            cases = (
                # (v(xH), v(SH), v(xU), v(SU), predicted v(E))
                (-2*a, -a, 0, unit_slope, -a),
                (0, unit_slope, -2*b, -b, e-b),
                (-2*a, -a, 2*b, -b, -a),
                (2*a, -a, -2*b, -b, e-b),
            )
            for xh, sh, xu, su, expected in cases:
                vj = vg - xh - xu
                if 2 * vj <= mu:
                    continue
                assert e + su != sh
                ve = min(e + su, sh)
                assert ve == expected
                vc = 2 * ve + xh + xu
                assert vc < 0
                checked += 1
    print(f"PASS: {checked} admissible mixed formal/nonformal profiles")


def formal_profiles():
    checked = 0
    for mu, a, b in product((1, 3, 5, 9, 15), range(1, 13), range(1, 13)):
        # The smallest integral v(E) permitted by v(C)>mu/2.
        ve = a + b + mu // 4 + 1
        assert 4 * (ve - a - b) > mu
        assert ve + b >= 4
        # Canonical equal-depth input: v(E)>=3d and v(c)=-1.
        d = a
        assert -1 + 6*d - 4*d >= 1
        checked += 1
    for p in (7, 11, 13, 17, 19, 23, 29, 31):
        for n in range(5, 501):
            for d in (1, 2, 3, 9):
                assert (n - 1)*d - vp(n, p) >= 4*d
    print(f"PASS: {checked} fourth-order profiles and logarithm coefficient fixtures")


# Exact rational group arithmetic on y^2=x^3-2x. None denotes the identity.
def ec_add(P, T):
    if P is None:
        return T
    if T is None:
        return P
    x, y = P
    u, v = T
    if x == u and y == -v:
        return None
    slope = (3*x*x - 2)/(2*y) if P == T else (v-y)/(u-x)
    z = slope*slope - x - u
    return z, -y + slope*(x-z)


def ec_mul(P, n):
    if n < 0:
        return ec_mul((P[0], -P[1]), -n)
    out = None
    while n:
        if n & 1:
            out = ec_add(out, P)
        P = ec_add(P, P)
        n >>= 1
    return out


def residue_point(P, p):
    if P is None:
        return None
    return tuple(int(q.numerator) * pow(int(q.denominator), -1, p) % p for q in P)


def mod_add(P, T, p):
    if P is None:
        return T
    if T is None:
        return P
    x, y = P
    u, v = T
    if x == u and (y + v) % p == 0:
        return None
    if P == T:
        slope = (3*x*x-2)*pow(2*y, -1, p) % p
    else:
        slope = (v-y)*pow(u-x, -1, p) % p
    z = (slope*slope-x-u) % p
    return z, (-y+slope*(x-z)) % p


def actual_curve_fixtures():
    P = (Q(9, 4), Q(-21, 8))
    assert P[1]**2 == P[0]**3 - 2*P[0]
    checked = 0
    for p in (7, 11, 13):
        modP, modH, order = residue_point(P, p), None, 0
        while True:
            order += 1
            modH = mod_add(modH, modP, p)
            if modH is None:
                break
            assert order <= 4*p
        H = ec_mul(P, order)
        assert H is not None and H[1]**2 == H[0]**3 - 2*H[0]
        a = -vp(H[0], p)//2
        assert a >= 1 and vp(H[0], p) == -2*a
        sh = H[1]/H[0]
        assert vp(sh, p) == -a
        for m in (1, 2, 3):
            U = ec_mul(H, m)
            assert U is not None and U[1]**2 == U[0]**3 - 2*U[0]
            b = -vp(U[0], p)//2
            assert b == a
            su = U[1]/U[0]
            # Canonical m, and two perturbations exactly divisible by p^(4a).
            for X in (Q(m), Q(m + p**(4*a)), Q(m) + Q(p**(4*a), p+1)):
                E = X*su - sh
                C = E*E*H[0]*U[0]
                g = ((1+X*X)/X)**2
                J = g/(H[0]*U[0])
                assert 2*vp(g, p) < 1
                assert 2*vp(J, p) > 1
                assert 2*vp(C, p) > 1
                assert vp(X - sh/su, p) >= 4
                assert vp(order*X - order*m, p) >= 4
                assert vp(C, p) % 2 == 0 or C == 0
                checked += 1
    print(f"PASS: {checked} exact rational elliptic comparison fixtures at p=7,11,13")


if __name__ == '__main__':
    mixed_profiles()
    formal_profiles()
    actual_curve_fixtures()
