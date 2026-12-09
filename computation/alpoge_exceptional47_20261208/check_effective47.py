#!/usr/bin/env python3
"""Exact arithmetic checks, not a proof of the conjectural height statements."""
from fractions import Fraction as F
eps=F(1,10000)
a=F(8,5)+F(4,5)*eps
b=F(84,5)*eps
gamma=(1+b)/(4-a-4*b)
assert gamma==F(12521,29915)
margin=F(347,200)-(F(5,2)+a/4)*gamma-(F(3,4)*eps+b/4)*(1+4*gamma)
assert margin==F(622071003,1196600000)
assert all(ell+1>=F(5,4)*ell for ell in range(1,5))
g=F(51,100)
assert 2*g-1-g/100==F(149,10000)
assert F(347,200)-F(13,4)*g-F(3,4)*eps*(1+4*g)==F(9659,125000)
assert F(347,200)-F(13,16)==F(369,400)
for R in (F(1,41),F(-2,3),F(7),F(23,19)):
    for t in (F(0),F(1),F(3,7)):
        D=t*t-R
        if not D: continue
        U,V,W,P,Q,p=0,1,D,-1/R,-D*D/R,D/R
        assert V*W==t*t-R and U*U-V*V==R*P and U*U-W*W==R*Q and P*Q==p*p
for b in (F(1,41),F(7,16),F(119,1000)):
    for v in (F(0),F(1),F(3,7),F(-5,11)):
        e=(v*v-b)/(v*v+b)
        aa=2*v/(v*v+b)
        assert e*e+b*aa*aa==1
print("PASS: effective47 margins", gamma, margin, "; one-pencil margin, alternative pole identities and merger counterexample")
