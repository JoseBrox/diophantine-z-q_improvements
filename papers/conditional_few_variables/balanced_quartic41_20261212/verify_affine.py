#!/usr/bin/env python3
"""Independent 41-variable compiler and local tests for affine.md.

The three main fixtures are illustrative. Separate soluble fixtures change
q to 15 and adjust B. Their scale is square by design. No numerical member
is certified as defining the integers.
"""
from fractions import Fraction as Fr
from functools import reduce
from itertools import product
import json
from math import gcd, lcm
from random import Random

from sympy import QQ, ZZ, Rational, symbols
from sympy.polys.rings import ring

FIXTURES = ((29, 1, 2901, 2), (197, 3, 19702, 3), (421, 5, 42101, 4))
NAMES = ("X X2 S0 S1 T0 T1 A0 A1 s0 s1 t0 t1 h0 h1 w0 w1 a0 a1 z0 z1 "
         "DF Ac Tc Qc u Mr Rstar P0 P1 V0 V1 Y G Tp Pp Qp pp qp Kp Up Vp")
COORDS = symbols(NAMES)
X, X2 = COORDS[:2]
DF, Ac, Tc, Qc, u, Mr, Rstar, P0, P1, V0, V1, Y, G, Tp = COORDS[20:34]
Pp, Qp, pp, qp, Kp, Up, Vp = COORDS[34:]


