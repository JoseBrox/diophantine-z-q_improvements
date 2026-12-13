#!/usr/bin/env python3
"""Exact checks supporting the affine reciprocal-free matrix obstruction.
The generic squareclass classification is proved in the accompanying note;
these are algebraic identity checks and illustrative local matrix tests.
"""
import itertools
import json
from fractions import Fraction as F
import sympy as s

A, f, z, W, B, R, V, G, Y = s.symbols('A f z W B R V G Y')
marks = [(-1 + sign*f)/(2*s.Integer(i))
         for i in (1, 3, 7) for sign in (-1, 1)]
den = s.expand((A-marks[4])*(A-marks[5]))
resultants = []
for i,j in itertools.combinations(range(4),2):
    pair = s.expand((A-marks[i])*(A-marks[j]))
    res = s.factor(s.resultant(den,pair,A))
    disc = s.discriminant(s.discriminant(den+z*pair,A),z)
    assert s.cancel(disc-16*res)==0
    # f = c W^2 for nonzero c; f=W^2 is a representative exact test.
    # The paper proves simple nonzero roots persist for every c != 0.
    factors=s.factor_list(res,f)[1]
    simple_nonzero=[str(p) for p,e in factors if e%2 and p.subs(f,0)!=0]
    assert simple_nonzero
    factors2=s.factor_list(res.subs(f,W**2),W)[1]
    assert any(e%2 for p,e in factors2)
    resultants.append({'pair':[i+1,j+1], 'resultant':str(res),
                       'odd_nonzero_factors':simple_nonzero})

# Generic norm identity for the symmetric surviving matrix with square
# coefficient products. Parameterize a0=d0=1 and b0=c0=k^2; also use
# unequal rational constants via scaling below.
k=s.symbols('k')
a,b,c,d=A,k**2*B,k**2*B,A
C=A-k**2*B
assert s.expand((a*G+b*Y)*(c*G+d*Y)-C**2*G*Y
                -A*B*(k*G+k*Y)**2)==0
D=a*d-b*c
GG=(d*R**2-b*V**2)/D
YY=(a*V**2-c*R**2)/D
H=C**2-2*R*V+GG*YY
assert s.cancel(C**2*H-(C**2-R*V)**2+A*B*(k*GG+k*YY)**2)==0

def val(x,p):
    x=F(x)
    if not x: return float('inf')
    a,b=abs(x.numerator),x.denominator
    n=0
    while a%p==0: a//=p;n+=1
    while b%p==0: b//=p;n-=1
    return n

def is_local_square(x,p):
    if not x:return True
    v=val(x,p)
    if v%2:return False
    unit=x/F(p)**v
    return pow((unit.numerator*pow(unit.denominator,-1,p))%p,(p-1)//2,p)==1

# Three nonsingular coefficient sets, not just the equal-entry case.
# ac/(AB),bd/(AB),ad/A^2,bc/B^2 all rational squares.
sets=[(1,1,1,1),(4,9,16,25),(F(1,4),F(9,4),F(4,9),F(25,4))]
checks=0
for aa,bb,cc,dd in sets:
    # In the last set aa*cc=1/9, bb*dd=225/16, aa*dd=25/16,
    # bb*cc=1. All exact squares.
    root=lambda x:F(s.sqrt(s.Rational(x)))
    ell,m=root(aa*cc),root(bb*dd)
    baseA,baseB=root(aa*dd),root(bb*cc)
    assert ell*m==baseA*baseB
    for p in (101,103,107,109,113):
        for e in (-5,-3,-1,1,3,5):
            aval=F(1);bval=F(p)**e
            ar,br,cr,dr=aa*aval,bb*bval,cc*bval,dd*aval
            det=ar*dr-br*cr
            assert det
            base=baseA*aval-baseB*bval
            for depth in (abs(e)+1,abs(e)+3):
                rr=F(p)**(-depth);vv=2*rr
                gg=(dr*rr**2-br*vv**2)/det
                yy=(ar*vv**2-cr*rr**2)/det
                h=base**2-2*rr*vv+gg*yy
                assert ar*gg+br*yy==rr**2
                assert cr*gg+dr*yy==vv**2
                assert base**2*h==(base**2-rr*vv)**2-aval*bval*(ell*gg+m*yy)**2
                assert is_local_square(h,p)
                assert 4*val(rr,p)<-abs(e) and 4*val(vv,p)<-abs(e)/4
                checks+=1
# Exact contact-compatible public data for a genuine center C=R and
# W=3: Nm(theta)=-1, Nm(b)=8, so q_0=W^2/8. Fixed ell=1, chi=165
# are illustrative coefficients, not a defining specialization.
q0=F(9,8);ell0=F(1);chi=F(165)
rs=[(-ell0+sg*q0)/(2*i) for i in (1,3,7) for sg in (-1,1)]
contact_checks=0
for p in (101,103,107,109,113):
    assert all(val(x,p)==0 for x in rs)
    assert all(val(x-y,p)==0 for x,y in itertools.combinations(rs,2))
    for i,mark in enumerate(rs):
        for depth in (1,3,5):
            aval=mark+F(p)**depth
            P=(ell0**2-q0**2)/(4*aval)
            n1,n2,n3=(F(k)*aval+P/k+ell0 for k in (1,3,7))
            # kappa_B = chi*alpha_3/(alpha_1*alpha_2)
            bval=chi*F(7,3)*n1*n2/n3
            assert aval*P==(ell0**2-q0**2)/4
            assert bval*n3==chi*F(7,3)*n1*n2
            e=val(bval,p)
            assert val(aval,p)==0 and e==(depth if i<4 else -depth)
            for aa,bb,cc,dd in sets:
                root=lambda x:F(s.sqrt(s.Rational(x)))
                l,m=root(aa*cc),root(bb*dd)
                base=root(aa*dd)*aval-root(bb*cc)*bval
                ar,br,cr,dr=aa*aval,bb*bval,cc*bval,dd*aval
                det=ar*dr-br*cr
                for N in (depth+1,depth+3):
                    rr=F(p)**(-N);vv=2*rr
                    gg=(dr*rr**2-br*vv**2)/det
                    yy=(ar*vv**2-cr*rr**2)/det
                    h=base**2-2*rr*vv+gg*yy
                    assert ar*gg+br*yy==rr**2 and cr*gg+dr*yy==vv**2
                    assert base**2*h==(base**2-rr*vv)**2-aval*bval*(l*gg+m*yy)**2
                    assert is_local_square(h,p)
                    assert 4*val(rr,p)<-abs(e) and 4*val(vv,p)<-abs(e)
                    contact_checks+=1
print(json.dumps({'sympy':s.__version__,'resultants':resultants,
                  'matrix_local_counterexamples':checks,
                  'contact_compatible_local_counterexamples':contact_checks,
                  'scope':'algebraic identities and local matrix/score tests, not complete comparison or defining witnesses'},indent=2))
