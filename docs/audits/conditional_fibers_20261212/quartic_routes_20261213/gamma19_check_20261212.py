"""Exact finite replays of the unscaled alternate signed carrier."""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt
import json


@dataclass(frozen=True)
class Quadratic:
    x: Fraction
    y: Fraction

    def __init__(self, x=0, y=0):
        object.__setattr__(self, "x", Fraction(x))
        object.__setattr__(self, "y", Fraction(y))

    def __add__(self, other):
        other = lift(other)
        return Quadratic(self.x + other.x, self.y + other.y)

    def __neg__(self):
        return Quadratic(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = lift(other)
        return Quadratic(self.x * other.x + 2 * self.y * other.y,
                         self.x * other.y + self.y * other.x)

    def __truediv__(self, other):
        other = lift(other)
        n = other.norm()
        return self * Quadratic(other.x/n, -other.y/n)

    def __rtruediv__(self, other):
        return lift(other) / self

    def __pow__(self, n):
        assert n >= 0
        return lift(1) if not n else self * (self ** (n - 1))

    def norm(self):
        return self.x*self.x - 2*self.y*self.y

    __radd__ = __add__
    __rmul__ = __mul__


def lift(x):
    return x if isinstance(x, Quadratic) else Quadratic(x)


zero = Quadratic()
rho = Quadratic(0, 1)
d = 7 - 4*rho
gamma = 3*d*d
theta = lift(-1)
b = 12 - 7*rho
R = (theta, theta*b)
T = (zero, zero)


def add(P, Q):
    if P is None or Q is None:
        return Q if P is None else P
    x, y = P
    z, t = Q
    if x == z and y == -t:
        return None
    h = (y-t)/(x-z) if x != z else (3*x*x-gamma)/(2*y)
    X = h*h-x-z
    return X, h*(x-X)-y


@lru_cache(None)
def point(i, torsion=0):
    if torsion:
        return add(point(i), T)
    if i == 0:
        return None
    if i < 0:
        x, y = point(-i)
        return x, -y
    return add(point(i-1), R)


def phi(P):
    x, y = P
    return x-gamma/x, y*(1+gamma/(x*x))


@lru_cache(None)
def roots(i, torsion):
    if i == 0:
        f, g, Z = (lift((-1)**torsion), lift(-(-1)**torsion), zero)
    else:
        x, y = phi(point(i))
        S, q = y/x, x-4*gamma/x
        Z = 1/(S*S-4*theta)
        f = (-1)**torsion * (q-2*b*S)*Z
        g = -(-1)**torsion * (q+2*b*S)*Z
    assert f*g+1+4*(theta+gamma/theta)*Z == zero
    assert (f+g)**2 == 16*b*b*Z*(1+4*theta*Z)
    assert theta*f*f == point(2*i+1)[0]
    assert theta*g*g == point(2*i-1)[0]
    return f, g, Z


def check_rows(W, r, e, w, s, t, L):
    D = w+r/2
    assert r*e == 2*gamma*W*W
    assert 4*w*w == r*r+e*e/gamma
    assert theta*s*s == L*(L+r)
    assert theta*t*t == L*(L+2*D)+r*D


def rational_check():
    count = tangents = 0
    for i, j, c, k in product(range(-4, 5), range(-4, 5), range(2), range(2)):
        if i == j:
            continue
        m = i-j
        C = point(m, c)
        U, V = point(2*i+1), point(2*j+1)
        if U[0] == V[0]:
            assert U[1] == -V[1]
            slope = (3*U[0]*U[0]-gamma)/(2*U[1])
            tangents += 1
        else:
            slope = (U[1]+V[1])/(U[0]-V[0])
        x, y = C
        S = y/x
        X, Y = phi(C)
        u0, v0 = roots(i, k)[0], roots(j, k)[0]
        for W in (Fraction(-7, 5), m, 2):
            r, e, w = W*S, 2*gamma*W/S, W*Y/(2*X)
            D = w+r/2
            assert r*D == W*W*x
            assert W*W*Y == 2*w*W*X
            u, v = W*u0, W*v0
            s, t = (u+v)/2, (u-v)/2
            L = (W*slope-D-r/2)/2
            check_rows(W, r, e, w, s, t, L)
            count += 1
    zero_checks = 0
    for r, sign in product((zero, lift(1), rho, 3-9*rho), (-1, 1)):
        w = sign*r/2
        check_rows(0, r, zero, w, zero, zero, -w-r/2)
        zero_checks += 1
    return dict(nonzero_rows=count, tangencies=3*tangents, zero_rows=zero_checks)


def ordq(x, q):
    assert x
    def valuation(n):
        k = 0
        while n % q == 0:
            k += 1
            n //= q
        return k
    return valuation(x.numerator)-valuation(x.denominator)


def inert_check():
    primes = [q for q in range(11, 350, 8)
              if all(q % i for i in range(2, isqrt(q)+1))
              and pow(17, (q-1)//2, q) == q-1]
    result = []
    for q in primes:
        pos = neg = 0
        for n, c in product(range(1, 32), range(2)):
            x = point(n, c)[0]
            v = ordq(x.norm(), q)//2
            assert v % 2 == 0
            for y in [x/d, rho*x/d]:
                assert ordq(2*y.x, q) == v
            pos += v > 0
            neg += v < 0
        result.append(dict(prime=q, tests=124, poles=neg, zeros=pos))
    return result


if __name__ == "__main__":
    print(json.dumps(dict(rational=rational_check(), inert=inert_check()), indent=2))
