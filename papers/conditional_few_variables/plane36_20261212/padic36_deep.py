#!/usr/bin/env python3
"""Replay plane36 with unequal raw formal depths at the actual split prime 47."""

from fractions import Fraction
from itertools import product
import json
from math import prod

from sympy import Poly, QQ
from sympy.ntheory.modular import solve_congruence

from independent36 import COORDS, FIXTURES, equations
from padic36 import Padic, Slot, TARGET, coefficients, evaluate, root_of_two
import padic38 as arithmetic

PRIME = 47
DEPTH = 2
INPUTS = (0, 1, 2, -1)


def chart(n, slots, params, contact):
    Lambda, w_src, a_factor, kL, c, lam, *_ = params
    if n:
        abscissae = [slot.multiple(n)[0] for slot in slots]
        if any(x.v for x in abscissae):
            return None, 'difference point is nonunit'
        terms = [n*n*(x-slot.D/x) for x, slot in zip(abscissae, slots, strict=True)]
    else:
        terms = [Padic(1), Padic(1)]
    F = 57*w_src*Lambda*sum(v/(4*slot.d0) for v, slot in zip(terms, slots, strict=True))
    roots = (F+1, 4-F, (5*F+7)/3, (5*F+13)/4, 2*F+3)
    x = roots[contact]+PRIME
    L = x-2*F-3
    l1 = x-F-1
    l2 = x+F-4
    l3 = l1+2*L
    l4 = l2+3*L
    B = kL*L
    S = c*B+lam*x
    if x.v or S.v or (B-S).v or (B+S).v:
        return None, 'contact collides with an excluded auxiliary line'
    expected = (0,0,0,0) if contact==4 else tuple(int(j==contact) for j in range(4))
    if tuple(l.v for l in (l1,l2,l3,l4)) != expected or L.v!=int(contact==4):
        return None, 'contact is not simple in this fixture'
    T = l1*l2/L
    u = T*(T+2*l2+3*l1+6*L)/x
    a = a_factor*u
    assert (u-prod((l1,l2,l3,l4))/(L*L*x)).v>=TARGET
    if contact==4:
        assert (B.v,T.v,a.v)==(1,-1,-2)
    else:
        assert (B.v,a.v)==(0,1) and T.v>=0
    return (x,T,u,B,S,a), None


def torsion_translate(point, D):
    x,y = point
    return -D/x,D*y/(x*x)


def reference(slot, k):
    x,y = torsion_translate(slot.multiple(k),slot.D)
    z,w = torsion_translate(slot.multiple(k-1),slot.D)
    W = (y+slot.R[1])/(x-slot.R[0])
    assert (W*(z-slot.R[0])-slot.R[1]+w).v>=TARGET
    return x,z,W


def moving(slot, n, k, W, orientation):
    if not n:
        return slot.secant(k, n, W, orientation)
    U = slot.multiple(n*k)
    V = slot.multiple(n*(k-1))
    if n%2:
        U,V = torsion_translate(U,slot.D),torsion_translate(V,slot.D)
    x,y = slot.multiple(n)
    s,t = n*U[1]/U[0],n*V[1]/V[0]
    h = (s+t)*V[0]/(U[0]-V[0])
    w = n*n/(U[0]*h)
    a,z,r,ps = n*n*x,n*n/x,n*y/x,h+s+t
    assert (-h-t-slot.D*w-r).v>=TARGET
    assert (r*r-a+slot.D*z).v>=TARGET
    return s,t,h,w,a,z,r,ps


def state(slots, rho, params, shape, n, o, k):
    Lambda,w_src,_,_,_,_,xi,*_ = params
    x0,x1,W = tuple(zip(*(reference(slot,k) for slot in slots),strict=True))
    moves = [moving(slot,n,k,W[i],'o' if i==o else 'r') for i,slot in enumerate(slots)]
    s,t,h,w,m,z,_,ps = tuple(zip(*moves,strict=True))
    nu = [-2-slot.rho for slot in slots]
    fields = (x0,x1,W,s,t,h,w,m,z)
    data = [nu[i]**2*x0[i]-x1[i] for i in range(2)]
    delta = sum(data)
    J = sum(h[i]+nu[i]*ps[i] for i in range(2))
    Lr = sum((1-slot.rho)*W[i] for i,slot in enumerate(slots))
    E = Padic(1)/(57*w_src*Lambda)+xi*shape[-1]+sum(slot.theta*data[i] for i,slot in enumerate(slots))
    C,K = coefficients(*((1+2*slot.rho)*(s[i]+h[i]-W[i]) for i,slot in enumerate(slots)),rho)
    return fields,delta,J,Lr,E,C,K


def diagonal_target(shape, params):
    x,T,_,B,_,a = shape
    eps,zeta,chi = params[-3:]
    c0 = PRIME*(a*B+chi*x*x)
    c1 = PRIME*zeta*T
    c2 = Padic(PRIME*eps)
    assert c0.v==c1.v==0 and c2.v==1
    target = -c0/c1
    for _ in range(7):
        target -= (c2*target**2+c1*target+c0)/(2*c2*target+c1)
    assert target.v==0 and (c2*target**2+c1*target+c0).v>=TARGET
    return target


