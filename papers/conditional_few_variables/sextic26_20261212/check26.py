#!/usr/bin/env python3
"""Compile the 26-variable sextic, check local profiles, and test exact witnesses.

Derived from the sextic27 checker. Run with Python and SymPy. The three positive-prime fixtures are illustrative.
Separate exact witness fixtures choose a negative q and
adjust B to realize a negative square scale. No fixture is certified defining.
"""
from functools import reduce
from itertools import product, permutations
from math import gcd, lcm, prod
from hashlib import sha256
from random import Random
import json
from pathlib import Path
import sys
from sympy import QQ, ZZ, Rational, symbols, cancel, Matrix, expand
from sympy.polys.rings import ring

# Reuse only the affine paper's Q(sqrt(2)) arithmetic and numerical point data.
here = Path(__file__).resolve().parent
quartic = here.parent / 'balanced_quartic41_20261212'
sys.path.insert(0, str(quartic))
from verify_affine import Pair, a0, b, delta, D, reference, point

NAMES = ("X Br0 Br1 Vr0 Vr1 ell0 ell1 p0 p1 r0 r1 g0 g1 "
         "F y Tc u Rstar B0 B1 L Up Vp Wp pp qp")
COORDS = symbols(NAMES)
X = COORDS[0]
F, y, Tc, u, Rstar, B0, B1, L, Up, Vp, Wp, pp, qp = COORDS[13:]


FIXTURES = ((43, 1), (211, 2), (379, 3))
LEFT, RIGHT = (1, 2, 3), (5, 8, 13)
WT, WT2 = Pair(2, 1), Pair(3, 1)


def plane(m, f, yy):
    return 1+3*f+m*yy, 2-f+yy, -3+5*f+2*yy


def matching(a, c, d, shift):
    return prod(-a+j*c+i*d for i,j in zip(LEFT, RIGHT[shift:]+RIGHT[:shift]))


def chords(a, c, d):
    return prod(-a+j*c+i*d for i,j in product(LEFT,RIGHT))


def kappa(m):
    return chords(m,1,2)


def secant():
    h, p, ell, r, d = symbols("h p ell r d")
    s,t,w = ell-h, p-ell, (ell-h-p-r)/d
    test = ell**2-(h+p)*(ell+r)-h*p
    assert expand(d*(h+p)*w-(s-t)*h+t**2-test) == 0
    assert expand(d*w*(s-t-d*w)-h*p+r**2-test) == 0
    assert expand((p*ell**2-(p*p+h*p)*(ell+r)-p*h*p)-p*test) == 0


def geometry():
    a,c,d = symbols('a c d')
    cubic = matching(a,c,d,0)
    assert expand(matching(a,c,d,1)-cubic-c*d*(-11*a+103*c+17*d)) == 0
    assert expand(matching(a,c,d,2)-cubic-c*d*(-13*a+89*c+29*d)) == 0
    assert expand(prod(matching(a,c,d,i) for i in range(3))-chords(a,c,d)) == 0
    dets = [int(Matrix([[-1,j,i] for i,j in zip(LEFT,perm)]).det())
            for perm in permutations(RIGHT)]
    assert dets == [2,-13,11,-13,11,2]
    for q,m in FIXTURES:
        assert Matrix([[1,3,m],[2,-1,1],[-3,5,2]]).det() and kappa(m)
        a,c,d = plane(m,F,y)
        num = expand(3*q*kappa(m)*chords(a,c,d))
        eta = Rational(3*q*kappa(m)**2,16)
        assert expand(num - eta*c*(c*d)**4).as_poly(y).degree() <= 8


def rows(q, m, B):
    Br, Vr, ell, ps, r, g = (Pair(*COORDS[j:j+2]) for j in range(1, 13, 2))
    a = r*r+g*X
    raw = []
    for field in (a0*Vr+Br*Br*Vr-Br*Vr*(Vr-2*b)+delta*Br,
                  ps*ell*ell-(ps*ps+a)*(ell+r)-ps*a, g*a-D*X**3):
        raw.extend(field.parts())
    ac, ax, ay = plane(m,F,y)
    kk = 3*q*kappa(m)
    eta = Rational(kk*kappa(m),16)
    d2 = -11*ac+103*ax+17*ay
    d3 = -13*ac+89*ax+29*ay
    raw.extend((F-B-Rational(1,q*q)-(X+(WT*r).trace())**2
                -q*q*(m*X**2+(WT2*r*r).trace()),
                ax*ay*Tc-matching(ac,ax,ay,0), ax*ay*u-kk*Tc*(Tc+d2)*(Tc+d3)))
    C0, C1 = (ell-Vr+b).parts()
    J = (Pair(0,1)*(ps-4*Br+Vr)).trace()
    raw.extend((Rstar*Vr.norm()-1-u*(u-eta*ax)-u*(Vr+Br).trace()**2,
                u**2*B0-Rstar**2-u*C0**2,
                u*(1+u)*B1-u*J**2-C1**2-u*F**2, u*ax*L-B0**2-u*B1**2,
                Vp*Wp-ay**2+7*u*L**2, Up**2-Vp**2-7*u*pp**2,
                Up**2-Wp**2-7*u*qp**2))
    return raw


