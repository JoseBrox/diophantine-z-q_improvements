#!/usr/bin/env python3
"""Independent exact cubic amplifier, zero-terminal obstruction and degree ledger.
Finite checks do not replace the arithmetic proofs in cubic_and_transfers.md.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

def val(n,p):
    assert n
    s=0
    while n%p==0:
        n//=p
        s+=1
    return s

def g(x):
    return 21952*x*x+307950*x+1080001

def main():
    assert (val(21952,2),val(307950,2),val(21952,7),val(307950,7))==(6,1,3,0)
    for e in range(1,101):
        for a,b in [(6-4*e,1-2*e),(3-4*e,-2*e)]:
            assert a!=b and min(a,b)<0
    for p in (2,3,5,7,11,43,67,71):
        for d in range(1,8):
            assert g(F(1,p**d)**2).denominator>1
    for b in (F(0),F(1),-F(343,32)):
        assert g((b-2401)/343) in (-1,1)
    for n,t,z in product(range(-4,5),repeat=3):
        assert (t+1)**2-2*n*z*(t+1)+z*z-1==(t-n*z+1)**2-(n*n-1)*z*z-1
    assert F(72,37)<2 and F(24,25)<1 and F(24,13)<2
    # Exact obstruction at a fully BB-prepared rational input.
    b=F(2160,5041)
    assert 0<b<1 and b==15*F(12,71)**2 and 1-b==F(43*67,71**2)
    assert val(b.numerator,2)-val(b.denominator,2)==4 and 15%8==7
    P=[3,5,43,67]
    A=[]
    for i,p in enumerate(P):
        row=[int(pow(q,(p-1)//2,p)==p-1) if p!=q else 0 for q in P]
        row[i]=sum(row)%2
        A.append(row)
    assert A==[[1,1,0,0],[1,1,1,1],[1,1,0,0],[1,1,1,1]]
    y=[int(p%4==3) for p in P]
    z=[int(p%8 in (3,5)) for p in P]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))%2
    for u in [(0,0,1,1),(1,1,0,0)]:
        assert not any(all(dot(A[i],u)==y[i]*v[i] and dot(A[i],v)==(y[i]*v[i]^z[i]*u[i])
                           for i in range(4)) for v in product((0,1),repeat=4))
    # Shifted reciprocal gate clearing: independent rational identities.
    for P0,Q,L,a,b0 in product(range(1,4),repeat=5):
        c=F(P0,Q);u=1/c;J=a*a-2*b0*b0
        if J==0:continue
        theta=F(2*a*L,J); K=Q*J+P0*L*2*a
        if K==0:continue
        assert 7*u/(u+theta)**2==F(7*P0*Q*J*J,K*K)
    assert 1+128*(1+496+1878)==304001
    print('PASS: cubic identity, integrality valuations, exact descent obstruction, reciprocal normalization and degree ceiling')

if __name__=='__main__':
    main()
