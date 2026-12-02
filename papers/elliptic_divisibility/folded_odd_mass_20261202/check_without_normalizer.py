#!/usr/bin/env python3
"""Exact valuation checks for the 16-coordinate continuation, not a proof of WM."""
from itertools import product
from math import prod

def clip(v,d): return max(2*v,-d)
def gate(v,d,E=0): return max(0,2*(E+clip(v,d))-d)

def val_unit(n,p):
    k=0
    while n%p==0:
        n//=p;k+=1
    return k,n

def classes(n):
    v2,u=val_unit(n,2);v7,w=val_unit(n,7)
    return (v2%2,u%8,v7%2,pow(w%7,3,7))

def main():
    s=5;L=16*(s+2);m=4*L+4;count=0
    for d,r,a,g,k in product(range(1,80,2),range(1,20,2),range(-12,33),[-5,0],(1,2,25,100)):
        B=max(0,2*a-(2*k-1)*r)
        assert gate(g,d)==0
        f=min(0,-d+2*L*clip(B,d))
        if d+2*f>=0:
            assert a>=k and B>0
        count+=1
    for ss,H in product(range(1,80,2),range(2,101)):
        LL=16*(ss+2)
        assert -14*(ss+2)*H+4*LL*H>0
        count+=1
    for d,a,k in product(range(1,80,2),range(-20,101),(1,2,16,528)):
        f=min(0,(1-4*k)*d+2*clip(a,d))
        if d+2*f>=0: assert a>=k
        count+=1
    for nu,k,ss in product(range(1,120,2),(1,2,16,528),range(1,12,2)):
        d=nu
        g=gate(nu,d)
        assert g==3*nu
        LL=16*(ss+2);mm=4*LL+4
        assert -d+2*(mm*g-LL*d)>0
        assert (1-4*k)*d+2*((8*k+8)*g-d)>0
        assert -1+2*(mm*gate(1,1)-LL)>0
        assert (1-4*k)+2*((8*k+8)*gate(1,1)-1)>0
        count+=1
    for d,k,ss,corr in product(range(1,43),(1,2,16,528),range(1,12,2),(0,2)):
        E=1000
        g=2*(E-d-corr)-d
        LL=16*(ss+2);mm=4*LL+4
        assert g>0
        assert -d+2*(-corr+mm*g-LL*(d+corr))>=d+4
        assert (1-4*k)*d+2*(-corr+(8*k+8)*g-d-corr)>=d+4
        count+=1
    cs={classes(prod(p for p,b in zip((2,3,5,7,17),bits) if b))
        for bits in product((0,1),repeat=5)}
    assert len(cs)==32
    for m0,par,mu,p in product(range(100,300),(0,1),(0,1),(2,3,5,7,11,17)):
        target=40+((m0-par)%2)
        nu=m0-target
        assert nu%2==par and nu>0
        d=target+mu-(8 if p==2 else 0)
        assert 32<=d<=42
        count+=1
    assert count==175576
    assert 7+12+7+6+7+1==40
    assert 1+10+1+1+2+1==16
    print('PASS: 175576 exact valuation cases; 32/32 local squareclass pairs; census 16')

if __name__=='__main__':main()
