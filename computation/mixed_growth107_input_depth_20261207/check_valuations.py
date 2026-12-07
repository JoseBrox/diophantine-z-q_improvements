#!/usr/bin/env python3
"""Exhaustive integer-valuation checks in a finite box; general proof is symbolic."""
count=0
for b in range(1,4098,2):
    for t in range(1,31):
        assert 4*b!=1536*t
        assert max(b,1536*t-3*b)>=384*t
        assert -4*b!=-3*b-768*t and 2*b-768*t!=0 and b-768*t!=0
        assert max(b,768*t-b)>=384*t
        count+=1
count2=0
for b in range(1,2050,2):
    for v in range(-64,65):
        assert -4*b!=-3*b+128*v
        assert 2*b+128*v!=0
        assert b+128*v!=0
        count2+=1
print({"input_profiles":count,"all_depth_profiles":count2})
