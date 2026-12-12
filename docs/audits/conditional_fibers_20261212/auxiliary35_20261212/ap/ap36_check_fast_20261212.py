#!/usr/bin/env python3
"""Check AP36 gate on actual E1 fibers, including a depth-two stress fixture."""
import json
import sys
from pathlib import Path
from itertools import product
from math import gcd,lcm
from fractions import Fraction
from hashlib import sha256
from collections import Counter
import sympy as sp
from sympy.ntheory.modular import solve_congruence

smooth=Path(__file__).resolve().parents[1]/'_support'
sys.path.insert(0,str(smooth))
import padic38 as z
from padic38 import Slot,Padic,power,root_of_two,coefficients,TARGET

NAMES='X X2 x00 x01 x10 x11 W0 W1 a0c a1c z0 z1 r0 r1 ell0 ell1 h0 h1 s0 s1 xc Tc A P U R V G Y Pp Qp pp qp Kp Up Vp'
COORDS=sp.symbols(NAMES)
rho=sp.Symbol('rho')
def comp(t):
 rem=sp.Poly(t,rho).rem(sp.Poly(rho*rho-2,rho))
 return rem.nth(0),rem.nth(1)
def tr(t):return 2*comp(t)[0]
def forms(x,F):
 l1,l2,L=x-F-1,x-2*F-3,x-5*F-7
 return l1,l2,l1+2*L,l2+3*L,l1+4*L,l2+5*L,L

def equations():
 X,X2=COORDS[:2]
 x0,x1,W,a,Z,r,ell,h,s=(c+rho*d for c,d in zip(COORDS[2:20:2],COORDS[3:20:2]))
 x,Tc,A,P,U,R,V,G,Y,Pp,Qp,pp,qp,Kp,Up,Vp=COORDS[20:]
 a0,b0,D=24-16*rho,-2+7*rho/2,-4*(3-rho)**2
 fields=(x0+x1+a0-W*W,x0*x1-a0*(W+b0)**2,a*Z-X2**2,r*r-a+D*Z,h*s-a*(ell+r),ell*ell-a-h-s*(ell+r))
 rows=[X2-X*X,*(v for t in fields for v in comp(t))]
 F=137+13*tr((3+rho)*(a-D*Z)/28)
 l1,l2,l3,l4,l5,l6,L=forms(x,F)
 Dc,Jc=4*l2+5*l1+20*L,2*l2+3*l1+6*L
 rows.extend((L*Tc-l1*l2,(Tc+Dc)*A-sp.Rational(7,2)*Tc*(Tc+Jc)))
 B,T=5,A+P+2*F
 nu=2*(1+rho)
 J,K=tr(ell-W),tr(rho*(ell-W))
 delta=nu**2*x0-x1
 E,Delta=T+tr(rho*delta),tr(delta)
 C=tr(h-x0+rho*(nu**2*x0+x1))
 rows.extend((A*P-1,U*E-(J+T)**2-T*Delta,R-C*C-T*U,V-K*K-(1+U)*Delta-2*J-T,
              B*G+A*Y-R**2,P*G+B*Y-V**2,
              pp**2-A*Pp,qp**2-A*Qp,Up*Vp-(B-1)**2+2*R*V-G*Y,
              (B+Pp)*Up-(B+Qp)*Kp,(B-Pp)*Vp-(B-Qp)*Kp))
 return [sp.Poly(q,*COORDS,domain=sp.QQ) for q in rows]

def symbolic(rows):
 a,b,D,G,Y=sp.symbols('a b D G Y')
 assert sp.cancel((b*G+a*Y)*(G/a+b*Y)-a*b*(Y+G/a)**2-(b-1)**2*G*Y)==0
 pressure=0
 for va,r,v in product(range(-17,18,2),range(-12,13),range(-12,13)):
  q=min(4*r-va,4*v+va)
  if 4*r<va or 4*v<-va:
   assert q<min(r+v,0) and q%2
  pressure+=1
 table=[]
 for rr in (rho,-rho):
  nu=2*(1+rr)
  table.append([sp.simplify(x.subs({rho:sp.sqrt(2)})) for x in (rr,rr-1/nu**2,-rr-1,-rr)])
 assert [(i,j) for i,j in product(range(4),repeat=2) if sp.simplify(table[0][i]-table[1][j])==0]==[(0,3),(3,0)]
 assert all(row.total_degree()==2 for row in rows)
 out=Counter()
 for row in rows:
  p=row.clear_denoms(convert=True)[1]
  for (e,c),(f,d) in product(p.terms(),repeat=2):
   out[tuple(i+j for i,j in zip(e,f))]+=int(c*d)
 support=sorted((e,c) for e,c in out.items() if c)
 assert len(rows)==26 and len(COORDS)==36 and out[(4,)+(0,)*35]==1
 assert {i for e,c in support for i,j in enumerate(e) if j}==set(range(36))
 digest=sha256(json.dumps(support,separators=(',',':')).encode()).hexdigest()
 return dict(vars=36,rows=26,degree=4,terms=len(support),largest=max(abs(c) for _,c in support),digest=digest,pressure=pressure)

