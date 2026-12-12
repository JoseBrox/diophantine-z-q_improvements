#!/usr/bin/env python3
"""39-coordinate compiler and local tests, based on the chord verifier.

The three main fixtures are illustrative. Separate soluble fixtures change
q to 15 and adjust B. Their scale is square by design. No numerical member
is certified as defining the integers.
"""
from fractions import Fraction as Fr
from functools import reduce
from itertools import product
import json
from math import gcd, isqrt, lcm
from hashlib import sha256
from random import Random

from sympy import QQ, ZZ, Rational, symbols
from sympy.polys.rings import ring

FIXTURES = ((29, 1, 2901, 2), (197, 3, 19702, 3), (421, 5, 42101, 4))
NAMES = ("X X2 H0 H1 K0 K1 W0 W1 s0 s1 t0 t1 h0 h1 w0 w1 a0 a1 z0 z1 "
         "DF Ac Tc Qc u Rstar P Vg Y Zg G Tp Pp Qp pp qp Kp Up Vp")
COORDS = symbols(NAMES)
X, X2 = COORDS[:2]
DF, Ac, Tc, Qc, u, Rstar, P, Vg, Y, Zg, G, Tp = COORDS[20:32]
Pp, Qp, pp, qp, Kp, Up, Vp = COORDS[32:]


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

    def conjugate(self):
        return Pair(self.x, -self.y)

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
    x0, x1, W, s, t, h, w, a, z = (Pair(*COORDS[j:j+2]) for j in range(2, 20, 2))
    ps = h + s + t
    raw = [X2-X**2]
    for v in (x0+x1-W*W+a0, x0*x1-a0*(W+b)*(W+b),
              a-h*ps, D*(h+ps)*w-(s-t)*h+t*t, z-w*(s-t-D*w), a*z-X2**2):
        raw.extend(v.parts())
    F = B + Rational(1, q) + c*X2 + (weight*(a-D*z)).trace()
    N = alpha*(DF-2) + 2*beta*F
    L1, L2, L3 = (Tc-i*N-i*i*DF for i in (2, 3, 4))
    raw.extend((DF-1-F**2,
                DF*Tc-Ac*(Ac-N), DF*Qc-L1*L2, DF*u-5*q*Qc*L3))
    C0, C1 = (s+h-W).parts()
    J = (h-a0*ps).trace()
    D0, D1 = (a0*a0*x0).trace(), x1.trace()
    r = -h-t-D*w
    gamma = Pair(0, Rational(1, 4))+a0*r-r.conjugate()
    nr = (pair(J)-gamma).norm()+q*w.norm()
    raw.extend((D0*Rstar-nr-u*(D0-D1), u*P-Rstar**2,
                Vg-P-C0**2, u*Y-Vg**2, u*Zg-C1**2-u-Rstar*W.trace(),
                G-Y-Zg**2-2*u**2, (Tp-u)*G-u**2))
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
    assert len(polys) == 29 and all(max(map(sum, row)) == 2 for row in polys)
    sq = sum((p*p for p in polys), target.zero)
    independent = {}
    for p in polys:
        terms = list(p.items())
        for i, (e1, a) in enumerate(terms):
            for j, (e2, b) in enumerate(terms[:i+1]):
                k = tuple(x+y for x, y in zip(e1, e2))
                independent[k] = independent.get(k, 0) + (1 if i == j else 2)*a*b
    assert dict(sq) == {e:k for e,k in independent.items() if k}
    assert max(map(sum, sq)) == 4 and len(COORDS) == 39
    assert len({i for e in sq for i, x in enumerate(e) if x}) == 39
    assert sq[(4,)+(0,)*38] == reduce(gcd, sq.values(), 0) == 1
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
    (x0,y0), (x1,y1) = multiple(2), R
    W = (y0+y1)/(x0-x1)
    assert x0+x1 == W*W-a0 and x0*x1 == a0*(W+b)*(W+b)
    assert W*x0-a0*(W+b) == y0 and W*x1-a0*(W+b) == -y1
    return x0, x1, W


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
    x0, x1, W = reference()
    d0, d1 = (a0*a0*x0).trace(), x1.trace()
    assert d0 > 0
    count = 0
    for n, ps0 in [(0, Pair(1)), (0, Pair(-3)), (0, Pair(4)/7), (0, a0),
                   (-2, None), (-1, None), (1, None), (2, None)]:
        s, t, h, w, a, z = point(n, ps0)
        ps = s+t+h
        f2 = a-D*z
        B = f-Rational(1, q)-c*n*n-(weight*f2).trace()
        r = rows(q, c, B, f, weight, alpha, beta)
        C0, C1 = (s+h-W).parts()
        J = (h-a0*ps).trace()
        diff = -h-t-D*w
        j0 = J-diff.y*2
        j1 = -Rational(1, 4)-diff.x-2*diff.y
        norm = j0**2-2*j1**2+q*(w.x**2-2*w.y**2)
        rr = (norm+value*(d0-d1))/d0
        pr = rr**2/Rational(value)
        vg = pr+C0**2
        y = vg**2/Rational(value)
        zg = (C1**2+value+2*rr*W.x)/Rational(value)
        g = y+zg**2+2*value**2
        tp = value+value**2/g
        fields = x0, x1, W, s, t, h, w, a, z
        vals = [n, n*n, *(v for expr in fields for v in expr.parts()),
                df, df*x, tc, qc, value, rr, pr, vg, y, zg, g, tp,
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
        for r, j, a in product(range(-8, 9), repeat=3):
            p = 2*r-mu
            assert p % 2 == 1
            v = min(p,2*a)
            y = 2*v-mu
            z = j
            assert y%2 == 1
            if mu == 1:
                assert (min(y, 2*z) >= 2) == (r >= 2 and j >= 1 and a >= 1)
            else:
                g = min(y,2*z,2*mu)
                assert g <= 2*mu and 2*mu-g > mu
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
    reference = 0
    for d, e, k in product(range(1, 51), range(2, 31), range(1, 81)):
        # R has valuation e, W has maximum pole depth d. Here k
        # records a possible w pole at the other slot.
        bound = min(1, e-d)
        assert (bound+1)//2 >= 2-d
        if k > d:
            # When w has this deeper pole, J has depth k exactly.
            assert -2*k < min(d-k, 1-2*d, e-2*d)
        else:
            assert d-k >= 0
        reference += 1
    zero_guard = 0
    for x, y in product(range(-60, 61), repeat=2):
        assert 2*x != 2*y+1
        zero_guard += 1
    return dict(loss=loss, inert=inert, gate=gate, signed_depths=depth,
                reference=reference, zero_guard=zero_guard)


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


def chord():
    a,b,w,x = symbols("a b w x")
    line = w*x-a*(w+b)
    product = a*(w+b)**2
    total = w**2-a
    assert (x**3-a*(a-b*b)*x-line**2-(x-a)*(x**2-total*x+product)).expand()==0
    assert (product.subs(w,-b)==0 and total.subs(w,-b)==b*b-a)


def flags():
    theta = (a0, Pair(1,-1))
    seen = 0
    for b0,b1,q0,q1 in product((0,1), repeat=4):
        terms = []
        for i,b,q in [(0,b0,q0),(1,b1,q1)]:
            j = Pair(1) if q else -theta[i]
            t = Pair(-1) if b else theta[i]*theta[i]
            terms.append(t/(j*j))
        test = terms[0]+terms[1]
        if b0!=b1 and q0!=q1:
            assert test==0
        else:
            assert abs(test.norm()) in (4,8,36)
        seen+=1
    return seen


def frobenius():
    a,b,p = -55,416,176081
    assert p == a*a+b*b and all(p%d for d in range(2,isqrt(p)+1))
    assert (a%16,b%16,a%7,b%7)==(9,0,1,3)
    dp,dm = p+1+2*a,p+1-2*a
    assert (dp,dm)==(175972,176192) and gcd(dp,dm)==4
    parts=(dp//4,dm//64)
    assert gcd(parts[0]*parts[1],2*7)==1
    hits=[]
    for r in (9633,166448):
        assert (r*r-2)%p==0
        D=(3-r)**2%p
        R=((1+r)%p,(2*r)%p)
        def add(P,Q):
            if P is None: return Q
            if Q is None: return P
            x,y=P; z,w=Q
            if x==z:
                if (y+w)%p==0: return None
                l=(3*x*x-D)*pow(2*y,-1,p)%p
            else:
                l=(w-y)*pow(z-x,-1,p)%p
            a=(l*l-x-z)%p
            b=(l*(x-a)-y)%p
            assert (b*b-a**3+D*a)%p==0
            return a,b

        def mul(n):
            P,T=R,None
            while n:
                if n&1: T=add(T,P)
                P=add(P,P)
                n//=2
            return T
        assert (R[1]**2-R[0]**3+D*R[0])%p==0
        assert mul(parts[0]*parts[1]) is None
        hit=[c for c in parts if mul(c) is None]
        assert len(hit)==1
        hits.extend(hit)
    assert sorted(hits)==sorted(parts)
    return hits


def crt():
    # alpha_i p^d are units times p^(d-epsilon_i).
    count=0
    for p,r in ((7,3),(17,6),(23,5),(41,17)):
        mod=p**9
        for _ in range(4):
            r=(r-(r*r-2)*pow(2*r,-1,mod))%mod
        assert (r*r-2)%mod==0
        theta=[1+r,1-r]
        assert (theta[0]*theta[1]+1)%mod==0
        for e0,e1 in product(range(1,5),repeat=2):
            d=max(e0,e1)
            for x0,x1 in product(range(1,p),repeat=2):
                v=[x0*p**(d-e0),x1*p**(d-e1)]
                o=0 if (theta[0]*v[0]+v[1])%p else 1
                j=1-o
                denominator=theta[o]*v[o]+v[j]
                assert denominator%p
                m=p**(2*d+1)
                t=(theta[o]-1)*pow(4,-1,m)%m
                assert (2*t*(theta[o]+1)-theta[o])%m==0
                k=theta[o]*v[o]*pow(denominator,-1,m)%m
                for _ in range(4):
                    f=denominator*k-theta[o]*v[o]+p**d*t*k*(k-1)
                    df=denominator+p**d*t*(2*k-1)
                    k=(k-f*pow(df,-1,m))%m
                e=[e0,e1]
                for i,x in [(o,k),(j,k-1)]:
                    assert x%p**(d-e[i])==0 and x%p**(d-e[i]+1)
                f=v[j]*k+theta[o]*v[o]*(k-1)+p**d*t*k*(k-1)
                assert f%m==0 and f%(p**(d+1)*gcd(k*(k-1),m))==0
                # A fixture for the actual congruence in the Z row.
                # The two scaled W values are units. Other terms
                # supplied below have the prescribed integral errors.
                scale=p**d
                wk=(k//p**(d-e[o]))%m
                wj=((k-1)//p**(d-e[j]))%m
                wo=(v[o]//p**(d-e[o]))*pow(wk,-1,m)%m
                wr=-(v[j]//p**(d-e[j]))*pow(wj,-1,m)%m
                assert (wr-theta[o]*wo-scale*t)%(scale*p)==0
                d0=(theta[o]*wo)**2+scale**2*x0
                d1=wr**2+scale**2*x1
                # Compute R times Tr(W) after clearing p^(2d) in D0,D1.
                u=p*x0
                rhs=p*x1*scale**2+u*(d0-d1)
                assert rhs%(p**(d+1))==0
                assert (u*scale*d0+rhs*(wo+wr))%(p*p*scale)==0
                count+=1
    return count


def digest(poly):
    text=''.join(''.join(map(str,e))+' '+str(int(c))+'\n' for e,c in sorted(poly.items()))
    return sha256(text.encode()).hexdigest()


if __name__ == "__main__":
    margins()
    chord()
    print(json.dumps(dict(**local(), flags=flags(), crt=crt(), odd_parts=frobenius())))
    for fix in FIXTURES:
        params = parameters(fix)
        polys, sq = compiler(params)
        rng = Random(fix[0])
        for p in (2, 3, 7, fix[0], 1009):
            for _ in range(5):
                vals = [rng.randrange(p) for _ in COORDS]
                assert modular(sq, vals, p) == sum(modular(t, vals, p)**2 for t in polys) % p
        print(json.dumps(dict(q=fix[0], variables=len(COORDS), rows=len(polys),
                              degree=4, content=1, terms=len(sq), sha256=digest(sq),
                              largest=int(max(map(abs, sq.values()))),
                              modular=25, adjusted_lifts=soluble(params))))
