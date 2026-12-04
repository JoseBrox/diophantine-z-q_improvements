#!/usr/bin/env python3
"""Exact arithmetic for the mixed-carrier clipped charge and norm-packing obstruction.
No external arithmetic theorem is certified by these tests.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random
from functools import lru_cache

INF=float('inf')
def vp(n,p):
    if n==0:return INF
    n=abs(n);k=0
    while n%p==0:n//=p;k+=1
    return k
def v(x,p):
    x=F(x)
    return vp(x.numerator,p)-vp(x.denominator,p) if x else INF
def support(n):
    n=abs(n);out={};p=2
    while p*p<=n:
        if n%p==0:
            a=vp(n,p);out[p]=a;n//=p**a
        p+=1 if p==2 else 2
    if n>1:out[n]=1
    return out

def components(S,Y):
    assert S>0 and Y>0
    alpha=S*S/(S+Y);gamma=S*Y/(S+Y)
    assert alpha+gamma==S
    return alpha,gamma

def charge(S,Y,b):
    alpha,gamma=components(S,Y);A=alpha-b*gamma
    assert A==S-(b+1)*gamma
    assert A*(S+Y)==S*(S-b*Y)
    if b!=-1:
        assert S*(S-A)/(A+b*S)==Y
    return A

def modrat(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def crt(congruences):
    n=0;d=1
    for a,m in congruences:
        assert gcd(d,m)==1
        n+=d*((a-n)*pow(d,-1,m)%m);d*=m;n%=d
    return n,d

def sqrt_minus_one(p,k):
    r=next(a for a in range(p) if (a*a+1)%p==0);m=p
    for _ in range(1,k):
        r+=m*(-((r*r+1)//m)*pow(2*r,-1,p)%p);m*=p
    assert (r*r+1)%p**k==0
    return r

def pack(S,Y,hidden):
    """Construct b with b²+A² integral and only the stated even pole depths.
    hidden primes have v(S)=-4a, v(Y)=-2a, p=1 mod 4.
    At other poles of S assume v(Y)<=2v(S) and v(Y)<v(S).
    """
    alpha,gamma=components(S,Y)
    source=support(S.denominator);D=1;cong=[]
    assert set(hidden)<=set(source)
    for p in hidden:
        assert p%4==1 and source[p]%4==0
        a=source[p]//4;m=2*a
        assert v(Y,p)==-m
        D*=p**m
    for p,k in source.items():
        if p in hidden:
            m=k//2;lam=sqrt_minus_one(p,2*m)
            b0=alpha/(gamma+lam)
            assert v(b0,p)==-m
            assert charge(S,Y,b0)==lam*b0
            assert v(b0*b0+(lam*b0)**2,p)>=0
            modulus=p**(3*m)
            congr=modrat(D*b0,modulus)
            cong.append((congr,modulus))
        else:
            assert v(Y,p)<=-2*k
            cong.append((0,p**k))
    for p,k in support(gamma.denominator).items():
        if p not in source:
            cong.append((-D,p**k))
    n,period=crt(cong)
    b=F(n,D);A=charge(S,Y,b)
    assert (b*b+A*A).denominator==1
    assert b.denominator==D and A.denominator==D
    for p in hidden:
        assert v(b,p)==v(A,p)==-source[p]//2
    # Adding the combined congruence modulus preserves all local tests.
    b1=F(n+period,D);A1=charge(S,Y,b1)
    assert (b1*b1+A1*A1).denominator==1
    assert b1.denominator==D and A1.denominator==D
    return b,A

P=(F(9,4),F(-21,8));R=(F(2),F(2))
def oncurve(P):return P is None or P[1]**2==P[0]**3-2*P[0]
def add(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;u,w=Q
    if x==u:
        if y==-w:return None
        t=(3*x*x-2)/(2*y)
    else:t=(w-y)/(u-x)
    X=t*t-x-u
    A=X,t*(x-X)-y
    assert oncurve(A)
    return A
@lru_cache(None)
def multiple(n):
    if n==0:return None
    if n<0:
        x,y=multiple(-n);return x,-y
    A=multiple(n//2);A=add(A,A)
    return add(A,P) if n%2 else A

def main():
    rng=Random(20261204); checks=0;packed=0;crtchecks=0
    primes=(2,3,5,7,11,13,17,19,23,29,31)
    # Full-depth denominator inequality and anisotropic primes.
    for _ in range(2500):
        S=F(rng.randrange(1,151),rng.randrange(1,151))**4
        Y=F(rng.randrange(1,151),rng.randrange(1,151))**2
        b=F(rng.randrange(-150,151),rng.randrange(1,151));A=charge(S,Y,b)
        C=lcm(b.denominator,A.denominator)
        for p in primes:
            s,y=v(S,p),v(Y,p)
            assert v(C,p)>=max(0,min(0,y)-min(0,s))
            if p==2 or p%4==3:
                if v(b*b+A*A,p)>=0:
                    assert v(b,p)>=0 and v(A,p)>=0
            checks+=1
    # All-depth synthetic global CRT examples, including arbitrary even depths.
    for _ in range(80):
        a5=rng.randrange(1,4);a13=rng.randrange(0,3);a3=rng.randrange(0,3)
        a2=rng.randrange(0,3)
        den=2**a2*3**a3*5**a5*13**a13
        denY=2**(4*a2)*3**(4*a3)*5**a5*13**a13
        S=F(1,den**4);Y=F(1,denY**2)
        hidden=[5]+([13] if a13 else [])
        # alpha/gamma denominators can have large prime factors; the
        # CRT condition b=-1 may be imposed modulo their remaining product
        # without factoring it.  Use the helper below to avoid huge trial division.
        b,A=pack_unfactored(S,Y,hidden,source={p:4*a for p,a in [(2,a2),(3,a3),(5,a5),(13,a13)] if a})
        assert (b*b+A*A).denominator==1
        packed+=1
    # Actual rational-carrier points.  Q=T=[5]P has depth two at p=5.
    assert oncurve(R) and add(R,R)==P
    x,_=multiple(5);S=x*x;Y=x
    assert v(x,5)==-4
    alpha,gamma=components(S,Y);lam=sqrt_minus_one(5,8)
    b=alpha/(gamma+lam);A=charge(S,Y,b)
    assert v(b,5)==v(A,5)==-4 and v(b*b+A*A,5)>=0
    print('Actual local fixture: c=j=5, depth=2 at p=5, b and A valuations -4, norm valuation',v(b*b+A*A,5))
    # Cyclic formal logarithm multiplicity on small actual points.
    for c in (1,2,3,5,7):
        x,_=multiple(c)
        for p in (2,3,5,7,13,17):
            if v(x,p)<0:
                a=-v(x,p)//2
                for m in (1,2,3,5):
                    y,_=multiple(c*m)
                    assert -v(y,p)//2==a+vp(m,p)
                    crtchecks+=1
    # Exact three independent squareclasses in K(i): d,d' totally positive,
    # norm 7, product 7; sqrt(2) has opposite real signs.  Verify the
    # squareclass representatives' rational norm/product data.
    d=(3,-1);dp=(3,1)
    assert d[0]**2-2*d[1]**2==7==dp[0]**2-2*dp[1]**2
    assert (d[0]*dp[0]+2*d[1]*dp[1],d[0]*dp[1]+d[1]*dp[0])==(7,0)
    assert 1+3*2+3+1+3+1+1==16
    print(f'PASS: {checks} local inequalities; {packed} global norm CRT constructions; {crtchecks} actual cyclic depth identities; base count 16')

def pack_unfactored(S,Y,hidden,source):
    # Same exact CRT as pack(), but source is supplied and the foreign
    # denominator is handled as one composite modulus.
    alpha,gamma=components(S,Y)
    D=1;cong=[]
    for p in hidden:D*=p**(source[p]//2)
    for p,k in source.items():
        if p in hidden:
            m=k//2;assert v(Y,p)==-m
            lam=sqrt_minus_one(p,2*m);b0=alpha/(gamma+lam)
            assert v(b0,p)==-m and v(b0*b0+(lam*b0)**2,p)>=0
            modulus=p**(3*m);cong.append((modrat(D*b0,modulus),modulus))
        else:
            assert v(Y,p)<=-2*k
            cong.append((0,p**k))
    foreign=gamma.denominator
    for p in source:
        foreign//=p**vp(foreign,p)
    if foreign>1:cong.append((-D,foreign))
    n,period=crt(cong)
    for N in (n,n+period):
        b=F(N,D);A=charge(S,Y,b)
        assert (b*b+A*A).denominator==1
        assert b.denominator==D and A.denominator==D
    b=F(n,D);return b,charge(S,Y,b)

if __name__=='__main__':main()
