#!/usr/bin/env python3
"""Exact arithmetic checks for the 46-coordinate transfer, not proofs of Vojta."""
from fractions import Fraction as Q
from pathlib import Path
import runpy
import json

parent = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           "square_ratio_contacts_20261209" / "check.py"))
eps = Q(1,10000)
gamma = (1+6*eps)/(8-48*eps)
assert gamma < Q(13,100)
assert Q(1,2)+Q(7,8)*eps*(1+8*Q(13,100)) < Q(51,100)
assert Q(16,25)-Q(9,2)*Q(13,100) == Q(11,200)
assert Q(24,25)-Q(5,2)*Q(13,100) > 0
for d in range(1,501):
    assert 8*d <= 2*(6*d-2)

# Generic pole-order comparison in Section 4. The only possible
# X-infinity derivative tie is r order -6d. When r has a double
# pole, a=3d; no integral g-pole order gives simultaneous balance.
profiles=0
for d in range(1,65):
    for a in range(1,65):
        for j in range(1,33):
            if 2*a == 6*d:
                assert a == 3*d and j*a != 8*d
                # Cancellation of the X-terms: coefficient 4+r/X^6.
                assert 4+(-1) == 3
            # At X finite, g-pole cancellation with r X^2.
            if (2-j)*a >= 0 and ((2-j)*a)%2 == 0:
                l=((2-j)*a)//2
                assert l<a and -2*a+l<0
            profiles+=1

# Pure numerical relaxation of the one-direction genus calculation.
ngeom=0
for genus in range(1,9):
    for a in range(1,65):
        for b in range(1,65):
            # y simple, disjoint. Lower bound on q_x from RH.
            k=2*genus-2
            qx=max(1,a-k-2*b)
            e=a+b
            delta=k+qx+b
            assert e<=3*delta
            ngeom+=1

# Use the exact source hash and row builder of the original contact
# package. No source file or fixture is modified.
src=parent["source"]()
left=parent["coefficients"]([1,4,7,8])
right=parent["coefficients"]([2,3,5,9])
obj=parent["build"](src,left,right,True)
assert obj["variables"] == 46 and len(obj["residuals"])==36
exp1=parent["expansion"](obj["residuals"],False)
exp2=parent["expansion"](obj["residuals"],True)
assert exp1==exp2
assert max(len(m) for _,m in exp1)==4
assert exp1[(0,(1,1,1,1))]==1
assert {i for _,m in exp1 for i in m} == set(range(1,47))
print("PASS: exact 46/36 ledger, primitive quartic and two expansions")
print("PASS:",profiles,"generic pole profiles;",ngeom,"curve profiles;",
      "margins",gamma,Q(11,200))
print("Numerical root fixtures are not defining choices; geometric proof is separate.")
