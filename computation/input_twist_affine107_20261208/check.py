#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
A=2401; B=2268945*2**20; L=420
def F6(x):
    y=A+B*x*x
    return 2731722*y*(y-1)*(32*y+343)
# independent interpolation of the cubic in z
p=Path(__file__).parent
s=json.loads((p/'system-semilocal-107.json').read_text())
coords=s['coordinates']
rows={r['name']:r['terms'] for r in s['residuals']}
def ev(row,v):
    ans=Q(0)
    for t in rows[row]:
        c=Q(int(t['coefficient']))
        assert t['parameterPower']==0
        for i in t['monomial']:c*=v[coords[i-1]]
        ans+=c
    return ans
def R(x,k=1055):return 16*k*(1+6*x*x+2*x**6)
def val(x,p):
    x=Q(x)
    if x==0:return float('inf')
    a,b=abs(x.numerator),x.denominator;k=0
    while a%p==0:a//=p;k+=1
    while b%p==0:b//=p;k-=1
    return k
identities=0
for a,b in product(range(-19,20),range(1,20)):
    x=Q(a,b);z=x*x;j=1+9*L*L*z+L**4*z*z;f=F6(x);r=R(x)
    v={'x37':z,'Y2':(A+B*z)**2,'inputF6':f,'F':f*j}
    assert ev('inputFproduct',v)==0
    # R* K = Z_ab^2 with K=1/R and Z_ab=1 tests the entire cleared affine R.
    v.update({'semi_K':1/r,'Z_ab':1,'semi_P':1/r,'semi_p':1,'semi_Z':4/r,'semi_q':2,'semi_T':0,'semi_U':1,'semi_V':-r})
    assert all(ev(row,v)==0 for row in ('semi.K','semi.P','semi.Z','semi.UV'))
    identities+=1
for n in range(-200,201):
    assert R(n)>0 and val(R(n),2)==4 and (R(n)//16)%8==7
profiles=0
for p,l,n,m in product((2,5,211),range(1,21),range(1,8),range(-12,13)):
    if n%p==0:continue
    x=Q(n,p**l);r=R(x);mu=val(r,p)
    assert mu==(5 if p==2 else 1)-6*l and mu<0 and mu%2==1
    k=Q(p)**(2*m)/r
    assert val(1-k,p)<=0
    assert val(r*(1-k)**2,p)<0 and val(r*(1-k)**2,p)%2==1
    profiles+=1
assert (identities,profiles)==(741,8500)
print('PASS:',identities,'affine profiles;',profiles,'semilocal profiles; 401 dyadic profiles')
