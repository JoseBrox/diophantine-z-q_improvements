#!/usr/bin/env python3
"""Independent exact line, crossing, weighted-jet and open-chart checks."""

from itertools import combinations
import json
from math import comb, gcd

from sympy import Matrix, Poly, QQ, factor, symbols


SAMPLE=((1,0),(2,0),(3,2),(5,2),(13,3),(19,3))


def cross(a,b):
    ax,ay,az=a
    bx,by,bz=b
    return ay*bz-az*by, az*bx-ax*bz, ax*by-ay*bx


def normalize(a):
    coefficient=next(c for c in a if c)
    divisor=gcd(*a)
    return tuple((c//divisor)*(1 if coefficient>0 else -1) for c in a)


def incidence():
    lines=tuple(normalize((-b,-a,1)) for b,a in SAMPLE)
    crosses=[normalize(cross(f,g)) for f,g in combinations(lines,2)]
    assert len(set(crosses))==15
    all_joins={normalize(cross(f,g)) for f,g in combinations(crosses,2)}
    joins=all_joins-set(lines)-{(1,0,0)}
    assert len(joins)==42
    assert all(sum(sum(x*y for x,y in zip(line,p,strict=True))==0 for p in crosses)==2 for line in joins)
    assert sum(p[0]==0 for p in crosses)==3
    return dict(arrangement_crossings=len(crosses),two_crossing_nonboundary_lines=len(joins),concurrent_at_infinity=3)


def jets():
    x,y,v,w=symbols('x y v w')
    weights=[(i,j) for i in range(12) for j in range(6) if i+2*j<=11]
    local=[(i,j) for i in range(2) for j in range(4) if 2*i+j<4]
    matrix=Matrix([[comb(i,r)*comb(j,s)*b**(i-r)*a**(j-s) if r<=i and s<=j else 0
                    for i,j in weights] for b,a in SAMPLE for r,s in local])
    assert matrix.shape==(36,42) and matrix.rank()==36
    kernel=matrix.nullspace()
    polynomials=[Poly(sum(c*x**i*y**j for c,(i,j) in zip(vector,weights,strict=True)),x,y,domain=QQ)
                 for vector in kernel]
    assert len(polynomials)==6
    for f in polynomials:
        for b,a in SAMPLE:
            local_expansion=Poly(f.as_expr().subs({x:b+v,y:a+w}),v,w,domain=QQ)
            assert all(2*i+j>=4 for i,j in local_expansion.monoms())
    common=polynomials[0]
    for f in polynomials[1:]:
        common=common.gcd(f)
    assert common.total_degree()==0
    highest_weights=[max(i+2*j for i,j in f.monoms()) for f in polynomials]
    assert max(highest_weights)==11
    return dict(jet_rank=matrix.rank(),jet_nullity=len(kernel),basis_weighted_degrees=highest_weights,
                affine_gcd=str(common.as_expr()))


def affine_chart():
    x,f,lam,gamma,b,a=symbols('x f lambda gamma b a')
    contact=x-a*(f+lam*x)-b*(1-gamma*f)
    assert factor(contact)==factor((1-lam*a)*x-b-(a-gamma*b)*f)


def main():
    affine_chart()
    print(json.dumps(dict(**incidence(),**jets()),indent=2))


if __name__=='__main__':
    main()
