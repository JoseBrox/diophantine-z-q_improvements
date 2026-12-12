#!/usr/bin/env python3
"""Independent chord and matrix identities common to both 36-slot charts."""

from itertools import product
import json

from sympy import Poly, cancel, expand, symbols, symmetrize


def chord():
    z,a,b,r,L,h,q,D,X=symbols('z a b r L h q D X')
    difference=(z**3-D*X**4*z-(L*z-a*L-b)**2)-(z-h)*(z-q)*(z-a)
    constraints={
        h+q:L**2-a,
        h*q:a*L**2+2*b*L+b*r,
    }
    for coefficient in Poly(difference,z).all_coeffs():
        # Write the two moving abscissae in their elementary symmetrics.
        symmetric=symmetrize(coefficient,[h,q],formal=True)
        form,remainder,table=symmetric
        assert remainder==0
        value=form.subs({var:constraints[original] for var,original in table})
        value=value.subs(D*X**4,a*a-b*r).subs(b,a*r)
        assert expand(value)==0


def matrix():
    A,B,S,G,Y=symbols('A B S G Y')
    P=S*S/A
    R2,V2=B*G+A*Y,P*G+B*Y
    cross=Y+S*G/A
    assert cancel(R2*V2-A*B*cross**2-(B-S)**2*G*Y)==0
    assert cancel((B+S)*cross-V2-S*R2/A)==0
    # AP=1 is the specialization S=1. The symmetric carrier takes S=cB.


def parity():
    count=0
    infinity=float('inf')
    for e,r,v in product(range(-19,20,2),(*range(-15,16),infinity),(*range(-15,16),infinity)):
        if r==v==infinity:
            continue
        gy=min(4*r-e,4*v+e)
        assert gy%2==1
        if r<e/4 or v<-e/4:
            assert gy<min(0,r+v)
        else:
            assert r>e/4 and v>-e/4 and gy>0 and r+v>0
        count+=1
    return count


if __name__=='__main__':
    chord()
    matrix()
    print(json.dumps(dict(chord_identity=True,matrix_identities=2,valuation_profiles=parity())))
