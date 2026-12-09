"""Finite arithmetic/compilation checks, not a run of the geometric algorithm."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

eps = Q(1, 10000)
gamma = (1 + 6*eps)/(8-48*eps)
assert gamma < Q(13,100)
assert Q(1,2)+Q(7,8)*eps*(1+8*Q(13,100)) < Q(51,100)
assert Q(16,25)-Q(9,2)*Q(13,100) == Q(11,200)
assert Q(24,25)-Q(5,2)*Q(13,100) > Q(11,200)
assert Q(16,25)/Q(9,2) == Q(32,225)
assert Q(2,3)/Q(9,2) == Q(4,27)
assert Q(1,4)>Q(4,27)

# (R) is the elimination of X from the two leading equations.
# Check signed leading coefficients, not only positive residues.
count = 0
for l in range(2, 13):
    for a in range(1, 8):
        for x in [Q(-5,3),Q(-1,2),Q(1,3),Q(2),Q(7,5)]:
            r = -l*a*x**(2*l-2)
            g = 8*(1-l)*a*x**(2*l)
            rhs = Q(8**(l-1)*(1-l)**(l-1)*(-1)**l,l**l*a)
            assert g**(l-1)/r**l == rhs
            assert -16*x*(l*a*x**(2*l-2)+r) == 0
            assert g-8*(a*x**(2*l)+r*x*x) == 0
            count += 1
assert [(l,j) for l in range(2,300) for j in range(1,20)
        if j*(l-1)==2*l] == [(2,4),(3,3)]
assert Q(-2,3) == Q(8*(1-2)*(-1)**2, 2**2*3)
assert Q(-256,81) == Q(8**2*(1-3)**2*(-1)**3, 3**3*3)

# The fixed-parameter compilation is identical to the existing circuit.
builder = runpy.run_path(str(Path(__file__).resolve().parents[1] /
    "square_ratio_contacts_20261209/check.py"))
obj=builder["build"](builder["source"](),builder["coefficients"]([1,4,7,8]),
                    builder["coefficients"]([2,3,5,9]),True)
assert obj["variables"]==46 and len(obj["residuals"])==36
exp=builder["expansion"](obj["residuals"],False)
assert exp==builder["expansion"](obj["residuals"],True)
assert max(len(m) for _,m in exp)==4
assert exp[0,(1,1,1,1)]==1
assert {i for _,m in exp for i in m} == set(range(1,47))
print("PASS: effective-transfer margins, "+str(count)+" resonance identities, 46-variable fixture; geometric algorithm not executed")
