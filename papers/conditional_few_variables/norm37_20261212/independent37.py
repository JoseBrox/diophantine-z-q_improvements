#!/usr/bin/env python3
"""Independent sparse reconstruction of the 37-coordinate norm quartic."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from math import gcd, prod

from sympy import Matrix, Poly, QQ, Rational as Rat, symbols

NAMES = ('X X2 x00 x01 x10 x11 W0 W1 s0 s1 t0 t1 h0 h1 ws0 ws1 a0c a1c z0 z1 '
         'zc Tc Qc u Rg Pg Ug Vg Gg Yg Pp Qp pp qp Kp Up Vp')
COORDS = symbols(NAMES)
FIXTURES = ((10,6604229,0,50,2,11,13), (2405183,4199056,5,51,3,13,17),
            (4810356,1793883,6,52,5,17,19))
rho = symbols('rho')


def kcoord(expression):
    rem = Poly(expression, rho).rem(Poly(rho * rho - 2, rho))
    return rem.nth(0), rem.nth(1)


def trace(expression):
    return 2 * kcoord(expression)[0]


def forms(params):
    rr, gamma, y1 = params[:3]
    x, y = symbols('x y')
    monomials = (1, y, x, x*y)

    def linear_form(f):
        p = Poly(f, x, y)
        return [p.coeff_monomial(m) for m in monomials]

    l0 = 5-x-y
    basis = [linear_form(l0 + gamma*(x-rr)*(5-rr-y)), linear_form((x-rr)*(y-y1))]
    for m in monomials:
        candidate = linear_form(m)
        if Matrix([*basis, candidate]).rank() > len(basis):
            basis.append(candidate)
    return Matrix(basis)


def equations(params, b0_source=None):
    rr, _, _, B, p, k, Lambda = params
    X, X2 = COORDS[:2]
    x0, x1, W, s, t, h, w, a, z = (j + rho*k for j, k in zip(COORDS[2:20:2], COORDS[3:20:2]))
    zc, Tc, Q, u, R, P, U, V, G, Y, Pp, Qp, pp, qp, Kp, Up, Vp = COORDS[20:]
    a0, b0, theta = 24-16*rho, -2+7*rho/2, 1+rho
    D = -4*(3-rho)**2
    ps = h+s+t
    fields = (x0+x1+a0-W*W, x0*x1-a0*(W+b0)**2,
              a-h*ps, D*w*(h+ps)+t*t-(s-t)*h, z-w*(s-t-D*w), a*z-X2**2)
    rows = [X2-X*X, *(v for expression in fields for v in kcoord(expression))]
    if b0_source is None:
        b0_source = B + Rat(1,29*197*421)
    F = b0_source+p**k+Lambda*trace((3+rho)*(a-D*z)/28)
    m00,m01,m10,m11 = forms(params).inv()*Matrix([1,F,zc,Tc])
    Bc = 5*m00-m01-m10
    grid = (1,2,4,3)
    first,second,_,last = [m11-c*(m01+m10)+c*c*m00 for c in grid]
    cstar = prod((rr-c)*(5-rr-c) for c in grid)
    rows.extend((m00*m11-m01*m10, Bc*Q - first*second, Bc*u - cstar*Q*(Q+first+3*last)))
    C,K = kcoord(s+h-W)
    J = trace(h-theta*ps)
    Delta = theta**2*x0-x1
    E = u+trace(rho*Delta)
    A = 7*u
    S = Bc+u
    H = u*u-2*R*V+G*Y
    rows.extend((R*E-J*J-u*trace(Delta), A*P-S*S, U*E-K*K-P-J*trace(W), V-C*C-P*U,
                 Bc*G+A*Y-R*R, P*G+Bc*Y-V*V, pp*pp-A*Pp, qp*qp-A*Qp, Up*Vp-H,
                 (Bc+Pp)*Up-(Bc+Qp)*Kp, (Bc-Pp)*Vp-(Bc-Qp)*Kp))
    return rows


def expansion(fixture):
    rows = [Poly(e, *COORDS, domain=QQ).clear_denoms(convert=True)[1] for e in equations(fixture)]
    integer_rows = [{e:int(c) for e,c in row.terms()} for row in rows]
    out = Counter()
    for row in integer_rows:
        for (e,c),(f,d) in product(row.items(), repeat=2):
            out[tuple(a+b for a,b in zip(e,f,strict=True))] += c*d
    out = {e:c for e,c in out.items() if c}
    support = sorted(out.items())
    digest = sha256(json.dumps(support,separators=(',',':')).encode()).hexdigest()
    assert len(rows)==27 and all(row.total_degree()==2 for row in rows)
    active = {i for e in out for i,k in enumerate(e) if k}
    assert len(active)==len(COORDS)==37 and max(map(sum,out))==4
    assert gcd(*out.values())==out[(4,)+(0,)*36]==1
    return dict(fixture=fixture,variables=len(active),rows=len(rows),degree=4,content=1,
                terms=len(out),largest=max(map(abs,out.values())),digest=digest)


def norm_identity():
    A,B,u,G,Y = symbols('A B u G Y')
    S = B+u
    P = S*S/A
    R2,V2 = B*G+A*Y,P*G+B*Y
    assert (R2*V2-A*B*(Y+S*G/A)**2-u*u*G*Y).expand()==0
    assert (B*B-A*P+u*(2*B+u)).expand()==0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--compare', help='JSONL emitted by the other implementation')
    args = parser.parse_args()
    norm_identity()
    actual = [expansion(params) for params in FIXTURES]
    if args.compare:
        with open(args.compare) as source:
            expected = [entry for line in source if '"digest"' in line for entry in [json.loads(line)]]
        for got,want in zip(actual,expected,strict=True):
            assert list(got['fixture'])==want['fixture']
            for k in ('variables','rows','degree','content','terms','largest','digest'):
                assert got[k]==want[k], (k,got[k],want[k])
    print(json.dumps(dict(fixtures=actual,compared=bool(args.compare)),indent=2))


if __name__=='__main__':
    main()
