"""Exact polynomial and quadratic-field checks for the Kummer obstruction."""

from fractions import Fraction as Q


def add(a, b):
    out = dict(a)
    for mon, c in b.items():
        out[mon] = out.get(mon, Q(0)) + c
    return {mon: c for mon, c in out.items() if c}


def neg(a):
    return {mon: -c for mon, c in a.items()}


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    out = {}
    for (i, j), c in a.items():
        for (k, l), e in b.items():
            mon = i + k, j + l
            out[mon] = out.get(mon, Q(0)) + c * e
    return {mon: c for mon, c in out.items() if c}


def power(a, n):
    out = {(0, 0): Q(1)}
    for _ in range(n):
        out = mul(out, a)
    return out


def scale(c, a):
    return {mon: Q(c) * e for mon, e in a.items() if c * e}


class K:
    """The field Q[rho]/(rho^2-2), with no floating-point arithmetic."""

    def __init__(self, a=0, b=0):
        self.a, self.b = Q(a), Q(b)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, other):
        other = self.coerce(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.coerce(other)

    def __rsub__(self, other):
        return self.coerce(other) + -self

    def __mul__(self, other):
        other = self.coerce(other)
        return K(self.a * other.a + 2 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def norm(self):
        return self.a * self.a - 2 * self.b * self.b

    def inverse(self):
        norm = self.norm()
        assert norm != 0
        return K(self.a / norm, -self.b / norm)

    def __truediv__(self, other):
        return self * self.coerce(other).inverse()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = K(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, other):
        other = self.coerce(other)
        return (self.a, self.b) == (other.a, other.b)

    def __bool__(self):
        return self.a != 0 or self.b != 0


def evaluate(poly, x, d):
    return sum((c * x**i * d**j for (i, j), c in poly.items()), K(0))


def main():
    one = {(0, 0): Q(1)}
    x, d = {(1, 0): Q(1)}, {(0, 1): Q(1)}
    x2, x3, x4 = power(x, 2), power(x, 3), power(x, 4)
    d2, d3, d4 = power(d, 2), power(d, 3), power(d, 4)
    psi = sub(sub(scale(3, x4), scale(6, mul(d2, x2))), d4)
    t0 = sub(add(x4, scale(6, mul(d2, x2))), scale(3, d4))
    common = add(sub(x4, scale(6, mul(d2, x2))), d4)
    odd = scale(4, add(mul(d, x3), mul(d3, x)))
    tp, tm = sub(common, odd), add(common, odd)
    for e, te in [({}, t0), (d, tp), (neg(d), tm)]:
        lhs = sub(mul(x, power(t0, 2)), mul(e, power(psi, 2)))
        rhs = mul(sub(x, e), power(te, 2))
        assert lhs == rhs

    # Use x=n in the following univariate polynomial certificate.
    n4, n8 = power(x, 4), power(x, 8)
    bracket = sub(power(sub(n4, scale(11, one)), 2), scale(72, one))
    norm_bracket = add(sub(n8, scale(22, n4)), scale(49, one))
    assert bracket == norm_bracket
    assert sub(bracket, power(sub(n4, scale(12, one)), 2)) == sub(
        scale(2, n4), scale(95, one))
    assert sub(power(sub(n4, scale(11, one)), 2), bracket) == scale(72, one)
    # Norm(n^4-(3-rho)^2)=(n^4-11)^2-2*6^2.
    assert 2 * 6**2 == 72 and 2 * 3**4 - 95 > 0

    rho, dk, xk = K(0, 1), K(3, -1), K(9)
    ps, z0, zp, zm = [evaluate(t, xk, dk) for t in (psi, t0, tp, tm)]
    assert ps == K(14144, 3048)
    assert z0 == K(11328, -2520)
    assert zp == K(-8960, 6744)
    assert zm == K(11776, -1176)
    assert z0 - ps == K(-2816, -5568)
    assert z0 + ps == K(25472, 528)
    y = xk * (z0 / ps)**2
    roots = [K(0), dk, -dk]
    rr = [(xk - e) * t / ps for e, t in zip(roots, (z0, zp, zm))]
    guards = [ps, xk, y, xk-y, xk-(1+rho), y-(1+rho), K(3), 3*z0/ps]
    for e, r in zip(roots, rr):
        assert r**2 == (xk-e)*(y-e)
        guards.extend([xk-e, y-e, r])
    assert all(guards)
    assert xk == K(3)**2 and y == (3*z0/ps)**2

    def f(t):
        return t**3 - dk**2*t

    assert f(xk) == K(630, 54)
    assert f(xk).norm() == 391068 == 81 * 4828
    assert 69**2 < 4828 < 70**2
    # Both real embeddings are positive: 630 > 54*sqrt(2).
    assert 630 > 0 and 630**2 > 2 * 54**2
    prod = rr[0]*rr[1]*rr[2]
    assert f(y) / f(xk) == (prod/f(xk))**2
    assert f(1+rho) == 8 == (2*rho)**2
    assert (1+rho).norm() == -1
    print("PASS: three polynomial identities; norm and gap identities; exact K fixture")
    print(f"PASS: {len(guards)} nonzero guards; two square abscissas; fixed-reference identity")


if __name__ == "__main__":
    main()
