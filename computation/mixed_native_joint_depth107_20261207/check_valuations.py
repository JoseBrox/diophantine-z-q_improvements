#!/usr/bin/env python3
"""Check all local depth boundaries on a finite grid; the proof is in README."""
n=0
for b in range(1,202,2):
    for d in (b,5*b):
        for v in range(-100,101):
            q=-2*d
            a=512*v
            assert q%4==2 and a%4==0 and q!=a
            r=-d+min(q,a)
            assert r%2==1 and r<=-3*d
            depth=(-r+1)//2
            assert 2*depth>-r and depth-b>=b/2
            n+=1
        for t in range(1,101):
            r=-d+min(-2*d,-3072*t)
            depth=(-r+1)//2
            assert depth-b>=768*t
            n+=1
print(f"PASS: {n} exact odd-contact valuation profiles")
