#!/usr/bin/env python3
"""Independent generic multiplier, arrangement and valuation checks."""
import sympy as s
from itertools import product,combinations
from fractions import Fraction
x,b,t,c=s.symbols('x b t c',nonzero=True)
D=(c*c-t**4)/4
K=s.QQ.frac_field(t,c)
relation=s.Poly(b*b-x**4-4*D,b,domain=s.QQ.frac_field(t,c,x))
beta=(4*D-t**4)/(2*c*t**3)
alpha=-c/t-beta*t*t
g=b+alpha*x+beta*x**3
I=-x*c-b*t
C=(b*c-x*x*t*t-4*D)/(2*D)
weights=[]
for num,den in [(g,1),(g*I,x*x-t*t),(g*I*I,(x*x-t*t)**2),(g*C,(x+t)**2)]:
    p=s.Poly(num,b,domain=s.QQ.frac_field(t,c,x)).rem(relation)
    ps=[]
    for i in [0,1]:
        q,r=s.div(s.Poly(p.nth(i),x,domain=K),s.Poly(den,x,domain=K))
        assert r.is_zero
        ps.append((q.degree() if not q.is_zero else -100)+2*i)
    weights.append(max(ps))
assert weights==[3,3,3,3]
lines=[(2*a,sg,1) for a in [1,3,7] for sg in [-1,1]]+[(0,1,0),(0,0,1)]
def norm(v):
    return tuple(Fraction(z,next(x for x in v if x)) for z in v)
points={}
for i,j in combinations(range(8),2):
    u,v=lines[i],lines[j]
    p=norm((u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]))
    points[p]={k for k,L in enumerate(lines) if sum(a*b for a,b in zip(L,p))==0}
assert sum(len(v)==3 for v in points.values())==5 and max(map(len,points.values()))==3
cases=0
for w,ss,e in product(range(-20,21),range(-20,21),range(-39,40,2)):
    h=min(w,2*w);L4=4*ss-abs(e);tt=2*ss-abs(e)-1
    assert tt%2==0
    if w<0:
        assert (2*h-3)%2==1
        assert 4*min(tt,2*h-3)<4*h+L4
    elif L4<=-4:
        assert tt<=-4 and 4*tt<4*h+L4
    else:
        assert 4*(w-1)<min(8*h,4*h+L4)
    cases+=1
for w in range(-100,101):
    assert abs(8*w-4)>=4
    for z in range(-20,21): assert (8*w-4*z-1)%2==1
assert Fraction(98,100)-Fraction(38,100)-Fraction(51,100)**2==Fraction(3399,10000)
print({'cubic_multiplier_weights':weights,'plane_intersections':len(points),'triple_points':5,'auxiliary_lock_profiles':cases,'explicit_margin':'3399/10000','degree_bound':1+128*98})
