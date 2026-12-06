#!/usr/bin/env python3
"""Exact arithmetic checks for the three-label scalar and Pell source."""
from fractions import Fraction as Q

def vp(a, p):
    assert a
    x = Q(a)
    def order(n):
        count = 0
        while n % p == 0:
            n //= p
            count += 1
        return count
    return order(x.numerator) - order(x.denominator)

def inputs(x, exponent):
    y = 2401 + 105 * 2**20 * x*x
    r = y * (y-1) * (32*y+343)
    e = Q(45441143, 13824)
    k = 7 * 193**(2*exponent+1)
    R = k*r / (r-e)
    g = 1+2*x*(x-1)
    gamma = 1+3*r*g/32
    assert (gamma-1)*(R-k) == 3*e*R*g/32
    assert R > k > 100 and g > 0
    assert (gamma.denominator == 1) == (x.denominator == 1)
    if x.denominator == 1:
        assert gamma % 4 == 0 and vp(R,2) == 14
        unit = R / 2**14
        assert unit.numerator * pow(unit.denominator,-1,8) % 8 == 1
        assert vp(R,3) >= 3 and vp(R,7) > 0
    assert vp(R,193) == 2*exponent+1

def pell(n,j):
    y, z = 1, 0
    a = n*n-1
    for _ in range(j):
        y,z = n*y+a*z, y+n*z
    return y,z

def run():
    for x in range(193):
        y=(2401+105*2**20*x*x)%193
        r=y*(y-1)*(32*y+343)%193
        assert r and (13824*r-45441143)%193
    for d in range(1,108):
        for b in (-143,-19,-1,0,1,18,77):
            inputs(Q(b,d),3)
    for p in (2,3,5,7,11,193):
        for depth in range(1,20):
            inputs(Q(1,p**depth),0)
    for n in range(2,90):
        for j in (1,2,3,5,7,11,25,35,49,77):
            y,z=pell(n,j)
            t=n*z+y-1
            assert y*y-(n*n-1)*z*z == 1
            assert (t+1)**2-2*n*z*(t+1)+z*z == 1
            assert (t-n*z)*(y+1) == (n*n-1)*z*z
            assert z >= 2**(j-1)
            for p in (5,7,11,13,17,19):
                if (n*n-1)%p == 0:
                    assert vp(z,p) == vp(j,p)
    x = Q(1,11)
    y = 2401+105*2**20*x*x
    gamma = 1+3*y*(y-1)*(32*y+343)*(1+2*x*(x-1))/32
    assert gamma == Q(407613227814743971030418956,214358881)
    for n in (Q(3,2),Q(19,7),Q(51,11)):
        p = n.denominator
        for t in range(-7,9):
            for z in range(-3,9):
                shifted = (t+n*n)**2 - (n*n-1)*z*z-1
                assert vp(shifted,p) == 4*vp(n,p)
    # With a failed leaf, propagation is independent of the other leaves.
    for mu in range(1,20,2):
        for f in range(-3,9):
            for u in range(-3,9):
                for v in range(-3,9):
                    inner=min(2*f,2*u-mu)
                    outer=min(2*inner,2*v-mu)
                    if min(f,u,v) <= 0:
                        assert -min(0,2*outer-mu) >= mu
    print("PASS: input pin, anchor, dyadic unit, Pell and valuation-tree checks")

if __name__ == "__main__":
    run()
