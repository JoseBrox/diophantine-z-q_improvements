#!/usr/bin/env python3
"""Replay the pure square-root chart. Run with python -B."""
from functools import lru_cache
from itertools import product
import json
import sympy as sp


from check40 import Pair,D,R,a0,b,multiple,pair,plus
from padic38 import Slot, Padic, root_of_two, index, P, TARGET

d0=Pair(3,-1)
assert d0*d0==D and R==(Pair(1,1),Pair(0,2))

def symbolic():
 q,u,v,w,L,Y,D=sp.symbols('q u v w L Y D')
 z=u*v+L*w
 rows=[u**2+v**2+w**2-L**2,z**2-w**4+D*Y**4]
 b=u*v*w
 f=q**3-D*Y**4*q-(L*q+b)**2-(q-u*u)*(q-v*v)*(q-w*w)
 assert not sp.expand(f-((q*q-w*w*q)*rows[0]-q*rows[1]))
 t=sp.symbols('t')
 vals={u:t-w,v:w*w/t-w,L:t+w*w/t-w,Y:0}
 assert all(sp.cancel(row.subs(vals))==0 for row in [*rows,z-w**2])
 F=(u+v+L-w)*(u+v-L+w)*(u-v+L+w)*(u-v-L-w)
 assert sp.expand(F-4*D*Y**4-(rows[0]**2-4*w*w*rows[0]-4*rows[1]))==0
 return 5

def xroot(pt,D):
 x,y=pt
 return (x*x+D)/(2*y)

def line(P,Q,D):
 x,y=P; z,w=Q
 if x==z:
  assert y==-w
  return (3*x*x-D)/(2*y)
 return (y+w)/(x-z)

def zero(W,t,w):
 u=t-w;v=w*w/t-w;L=t+w*w/t-w
 return u,v,w,L,w*w,w*w

def residuals(Y,u,v,w,L,a,z,D):
 return (a-w*w,u*u+v*v+a-L*L,u*v+L*w-z,z*z-a*a+D*Y**4)

def exact():
 mult=lru_cache(None)(multiple)
 cnt=tan=0
 for n,k,s in product((-3,-2,-1,1,2,3),(-2,-1,2,3),(-3,-1,0,1,3)):
  i=n*k+s;j=i-n
  if not i or not j:continue
  Y=2*n
  P=mult(i);Q=mult(j);N=mult(n)
  U=plus(P,P);V=plus(Q,Q);A=plus(N,N)
  u=Y*xroot(P,D);v=-Y*xroot(Q,D);w=-Y*xroot(N,D)
  L=Y*line(U,V,D)
  a=w*w;z=u*v+L*w
  assert all(q==0 for q in residuals(Y,u,v,w,L,a,z,D))
  for pt,r,sgn in zip((U,V,A),(u,v,w),(1,-1,-1)):
   assert r*r==Y*Y*pt[0]
   assert L*r*r+u*v*w==sgn*Y**3*pt[1]
  assert z*w==-Y**3*A[1]
  assert (a/(4*d0)).trace()==n*n*(A[0]/d0).trace()
  assert (A[0]/d0).trace()>=2
  cnt+=1;tan+=int(i==-j)
 for t,w in product((Pair(1),Pair(1,1),Pair(2,-3),Pair(-4,1)),(Pair(1),Pair(2,-1))):
  assert all(q==0 for q in residuals(0,*zero(None,t,w),D))
 return dict(nonzero=cnt,tangencies=tan,zero=8)

class Original(Slot):
 def __init__(self,rho,annihilator):
  self.rho=rho;self.theta=1+rho;self.d0=3-rho;self.D=self.d0**2
  self.R=(1+rho,2*rho);self.annihilator=annihilator
  x,y=self.multiple(annihilator)
  assert x.v<0 and x.v%2==0 and 2*y.v==3*x.v
  self.epsilon=-x.v//2
  self.alpha=annihilator*y/x

def local():
 rho=Padic(root_of_two(9633).unit,cap=52)
 slots=(Original(rho,43993),Original(-rho,2753))
 out=[]
 for o in (0,1):
  r=1-o
  result=index(slots,o,r)
  assert result
  k,period,d=result
  assert d==1
  nz=zero_count=shift_count=0;least=TARGET*10
  for m,n,s0 in product(range(2),(-3,-2,-1,0,1,2,3),(0,1)):
   if not n and s0:continue
   j=k+m*period
   s=s0*slots[0].annihilator*slots[1].annihilator*P**(2*d)
   for i,slot in enumerate(slots):
    W=slot.reference(j)[2]
    assert W.v==-d
    Y=2*n
    if n:
     I=n*j+s;J=I-n
     A=slot.multiple(2*n)
     U=slot.multiple(2*I);V=slot.multiple(2*J)
     u=Y*xroot(slot.multiple(I),slot.D)
     v=-Y*xroot(slot.multiple(J),slot.D)
     w=-Y*xroot(slot.multiple(n),slot.D)
     L=Y*(U[1]+V[1])/(U[0]-V[0])
     a=w*w;z=u*v+L*w
     for pt,b0,sign in zip((U,V,A),(u,v,w),(1,-1,-1)):
      assert (b0*b0-Y*Y*pt[0]).v>=TARGET
      assert (L*b0*b0+u*v*w-sign*Y**3*pt[1]).v>=TARGET
     nz+=1;shift_count+=s0
    else:
     w=Padic(1)
     t=W+1 if i==o else 1/(W+1)
     u,v,w,L,a,z=zero(W,t,w)
     zero_count+=1
    depths=[q.v for q in residuals(Y,u,v,w,L,a,z,slot.D)]
    assert min(depths)>=TARGET
    assert (L-W).v>=d
    polar,regular=(u,v) if i==o else (v,u)
    assert (polar-W).v>=d and (regular+w).v>=d
    least=min(least,*depths)
  out.append(dict(o=o,k=k,d=d,nonzero=nz,zero=zero_count,shift=shift_count,min_residual=least))
 return out

if __name__=='__main__':
 print(json.dumps(dict(symbolic=symbolic(),exact=exact(),prime=P,local=local()),sort_keys=True,indent=2))
