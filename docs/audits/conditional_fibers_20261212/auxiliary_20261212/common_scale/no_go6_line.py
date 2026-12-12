#!/usr/bin/env python3
"""Exact degree-eight, degree-four counterexample to a line-only obstruction."""

import json
from math import prod
from sympy import I, Matrix, Rational as R, expand, factor, symbols


def checks():
    s,t,x,y,z,w=symbols('s t x y z w')
    V,a,T,W,b=s,t,2*s+t,4*s+5*t,t-s
    assert expand(T*T-V*W-a*b)==0
    u=5+3*t
    A=a*b.subs(s,1)
    B=u*u-V.subs(s,1)**2
    C=u*u-W.subs(s,1)**2
    assert factor(A)==t*(t-1)
    assert expand(B)==9*t*t+30*t+24
    assert expand(C)==-16*t*t-10*t+9
    branch=(R(0),R(1),R(-2),R(-4,3),R(-9,8),R(1,2))
    assert len(set(branch))==6
    equations=(x*w-t*t,y*y-(x-t)*(9*x+30*t+24*w),z*z-(x-t)*(-16*x-10*t+9*w))
    assert expand(equations[1].subs({w:1,x:t*t})-(y*y-A*B))==0
    assert expand(equations[2].subs({w:1,x:t*t})-(z*z-A*C))==0
    jacobian=Matrix(equations).jacobian([w,t,x,y,z])
    infinity=0
    for y0 in (3,-3):
        for z0 in (4*I,-4*I):
            at_infinity={w:0,t:0,x:1,y:y0,z:z0}
            assert all(expand(f.subs(at_infinity))==0 for f in equations)
            assert jacobian.subs(at_infinity).rank()==3
            infinity+=1
    nodes=0
    for root in (0,1):
        at_root={w:1,t:root,x:root*root,y:0,z:0}
        assert all(expand(f.subs(at_root))==0 for f in equations)
        assert jacobian.subs(at_root).rank()==2
        assert B.subs(t,root) and C.subs(t,root)
        nodes+=1

    A=(9*t-1)*(t-9)/100
    B=(R(3,4)*(1+t))**2-1
    C=(R(3,4)*(1+t))**2-t*t
    real_roots=(R(-7,3),R(-3,7),R(1,9),R(1,3),R(3),R(9))
    partitions=(real_roots[0]-1,*[(a+b)/2 for a,b in zip(real_roots,real_roots[1:])],real_roots[-1]+1)
    for test in partitions:
        signs={bool(f.subs(t,test)>0) for f in (A,B,C)}
        assert signs=={False,True}
    for test in real_roots:
        nonzero=[f.subs(t,test) for f in (A,B,C) if f.subs(t,test)]
        assert len(nonzero)==2 and prod(nonzero)<0
    return dict(branch_points=len(branch),projective_equations=len(equations),
                smooth_projection_base_points=infinity,nodes=nodes,
                real_sign_intervals=len(partitions),real_branch_points=len(real_roots))


if __name__=='__main__':
    print(json.dumps(checks(),indent=2))
