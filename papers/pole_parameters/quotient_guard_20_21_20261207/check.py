#!/usr/bin/env python3
"""Independent exact checks for quotient guards and the N=20 endpoint."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from dataclasses import dataclass

@dataclass(frozen=True)
class K:
    a: Q
    b: Q=Q(0)
    def __post_init__(self):
        object.__setattr__(self,'a',Q(self.a)); object.__setattr__(self,'b',Q(self.b))
    @staticmethod
    def as_k(x): return x if isinstance(x,K) else K(x)
    def __add__(x,y):
        y=K.as_k(y); return K(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return K(-x.a,-x.b)
    def __sub__(x,y):return x+-K.as_k(y)
    def __rsub__(x,y):return K.as_k(y)+-x
    def __mul__(x,y):
        y=K.as_k(y); return K(x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a)
    __rmul__=__mul__
    def __truediv__(x,y):
        y=K.as_k(y); n=y.a*y.a-2*y.b*y.b
        return x*K(y.a/n,-y.b/n)
    def __rtruediv__(x,y):return K.as_k(y)/x
    def __pow__(x,n):
        if n<0:return (1/x)**(-n)
        z=K(1)
        while n:
            if n&1:z=z*x
            x=x*x;n//=2
        return z
    def __bool__(x):return bool(x.a or x.b)
D=K(11,-6); R=(K(1,1),K(0,2)); T=(K(0),K(0))
def add(P,Qp):
    if P is None:return Qp
    if Qp is None:return P
    x,y=P;u,v=Qp
    if x==u and y==-v:return None
    if x==u:l=(3*x*x-D)/(2*y)
    else:l=(y-v)/(x-u)
    xx=l*l-x-u;yy=l*(x-xx)-y
    assert yy*yy==xx**3-D*xx
    return xx,yy
def neg(P):return (P[0],-P[1]) if P is not None else None
def mul(n,P):
    if n<0:return mul(-n,neg(P))
    A=None
    while n:
        if n&1:A=add(A,P)
        if n>1:P=add(P,P)
        n//=2
    return A
P=mul(2,R)
points=[mul(i,R) for i in range(-5,6) if i]
points += [add(T,Qp) for Qp in points]
checks=0
for U,V in product(points,repeat=2):
    x,y=U;u,v=V;s=y/x;t=v/u
    if s*s==t*t:continue
    b=2*x-s*s;d=2*u-t*t
    Z=add(U,neg(V));xx,yy=Z
    assert xx==(b*d+s*s*t*t+4*D)/(2*(s-t)**2)
    assert 1/xx==(b*d-s*s*t*t-4*D)/(2*D*(s+t)**2)
    assert yy/xx==-(t*b+s*d)/(s*s-t*t)
    assert add(add(neg(U),T),neg(add(neg(V),T)))[0]==xx
    checks+=4
print('Exact chord and torsion invariance checks:',checks)
images={}
for signs in product([-1,1],repeat=4):
    key=signs[0]*signs[2],signs[1]*signs[3]
    images[key]=images.get(key,0)+1
assert len(images)==4 and set(images.values())=={4}
assert 4**3==64

def vp(x,p):
    if not x:return float('inf')
    x=Q(x);n,d=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while d%p==0:d//=p;k-=1
    return k
def root2(p,r,N):
    m=p
    for _ in range(N-1):
        r+=next(k for k in range(p) if ((r+k*m)**2-2)%(m*p)==0)*m;m*=p
    return r
def residue(x,p,r):return x.a+x.b*r
z14=mul(14,P)
for r0,depth in [(3,1),(4,2)]:
    r=root2(7,r0,60)
    assert vp(residue(z14[0],7,r),7)==-2*depth
    u=residue(-z14[0]/z14[1],7,r)
    assert vp(u,7)==depth
    print('7-adic depth of [14]P:',r0,depth)
for r0,r,want in [(52,2175,(35077,9650)),(141,35074,(2178,14668))]:
    p=193;mod=p*p;d=(11-6*r)%mod
    def plus(U,V):
        x,y=U;u,v=V
        n,k=(3*x*x-d,2*y) if U==V else (v-y,u-x)
        assert k%p;l=n*pow(k,-1,mod)%mod
        xx=(l*l-x-u)%mod;yy=(l*(x-xx)-y)%mod
        assert (yy*yy-xx**3+d*xx)%mod==0
        return xx,yy
    assert r%p==r0 and (r*r-2)%mod==0
    P0=plus((1+r,2*r),(1+r,2*r));P2=plus(P0,P0);P4=plus(P2,P2);P8=plus(P4,P4)
    P13=plus(plus(P8,P4),P0)
    assert P13==want and P0[1]%p and P13[1]%p==0
    assert P13[1]%mod!=0 and (3*P13[0]**2-d)%p
print('193-adic entry depth verified at both embeddings')

for specified in [False,True]:
    n_c,d_c=(7,6) if specified else (3,2)
    d_u=111 if specified else 110
    n_u=max(10+d_u-1,151+d_u-109)
    assert n_u==(153 if specified else 152)
    co_n,co_d=n_c+2*(n_c+12),d_c+2*(n_c+12)
    cs_n,cs_d=n_c+2*max(12+2*d_u,2*n_u),d_c+2*max(12+2*d_u,2*n_u)
    odens=[7*co_d+16,7*co_d+48,7*co_d]
    onums=[odens[0]+15,odens[1]+15,odens[2]+75]
    sd=3*cs_d+2*52+2*8;sn=sd+105
    nd=sum(onums)+sn;dd=sum(odens)+sd
    rad=4*nd+n_c+d_c+2*max(2*d_c+4,2*n_c)
    env=2*((rad+3)//4)
    guard=(20+7+2+19+6+2*64*288) if specified else (20+4+15+6+64*288)
    omega=env+42+(316 if specified else 162)
    rank=2**(19 if specified else 17)
    degree=rank*(1+guard+omega)
    assert (nd,dd,rad,env,guard,omega,degree)==((3172,2962,12733,6368,36918,6726,22882549760) if specified else (2896,2686,11605,5804,18477,6008,3209428992))
    print('specified',specified,'Psi',nd,dd,'guard',guard,'separator',omega,'degree',degree)

p=193;N=20;P0=p**33;A0=26*P0;B0=Q(p**15+1,2)*A0;T0=10*B0**3/A0
G=(2,3,5,7,11,13,17,19,23,37,41,173,193,2399)
Kord=Q(74712001,10**6)*2**68*3**16*5**16*7**4*prod(G)**2*prod(Q(s+1,s) for s in G)
Aord=8+48*Kord
assert prod(G)<Q(2718,1000)**48
assert Aord<2**285 and Q(30,29)**96<29
Cstar=8*2**237*75601+200
Ustar=300+Q(65,63)*(1+Cstar)
assert B0**2>2**265
assert B0**256>(288*Aord)**128*T0**65
assert 75*(P0-1)>Ustar
print('Exact N=20 endpoint inequalities passed.')
