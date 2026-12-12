#!/usr/bin/env python3
"""Independent local witnesses for the four primary and diagonal packet contacts."""

from fractions import Fraction
import json
from math import prod
from pathlib import Path
import sys

from sympy import Poly, QQ
from independent36 import COORDS,FIXTURES,equations

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'smooth_trace38_20261212'))
from padic38 import P as prime, TARGET, Padic, Slot, coefficients, crt, power, root_of_two


def chart(n,slots,params,contact):
    Lambda,w_src,a_factor,kL,c,lam,*_ = params
    if n:
        m,z = zip(*[(n*n*slot.multiple(n)[0],n*n/slot.multiple(n)[0]) for slot in slots],strict=True)
    else:
        m,z = (Padic(1),Padic(1)),(Padic(0),Padic(0))
    F = 57*w_src*Lambda*sum((m[i]-slot.D*z[i])/(4*slot.d0) for i,slot in enumerate(slots))
    roots=(F+1,4-F,(5*F+7)/3,(5*F+13)/4,2*F+3)
    x=roots[contact]+prime
    L=x-2*F-3
    l1,l2=x-F-1,x+F-4
    l3,l4=l1+2*L,l2+3*L
    T=l1*l2/L
    u=T*(T+2*l2+3*l1+6*L)/x
    B=kL*L
    S=c*B+lam*x
    a=a_factor*u
    assert (u-prod((l1,l2,l3,l4))/(L*L*x)).v>=TARGET
    assert (B-S).v==(B+S).v==0
    assert (B.v,T.v,a.v,S.v)==((1,-1,-2,0) if contact==4 else (0,T.v,1,0))
    return x,T,u,B,S,a


def ref_index(left,right,r,m):
    k,_=crt(((0,left.annihilator),(1,right.annihilator),(r,m)))
    return k


def state(slots,rho,params,shape,n,o,k):
    Lambda,w_src,_,_,_,_,xi,kappa,delta,eps,zeta,chi=params
    x,T,u,B,S,a=shape
    x0,x1,W=tuple(zip(*(s.reference(k) for s in slots),strict=True))
    moves=[slot.secant(k,n,W[i],'o' if i==o else 'r') for i,slot in enumerate(slots)]
    s,t,h,w,m,z,r,ps=tuple(zip(*moves,strict=True))
    ns=[-2-slot.rho for slot in slots]
    fields=(x0,x1,W,s,t,h,w,m,z)
    data=[ns[i]**2*x0[i]-x1[i] for i in range(2)]
    Dl=sum(data)
    J=sum(h[i]+ns[i]*ps[i] for i in range(2))
    Lr=sum((1-slot.rho)*W[i] for i,slot in enumerate(slots))
    E=Padic(1)/(57*w_src*Lambda)+xi*a+sum(slot.theta*data[i] for i,slot in enumerate(slots))
    C,K=coefficients(*((1+2*slot.rho)*(s[i]+h[i]-W[i]) for i,slot in enumerate(slots)),rho)
    return fields,Dl,J,Lr,E,C,K


def residue_data(left,right):
    d=max(left.epsilon,right.epsilon)
    assert d==1, 'this replay uses genuine depth-one starts'
    A=(prime*(-2-left.rho)*left.alpha).integer_residue(3)
    B=(prime*right.alpha).integer_residue(3)
    return A,B


def primary_label(slots,o):
    left,right=slots[o],slots[1-o]
    A,B=residue_data(left,right)
    if (A-B)%prime==0:
        return None
    mod=power(3)
    residue=A*pow(A-B,-1,mod)%mod
    return ref_index(left,right,residue,mod)


def diagonal_target(shape,params):
    x,T,u,B,S,a=shape
    eps,zeta,chi=params[-3:]
    c0=prime*(a*B+chi*x*x)
    c1=prime*zeta*T
    c2=Padic(prime*eps)
    assert c0.v==c1.v==0 and c2.v==1
    target=-c0/c1
    for _ in range(6):
        target-=(c2*target**2+c1*target+c0)/(2*c2*target+c1)
    assert target.v==0 and (c2*target**2+c1*target+c0).v>=TARGET
    return target


