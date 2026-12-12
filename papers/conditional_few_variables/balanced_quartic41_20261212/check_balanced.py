#!/usr/bin/env python3
"""Check the balanced trace receiver at finite depth and on exact K-points."""
from fractions import Fraction as F
from itertools import product
import json

class K:
    """Q(sqrt(2))."""
    def __init__(self,a,b=0): self.a,self.b=F(a),F(b)
    def __neg__(self):return K(-self.a,-self.b)
    def __add__(self,z):
        z=asK(z)
        return K(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return -self+z
    def __mul__(self,z):
        z=asK(z)
        return K(self.a*z.a+2*self.b*z.b,self.a*z.b+self.b*z.a)
    __rmul__=__mul__
    def norm(self):return self.a*self.a-2*self.b*self.b
    def tr(self):return 2*self.a
    def inv(self):return K(self.a/self.norm(),-self.b/self.norm())
    def __truediv__(self,z):return self*asK(z).inv()
    def __rtruediv__(self,z):return self.inv()*z
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        if n==0:return K(1)
        if n==1:return self
        t=self**(n//2)
        return (t*t)*(self if n%2 else 1)
    def __eq__(self,z):
        z=asK(z)
        return self.a==z.a and self.b==z.b
def asK(z):return z if isinstance(z,K)else K(z)
rho=K(0,1)
a0,b=1+rho,4-2*rho
delta=a0-b*b
D=a0*delta
R=(a0,2*rho)
def negate(P):
    return None if P is None else (P[0],-P[1])
def plus(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,v=Q
    if x==u and y==-v:return None
    t=(3*x*x-D)/(2*y)if P==Q else (y-v)/(x-u)
    x1=t*t-x-u
    return (x1,t*(x-x1)-y)
def mult(P,n):
    if n<0:return negate(mult(P,-n))
    if n==0:return None
    if n==1:return P
    H=mult(P,n//2)
    return plus(plus(H,H),P if n%2 else None)
def vp(x,p):
    if not x:return 10000
    t=0;a=x.numerator;d=x.denominator
    while a%p==0:t+=1;a//=p
    while d%p==0:t-=1;d//=p
    return t
def root(p):
    z=next(i for i in range(1,p) if (i*i-2)%p==0)
    for k in range(1,32):
        z=(z-(z*z-2)*pow(2*z,-1,p**(k+1)))%(p**(k+1))
    return z
def slots(x,p):
    z=root(p)
    return vp(x.a+z*x.b,p),vp(x.a-z*x.b,p)
def slope(P):
    x,y=P
    assert y*y==x*(x*x-D)
    return y/x
def reference(k):
    H=mult(R,k);G=mult(R,k-1)
    S,T=slope(H),slope(G)
    # From f(H)/f(G)=A/B and B-A=S+T
    ratio=G[0]/H[0]
    A=ratio*(S+T)/(1-ratio);B=A+S+T
    E=-A-T-b
    assert A*B==a0 and (S+A+b)*E==delta
    assert E*A*H[0]==D and E*B*G[0]==D
    assert S==B+b+E and T==-A-b-E
    return H,G,S,T,A,B,E
def genuine(n,H,G,rev):
    U=mult(H,n);V=mult(G,n)
    if rev:U,V=negate(V),negate(U)
    s,t=n*slope(U),n*slope(V)
    f,g=n*n/U[0],n*n/V[0]
    h=(s+t)*f/(g-f)
    w=f/h
    a=n*n*mult(R,n)[0];z=n**4/a
    return s,t,h,w,a,z
def check_rows(n,params,carrier,p,rev=False):
    H,G,S,T,A,B,E=params
    s,t,h,w,a,z=carrier
    ps=h+s+t;r=-h-t-D*w
    assert ps*h==a and D*(h+ps)*w==(s-t)*h-t*t
    assert z==w*(s-t-D*w) and a*z==n**4
    assert r*r==a-D*z
    W=A+B+b;C=s+h-W
    assert C==ps-t-W==ps+h+r+D*w-W
    J=(ps-B).tr()
    M=E.norm()/p
    ref=M+A.norm()+2*B.norm()
    assert vp(M,p)==1 and vp(ref,p)>=0
    if not rev:assert vp(J,p)>=0
    assert min(vp(C.a,p),vp(C.b,p))>=1
    if n:
        assert r==n*slope(mult(R,n)) and slots(a,p)==(0,0)
        if rev:assert slots(t+S,p)[0]>0 and slots(s+T,p)[1]>0
        else:assert slots(s-S,p)[0]>0 and slots(t-T,p)[1]>0
    L0=C.a*C.a/p;L1=C.b*C.b/p
    B0=ref*ref+L0;B1=J*J+L1
    gate=B0*B0+p*B1*B1+2*p*p
    assert gate>0
    if not rev:assert vp(gate,p)>=0 and vp(p+1/gate,p)<=0
def check_points():
    out=[]
    for p,k,inputs in ((41,13,(-3,-1,1,3)),(313,18,(-2,-1,1,2))):
        params=reference(k)
        H,G,S,T,A,B,E=params
        assert slots(A,p)==(1,-1) and slots(B,p)==(-1,1)
        assert slots(E,p)==(1,1)
        for n,rev in product(inputs,(False,True)):
            check_rows(n,params,genuine(n,H,G,rev),p,rev)
        # Exact weak approximation using the lifted split root.
        z0=root(p);eta=(1-rho/z0)/2;W=A+B+b
        ps=(1-eta)*(W-1)+eta/(W-1)
        h=1/ps
        carrier=(ps+1,-h-1,h,K(0),K(1),K(0))
        check_rows(0,params,carrier,p)
        out.append(dict(prime=p,reference=k,canonical=len(inputs),reversed_slope_checks=len(inputs),zero=1))
    return out
def local_checks():
    ref=0
    for n,e in product(range(-50,51),repeat=2):
        if (n-e)%2:continue
        vs=[e-1,n,-n]
        if min(vs)<0:assert vs.count(min(vs))==1
        else:assert n==0 and e>0
        ref+=1
    depth=0
    for d,mode in product(range(1,101),("UU","UV","VU","VV")):
        # In slot 1 p-B is integral if U formal by C+t+A+b.
        # In slot 2 p-B is polar exactly if U formal.
        first=(0 if mode[0]=="U" else -d)
        second=(-d if mode[1]=="U" else d)
        if mode[0]==mode[1]:assert min(first,second)<0 and first!=second
        depth+=1
    balanced=0
    for p,i,j in product((17,41,97),range(1,10),range(1,10)):
        k=(p**(j-i)if i<j else 1+p**(i-j)if j<i else 2)
        assert i+vp(k,p)==j+vp(k-1,p)==max(i,j)
        balanced+=1
    normal=0
    for r,j,c0,c1 in product(range(-8,9),repeat=4):
        v0=min(2*r,2*c0-1)
        v1=min(2*j,2*c1-1)
        assert 2*v0!=2*v1+1
        assert (min(2*v0,2*v1+1,2)>=0)==(r>=0 and j>=0 and c0>=1 and c1>=1)
        normal+=1
    return dict(reference_profiles=ref,orientations=depth,crt=balanced,normalizer=normal)
if __name__=="__main__":
    print(json.dumps(dict(local=local_checks(),points=check_points()),indent=2))
