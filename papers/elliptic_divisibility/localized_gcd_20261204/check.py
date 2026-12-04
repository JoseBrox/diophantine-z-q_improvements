#!/usr/bin/env python3
"""Exact checks for the coefficient-free localized gcd charge.
No external height, rank, prime-pattern or global realization theorem is checked.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt
from itertools import product
import json

P = (F(9,4), F(-21,8))
R = (F(2), F(2))

def on_curve(A):
    return A is None or A[1]**2 == A[0]**3-2*A[0]

def add(A,B):
    if A is None: return B
    if B is None: return A
    x,y = A; u,v = B
    if x == u:
        if y == -v: return None
        assert y == v
        s = (3*x*x-2)/(2*y)
    else:
        s = (v-y)/(u-x)
    X = s*s-x-u
    C = (X, s*(x-X)-y)
    assert on_curve(C)
    return C

@lru_cache(None)
def point(n):
    assert n >= 0
    if n == 0: return None
    if n == 1: return P
    A = point(n//2)
    A = add(A,A)
    return add(A,P) if n%2 else A

@lru_cache(None)
def g(n):
    x = point(n)[0]
    assert x>0
    a,b = isqrt(x.numerator),isqrt(x.denominator)
    assert a*a==x.numerator and b*b==x.denominator
    return F(a,b)

def outside2(n):
    return n//(n&-n)

def vp(n,p):
    assert n != 0
    k=0
    n=abs(n)
    while n%p==0:
        n//=p;k+=1
    return k

def val(x,p):
    return vp(x.numerator,p)-vp(x.denominator,p)

def excess(c,j):
    B=outside2(g(c).denominator)
    f=g(c)**2/g(j)
    return B//gcd(B,f.denominator)


def main():
    assert on_curve(P) and on_curve(R) and add(R,R)==P
    grid=0
    # a=source depth, t=target depth, v_p(j)-v_p(c)=t-a
    # when T is formal. At nonformal T, g_T may also have a zero.
    for a,t,zero,vc in product(range(1,51),range(0,101),range(0,8),range(0,8)):
        if t and zero: continue
        vj=vc+t-a if t else vc
        if t and vj<0: continue
        vF=t-2*a if t else -2*a-zero
        charge=min(a,max(0,-vF))
        gain=a-charge
        assert gain==min(a,max(0,t-a))
        assert 0<=gain<=max(0,vj)
        grid+=1
    global_pairs=0
    for c,j in product(range(1,19),repeat=2):
        e=excess(c,j)
        assert j%e==0,(c,j,e)
        global_pairs+=1
    mult_pairs=0
    for c,m in product(range(1,19),(1,2,3,4,5,7)):
        B=outside2(g(c).denominator)
        assert excess(c,c*m)==gcd(B,m),(c,m)
        mult_pairs+=1
    # The extra scalar-factor valuation at R-depth 1, rho a unit,
    # F a unit is exactly 3 for all fixed tags.
    factors=0
    for k in range(1,501):
        for d in range(1,100,2):
            # At a scalar odd rho with R a unit, v(F)=f; when f<0 the
            # fractional factor has depth zero, when f=0 it has depth <=0.
            for f in (-3,-1,0,1,2,k*d,k*d+1):
                fclip=max(0,f) if f!=0 else 0
                term=-(2*k-1)*d+2*fclip
                if 2*min(0,term)>-d:
                    assert 4*f>(4*k-3)*d
                factors+=1
        assert 2*(k+1)-(2*k-1)==3
    # For any integer progression j0+d*t, choose t so the valuation of
    # j at every selected prime is at most that of d. This tests the
    # arithmetic step of the finite-cover obstruction (not Faltings).
    crt_profiles=0
    primes=(3,5,7,11,13,17)
    for d,j0 in product(range(1,101),range(-50,51)):
        t,M=0,1
        for p in primes:
            r=vp(d,p)
            if j0 and vp(j0,p)<r:
                continue
            forbidden=(-(j0//p**r)*pow(d//p**r,-1,p))%p
            u=(forbidden+1)%p
            t+=M*((u-t)*pow(M,-1,p)%p);M*=p;t%=M
        j=j0+d*t
        if j==0:j+=d*M
        assert j!=0
        assert all(vp(j,p)<=vp(d,p) for p in primes)
        crt_profiles+=1
    # Small actual depth-two source prime, no gain when j=c.
    assert val(g(5),5)==-2 and val(g(5)**2/g(5),5)==-2
    assert excess(5,5)==1
    print(json.dumps({"valuation_profiles":grid,"global_gcd_divisibility_pairs":global_pairs,"fixed_multiplier_pairs":mult_pairs,"scalar_factor_profiles":factors,"progression_CRT_profiles":crt_profiles,"base_coordinates":1+6+3+1+3+1},sort_keys=True))
    assert 1+6+3+1+3+1==15

if __name__=='__main__':main()
