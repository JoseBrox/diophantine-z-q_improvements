#!/usr/bin/env python3
"""Independent exact expansion and geometry for the nine-line sextic."""

from collections import defaultdict
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd, prod
from random import Random

from sympy import Matrix, Poly, Rational as R, expand, symbols

from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'balanced_quartic41_20261212'))
sys.path.insert(0, str(here.parent / 'sextic30_20261212'))
from independent41 import D, add, b as step_b, multiply, norm, scale, trace
from independent import Br, Vr, FIELDS, system as long_system
from independent import X, eval_mod

F, y, T, u, P, Rstar, b0, b1, L, Up, Vp, Wp, pp, qp = RATIONAL = symbols(
    'F y T u P Rstar b0 b1 L Up Vp Wp pp qp')
COORDINATES = (X, *Br, *Vr, *(v for pair in FIELDS for v in pair), *RATIONAL)
FIXTURES = (43, 1), (211, 2), (379, 3)


def geometry_check():
    a,b,c = symbols('a b c')
    contacts = tuple(product((1,2,3),(5,8,13)))
    equations = {(i,j):-a+j*b+i*c for i,j in contacts}
    cyclic = [prod(equations[(i+1, (5,8,13)[(i+d)%3])] for i in range(3)) for d in range(3)]
    targets = set(map(expand, (b*c*(-11*a+103*b+17*c), b*c*(-13*a+89*b+29*c))))
    assert {expand(e-cyclic[0]) for e in cyclic[1:]} == targets
    concurrence = []
    for trio in combinations(contacts,3):
        if Matrix([[-1,j,i] for i,j in trio]).det()==0:
            concurrence.append(trio)
            assert len({i for i,j in trio})==1 or len({j for i,j in trio})==1
    assert len(concurrence)==6
    return len(concurrence)


def system(q,m):
    a=1+3*F+m*y
    b=2-F+y
    c=-3+5*F+2*y
    A=b*c
    kap=prod(-m+j+2*i for i,j in product((1,2,3),(5,8,13)))
    eta=R(3*q*kap*kap,16)
    k=3*q*kap
    lines=[-a+j*b+i*c for i,j in zip((1,2,3),(5,8,13),strict=True)]
    s,t,h,w,z=FIELDS
    r=scale(-1,add(h,t,multiply(D,w)))
    gain=(X+trace(multiply((2,1),r)))**2+q*q*(m*X*X+trace(multiply((3,1),multiply(r,r))))
    c0,c1=add(s,h,scale(-1,Vr),step_b)
    J=trace(add(h,s,t,scale(-1,Br)))
    return (
        *long_system(q,1,1,(2,1),0,1)[:8],
        F-(100*q+m)-R(1,q*q)-gain,
        A*T-prod(lines), A*u-k*T*(T-11*a+103*b+17*c)*(T-13*a+89*b+29*c),
        P*norm(Br)-1, Rstar*norm(Vr)-(1+u)*norm(Br)-u*(u-eta*b)*P,
        u*u*b0-Rstar*Rstar-u*c0*c0, u*(1+u)*b1-u*(J*J+F*F)-c1*c1,
        u*b*L-b0*b0-u*b1*b1,
        Vp*Wp-c*c+7*u*L*L, Up*Up-Vp*Vp-7*u*pp*pp, Up*Up-Wp*Wp-7*u*qp*qp,
    )


def report(q,m):
    rows=[]
    independent=defaultdict(int)
    combined=0
    for e in system(q,m):
        r=Poly(e,*COORDINATES).clear_denoms(convert=True)[1]
        terms=r.as_dict()
        assert terms and r.total_degree()<=3
        rows.append(terms)
        combined+=r*r
        for (m1,c1),(m2,c2) in product(terms.items(),repeat=2):
            independent[tuple(a+b for a,b in zip(m1,m2,strict=True))]+=c1*c2
    terms={m:int(c) for m,c in independent.items() if c}
    assert combined.as_dict()==terms and combined.total_degree()==6
    assert len(COORDINATES)==len({i for m in terms for i,e in enumerate(m) if e})==29
    assert len(rows)==19 and gcd(*terms.values())==terms[(6,)+(0,)*28]==1
    rng=Random(q)
    for p,_ in product((2,3,7,q,1009),range(5)):
        v=[rng.randrange(p) for _ in COORDINATES]
        assert eval_mod(terms,v,p)==sum(eval_mod(r,v,p)**2 for r in rows)%p
    digest=sha256(json.dumps(sorted(terms.items()),separators=(',',':')).encode()).hexdigest()
    return dict(q=q,m=m,variables=29,rows=len(rows),degree=6,content=1,terms=len(terms),
                sha256_terms=digest, modular_checks=25)


if __name__=='__main__':
    checks = dict(status='PASS', triple_points=geometry_check(), fixtures=[report(*f) for f in FIXTURES])
    receipts = (here / 'sextic29_receipt.jsonl').read_text().splitlines()
    for row, receipt in zip(checks['fixtures'], receipts[1:], strict=True):
        assert row['sha256_terms'] == json.loads(receipt)['digest']
    assert checks == json.loads((here / 'independent_sextic29.json').read_text())
    print(json.dumps(checks, indent=2))
