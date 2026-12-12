#!/usr/bin/env python3
"""Finite exact checks for the precision-one height ledger."""

from fractions import Fraction as Q
from itertools import product
import json
from math import gcd, prod


def denominator_ledger():
    profiles=0
    for j,t,simultaneous in product(range(1,81),range(-100,101),(False,True)):
        product_order=t-2*j
        depth=max(0,-product_order)
        loss=2*j-depth
        assert loss<=min(2*j,max(0,t))
        excess=max(0,t-1)
        recoverable=int(t==1 and not simultaneous)
        simultaneous_unit=int(t==1 and simultaneous)
        assert loss<=recoverable+2*excess+simultaneous_unit
        assert not (recoverable and (excess or simultaneous_unit))
        if recoverable:
            # Adding an integral source offset preserves the valuation.
            assert product_order<0 and product_order%2 and loss==1
        if product_order>=0:
            assert t>=2 and excess
        profiles+=1
    return profiles


def source_order_ledger():
    profiles=0
    # Signed square / trace source and integrality at the counted primes.
    for input_order,slot_1,slot_2 in product(range(-25,26),range(0,21),range(0,21)):
        poles=bool(slot_1)+bool(slot_2)
        if poles==1:
            trace_order=-2*(slot_1+slot_2)
            if 2*input_order+trace_order>=0:
                assert input_order>=max(slot_1,slot_2)>=1
        if input_order>=0 and poles<2:
            # A positive simple trace order then entails no polar contribution.
            if poles==1:
                assert trace_order<0
        profiles+=1
    # Pole order on a curve is geometric order times local multiplicity.
    for geometric_order,multiplicity in product(range(1,51),repeat=2):
        local_order=geometric_order*multiplicity
        if local_order%2:
            assert geometric_order%2 and multiplicity%2
        profiles+=1
    return profiles


def boundary_ledger():
    profiles=0
    for guard,contact,trace,gamma,shared,factors in product(range(6),repeat=6):
        Ad=guard+contact
        if shared>min(Ad,factors):
            continue
        if factors and not (trace or shared):
            continue
        if guard and factors:
            # The same loss prime either releases a G charge or is shared.
            isolated=int(bool(guard) and Ad+trace+gamma==1)
            unused=guard-isolated
            assert unused>=0 and unused+shared>=1
            if isolated:
                assert guard==Ad==1 and trace==0 and shared==1
            else:
                assert unused>=1
            # The first product uses full boundary order, so its trace hit is not isolated.
            assert trace==0 or guard+contact+trace>=2
        profiles+=1
    return profiles


def congruence_ledger():
    profiles=0
    primes=(2,3,5,7,11,13,17,19,23,29)
    for a,b,m in product(range(-37,38),range(1,30),range(-19,20)):
        if gcd(a,b)!=1 or a==m*b:
            continue
        counted=[p for p in primes if b%p and a%p==m*b%p]
        radical=prod(counted)
        numerator=abs(a-m*b)
        assert numerator%radical==0
        assert radical<=numerator<=max(abs(a),b)*(1+abs(m))
        profiles+=1
    return profiles


def final_margin():
    # The exact coefficients obtained from half the denominator bound plus
    # the one-residue comparison are (2, 3/2), including overlapping charges.
    coefficient_E=Q(2)
    coefficient_R=Q(3,2)
    coefficient_C=1+1+Q(1,2)+2
    coefficient_H=Q(53,100)-Q(1,2)-2*Q(1,1000)
    assert coefficient_C==Q(9,2) and coefficient_H==Q(28,1000)
    assert min(coefficient_E,coefficient_R)>0 and max(coefficient_E,coefficient_R)==2
    assert Q(5,9)-Q(53,100)>Q(25,1000)
    # C >= 1000 and H >= 10^4 C imply 5C + sqrt(H) <= .0105H.
    assert Q(5,10000)+Q(1,100)<coefficient_H
    profiles=0
    for C,H in product((1000,1001,5000,10**6),(10**7,10**8,2*10**10,10**12)):
        if H<10000*C:
            continue
        assert 88*(1+C)<=C*C  # log(22(1+C)) <= sqrt(22(1+C)) <= C/2.
        assert coefficient_H*H-5*C>0
        assert (coefficient_H*H-5*C)**2>H
        profiles+=1
    return dict(E_coefficient=str(coefficient_E),simultaneous_coefficient=str(coefficient_R),
                C_coefficient=str(coefficient_C),H_margin=str(coefficient_H),threshold_profiles=profiles)


def main():
    print(json.dumps(dict(denominator_profiles=denominator_ledger(),source_order_profiles=source_order_ledger(),
                          boundary_profiles=boundary_ledger(),congruence_profiles=congruence_ledger(),
                          margin=final_margin()),indent=2))


if __name__=='__main__':
    main()
