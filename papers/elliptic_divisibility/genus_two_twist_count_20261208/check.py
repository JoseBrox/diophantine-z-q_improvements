#!/usr/bin/env python3
"""Independent exact checks of the new counting arguments (not a proof of UML)."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, prod, isqrt

A = 2401
B = 2268945 * 2**20
pairs = [(A,B), (A-1,B), (32*A+343,32*B)]
assert all(a > 0 and b > 0 for a,b in pairs)
for (a,b),(c,e) in combinations(pairs,2):
    assert a*e-b*c != 0
L = prod(b for a,b in pairs)
M = prod(a for a,b in pairs)
# Monic split cubics for the two elliptic quotients of the even sextic.
roots1 = [-Q(L*a,b) for a,b in pairs]
roots2 = [-Q(M*b,a) for a,b in pairs]
assert all(r.denominator == 1 for r in roots1+roots2)
assert len(set(roots1)) == len(set(roots2)) == 3

def val(n,p):
    assert n != 0
    n=abs(n); v=0
    while n%p == 0:
        v+=1; n//=p
    return v

def vq(q,p):
    return val(q.numerator,p)-val(q.denominator,p)

bad = 2*prod(a*b for a,b in pairs)*prod(abs(a*e-b*c) for (a,b),(c,e) in combinations(pairs,2))
primes = [p for p in range(3,180) if all(p%q for q in range(2,int(p**0.5)+1)) and bad%p]
profiles = maps = 0
for n in range(-18,19):
    for b in range(1,15):
        if gcd(n,b)!=1: continue
        x=Q(n,b); rs=[a+c*x*x for a,c in pairs]; f=prod(rs)
        # Check the two quotient cubic identities using squared ordinates,
        # valid for any twist d because d*y^2=f.
        for d in (1,2,7,193):
            u=x*x; y2=f/d
            # coordinates U=d*L*u,V=d^2*L*y
            assert d**4*L*L*y2 == prod(d*L*u-d*r for r in roots1)
            if x:
                t=1/u; w2=y2/x**6
                assert d**4*M*M*w2 == prod(d*M*t-d*r for r in roots2)
            maps+=1
        for p in primes:
            vs=[vq(r,p) for r in rs]
            if b%p==0: assert vs==[-2*val(b,p)]*3
            else: assert all(v>=0 for v in vs) and sum(v>0 for v in vs)<=1
            if vq(f,p)%2:
                assert sum(v>0 and v%2==1 for v in vs)==1
                mu=next(v for v in vs if v>0)
                for k in (32,1024,1048576): assert k*mu+1>=k+1
            profiles+=1

def sf(n):
    assert n
    s=-1 if n<0 else 1; n=abs(n); p=2
    while p*p<=n:
        if n%p==0:
            v=val(n,p); n//=p**v
            if v%2: s*=p
        p+=1
    return s*n

windows=0
for m in (466,468,600,1000):
    groups=[tuple((h+i)%m for i in range(6)) for h in range(m)]
    multiplicity=[0]*m
    for g in groups:
        assert len(set(g))==6
        for h in g: multiplicity[h]+=1
    assert multiplicity==[6]*m
    for a,b in ((1,2),(-1,3),(1002,7),(997,999),(9991,5)):
        assert gcd(a,b)==1 and b>1
        ns=[a-h*b for h in range(m)]
        assert all(ns)
        ds=[sf(v) for v in ns]
        scores=[prod(abs(ds[h]) for h in g) for g in groups]
        assert min(scores)**m <= prod(abs(d) for d in ds)**6
        # All six-root sextics have square denominator b^6; compare the
        # signed squareclass via individual numerator factorizations.
        for g in groups:
            n=prod(ns[h] for h in g)
            d=1
            for h in g:
                d=d*ds[h]//gcd(abs(d),abs(ds[h]))**2
            # Multiplication of signed squarefree representatives by gcd
            # cancellation retains the squareclass and gives |d|<=score.
            assert abs(d)<=prod(abs(ds[h]) for h in g)
            q=Q(n,d*b**6)
            assert q>0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
            windows+=1
for a in (6,7,8,9,10,11,21):
    k=2**(a-1); new=Q(56,5*(k+1)); old=Q(224,15*k)
    assert new<old
assert Q(56,5*(2**10+1))==Q(56,5125)
assert Q(56,5*(2**20+1))==Q(56,5242885)
assert Q(6*21*932,16)==Q(14679,2)
print(f'PASS: {maps} elliptic quotient profiles, {profiles} scalar prime profiles, {windows} cyclic-window profiles; exact exponents')
