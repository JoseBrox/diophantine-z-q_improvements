#!/usr/bin/env python3
"""Compile the 30-variable sextic, check local profiles, and test exact witnesses.

Run with Python and SymPy. The three positive-prime fixtures are illustrative.
Separate exact witness fixtures change q to 35, choose x_c = M = 0 and
adjust B to realize a negative square scale. No fixture is certified defining.
"""
from functools import reduce
from itertools import product
from math import gcd, lcm
from hashlib import sha256
from random import Random
import json
from pathlib import Path
import sys
from sympy import QQ, ZZ, Rational, symbols, cancel
from sympy.polys.rings import ring

# Reuse only the affine paper's Q(sqrt(2)) arithmetic and numerical point data.
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'balanced_quartic41_20261212'))
from verify_affine import Pair, a0, b, delta, D, FIXTURES, parameters, reference, point

NAMES = ("X Br0 Br1 Vr0 Vr1 s0 s1 t0 t1 h0 h1 w0 w1 z0 z1 "
         "F DF Ac Tc u Pr Rstar B0 B1 L Up Vp Wp pp qp")
COORDS = symbols(NAMES)
X = COORDS[0]
F, DF, Ac, Tc, u, Pr, Rstar, B0, B1, L, Up, Vp, Wp, pp, qp = COORDS[15:]


def rows(q, c, B, f, weight, alpha, beta):
    Br, Vr, s, t, h, w, z = (Pair(*COORDS[j:j+2]) for j in range(1, 15, 2))
    ps, r = h+s+t, -h-t-D*w
    raw = []
    for field in (a0*Vr+Br*Br*Vr-Br*Vr*(Vr-2*b)+delta*Br,
                  D*(h+ps)*w-(s-t)*h+t*t, z*X-w*(s-t-D*w), h*ps*z-X**3):
        raw.extend(field.parts())
    N = alpha*(DF-2) + 2*beta*F
    L1, L2, L3 = (Tc-i*N-i*i*DF for i in (2, 3, 4))
    raw.extend((F-B-Rational(1, q)-c*X**2-(weight*r*r).trace(),
                DF-1-F**2, DF*Tc-Ac*(Ac-N), DF*u-5*q*L1*L2*L3))
    C0, C1 = (s+h-Vr+b).parts()
    J = (ps-Br).trace()
    raw.extend((Pr*Br.norm()-1, Rstar*Vr.norm()-Br.norm()-u*Pr,
                u**2*B0-Rstar**2-u*C0**2,
                u*(1+u)*B1-u*J**2-C1**2-2*u*DF**2, u*L-B0**2-u*B1**2,
                Vp*Wp-1+7*u*L**2, Up**2-Vp**2-7*u*pp**2,
                Up**2-Wp**2-7*u*qp**2))
    return raw


def compiler(params):
    source, target = ring(COORDS, QQ)[0], ring(COORDS, ZZ)[0]
    polys = []
    for row in rows(*params):
        expr = source.from_expr(row)
        den = lcm(*(c.denominator for c in expr.values()))
        polys.append(target.from_dict({k: int(c*den) for k, c in expr.items()}))
    assert len(polys) == 20 and max(max(map(sum, row)) for row in polys) == 3
    sq = sum((p*p for p in polys), target.zero)
    independent = {}
    for p in polys:
        terms = list(p.items())
        for i, (e1, a) in enumerate(terms):
            for j, (e2, b) in enumerate(terms[:i+1]):
                k = tuple(x+y for x, y in zip(e1, e2))
                independent[k] = independent.get(k, 0) + (1 if i == j else 2)*a*b
    assert dict(sq) == {e:k for e,k in independent.items() if k}
    assert max(map(sum, sq)) == 6 and len(COORDS) == 30
    assert len({i for e in sq for i, x in enumerate(e) if x}) == 30
    assert sq[(6,)+(0,)*29] == reduce(gcd, sq.values(), 0) == 1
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


