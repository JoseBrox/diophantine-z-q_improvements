#!/usr/bin/env python3
"""Exact division-polynomial and valuation checks for the avoided-direction lock."""
from functools import lru_cache
from itertools import product
from math import lcm
from sympy import factorint
from sympy.ntheory.modular import crt
import json


def ring(p, digits):
    n = p**digits
    def c(x): return (x % n, 0)
    def add(a,b): return ((a[0]+b[0]) % n,(a[1]+b[1]) % n)
    def neg(a): return ((-a[0]) % n,(-a[1]) % n)
    def sub(a,b): return add(a,neg(b))
    def mul(a,b): return ((a[0]*b[0]+2*a[1]*b[1]) % n,(a[0]*b[1]+a[1]*b[0]) % n)
    def sc(a,k): return mul(a,c(k))
    def power(a,k):
        x=c(1)
        while k:
            if k&1:x=mul(x,a)
            a=mul(a,a);k//=2
        return x
    def inv(a):
        z=pow((a[0]*a[0]-2*a[1]*a[1]) % n,-1,n)
        return (a[0]*z % n,-a[1]*z % n)
    return n,c,add,sub,mul,sc,power,inv


def division(p,digits):
    mod,c,add,sub,mul,sc,powr,inv=ring(p,digits)
    x=c(-1);y=(-12 % mod,7 % mod)
    aa=sc(powr((7 % mod,-4 % mod),2),-3)
    assert powr(y,2)==add(powr(x,3),mul(aa,x))
    two_y_inv=inv(sc(y,2))
    psi4=sc(mul(y,sub(sub(add(powr(x,6),sc(mul(aa,powr(x,4)),5)),sc(mul(powr(aa,2),powr(x,2)),5)),powr(aa,3))),4)
    base=[c(0),c(1),sc(y,2),sub(add(sc(powr(x,4),3),sc(mul(aa,powr(x,2)),6)),powr(aa,2)),psi4]
    @lru_cache(None)
    def psi(k):
        if k<0:return sc(psi(-k),-1)
        if k<=4:return base[k]
        m=k//2
        if k&1:return sub(mul(psi(m+2),powr(psi(m),3)),mul(psi(m-1),powr(psi(m+1),3)))
        return mul(mul(psi(m),two_y_inv),sub(mul(psi(m+2),powr(psi(m-1),2)),mul(psi(m-2),powr(psi(m+1),2))))
    def coords(k):
        z=psi(k)
        phi=sub(mul(x,powr(z,2)),mul(psi(k+1),psi(k-1)))
        omega=mul(sub(mul(psi(k+2),powr(psi(k-1),2)),mul(psi(k-2),powr(psi(k+1),2))),inv(sc(y,4)))
        return phi,omega,z
    return mod,psi,coords


def val(a,p,digits):
    if a==0:return digits
    v=0
    while a%p==0:a//=p;v+=1
    return v


