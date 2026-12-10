#!/usr/bin/env python3
"""Exact Eisenstein arithmetic and actual scalar preparation regressions."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import isqrt, prod
from itertools import product
import sympy as sp

@dataclass(frozen=True)
class K:
    a:F=F(0); b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a)); object.__setattr__(self,'b',F(self.b))
    @staticmethod
    def lift(x): return x if isinstance(x,K) else K(x)
    def __add__(x,y):
        y=K.lift(y); return K(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return K(-x.a,-x.b)
    def __sub__(x,y):return x+-K.lift(y)
    def __rsub__(x,y):return K.lift(y)+-x
    def __mul__(x,y):
        y=K.lift(y);return K(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a-x.b*y.b)
    __rmul__=__mul__
    def conj(x):return K(x.a-x.b,-x.b)
    def norm(x):return x.a*x.a-x.a*x.b+x.b*x.b
    def tr(x):return 2*x.a-x.b
    def __truediv__(x,y):
        y=K.lift(y); return x*y.conj()*K(1/y.norm())
    def __rtruediv__(x,y):return K.lift(y)/x
    def __pow__(x,n):
        if n<0:return (1/x)**(-n)
        z=K(1)
        while n:
            if n&1:z=z*x
            n>>=1
            if n:x=x*x
        return z
    def __bool__(x):return bool(x.a or x.b)

om=K(0,1); G=(K(2),K(2)); O=None

def add(P,Q):
    if P is O:return Q
    if Q is O:return P
    x,y=P; u,v=Q
    if x==u and y==-v:return O
    l=3*x*x/(2*y) if P==Q else (v-y)/(u-x)
    t=l*l-x-u
    R=t,l*(x-t)-y
    assert R[1]**2==R[0]**3-K(4)
    return R

def mul(n,P=G):
    if n<0:return mul(-n,(P[0],-P[1]))
    R=O
    while n:
        if n&1:R=add(R,P)
        n>>=1
        if n:P=add(P,P)
    return R

def cm(P):return (om*P[0],P[1]) if P is not O else O

def val(x,p):
    if not x:return float('inf')
    x=F(x); a,b=abs(x.numerator),x.denominator; v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def cls7(x):
    v=val(x,2)
    if v%2:return False
    x=x/F(2)**v
    return x.numerator*pow(x.denominator,-1,8)%8==7

D=add(cm(G),(om**2*G[0],-G[1]))
assert D==(K(F(2,3)),K(F(10,9),F(20,9)))
assert mul(2,D)[0]==K(F(-109,75))

rs=(1,11,29,23,2,22,58,46)
# L=4 is a fixture only, not a proof of the uniform real bound.
def lam_for(P):
    n=P[1].norm(); c0=F(256*prod(p for p in (3,5,7) if val(n,p)%2),47**8)
    lam,=[c0*r for r in rs if cls7(c0*r*n)]
    return lam

def scalar(H,U,A):
    P,Q=add(H,cm(G)),add(U,cm(A))
    lam=lam_for(P); c=lam*P[1].norm()
    W=(1+2*c/P[0]**2)*(1+2*c/Q[0]**2)
    V=W.tr()/(2+W.norm()); t=1+c*V; e=c/t**2
    a,eta=H; b,theta=U; d,xi=A
    DP,LP=2*om-a,2-eta
    CP=LP**2-(a+2*om)*DP**2
    BP=LP*(a*DP**2-CP)-eta*DP**3
    DQ,LQ=om*d-b,xi-theta
    CQ=LQ**2-(b+om*d)*DQ**2
    assert P==(CP/DP**2,BP/DP**3) and Q[0]==CQ/DQ**2
    C,D0=lam*BP.norm(),DP.norm()**3
    NW=(D0*CP**2+2*C*DP**4)*(D0*CQ**2+2*C*DQ**4)
    LW=D0**2*CP**2*CQ**2
    KW,TW=2*LW.norm()+NW.norm(),(NW*LW.conj()).tr()
    assert W==NW/LW and V==TW/KW
    assert e==C*D0*KW**2/(D0*KW+C*TW)**2
    assert 0<e<1 and cls7(e) and val(e,2)>=8
    return P,Q,c,e

# Direct exact group computations and complete scalar preparation for true pairs.
true=0; observed=set()
for h in (-4,-3,-2,-1,1,2,3,4):
    H=mul(h)
    for r,s in product(range(-1,2),repeat=2):
        if not (r or s):continue
        j,n=h*r-s,r+(h-1)*s
        if not j or not n:continue
        U,A=mul(j),mul(n)
        P,Q,c,e=scalar(H,U,A)
        assert Q==add(mul(r,P),mul(s,cm(P)))
        assert isqrt(e.denominator)**2==e.denominator
        # All observed moving odd primes come from norm y(P).
        for p,k in sp.factorint(c.denominator).items():
            if k%2:
                observed.add(p); assert p%3==1 and p not in (2,3,5,7,11,23,29,47)
                assert val(e,p)==k
        true+=1
print('CM multiples and all-prime prepared scalars',true)
print('observed negative odd c primes',sorted(observed))

# Exact algebraic modular equivalence, including nonprimitive h+omega.
modular=0
for h,j,n in product(range(-20,21),repeat=3):
    beta=K(j,n)/K(h,1)
    assert ((beta.a.denominator==beta.b.denominator==1)==((j-h*n)%(h*h-h+1)==0))
    modular+=1
print('modular division identities',modular)

# For small source pairs, find genuine local rejection at consumed primes.
reject=0
for h in (2,3,4):
    H=mul(h)
    for j,n in product(range(1,5),repeat=2):
        P,Q,c,e=scalar(H,mul(j),mul(n))
        if (j-h*n)%(h*h-h+1)==0:
            assert isqrt(e.denominator)**2==e.denominator
        else:
            # No cutoff assertion for these small h. Record only observed failures.
            for p,k in sp.factorint(c.denominator).items():
                if k%2 and val(e,p)<0:
                    assert val(e,p)%2; reject+=1
print('observed local failures on nondivisible small pairs',reject)
assert F(89,101)-F(1,3)==F(166,303)
print('PASS: no numerical cutoff or BB rational points were computed.')