def compiler(params):
    source, target = ring(COORDS, QQ)[0], ring(COORDS, ZZ)[0]
    polys = []
    for row in rows(*params):
        expr = source.from_expr(row)
        den = lcm(*(c.denominator for c in expr.values()))
        polys.append(target.from_dict({k: int(c*den) for k, c in expr.items()}))
    assert len(polys) == 16 and max(max(map(sum, row)) for row in polys) == 3
    sq = sum((p*p for p in polys), target.zero)
    independent = {}
    for p in polys:
        terms = list(p.items())
        for i, (e1, a) in enumerate(terms):
            for j, (e2, b) in enumerate(terms[:i+1]):
                k = tuple(x+y for x, y in zip(e1, e2))
                independent[k] = independent.get(k, 0) + (1 if i == j else 2)*a*b
    assert dict(sq) == {e:k for e,k in independent.items() if k}
    assert max(map(sum, sq)) == 6 and len(COORDS) == 26
    assert len({i for e in sq for i, x in enumerate(e) if x}) == 26
    assert sq[(6,)+(0,)*25] == 157
    assert sq[(0,)*5+(2,0,4)+(0,)*18] == reduce(gcd, sq.values(), 0) == 1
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
    _, m, _ = params
    f, yy = 5+m, 19
    ac, ax, ay = plane(m,f,yy)
    tc = Rational(matching(ac,ax,ay,0),ax*ay)
    product = chords(ac,ax,ay)
    q = -21*kappa(m)*product
    value = Rational(3*q*kappa(m)*product,(ax*ay)**4)
    eta = Rational(3*q*kappa(m)**2,16)
    k = Rational(-q,(ax*ay)**2)
    assert 7*value == -k*k and q<0 and value != -1
    S, T, A, Br, Er = reference()
    Vr = S+A+b
    assert Vr*Er == delta
    count = 0
    for n, ps0 in [(0, Pair(1)), (0, Pair(-3)), (0, Pair(4)/7), (0, a0),
                   (-2, None), (-1, None), (1, None), (2, None)]:
        s, t, h, w, a, old_z = point(n, ps0)
        g = D*old_z/n if n else Pair(0)
        ps = s+t+h
        r = -h-t-D*w
        assert r*r == a-D*old_z
        B = f-Rational(1,q*q)-(n+(WT*r).trace())**2-q*q*(m*n*n+(WT2*r*r).trace())
        raw = rows(q, m, B)
        C0, C1 = (s+h-Vr+b).parts()
        J = (Pair(0,1)*(ps-4*Br+Vr)).trace()
        rr = (1+value*(value-eta*ax)+value*(Vr+Br).trace()**2)/Vr.norm()
        b0 = (rr**2+value*C0**2)/value**2
        b1 = (J**2+C1**2/value+f*f)/(1+value)
        ell = (b0*b0/value+b1*b1)/ax
        out = ay*ay-7*value*ell*ell
        fields = Br, Vr, s+h, ps, r, g
        vals = [n, *(v for expr in fields for v in expr.parts()), f, yy, tc,
                value, rr, b0, b1, ell, 0, 1, out, 1/k, out/k]
        subst = dict(zip(COORDS, map(Rational, vals), strict=True))
        assert all(row.xreplace(subst) == 0 for row in raw)
        count += 1
    return count


def pole():
    s0, t0, ax2 = symbols("s0 t0 ax2")
    e = 7*u*L**2/ax2**2
    P, Q = s0**2/e, t0**2/e
    v, w = (1-P)/(1+P), (1-Q)/(1+Q)
    p, q = 2*s0*ax2/(7*u*L*(1+P)), 2*t0*ax2/(7*u*L*(1+Q))
    U2 = ax2**2*(1-e)*(1+P)*(1+Q)/((1-P)*(1-Q))
    assert cancel(U2*v*w - (ax2**2-7*u*L**2)) == 0
    assert cancel(1-v**2-7*u*p**2) == cancel(1-w**2-7*u*q**2) == 0


