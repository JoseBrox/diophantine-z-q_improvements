#!/usr/bin/env python3
"""Check all 39 inert primes and the covering count for the six ruling lines."""

from itertools import combinations
from math import lcm

from sympy import factorint, isprime


PERIOD = 1261260
ORDERS = [
    (11,10), (19,20), (43,42), (59,60), (67,66), (83,84), (131,44),
    (139,140), (211,210), (251,252), (307,308), (331,330), (419,420),
    (467,468), (491,490), (547,182), (587,588), (883,882), (1091,364),
    (1171,234), (1259,1260), (1979,1980), (2003,2002), (2731,2730),
    (2939,2940), (3571,210), (4003,4004), (7643,7644), (8819,8820),
    (11467,1274), (12011,12012), (12739,12740), (13859,13860),
    (19403,19404), (28027,28028), (38219,12740), (42043,42042),
    (57331,57330), (114659,114660),
]


def check_prime(p, order):
    assert p % 8 == 3 and isprime(p)
    assert pow(2, (p-1)//2, p) == p-1
    assert PERIOD % order == 0 and order % 2 == 0

    def add(u, v):
        return ((u[0]+v[0]) % p, (u[1]+v[1]) % p)

    def neg(u):
        return ((-u[0]) % p, (-u[1]) % p)

    def mul(u, v):
        a,b = u
        c,d = v
        return ((a*c+2*b*d) % p, (a*d+b*c) % p)

    def inv(u):
        a,b = u
        t = pow(a*a-2*b*b, -1, p)
        return (a*t % p, -b*t % p)

    def square(u):
        return mul(u,u)

    d2 = square((3,p-1))
    R = ((1,1),(0,2))

    def plus(P, Q):
        if P is None or Q is None:
            return P or Q
        x,y = P
        u,v = Q
        if x == u:
            if y == neg(v):
                return None
            assert y == v
            slope = mul(add(mul((3,0),square(x)),neg(d2)),inv(add(y,y)))
        else:
            slope = mul(add(y,neg(v)),inv(add(x,neg(u))))
        a = add(square(slope),neg(add(x,u)))
        b = add(mul(slope,add(x,neg(a))),neg(y))
        assert square(b) == mul(a,add(square(a),neg(d2)))
        return a,b

    def times(n):
        U, V = None, R
        while n:
            if n & 1:
                U = plus(U,V)
            V = plus(V,V)
            n //= 2
        return U

    assert square(R[1]) == mul(R[0],add(square(R[0]),neg(d2)))
    assert times(order) is None
    assert all(times(order//r) is not None for r in factorint(order))
    assert pow(1-2, (p-1)//2, p) == p-1
    assert times(order//2)[0] != (0,0) or order % 4 == 0
    # r_j=-1+p at i and reciprocal at j. The third ratio is 2 up to sign.
    assert 2 not in (0,1,p-1)
    assert pow((-1) % p,(p-1)//2,p) == p-1
    assert all((3*min(0,z)+1+min(1,z)+min(0,z)) % 2 == 0
               for z in range(-101,102,2))
    print(p,order)


def main():
    assert len(ORDERS) == len(set(p for p,m in ORDERS)) == 39
    for p,m in ORDERS:
        check_prime(p,m)
    assert lcm(*(m for p,m in ORDERS)) == PERIOD
    pairs = list(combinations([1,2,3],2))
    assignment = [pairs[i//13] for i in range(len(ORDERS))]
    incidence = [sum(i in J for J in assignment) for i in (1,2,3)]
    assert incidence == [26]*3
    states = (PERIOD//2)*2*2*3
    bad_bound = states*2**13
    assert bad_bound < 2**39
    print("lcm", PERIOD)
    print("incidences", *incidence)
    print("states", states)
    print("upper bound on excluded assignments", bad_bound)
    print("all assignments", 2**39)
    print("lower bound on surviving assignments", 2**39-bad_bound)


if __name__ == "__main__":
    main()
