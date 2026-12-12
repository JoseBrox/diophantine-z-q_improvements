"""Exact finite tests for the fourth-power norm denominator."""
from fractions import Fraction as F
from itertools import product
from math import prod


def compare():
    inert = ordinary = 0
    for f, b in product(range(-100, 1), range(-400, 401)):
        assert 1+4*f != 2*b
        t = 1+min(0, b)-min(1+4*f, 2*b)
        assert 2*t >= -4*f > -1-8*f+4*f
        inert += 1
    for x, y in product(range(-150, 1), repeat=2):
        if x+y == 0:
            continue
        assert min(0, x, y)-min(0, x+y) >= 0
        ordinary += 1
    for x in range(3, 150):
        assert min(0, x, -3)-min(0, x-3) == -3
    print(f"{inert} inert and {ordinary} ordinary profiles")


def check_substitution():
    q = 29
    P0 = F(5, q)
    runs = 0
    for a, anchor, z in product((F(1, 7), F(-2, 5)), (3, -9), (F(4), F(-7, 11))):
        factors = [z-(i*a+i*i)*anchor-i*q for i in range(1, 9)]
        Q = prod(factors)
        d3, d5 = prod(factors[:3]), prod(factors[3:])
        assert Q and Q == d3*d5
        c = P0/Q
        for B, D in product(((F(0), F(0)), (F(2), F(-1)), (F(4, 3), F(5, 2))),
                            ((F(1), F(-2, 3)), (F(7), F(-8)))):
            A = [a*b for a, b in zip(B, D)]
            J = prod(A)+q*anchor**4*prod(D)
            K = q*(prod(D)-A[0]*D[1]-A[1]*D[0])
            t = q*(1-sum(B))/(q*anchor**4+prod(B))
            assert J and K == J*t
            for v, w in product((F(0), F(2), F(-3, 5)), repeat=2):
                substituted = (t**2-7*c*anchor**4)*prod(
                    1-49*c*c*(d3*x)**4 for x in (v, w))
                cleared = Q*(Q*K**2-7*P0*anchor**4*J**2)*prod(
                    d5**2-49*P0**2*d3**2*x**4 for x in (v, w))
                scale = Q*J*d5**2
                assert scale and cleared == scale**2*substituted
                runs += 1
    print(f"{runs} exact terminal identities")


def check_weights():
    cases = 0
    results = set()
    for V in (0, 1, 3, 8):
        choices = product((0, 2*V), (0, V), (-10**7, -47, -1, 0, V))
        for slots in product(choices, repeat=2):
            s = sum(map(sum, slots))
            a0 = [26*V+4*sum(slot) for slot in slots]
            d0 = [24*V+4*sum(slot) for slot in slots]
            j = max(sum(a0), 4*V+sum(d0))
            k = max(sum(d0), a0[0]+d0[1], a0[1]+d0[0])
            assert (j, k) == (52*V+4*s, 50*V+4*s)
            bb = max(10*V, 6*V+4*V)
            ztwice = 8*V+max(8*V+2*k, 4*V+2*j)+2*bb
            assert ztwice == 2*(68*V+4*s) <= 2*(84*V+2*s) <= 200*V
            if V == 1:
                results.add((j, k, ztwice//2, ztwice//2-2*s))
            cases += 1
    assert max(results) == (84, 82, 100, 84)
    assert 1+128*100 == 12801
    print(f"{cases} signed-depth bounds, weight 100, degree {1+128*100}")


if __name__ == "__main__":
    compare()
    check_substitution()
    check_weights()
