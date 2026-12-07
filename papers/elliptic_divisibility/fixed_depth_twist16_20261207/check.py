#!/usr/bin/env python3
"""Independent exact checks of the simultaneous fixed-place/twist detector.

These checks are finite; the universal depth and counting proofs are in README.
No external dependencies. Run with python3 -B check.py.
"""
from fractions import Fraction as F
from math import gcd, prod

# Small-degree polynomials, ascending coefficient lists.
J = [1, 0, 1, 0, 1]
JP = [9, 0, 1, 0, 1]
Q = [1, 0, 2]
C = [1, -6, 13, -6, 1]


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def mul(a, b, p):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % p
    return trim(c)


def rem(a, b, p):
    a = trim([x % p for x in a])
    b = trim([x % p for x in b])
    inv = pow(b[-1], -1, p)
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        t = a[-1] * inv % p
        for i, x in enumerate(b):
            a[i+k] = (a[i+k] - t*x) % p
        trim(a)
    return a


def gcdpoly(a, b, p):
    while b:
        a, b = b, rem(a, b, p)
    inv = pow(a[-1], -1, p)
    return [x * inv % p for x in a]


def tau_mod(h, p):
    g = [1]
    for i in range(466):
        g = rem(mul(g, [-i, 1], p), h, p)
    g = rem(mul(g, g, p), h, p)
    if not g:
        return [1]
    g[0] = (g[0]+1) % p
    return trim(g)

# A single good modular reduction proves that each relevant rational resultant
# is nonzero (all leading coefficients are units at this prime).
for p in (101, 103, 107, 109, 127, 1009):
    if (all(gcdpoly(J, h, p) == [1] for h in (JP, Q, C))
        and all(gcdpoly(h, tau_mod(h, p), p) == [1] for h in (J, JP, Q, C))):
        print('resultant nonvanishing certificate prime:', p)
        break
else:
    raise AssertionError('no certificate')


def vint(a,p):
    a=abs(a)
    assert a
    if p==2:
        return (a & -a).bit_length()-1
    if a%p: return 0
    lo,hi=1,2
    while a%p**hi==0: lo,hi=hi,hi*2
    while hi-lo>1:
        mid=(lo+hi)//2
        if a%p**mid==0: lo=mid
        else: hi=mid
    return lo


def v(z,p):
    z=F(z)
    return vint(z.numerator,p)-vint(z.denominator,p)


def unit(z, p, modulus):
    z = F(z) / F(p)**v(z,p)
    return z.numerator * pow(z.denominator, -1, modulus) % modulus


def kappa_for(S):
    K = prod(p for p in S if p != 2)
    s = 1
    while K*s % 8 != 7 or gcd(s, K) != 1:
        s += 2
    return K*s


def factors(x):
    x = F(x)
    j = x**4+x*x+1
    q = 1+2*x*x
    c = q+x*(x-1)*(x-2)*(x-3)
    # Compute tau with integer numerator and denominator, independently of
    # the modular gcd routine.
    a,b = x.numerator,x.denominator
    N = prod(a-i*b for i in range(466))
    b932 = b**932
    tau = F(N*N+b932,b932)
    return j,j+8,q,c,tau


def normalize(x,K):
    ff = factors(x)
    R = 4*K*prod(ff)
    assert R != 0
    H = R/(R*R+26*R+1)
    return ff,R,H

S_cases = [(2,), (2,3,7), (2,5,11,67), (2,193,337)]
integer_checks = 0
for S in S_cases:
    K = kappa_for(S)
    assert K % 8 == 7
    assert all(v(K,p)==1 for p in S if p!=2)
    # R mod 32 and positivity can be checked without constructing huge tau.
    for x in range(-512,513):
        j=x**4+x*x+1; q=1+2*x*x; c=q+x*(x-1)*(x-2)*(x-3)
        assert j>0 and q>0 and c>0
        assert prod(x-i for i in range(4))%8==0
        assert 4*K*j*(j+8)*q*c % 32 == 28  # tau=1 mod 8
        integer_checks += 1
    for x in (-467,-2,-1,466,467):
        ff,R,H=normalize(x,K)
        assert R > 4096
        assert 0 < 4096*H/(1+H)**2 < 1
        assert v(H,2)==2 and unit(H,2,8)==7
        B_lim=4096*H/(1+H)**2
        assert v(B_lim,2)==14 and unit(B_lim,2,8)==7
print('integer normalization profiles:',integer_checks)

# Negative valuation at each fixed prime, including the dyadic depth-one
# boundary; compare with exact fractions rather than the leading-term formula.
depth_checks=0
for S in S_cases:
    K=kappa_for(S)
    for p in S:
        for e in range(1,9):
            for a in (-7,-3,-1,1,2,3,7,11):
                if a%p==0: continue
                b=p**e
                # Unreduced numerator/denominator: exact homogeneous evaluation
                # without a large rational gcd.
                j=a**4+a*a*b*b+b**4
                jp=j+8*b**4
                q=b*b+2*a*a
                c=q*b*b+prod(a-i*b for i in range(4))
                b932=b**932
                G=prod(a-i*b for i in range(466))
                rn=4*K*j*jp*q*c*(G*G+b932)
                rd=b**946
                hn=rn*rd; hd=rn*rn+26*rn*rd+rd*rd
                expect=(3 if p==2 else 1)-946*e
                assert vint(rn,p)-vint(rd,p)==expect
                assert vint(hn,p)-vint(hd,p)==-expect and (-expect)%2==1
                assert -expect>=943*e and -expect>(12 if p==2 else 0)
                depth_checks+=1
print('exact denominator profiles:',depth_checks)

# Test local extraction on valuation profiles, without constructing powers
# H^t.  Odd mu ensures no cancellation in either factor of W.
profiles=0
for D in (1,3,17):
    t=4*D+15
    for delta in (0,12):
        for mu in range(1,42,2):
            if mu<=delta: continue
            # Test around all possible boundary values.
            centers=(0, (t*mu)//2, ((2*t-1)*mu-delta)//4, 2*D*mu)
            grid=sorted({c+i for c in centers for i in range(-5,6)})
            for u in grid:
                for w in grid:
                    wv=min(0,2*u-t*mu)+min(0,2*w-t*mu)
                    inv=-mu-wv
                    if inv<0:
                        vb=delta-mu-2*inv
                        if vb>0:
                            assert u>2*D*mu and w>2*D*mu
                    elif inv>0:
                        assert delta-mu<0
                    # inv=0: possible cancellation only raises the valuation
                    # of the sum, so v(B) <= delta-mu < 0 regardless.
                    profiles+=1
print('local extraction profiles:',profiles)

# Exact twist map identity: V^2=U(U^2+U+1); after quadratic twisting,
# V_d^2=U_d(U_d^2+dU_d+d^2). No factorization of large values is needed.
for a in range(-50,51):
    for b in range(1,51):
        if gcd(a,b)!=1: continue
        x=F(a,b); j=x**4+x*x+1; u=x*x
        assert x*x*j==u*(u*u+u+1)
        assert gcd(a**4+a*a*b*b+b**4,b)==1
        # Any d is allowed in the algebraic identity; if j=d*s^2,
        # the expression d^3*x^2*j is the square (d^2*x*s)^2.
        for d in (1,2,3,6,35):
            ud=d*u
            assert d**3*x*x*j==ud*(ud*ud+d*ud+d*d)
print('PASS: finite normalization, local and twist identities; no global exactness inferred')