def local():
    simple = inert = nonunit = refs = 0
    # States for H at O, R, T0, R+T0 or a regular point.
    # Record v(Vr), v(Vr+Br), treating the latter as a lower bound
    # at a regular point. Equal depths permit arbitrary cancellation.
    slots=[(0,0)]
    for d in range(1,51):
        slots.extend([(-d,-d),(-d,-d),(d,d),(d,-d)])
    for (v1,w1),(v2,w2),mu in product(slots,slots,(-1,1)):
        nv=v1+v2
        for trace in ({min(w1,w2)} if w1!=w2 else {w1,w1+1,1000}):
            x1=2*min(0,mu)
            x2=mu+2*trace
            assert x1!=x2
            r=min(x1,x2)-nv
            if r>=1+mu:
                assert nv<=-2 and 2*trace>=nv+1
                assert v1==v2 and v1<0 and trace>v1
            if v1==v2<0 and trace>=0:
                assert r>=1+mu
            refs+=1
    for b1,q1,b2,q2 in product([0,1],repeat=4):
        z=(q1-4*b1+1)*(1+b2)+(q2-4*b2+1)*(1+b1)
        assert abs(z)<13
        assert (z==0)==(b1==q1 and b2==q2 and b1+b2==1)
    for mu, ax, ay in ((1,0,0),(-1,1,0),(-1,0,1)):
        for r, j, a, b1 in product(range(-7, 8), repeat=4):
            t = min(2*r, mu+2*a)-2*mu
            y = min(2*j, 2*b1-mu, 0)-min(0,mu)
            assert 2*t-mu != 2*y
            val = min(2*t-mu,2*y)-ax
            assert (mu+2*val>2*ay) == (r>=1+mu and j>=0 and 2*min(a,b1)>=1+mu)
            simple += 1
    for q, _ in FIXTURES:
        assert q % 8 == 3 and q % 7 == 1
        assert pow(-1,(q-1)//2,q)==pow(7,(q-1)//2,q)==q-1
        for k,r,a,y in product(range(2,51,2),range(-12,13),range(-12,13),range(-3,4)):
            d = -k
            mu = 1+d
            assert 2*min(r,d) != 2*a-mu
            x = min(2*r, 2*d, 2*a-mu)-mu
            ell = min(2*y-mu, 2*x)-d
            assert x <= -k-1 and ell <= -k-2 and mu + 2*ell < 2*d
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


def odd_class():
    a,b,p=-9911,-3616,111303377
    assert a*a+b*b==p and all(p%t for t in range(2,10552))
    assert (a%16,b%16,a%7,b%7)==(9,0,1,3)
    records=[]
    for r,n,odd in [(54819087,111323200,1739425),(56484290,111283556,27820889)]:
        assert r*r%p==2 and n in (p+1+2*a,p+1-2*a)
        assert odd*(n&(-n))==n and odd%2==1 and (n&(-n))<=64
        coeff=(3-r)**2%p
        R=((1+r)%p,(2*r)%p)
        assert (R[1]**2-R[0]**3+coeff*R[0])%p==0
        def add(P,Q):
            if P is None:return Q
            if Q is None:return P
            x,y=P;u,v=Q
            if x==u:
                if (y+v)%p==0:return None
                lam=(3*x*x-coeff)*pow(2*y,-1,p)
            else:
                lam=(y-v)*pow(x-u,-1,p)
            z=(lam*lam-x-u)%p
            return z,(lam*(x-z)-y)%p
        def mul(t):
            P=None
            for b0 in bin(t)[2:]:
                P=add(P,P)
                if b0=='1':P=add(P,R)
            return P
        assert mul(odd) is None
        records.append([r,odd])
    return records

def orientations():
    count=0
    for p in (5,7,17,41):
        def vp(x):
            if x==0:return 1000
            c=0
            while x%p==0:
                x//=p; c+=1
            return c
        for a,b,i,j in product(range(1,p),range(1,p),range(1,5),range(1,5)):
            d=max(i,j)
            A,B=a*p**(d-i),b*p**(d-j)
            if (2*A-B)%p==0:
                A,B=B,A; i,j=j,i
            M=p**(2*d+1)
            k=2*A*pow(2*A-B,-1,M)%M
            assert vp(k)==d-i and vp(k-1)==d-j
            assert vp(2*A*(k-1)-B*k)>=d+vp(k)+vp(k-1)
            count+=1
    return count

if __name__ == "__main__":
    print(json.dumps(dict(odd_class=odd_class(),orientations=orientations())))
    pole()
    secant()
    geometry()
    print(json.dumps(local()))
    for fix in FIXTURES:
        params = (*fix, 100*fix[0]+fix[1])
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