def sqrt2_lift(p,digits):
    r=next(i for i in range(1,p) if i*i%p==2)
    mod=p
    for _ in range(1,digits):
        r+=mod*((-(r*r-2)//mod*pow(2*r,-1,p))%p)
        mod*=p
    assert (r*r-2)%mod==0
    return r


def split_direction(p,digits):
    mod,psi,coords=division(p,digits)
    r=sqrt2_lift(p,digits)
    ev=lambda z,i:(z[0]+z[1]*(r if i==0 else -r))%mod
    roots=(r%p,(-r)%p)
    orders=[];group_orders=[]
    for i,rr in enumerate(roots):
        aa=-3*(7-4*rr)**2%p
        n=p+1+sum((0 if (z:=(x*x*x+aa*x)%p)==0 else (1 if pow(z,(p-1)//2,p)==1 else -1)) for x in range(p))
        group_orders.append(n)
        o=n
        assert ev(psi(o),i)%p==0
        for l in factorint(n):
            while o%l==0 and ev(psi(o//l),i)%p==0:o//=l
        assert o%4==0 and ev(psi(o),i)%p==0
        phi,om,z=coords(o//2)
        assert ev(z,i)%p!=0 and ev(phi,i)%p==0 and ev(om,i)%p==0
        orders.append(o)
    L=lcm(*orders)
    phi,om,z=coords(L)
    depths=[];lead=[]
    for i in range(2):
        assert ev(phi,i)%p and ev(om,i)%p
        zz=(-ev(phi,i)*ev(z,i)*pow(ev(om,i),-1,mod))%mod
        d=val(zz,p,digits);assert 0<d<digits
        depths.append(d);lead.append(zz//p**d%p)
    forbidden=[] if depths[0]!=depths[1] else [lead[0]*pow(lead[1],-1,p)%p, -lead[0]*pow(lead[1],-1,p)%p]
    k=next(x for x in range(1,p) if x not in forbidden)
    r1=(1-k)*pow(2*roots[0],-1,p)%p;r0=(1-r1*roots[0])%p
    assert (r0+r1*roots[0])%p==1 and (r0+r1*roots[1])%p==k
    checked=0
    for m in set([L*j for j in range(1,17)]+[L*p*j for j in range(1,5)]+[L//2*j for j in range(1,11)]):
        phi,om,z=coords(m)
        if all(ev(z,i)%p==0 for i in range(2)):
            ds=[];ls=[]
            for i in range(2):
                assert ev(phi,i)%p and ev(om,i)%p
                zz=(-ev(phi,i)*ev(z,i)*pow(ev(om,i),-1,mod))%mod
                d=val(zz,p,digits);assert 0<d<digits
                ds.append(d);ls.append(zz//p**d%p)
            if ds[0]==ds[1]:
                ratio=ls[0]*pow(ls[1],-1,p)%p
                assert ratio in forbidden and k not in [ratio,-ratio%p]
            checked+=1
    return dict(p=p,group_orders=group_orders,orders=orders,L=L,depths=depths,parameter_leads=lead,forbidden_slot_ratios=sorted(forbidden),slot_residues=[1,k],r_residue=[r0,r1],formal_multiples_checked=checked)


def inert_direction(p,digits):
    mod,psi,coords=division(p,digits)
    _,c,add,sub,mul,sc,powr,inv=ring(p,digits)
    zero=lambda a:all(x%p==0 for x in a)
    o=p+1
    assert zero(psi(o))
    for l in factorint(o):
        while o%l==0 and zero(psi(o//l)):o//=l
    assert o%2==0
    phi,om,z=coords(o//2)
    assert not zero(z) and zero(phi) and zero(om)
    phi,om,z=coords(o)
    assert not zero(phi) and not zero(om)
    zz=sc(mul(mul(phi,z),inv(om)),-1)
    d=min(val(x,p,digits) for x in zz);assert 0<d<digits
    zlead=tuple(x//p**d%p for x in zz)
    _,_,_,_,_,_,_,invp=ring(p,1)
    clead=invp(zlead)
    det=lambda a,b:(a[0]*b[1]-a[1]*b[0])%p
    r0=next(a for a in [(1,0),(0,1),(1,1)] if det(a,clead))
    checked=0
    for m in [o*j for j in range(1,17)]+[o*p*j for j in range(1,5)]:
        phi,om,z=coords(m)
        zz=sc(mul(mul(phi,z),inv(om)),-1)
        depth=min(val(x,p,digits) for x in zz);assert 0<depth<digits
        lead=tuple(x//p**depth%p for x in zz)
        direction=invp(lead)
        assert det(direction,clead)==0 and det(r0,direction)!=0
        checked+=1
    return dict(p=p,order=o,L=o,depth=d,parameter_lead=list(zlead),slope_direction=list(clead),r_residue=list(r0),formal_multiples_checked=checked)


def main():
    q,lam=1249,307
    sq=split_direction(q,10);il=inert_direction(lam,10)
    assert sq==split_direction(q,14) and il==inert_direction(lam,14)
    assert pow(lam,(q-1)//2,q)==q-1
    rstar=[int(crt([q,lam],[sq['r_residue'][i],il['r_residue'][i]])[0]) for i in range(2)]
    cs=[next(k for k in range(1,p) if pow(-k%p,(p-1)//2,p)==p-1) for p in (q,lam)]
    cstar=int(crt([q,lam],cs)[0]);assert cstar>0
    count=0
    for w,s,e,g in product(range(-10,11),range(-12,13),range(-23,24,2),range(-24,25,2)):
        h=min(0,w);L4=4*s-abs(e);t=2*s-abs(e)-1
        if w>0 and g>0:continue
        correction=(g if w>0 else min(g,2*w))-3
        assert correction%2==1 and t%2==0
        assert correction<=2*h-3 and 4*t<2*L4
        assert 4*min(t,correction)<4*h+L4
        count+=1
    print(json.dumps(dict(split=sq,inert=il,rstar=rstar,cstar=cstar,finite_profiles=count,margin='139/625'),indent=2))

if __name__=='__main__':main()
