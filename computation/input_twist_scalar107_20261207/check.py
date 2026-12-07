#!/usr/bin/env python3
from fractions import Fraction as Q
from math import gcd
from itertools import product

def v(x,p):
    x=Q(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k
def J(x):
    z=420*x
    return z**4+9*z*z+1
def F6(x):
    y=2401+2268945*2**20*x*x
    return 2731722*y*(y-1)*(32*y+343)
def gamma(x):return 1+F6(x)*J(x)*(1+2*x*(x-1))/159859578816
def modunit(x,p,m):
    x=Q(x)/Q(p)**v(x,p)
    return x.numerator*pow(x.denominator,-1,m)%m
for p in (2,3,5,7,193,337):
    assert all((t**4+9*t*t+1)%p for t in range(p))
for x in range(-150,151):
    y=2401+2268945*2**20*x*x
    assert F6(x)==-2249690531046-2229228065876575518720*x*x+207974630052625121280*x*x*y*y+210733230246*y*y
    assert J(x)%8==1
    assert gamma(Q(x)).denominator==1 and gamma(Q(x))%4==0
    for p in (3,5,7):assert J(x)%p==1
count=0
for p,l,n in product((2,3,5,7,11,13,17,193,337),range(1,17),range(-8,9)):
    if n%p==0:continue
    x=Q(n,p**l)
    assert v(J(x),p)<=0
    assert v(gamma(x),p)<0
    count+=1
# Exact Euclidean certificate modulo 101.
p=101
def trim(a):
    while a and a[-1]%p==0:a.pop()
    return a
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%p
    return trim(c)
def rem(a,b):
    a=trim([x%p for x in a]);b=trim([x%p for x in b])
    while len(a)>=len(b):
        k=len(a)-len(b);q=a[-1]*pow(b[-1],-1,p)%p
        for i,x in enumerate(b):a[k+i]=(a[k+i]-q*x)%p
        trim(a)
    return a
Y=[2401,0,2268945*2**20];P=mul(mul(Y,[2400,0,Y[2]]),[32*2401+343,0,32*Y[2]])
A,B=P,[1,0,9*420**2%p,0,420**4%p];degrees=[len(A)-1,len(B)-1]
while B:A,B=B,rem(A,B);degrees.append(len(B)-1)
assert degrees==[6,4,2,0,-1]
def R(x,k):
    q=1+2*x*x
    c=q+x*(x-1)*(x-2)*(x-3)
    return 16*k*q*c
k=1055
for x in range(-200,201):
    assert R(x,k)>0 and v(R(x,k),2)==4 and modunit(R(x,k),2,8)==7
profiles=0
for p,l,n,m in product((2,5,211),range(1,21),range(1,8),range(-12,13)):
    if n%p==0:continue
    x=Q(n,p**l);r=R(x,k)
    mu=v(r,p)
    assert mu==(5 if p==2 else 1)-6*l and mu<0 and mu%2==1
    K=Q(p)**(2*m)/r
    assert v(1-K,p)<=0
    b=r*(1-K)**2
    assert v(b,p)<0 and v(b,p)%2==1
    profiles+=1
print("input pole profiles",count,"semilocal profiles",profiles,"Euclidean degrees",degrees)