class Pair:
    """A pair over the polynomial ring, or over the rationals."""
    def __init__(self, x, y=0):
        self.x, self.y = x, y

    def parts(self):
        return self.x, self.y

    def __add__(self, other):
        other = pair(other)
        return Pair(self.x + other.x, self.y + other.y)

    __radd__ = __add__

    def __neg__(self):
        return Pair(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        a, b = self.parts()
        c, d = pair(other).parts()
        return Pair(a*c + 2*b*d, a*d + b*c)

    __rmul__ = __mul__

    def norm(self):
        return self.x**2 - 2*self.y**2

    def trace(self):
        return 2*self.x

    def inv(self):
        n = self.norm()
        return Pair(Rational(self.x, n), Rational(-self.y, n))

    def __truediv__(self, other):
        return self * pair(other).inv()

    def __rtruediv__(self, other):
        return self.inv() * other

    def __eq__(self, other):
        return self.parts() == pair(other).parts()


def pair(x):
    return x if isinstance(x, Pair) else Pair(x)


a0, b, D = Pair(1, 1), Pair(4, -2), Pair(11, -6)
delta = a0 - b*b
R = (a0, a0*b)


def parameters(fix):
    q, c, B, f = fix
    weight = Pair(2*q*q, q*q) / 10**6
    alpha = Rational(2*f, 1+f*f)
    beta = Rational(1-f*f, 1+f*f)
    assert alpha**2 + beta**2 == 1
    return q, c, B, f, weight, alpha, beta


def rows(q, c, B, f, weight, alpha, beta):
    S, T, A, s, t, h, w, a, z = (Pair(*COORDS[j:j+2]) for j in range(2, 20, 2))
    Br, Er, ps = A + S + T, -A - T - b, h + s + t
    raw = [X2-X**2]
    for v in (A*Br-a0, Er*(S+A+b)-delta, a-h*ps, D*(h+ps)*w-(s-t)*h+t*t,
              z-w*(s-t-D*w), a*z-X2**2):
        raw.extend(v.parts())
    F = B + Rational(1, q) + c*X2 + (weight*(a-D*z)).trace()
    N = alpha*(DF-2) + 2*beta*F
    L1, L2, L3 = (Tc-i*N-i*i*DF for i in (2, 3, 4))
    raw.extend((DF-1-F**2,
                DF*Tc-Ac*(Ac-N), DF*Qc-L1*L2, DF*u-5*q*Qc*L3))
    C0, C1 = (s+h-A-Br-b).parts()
    J = (ps-Br).trace()
    raw.extend((u*Mr-Er.norm(), Rstar-Mr-A.norm()-2*Br.norm(),
                u*P0-C0**2, u*P1-C1**2, V0-P0-Rstar**2, V1-P1-J**2,
                Y-V1**2, G-V0**2-u*Y-2*u**2, (Tp-u)*G-1))
    raw.extend((pp**2-7*u*Pp, qp**2-7*u*Qp, Up*Vp-Tp**2+7*u*DF,
                (DF+Pp)*Up-(DF+Qp)*Kp, (DF-Pp)*Vp-(DF-Qp)*Kp))
    return raw


def compiler(params):
    source, target = ring(COORDS, QQ)[0], ring(COORDS, ZZ)[0]
    polys = []
    for row in rows(*params):
        expr = source.from_expr(row)
        den = lcm(*(c.denominator for c in expr.values()))
        polys.append(target.from_dict({k: int(c*den) for k, c in expr.items()}))
    assert len(polys) == 31 and all(max(map(sum, row)) == 2 for row in polys)
    sq = sum((p*p for p in polys), target.zero)
    independent = {}
    for p in polys:
        terms = list(p.items())
        for i, (e1, a) in enumerate(terms):
            for j, (e2, b) in enumerate(terms[:i+1]):
                k = tuple(x+y for x, y in zip(e1, e2))
                independent[k] = independent.get(k, 0) + (1 if i == j else 2)*a*b
    assert dict(sq) == {e:k for e,k in independent.items() if k}
    assert max(map(sum, sq)) == 4 and len(COORDS) == 41
    assert len({i for e in sq for i, x in enumerate(e) if x}) == 41
    assert sq[(4,)+(0,)*40] == reduce(gcd, sq.values(), 0) == 1
    return polys, sq


def modular(poly, vals, modulus):
    total = 0
    for exps, coeff in poly.items():
        term = int(coeff)
        for x, e in zip(vals, exps):
            if e:
                term *= pow(x, e, modulus)
        total += term
    return total % modulus


def plus(U, V):
    if U is None:
        return V
    if V is None:
        return U
    x, y = U
    z, w = V
    if x == z and y == -w:
        return None
    d = (3*x*x-D)/(2*y) if U == V else (y-w)/(x-z)
    out = d*d-x-z
    return out, d*(x-out)-y


def multiple(n):
    P = None
    for _ in range(abs(n)):
        P = plus(P, R)
    if n < 0:
        P = (P[0], -P[1])
    return P


def slope(P):
    x, y = P
    assert y*y == x*(x*x-D)
    return y/x


def reference():
    H, HminusR = multiple(2), R
    S, T = slope(H), slope(HminusR)
    A = (S+T)*HminusR[0]/(H[0]-HminusR[0])
    Br, Er = A+S+T, -A-T-b
    assert A*Br == a0 and Er*(S+A+b) == delta
    return S, T, A, Br, Er


def point(n, ps):
    if n == 0:
        h = 1/ps
        return ps+1, -h-1, h, Pair(0), Pair(1), Pair(0)
    U, V = multiple(2*n), multiple(n)
    s, t = n*slope(U), n*slope(V)
    f, g = n*n/U[0], n*n/V[0]
    h = (s+t)*f/(g-f)
    a, z = n*n*V[0], n*n/V[0]
    assert a-D*z == n*n*slope(V)*slope(V)
    return s, t, h, f/h, a, z


def soluble(params):
    _, c, _, f, weight, alpha, beta = params
    q, x, df = 15, 5, 1+f*f
    assert alpha*(df-2)+2*beta*f == 0
    tc = df*x*x
    qc = df*(x*x-4)*(x*x-9)
    value = 5*q*qc*(x*x-16)
    scale = 7*value*df
    assert scale == (1260*df)**2
    S, T, A, Br, Er = reference()
    count = 0
    for n, ps0 in [(0, Pair(1)), (0, Pair(-3)), (0, Pair(4)/7), (0, a0),
                   (-2, None), (-1, None), (1, None), (2, None)]:
        s, t, h, w, a, z = point(n, ps0)
        ps = s+t+h
        f2 = a-D*z
        B = f-Rational(1, q)-c*n*n-(weight*f2).trace()
        r = rows(q, c, B, f, weight, alpha, beta)
        C0, C1 = (s+h-A-Br-b).parts()
        J = (ps-Br).trace()
        mr = Er.norm()/Rational(value)
        rr = mr+A.norm()+2*Br.norm()
        p0, p1 = C0**2/Rational(value), C1**2/Rational(value)
        v0, v1 = p0+rr**2, p1+J**2
        g = v0**2+value*v1**2+2*value**2
        tp = value+1/g
        fields = S, T, A, s, t, h, w, a, z
        vals = [n, n*n, *(v for expr in fields for v in expr.parts()),
                df, df*x, tc, qc, value, mr, rr, p0, p1, v0, v1, v1**2, g, tp,
                df, df, 1260*df, 1260*df, 1, 1, tp**2-scale]
        subst = dict(zip(COORDS, map(Rational, vals), strict=True))
        assert all(row.xreplace(subst) == 0 for row in r)
        count += 1
    return count


def local():
    loss = inert = gate = 0
    for j, v in product(range(1, 101), range(-50, 100)):
        depth = max(0, 2*j-v)
        assert 2*j-depth <= 1+max(v-1, 0)
        if depth == 0:
            assert max(v-1, 0) >= 1
        loss += 1
    for q, c, B, f in FIXTURES:
        assert q % 8 == 5 and q % 7 == 1
        assert pow(-2, (q-1)//2, q) == q-1
        assert pow(-1, (q-1)//2, q) == 1
        for x in range(1, q):
            if pow(x, (q-1)//2, q) == q-1:
                assert (1+x) % q
        for j, v in product(range(1, 51), range(-30, 30)):
            assert 2*v+2-2*j != -1
            inert += 1
    for mu in (1, -1, -3, -5, -9, -15):
        for r, j, a, d in product(range(-4, 5), repeat=4):
            terms = (4*r, 4*j+mu, 4*a-2*mu, 4*d-mu)
            assert len({x % 4 for x in terms}) == 4
            if mu == 1:
                assert (min(terms) >= 0) == (min(r, j) >= 0 and min(a, d) > 0)
            elif 2*mu in terms:
                assert a == mu
            if mu < 0:
                assert (mu+(mu-1))-2*mu == -1
            gate += 1
    depth = 0
    for n in range(0, 51):
        for d in range(1, 21):
            for other in range(-n, n+1):
                for which, sign in product(("U","V"), (-1, 1)):
                    sigma = sign*other
                    a, b = sign*(n+d), other
                    if which == "V":
                        a, b = b, a
                    vh = n-sigma+a-b
                    vp = n-sigma-a+b
                    assert vh+vp == 2*(n-sigma) >= 0
                    if (which == "U") == (sign == 1):
                        assert vh >= d and vp == -d
                    else:
                        assert vp >= d and vh == -d
                    assert n-abs(other) >= 0 and n+d+1 >= 2
                    depth += 1
    return dict(loss=loss, inert=inert, gate=gate, signed_depths=depth)


def margins():
    eps = Fr(1, 10**6)
    assert 1-4*eps > Fr(1, 2)
    assert 8*eps < Fr(1, 1000)
    assert 4*(1-Fr(1, 400))-3 == Fr(99, 100)
    z = Fr(1, 1000)
    assert (1+z)/(1-z) < Fr(101, 100) and 2/(1-z) < 3
    assert Fr(99, 100)-z-(Fr(1, 2)+z)*Fr(101, 100) > Fr(47, 100)
    assert 8+16*Fr(101, 100) < 25
    assert Fr(47, 100) > Fr(5, 100) + Fr(1, 200)


if __name__ == "__main__":
    margins()
    print(json.dumps(local()))
    for fix in FIXTURES:
        params = parameters(fix)
        polys, sq = compiler(params)
        rng = Random(fix[0])
        for p in (2, 3, 7, fix[0], 1009):
            for _ in range(5):
                vals = [rng.randrange(p) for _ in COORDS]
                assert modular(sq, vals, p) == sum(modular(t, vals, p)**2 for t in polys) % p
        print(json.dumps(dict(q=fix[0], variables=len(COORDS), rows=len(polys),
                              degree=4, content=1, terms=len(sq),
                              largest=int(max(map(abs, sq.values()))),
                              modular=25, adjusted_lifts=soluble(params))))