def labels(slots, rho, params, shape, n, o, diagonal):
    left,right = slots[o],slots[1-o]
    b = 0 if left.epsilon < right.epsilon else 1
    A = (PRIME**DEPTH*(-2-left.rho)*left.alpha).integer_residue(2)
    B = (PRIME**DEPTH*right.alpha).integer_residue(2)
    c0,c1 = left.annihilator,right.annihilator
    target = diagonal_target(shape,params) if diagonal else None

    def index(z,precision):
        answer = solve_congruence((c0//2,c0),(1+c1//2,c1),(b+PRIME*z,PRIME**(precision+1)))
        assert answer is not None
        k,_ = map(int,answer)
        return k

    def objective(z,precision):
        k = index(z,precision)
        _,delta,J,Lr,*_ = state(slots,rho,params,shape,n,o,k)
        if diagonal:
            return PRIME**(2*DEPTH)*(delta+params[8]+(J*J-target*(Lr+params[7]))/shape[-1])
        return PRIME**DEPTH*J

    sign_choices = (-1,1) if diagonal else (1,)
    for sign in sign_choices:
        assert (A-sign*B)%PRIME
        leading = A*pow(A-sign*B,-1,PRIME**2)%PRIME**2
        assert leading%PRIME==b
        z = (leading-b)//PRIME
        assert z%PRIME
        need = DEPTH+4 if diagonal else DEPTH
        derivatives = []
        for m in range(1,need):
            value = objective(z,m+1)
            plus = objective(z+PRIME**m,m+1)
            assert value.v>=m, (params,n,o,diagonal,sign,m,value.v)
            residual = value.integer_residue(m+1)//PRIME**m
            derivative = ((plus-value).integer_residue(m+1)//PRIME**m)%PRIME
            assert derivative
            derivatives.append(derivative)
            z += PRIME**m*(-residual*pow(derivative,-1,PRIME)%PRIME)
        assert objective(z,need).v>=need
        k = index(z,need)
        left_depth = Padic(k).v
        right_depth = Padic(k-1).v
        assert (left_depth,right_depth)==(DEPTH-left.epsilon,DEPTH-right.epsilon)
        yield k,target,sign,(left_depth,right_depth),derivatives


def witness(slots, rho, params, shape, n, o, contact, label, rows):
    k,target,sign,index_depths,derivatives = label
    _,_,_,_,_,_,_,kappa,delta0,eps,zeta,chi = params
    x,T,u,B,S,a = shape
    fields,delta,J,Lr,E,C,K = state(slots,rho,params,shape,n,o,k)
    assert all(v.v==-DEPTH for v in fields[2])
    assert Lr.v==-DEPTH and E.v==-2*DEPTH and min(C.v,K.v)>=DEPTH
    R = (J*J+a*(delta+delta0))/(Lr+kappa)
    P = S*S/a
    U = (K*K+P+J*Lr)/E
    V = C*C+P*U+a*B+eps*R*R+zeta*R*T+chi*x*x
    det = B*B-S*S
    G = (B*R*R-a*V*V)/det
    Y = (B*V*V-P*R*R)/det
    H = (B-S)**2-2*R*V+G*Y
    correction = Y+S*G/a
    assert ((B-S)**2*H-((B-S)**2-R*V)**2+a*B*correction**2).v>=TARGET
    quotient = H/(B-S)**2
    assert (quotient-1).v>=1 and H.v==0
    if contact==4:
        assert (R-target).v>=2 and R.v==0 and V.v>=1 and correction.v>=2
    else:
        assert J.v>=0 and delta.v>=-DEPTH and R.v>=1 and V.v>=0
    root = Padic(1)
    for _ in range(8):
        root = (root+quotient/root)/2
    pole = (B-S)*root
    flat = (v for pair in fields for v in coefficients(*pair,rho))
    vals = (Padic(n),Padic(n*n),*flat,x,T,u,R,U,P,V,G,Y,Padic(0),Padic(0),Padic(0),Padic(0),pole,pole,pole)
    return dict(n=n,o=o,contact=contact,sign=sign if contact==4 else None,k=k,
                index_depths=index_depths,derivative_mod_47=derivatives[0],
                vE=E.v,vR=R.v,vV=V.v,vH=H.v,depth=evaluate(rows,vals))


def main():
    arithmetic.P = PRIME
    arithmetic.power.cache_clear()
    rho = root_of_two(7)
    slots = (Slot(rho,6),Slot(-rho,8))
    assert tuple(slot.epsilon for slot in slots)==(1,2)
    for slot, proper_divisors in zip(slots,((2,3),(4,)),strict=True):
        middle = slot.multiple(slot.annihilator//2)
        assert all(coordinate.v>0 for coordinate in middle)
        assert all(slot.multiple(j)[0].v>=0 for j in proper_divisors)
    tests = []
    for params in FIXTURES:
        rows = [tuple((e,Fraction(int(a.p),int(a.q))) for e,a in Poly(row,*COORDS,domain=QQ).terms())
                for row in equations(params)]
        cases,skipped = [],[]
        for n,i in product(INPUTS,range(5)):
            shape,problem = chart(n,slots,params,i)
            if problem:
                skipped.append(dict(n=n,contact=i,reason=problem))
                continue
            for o in range(2):
                for label in labels(slots,rho,params,shape,n,o,i==4):
                    cases.append(witness(slots,rho,params,shape,n,o,i,label,rows))
        tests.append(dict(params=params,lifts=cases,skipped=skipped))
    all_lifts = [row for fixture in tests for row in fixture['lifts']]
    diagonal = [row for row in all_lifts if row['contact']==4]
    assert {row['o'] for row in diagonal}=={0,1} and {row['sign'] for row in diagonal}=={-1,1}
    assert {row['index_depths'] for row in diagonal}=={(0,1),(1,0)}
    assert {row['n']==0 for row in diagonal}=={False,True}
    print(json.dumps(dict(prime=PRIME,annihilators=[slot.annihilator for slot in slots],
                          raw_depths=[slot.epsilon for slot in slots],matched_depth=DEPTH,
                          torsion_translate='T0',checked=len(all_lifts),diagonal=len(diagonal),
                          min_depth=min(row['depth'] for row in all_lifts),fixtures=tests),indent=2))


if __name__=='__main__':
    main()
