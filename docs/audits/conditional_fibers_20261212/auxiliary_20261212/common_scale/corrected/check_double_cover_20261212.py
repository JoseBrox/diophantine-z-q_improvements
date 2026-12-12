"""Finite algebra checks for double-cover-obstruction-20261212.md."""
import sympy as sp

s,t,alpha,beta,gamma = sp.symbols("s t alpha beta gamma")
assert sp.expand(s*(alpha**2*s+(alpha*beta+gamma)*t)
                 + t*((alpha*beta-gamma)*s+beta**2*t)
                 - (alpha*s+beta*t)**2) == 0
V,W,U,T,a,b = 1,t,3*(1+t)/4,3*(1+t)/10,(9*t-1)/10,(t-9)/10
A,D,E = a*b,U**2-V**2,U**2-W**2
assert sp.expand(A+V*W-T**2)==0
roots = sorted(sp.solve(A*D*E,t))
assert roots == [sp.Rational(x,y) for x,y in [(-7,3),(-3,7),(1,9),(1,3),(3,1),(9,1)]]
samples = [roots[0]-1]+[(x+y)/2 for x,y in zip(roots,roots[1:])]+[roots[-1]+1]
for r in roots+samples:
    vals=[z.subs(t,r) for z in (A,D,E)]
    assert min(vals)<0<max(vals)
assert [sp.sign(sp.Poly(z,t).LC()) for z in (A,D,E)]==[1,1,-1]
print("Real sample",roots,"and all seven intervals, including both ends")

a,b,V,W,T,U,l,h = sp.symbols("a b V W T U l h")
A,D,E = a*b,U**2-V**2,U**2-W**2
base = a*b+V*W-T*T
for Z in [D,E]:
    for k in [0,1]:
        assert sp.hessian(A-l*Z-k*base,(a,b,V,W,T,U)).rank()==4
assert sp.hessian(D-E,(a,b,V,W,T,U)).rank()==2
assert sp.hessian(D-l*E,(a,b,V,W,T,U)).rank()==3
assert sp.hessian(D-l*E-h*base,(a,b,T)).rank()==3
assert sp.hessian(base,(a,b,V,W,T,U)).rank()==5
print("Ranks for the hyperplane classification")

p,q,r,x,y,z = sp.symbols("p q r x y z")
# Relations in the biquadratic extension with x*y=A*z, etc.
delta=(p*x+q*y+r*z)**2-(p*p*A*D+q*q*A*E+r*r*D*E)-2*(q*r*E*x+p*r*D*y+p*q*A*z)
relations = [x*x-A*D,y*y-A*E,z*z-D*E,x*y-A*z,x*z-D*y,y*z-E*x]
ordered = (x,y,z,a,b,U,V,W,p,q,r)
assert sp.reduced(delta,relations,*ordered)[1]==0
print("Character identities")
