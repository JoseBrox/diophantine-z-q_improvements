#!/usr/bin/env python3
"""Exact identity and finite local checks, not a defining polynomial."""
from fractions import Fraction as F
import itertools,json
import sympy as sp

# Fixed-ratio conic and genus-one model.
beta,l,c,w,y,d=sp.symbols('beta l c w y d')
a=(beta-1)*c;b=4*l*l*beta
row=(beta-1)**2*y*y+2*l*(beta+1)*y+l*l-c*c*w**4
assert sp.expand(((beta-1)**2*y+l*(beta+1))**2-a*a*w**4-b-(beta-1)**2*row)==0
x=2*a*(d+a*w*w);ye=2*a*w*x
assert sp.factor(ye*ye-x*x*x+4*a*a*b*x)==sp.factor(-8*a**3*(d+a*w*w)*(d*d-a*a*w**4-b))
# Actual rational doubling on the fixed-ratio fiber, for C=R,
# q0=W^2/8, illustrative ell=1 and W=1. NOT a full defining lift.
def contact(z,w,l,c):
    return ((c*c*w**4-(z-l)**2)/(4*l), (c*c*w**4-(z+l)**2)/(4*l))
l,c,w,z=F(1),F(1,8),F(1),F(2)
A,y=contact(z,w,l,c);beta=A/y;a=(beta-1)*c;b=4*l*l*beta
d=(beta-1)**2*y+l*(beta+1)
assert d*d==a*a*w**4+b
x=2*a*(d+a*w*w);ye=2*a*w*x
k=-4*a*a*b
assert ye*ye==x**3+k*x
slope=(3*x*x+k)/(2*ye);x2=slope*slope-2*x;ye2=slope*(x-x2)-ye
assert ye2*ye2==x2**3+k*x2 and x2
w2=ye2/(2*a*x2);d2=x2/(2*a)-a*w2*w2
y2=(d2-l*(beta+1))/(beta-1)**2;A2=beta*y2
assert (A2+y2+l)**2-4*A2*y2==c*c*w2**4
assert A2/y2==A/y and ((w2-1)/2).denominator>1
# Two-product matrix identity. AP=L^2, BT=M^2.
A,B,L,M,R,V,G,Y=sp.symbols('A B L M R V G Y',nonzero=True)
P=L*L/A;T=M*M/B;C=L-M;Delta=L*L-M*M
G0=(P*R*R-B*V*V)/Delta;Y0=(A*V*V-T*R*R)/Delta
H=C*C-2*R*V+G0*Y0
assert sp.cancel(C*C*H-(C*C-R*V)**2+A*T*(G0+L*M/(A*T)*Y0)**2)==0

def val(x,p):
    x=F(x)
    if not x:return float('inf')
    n,d=abs(x.numerator),x.denominator;k=0
    while n%p==0:n//=p;k+=1
    while d%p==0:d//=p;k-=1
    return k
# Check exact valuation pressure, all finite depth cases enumerated;
# proof covers all integers and zeros separately.
profiles=0;bad=0;even=0
for p in (101,103,107):
    l,m=F(2),F(3);delta=l*l-m*m;C=l-m
    for s,b in itertools.product(range(-3,4),repeat=2):
        if (s-b)%2==0:continue
        av=F(p)**s;bv=F(p)**b;pv=l*l/av;tv=m*m/bv
        assert val(av*tv,p)%2==1
        assert val(av*bv+pv*tv,p)==-abs(s+b)
        for r,v in itertools.product(range(-4,5),repeat=2):
            rr=F(p)**r;vv=2*F(p)**v
            gg=(pv*rr*rr-bv*vv*vv)/delta;yy=(av*vv*vv-tv*rr*rr)/delta
            hh=C*C-2*rr*vv+gg*yy
            assert C*C*hh==(C*C-rr*vv)**2-av*tv*(gg+l*m/(av*tv)*yy)**2
            assert val(gg*yy,p)==min(4*r-s-b,4*v+s+b)
            if 4*r<=s+b or 4*v<=-s-b:
                assert hh and val(hh,p)%2==1;bad+=1
            if not hh or val(hh,p)%2==0:
                assert 4*r>s+b and 4*v>-s-b;even+=1
            profiles+=1
# One-slot rotation obstruction: check the geometric branch planes,
# their nonsingular conics, and exact coefficient relation. This is
# not a computational proof of the divisor-degree argument.
U,V,W,p,Z,r,h=sp.symbols('U V W p Z r h')
q1=W*W-r*p*p-h*h*Z*Z;q2=U*U-V*V-r*p*p
for sv,su in itertools.product((-1,1),repeat=2):
    sub={V:sv*h*Z,U:su*W}
    assert sp.expand(q1.subs(sub)-q2.subs(sub))==0
    assert sp.expand((V*V-h*h*Z*Z).subs(sub))==0
    assert sp.det(sp.diag(1,-r,-h*h))!=0
f,g,k=sp.symbols('f g k')
pol=f*(V*V-h*h*Z*Z)+g*q1+k*q2
assert sp.Poly(pol,U,V,W,p,Z).coeff_monomial(U**2)+sp.Poly(pol,U,V,W,p,Z).coeff_monomial(V**2)==f
print(json.dumps({'sympy':sp.__version__,'fixed_ratio_example':{'ell':'1','beta':str(beta),'W_before':'1','W_after_doubling':str(w2),'X_after_doubling':str((w2-1)/2),'same_class_ratio_verified':True,'scope':'algebraic contact only'},'two_product_matrix':{'profiles':profiles,'bad_pressure_odd_score':bad,'even_or_zero_score_profiles':even,'scope':'exact local matrix profiles, no trace or global realization'},'rotation_branch_conics_checked':4,'torsion_beta_bound':2*sum(i*i for i in range(1,13))},indent=2))
