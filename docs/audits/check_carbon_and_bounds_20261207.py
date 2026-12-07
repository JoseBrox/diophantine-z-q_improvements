#!/usr/bin/env python3
"""Independent weighted degree bound and second-anchor checks for Carbon PR #3."""
from fractions import Fraction as Q
from dataclasses import dataclass
from math import prod
@dataclass(frozen=True)
class Fr:
    n: Q
    d: Q=Q(0)
    def __add__(a,b):
        if not isinstance(b,Fr): b=Fr(Q(0))
        return Fr(max(a.n+b.d,b.n+a.d),a.d+b.d)
    __radd__=__add__
    __sub__=__add__
    __rsub__=__add__
    def __mul__(a,b):
        if not isinstance(b,Fr): b=Fr(Q(0))
        return Fr(a.n+b.n,a.d+b.d)
    __rmul__=__mul__
    def __truediv__(a,b):
        if not isinstance(b,Fr): b=Fr(Q(0))
        return Fr(a.n+b.d,a.d+b.n)
    def __pow__(a,k):return Fr(a.n*k,a.d*k) if k>=0 else Fr(-k*a.d,-k*a.n)
F=Fr(12); gamma=Fr(16); D=Fr(24,12)
x=Fr(1); xdiff=Fr(3,2)
f=Fr(0,1); B0=Fr(2,3); S=Fr(Q(3,2),1); TH=Fr(Q(9,2),4); si=S; vi=S; Ai=Fr(0,1); Bi=Ai
E=S*vi-TH*si
Nin=gamma*si-4*S
Lp=si+2*S+2*S*si/si
Gp=4*S**2/si
H=Lp**2-si**2+4*S**2-4*Gp*Lp
V=D**4*x/xdiff; T=xdiff/xdiff
assert (E,Nin,H,V,T)==(Fr(8,7),Fr(Q(37,2),2),Fr(25,24),Fr(99,51),Fr(5,5))
for specified in [False,True]:
    dt,nt=36,48
    rad=[19,1+12+6*nt] if not specified else [19,1+12+6*nt,6,1+12+6*nt]
    uden=110+specified
    un=max(Q(rad[0],2)+uden-1,Q(rad[1],2)+uden-109)
    cr=Fr(3,2) if not specified else Fr(15,14)
    lo=Fr(cr.n+12,cr.n+12)
    ls=Fr(max(12+2*uden,2*un),max(12+2*uden,2*un))
    co=cr*lo**2; cs=cr*ls**2
    O=(1+co**5*E**4-co**7*E**4+co**2*Bi**2+co**4*Ai**4)*(1+co**5*H**4-co**7*E**4+co**2*Bi**2+co**4*B0**4)*(1+co*(Bi+co*Ai)**4-co**7*Nin**4+co**2*Ai**2+co**4*f**4)
    Sc=1+cs**2*f**2+cs*V**2+cs**3*T**2
    Psi=O*Sc
    normN=2*Psi.n
    traceNum=Psi.n+Psi.d
    stilde=max(cr.d+normN,cr.n+traceNum)
    Nb=cr.n+cr.d+2*normN
    Db=2*stilde
    rp=Nb+Db+2
    rq=Nb+Db+max(2*Db+4,2+2*max(Db,Nb))
    guard=1200+lo.d+ls.d+2*Psi.d+normN+stilde
    basis=7*3+sum(Q(a,2) for a in rad)+Q(rp+rq,2)
    d=guard+basis+max(Q(a,2) for a in [*rad,rp,rq])
    ceiling=215000 if specified else 160000
    assert d<=ceiling
    n=2**(20 if specified else 18);ell=21 if specified else 19;J=ell*n*(n+1)//2
    assert J==(11544883101696 if specified else 652837519360)
    assert 2*n*(J+1)*(1+ceiling*(1+(4+6*ell)*J))<2**(133 if specified else 122)
    print("weighted degree",specified,d,ceiling)

p=173
assert pow(2,(p-1)//2,p)==p-1
for mod in [p,p*p]:
    def add(a,b):return ((a[0]+b[0])%mod,(a[1]+b[1])%mod)
    def neg(a):return (-a[0]%mod,-a[1]%mod)
    def sub(a,b):return add(a,neg(b))
    def mul(a,b):return ((a[0]*b[0]+2*a[1]*b[1])%mod,(a[0]*b[1]+a[1]*b[0])%mod)
    def inv(a):
        n=pow((a[0]*a[0]-2*a[1]*a[1])%mod,-1,mod)
        return (a[0]*n%mod,-a[1]*n%mod)
    def div(a,b):return mul(a,inv(b))
    D=(11%mod,-6%mod)
    def curve(P):
        if P is None:return True
        x,y=P;return mul(y,y)==sub(mul(mul(x,x),x),mul(D,x))
    def ec(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u and y==neg(v):return None
        L=div(sub(mul((3,0),mul(x,x)),D),mul((2,0),y)) if P==Q else div(sub(v,y),sub(u,x))
        w=sub(sub(mul(L,L),x),u);t=sub(mul(L,sub(x,w)),y); ans=w,t; assert curve(ans);return ans
    R=((1,1),(0,2)); P=ec(R,R)
    T=P
    for k in range(2,7565):
        T=ec(T,P)
        assert T is not None
    if mod==p:
        assert ec(T,P) is None
    else:
        assert P==((26195,14961),(18685,6560))
        assert T==((19967,25687),(12801,10221))
        dx=sub(T[0],P[0]); dy=sub(T[1],P[1]);assert all(t%p==0 for t in dx) and dx!=(0,0) and any(t%p for t in dy)
    print("entry",mod,P,T)
p,q=193,173
G=[2,3,5,7,11,13,17,19,23,37,41,173,193,2399]; L=prod(G)
A=8+48*Q(74712001,10**6)*2**68*3**16*5**16*7**4*L**2*prod(Q(s+1,s) for s in G)
P=p**15*q**16; R=p**9*q**9; A0=26*P; B0=(R+1)//2*A0; T0=Q(10*B0**3,A0)
C=2**239+300
assert B0**2>2**247 and B0**256>(288*A)**128*T0**65
assert 90*(P-1)>300+Q(65,63)*(1+C)
assert Q(11,4)**5<min(p,q)
for ell in [p,q]:
    for X in range(ell):
        bx=1+X*X; Y=2401+105*2**20*bx*bx; r=Y*(Y-1)*(32*Y+343)
        assert r%ell!=0
print("two-anchor numerical endpoints and 366 residues pass")
