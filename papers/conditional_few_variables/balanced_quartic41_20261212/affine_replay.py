#!/usr/bin/env python3
"""Replay the affine construction by substitution in the compact system."""
from functools import reduce
from itertools import product
from math import gcd,lcm
from sympy import QQ, Rational as Rat, ZZ
from sympy.polys.rings import ring
import compact
import verify41 as base

coords = tuple(x for x in compact.coords if x != base.F)


def replay(q,c,B,f):
    rows,_ = compact.compile42(q,c,B,f)
    del rows["source"]
    lam = q*q*(2+base.RHO)/10**6
    W = B+Rat(1,q)+c*base.X2+base.trace(lam*(base.a-base.D*base.z))
    qr = ring(coords,QQ)[0]
    ir = ring(coords,ZZ)[0]
    cleared = []
    for row in rows.values():
        poly = qr.from_expr(row.xreplace({base.F:W}))
        assert poly and max(map(sum,poly))<=2
        scale = lcm(*(x.denominator for x in poly.values()))
        cleared.append(ir.from_dict({key:int(x*scale) for key,x in poly.items()}))
    quartic = base.square_sum(cleared)
    assert len(cleared)==31 and dict(sum((r**2 for r in cleared), ir.zero))==quartic
    assert len(coords)==41 and {i for m in quartic for i,e in enumerate(m) if e}==set(range(41))
    assert max(map(sum,quartic))==4 and quartic[(4,)+(0,)*40]==reduce(gcd,quartic.values(),0)==1
    return quartic


def nonunit_cases():
    count = 0
    for n,d,b,swap,sign in product(range(13),range(1,21),range(-12,13),(False,True),(-1,1)):
        if abs(b)>n:
            continue
        a = sign*(n+d)
        U,V = (b,a) if swap else (a,b)
        sigma = sign*b
        h = n-sigma+U-V
        ps = n-sigma-U+V
        assert h+ps == 2*(n-sigma) >= 0
        # The large point's scaled slope has depth -d. Its pole cancels
        # from s+h when that point is close to the translated torsion.
        if (sign>0) ^ swap:
            assert h>0 and ps==-d
        else:
            assert ps>0 and h==-d
        assert n+d+1>=n+2 and n+4*d>=n+2
        count+=1
    return count


if __name__=="__main__":
    import verify_affine
    print("Nonunit and unit large-slot profiles",nonunit_cases())
    for fix in compact.FIXTURES42:
        poly = replay(*fix)
        _, other = verify_affine.compiler(verify_affine.parameters(fix))
        assert poly == dict(other)
        print("q, width, rows, degree, terms, max abs coefficient",
              fix[0],len(coords),31,max(map(sum,poly)),len(poly),max(map(abs,poly.values())))