def to_vec(rows):
 return [[([(i,power) for i,power in enumerate(exps) if power],int(c.p),int(c.q)) for exps,c in row.terms()] for row in rows]
def evaluate(rows,vec):
 ans=[]
 for row in rows:
  val=Padic(0)
  for exps,a,b in row:
   term=Padic(a)/b
   for i,e in exps:term*=vec[i]**e
   val+=term
  ans.append(val.v)
 assert min(ans)>=TARGET,ans
 return min(ans)
def translate(point,D,tor):
 x,y=point
 return (-D/x,D*y/(x*x)) if tor else (x,y)
def compute(slots,o,n,tor,line,sign,rows):
 p=z.P
 q=1-o
 left,right=slots[o],slots[q]
 d=right.epsilon
 w=d-left.epsilon
 assert w>=0
 scale=power(d)
 def res(v):return v.integer_residue(1)
 def nu(slot):return 2*slot.theta
 ax=[]
 for slot in slots:
  if n:
   X,Y=slot.multiple(n)
   ax.append((n*n*X,n*n/X,n*Y/X))
  else:ax.append((Padic(1),Padic(0),Padic(1)))
 a,Z,rs=zip(*ax)
 F=137+13*sum((a[i]-slot.D*Z[i])/(4*slot.d0) for i,slot in enumerate(slots))
 assert F.v>=0
 zero,one=forms(Padic(0),F),forms(Padic(1),F)
 x=-zero[line]/(one[line]-zero[line])+p
 l1,l2,l3,l4,l5,l6,L=forms(x,F)
 if sum(tt.v for tt in (l1,l2,l3,l4,l5,l6,L))!=1:return None
 Tc=l1*l2/L
 A=7*l1*l2*l3*l4/(2*L*l5*l6)
 P=1/A
 B=5;T=A+P+2*F
 assert abs(A.v)==1 and T.v==-1
 aa=res(nu(left)*(scale*left.alpha)/power(w));bb=sign*res(scale*right.alpha)
 if not (aa+bb)%p and not w:return None
 if w:
  z0=aa*pow(bb,-1,p)%p
  derivative=(-2*aa**2*pow(z0,-3,p))%p
 else:
  z0=aa*pow(aa+bb,-1,p)%p
  derivative=(-2*aa**2*pow(z0,-3,p)+2*bb**2*pow(z0-1,-3,p))%p
 assert derivative
 c0,c1=left.annihilator,right.annihilator
 def refs(zz):
  label,period=map(int,solve_congruence((tor*c0//2,c0),(1+tor*c1//2,c1),(zz*power(w),power(w+2*d+1))))
  data=[]
  for slot in slots:
   x0,y0=translate(slot.multiple(label),slot.D,tor)
   x1,y1=translate(slot.multiple(label-1),slot.D,tor)
   W=(y0+slot.R[1])/(x0-slot.R[0])
   assert W.v==-d and (W*(x1-slot.R[0])-slot.R[1]+y1).v>=TARGET
   data.append((x0,x1,W))
  x0,x1,W=zip(*data)
  db=[nu(slot)**2*x0[i]-x1[i] for i,slot in enumerate(slots)]
  Delta=sum(db);E=T+sum(slot.rho*db[i] for i,slot in enumerate(slots))
  assert E.v==-2*d
  return label,x0,x1,W,Delta,E
 def lift(D1):
  zz=z0
  for i in range(1,2*d+1):
   label,x0,x1,W,Delta,E=refs(zz)
   error=Delta+T-D1
   assert error.v>=i-2*d
   zz-=power(i)*(res(error*power(2*d-i))*pow(derivative,-1,p)%p)
  label,x0,x1,W,Delta,E=refs(zz)
  assert (Delta+T-D1).v>=1
  def move(y):
   sec=[]
   e=power(3*d-1-left.epsilon)
   extra=int(solve_congruence((0,lcm(c0,c1)),(e*y,e*p*p))[0]) if n else 0
   for i,slot in enumerate(slots):
    if n:
     I=n*label+extra
     U=translate(slot.multiple(I),slot.D,(n*tor)%2)
     V=translate(slot.multiple(I-n),slot.D,(n*tor)%2)
     ell=n*(U[1]+V[1])/(U[0]-V[0])
     h=n*n*U[0]
     s=a[i]*(ell+rs[i])/h
    else:
     ell=W[i]+(power(d-1)*y if i==o else 0)
     s=1/(ell-1)
     for _ in range(20):s=1/(ell-1-s)
     if i!=o:s=1/s
     h=(ell+1)/s
    sec.append((ell,h,s))
   ell,h,s=zip(*sec)
   C=sum(h[i]-x0[i]+slot.rho*(nu(slot)**2*x0[i]+x1[i]) for i,slot in enumerate(slots))
   J=sum(ell[i]-W[i] for i in range(2))
   K=sum(slot.rho*(ell[i]-W[i]) for i,slot in enumerate(slots))
   assert C.v>=-1 and min(J.v,K.v)>=0
   return ell,h,s,C,J,K
  data=move(0);diff=res(p*(move(1)[3]-data[3]))
  assert diff
  y=-res(p*data[3])*pow(diff,-1,p)%p
  val=move(y)[3]
  y+=p*(-res(val)*pow(diff,-1,p)%p)
  ell,h,s,C,J,K=move(y)
  assert C.v>=1
  return (J,K,C,Delta,E,x0,x1,W,ell,h,s)
 prelim=lift(0)
 J,K=prelim[:2]
 kappa=res(T*T/prelim[4])
 if kappa==1:return None
 correction=(-2*res(J)-(res(K*K)*pow(1-kappa,-1,p) if A.v<0 else 0))%p
 J,K,C,Delta,E,x0,x1,W,ell,h,s=lift(correction)
 assert res(J)==res(prelim[0]) and res(K)==res(prelim[1])
 U=((J+T)**2+T*Delta)/E
 R=C*C+T*U;V=K*K+(1+U)*Delta+2*J+T
 assert U.v>=2*d-1 and R.v>=int(A.v>0) and V.v>=int(A.v<0)
 G=(B*R*R-A*V*V)/(B*B-1)
 Y=(B*V*V-P*R*R)/(B*B-1)
 H=(B-1)**2-2*R*V+G*Y
 assert (H-(B-1)**2).v>=1
 assert ((B-1)**2*H-((B-1)**2-R*V)**2+A*B*(Y+P*G)**2).v>=TARGET
 root=Padic(B-1)
 for _ in range(7):root=(root+H/root)/2
 fields=x0,x1,W,a,Z,rs,ell,h,s
 vec=(Padic(n),Padic(n*n),*(a for pair in fields for a in coefficients(*pair,slots[0].rho)),
   x,Tc,A,P,U,R,V,G,Y,*(Padic(0) for _ in range(4)),root,root,root)
 return (A.v,R.v,V.v,evaluate(rows,vec))

def replay(rows,p,root,c0,c1,tor,ns):
 z.P=p;power.cache_clear()
 rho=Padic(root_of_two(root).unit,cap=55 if p>1000 else 160)
 slots=Slot(rho,c0),Slot(-rho,c1)
 tests=[]
 for o in range(2):
  if slots[o].epsilon>slots[1-o].epsilon:continue
  for n,line,sign in product(ns,range(7),(-1,1)):
   item=compute(slots,o,n,tor,line,sign,rows)
   if item:tests.append([o,n,line,sign,*item])
 signs=Counter(a[4] for a in tests)
 assert min(signs.values())>0 and len(signs)==2
 assert any(a[1]==0 for a in tests) and any(a[1]!=0 for a in tests)
 return dict(p=p,orders=[c0,c1],tor=tor,eps=[s.epsilon for s in slots],lifts=len(tests),
  positive=signs[1],negative=signs[-1],zero=sum(t[1]==0 for t in tests),
  orientations=sorted({t[0] for t in tests}),signs=sorted({t[3] for t in tests}),
  lines=sorted({t[2] for t in tests}),min_depth=min(a[-1] for a in tests),
  digest=sha256(json.dumps(tests,separators=(',',':')).encode()).hexdigest())
if __name__=='__main__':
 rows=equations()
 print(json.dumps(symbolic(rows),sort_keys=True),flush=True)
 sparse=to_vec(rows)
 print(json.dumps(replay(sparse,176081,9633,43993,2753,0,(0,1,-1,2)),sort_keys=True),flush=True)
 print(json.dumps(replay(sparse,47,7,6,8,1,(0,1,-1,2)),sort_keys=True),flush=True)
