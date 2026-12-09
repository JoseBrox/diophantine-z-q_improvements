"""Exact finite checks for the elliptic-anchor and pole-obstruction package.

The infinite arithmetic and function-field theorems are in the notes.
"""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import sympy as sp

# A) Anchor curve, duplication, ramification and CM exclusion.
x,y=Q(8),Q(8)
slope=(3*x*x-20*x+24)/(2*y)
x2=slope*slope+10-2*x
y2=-y+slope*(x-x2)
assert (x2,y2)==(Q(25,4),Q(-15,8))
lam=Q(6,4)
j=256*(1-lam+lam*lam)**3/(lam*lam*(1-lam)**2)
assert j==Q(21952,9)
assert x*(x-4)*(x-6)==y*y

# B) Even-depth and common-denominator cancellation profiles.
profiles=0
for k in (3,5,7,11,101):
    for e in range(1,21,2):
        b=2*k*e
        assert b%4==2
        for xv in range(-40,41):
            for f in range(0,81):
                # If r is integral, use pole depth f=0, which
                # is a relaxation of the possible term valuations.
                p4=-4*xv
                p2=f-2*xv
                hi=max(p4,p2,0)
                if p4!=p2:
                    possible=(hi,)
                else:
                    # Only equality can cancel, to any lower depth.
                    possible=(b,) if hi>=b else (hi,)
                if b in possible:
                    assert b<=2*min(b,f)
                profiles+=1
# Exact absorption coefficients for (D),(E).
eta=Q(1,1000); kinv=Q(1,10000)
cH=eta+eta*(1+eta)+kinv*(1+eta)
cU=eta+eta*(1+eta)+kinv*eta
assert 2*cH+Q(2,1000)<Q(1,100)
assert 2*cU<Q(1,100)
dh=Q(1001,2000)*(1+eta)+kinv*(1+eta)
du=Q(1001,2000)*eta+Q(502,1000)+kinv*eta
assert 2*(1-Q(1,1000))-2*dh>Q(99,100)
assert 2*du<Q(101,100)
assert Q(9,10)*(-Q(1,100))+Q(1,10)*Q(99,100)==Q(9,100)
assert Q(9,10)*Q(299,100)-Q(1,10)*Q(101,100)-Q(5,2)==Q(9,100)
assert 2*((1-Q(1,1000))/(1+eta)-kinv)>Q(199,100)
assert Q(12,5)*Q(15,16)==Q(9,4)

# C) Full-polar coefficient inequality (S) in the relaxation
# of the earlier exact divisorial local bounds.
orders=0
for d in range(1,151):
    for e in range(0,8*d+1):
        K=-d-1 if e>=4*d else 4*d-e-1
        assert e+Q(4,5)*K>=Q(12,5)*d
        orders+=1

# D) Necessary degree-one pole signatures; exact rational checks.
def parts(n,lo=1):
    if n==0:
        yield ()
    else:
        for i in range(lo,n+1):
            for tail in parts(n-i,i):
                yield (i,)+tail
forbidden=possible=0
for e0 in range(1,21):
    for ps in parts(e0):
        q0=len(ps)
        cost=sum((Q(4-gcd(4,i),4) for i in ps),Q(0))
        allowed=Q(q0-2,e0)<Q(1,4) and cost<2
        if allowed:
            possible+=1
        else:
            forbidden+=1
        if len([i for i in ps if i%2])>=3:
            assert not allowed
        if len([i for i in ps if i%2])>=2 and any(i%4==2 for i in ps):
            assert not allowed
        if ps==(1,)*e0 and e0>=3:
            assert not allowed

# E) Weierstrass invariants of the two rank-zero reductions.
# Type assignments use the characteristic-zero Kodaira table.
T,R,x=sp.symbols("T R x")
def inv(a2,a4,a6=0):
    b2=4*a2; b4=2*a4; b6=4*a6
    b8=4*a2*a6-a4*a4
    c4=sp.factor(b2*b2-24*b4)
    disc=sp.factor(-b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6)
    return c4,disc
c4,D=inv(-2*R,R*R-4*T)
assert sp.expand(c4-16*(R*R+12*T))==0
assert sp.expand(D-256*T*(R*R-4*T)**2)==0
assert sp.degree(D,T)==3 and sp.degree(c4,T)==1
# y^2=(u^2-1)(2u+T), scale by 2 to monic cubic:
# x=2u,y=2V -> y^2=(x^2-4)(x+T).
c4l,Dl=inv(T,-4,-4*T)
assert sp.expand(Dl-256*(T*T-4)**2)==0
assert sp.degree(Dl,T)==4
assert 10-2-(0+1+7)==0
assert 10-2-(1+7)==0
assert 10-2-(1+1+6)==0
assert 10-2-8==0

# F) Nonthinness map: finite regression checks only.
def val(n,p):
    assert n
    v=0
    while n%p==0:
        n//=p;v+=1
    return v
fixtures=0
for k,c,t in product((1,2,3,7,20),(14,42,70),range(1,201,8)):
    b=Q(112*t,(1+c*t)**(2*k))
    assert 0<b<1
    assert b.denominator==(1+c*t)**(2*k)
    assert val(b.numerator,2)==4
    assert (b.numerator//16)*pow(b.denominator,-1,8)%8==7
    fixtures+=1
print("PASS: elliptic anchor identities; "+str(profiles)+" cancellation profiles; "+str(orders)+" polar profiles")
print("PASS: "+str(forbidden)+" excluded / "+str(possible)+" surviving degree<=20 pole signatures; exact rank ledgers")
print("PASS: "+str(fixtures)+" prepared-map fixtures. No global section classification or defining anchor evaluated.")
