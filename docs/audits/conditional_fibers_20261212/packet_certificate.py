#!/usr/bin/env python3
"""Verify the two split-prime ray certificates and the two adjusted CRTs."""

from itertools import product
import json
from math import gcd,isqrt,lcm

from sympy import factorint, sqrt_mod


def depth(n,p):
    if n==0:
        return float('inf')
    result=0
    while n%p==0:
        n//=p
        result+=1
    return result


def add(first,second,D,p):
    if first is None:
        return second
    if second is None:
        return first
    x,y=first
    z,w=second
    if x==z and (y+w)%p==0:
        return None
    if x==z:
        slope=(3*x*x-D)*pow(2*y,-1,p)
    else:
        slope=(w-y)*pow(z-x,-1,p)
    abscissa=(slope*slope-x-z)%p
    return abscissa,(slope*(x-abscissa)-y)%p


def multiple(n,point,D,p):
    result=None
    while n:
        if n&1:
            result=add(result,point,D,p)
        point=add(point,point,D,p)
        n//=2
    return result


def exact_order(bound,point,D,p):
    assert multiple(bound,point,D,p) is None
    order=bound
    for divisor in factorint(bound):
        while order%divisor==0 and multiple(order//divisor,point,D,p) is None:
            order//=divisor
    return order


def certify_prime(a,b,p,roots):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert a*a+b*b==p and (a%16,b%16,a%7,b%7)==(9,0,1,3)
    sizes=((a+1)**2+b*b,(a-1)**2+b*b)
    assert tuple(depth(n,2) for n in sizes)==(2,6) and gcd(*sizes)==4
    half_width=isqrt(4*p)
    lo,hi=p+1-half_width,p+1+half_width
    slots=[]
    for rho in roots:
        assert rho*rho%p==2
        D=(3-rho)**2%p
        R=((1+rho)%p,2*rho%p)
        assert (R[1]**2-R[0]**3+D*R[0])%p==0
        candidates=[(n,n>>depth(n,2)) for n in sizes]
        (size,odd), = [(n,m) for n,m in candidates if multiple(m,R,D,p) is None]
        order=exact_order(odd,R,D,p)
        modulus=order
        witnesses=[]
        # Certify the full point count directly with a group-order divisor
        # that has a unique multiple in the Hasse interval.
        for x in range(1,100):
            if hi//modulus==(lo-1)//modulus+1:
                break
            y=sqrt_mod((x*x-D)*x,p)
            if y is None:
                continue
            extra=exact_order(size,(x,int(y)),D,p)
            if modulus%extra:
                witnesses.append([x,int(y),extra])
                modulus=lcm(modulus,extra)
        assert hi//modulus==(lo-1)//modulus+1 and (hi//modulus)*modulus==size
        slots.append(dict(rho=rho,group_order=size,step_order=order,odd_annihilator=odd,
                          hasse_divisor=modulus,additional_points=witnesses))
    return dict(p=p,gaussian_prime=[a,b],slots=slots)


def crt(mode,primes):
    profiles=0
    for p,rho in primes:
        if mode==40:
            assert rho*rho%p==2
        thetas=(1+rho,1-rho)
        coefficients=(2,2) if mode==26 else thetas
        companion=-1 if mode==26 else 1
        for first,second,eps0,eps1 in product(range(1,p),range(1,p),range(1,5),range(1,5)):
            d=max(eps0,eps1)
            a,b=first*p**(d-eps0),second*p**(d-eps1)
            eps=[eps0,eps1]
            for i,j in ((0,1),(1,0)):
                scaled=[a,b]
                numerator=coefficients[i]*scaled[i]
                other=companion*scaled[j]
                if (numerator+other)%p:
                    break
            else:
                raise AssertionError('neither orientation works')
            modulus=p**(2*d+1)
            k0=numerator*pow(numerator+other,-1,modulus)%modulus
            for k in (k0,k0-modulus,k0+17*modulus):
                assert depth(k,p)==d-eps[i] and depth(k-1,p)==d-eps[j]
                assert depth((numerator+other)*k-numerator,p)>=d+depth(k,p)+depth(k-1,p)
                profiles+=1
    return profiles


def main():
    fields=[certify_prime(-9911,-3616,111303377,(54819087,56484290)),
            certify_prime(-55,416,176081,(9633,166448))]
    checks={'sextic26':crt(26,((13,0),(17,0),(29,0))),
            'quartic40':crt(40,((17,6),(23,5),(31,8)))}
    print(json.dumps(dict(ray_certificates=fields,exact_crt_substitutions=checks),indent=2))


if __name__=='__main__':
    main()
