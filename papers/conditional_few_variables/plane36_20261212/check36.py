#!/usr/bin/env python3
"""Independent sparse reconstruction and finite tests of the 36-coordinate plane quartic.

Python 3.12 standard library. The three expansion fixtures are illustrative.
The rational replays change two coefficients per witness and test the algebra only.
"""
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
from math import gcd, lcm, prod
from pathlib import Path
from random import Random

NAMES = ("X X2 x00 x01 x10 x11 W0 W1 s0 s1 t0 t1 h0 h1 ws0 ws1 a0c a1c z0 z1 "
         "x T u Rg Ug Pg Vg Gg Yg Pp Qp pp qp Kp Up Vp").split()
FIXTURES = (
    (29, 1, 7, 1, 2, 1, 2, 1, 3, -7, 5, 11),
    (197, 2, 11, 2, 3, 2, 3, 2, 5, -11, 7, 13),
    (421, 3, 13, 3, 4, 3, 5, 3, 7, -13, 11, 17),
)


class Sparse:
    """Monomials are sorted tuples of coordinate positions, with repetitions."""

    def __init__(self, value=0):
        self.terms = value if isinstance(value, dict) else ({(): Q(value)} if value else {})

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Sparse) else Sparse(x)

    def __add__(self, other):
        if isinstance(other, Quadratic):
            return NotImplemented
        a = dict(self.terms)
        for k, v in self.coerce(other).terms.items():
            r = a.get(k, 0) + v
            if r:
                a[k] = r
            else:
                del a[k]
        return Sparse(a)

    __radd__ = __add__

    def __neg__(self):
        return Sparse({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if isinstance(other, Quadratic):
            return NotImplemented
        a = {}
        for k, v in self.terms.items():
            for j, t in self.coerce(other).terms.items():
                m = tuple(sorted(k + j))
                a[m] = a.get(m, 0) + v*t
        return Sparse({k: v for k, v in a.items() if v})

    __rmul__ = __mul__

    def clear(self):
        scale = lcm(*(c.denominator for c in self.terms.values()))
        return Sparse({k: int(v*scale) for k, v in self.terms.items()}), scale

    def evaluate(self, values):
        return sum(c*prod(values[i] for i in k) for k, c in self.terms.items())

    def degree(self):
        return max(map(len, self.terms))

    def digest(self):
        rows = sorted((tuple(k.count(i) for i in range(len(NAMES))), int(c))
                      for k, c in self.terms.items())
        return hashlib.sha256(json.dumps(rows, separators=(',', ':')).encode('ascii')).hexdigest()


@dataclass(frozen=True)
class Quadratic:
    a: object
    b: object = Q(0)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Quadratic) else Quadratic(x)

    def __add__(self, other):
        o = self.coerce(other)
        return Quadratic(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        o = self.coerce(other)
        return Quadratic(self.a*o.a + 2*self.b*o.b, self.a*o.b + self.b*o.a)

    __rmul__ = __mul__

    def inv(self):
        n = self.a*self.a - 2*self.b*self.b
        return Quadratic(Q(self.a, n), Q(-self.b, n))

    def __truediv__(self, other):
        return self * self.coerce(other).inv()

    def __rtruediv__(self, other):
        return self.inv() * other

    def trace(self):
        return self.a * 2

    def parts(self):
        return self.a, self.b


r = Quadratic(0, 1)
d0 = 3-r
D = -4*d0*d0
xR, yR = 1+r, 2*r
a0, b0 = 24-16*r, -2+Q(7, 2)*r
R1 = a0, a0*b0
mu, nu, alpha, gamma, weight = Quadratic(1), -2-r, 1+2*r, 1+r, 1-r
assert a0 == xR-d0*d0/xR and b0 == yR*(1+d0*d0/(xR*xR))/a0


def fixture_equations(fixture, v):
    Lam, w, af, kl, c, lam, xi, kappa, shift, eps, zeta, chi = fixture
    (X, X2), (x, T, u, R, U, P, V, G, Y, Pp, Qp, pp, qp, Kp, Up, Vp) = v[:2], v[20:]
    x0, x1, W, s, t, h, ws, a_s, z_s = (Quadratic(*v[i:i+2]) for i in range(2, 20, 2))
    p_s = s+t+h
    eq = [X*X-X2]
    fields = (W*W-a0-x0-x1, a0*(W+b0)*(W+b0)-x0*x1,
              h*p_s-a_s, (s-t)*h-t*t-D*(h+p_s)*ws,
              ws*(s-t-D*ws)-z_s, X2*X2-a_s*z_s)
    for entry in fields:
        eq.extend(entry.parts())
    F = 57*w*Lam*((a_s-D*z_s)/(4*d0)).trace()
    L, l1, l2 = x-2*F-3, x-F-1, x+F-4
    Jc = 2*l2 + 3*l1 + 6*L
    eq += [l1*l2-L*T, T*(T+Jc)-x*u]
    B, a = kl*L, af*u
    S = c*B+lam*x
    C, K = (alpha*(s+h-W)).parts()
    J = (mu*h+nu*p_s).trace()
    Lr = (weight*W).trace()
    diff = nu*nu*x0-mu*mu*x1
    E = Q(1, 57*w*Lam)+xi*a+(gamma*diff).trace()
    eq += [R*(Lr+kappa)-J*J-a*(diff.trace()+shift), U*E-K*K-P-J*Lr,
           V-C*C-P*U-a*B-eps*R*R-zeta*R*T-chi*x*x,
           a*P-S*S, B*G+a*Y-R*R, P*G+B*Y-V*V]
    eq += [pp*pp-a*Pp, qp*qp-a*Qp,
           Up*Vp-(B-S)*(B-S)+2*R*V-G*Y,
           (B+Pp)*Up-(B+Qp)*Kp, (B-Pp)*Vp-(B-Qp)*Kp]
    return eq


def compile_fixture(fixture):
    coords = [Sparse({(i,): Q(1)}) for i in range(len(NAMES))]
    raw = fixture_equations(fixture, coords)
    assert len(raw) == 26 and all(row.degree() == 2 for row in raw)
    rows, scales = zip(*(row.clear() for row in raw))
    quartic = sum((p*p for p in rows), Sparse())
    assert len(NAMES) == 36 and quartic.degree() == 4
    assert {i for m in quartic.terms for i in m} == set(range(36))
    assert quartic.terms[(0, 0, 0, 0)] == gcd(*quartic.terms.values()) == 1
    rng = Random(12341)
    for _ in range(16):
        values = [Q(rng.randrange(-17, 18), rng.randrange(1, 18)) for _ in NAMES]
        residuals = fixture_equations(fixture, values)
        assert all(r == p.evaluate(values) for p, r in zip(raw, residuals, strict=True))
        assert quartic.evaluate(values) == sum((r*s)**2 for r, s in zip(residuals, scales, strict=True))
    return dict(fixture=fixture, digest=quartic.digest(), degree=quartic.degree(),
                variables=len(NAMES), rows=len(rows), terms=len(quartic.terms),
                largest=max(map(abs, quartic.terms.values())), content=1, evaluations=16)


def plus(P, Qp, constant=D):
    if P is None:
        return Qp
    if Qp is None:
        return P
    x, y = P
    z, t = Qp
    if x == z and y == -t:
        return None
    h = (3*x*x-constant)/(2*y) if x == z else (y-t)/(x-z)
    w = h*h-x-z
    q = h*(x-w)-y
    assert q*q == w*(w*w-constant)
    return w, q


def mul(n, P=R1, constant=D):
    V = None
    for _ in range(abs(n)):
        V = plus(V, P, constant)
    if n < 0 and V:
        V = (V[0], -V[1])
    return V


def lifted_carrier(n, free=Quadratic(1)):
    x0, y0 = mul(2)
    x1, y1 = R1
    W = (y0+y1)/(x0-x1)
    if not n:
        return x0, x1, W, free+1, -1/free-1, 1/free, Quadratic(0), Quadratic(1), Quadratic(0)
    xU, yU = mul(2*n)
    xV, yV = mul(n)
    s, t = n*yU/xU, n*yV/xV
    h = (s+t)*xV/(xU-xV)
    ws, a, z = n*n/(xU*h), n*n*xV, n*n/xV
    assert a-D*z == 4*n*n*mul(2*n, (xR, yR), d0*d0)[0]
    return x0, x1, W, s, t, h, ws, a, z


def rational_replays(fixture):
    """Make S=-a and V=R. The determinant norm then has zero second coordinate."""
    Lam, w, af, kl, c, _, xi, kappa, shift, eps, zeta, _ = fixture
    count = 0
    for n, free in [(0, 1+r), (0, 3-r), (0, 4+r), (0, -r),
                    (1, None), (-1, None), (2, None), (-2, None)]:
        fields = lifted_carrier(n, free)
        x0, x1, W, s, t, h, ws, a_s, z_s = fields
        x = Q(13)
        F = 57*w*Lam*((a_s-D*z_s)/(4*d0)).trace()
        L, l1, l2 = x-2*F-3, x-F-1, x+F-4
        T = l1*l2/L
        u = T*(T+2*l2+3*l1+6*L)/x
        B, a = kl*L, af*u
        S = -a
        lam = (S-c*B)/x
        P = S*S/a
        C, K = (alpha*(s+h-W)).parts()
        J = (mu*h+nu*(s+t+h)).trace()
        Lr = (weight*W).trace()
        diff = nu*nu*x0-mu*mu*x1
        E = Q(1, 57*w*Lam)+xi*a+(gamma*diff).trace()
        R = (J*J+a*(diff.trace()+shift))/(Lr+kappa)
        U = (K*K+P+J*Lr)/E
        V = R
        chi = (V-C*C-P*U-a*B-eps*R*R-zeta*R*T)/(x*x)
        G = Y = R*R/(B+a)
        assert Y+S*G/a == 0
        Kp = B-S-R*V/(B-S)
        assert Kp*Kp == (B-S)**2-2*R*V+G*Y
        pars = (Lam, w, af, kl, c, lam, xi, kappa, shift, eps, zeta, chi)
        values = [n, n*n, *(v for z in fields for v in z.parts()),
                  x, T, u, R, U, P, V, G, Y, 0, 0, 0, 0, Kp, Kp, Kp]
        assert len(values) == 36 and Kp and all(v == 0 for v in fixture_equations(pars, values))
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare", type=Path, help="another reconstruction in JSON or JSONL")
    args = parser.parse_args()
    output = [dict(compile_fixture(f), adjusted_lifts=rational_replays(f)) for f in FIXTURES]
    if args.compare:
        data = args.compare.read_text()
        try:
            records = json.loads(data)
        except json.JSONDecodeError:
            records = [json.loads(line) for line in data.splitlines()]
        if isinstance(records, dict):
            records = records.get('fixtures', records.get('receipts', [records]))
        for found, other in zip(output, records, strict=True):
            for key in ('digest', 'terms'):
                assert found[key] == other[key], (key, found[key], other[key])
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
