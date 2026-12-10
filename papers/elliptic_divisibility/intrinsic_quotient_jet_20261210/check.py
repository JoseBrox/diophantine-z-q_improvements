#!/usr/bin/env python3
"""Exact local/clearing regressions; no computation of BB witnesses or abc cutoff."""
from fractions import Fraction as Q
from math import isqrt, prod
from itertools import product
import sympy as sp

G = (Q(2), Q(2))
O = None

def add(P, R):
    if P is O: return R
    if R is O: return P
    x, y = P; u, v = R
    if x == u and y == -v: return O
    l = 3*x*x/(2*y) if P == R else (v-y)/(u-x)
    t = l*l-x-u
    return t, l*(x-t)-y

def mul(n, P=G):
    if n < 0: return mul(-n, (P[0], -P[1]))
    R = O
    while n:
        if n & 1: R = add(R, P)
        n >>= 1
        if n: P = add(P, P)
    return R

def val(x, p):
    if not x: return float('inf')
    x = Q(x); a, b = abs(x.numerator), x.denominator; v = 0
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v

def cls7(x):
    v = val(x, 2)
    if v % 2: return False
    x = x/Q(2)**v
    return (x.numerator * pow(x.denominator,-1,8)) % 8 == 7

def iso(P):
    x,y=P
    R = x-16/x**2,y*(1+32/x**3)
    assert R[1]**2 == R[0]**3 + 108
    return R

def jet(z,N):
    assert N <= 7
    return z + (Q(324,7)*z**7 if N==7 else 0)

def prep(a,N):
    S0 = list(sp.primerange(max(7,N+1)+1))
    q0 = next(p for p in sp.primerange(max(S0)+1,1000) if p%4==3)
    t=prod(p for p in S0 if p not in (2,3,7) and val(a,p)%2)
    L=1
    while Q(256*42*prod(p for p in S0 if p not in (2,3,7)),q0**(2*L))>=1: L+=1
    menu=[Q(256*t*r,q0**(2*L)) for r in (1,2,3,6,7,14,21,42)]
    lam,= [l for l in menu if cls7(l/a)]
    return lam,set(S0+[q0])

def data(H,U,X,N):
    a,eta=H; b,theta=U
    lam,S=prep(a,N); c=lam/a
    P,Qp=iso(H),iso(U)
    zp=-P[0]/P[1]; zq=-Qp[0]/Qp[1]
    F=1/Qp[0]; B=(jet(zq,N)-X*jet(zp,N))/zp**N
    W=(1+2*c*F**2)*(1+2*c*B**2); t=1+c/W; e=c/t**2
    Pa,Da=-a*(a**3-16),eta*(a**3+32)
    Pb,Db=-b*(b**3-16),theta*(b**3+32)
    La,Lb=Da**N*jet(Pa/Da,N),Db**N*jet(Pb/Db,N)
    PF,QF=b*b,b**3-16
    PB,QB=Lb*Da**N-X*La*Db**N,Db**N*Pa**N
    assert F==PF/QF and B==PB/QB
    NW=(a*QF**2+2*lam*PF**2)*(a*QB**2+2*lam*PB**2)
    LW=a**2*QF**2*QB**2
    T=a*NW+lam*LW
    assert W==NW/LW and e==lam*a*NW**2/T**2
    assert 0<e<1 and cls7(e) and val(e,2)>=3
    return e,S

def square_den(e):
    return isqrt(e.denominator)**2==e.denominator

# Arbitrary-depth gate and jet rounding, including non-passing valuations.
local=0
for d in range(1,64,2):
    for f, b in product(range(-10,65),repeat=2):
        w=min(0,-d+2*f)+min(0,-d+2*b)
        # If -d-w == 0, cancellation can only make t more integral.
        t=min(0,-d-w)
        assert (-d-2*t>=0)==(w>-Q(d,2))
        if w>-Q(d,2): assert f>Q(d,4) and b>Q(d,4)
        if f>=2*d: assert (w>-Q(d,2))==(b>Q(d,4))
        local+=1
rounding=0
for d in range(1,100,2):
    for N in range(1,30):
        k=(N-1)*d+d//4+1
        assert N<=k<=N*d
        for v in range(-2,N*d+2):
            assert (v>=k)==(v-(N-1)*d>Q(d,4))
            rounding+=1
print('local valuation profiles',local,'jet rounding profiles',rounding,flush=True)

# First nontrivial formal coefficients, computed independently from the
# equation w=z^3+108*w^3 with w=z^3*f(z^6).
u=sp.Symbol('u'); coeff=[1]
for n in range(1,6):
    coeff.append(108*sum(coeff[i]*coeff[j]*coeff[n-1-i-j] for i in range(n) for j in range(n-i)))
f=sum(c*u**i for i,c in enumerate(coeff)); assert sp.expand(f-1-108*u*f**3).coeff(u,5)==0
assert coeff[1]==108
z=sp.Symbol('z'); assert 3*coeff[1]==324
print('formal log jet coefficients',coeff[:3],flush=True)

# Exact rational source fixtures: factor only small reference numerators.
true=near=reject=0; prime_depths=set()
for h in range(1,7):
    H=mul(h)
    for N in (1,6,7):
        _,S=prep(H[0],N)
        consumed={p:d for p,d in sp.factorint(H[0].numerator).items() if p not in S and d%2}
        modulus=prod(p**((N-1)*d+d//4+1) for p,d in consumed.items())
        for m in (-2,1,2):
            U=mul(m,H)
            e,_=data(H,U,Q(m),N)
            assert square_den(e); true+=1
            # Denominator 2 is never consumed; this is a genuine noninteger.
            X=Q(m)+Q(modulus,2)
            assert X.denominator==2
            e,_=data(H,U,X,N)
            assert square_den(e); near+=1
            for p,d in consumed.items():
                k=(N-1)*d+d//4+1
                X=Q(m)+Q(modulus,p)
                e,_=data(H,U,X,N)
                assert val(X-m,p)==k-1 and val(e,p)<0 and val(e,p)%2
                assert not square_den(e); reject+=1
                prime_depths.add((p,d))
print('true integer preparations',true,'noninteger preparations',near,'exact boundary rejections',reject)
print('distinct consumed prime/depth pairs',sorted(prime_depths))
print('PASS: these checks verify exact rational scalars, not BB points, abc, or the asymptotic cutoff.')
