#!/usr/bin/env python3
"""Exact local and real checks for direct_native.md (not global proof)."""
from fractions import Fraction as F
from math import isqrt

def vint(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0: n//=p; v+=1
    return v

def v(x,p):
    x=F(x); return vint(x.numerator,p)-vint(x.denominator,p)

def unit(x,p,m):
    x=F(x)/F(p)**v(x,p)
    return x.numerator*pow(x.denominator,-1,m)%m

def factors(R,u,w,t):
    return 1-R**(-t)*u*u,1-R**(-t)*w*w,1-R*(w/u)**2

def pole(R,u,w,t):
    a,b,c=factors(R,u,w,t)
    return 4096*R*(a*b*c)**2

profiles=0
for D in (1,3,17):
    t=4*D+15
    for delta in (0,12):
        for mu in range(-41,42,2):
            anchors=(0,t*mu//2,2*D*mu,((2*t-1)*mu)//4,-mu//2)
            grid=sorted({a+i for a in anchors for i in range(-3,4)})
            for a in grid:
                for b in grid:
                    vals=(min(0,2*a-t*mu),min(0,2*b-t*mu),min(0,mu+2*(b-a)))
                    vb=delta+mu+2*sum(vals)
                    assert vb%2==1
                    if mu < -delta: assert vb<0
                    if mu>delta and vb>0: assert a>2*D*mu and b>2*D*mu
                    profiles+=1
print('direct valuation profiles:',profiles)

exact=0
for p in (2,3,5,7,11):
    for mu in (-7,-3,-1,1,3,7):
        R=F(p)**mu*F(1+p)
        for a in (-9,-1,0,1,9,20,70):
            for b in (-9,-1,0,1,9,20,70):
                u=F(p)**a*F(1+p); w=F(p)**b/F(1+p)
                L=factors(R,u,w,19)
                assert tuple(v(q,p) for q in L)==(min(0,2*a-19*mu),min(0,2*b-19*mu),min(0,mu+2*(b-a)))
                assert v(pole(R,u,w,19),p)==(12 if p==2 else 0)+mu+2*sum(v(q,p) for q in L)
                exact+=1
print('exact rational factor profiles:',exact)

for R0 in (28,60,92,124,156,188,220,252):
    R=F(R0); t=19; u=F(2)**25; w=F(2)**55
    assert all(v(q,2)==0 for q in factors(R,u,w,t))
    B=pole(R,u,w,t)
    assert v(B,2)==14 and unit(B,2,8)==7
print('dyadic classes: 8 exact preparations')

real=0
for R0 in (1,2,7,28,60,252,10**8+7):
    R=F(R0)
    for gj in (20,100,2000):
        scale=10**12
        gc=F(isqrt(R0*gj**4*scale**2)+1,scale)
        u=F(1,gj); w=F(gj)/gc
        assert 0<u<=F(1,20) and 0<w<=F(1,20)
        L=factors(R,u,w,19)
        assert all(q!=0 for q in L)
        assert 0<pole(R,u,w,19)<1
        real+=1
print('real rational neighborhoods:',real)
print('PASS: direct native tests; no global arithmetic or elliptic density test inferred')
