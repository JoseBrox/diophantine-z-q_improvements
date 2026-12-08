#!/usr/bin/env python3
"""Exact finite checks for the etale-polar completion; not an arithmetic proof."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import json
from pathlib import Path
eps=F(1,10000); gamma=F(51,100)
margin=F(347,200)-F(13,4)*gamma-F(3,4)*eps*(1+4*gamma)
assert margin == F(9659,125000)
count=0
for n in range(1,9):
    profiles=[(d,e,b,4*d-2*e-2*b) for d in range(2*n+5)
              for e in range(min(d,n)+1) for b in range(e+1)]
    for (d,e,b,l),(D,E,B,L) in product(profiles,repeat=2):
        if (b and D<2*n) or (B and d<2*n):
            continue
        assert l+L>=2*(d+D)
        count+=1
assert count==249248
p=41
b=F(16*7*prod(q*q for q in (3,5,7,11,13,17,19,23,29,31,37)),p**18)
assert 0<b<F(1,4) and b.denominator==p**18
assert b.numerator%32==16 and (b.numerator//16)%8==7
assert all(b.numerator%q==0 for q in (3,5,7,11,13,17,19,23,29,31,37))
assert pow(-b.numerator,20,p)==p-1
src=json.loads(Path(__file__).with_name("system-47.json").read_text())
assert len(src["residuals"])==37 and src["variables"]==47
for B in (1,9,65,257):
    poly=defaultdict(int)
    for row in src["residuals"]:
        ts=[(tuple(t["monomial"]),int(t["coefficient"])*B**t["parameterPower"]) for t in row["terms"]]
        assert all(len(m)<=2 for m,c in ts)
        for (m,c),(n,d) in product(ts,repeat=2):
            poly[tuple(sorted(m+n))]+=c*d
    poly={m:c for m,c in poly.items() if c}
    assert max(map(len,poly))==4 and len(poly)==1044
    assert {i for m in poly for i in m}==set(range(1,48))
    assert poly[(1,1,1,1)]==1 and gcd(*poly.values())==1
    assert max(abs(c).bit_length() for c in poly.values())==33
    print("B",B,"degree 4, 1044 terms, all 47 variables, primitive")
print("PASS",count,"bidegree profiles; margin",margin,"; local bridge obstruction")
