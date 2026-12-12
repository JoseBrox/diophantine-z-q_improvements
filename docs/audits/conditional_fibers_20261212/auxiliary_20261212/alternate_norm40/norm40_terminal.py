#!/usr/bin/env python3
"""Exact trace norm identity and direct BB Theorem 2.3 terminal witnesses."""

from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt

from sympy import cancel, symbols


def as_square_root(x):
    n,d=isqrt(x.numerator),isqrt(x.denominator)
    assert (n*n,d*d)==(x.numerator,x.denominator)
    return Q(n,d)


def slope_parameter(zeta,D,x,y):
    assert y!=0 and y*y==x*(x*x-D*D)
    root=as_square_root(x/zeta)
    assert root and x!=D
    s=y/(root*(x-D))
    assert s**4-zeta*zeta==4*zeta*zeta*x*D/(x-D)**2
    return s


def terminal(zeta,H,s,t):
    P,Qv=s*s/zeta,t*t/zeta
    assert P not in (-1,1) and Qv not in (-1,1)
    K=as_square_root(H*(1-P*P)/(1-Qv*Qv))
    U=(1+Qv)*K/(1+P)
    V=(1-Qv)*K/(1-P)
    assert s*s==zeta*P and t*t==zeta*Qv and U*V==H
    assert (1+P)*U==(1+Qv)*K and (1-P)*V==(1-Qv)*K


def main():
    zeta,a,b=symbols('zeta a b')
    G,Y=(zeta*b*b-a*a)/3,(4*a*a/zeta-b*b)/3
    assert cancel(G+zeta*Y-a*a)==0
    assert cancel(Y+4*G/zeta-b*b)==0
    assert cancel(1-2*a*b+9*G*Y-(1-a*b)**2+zeta*(b*b-2*a*a/zeta)**2)==0
    assert 113%7==1 and pow(7,(113-1)//2,113)==1
    assert 15*15-7*4*4==113
    demonstrations=0
    for a,b,extra_signs in product((Q(1),Q(9,11),Q(2,7)),(Q(1),Q(8,3),Q(11,7)),(-1,1)):
        zeta=7*a*a
        s=slope_parameter(zeta,21,Q(28),Q(98))
        t=slope_parameter(zeta,2373,Q(23548),Q(3595130))
        terminal(zeta,113*b*b,s,extra_signs*t)
        terminal(zeta,b*b,Q(0),Q(0))
        demonstrations+=2
    print(json.dumps(dict(direct_nonsquare_class=113,trivial_class=1,
                          exact_terminal_lifts=demonstrations),indent=2))


if __name__=='__main__':
    main()
