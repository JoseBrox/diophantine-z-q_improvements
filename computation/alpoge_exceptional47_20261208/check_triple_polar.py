#!/usr/bin/env python3
"""Check exact margin and finite relaxed degree profiles for triple polar lemma."""
from fractions import Fraction as F
from itertools import product
eps=F(1,10000);gamma=F(17,50)
assert gamma*(3-F(1,100))-1 == F(83,5000)
assert F(347,200)-F(13,4)*gamma-F(3,4)*eps*(1+4*gamma)==F(629823,1000000)
# The proof uses inequalities on d_i and l_i. A finite relaxation
# checks the case split using minimal possible deficits in each case.
count=0
for n in range(1,9):
    profiles=[(e,a,b,c) for e in range(n+1) for a in range(e+1)
              for b in range(a+1) for c in range(b+1)]
    for (e,a,b,c),(E,A,B,C) in product(profiles,repeat=2):
        # lower bounds for p_i-3d_i = d_i-e_i-a_i-b_i-c_i+2l_i
        d,D=e,E
        if E: d=max(d,e+a+c)
        if e: D=max(D,E+A+C)
        if B: d=max(d,2*n+a+c)
        if b: D=max(D,2*n+A+C)
        if b and not E:
            d=max(d,e+min(F(a+b+c,3),a))
        if B and not e:
            D=max(D,E+min(F(A+B+C,3),A))
        L=d-e-a-b-c
        R=D-E-A-B-C
        if E: L=max(L,n-e-a-b-c)
        if e: R=max(R,n-E-A-B-C)
        assert L+R>=0, (n,(e,a,b,c),(E,A,B,C),L,R)
        count+=1
# leading coefficient identities: A,B are ±i; their ratio is a real sign.
for sign in (-1,1):
    # normalize w01=1, B=sign*A. severe m=1 gives w10=1/(2sign);
    # strong H requires w10=sign, impossible.
    assert F(1,2*sign)!=sign
    # m=k=2: w20=w02=1, w11=3/(2sign);
    # full equation requires 1=(A/B)*w11/2, whose RHS is 3/4.
    assert F(1,1)!=F(1,sign)*F(3,2*sign)/2
print("PASS",count,"finite relaxed cancellation profiles; exact margins and leading coefficients")
