"""Exact rational bookkeeping for the explicit compact quartics.

This checks the numerical implications of the height lemmas only.
"""
from fractions import Fraction as Q


def main():
    z = Q(1, 10**7)
    assert 5*z <= Q(1, 10**5)
    # A clean-tie sum at most 2U + z*(S+U) gives the bound on L.
    # The trace error outside clean ties is at most 4*10^-5 h(t).
    # Here S <= 2 h(t) + C and h(t) <= H + 4U + C.
    trace = Q(4, 10**5) + 2*z
    assert trace < Q(1, 100)
    assert 4*trace + z < Q(1, 100)
    contact = 4*(1-Q(1, 400))-2-1
    assert contact == Q(99, 100)
    # Each affine expression below represents a coefficient triple in H, U, C.
    H, U, C = (1,0,0), (0,1,0), (0,0,1)
    def lin(*terms):
        return tuple(sum(a*b[i] for a,b in terms) for i in range(3))
    L = lin((Q(8,5),U),(Q(1,100),H),(Q(1,100),U),(1,C))
    h, u, c = lin((1,H),(-4,U),(1,L),(1,C))
    # h*H + u*U + c*C >= 0
    assert u < 0 and h/(-u) <= Q(43,100) and c/(-u) <= 1
    fH, fU, fC = lin((contact,H),(-Q(3,2),U),(-Q(1,4),L),(-2,C))
    # fH*H + fU*U + fC*C <= log(1+|m|)/2
    assert fU < 0 and fH + fU*Q(43,100) >= Q(4,25)
    assert -(fC + fU) <= 5
    # m² <= 4S + 10 <= 8H + 32U + 12C + 10, C >= 100
    assert 8 + 32*Q(43,100) <= 46 and 32+12+Q(10,100) <= 46
    # 47 < exp(4) by a finite lower Taylor sum
    import math
    assert sum(Q(4**i, math.factorial(i)) for i in range(7)) > 47
    # H>=100C, C>=100 implies sqrt(H)<=H/100.
    assert 5+Q(1,2)*(1+Q(4,100)) <= 6
    assert Q(6,100)+Q(1,200) < Q(4,25)
    assert Q(202,2)>100
    print("Both compact bounds imply H < 100 C on false comparisons.")


if __name__ == "__main__":
    main()
