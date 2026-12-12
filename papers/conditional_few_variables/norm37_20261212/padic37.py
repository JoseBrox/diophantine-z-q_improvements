#!/usr/bin/env python3
"""Independent local gate witnesses on genuine split E1 carrier fibers."""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

from sympy import Poly, QQ
from sympy.ntheory.modular import solve_congruence
from independent37 import COORDS, FIXTURES, equations

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'smooth_trace38_20261212'))
import padic38 as local
from padic38 import Padic, Slot, coefficients, contact, power, root_of_two


def plane(slots, n, params):
    _,_,_,B,p,k,Lambda = params
    r = []
    for slot in slots:
        if n:
            x,y = slot.multiple(n)
            r.append(n*y/x)
        else:
            r.append(Padic(1))
    F = B+p**k+Padic(1)/(29*197*421)
    F += Lambda*sum(r[i]**2/(4*slot.d0) for i,slot in enumerate(slots))
    zc,Tc,Q,u,Bc = contact(F,params)
    assert u.v==1 and Bc.v==0
    return r,(zc,Tc,Q,u,Bc)


def choose_label(slots, o, j, r, registers, torsion):
    p = local.P
    left,right = slots[o],slots[j]
    d = max(left.epsilon,right.epsilon)
    scale = power(d)
    precision = 2*d+1
    modulus = power(precision)
    A = (scale*left.theta*left.alpha).integer_residue(precision)
    B = (scale*right.alpha).integer_residue(precision)
    if (A+B)%p==0:
        return None
    t0 = A*pow(A+B,-1,p)%p
    if d==1:
        alpha = (p*left.alpha).integer_residue(1)
        theta = left.theta.integer_residue(1)
        L = (1+theta)*alpha*pow(t0,-1,p)%p
        u,Bc = registers[-2:]
        P = (Bc+u)**2/(7*u)
        target = -(p*P).integer_residue(1)*pow(L,-1,p)- (left.theta*r[o]-r[j]).integer_residue(1)
    else:
        target = 0
    C = scale*target
    t = t0
    for _ in range(precision.bit_length()+1):
        value = B*t+A*(t-1)+C*t*(t-1)
        der = B+A+C*(2*t-1)
        t = (t-value*pow(der,-1,modulus))%modulus
    assert (B*t+A*(t-1)+C*t*(t-1))%modulus==0
    c0,c1=left.annihilator,right.annihilator
    answer=solve_congruence((torsion*c0//2,c0),(1+torsion*c1//2,c1),(t,modulus))
    if answer is None:
        return None
    index,period=map(int,answer)
    return index,period,d


def evaluate(rows, values):
    residuals=[]
    for row in rows:
        val=Padic(0)
        for exponents, coeff in row:
            term=Padic(coeff.numerator)/coeff.denominator
            for coordinate,e in zip(values,exponents,strict=True):
                if e:
                    term *= coordinate**e
            val += term
        residuals.append(val.v)
    assert min(residuals)>=local.TARGET
    return min(residuals)


def translate(point,D,torsion):
    if not torsion:
        return point
    x,y=point
    return -D/x,D*y/(x*x)


def reference(slot,k,torsion):
    x,y=translate(slot.multiple(k),slot.D,torsion)
    z,_=translate(slot.multiple(k-1),slot.D,torsion)
    W=(y+slot.R[1])/(x-slot.R[0])
    return x,z,W


def moving(slot,k,n,W,orientation,torsion):
    if not n or not torsion:
        return slot.secant(k,n,W,orientation)
    U=translate(slot.multiple(n*k),slot.D,n%2)
    V=translate(slot.multiple(n*(k-1)),slot.D,n%2)
    x,y=slot.multiple(n)
    s,t=n*U[1]/U[0],n*V[1]/V[0]
    h=(s+t)*V[0]/(U[0]-V[0])
    w=(n*n/U[0])/h
    a,z,r,ps=n*n*x,n*n/x,n*y/x,h+s+t
    assert (-h-t-slot.D*w-r).v>=local.TARGET
    return s,t,h,w,a,z,r,ps


def lift(slots,rho,o,k,n,d,registers,rows,torsion):
    zc,Tc,Q,u,B = registers
    x0,x1,W = tuple(zip(*(reference(slot,k,torsion) for slot in slots),strict=True))
    moves = [moving(slot,k,n,W[i],'o' if i==o else 'r',torsion) for i,slot in enumerate(slots)]
    s,t,h,w,a,z,r,ps = tuple(zip(*moves,strict=True))
    db = [slot.theta**2*x0[i]-x1[i] for i,slot in enumerate(slots)]
    Delta = sum(db)
    E = u+sum(slot.rho*db[i] for i,slot in enumerate(slots))
    J = sum(h[i]-slot.theta*ps[i] for i,slot in enumerate(slots))
    L = sum(W)
    C,K = coefficients(*(s[i]+h[i]-W[i] for i in range(2)),rho)
    assert W[0].v==W[1].v==-d and L.v==-d and E.v==-2*d
    assert J.v>=0 and Delta.v>=-d and min(C.v,K.v)>=d
    A,S = 7*u,B+u
    R = (J*J+u*Delta)/E
    P = S*S/A
    U = (K*K+P+J*L)/E
    V = C*C+P*U
    det = B*B-S*S
    G = (B*R*R-A*V*V)/det
    Y = (B*V*V-P*R*R)/det
    H = u*u-2*R*V+G*Y
    e = H/(u*u)
    assert R.v>=2 and V.v>=1 and (e-1).v>=1
    assert (H-(u-R*V/u)**2+A*B*((Y+S*G/A)/u)**2).v>=local.TARGET
    root=Padic(1)
    for _ in range(8):
        root=(root+e/root)/2
    pole=u*root
    fields=(x0,x1,W,s,t,h,w,a,z)
    flat=(component for pair in fields for component in coefficients(*pair,rho))
    values=(Padic(n),Padic(n*n),*flat,zc,Tc,Q,u,R,P,U,V,G,Y,
            Padic(0),Padic(0),Padic(0),Padic(0),pole,pole,pole)
    return dict(n=n,o=o,d=d,vJ=J.v,vR=R.v,vV=V.v,vH=H.v,depth=evaluate(rows,values))


def replay(prime, root, annihilators, torsion=0):
    local.P=prime
    power.cache_clear()
    rho=root_of_two(root)
    slots=(Slot(rho,annihilators[0]),Slot(-rho,annihilators[1]))
    tests=[]
    for params in FIXTURES:
        rows=[tuple((e,Fraction(int(a.p),int(a.q))) for e,a in Poly(row,*COORDS,domain=QQ).terms())
              for row in equations(params)]
        current=[]
        for n in (0,1,2,-1 if prime==47 else -3):
            r,registers=plane(slots,n,params)
            for o in range(2):
                label=choose_label(slots,o,1-o,r,registers,torsion)
                if label is not None:
                    k,period,d=label
                    for offset in (0,1):
                        current.append(lift(slots,rho,o,k+offset*period,n,d,registers,rows,torsion))
        assert len(current)==16
        tests.append(dict(params=params,lifts=current))
    return dict(prime=prime,annihilators=annihilators,torsion=torsion,fixtures=tests)


if __name__=='__main__':
    if len(sys.argv)>1:
        p,r,c0,c1,*torsion=map(int,sys.argv[1:])
    else:
        p,r,c0,c1,torsion=176081,9633,43993,2753,[]
    print(json.dumps(replay(p,r,(c0,c1),*torsion),indent=2))
