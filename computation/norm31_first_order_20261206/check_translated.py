"""Independently check the translated charts on exact Q(sqrt(2)) points."""
from fractions import Fraction
from functools import lru_cache

import translated


class K:
    def __init__(self, a, b=0):
        self.a, self.b = Fraction(a), Fraction(b)

    @staticmethod
    def lift(x):
        return x if isinstance(x, K) else K(x)

    def __eq__(self, y):
        y = self.lift(y)
        return (self.a, self.b) == (y.a, y.b)

    def __neg__(self):
        return K(-self.a, -self.b)

    def __add__(self, y):
        y = self.lift(y)
        return K(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        y = self.lift(y)
        return K(self.a*y.a + 2*self.b*y.b, self.a*y.b + self.b*y.a)

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = self.lift(y)
        n = y.a*y.a - 2*y.b*y.b
        return self * K(y.a/n, -y.b/n)

    def __rtruediv__(self, y):
        return self.lift(y) / self

    def __pow__(self, n):
        assert n == 2
        return self * self


d = K(9, 5)
D = d*d
P = K(7, -5), K(24, -20)
T0 = K(0), K(0)
TPLUS = d, K(0)
TMINUS = -d, K(0)


def negative(point):
    return (point[0], -point[1]) if point is not None else None


def add(point, other):
    if point is None:
        return other
    if other is None:
        return point
    x, y = point
    w, z = other
    if x == w and y == -z:
        return None
    slope = (3*x*x-D)/(2*y) if x == w else (z-y)/(w-x)
    u = slope*slope-x-w
    v = slope*(x-u)-y
    assert v*v == u*(u*u-D)
    return u, v


@lru_cache(None)
def multiple(j):
    if j < 0:
        return negative(multiple(-j))
    if j == 0:
        return None
    if j % 2:
        return add(multiple(j-1), P)
    return add(multiple(j//2), multiple(j//2))


class FailedGuard(Exception):
    pass


class ExactChart:
    def __init__(self, values):
        self.values = values

    def field(self, a, b=0):
        return K(a, b)

    def field_var(self, name):
        return self.values[name]

    def eq(self, left, right=0):
        assert left == right

    def nonzero(self, value):
        if value == 0:
            raise FailedGuard


def reference_values(H):
    a, b = P
    x, y = H
    hp = add(H, negative(P))
    # The ordinary chord through H and -P independently gives v=mu+c.
    v = (y+b)/(x-a) + b/a
    return {"ref_u": v/x, "ref_w": v/hp[0], "ref_v": v}


def secant_values(i, U, V):
    F, G = 1/U[0], 1/V[0]
    s, t = U[1]*F, V[1]*G
    h = (s+t)*F/(G-F)
    return {f"pair{i}_{name}": value for name, value in
            zip(("s", "t", "F", "G", "h", "line"), (s, t, F, G, h, G*h))}


def compare(record, physical):
    x, y = physical
    assert (record["x"], record["y"]) == physical
    assert record["f"] == 1/x and record["s"] == y/x


def verify_points(H, pairs):
    values = reference_values(H)
    for i, (U, V) in enumerate(pairs, 1):
        values.update(secant_values(i, U, V))
    out = translated.points(ExactChart(values))
    compare(out["h"], H)
    compare(out["hp"], add(H, negative(P)))
    for i, (U, V) in enumerate(pairs):
        Q = add(U, negative(V))
        compare(out["u"][i], U)
        compare(out["v"][i], V)
        compare(out["q"][i], Q)
        q = out["q"][i]
        assert q["s_den"] != 0 and q["s_num"] == q["s"]*q["s_den"]


def check_exceptional_fibres():
    # A free ordinate of zero cannot satisfy r*S=S_H with S_H nonzero.
    for torsion in (TPLUS, TMINUS):
        sec = ExactChart(secant_values(1, torsion, P))
        U, _, _ = translated._pair(sec, 1, D)
        assert U["s"] == 0
    # For a zero-ordinate difference, the explicit guard fails except
    # where the Q2 scalar ratio itself supplies the nonvanishing test.
    for torsion in (T0, TPLUS, TMINUS):
        V = add(P, torsion)
        for i in (1, 2):
            chart = ExactChart(secant_values(i, P, V))
            try:
                _, _, Q = translated._pair(chart, i, D)
            except FailedGuard:
                assert torsion == T0 or i != 2
            else:
                assert i == 2 and Q["s_num"] == 0 and Q["s_den"] != 0
    for H in (TPLUS, TMINUS, add(P, TPLUS), add(P, TMINUS)):
        try:
            translated._reference(ExactChart(reference_values(H)))
        except FailedGuard:
            continue
        raise AssertionError("A two-torsion reference ordinate survived")
    assert add(add(P, T0), negative(P)) == T0
    assert negative(P)[0] == P[0]


def main():
    # Canonical cyclic preparation and an unrelated tuple with torsion translates.
    for h in (3, 4):
        verify_points(multiple(h), [(multiple(i*h), multiple(i*(h-1))) for i in range(1, 5)])
    pairs = [(add(multiple(j+2), TPLUS), add(multiple(-j-1), T0)) for j in range(1, 5)]
    verify_points(add(multiple(-3), TMINUS), pairs)
    check_exceptional_fibres()
    print("42 points checked over Q(sqrt(2)), including signed torsion translates; guard fibres verified.")


if __name__ == "__main__":
    main()
