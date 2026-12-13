#!/usr/bin/env python3
"""Independent sparse replay of the smooth 38-coordinate quartic."""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
from random import Random

from sympy import Matrix, Poly, QQ, Rational as R, symbols


NAMES = ('X X2 x00 x01 x10 x11 W0 W1 s0 s1 t0 t1 h0 h1 ws0 ws1 a0c a1c z0 z1 '
         'zc Tc Qc u Rstar Pg Vg Yg Zg Gg Tp Pp Qp pp qp Kp Up Vp')
COORDINATES = symbols(NAMES)
FIXTURES = ((10,6604229,0,50,2,11,13),(2405183,4199056,5,51,3,13,17),
            (4810356,1793883,6,52,5,17,19))


def mul(lhs,rhs):
    a,b=lhs
    c,d=rhs
    return a*c+2*b*d,a*d+b*c


def add(*operands):
    return tuple(map(sum,zip(*operands,strict=True)))


def sub(lhs,rhs):
    return tuple(a-b for a,b in zip(lhs,rhs,strict=True))


def forms(fixture,F,zc,Tc):
    r,g,y1=fixture[:3]
    x,y=symbols('x y')
    G=(5-r-y)*(1+g*(x-r))-(x-r)
    N=(x-r)*(y-y1)
    basis=(1,y,x,x*y)

    def vector(f):
        a=Poly(f,x,y)
        return [a.coeff_monomial(b) for b in basis]

    selected=[vector(G),vector(N)]
    for monomial in basis:
        vector_m=vector(monomial)
        if Matrix(selected+[vector_m]).rank()>len(selected):
            selected.append(vector_m)
    assert len(selected)==4
    m00,m01,m10,m11=Matrix(selected).inv()*Matrix([1,F,zc,Tc])
    L=5*m00-m01-m10
    simple=[m11-i*(m01+m10)+i*i*m00 for i in (1,2,4,3)]
    assert (simple[2]-simple[0]-3*L).expand()==0
    assert (simple[3]-simple[1]-L).expand()==0
    determinant=m00*m11-m10*m01
    return determinant,L,simple


def build(fixture):
    r,g,y1,B,p,k,Lambda=fixture
    X,X2=COORDINATES[:2]
    x0,x1,W,s,t,h,w,a,z=(COORDINATES[j:j+2] for j in range(2,20,2))
    zc,Tc,Qc,u,Rstar,Pg,Vg,Yg,Zg,Gg,Tp=COORDINATES[20:31]
    Pp,Qp,pp,qp,Kp,Up,Vp=COORDINATES[31:]
    step=(24,-16)
    step_slope=(-2,R(7,2))
    curve=(-44,24)
    ref_sum=sub(add(x0,x1,step),mul(W,W))
    ref_product=sub(mul(x0,x1),mul(step,mul(add(W,step_slope),add(W,step_slope))))
    ps=add(h,s,t)
    Dw=mul(curve,w)
    moving=(sub(a,mul(h,ps)),
            add(mul(add(h,ps),Dw),mul(sub(t,s),h),mul(t,t)),
            sub(z,mul(w,sub(sub(s,t),Dw))),
            sub(mul(a,z),(X2**2,0)))

    F=B+R(1,29*197*421)+p**k+Lambda*((3*a[0]+2*a[1])/14+6*z[0]-4*z[1])
    determinant,L,(l1,l2,l3,l4)=forms(fixture,F,zc,Tc)
    Cstar=prod((r-i)*(5-r-i) for i in (1,2,4,3))
    contact=determinant,L*Qc-l1*l2,L*u-Cstar*Qc*(Qc+l1+3*l4)

    C0,C1=sub(add(s,h),W)
    J=2*(h[0]-ps[0]-2*ps[1])
    r0=-h[0]-t[0]+44*w[0]-48*w[1]
    r1=-h[1]-t[1]-24*w[0]+44*w[1]
    norm=(J-2*r1)**2-2*(R(1,4)+r0+2*r1)**2+29*(w[0]*w[0]-2*w[1]*w[1])
    D0,D1=6*x0[0]+8*x0[1],2*x1[0]
    gate=(Rstar*D0-norm-u*(D0-D1),u*Pg-Rstar**2,Vg-Pg-C0**2,u*Yg-Vg**2,
          u*Zg-C1**2-u-2*Rstar*W[0],Gg-Yg-Zg**2-2*u**2,(Tp-u)*Gg-u**2)
    pole=(pp**2-7*u*Pp,qp**2-7*u*Qp,Up*Vp-Tp**2+7*u*L,
          (L+Pp)*Up-(L+Qp)*Kp,(L-Pp)*Vp-(L-Qp)*Kp)
    return (X2-X*X,*ref_sum,*ref_product,*(v for pair in moving for v in pair),*contact,*gate,*pole)


def evaluate(row,values,mod):
    return sum(c*prod(pow(x,k,mod) for x,k in zip(values,e,strict=True) if k) for e,c in row.items())%mod


def report(fixture):
    rows=[Poly(f,*COORDINATES,domain=QQ).clear_denoms(convert=True)[1] for f in build(fixture)]
    assert len(rows)==28 and all(f.total_degree()==2 for f in rows)
    out=defaultdict(int)
    integer_rows=[]
    for row in rows:
        terms={e:int(c) for e,c in row.as_dict().items()}
        integer_rows.append(terms)
        for (e,c),(f,d) in product(terms.items(),repeat=2):
            out[tuple(a+b for a,b in zip(e,f,strict=True))]+=c*d
    out={e:c for e,c in out.items() if c}
    assert out==sum((f*f for f in rows),rows[0]*0).as_dict()
    assert max(map(sum,out))==4 and gcd(*out.values())==out[(4,)+(0,)*37]==1
    assert len({i for e in out for i,k in enumerate(e) if k})==len(COORDINATES)==38
    rng=Random(fixture[4])
    for mod,_ in product((7,29,193,421,1009),range(5)):
        values=[rng.randrange(mod) for _ in COORDINATES]
        assert evaluate(out,values,mod)==sum(evaluate(r,values,mod)**2 for r in integer_rows)%mod
    standard=sha256(json.dumps(sorted(out.items()),separators=(',',':')).encode()).hexdigest()
    return dict(fixture=fixture,variables=len(COORDINATES),rows=len(rows),degree=4,content=1,
                terms=len(out),largest=max(map(abs,out.values())),digest=standard,
                modular_checks=25,input_coefficient=1)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--receipt',type=Path)
    args=parser.parse_args()
    reports=[report(fixture) for fixture in FIXTURES]
    if args.receipt is not None:
        expected=[item for item in map(json.loads,args.receipt.read_text().splitlines()) if 'fixture' in item]
        for actual,other in zip(reports,expected,strict=True):
            assert list(actual['fixture'])==other['fixture']
            assert all(actual[k]==other[k] for k in ('digest','variables','rows','degree','content','terms','largest'))
    print(json.dumps(reports,indent=2))


if __name__=='__main__':
    main()
