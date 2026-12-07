from fractions import Fraction as Q
from math import isqrt

P = (Q(9,4), Q(-21,8))

def add(P, R):
    if P is None: return R
    if R is None: return P
    x,y=P; z,w=R
    if x==z and y==-w: return None
    m=(3*x*x-2)/(2*y) if x==z else (w-y)/(z-x)
    u=m*m-x-z
    return u,m*(x-u)-y

def mul(n,P):
    if n<0: return mul(-n,(P[0],-P[1]))
    R=None
    while n:
        if n&1: R=add(R,P)
        n//=2
        if n: P=add(P,P)
    return R

def vp(a,p):
    a=Q(a); assert a
    n,d=abs(a.numerator),a.denominator
    v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v

def sqroot(x):
    n,d=isqrt(x.numerator),isqrt(x.denominator)
    assert Q(n,d)**2==x
    return Q(n,d)

def unit8(a):
    a=Q(a)/Q(2)**vp(a,2)
    return a.numerator*pow(a.denominator,-1,8)%8

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

counts=dict(denominator=0,numerator=0,ordinate=0,translated=0)
profiles=0; inequalities=0
for j in range(2,31):
    x,y=mul(j,P); g=sqroot(x); eta=y/g; d=4*x-9
    assert eta**2==x*x-2 and d
    H=y*d; F=H+1/H; R=F**3
    assert R and F/H>0
    xx,yy=mul(2,(x,y)); t2=-xx/yy
    for p in primes(3000):
        if p in (2,3,7): continue
        profiles+=1
        vg,ve,vd=vp(g,p),vp(eta,p),vp(d,p)
        if vg<0 and vg%2:
            typ,b,k='denominator',-vg,15
            assert ve==vd==2*vg and vp(t2,p)==b
        elif vg>0 and vg%2:
            typ,b,k='numerator',vg,3
            assert ve==vd==0 and vp(t2,p)==b
        elif ve>0 and ve%2:
            typ,b,k='ordinate',ve,3
            assert vg==vd==0 and vp(t2,p)==b
        elif vd>0 and vd%2:
            typ,b,k='translated',vd,3
            assert vg==ve==0
            assert vp(y-P[1],p)>0 or vp(y+P[1],p)>0
            eps=1 if vp(y-P[1],p)>0 else -1
            u,v=add((x,y),(P[0],-eps*P[1]))
            assert vp(-u/v,p)==b
        else: continue
        counts[typ]+=1
        assert vp(R,p)==-k*b
        for a_c in range(-2, (k*b+1)//2+3):
            if -2*a_c < -k*b:
                assert a_c-b >= ((k-2)*b+1)//2 >= (b+1)//2
            inequalities+=1
x,y=mul(8,P); t0=-x/y
assert vp(t0,2)==4
units=set()
for m in (1,3,5,7):
    x,y=mul(8*m,P); t=-x/y
    H=y*(4*x-9); F=H+1/H
    assert vp(t,2)==4 and unit8(t/(m*t0))==1
    assert vp(H,2)%2==0 and unit8(H/(-1/t))==1
    assert vp(F,2)==vp(H,2) and unit8(F/H)==1
    units.add(unit8(F))
assert units=={1,3,5,7}
scalar_profiles=0
for N in (0,2,20):
    for mu in range(1,16,2):
        k=N+256*mu
        for delta in range(1,20,2):
            for e in range(delta,delta+16,2):
                for ah in range(-2,e+3):
                    for d1 in range(k-2,k+2*e+3):
                        vals=(0,-2*e+4*ah,-3*e-4*k+4*d1)
                        assert len({v%4 for v in vals})==3
                        if 2*min(vals)>-delta:
                            assert ah>0 and d1>=k+1
                        scalar_profiles+=1
                for d2 in range(k-2,k+e+3):
                    v=-e-4*k+4*d2
                    if 2*v>-delta: assert d2>=k+1
                    scalar_profiles+=1
print(dict(profiles=profiles,detected=counts,growth_boundaries=inequalities,dyadic_units=sorted(units),scalar_boundaries=scalar_profiles))
