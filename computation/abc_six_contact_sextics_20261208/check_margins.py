"""Exact arithmetic checks for the two six-contact soundness margins."""
from fractions import Fraction as Q
delta = Q(1,666)
kappa = Q(1001,1000)
gamma43 = kappa/(12-6*kappa)
d43 = Q(1,3)+Q(2,3)*gamma43
eps = Q(1,1000)
gamma42 = 1/(3-2*eps)
lam = (1+gamma42)/(2-eps)
d42 = Q(1,3)+2*eps*lam
for n,gamma,d,expected,margin in [
    (43,gamma43,d43,Q(4876117,5996997),Q(9489463,23987988)),
    (42,gamma42,d42,Q(2933539,2999499),Q(432289,2999499)),
]:
    lower = (Q(3,2)-12*delta-(Q(3,2)+delta)*d)/(1+delta)
    assert lower == expected
    assert lower-Q(5,2)*gamma == margin > 0
    print(n, "gamma",gamma,"denominator",d,"lower",lower,"margin",margin)
