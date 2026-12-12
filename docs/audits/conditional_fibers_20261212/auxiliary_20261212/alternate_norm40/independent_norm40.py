#!/usr/bin/env python3
"""Independent exact expansion of the alternate forty-coordinate norm quartic."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd

from sympy import Poly, QQ, Rational as Rat, symbols

NAMES = ('X X2 S0 S1 T0 T1 A0 A1 s0 s1 t0 t1 h0 h1 w0 w1 a0 a1 z0 z1 '
         'DF Ac Tc u l Mr Rstar P0 P1 V0 V1 G Y Pp Qp pp qp Kp Up Vp')
COORDS = symbols(NAMES)
FIXTURES = ((29,1,2901,2), (197,3,19702,3), (421,5,42101,4))
rho = symbols('rho')


def components(expression):
    p = Poly(expression,rho).rem(Poly(rho*rho-2,rho))
    return p.nth(0),p.nth(1)


def tr(expression):
    return 2*components(expression)[0]


def norm(expression):
    return components(expression*expression.subs(rho,-rho))[0]


def equations(params):
    q,c,B,f = params
    X,X2 = COORDS[:2]
    S,T,A,s,t,h,w,a,z = (j+rho*k for j,k in zip(COORDS[2:20:2],COORDS[3:20:2],strict=True))
    DF,Ac,Tc,u,l,Mr,R,P0,P1,V0,V1,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp = COORDS[20:]
    a0,b,D = 1+rho,4-2*rho,11-6*rho
    Br,Er,ps = A+S+T,-A-T-b,h+s+t
    rows = [X2-X*X]
    for row in (A*Br-a0,Er*(S+A+b)-a0+b*b,a-h*ps,
                D*w*(h+ps)-(s-t)*h+t*t,z-w*(s-t-D*w),a*z-X2**2):
        rows.extend(components(row))
    weight = Rat(q*q,10**6)*(2+rho)
    F = B+Rat(1,q)+c*X2+tr(weight*(a-D*z))
    N = Rat(2*f,1+f*f)*(DF-2)+Rat(2*(1-f*f),1+f*f)*F
    L2,L3,L4 = [Tc-i*(N+i*DF) for i in (2,3,4)]
    rows += [DF-1-F*F,DF*Tc-Ac*(Ac-N),u*L4-5*q*L2*L3,u*l-1]
    r = -h-t-D*w
    C0,C1 = components(s+h-A-Br-b)
    shadow = b-r
    J = tr(ps-Br)
    O = u+l+2
    Z = Tc-(10*N+32*DF)/3
    zeta = 7*u
    H = 1-2*V0*V1+9*G*Y
    rows += [Z*Mr-norm(Er),R-O*Mr-norm(A)-3*norm(Br),Z*P0-C0*C0,Z*P1-C1*C1,
             Z*V0-R*R-O*P0-2*DF*DF,Z*V1-norm(J-shadow)-O*P1,
             G-V0*V0+zeta*Y,Y-V1*V1+Rat(4,7)*l*G,
             pp*pp-zeta*Pp,qp*qp-zeta*Qp,Up*Vp-H,
             (1+Pp)*Up-(1+Qp)*Kp,(1-Pp)*Vp-(1-Qp)*Kp]
    return rows


def compile_system(fixture):
    rows = [Poly(e,*COORDS,domain=QQ).clear_denoms(convert=True)[1] for e in equations(fixture)]
    assert len(rows)==30 and all(row.total_degree()==2 for row in rows)
    terms = [dict((e,int(c)) for e,c in row.terms()) for row in rows]
    out = Counter()
    for row in terms:
        for (e,c),(f,d) in product(row.items(),repeat=2):
            out[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in out.items() if c}
    active = {i for e in out for i,k in enumerate(e) if k}
    assert len(active)==len(COORDS)==40 and gcd(*out.values())==out[(4,)+(0,)*39]==1
    assert max(map(sum,out))==4
    return terms,out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare',action='store_true',help='compare every coefficient with the producer')
    args = parser.parse_args()
    if args.compare:
        from verify_norm40_20261212 import compiler,parameters
    tests = []
    for fixture in FIXTURES:
        rows,expanded = compile_system(fixture)
        if args.compare:
            producer_rows,producer_sum = compiler(parameters(fixture))
            assert all(row==dict(other) for row,other in zip(rows,producer_rows,strict=True))
            assert expanded==dict(producer_sum)
        support = sorted(expanded.items())
        digest = sha256(json.dumps(support,separators=(',',':')).encode()).hexdigest()
        tests.append(dict(fixture=fixture,variables=len(COORDS),rows=len(rows),degree=4,content=1,
                          terms=len(expanded),largest=max(map(abs,expanded.values())),digest=digest))
    print(json.dumps(dict(fixtures=tests,compared=args.compare),indent=2))


if __name__=='__main__':
    main()
