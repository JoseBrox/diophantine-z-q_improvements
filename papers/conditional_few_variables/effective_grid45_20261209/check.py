#!/usr/bin/env python3
"""Exact scalar-margin ledger; not a replay of the geometric algorithm."""
from fractions import Fraction as Q
from itertools import product

# D,E in the single-anchor proof; combine with weights 9/10,1/10.
D = (-Q(1,100), Q(299,100))
E = (Q(99,100), -Q(101,100))
a,b = (Q(9,10)*d+Q(1,10)*e for d,e in zip(D,E))
assert (a,b) == (Q(9,100),Q(259,100))
assert b-Q(5,2) == a
# e0>=2 direct-log comparison.
assert Q(198,100)-Q(5,4) == Q(73,100)
# e0=1: save a positive coefficient of H.
assert Q(97,100)*Q(239,100)-Q(226,100) == Q(583,10000)
assert Q(96,100)*Q(239,100)-Q(226,100) == Q(344,10000)
assert Q(344,10000)>Q(1,100)
# Bound V in a V <= C' + b sqrt(V), by testing square-root variable
# u = sqrt(V). If u^2 > max(1,2C'/a,(2b/a)^2), contradiction.
n=0
for aa,cc,bb in product((Q(1,100),Q(9,100),Q(23,100)), (Q(0),Q(1),Q(3,2),Q(100)),(Q(0),Q(1,4),Q(1,2),Q(2))):
    vmax=max(Q(1),2*cc/aa,(2*bb/aa)**2)
    for u in (Q(1,10),Q(1),Q(10),Q(100),Q(1000),Q(10000)):
        v=u*u
        if v>vmax:
            assert aa*v>cc+bb*u
        n+=1
print(f'PASS: exact simultaneous margins and {n} rational threshold checks')
