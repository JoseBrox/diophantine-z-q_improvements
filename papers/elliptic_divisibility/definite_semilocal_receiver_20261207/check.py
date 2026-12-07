#!/usr/bin/env python3
"""Finite valuation identities for the normalized semilocal contact test."""
n=0
for v in range(-101,102,2):
    if v==0: continue
    for t in range(0,51):
        for d in (1,3,7,19):
            odd=abs(v)-2*d*t
            assert odd%2==1
            for z in range(-12,13):
                even=2*z
                assert odd!=even
                assert (min(odd,even)>=0)==(odd>=0 and even>=0)
                n+=1
for d in range(1,100,2):
    for L in range(1,15):
        for k in range(L):
            depths=[0]*L
            depths[k]=d
            if k+1<L: depths[k+1]=-4*d
            assert sum(depths) in (d,-3*d)
            assert abs(sum(depths))>=d and sum(depths)%2==1
print({"odd_even_profiles":n,"normalized_contact_profiles":50*sum(range(1,15))})
