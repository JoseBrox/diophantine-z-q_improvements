#!/usr/bin/env python3
"""Replay the source and unequal-contact degree/height ledger."""
from pathlib import Path
from fractions import Fraction as F
import json,runpy
HERE=Path(__file__).resolve().parent
runpy.run_path(str(HERE/'verify.py'))
a=json.loads((HERE/'degree.json').read_text())
m=[1,1,1,1,2,2]
P,Q=96,112
nd,dd=a['raw_numerator_weights'],a['raw_denominator_weights']
L=6*Q+sum(k*d for k,d in zip(m,dd))
N=sum(max(Q+k*d,P+k*n) for k,d,n in zip(m,dd,nd))
J=2*max(L,N)
K=max(Q+J,P+L+N)
first=max(2*K,P+Q+2*J)
other=max(2*Q+4,2*P)
rad=first+2*other
q=(rad+1)//2
env=2*((rad+3)//4)
w=max(q,env)+a['point_envelopes_degree']
g=a['guard_degree_before_contact']+P+Q
assert (L,N,J,K,first,other,rad,q,env,w,g)==(754,754,1508,1620,3240,228,3696,1848,1848,1878,496)
assert 1+128*(1+g+w)==304001
eps=F(1,100); a1=F(2,5); a2=1-a1
hx=a1*(6-2*eps)-a2*(1+eps)
hy=a2*(4-2*eps)-a1*(1+eps)
dx=2*a1+a2; dy=a1+2*a2
assert (hx,hy,dx,dy)==(F(893,500),F(248,125),F(7,5),F(8,5))
assert min(hx,hy)>max(dx,dy)
margin=min(hx,hy)-dy/4-(1+3*dy/4)*F(1001,1994)
assert margin==F(140371,498500)>0
print('Unequal-contact degree bound 304001 and positive absorption margin verified.')
