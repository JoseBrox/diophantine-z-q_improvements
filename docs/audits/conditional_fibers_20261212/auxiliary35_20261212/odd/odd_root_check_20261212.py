#!/usr/bin/env python3
"""Replay the elliptic identities, 5-adic class and actual prime signs."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys
import sympy as sp

support=Path(__file__).resolve().parents[1]/'_support'
sys.path.insert(0,str(support))
from check40 import Pair,D,R,a0 as theta,b,multiple,pair,plus
from padic38 import Slot, Padic, root_of_two, index, P, TARGET, crt
from square_chord_check_20261212 import Original,line

d0=Pair(3,-1)
a0,b0=Pair(24,-16),Pair(-4,7)/2
w0=b0/2
assert d0*d0==D and R==(theta,Pair(0,2))

def symbolic():
 q,u,v,w,L,Y,d,t=sp.symbols('q u v w L Y d t')
 z=t*u*v+L*w
 rows=[t*(u**2+v**2)+w**2-L**2,z**2-w**4+d**2*Y**4]
 h=t*u*v*w
 f=q**3-d**2*Y**4*q-(L*q+h)**2-(q-t*u*u)*(q-t*v*v)*(q-w*w)
 assert not sp.expand(f-((q*q-w*w*q)*rows[0]-q*rows[1]))
 x,y,B,s=sp.symbols('x y B s')
 ref=(q-2*B*s)/(s**2-4*t)
 extra=-(q+2*B*s)/(s**2-4*t)
 Z=1/(s**2-4*t)
 def reduce(e):
    return sp.factor(sp.cancel(e).as_numer_denom()[0].subs(q**2,s**4-16*d**2).subs(B**2,t-d**2/t))
 assert reduce(ref*extra+1+4*(t+d*d/t)*Z)==0
 assert reduce((ref+extra)**2-16*B**2*Z*(1+4*t*Z))==0
 xp=s*s/4;yp=s*q/8
 assert reduce(((yp-t*B)/(xp-t))**2-xp-t-t*ref**2)==0
 assert reduce(((yp+t*B)/(xp-t))**2-xp-t-t*extra**2)==0
 return 5

@lru_cache(None)
def original(n):
    assert n
    return multiple(n)

@lru_cache(None)
def iso(n,t):
    assert n
    x,y=original(n)
    X,Y=x-D/x,y*(1+D/(x*x))
    if t:
        X,Y=4*D/X,-4*D*Y/(X*X)
    assert Y*Y==X*X*X+4*D*X
    return X,Y

def formulas(pt,theta,d,b):
    x,y=pt
    s=y/x;q=x-4*d*d/x;Z=1/(s*s-4*theta)
    f=(q-2*b*s)*Z;g=-(q+2*b*s)*Z
    return f,g,Z

def rows_ref(f,g,Z,theta,d,b):
    return (f*g+1+4*(theta+d*d/theta)*Z,(f+g)*(f+g)-16*b*b*Z*(1+4*theta*Z))

def rows(X,u,v,w,L,e,r,th,d):
    return (e*r-X*X,w*w-d*X*(e+r)/2,th*(u*u+v*v)+w*w-L*L,th*u*v+L*w-d*X*(e-r)/2)

@lru_cache(None)
def ref(i,t):
    if i:f,g,Z=formulas(iso(i,t),theta,d0,b)
    else:f,g,Z=Pair((-1)**t),Pair(-(-1)**t),Pair(0)
    assert theta*f*f==original(2*i+1)[0]
    assert theta*g*g==original(2*i-1)[0]
    assert all(v==0 for v in rows_ref(f,g,Z,theta,d0,b))
    return f,g,Z

def local_class(t):
    x,y=t.as_numer_denom();x,y=int(x),int(y);v=0
    assert x
    while x%5==0:x//=5;v+=1
    while y%5==0:y//=5;v-=1
    return v,x*pow(y,-1,5)%5

def exact():
    cnt=tan=0
    for i,j,t,r in product(range(-4,5),range(-4,5),range(2),range(2)):
        if i==j:continue
        X=i-j
        f,g,Z=ref(i,t)
        assert g==ref(i-1,t)[0]
        u=X*f;v=X*ref(j,r)[0]
        A=iso(X,t^r)
        w=X*A[1]/(2*A[0]);f1=X*A[0]/(2*d0);e=X*X/f1
        L=X*line(original(2*i+1),original(2*j+1),D)
        assert all(z==0 for z in rows(X,u,v,w,L,e,f1,theta,d0))
        for pt,x0,eps in zip((original(2*i+1),original(2*j+1),original(2*X)),(theta*u*u,theta*v*v,w*w),(1,-1,-1)):
            assert x0==X*X*pt[0]
            assert L*x0+theta*u*v*w==eps*X**3*pt[1]
        assert w*w-X*0==X*X*original(2*X)[0]
        assert (e+f1)/2==X*original(2*X)[0]/d0
        cnt+=1;tan+=i==-j-1
    for r in (Pair(1),Pair(3,-5),Pair(0)):
        assert all(z==0 for z in rows(0,*([Pair(0)]*5),r,theta,d0))
    coeff=Pair(0,1)/d0
    vals=[]
    for n,t in product(range(1,21),range(2)):
        x=iso(n,t)[0]
        ord,unit=local_class((coeff*x).trace())
        assert ord%2==0 and (unit in {1,4})==bool(t)
        if n==5:
            vals.append(tuple(map(local_class,x.parts())))
    return dict(nonzero=cnt,tangencies=tan,zero=3,character5=40,formal5=vals)

def local():
    rho=Padic(root_of_two(9633).unit,cap=78)
    os=(Original(rho,43993),Original(-rho,2753))
    ss=(Slot(rho,43993),Slot(-rho,2753))
    out=[]
    for o in (0,1):
        a,b1=ss[o],ss[1-o]
        h,period=crt((((a.annihilator-1)//2,a.annihilator),((b1.annihilator+1)//2,b1.annihilator),(3,P**4)))
        least=100;count=0
        for n,tH,tU,tV in product((-3,-2,-1,1,2,3),range(2),range(2),range(2)):
            i=(n*(2*h+1)-1)*pow(2,-1,period)%period
            j=i-n
            for k,slot in enumerate(ss):
                origin=os[k]
                th=slot.theta;d=slot.d0;bb=2*slot.rho/th
                w0=slot.R[1]/(2*slot.R[0]);ar=slot.R[0]
                f,g,Z=formulas(slot.multiple(h),th,d,bb)
                f*=(-1)**tH;g*=(-1)**tH
                u=n*((-1)**tU)*formulas(slot.multiple(i),th,d,bb)[0]
                v=n*((-1)**tV)*formulas(slot.multiple(j),th,d,bb)[0]
                A=slot.multiple(n)
                X=A[0] if tU==tV else 4*d*d/A[0]
                w=n*((-1)**(tU^tV))*A[1]/(2*A[0])
                r=n*X/(2*d);e=n*n/r
                C,F=origin.multiple(2*i+1),origin.multiple(2*j+1)
                L=n*(C[1]+F[1])/(C[0]-F[0])
                L0=(w0*w0-ar/2-th*f*g)/w0
                residual=[x.v for x in (*rows_ref(f,g,Z,th,d,bb),*rows(n,u,v,w,L,e,r,th,d))]
                assert min(residual)>=TARGET
                least=min(least,*residual)
                polar,reg,vp,vr,sign=(f,g,u,v,tU^tH) if k==o else (g,f,v,u,tV^tH)
                assert polar.v==vp.v==-1 and reg.v==vr.v==w.v==0
                assert (vp-(-1)**sign*polar).v>=1
                assert (vr*w0-(-1)**sign*reg*w).v>=1
                assert (L-L0).v>=1
                assert (u*v-w*f*g/w0).v>=0
                count+=1
        out.append(dict(o=o,h=h,checks=count,min_residual=least))
    return out

if __name__=='__main__':
    print(json.dumps(dict(symbolic=symbolic(),exact=exact(),prime=P,local=local()),sort_keys=True,indent=2))
