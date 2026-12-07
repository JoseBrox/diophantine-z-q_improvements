#!/usr/bin/env python3
"""Check fixed arithmetic data for scalar odd-mass extraction, not the analytic premises."""
from fractions import Fraction as Q
from math import factorial, prod, gcd

P = (2, 3, 7, 17, 67, 113, 233)
K = prod(P)**8
T = (1224 * (67**2 + 1))**2

def v(x, p):
    x = Q(x)
    assert x
    def vp(n):
        n = abs(n)
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        return e
    return vp(x.numerator) - vp(x.denominator)

def G(x):
    return prod(x-i for i in range(466))

def old_q(X):
    beta = 1632*X**2+2477
    return Q(T*beta*(beta-1), (beta-2401)*(32*beta+343))

def rho(q):
    return Q(49,81)*102**2*67**3 * 7*q/(1+7*q)**2

q0 = old_q(0)
r0 = rho(q0)
assert tuple(v(q0,p) for p in P) == (8,4,0,2,0,0,0)
assert all(v(1+7*q0,p)==0 for p in P)
assert tuple(v(r0,p) for p in P)==(10,2,3,4,3,0,0)
assert v(r0/7/Q(2)**10-1,2)>=3
for p in P:
    assert v(Q(factorial(466)),p)>=2
    beta0=2477
    vals=[v(Q(a),p) for a in (beta0,beta0-1,beta0-2401,32*beta0+343)]
    assert v(Q(1632),p)+2*v(Q(factorial(466)),p)-max(vals)>= (3 if p==2 else 2)
    assert 2*v(Q(factorial(466)),p)>= (3 if p==2 else 2)
    assert v(Q(K),p)>=8

H=3**30
step=67*113**2*233**2
assert step==46445488147
for l in range(11):
    m1=32764985881+l*step
    m2=4885738625+l*step
    assert 0<m1<H and 0<m2<H
    assert m1%67==m2%67==1
    assert v(1-r0/7*Q(m1,H)**2,113)==1
    assert v(1+r0/7*Q(m2,H)**2,233)==1
    assert v(1-r0/7*Q(m1,H)**2,233)==0
    assert v(1+r0/7*Q(m2,H)**2,113)==0

resultants=0
for sign in (-1,1):
    for i in range(1,6):
        a=-sign*(1+K*i)
        b=K
        assert gcd(a,b)==1
        numG=prod(a-j*b for j in range(466))
        denG=b**466
        A=numG**2+denG**2
        B=1632*numG**2+2477*denG**2
        factors=(A,B,B-denG**2,B-2401*denG**2,32*B+343*denG**2)
        assert all(t>0 for t in factors)
        resultants+=len(factors)
        assert all(gcd(1+K*i,K)==1 for i in range(1,6))

cases=0
for p in (19,23,29,31,37,41,43,47,53,59,61,71,73,79,83,89,97):
    if K*T%p==0:
        continue
    for e in (1,2,3):
        x=Q(1,p**e)
        X=G(x)
        tau=1+X*X
        q=old_q(X)
        assert v(q,p)==0
        assert v(tau,p)==-932*e
        for sign in (-1,1):
            h=tau*prod(1+K*(i+sign*x) for i in range(1,6))
            assert v(q*h,p)==-937*e
            if e%2:
                assert v(rho(q*h),p)==937*e
            cases+=1
print(f'PASS: fixed scalar residues, 44 marker valuations, {resultants} nonzero contact resultants, and {cases} polar examples')
