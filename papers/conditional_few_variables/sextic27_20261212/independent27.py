#!/usr/bin/env python3
"""Independent exact expansion of the 27-coordinate secant compression."""

from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd
from random import Random

from sympy import Poly, Rational as R, expand, symbols

from pathlib import Path
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'balanced_quartic41_20261212'))
sys.path.insert(0, str(here.parent / 'sextic29_20261212'))
from independent41 import D, add, b as step_b, multiply, norm, scale, trace
from independent29 import FIXTURES, X, RATIONAL, Br, Vr, geometry_check, system as long_system
from independent29 import eval_mod

ELL, PSEC, RSEC, GSEC = FIELDS = tuple(symbols(f'{n}0 {n}1') for n in ('ell','p','r','g'))
COORDINATES = (X, *Br, *Vr, *(v for pair in FIELDS for v in pair), *RATIONAL)


def system(q,m):
    F, y, T, u, P, Rstar, b0, b1, L, Up, Vp, Wp, pp, qp = RATIONAL
    short = long_system(q,m)
    a = add(multiply(RSEC,RSEC),scale(X,GSEC))
    secant = add(multiply(PSEC,multiply(ELL,ELL)),
                 scale(-1,multiply(add(multiply(PSEC,PSEC),a),add(ELL,RSEC))),
                 scale(-1,multiply(PSEC,a)))
    difference = add(multiply(GSEC,a),scale(-X**3,D))
    gain = (X+trace(multiply((2,1),RSEC)))**2 + q*q*(m*X*X+trace(multiply((3,1),multiply(RSEC,RSEC))))
    source = F-(100*q+m)-R(1,q*q)-gain
    c0,c1 = add(ELL,scale(-1,Vr),step_b)
    J = trace(add(PSEC,scale(-1,Br)))
    return (*short[:2], *secant, *difference, source, *short[9:13],
            u*u*b0-Rstar*Rstar-u*c0*c0, u*(1+u)*b1-u*(J*J+F*F)-c1*c1,
            *short[15:])


def symbolic_secant():
    ell,p,h,r,g,X=symbols('ell p h r g X')
    a=h*p
    w=ell-h-p-r
    s=ell-h
    t=p-ell
    chord=(h+p)*w-(s-t)*h+t*t
    reconstructed=p*ell*ell-(p*p+a)*(ell+r)-p*a
    assert expand(p*chord-reconstructed)==0
    d=symbols('d')
    a=r*r+X*g
    difference=g*a-d*X**3
    # After clearing X^6, y^2 - x^3 + D x is a multiple of the second row.
    assert expand(a*a*r*r-a**3+d*a*X**4 + X*a*difference)==0
    for pvalue in (R(-3),R(1),R(5,7)):
        l=pvalue+1+1/pvalue
        assert pvalue*l*l==(pvalue*pvalue+1)*(l+1)+pvalue


def compile_system(q,m):
    rows=[]
    sparse=defaultdict(int)
    combined=0
    for e in system(q,m):
        polynomial=Poly(e,*COORDINATES).clear_denoms(convert=True)[1]
        terms=polynomial.as_dict()
        assert terms and polynomial.total_degree()<=3
        rows.append(terms)
        combined+=polynomial*polynomial
        for (m1,c1),(m2,c2) in product(terms.items(),repeat=2):
            sparse[tuple(a+b for a,b in zip(m1,m2,strict=True))]+=c1*c2
    terms={m:int(c) for m,c in sparse.items() if c}
    assert combined.as_dict()==terms and combined.total_degree()==6
    assert len(COORDINATES)==len({i for m in terms for i,e in enumerate(m) if e})==27
    primitive_monomial=tuple(4 if x==ELL[0] else 2 if x==PSEC[0] else 0 for x in COORDINATES)
    assert len(rows)==17 and gcd(*terms.values())==terms[primitive_monomial]==1
    assert terms[(6,)+(0,)*26]==157
    return rows,terms


def report(q,m):
    rows,terms=compile_system(q,m)
    rng=Random(q)
    for p,_ in product((2,3,7,q,1009),range(5)):
        v=[rng.randrange(p) for _ in COORDINATES]
        assert eval_mod(terms,v,p)==sum(eval_mod(r,v,p)**2 for r in rows)%p
    digest=sha256(json.dumps(sorted(terms.items()),separators=(',',':')).encode()).hexdigest()
    return dict(q=q,m=m,variables=27,rows=len(rows),degree=6,content=1,terms=len(terms),
                sha256_terms=digest, modular_checks=25, input_coefficient6=157)


if __name__=='__main__':
    symbolic_secant()
    checks = dict(status='PASS', triple_points=geometry_check(), fixtures=[report(*f) for f in FIXTURES])
    receipts = (here / 'sextic27_receipt.jsonl').read_text().splitlines()
    for row, receipt in zip(checks['fixtures'], receipts[1:], strict=True):
        assert row['sha256_terms'] == json.loads(receipt)['digest']
    assert checks == json.loads((here / 'independent_sextic27.json').read_text())
    print(json.dumps(checks, indent=2))
