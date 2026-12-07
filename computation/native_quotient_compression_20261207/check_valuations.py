#!/usr/bin/env python3
"""Independent standard-library valuation grid for the quotient block."""
from fractions import Fraction
from math import floor
from pathlib import Path
import json
count = inputs = 0
for a in range(6,12):
    k = 2**(a-1)
    for b in range(1,200,2):
        for vd in range(-100,101):
            # G has valuation -b; D^k has even valuation.
            assert -b != k*vd
            r = -b+2*min(-b,k*vd)
            assert r % 2 == 1 and r <= -3*b
            ac = floor(Fraction(-r,2))+1
            assert 2*(ac-1) <= -r < 2*ac
            assert 2*(ac-b)>b
            count += 1
            if vd<0 and vd%6==0:
                t = -vd//6
                assert ac-b >= 3*k*t
                inputs += 1
print(json.dumps({"valuation_profiles":count,"input_pole_profiles":inputs}))
assert (count,inputs)==(120600,9600)
