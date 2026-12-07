from fractions import Fraction as F
from math import gcd,isqrt

P=(F(9,4),F(-21,8)); T=(F(0),F(0))
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P; z,w=Q
    if x==z and y==-w:return None
    a=(w-y)/(z-x) if x!=z else (3*x*x-2)/(2*y)
    u=a*a-x-z
    return u,a*(x-u)-y
def neg(P):return None if P is None else (P[0],-P[1])
def mul(n,P=P):
    if n<0:return mul(-n,neg(P))
    R=None
    while n:
        if n&1:R=add(R,P)
        n//=2
        if n:P=add(P,P)
    return R
def vp(a,p):
    assert a!=0
    n,d=abs(a.numerator),a.denominator;e=0
    while n%p==0:n//=p;e+=1
    while d%p==0:d//=p;e-=1
    return e
def red(a,p):
    assert vp(a,p)>=0 or a==0
    return a.numerator*pow(a.denominator,-1,p)%p
def primes(n):return [p for p in range(3,n+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]

M=4; R=[add(mul(m),T) for m in range(1,M+1)]
assert R[0]==(F(-8,9),F(-28,27))
assert all(x<0 and y for x,y in R)
points={n:mul(n) for n in range(-68,69) if n}
counts={'contacts':0,'ramified':0,'nonramified_poles':0,'even_input_depth_profiles':0}
for p in primes(500):
    if p==2 or any(vp(x,p)<0 or vp(y,p)!=0 for x,y in R):continue
    if any(vp(R[i][0]-R[k][0],p)!=0 for i in range(M) for k in range(i)):continue
    for j in range(1,31):
        x,y=points[j]
        b=F(-1)
        for r,_ in R:b*=x-r
        assert b<0
        if vp(x,p)<0:
            assert vp(b,p)==M*vp(x,p) and vp(b,p)%2==0
            counts['nonramified_poles']+=1
            continue
        for m,(r,s) in enumerate(R,1):
            v=vp(x-r,p)
            if v<=0:continue
            counts['contacts']+=1
            assert vp(b,p)==v
            ep=1 if red(y,p)==red(s,p) else -1
            assert red(y,p)==red(ep*s,p) and j!=ep*m
            q=points[2*(j-ep*m)]
            assert vp(q[0],p)==-2*v
            if p!=3 and pow(-3%p,(p-1)//2,p)==p-1 and v%2:
                counts['ramified']+=1
                for d in range(1,6):
                    for t in (0,2,4,6,8):
                        X=F(1,p**t)
                        assert vp((1+3*X*X)**d*(b*b+1/(b*b)),p)==-2*d*t-2*v
                        counts['even_input_depth_profiles']+=1
print(counts)
levels=3
qcounts={'torsion_contacts':0,'torsion_ramified':0,'torsion_poles':0,'torsion_even_profiles':0}
for j in range(1,13):
    pts=[mul(j*2**k) for k in range(levels+2)]
    vals=[x*x+2 for x,y in pts[:levels]]
    b=F(-1)
    for z in vals:b*=z
    assert b<0
    for p in primes(500):
        ds=[vp(z,p) for z in vals]
        pos=[k for k,d in enumerate(ds) if d>0]
        assert len(pos)<=1
        if not pos:
            assert vp(b,p)%2==0
            qcounts['torsion_poles']+=int(any(d<0 for d in ds))
            continue
        k=pos[0]; d=ds[k]
        assert ds==[0 if i<k else d if i==k else 0 if i==k+1 else -4*d for i in range(levels)]
        assert vp(pts[k+2][0],p)==-2*d
        assert abs(vp(b,p))>=d and vp(b,p)%2==d%2
        qcounts['torsion_contacts']+=1
        if p!=3 and pow(-3%p,(p-1)//2,p)==p-1 and d%2:
            qcounts['torsion_ramified']+=1
            for e in range(1,6):
                for t in (0,2,4,6,8):
                    X=F(1,p**t)
                    assert vp((1+3*X*X)**e*(b*b+1/(b*b)),p)==-2*e*t-2*abs(vp(b,p))
                    qcounts['torsion_even_profiles']+=1
print(qcounts)
