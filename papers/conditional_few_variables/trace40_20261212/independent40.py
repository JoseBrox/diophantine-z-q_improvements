#!/usr/bin/env python3
"""Expand the 40-coordinate chord quartic from its equations using SymPy.

With --receipt, compare the exact fixture digests with trace40_receipt.jsonl.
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


NAMES = ('X X2 H0 H1 K0 K1 W0 W1 s0 s1 t0 t1 h0 h1 w0 w1 a0 a1 z0 z1 '
         'DF Ac Tc Qc u Rstar P Vg Y Q Zg G Tp Pp Qp pp qp Kp Up Vp')
COORDINATES = symbols(NAMES)


def mul(lhs, rhs):
    a,b = lhs
    c,d = rhs
    return a*c+2*b*d, a*d+b*c


def add(*operands):
    return tuple(map(sum,zip(*operands,strict=True)))


def sub(lhs, rhs):
    return tuple(a-b for a,b in zip(lhs,rhs,strict=True))


def build(q, c, B, f):
    X, X2 = COORDINATES[:2]
    H, K, W, s, t, h, w, a, z = (COORDINATES[i:i+2] for i in range(2,20,2))
    DF, Ac, Tc, Qc, u, Rstar, P, Vg, Y, Q, Zg, G, Tp = COORDINATES[20:33]
    Pp, Qp, pp, qp, Kp, Up, Vp = COORDINATES[33:]

    shifted_W = add(W,(4,-2))
    ref_sum = sub(add(H,K,(1,1)),mul(W,W))
    ref_product = sub(mul(H,K),mul((1,1),mul(shifted_W,shifted_W)))
    ps = add(h,s,t)
    D_times_w = mul((11,-6),w)
    moving = (sub(a,mul(h,ps)),
              add(mul(add(h,ps),D_times_w),mul(sub(t,s),h),mul(t,t)),
              sub(z,mul(w,sub(sub(s,t),D_times_w))),
              sub(mul(a,z),(X2**2,0)))

    F = B+Rational(1,q)+c*X2+Rational(4*q*q,10**6)*(a[0]+a[1]-5*z[0]+z[1])
    N = Rational(2*f,1+f*f)*(DF-2)+Rational(2*(1-f*f),1+f*f)*F
    L2,L3,L4 = (Tc-i*N-i*i*DF for i in (2,3,4))
    contact = DF-1-F**2, DF*Tc-Ac*(Ac-N), DF*Qc-L2*L3, DF*u-5*q*Qc*L4

    D0, D1 = 6*H[0]+8*H[1], 2*K[0]
    C0,C1 = sub(add(s,h),W)
    J = 2*h[0]-2*ps[0]-4*ps[1]
    gate = (
        Rstar*D0-1-u*(D0-D1),
        u*P-Rstar**2,
        Vg-P-C0**2,
        u*Y-Vg**2,
        Q-J**2,
        Zg-u*Q-C1**2,
        G-Y-Zg**2-2*u**2,
        (Tp-u)*G-u**2,
    )
    pole = (pp**2-7*u*Pp, qp**2-7*u*Qp, Up*Vp-Tp**2+7*u*DF,
            (DF+Pp)*Up-(DF+Qp)*Kp,(DF-Pp)*Vp-(DF-Qp)*Kp)
    return (X2-X*X,*ref_sum,*ref_product,*(v for pair in moving for v in pair),*contact,*gate,*pole)


def chord_identity():
    x, theta, b, W = symbols('x theta b W')
    line = W*x-theta*(W+b)
    D = theta*(theta-b*b)
    left = x**3-D*x-line**2
    right = (x-theta)*(x*x-(W*W-theta)*x+theta*(W+b)**2)
    assert Poly(left-right,x,theta,b,W).is_zero


def evaluate(row, values, mod):
    return sum(c*prod(pow(x,k,mod) for x,k in zip(values,e,strict=True) if k) for e,c in row.items())%mod


def report(fixture):
    q, c, B, f = fixture
    rows = [Poly(e, *COORDINATES, domain=QQ).clear_denoms(convert=True)[1] for e in build(q,c,B,f)]
    assert len(rows)==30 and all(r.total_degree()==2 for r in rows)
    sparse = defaultdict(int)
    integral_rows = []
    for row in rows:
        terms = {e:int(c) for e,c in row.as_dict().items()}
        integral_rows.append(terms)
        for (e,c),(f,d) in product(terms.items(), repeat=2):
            sparse[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in sparse.items() if c}
    assert out==sum((r*r for r in rows), rows[0]*0).as_dict()
    assert len({i for e in out for i,k in enumerate(e) if k})==len(COORDINATES)==40
    assert max(map(sum,out))==4 and gcd(*out.values())==out[(4,)+(0,)*39]==1
    rng = Random(4000+q)
    for mod,_ in product((2,3,7,q,1009),range(5)):
        values = [rng.randrange(mod) for _ in COORDINATES]
        assert evaluate(out,values,mod)==sum(evaluate(r,values,mod)**2 for r in integral_rows)%mod
    digest = sha256(json.dumps(sorted(out.items()),separators=(',',':')).encode()).hexdigest()
    receipt_text = ''.join(''.join(map(str,e))+' '+str(c)+'\n' for e,c in sorted(out.items()))
    receipt_digest = sha256(receipt_text.encode('ascii')).hexdigest()
    largest = max(map(abs,out.values()))
    return dict(q=q,fixture=fixture,variables=len(COORDINATES),rows=len(rows),degree=4,content=1,
                terms=len(out),coefficient_bits=largest.bit_length(),largest=largest,
                digest=digest,sha256=receipt_digest,modular_checks=25,input_coefficient=1)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    chord_identity()
    results = [report(fixture) for fixture in ((29,1,2901,2),(197,3,19702,3),(421,5,42101,4))]
    if args.receipt is not None:
        expected = [item for item in map(json.loads,args.receipt.read_text().splitlines()) if 'sha256' in item]
        for actual, other in zip(results,expected,strict=True):
            keys=('q','terms','rows','degree','variables','content','sha256','largest')
            assert all(actual[key]==other[key] for key in keys)
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
