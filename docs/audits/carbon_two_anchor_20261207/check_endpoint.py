#!/usr/bin/env python3
"""Conservative two-anchor endpoint with the corrected exclusion set."""
from fractions import Fraction
from math import prod
Gamma=(2,3,5,7,11,13,17,19,23,37,41,89,173,193,337,2399)
L=prod(Gamma)
E=prod(Fraction(p+1,p) for p in Gamma)
Q=193*337
P=Q**18
A0=2314*P
B0=(Q**7+1)*A0//2
K=19*23*89*173
assert (Fraction(2718,1000)**56)>L
assert K < Fraction(2718,1000)**16
assert P>2**287
assert (Fraction(271829,100000)**11)<Q
assert set((2,13,89,193,337))<=set(Gamma)
A=8+56*Fraction(74712001,10**6)*2**68*3**16*5**16*7**4*L**2*E
assert A<2**316
assert 288*A<Fraction(2718,1000)**226
assert B0**256>(288*A)**128*Fraction(10*B0**3,A0)**65
assert 4*(2**237)*K*17+200 < 2**270
assert 3*(2**237)*K*17+25 < 2**270
assert B0**2>2**280
assert 77*(P-1)>300+Fraction(65,63)*(1+2**270)
assert 2**17*(1+13865+4270)==2377121792
assert 2**19*(1+27702+4948)==17118527488
print("PASS: corrected exclusion, exact endpoint, both degree ceilings")
