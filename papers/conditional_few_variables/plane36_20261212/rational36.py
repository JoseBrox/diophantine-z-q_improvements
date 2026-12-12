#!/usr/bin/env python3
"""Adjusted exact rational witnesses for the literal 36-variable system."""

import json
from sympy import QQ, Rational as Rat, sqrt
from independent36 import COORDS,FIXTURES,equations

K=QQ.algebraic_field(sqrt(2))
rho=K.unit
D=-4*(3-rho)**2
a0,b0=24-16*rho,-2+7*rho/2
R1=(a0,a0*b0)


def components(v):
    z=K.to_sympy(K.convert(v)).expand()
    return z.coeff(sqrt(2),0),z.coeff(sqrt(2),1)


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


def moving(n,ps0):
    if not n:
        p=K.convert(ps0)
        return p+1,-1-K.one/p,K.one/p,K.zero,K.one,K.zero
    U,V=multiple(2*n),multiple(n)
    s=n*U[1]/U[0]
    t=n*V[1]/V[0]
    h=(s+t)*V[0]/(U[0]-V[0])
    a=n*n*V[0]
    z=K.convert(n*n)/V[0]
    w=K.convert(n*n)/(U[0]*h)
    return s,t,h,w,a,z


def lifts(params):
    Lambda,w_src,_,kL,c,lam,xi,kappa,delta,eps,zeta,chi=params
    x0,y0=multiple(2)
    x1,y1=R1
    W=(y0+y1)/(x0-x1)
    nu=-2-rho
    df=nu**2*x0-x1
    Lr=trace((1-rho)*W)
    actual=[]
    for n,ps0 in ((0,1),(0,-3),(0,QQ(5,7)),(0,1+rho),(-2,None),(-1,None),(1,None),(2,None)):
        s,t,h,w,m,z=moving(n,ps0)
        F=57*w_src*Lambda*trace((m-D*z)*(3+rho)/28)
        x=Rat(-1)
        L,l1,l2=x-2*F-3,x-F-1,x+F-4
        l3,l4=l1+2*L,l2+3*L
        T=l1*l2/L
        u=l1*l2*l3*l4/(L*L*x)
        B=kL*L
        S=c*B+lam*x
        a=B
        adjusted=(Lambda,w_src,a/u,*params[3:])
        E=Rat(1,57*w_src*Lambda)+xi*a+trace((1+rho)*df)
        C,K0=components((1+2*rho)*(s+h-W))
        J=trace(h+nu*(h+s+t))
        R=(J*J+a*(trace(df)+delta))/(Lr+kappa)
        P=S*S/a
        U=(K0*K0+P+J*Lr)/E
        V=C*C+P*U+a*B+eps*R*R+zeta*R*T+chi*x*x
        det=B*B-S*S
        G=(B*R*R-a*V*V)/det
        Y=(B*V*V-P*R*R)/det
        H=(B-S)**2-2*R*V+G*Y
        assert (B-S)**2*H==((B-S)**2-R*V)**2-a*B*(Y+S*G/a)**2
        flat=(v for pair in (x0,x1,W,s,t,h,w,m,z) for v in components(pair))
        values=(n,n*n,*flat,x,T,u,R,U,P,V,G,Y,B,B,B,B,1,1,H)
        subs=dict(zip(COORDS,map(Rat,values),strict=True))
        assert all(row.xreplace(subs)==0 for row in equations(adjusted))
        actual.append(n)
    return dict(params=params,x=-1,rows=26,checked_inputs=actual)


if __name__=='__main__':
    print(json.dumps([lifts(fixture) for fixture in FIXTURES],indent=2))
