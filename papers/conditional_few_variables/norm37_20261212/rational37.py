#!/usr/bin/env python3
"""Independent exact lifts in adjusted rational test fixtures."""

import json
from math import isqrt, prod
from sympy import Matrix, QQ, Rational as Rat, sqrt
from independent37 import COORDS,FIXTURES,equations,forms

K=QQ.algebraic_field(sqrt(2))
rho=K.unit
D=-4*(3-rho)**2
a0,b0=24-16*rho,-2+7*rho/2
R1=(a0,a0*b0)
theta=1+rho


def components(v):
    z=K.to_sympy(K.convert(v)).expand()
    return z.coeff(sqrt(2),0), z.coeff(sqrt(2),1)


def trace(v):
    return 2*components(v)[0]


def add(first,second):
    if first is None:
        return second
    if second is None:
        return first
    x,y=first
    z,w=second
    if x==z and y==-w:
        return None
    t=(3*x*x-D)/(2*y) if first==second else (w-y)/(z-x)
    u=t*t-x-z
    return u,t*(x-u)-y


def multiple(n):
    P=None
    for _ in range(abs(n)):
        P=add(P,R1)
    return P if n>0 else (P[0],-P[1])


def lift_moving(n,k):
    if not n:
        p=K.convert(k)
        return p+1,-1-K.one/p,K.one/p,K.zero,K.one,K.zero
    U,V,A=multiple(2*n),multiple(n),multiple(n)
    s=n*U[1]/U[0]
    t=n*V[1]/V[0]
    h=(s+t)*V[0]/(U[0]-V[0])
    a=n*n*A[0]
    z=K.convert(n*n)/A[0]
    w=(K.convert(n*n)/U[0])/h
    return s,t,h,w,a,z


def lifts(params):
    rr,_,_,_,p,k,Lambda=params
    x,y=-1,-3
    coords=forms(params)*Matrix([1,y,x,x*y])
    G,F,zc,Tc=coords
    F,zc,Tc=[Rat(v,G) for v in (F,zc,Tc)]
    B=Rat(5-x-y,G)
    grid=(1,2,4,3)
    factors=[Rat((x-c)*(y-c),G) for c in grid]
    Cstar=prod((rr-c)*(5-rr-c) for c in grid)
    Q=factors[0]*factors[1]/B
    u=Cstar*prod(factors)/(B**3)
    assert u>0 and B!=0
    zeta=7*u*B
    pstar=Rat(isqrt(zeta.p),isqrt(zeta.q))
    assert pstar*pstar==zeta
    x0,y0=multiple(2)
    x1,y1=R1
    W=(y0+y1)/(x0-x1)
    delta=theta**2*x0-x1
    E=u+trace(rho*delta)
    A=7*u
    S=B+u
    P=S*S/A
    det=B*B-S*S
    results=[]
    for n,ps0 in ((0,1),(0,-3),(0,QQ(5,7)),(0,theta),(-2,None),(-1,None),(1,None),(2,None)):
        s,t,h,w,a,z=lift_moving(n,ps0)
        C,K0=components(s+h-W)
        J=trace(h-theta*(h+s+t))
        R=(J*J+u*trace(delta))/E
        U=(K0*K0+P+J*trace(W))/E
        V=C*C+P*U
        Gg=(B*R*R-A*V*V)/det
        Yg=(B*V*V-P*R*R)/det
        H=u*u-2*R*V+Gg*Yg
        assert H==(u-R*V/u)**2-zeta*((Yg+S*Gg/A)/u)**2
        B0=F-p**k-Lambda*trace((a-D*z)*(3+rho)/28)
        fields=(a for v in (x0,x1,W,s,t,h,w,a,z) for a in components(v))
        values=(n,n*n,*fields,zc,Tc,Q,u,R,P,U,V,Gg,Yg,B,B,pstar,pstar,1,1,H)
        substitutions=dict(zip(COORDS,map(Rat,values),strict=True))
        assert all(row.xreplace(substitutions)==0 for row in equations(params,B0))
        results.append(n)
    return dict(params=params,x=x,y=y,rows=27,checked_inputs=results)


def nonsquare_terminal():
    zeta,H,B,A=7,113,1,7
    roots=[]
    for X,Y,r,Dn in ((28,98,2,21),(23548,3595130,58,2373)):
        assert X==zeta*r*r and Y*Y==X*(X*X-Dn*Dn)
        roots.append(Rat(Y,r*(X-Dn)))
    pp,qp=roots
    Pp,Qp=pp*pp/A,qp*qp/A
    sq=H*(B*B-Pp*Pp)/(B*B-Qp*Qp)
    kp=Rat(isqrt(sq.p),isqrt(sq.q))
    assert kp*kp==sq
    up,vp=(B+Qp)*kp/(B+Pp),(B-Qp)*kp/(B-Pp)
    assert pp*pp==A*Pp and qp*qp==A*Qp and up*vp==H
    assert (B+Pp)*up==(B+Qp)*kp and (B-Pp)*vp==(B-Qp)*kp
    return dict(zeta=zeta,H=H,Pp=str(Pp),Qp=str(Qp),Kp=str(kp),Up=str(up),Vp=str(vp))


if __name__=='__main__':
    print(json.dumps(dict(fixtures=[lifts(fixture) for fixture in FIXTURES],
                          nonsquare_terminal=nonsquare_terminal()),indent=2))
