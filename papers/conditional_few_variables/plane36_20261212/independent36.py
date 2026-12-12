#!/usr/bin/env python3
"""Independent exact reconstruction of the five-contact 36-variable quartic."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd

from sympy import Poly, QQ, Rational as Rat, symbols

NAMES = ('X X2 x00 x01 x10 x11 W0 W1 s0 s1 t0 t1 h0 h1 ws0 ws1 a0c a1c z0 z1 '
         'x T u Rg Ug Pg Vg Gg Yg Pp Qp pp qp Kp Up Vp')
COORDS = symbols(NAMES)
FIXTURES = ((29,1,7,1,2,1,2,1,3,-7,5,11), (197,2,11,2,3,2,3,2,5,-11,7,13),
            (421,3,13,3,4,3,5,3,7,-13,11,17))
rho = symbols('rho')


def kcoord(expression):
    rem = Poly(expression,rho).rem(Poly(rho*rho-2,rho))
    return rem.nth(0),rem.nth(1)


def tr(expression):
    return 2*kcoord(expression)[0]


def plane(x,F):
    L = x-2*F-3
    l1 = x-F-1
    l2 = x+F-4
    l3 = l1+2*L
    l4 = l2+3*L
    shift = 2*l2+3*l1+6*L
    return L,(l1,l2,l3,l4),shift


def equations(params):
    Lambda,w_src,a_factor,kL,c,lam,xi,kappa,delta,eps,zeta,chi = params
    X,X2 = COORDS[:2]
    x0,x1,W,s,t,h,w,m,z = (j+rho*k for j,k in zip(COORDS[2:20:2],COORDS[3:20:2],strict=True))
    x,T,u,R,U,P,V,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp = COORDS[20:]
    a0,b0,D = 24-16*rho,-2+7*rho/2,-4*(3-rho)**2
    ps = h+s+t
    fields = (x0+x1+a0-W*W,x0*x1-a0*(W+b0)**2,m-h*ps,
              D*w*(h+ps)+t*t-(s-t)*h,z-w*(s-t-D*w),m*z-X2**2)
    rows = [X2-X*X,*(v for f in fields for v in kcoord(f))]
    source_scale = 57*w_src*Lambda
    F = source_scale*tr((3+rho)*(m-D*z)/28)
    L,(l1,l2,_,_),shift = plane(x,F)
    B = kL*L
    S = c*B+lam*x
    a = a_factor*u
    mu,nu,alpha,gamma,lamW = 1,-2-rho,1+2*rho,1+rho,1-rho
    C,K = kcoord(alpha*(s+h-W))
    J = tr(mu*h+nu*ps)
    delta_field = nu**2*x0-mu**2*x1
    E = Rat(1,source_scale)+xi*a+tr(gamma*delta_field)
    Lr = tr(lamW*W)
    H = (B-S)**2-2*R*V+G*Y
    rows += [L*T-l1*l2,x*u-T*(T+shift), R*(Lr+kappa)-J*J-a*(tr(delta_field)+delta),
             E*U-K*K-P-J*Lr,V-C*C-P*U-a*B-eps*R*R-zeta*R*T-chi*x*x,
             a*P-S*S,B*G+a*Y-R*R,P*G+B*Y-V*V,pp*pp-a*Pp,qp*qp-a*Qp,Up*Vp-H,
             (B+Pp)*Up-(B+Qp)*Kp,(B-Pp)*Vp-(B-Qp)*Kp]
    return rows


def expansion(fixture):
    rows = [Poly(e,*COORDS,domain=QQ).clear_denoms(convert=True)[1] for e in equations(fixture)]
    support = [{e:int(c) for e,c in row.terms()} for row in rows]
    out = Counter()
    for row in support:
        for (e,c),(f,d) in product(row.items(),repeat=2):
            out[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in out.items() if c}
    active = {i for e in out for i,k in enumerate(e) if k}
    assert len(rows)==26 and all(row.total_degree()==2 for row in rows)
    assert len(active)==len(COORDS)==36 and max(map(sum,out))==4
    assert gcd(*out.values())==out[(4,)+(0,)*35]==1
    digest = sha256(json.dumps(sorted(out.items()),separators=(',',':')).encode()).hexdigest()
    return dict(fixture=fixture,variables=len(active),rows=len(rows),degree=4,content=1,
                terms=len(out),largest=max(map(abs,out.values())),digest=digest)


def identities():
    a,B,S,G,Y,x,F = symbols('a B S G Y x F')
    P = S*S/a
    R2,V2 = B*G+a*Y,P*G+B*Y
    A = Y+S*G/a
    assert (R2*V2-a*B*A*A-(B-S)**2*G*Y).expand()==0
    assert ((B+S)*A-V2-S*R2/a).expand()==0
    L,(l1,l2,l3,l4),shift = plane(x,F)
    assert (l3*l4-l1*l2-L*shift).expand()==0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare',help='JSON receipt emitted by the other implementation')
    args = parser.parse_args()
    identities()
    actual = [expansion(params) for params in FIXTURES]
    if args.compare:
        with open(args.compare) as source:
            payload = json.load(source)
        expected = payload['fixtures'] if isinstance(payload,dict) else payload
        for got,want in zip(actual,expected,strict=True):
            assert list(got['fixture'])==want['fixture']
            for k in ('variables','rows','degree','content','terms','largest','digest'):
                assert got[k]==want[k], (k,got[k],want[k])
    print(json.dumps(dict(fixtures=actual,compared=bool(args.compare)),indent=2))


if __name__=='__main__':
    main()
