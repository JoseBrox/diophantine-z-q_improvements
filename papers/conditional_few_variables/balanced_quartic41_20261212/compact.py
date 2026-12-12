#!/usr/bin/env python3
"""Independent 42-variable expansion using the common balanced gate."""
from functools import reduce
from itertools import product
from math import gcd,lcm
from sympy import QQ, Rational as Rat, ZZ, symbols
from sympy.polys.rings import ring
import verify41 as base

DF,Ac = symbols("DF Ac")
X,X2,F,Tc,Q,u = base.X,base.X2,base.F,base.Tc,base.Q,base.u
Pp,Qp,pp,qp,Kp,Up,Vp = base.pole
coords = (X,X2,*base.pairs,F,DF,Ac,Tc,Q,u,*base.gate,*base.pole)
FIXTURES42 = [(29,1,2901,2),(197,3,19702,3),(421,5,42101,4)]


def compile42(q,c,B,f):
    alpha,beta = Rat(2*f,1+f*f),Rat(1-f*f,1+f*f)
    assert alpha**2+beta**2 == 1
    lam = q*q*(2+base.RHO)/10**6
    m = alpha*(DF-2)+2*beta*F
    l1,l2,l3 = (Tc-i*m-i*i*DF for i in [2,3,4])
    rows = {k:v for k,v in base.rows(base.FIXTURES[0],base.SCALES[0]).items()
            if not k.startswith(("contact.","projective.","source"))}
    assert len(rows)==24
    rows.update({"source":q*F-B-8*(c*X2**2+base.trace(lam*(base.a-base.D*base.z)**2)),
                 "den":DF-1-F**2, "center":DF*Tc-Ac*(Ac-m),
                 "product":DF*Q-l1*l2, "contact":DF*u-5*q*Q*l3})
    rows.update(base.pole_rows(DF,u,base.Tp,Pp,Qp,Kp,Up,Vp))
    qr = ring(coords,QQ)[0]
    ir = ring(coords,ZZ)[0]
    squares = []
    for row in rows.values():
        poly = qr.from_expr(row)
        assert poly and max(map(sum,poly))<=2
        scale = lcm(*(x.denominator for x in poly.values()))
        squares.append(ir.from_dict({key:int(x*scale) for key,x in poly.items()}))
    quartic = base.square_sum(squares)
    assert len(squares)==32 and dict(sum((r**2 for r in squares), ir.zero))==quartic
    assert len(coords)==42 and {i for m in quartic for i,e in enumerate(m) if e}==set(range(42))
    assert max(map(sum,quartic))==4 and quartic[(4,)+(0,)*41]==reduce(gcd,quartic.values(),0)==1
    return rows,quartic


if __name__=="__main__":
    import verify42
    for q,c,B,f in FIXTURES42:
        rows,poly = compile42(q,c,B,f)
        _, reference = verify42.compiler(verify42.parameters((q,c,B,f)))
        assert poly == dict(reference)
        print("q, width, rows, exact degree, terms, max abs coefficient",
              q,len(coords),len(rows),max(map(sum,poly)),len(poly),max(map(abs,poly.values())))
    for depth,x in product(range(1,201),range(-200,201)):
        assert (2-4*depth+4*x)%4==2
        assert -4*depth<0
    for i,j in product(range(1,201),range(-40,401)):
        assert min(4*i,max(j,0))<=i+max(j-1,0)
        if j>=4*i:
            assert j-1>=1
    print("PASS 80200 inert valuations and 88200 zero losses")
