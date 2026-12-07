#!/usr/bin/env python3
"""Finite exact checks for the contact-window/direct-native 16-variable theorem.
No dependencies beyond Python 3; no external arithmetic premises are tested.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod, isqrt

J = [1,0,1,0,1]; JP = [9,0,1,0,1]
Q = [1,0,2]; C = [1,-6,13,-6,1]
polys = (J,JP,Q,C)

def trim(a):
    while a and not a[-1]: a.pop()
    return a

def rem(a,b,p):
    a=trim([x%p for x in a]); b=trim([x%p for x in b])
    while a and len(a)>=len(b):
        k=len(a)-len(b); c=a[-1]*pow(b[-1],-1,p)%p
        for i,x in enumerate(b): a[i+k]=(a[i+k]-c*x)%p
        trim(a)
    return a

def mul(a,b,p):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return trim(c)

def coprime(a,b,p):
    while b: a,b=b,rem(a,b,p)
    return len(a)==1

def tau_rem(h,p):
    g=[1]
    for i in range(466): g=rem(mul(g,[-i,1],p),h,p)
    q=rem(mul(g,g,p),h,p)
    if not q: return [1]
    q[0]=(q[0]+1)%p
    return trim(q)

assert all(coprime(a,b,101) for a,b in combinations(polys,2))
assert all(coprime(a,tau_rem(a,101),101) for a in polys)
print('pairwise resultant certificates: 10 (mod 101)')

def vi(n,p):
    n=abs(n); assert n
    if p==2: return (n & -n).bit_length()-1
    e=0
    while n%p==0: n//=p; e+=1
    return e

def s_menu(K):
    ans=[]
    for r in (1,3,5,7):
        s=r
        while gcd(s,K)!=1: s+=8
        ans.append(s)
    return ans

def factors(a,b,m):
    j=a**4+a*a*b*b+b**4
    q=b*b+2*a*a
    c=q*b*b+prod(a-i*b for i in range(4))
    g=prod(a-i*b for i in range(466))
    f=g*prod(a-i*b for i in range(466,m))
    return j,j+8*b**4,q,c,g*g+b**932,f

def rn(ff,K,s,i):
    j,jp,q,c,A,f=ff
    return 2**(2+i)*K*s*j*jp*q**(1-i)*c*A*f

S_cases=((2,),(2,3,7),(2,5,11,67),(2,193,337))
intchecks=depthchecks=0
for m in (466,470,500):
    for S in S_cases:
        K=prod(p for p in S if p!=2); menu=s_menu(K)
        assert {s%8 for s in menu}=={1,3,5,7}
        assert all(gcd(s,K)==1 for s in menu)
        for a in (*range(-24,0),*range(m,m+24)):
            ff=factors(a,1,m)
            assert all(x>0 for x in ff)
            d=vi(ff[-1],2)
            i=d%2
            R0=rn(ff,K,1,i); v=vi(R0,2)
            assert v>=2 and v%2==0
            s=next(s for s in menu if (R0>>v)*s%8==7)
            R=rn(ff,K,s,i)
            assert vi(R,2)==v and (R>>v)%8==7 and R>0
            intchecks+=1
        for p in S:
            for e in range(1,7):
                b=p**e
                for a in (-7,-3,-1,1,2,3,7,11):
                    if a%p==0: continue
                    ff=factors(a,b,m)
                    for i in (0,1):
                        deg=946+m-2*i
                        for s in menu:
                            val=vi(rn(ff,K,s,i),p)-deg*e
                            expect=(3 if p==2 else 1)-deg*e
                            assert val==expect and val%2 and val<-(12 if p==2 else 0)
                            depthchecks+=1
print('integer preparations:',intchecks,'fixed-prime depth profiles:',depthchecks)

# Verify isolation at actual exterior numerator primes.  An exterior prime
# must exceed m, avoid all pairwise resultants and avoid all contact collisions.
def ev(h,x,p):
    y=0
    for a in reversed(h): y=(y*x+a)%p
    return y

def tau(x,p):
    g=1
    for i in range(466): g=g*(x-i)%p
    return (g*g+1)%p

def isprime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def outside(p,m):
    if p<=m or not isprime(p): return False
    if not all(coprime(a,b,p) for a,b in combinations(polys,2)): return False
    if not all(coprime(a,tau_rem(a,p),p) for a in polys): return False
    return all(all(ev(h,i,p) for h in polys) and tau(i,p) for i in range(m))

supportchecks=[0]*5
m=470
for p in range(1009,8000,2):
    if not outside(p,m): continue
    roots=[next((r for r in range(p) if ev(h,r,p)==0),None) for h in (J,JP,C)]
    roots.append(next((r for r in range(p) if tau(r,p)==0),None))
    roots.append(m-1)
    for k,r in enumerate(roots):
        if r is None or supportchecks[k]>=32: continue
        for b in (3,5):
            a=(r*b)%p+p
            while gcd(a,b)!=1: a+=p
            ff=factors(a,b,m)
            pos=(0,1,3,4,5)[k]
            assert all(z!=0 for z in ff)
            assert ff[pos]%p==0 and all(z%p for j,z in enumerate(ff) if j!=pos)
            for i in (0,1):
                assert vi(rn(ff,1,1,i),p)==vi(ff[pos],p)
                supportchecks[k]+=1
    if min(supportchecks)>=32: break
assert min(supportchecks)>=32,supportchecks
print('exterior support profiles (J,J+8,C,A,window):',supportchecks)

profiles=0
for D in (1,3,17):
    t=4*D+15
    for delta in (0,12):
        for mu in range(-39,40,2):
            centers=(0,t*mu//2,2*D*mu,-mu//2)
            grid=sorted({c+i for c in centers for i in range(-4,5)})
            for u in grid:
                for w in grid:
                    vb=delta+mu+2*(min(0,2*u-t*mu)+min(0,2*w-t*mu)+min(0,mu+2*(w-u)))
                    assert vb%2
                    if mu<-delta: assert vb<0
                    if delta==0 and mu>0 and vb>0: assert u>2*D*mu and w>2*D*mu
                    profiles+=1
print('direct-native signed valuation profiles:',profiles)

# Exact rational points in the real target neighborhoods (not actual EC
# multiples).  Recurrence, not these fixtures, gives actual EC witnesses.
realchecks=0
for R in (28,112,448,7*2**20,10**18+7):
    for gj in (10,100):
        h=10**30
        gc=gj*gj*F(isqrt(R*h*h)+1,h)
        u=F(1,gj); w=gj/gc; z=w/u
        t=19
        L1=1-F(1,R**t)*u*u
        L2=1-F(1,R**t)*w*w
        L3=1-R*z*z
        d=4096*R*L1*L1*L2*L2*L3*L3
        assert 0<d<1 and L1*L2*L3!=0
        realchecks+=1
print('real rational neighborhood checks:',realchecks)
print('PASS: exact finite checks; no global definition or external premise certified')
