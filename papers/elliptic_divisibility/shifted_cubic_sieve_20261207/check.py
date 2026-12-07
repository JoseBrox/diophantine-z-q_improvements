#!/usr/bin/env python3
"""Exact finite checks for the shifted cubic sieve; no analytic premises checked."""
from fractions import Fraction as Q
from math import factorial, gcd, prod

P = (2, 3, 7, 17, 67, 113, 233)
K = prod(P)**8
T = (1224 * (67**2 + 1))**2
M = factorial(466)

def v(x,p):
    x=Q(x)
    assert x
    def vp(n):
        n=abs(n)
        e=0
        while n%p==0:
            e+=1
            n//=p
        return e
    return vp(x.numerator)-vp(x.denominator)

def scalar(X):
    beta=1632*X**2+2477
    return T*beta*(beta-1)/((beta-2401)*(32*beta+343))

def rho(q):
    return Q(49,81)*102**2*67**3*7*q/(1+7*q)**2

def contacts(X,sgn,l):
    return [1+K*(i+sgn*X) for i in range(1,l+1)]

q0=scalar(Q(0))
r0=rho(q0)
assert tuple(v(q0,p) for p in P)==(8,4,0,2,0,0,0)
assert tuple(v(r0,p) for p in P)==(10,2,3,4,3,0,0)
assert all(v(1+7*q0,p)==0 for p in P)
assert v(r0/(7*2**10)-1,2)>=3
for p in P:
    h=3 if p==2 else 2
    assert 2*v(M,p)>=h
    assert v(1632,p)+2*v(M,p)-max(v(z,p) for z in (2477,2476,76,32*2477+343))>=h
    assert v(K,p)>=h
for x in (-M-1,-1,0,1,M+5,3*M-4):
    a=x%M
    assert 0<=a<M and (x-a)%M==0
    assert x-a+a==x

# Test actual scalar and marker residues on nonzero multiples too.
nc=0
for X in (Q(0),Q(M),Q(-M)):
    sgn=1 if X>=0 else -1
    for m in (1,2,3):
        l=3*m+(3*m%2==0)
        q=scalar(X)*(1+X*X)*prod(contacts(X,sgn,l))
        R=rho(q)
        assert q>1 and 0<R<Q(1,167)
        assert tuple(v(R,p) for p in P)==(10,2,3,4,3,0,0)
        assert v(R/(7*2**10)-1,2)>=3
        H=3**30
        for j in range(11):
            a=32764985881+j*46445488147
            b=4885738625+j*46445488147
            assert v(1-R/7*Q(a,H)**2,113)==1
            assert v(1+R/7*Q(b,H)**2,233)==1
            assert v(1-R/7*Q(a,H)**2,233)==0
            assert v(1+R/7*Q(b,H)**2,113)==0
            nc+=4

np=nt=nr=0
for p in (19,23,29,31,37,41,43,47,53,59,61,71,73,79,83,89,97):
    if (K*T*1632*32)%p==0:
        continue
    for e in (1,2,3):
        for a in (0,1,-7):
            X=Q(1,p**e)-a
            U=X.numerator**2+X.denominator**2
            assert gcd(U,X.denominator)==1
            assert v(1+X**2,p)==-2*e
            assert v(scalar(X),p)==0
            for m in (1,2,3):
                l=3*m+(3*m%2==0)
                for sgn in (-1,1):
                    L=contacts(X,sgn,l)
                    q=scalar(X)*(1+X**2)*prod(L)
                    assert v(q,p)==-(2+l)*e
                    assert v(rho(q),p)==(2+l)*e
                    np+=1
                    for i in range(1,3*m+1,3):
                        u=sgn*X+i+1+Q(1,K)
                        assert prod(L[i-1:i+2])==K**3*(u**3-u)
                        D=[sgn*K*X.numerator+(1+K*j)*X.denominator for j in range(i,i+3)]
                        assert prod(L[i-1:i+2])*X.denominator**4==X.denominator*prod(D)
                        nt+=1

for sgn in (-1,1):
    for i in range(1,11):
        X=-sgn*Q(1+K*i,K)
        tau=1+X**2
        beta=1632*tau+845
        assert all(t>0 for t in (tau,beta,beta-1,beta-2401,32*beta+343))
        nr+=5

C=Q(21,8)
assert 2*C/(3*2)==Q(7,8)
assert 2*C/(27*2)==Q(7,72)
assert Q(1,4)+2*(C+1)/(2*5)==Q(39,40)<1
assert Q(932,2)==466
print(f'PASS: fixed shift and scalar margins; {nc} marker checks, {np} polar examples, {nt} cubic identities, {nr} nonzero resultant evaluations')
