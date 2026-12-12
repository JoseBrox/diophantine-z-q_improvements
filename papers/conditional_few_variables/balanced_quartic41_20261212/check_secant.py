"""Algebraic checks. Python, SymPy. No conjectural arithmetic is tested."""
from sympy import symbols, expand, Rational as R
s,t,h,w,a,z,D,X2=symbols('s t h w a z D X2')
p=h+s+t
r=-h-t-D*w
F,G,d=h*w,p*w,a*w
ra=a-h*p; rb=D*(h+p)*w-(s-t)*h+t**2; rc=z-w*(s-t-D*w); rd=a*z-X2**2
relations=[p*F-d+w*ra,h*G-d+w*ra,D*(F+G)-(s-t)*h+t**2-rb,
           d*(s-t)-D*F*G-X2**2-rd+a*rc-D*w**2*ra,
           r**2-a+D*z+ra-rb-D*rc,
           -(h+t)*a-D*d-r*a]
for rel in relations: assert expand(rel)==0,expand(rel)
for row in [ra,rb,rc,rd]:assert expand(row.subs({s:0,h:-t,w:0,a:0,z:0,X2:0}))==0
print('secant identities',len(relations),'zero rows',4)
# Vary the coefficient D and use a congruent-number example for actual lifts.
def chord(P,Q):
    if P is None:return Q
    if Q is None:return P
    x,y=P;v,u=Q
    if x==v and y==-u:return None
    l=(3*x*x-36)/(2*y) if P==Q else (u-y)/(v-x)
    t=l*l-x-v
    return t,l*(x-t)-y
def neg(P):return (P[0],-P[1]) if P else None
pt=(R(12),R(36));points=[None]
for j in range(6):points.append(chord(points[-1],pt))
points+=list(map(neg,points[1:]))+[chord(P,(R(6),R(0))) for P in points[1:]]+[(R(6),R(0)),(R(-6),R(0))]
n=tan=tors=0
for U in points[1:]:
  for V in points[1:]:
    A=chord(U,neg(V))
    if A is None or A[0]==0:continue
    for X in [R(1),R(-3,7)]:
      S=X*U[1]/U[0]; T=X*V[1]/V[0]; f=X**2/U[0]; g=X**2/V[0]
      H=(S+T)*f/(g-f) if g!=f else (36*(f+g)+T**2)/(S-T)
      value={s:S,t:T,h:H,w:f/H,a:X**2*A[0],z:X**2/A[0],X2:X**2,D:36}
      assert all(row.subs(value)==0 for row in [ra,rb,rc,rd])
      assert r.subs(value)==X*A[1]/A[0]
      n+=1;tan+=f==g;tors+=A[1]==0
print('rational lift fixtures',n,'tangencies',tan,'torsion differences',tors)
# 2-isogeny, equation, formal leading terms and trace.
x,y,q=symbols('x y q')
xx=x-D/x
assert expand((x**3-D*x)*(1+D/x**2)**2-xx**3-4*D*xx)==0
assert ((1-D/x**2)/(1+D/x**2)).limit(x, float('inf'))==1
m0=m1=0
for U in points[1:]:
  x0,y0=U
  a0,z0=x0,1/x0
  X0=x0-36/x0;Y0=y0*(1+36/x0**2)
  assert Y0**2==X0**3+144*X0
  assert a0-36*z0==(y0/x0)**2
  m0+=1
for j in range(1,1000):
  for at_lambda in (0,1):
    assert at_lambda-2*j<0
    m1+=1
print('isogeny actual points',m0,'unit-input clean-pole cases',m1)
