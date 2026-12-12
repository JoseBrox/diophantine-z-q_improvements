#!/usr/bin/env python3
"""Check the rank-one involution obstruction at the extra inert prime."""

from itertools import permutations
import json

from sympy import expand, legendre_symbol, symbols

a,b,c,z=symbols('a b c z')
u=a*a+b*c
v=-(b+c)*a*a
w=b+c
assert expand(u*a+v+a*(w*a-u))==0
assert expand(u*b+v-c*(w*b-u))==0
assert expand(u*u+w*v-(a*a-b*b)*(a*a-c*c))==0

q=2467
assert q%8==3 and q%5==2
tests=[]
for a,b,c in permutations((1,2,4)):
    disc=(a*a-b*b)*(a*a-c*c)
    u,v,w=a*a+b*c,-(b+c)*a*a,b+c
    assert {b,c}=={(u*z+v)*pow(w*z-u,-1,q)%q for z in (b,c)}
    assert ((u*a+v)*pow(w*a-u,-1,q))%q==(-a)%q
    roots=[z for z in range(q) if (w*z*z-2*u*z-v)%q==0]
    assert not roots and legendre_symbol(disc,q)==-1
    tests.append((a,b,c,disc))
print(json.dumps(dict(prime=q,tests=tests),indent=2))
