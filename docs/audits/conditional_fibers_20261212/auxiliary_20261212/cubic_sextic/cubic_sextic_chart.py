#!/usr/bin/env python3
"""Exact identities, rational point lifts and signed depths for the cubic chart."""

from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt

from sympy import cancel, expand, symbols


def algebra():
    X,D,a,h,ell,r,x=symbols('X D a h ell r x')
    d=cancel(a*(X*a-r*r)/X**3)
    line=ell/X*(x-a/X)-a*r/X**2
    point_x=a/X
    factor=x*x+(point_x-(ell/X)**2)*x+point_x*((ell+r)/X)**2
    assert cancel(x**3-d*x-line**2-(x-point_x)*factor)==0
    moving= h*(ell*ell-X*a-X*h)-a*(ell+r)**2
    assert cancel((-X**3*factor.subs(x,h/X))-moving)==0
    xV=ell**2/X**2-a/X-h/X
    assert cancel(factor.subs(x,xV)-factor.subs(x,h/X))==0
    assert expand(moving.subs(X,0)-(h*ell**2-a*(ell+r)**2))==0


def add(first,second,D=36):
    if first is None:
        return second
    if second is None:
        return first
    x,y=first
    z,w=second
    if x==z and y==-w:
        return None
    slope=(3*x*x-D)/(2*y) if x==z else (w-y)/(z-x)
    a=slope*slope-x-z
    return a,slope*(x-a)-y


def negate(point):
    return None if point is None else (point[0],-point[1])


def lifts():
    R=(Q(12),Q(36))
    D=36
    points={0:None}
    for i in range(1,7):
        points[i]=add(points[i-1],R)
        points[-i]=negate(points[i])
    T0=(Q(0),Q(0))
    tested=zero_h=zero_hv=tangencies=reference_tests=0
    for n,j,X in product((-3,-2,-1,1,2,3),range(-5,6),(Q(-2),Q(4,3),Q(1,7))):
        A=points[n]
        if j==0:
            continue
        for U in (points[j],add(points[j],T0),T0):
            V=add(U,negate(A))
            if V is None:
                continue
            ax,ay=A
            ux,uy=U
            vx,vy=V
            if ux==ax:
                assert U==negate(A) and uy
                M=(3*ux*ux-D)/(2*uy)
                tangencies+=1
            else:
                M=(uy+ay)/(ux-ax)
            a,r,h,ell=X*ax,X*ay/ax,X*ux,X*M
            assert a*(X*a-r*r)==D*X**3
            assert h*(ell*ell-X*a-X*h)==a*(ell+r)**2
            if not h:
                assert ux==uy==0 and ell==-r and vx==-D/ax
                zero_h+=1
            hv=ell*ell/X-a-h
            if not hv:
                assert vx==vy==0 and ell==-r and ux==-D/ax
                zero_hv+=1
            assert hv==X*vx and (ell*(h-a)-a*r)/X**2==uy
            assert -(ell*(hv-a)-a*r)/X**2==vy
            tested+=1
    for H in (*points.values(),T0,add(R,T0)):
        if H in (None,R):
            continue
        x0,y0=H
        x1,y1=add(H,negate(R))
        a0,b=R[0],R[1]/R[0]
        W=(3*x0*x0-D)/(2*y0) if H==negate(R) else (y0+R[1])/(x0-a0)
        assert x1==W*W-a0-x0
        assert x0*x1==a0*(W+b)**2
        assert y0==W*x0-a0*(W+b) and -y1==W*x1-a0*(W+b)
        if x0==0 or x1==0:
            assert W==-b
        reference_tests+=1
    zero=0
    for a,h,ell,r in product(range(-3,4),repeat=4):
        valid=(a*r*r==0 and h*ell*ell==a*(ell+r)**2)
        classification=(a==0 and (h==0 or ell==0)) or (a!=0 and r==0 and (h==a or ell==0))
        assert valid==classification
        zero+=1
    return dict(rational_nonzero_lifts=tested,h_zero_lifts=zero_h,hV_zero_lifts=zero_hv,
                tangent_lifts=tangencies,reference_lifts=reference_tests,zero_input_profiles=zero)


def valuation_checks():
    profiles=0
    for n,sigma,d in product(range(41),range(-40,41),range(1,25)):
        if abs(sigma)>n:
            continue
        beta=n+d
        # A formal U has v(x_U)=-2 beta, and v(x_A)=-2 sigma.
        assert -2*beta<-2*sigma
        # In M-S_U the x_A S_U term has strictly lower valuation than y_A.
        assert -2*sigma-beta < -2*sigma-abs(sigma)
        correction=n+(-2*sigma-beta)+2*beta
        assert correction>=d
        # For a deep T0 slot, the x_U term has depth 2 beta, and y_U has depth beta.
        assert 2*beta>-2*sigma and 2*beta-abs(sigma)>beta
        assert n+beta+2*sigma>=d
        # If the zero-witness repair +a interferes at the assignment depth,
        # the numerator has sufficiently many powers to charge only half its radical cost.
        if n-2*sigma <= -2*d:
            assert n>=2*d>=2
        for beta_v in (-n,0,n):
            assert min(2*n-2*beta_v,2*n-2*sigma)>=0
            assert 2*n-2*beta==-2*d
        profiles+=1
    return profiles


def flags():
    checks=0
    for p in range(11,124):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        roots=[i for i in range(1,p) if i*i%p==2]
        if not roots:
            continue
        theta=[1+t for t in roots]
        ratios=[[-1,-2,1-pow(t*t,-1,p),1] for t in theta]
        for f,g in product(range(4),repeat=2):
            assert ((ratios[0][f]+ratios[1][g])%p==0)==((f,g) in ((0,3),(3,0)))
            checks+=1
    return checks


def main():
    algebra()
    print(json.dumps(dict(**lifts(),valuation_profiles=valuation_checks(),flag_profiles=flags()),indent=2))


if __name__=='__main__':
    main()