def diagonal_label(slots,rho,o,shape,params,n):
    left,right=slots[o],slots[1-o]
    A,B=residue_data(left,right)
    if (A-B)*(A+B)%prime==0:
        return None
    target=diagonal_target(shape,params)
    a=shape[-1]

    def objective(t,precision):
        k=ref_index(left,right,t,power(precision))
        fields,Dl,J,Lr,E,C,K=state(slots,rho,params,shape,n,o,k)
        f=prime**2*(Dl+params[8]+(J*J-target*(Lr+params[7]))/a)
        return f,E

    for sign in (-1,1):
        t=A*pow(A-sign*B,-1,prime)%prime
        for m in range(1,5):
            value,_=objective(t,m+1)
            plus,_=objective(t+power(m),m+1)
            assert value.v>=m
            f=value.integer_residue(m+1)//power(m)
            derivative=((plus-value).integer_residue(m+1)//power(m))%prime
            assert derivative
            t+=power(m)*(-f*pow(derivative,-1,prime)%prime)
        answer,E=objective(t,5)
        assert answer.v>=5
        if E.v==-2:
            return ref_index(left,right,t,power(5)),target,sign
    raise AssertionError('both orientations of the square ratio tie with xi*a')


def evaluate(rows,values):
    residuals=[]
    for row in rows:
        val=Padic(0)
        for exponents, coeff in row:
            term=Padic(coeff.numerator)/coeff.denominator
            for coordinate,e in zip(values,exponents,strict=True):
                if e:
                    term*=coordinate**e
            val+=term
        residuals.append(val.v)
    assert min(residuals)>=TARGET
    return min(residuals)


def lift(slots,rho,params,shape,n,o,contact,label,rows):
    _,_,_,_,_,_,_,kappa,delta,eps,zeta,chi=params
    x,T,u,B,S,a=shape
    k=label if contact<4 else label[0]
    fields,Dl,J,Lr,E,C,K=state(slots,rho,params,shape,n,o,k)
    R=(J*J+a*(Dl+delta))/(Lr+kappa)
    P=S*S/a
    U=(K*K+P+J*Lr)/E
    V=C*C+P*U+a*B+eps*R*R+zeta*R*T+chi*x*x
    determinant=B*B-S*S
    G=(B*R*R-a*V*V)/determinant
    Y=(B*V*V-P*R*R)/determinant
    H=(B-S)**2-2*R*V+G*Y
    correction=Y+S*G/a
    assert (((B-S)**2)*H-((B-S)**2-R*V)**2+a*B*correction**2).v>=TARGET
    assert (H/(B-S)**2-1).v>=1, (params,n,o,contact,Dl.v,J.v,Lr.v,E.v,C.v,K.v,R.v,U.v,V.v,G.v,Y.v,H.v)
    if contact==4:
        assert (R-label[1]).v>=2 and R.v==0 and V.v>=1 and correction.v>=2
    else:
        assert R.v>=1 and V.v>=0
    root=Padic(1)
    square=H/(B-S)**2
    for _ in range(8):
        root=(root+square/root)/2
    pole=(B-S)*root
    flat=(v for pair in fields for v in coefficients(*pair,rho))
    values=(Padic(n),Padic(n*n),*flat,x,T,u,R,U,P,V,G,Y,Padic(0),Padic(0),Padic(0),Padic(0),pole,pole,pole)
    return dict(n=n,o=o,contact=contact,sign=label[2] if contact==4 else None,
                r=R.v,v=V.v,h=H.v,depth=evaluate(rows,values))


def main():
    rho=root_of_two(9633)
    slots=(Slot(rho,43993),Slot(-rho,2753))
    tests=[]
    for params in FIXTURES:
        rows=[tuple((e,Fraction(int(a.p),int(a.q))) for e,a in Poly(row,*COORDS,domain=QQ).terms())
              for row in equations(params)]
        results=[]
        for n in (0,1,2,-1):
            for i in range(5):
                shape=chart(n,slots,params,i)
                for o in range(2):
                    label=primary_label(slots,o) if i<4 else diagonal_label(slots,rho,o,shape,params,n)
                    if label is not None:
                        results.append(lift(slots,rho,params,shape,n,o,i,label,rows))
        assert len(results)==40 and all(result['h']==0 for result in results)
        tests.append(dict(params=params,lifts=results))
    print(json.dumps(dict(prime=prime,annihilators=[slot.annihilator for slot in slots],fixtures=tests),indent=2))


if __name__=='__main__':
    main()
