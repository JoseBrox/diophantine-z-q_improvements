#!/usr/bin/env python3
"""Actual E_r points refuting the local parity extraction in Carbon's 86 base."""
from fractions import Fraction as Q
from math import isqrt

p = 29
C = 193**20
P = (Q(9,4), Q(-21,8))

def add(P, R):
    if P is None:
        return R
    if R is None:
        return P
    x,y = P
    u,v = R
    if x == u and y == -v:
        return None
    m = (v-y)/(u-x) if x != u else (3*x*x-2)/(2*y)
    t = m*m-x-u
    return t, m*(x-t)-y

def mul(n,P):
    R = None
    while n:
        if n&1:
            R=add(R,P)
        P=add(P,P)
        n//=2
    return R

def val(x):
    x=Q(x)
    if not x:
        return float('inf')
    a,b=abs(x.numerator),x.denominator
    k=0
    while a%p==0:
        k+=1
        a//=p
    while b%p==0:
        k-=1
        b//=p
    return k

x,y=mul(17,P)
assert y*y == x*x*x-2*x
a,b=isqrt(x.numerator),isqrt(x.denominator)
assert a*a == x.numerator and b*b == x.denominator
g=Q(a,b)
z=Q(1,C*C) # Since W_c=W_j, formal-parameter ratio is 1.
i=10133
w=i*g*z
assert val(g)==val(w)==-1 and val(i*i+1)==3
terms=[w*z*z,w**3/g**2,w*w/g**4]
assert [val(t) for t in terms]==[-1,-1,2]
assert val(sum(terms))==2 and val(1+sum(terms))==0
print("PASS: actual diagonal point [17]P, odd scalar weight, parity collision")
