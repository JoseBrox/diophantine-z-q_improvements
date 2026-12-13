#!/usr/bin/env python3
"""Exact compiler, independent expansion and rational zero for Unscaled Surface 36."""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod
from random import Random
from sympy import Poly, QQ, Rational as Q, symbols
from check_direction import split_direction, inert_direction

VARS=symbols('X r0 r1 e0 e1 w0 w1 f0 f1 g0 g1 Z0 Z1 s0 s1 t0 t1 L0 L1 A P B Tg Rg Vg G Yg Pp Qp pp qp Kp Up Vp Qsrc Fsrc')
rho=symbols('rho')
def split(x):
    p=Poly(x,rho).rem(Poly(rho*rho-2,rho));return p.nth(0),p.nth(1)
def tr(x):return 2*split(x)[0]
def norm(x):
    a,b=split(x);return a*a-2*b*b

def build(large=307,q=1249,rstar=(1,0),cstar=273538):
    W=VARS[0]
    r,e,w,f,g,Z,s,t,L=(VARS[j]+rho*VARS[j+1] for j in range(1,19,2))
    A,P,B,Tg,Rg,Vg,G,Yg,Pp,Qp,pp,qp,Kp,Up,Vp,Qsrc,Fsrc=VARS[19:]
    D=w+r/2;theta=-1;Gamma=3*(7-4*rho)**2;b=12-7*rho
    gamma=Q(7**10,1+120*7**10);mu=Q(1,large*q);kappa=Q(7*q,3*large)
    carrier=(r*e-2*Gamma*W*W,4*w*w-r*r-e*e/Gamma,
             f*g+1+4*(theta+Gamma/theta)*Z,(f+g)**2-16*b*b*Z*(1+4*theta*Z),
             theta*s*s-L*(L+r),theta*t*t-L*(L+2*D)-r*D)
    G0,G1=split(Gamma);iGamma=(G0-G1*rho)/(G0*G0-2*G1*G1)
    carrier=carrier[:1]+(4*w*w-r*r-e*e*iGamma,)+carrier[2:]
    N1,N2,N3=(a*A+P/a+1 for a in (1,3,7))
    contact=(Qsrc-norm(D),large*Fsrc-Qsrc**2,4*A*P-1+Fsrc**2,B*N3-kappa*N1*N2)
    for a,Ni in zip((1,3,7),(N1,N2,N3),strict=True):
        assert (4*a*A*Ni-((2*a*A+1)**2-Fsrc**2)-contact[2]).expand()==0
    c1,c2,c3=[a+1+Q(1,4*a) for a in (1,3,7)]
    Bzero=kappa*c1*c2/c3;Tzero=gamma**2/Bzero
    C1=-4-mu*(Bzero+Tzero);C2=-4-2*mu*(Bzero+Tzero)
    S=gamma*A;J,M=tr(theta*(s+t-f)),tr(rho*theta*(s+t+f))
    Kc,N=tr(theta*(s-t-g)),tr(theta*(g+1))
    Hc=(VARS[1]-rstar[0])**2+cstar*(VARS[2]-rstar[1])**2
    Phi=mu*A*(B+Tg)+mu**3*Hc
    gate=(B*Tg-S*S,A*G+B*Yg-Rg**2,Tg*G+A*Yg-Vg**2,
          M*Rg-J*J-Phi-C1,N*Vg-Kc*Kc-2*Phi-mu**3*W*W-C2)
    H=(A-S)**2-2*Rg*Vg+G*Yg
    terminal=(pp*pp-B*Pp,qp*qp-B*Qp,Up*Vp-H,(A+Pp)*Up-(A+Qp)*Kp,(A-Pp)*Vp-(A-Qp)*Kp)
    rows=(*(z for eq in carrier for z in split(eq)),*contact,*gate,*terminal)
    z=1-gamma
    zero=(0,*rstar,0,0,-Q(rstar[0],2),-Q(rstar[1],2),1,0,-1,0,0,0,0,0,0,0,0,0,
          1,Q(1,4),Bzero,Tzero,0,0,0,0,0,0,0,0,z,z,z,0,0)
    assert len(VARS)==len(zero)==36
    assert all(eq.subs(dict(zip(VARS,zero,strict=True)))==0 for eq in rows)
    return rows

def main():
    rows=[Poly(r,*VARS,domain=QQ).clear_denoms(convert=True)[1].primitive()[1] for r in build()]
    assert len(rows)==26 and max(r.total_degree() for r in rows)==2
    out=Counter();dicts=[]
    for row in rows:
        terms={e:int(c) for e,c in row.as_dict().items()};dicts.append(terms)
        for (e,c),(f,d) in product(terms.items(),repeat=2):
            out[tuple(a+b for a,b in zip(e,f,strict=True))]+=c*d
    out={e:c for e,c in out.items() if c};assert out==sum((r*r for r in rows),rows[0]*0).as_dict()
    content=gcd(*out.values());assert content>0
    assert max(map(sum,out))==4 and len({i for e in out for i,k in enumerate(e) if k})==36
    rng=Random(307)
    def evaluate(terms,values,mod):
        return sum(c*prod(pow(x,k,mod) for x,k in zip(values,e,strict=True) if k) for e,c in terms.items())%mod
    for p,_ in product((7,29,193,421,1009),range(5)):
        vals=[rng.randrange(p) for _ in VARS]
        assert evaluate(out,vals,p)==sum(evaluate(r,vals,p)**2 for r in dicts)%p
    out={e:c//content for e,c in out.items()}
    payload=json.dumps(sorted(out.items()),separators=(',',':')).encode()
    print(json.dumps(dict(variables=36,rows=26,degree=4,terms=len(out),content=gcd(*out.values()),
        content_before_division=content,input_X4=out[(4,)+(0,)*35],zero_verified=True,modular_checks=25,sha256=sha256(payload).hexdigest()),indent=2))

if __name__=='__main__':main()