def soluble(params):
    _, c, _, f, weight, alpha, beta = params
    q, x, df = 35, 0, 1+f*f
    assert alpha*(df-2)+2*beta*f == 0
    value = Rational(5*q*df*df*(x*x-4)*(x*x-9)*(x*x-16))
    k = 840*df
    assert 7*value == -k*k
    S, T, A, Br, Er = reference()
    Vr = S+A+b
    assert Vr*Er == delta
    count = 0
    for n, ps0 in [(0, Pair(1)), (0, Pair(-3)), (0, Pair(4)/7), (0, a0),
                   (-2, None), (-1, None), (1, None), (2, None)]:
        s, t, h, w, a, old_z = point(n, ps0)
        z = old_z/n if n else Pair(0)
        ps = s+t+h
        r = -h-t-D*w
        assert r*r == a-D*old_z
        B = f-Rational(1, q)-c*n*n-(weight*r*r).trace()
        raw = rows(q, c, B, f, weight, alpha, beta)
        C0, C1 = (s+h-Vr+b).parts()
        J = (ps-Br).trace()
        pr = 1/Br.norm()
        rr = (Br.norm()+value*pr)/Vr.norm()
        b0 = (rr**2+value*C0**2)/value**2
        b1 = (J**2+C1**2/value+2*df*df)/(1+value)
        ell = b0*b0/value+b1*b1
        e = 7*value*ell*ell
        fields = Br, Vr, s, t, h, w, z
        vals = [n, *(v for expr in fields for v in expr.parts()), f, df, 0, 0,
                value, pr, rr, b0, b1, ell, 0, 1, 1-e, Rational(1,k), (1-e)/k]
        subst = dict(zip(COORDS, map(Rational, vals), strict=True))
        assert all(row.xreplace(subst) == 0 for row in raw)
        count += 1
    return count


def pole():
    # The identity follows using U^2 = (1-e)(1+P)(1+Q)/((1-P)(1-Q)).
    s0, t0 = symbols("s0 t0")
    e = 7*u*L**2
    P, Q = s0**2/e, t0**2/e
    v, w = (1-P)/(1+P), (1-Q)/(1+Q)
    p, q = 2*s0/(7*u*L*(1+P)), 2*t0/(7*u*L*(1+Q))
    U2 = (1-e)*(1+P)*(1+Q)/((1-P)*(1-Q))
    assert cancel(U2*v*w - (1-e)) == 0
    assert cancel(1-v**2-7*u*p**2) == cancel(1-w**2-7*u*q**2) == 0


def local():
    simple = inert = nonunit = refs = 0
    for nb,nv in product(range(-50,51),repeat=2):
        assert nb != 1-nb
        r = min(nb,1-nb)-nv
        if r>=2:
            assert nv < -abs(nb) and min(-nb-nv,nb-nv)>0
        if nb==0 and nv<=-2:
            assert r>=2
        refs += 1
    for r, j, a, b1 in product(range(-7, 8), repeat=4):
        t = min(2*r, 1+2*a)-2
        y = min(2*j, 2*b1-1, 0)
        assert 2*t-1 != 2*y
        assert (1+2*min(2*t-1, 2*y)>0) == (r>=2 and j>=0 and min(a,b1)>0)
        simple += 1
    for q, _, _, _ in FIXTURES:
        assert q % 8 == 5 and q % 7 == 1
        assert pow(-2, (q-1)//2, q) == q-1
        for k,r,a,y in product(range(1,26),range(-12,13),range(-12,13),range(-3,4)):
            d = -2*k
            mu = 1+2*d
            assert 2*min(r,d) != 2*a-mu
            x = min(2*r, 2*d, 2*a-mu)-mu
            ell = min(2*y-mu, 2*x)
            assert x <= -1 and ell <= -2 and mu + 2*ell < 0
            inert += 1
    for n,d in product(range(51),range(1,21)):
        for other, which, sign in product(range(-n,n+1),("U","V"), (-1,1)):
            sigma = sign*other
            a, b = sign*(n+d), other
            if which == "V":
                a, b = b, a
            vh, vp = n-sigma+a-b, n-sigma-a+b
            assert vh+vp == 2*(n-sigma) >= 0
            if (which == "U") == (sign == 1):
                assert vh >= d and vp == -d
            else:
                assert vp >= d and vh == -d
            assert n-abs(other) >= 0 and n+d+1 >= n+2
            nonunit += 1
    return dict(references=refs, simple=simple, inert=inert, signed_depths=nonunit)


if __name__ == "__main__":
    pole()
    print(json.dumps(local()))
    for fix in FIXTURES:
        params = parameters(fix)
        polys, sq = compiler(params)
        rng = Random(fix[0])
        for p in (2, 3, 7, fix[0], 1009):
            for _ in range(5):
                vals = [rng.randrange(p) for _ in COORDS]
                assert modular(sq, vals, p) == sum(modular(t, vals, p)**2 for t in polys) % p
        canonical = json.dumps(sorted((e,int(c)) for e,c in sq.items()), separators=(',',':'))
        print(json.dumps(dict(q=fix[0], variables=len(COORDS), rows=len(polys),
                              degree=6, content=1, terms=len(sq),
                              digest=sha256(canonical.encode()).hexdigest(),
                              modular=25, adjusted_lifts=soluble(params))))
