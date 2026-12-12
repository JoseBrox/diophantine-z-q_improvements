#!/usr/bin/env python3
"""Expand the 26-coordinate trace sextic from the equations using SymPy.

With --receipt, compare the exact fixture digests with trace26_receipt.jsonl.
The illustrative fixtures certify the algebra and degree only.
"""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod
from pathlib import Path
from random import Random

from sympy import Poly, QQ, Rational, symbols


NAMES = ('X Br0 Br1 Vr0 Vr1 ell0 ell1 p0 p1 r0 r1 g0 g1 '
         'F y Tc u Rstar B0 B1 L Up Vp Wp pp qp')
COORDINATES = symbols(NAMES)


def mul(lhs, rhs):
    a, b = lhs
    c, d = rhs
    return a*c+2*b*d, a*d+b*c


def build(q, m):
    X, *coordinates = COORDINATES
    B, V, ell, p, r, g = (coordinates[i:i+2] for i in range(0, 12, 2))
    F, y, T, u, Rstar, B0, B1, L, Up, Vp, Wp, pp, qp = coordinates[12:]

    # Reference cubic V(a0+B²+B(2b−V))+δB, where δ=a0−b².
    a0 = (1, 1)
    twice_b_minus_v = (8-V[0], -4-V[1])
    B_square = mul(B, B)
    cross = mul(B, twice_b_minus_v)
    gain = mul(V, tuple(a+b+c for a,b,c in zip(a0, B_square, cross, strict=True)))
    correction = mul((-23, 17), B)
    reference = tuple(a+b for a,b in zip(gain, correction, strict=True))

    a = tuple(squared+X*linear for squared,linear in zip(mul(r,r),g,strict=True))
    ell_plus_r = tuple(b+c for b,c in zip(ell,r,strict=True))
    p2_plus_a = tuple(b+c for b,c in zip(mul(p,p),a,strict=True))
    chord = tuple(b-c-d for b,c,d in zip(mul(p,mul(ell,ell)),mul(p2_plus_a,ell_plus_r),mul(p,a),strict=True))
    ar = mul(g,a)
    difference = ar[0]-11*X**3, ar[1]+6*X**3
    source = F-(100*q+m)-Rational(1,q*q)-(X+4*r[0]+4*r[1])**2
    source -= q*q*(m*X*X+6*r[0]**2+8*r[0]*r[1]+12*r[1]**2)

    a_c, a_1, a_2 = 1+3*F+m*y, 2-F+y, -3+5*F+2*y
    chords = [[-a_c+j*a_1+i*a_2 for j in (5,8,13)] for i in (1,2,3)]
    matchings = [prod(chords[i][(i+j)%3] for i in range(3)) for j in range(3)]
    leading = prod(-m+j+2*i for i,j in product((1,2,3),(5,8,13)))
    assert Poly(matchings[1]-matchings[0]-a_1*a_2*(-11*a_c+103*a_1+17*a_2), F,y).is_zero
    assert Poly(matchings[2]-matchings[0]-a_1*a_2*(-13*a_c+89*a_1+29*a_2), F,y).is_zero
    d_2 = -11*a_c+103*a_1+17*a_2
    d_3 = -13*a_c+89*a_1+29*a_2
    contact = (a_1*a_2*T-matchings[0], a_1*a_2*u-3*q*leading*T*(T+d_2)*(T+d_3))

    c0,c1 = ell[0]-V[0]+4, ell[1]-V[1]-2
    trace_sum = 2*(B[0]+V[0])
    J = 4*(p[1]-4*B[1]+V[1])
    eta = Rational(3*q*leading**2,16)
    gate = (
        Rstar*(V[0]**2-2*V[1]**2) - 1 - u*(u-eta*a_1+trace_sum**2),
        u*u*B0-Rstar**2-u*c0*c0,
        u*(1+u)*B1-u*(J*J+F*F)-c1*c1,
        u*a_1*L-B0*B0-u*B1*B1,
    )
    pole = (Vp*Wp-a_2*a_2+7*u*L*L, Up*Up-Vp*Vp-7*u*pp*pp, Up*Up-Wp*Wp-7*u*qp*qp)
    return (*reference, *chord, *difference, source, *contact, *gate, *pole)


def evaluate(row, values, mod):
    return sum(c*prod(pow(x,k,mod) for x,k in zip(values,e,strict=True) if k) for e,c in row.items())%mod


def report(q, m):
    rows = [Poly(e, *COORDINATES, domain=QQ).clear_denoms(convert=True)[1] for e in build(q,m)]
    assert len(rows)==16 and all(0<r.total_degree()<=3 for r in rows)
    sparse = defaultdict(int)
    integral_rows = []
    for row in rows:
        terms = {e:int(c) for e,c in row.as_dict().items()}
        integral_rows.append(terms)
        for (e,c),(f,d) in product(terms.items(), repeat=2):
            sparse[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in sparse.items() if c}
    assert out==sum((r*r for r in rows), rows[0]*0).as_dict()
    assert len({i for e in out for i,k in enumerate(e) if k})==len(COORDINATES)==26
    assert max(map(sum,out))==6 and gcd(*out.values())==1
    assert out[(6,)+(0,)*25]==157
    assert out[(0,)*5+(2,0,4)+(0,)*18]==1
    rng = Random(2600+q)
    for mod,_ in product((2,3,7,q,1009),range(5)):
        values = [rng.randrange(mod) for _ in COORDINATES]
        assert evaluate(out,values,mod)==sum(evaluate(r,values,mod)**2 for r in integral_rows)%mod
    digest = sha256(json.dumps(sorted(out.items()),separators=(',',':')).encode()).hexdigest()
    return dict(q=q,m=m,variables=len(COORDINATES),rows=len(rows),degree=6,content=1,
                terms=len(out),coefficient_bits=max(abs(c).bit_length() for c in out.values()),
                digest=digest,modular_checks=25,input_coefficient=157)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    results = [report(q,m) for q,m in ((43,1),(211,2),(379,3))]
    if args.receipt is not None:
        expected = [item for item in map(json.loads,args.receipt.read_text().splitlines()) if 'digest' in item]
        for actual, other in zip(results,expected,strict=True):
            assert all(actual[key]==other[key] for key in ('q','digest','terms','rows','degree','variables','content'))
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
