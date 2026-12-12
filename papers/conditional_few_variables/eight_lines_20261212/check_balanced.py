"""Exact finite tests for the balanced eight-line construction."""
from fractions import Fraction as F
from itertools import product
from math import prod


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
        for J, K in product((F(1), F(-2, 3)), (0, 3, F(4, 7))):
            for v, w in product((F(0), F(2), F(-3, 5)), repeat=2):
                substituted = ((K/J)**2-7*c*anchor**8)*prod(
                    1-49*c*c*(d3*x)**4 for x in (v, w))
                cleared = Q*(Q*K**2-7*P0*anchor**8*J**2)*prod(
                    d5**2-49*P0**2*d3**2*x**4 for x in (v, w))
                scale = Q*J*d5**2
                assert scale and cleared == scale**2*substituted
                runs += 1
    print(f"{runs} exact terminal identities")


def check_weights():
    # The best split for each free variable uses three linear factors.
    weights = [max(2*(8-i), 2*i+4) for i in range(9)]
    assert min(weights) == weights[3] == 10
    wt = (8+8+2*84+2*weights[3])//2
    assert wt == 102 and 1+128*wt == 13057
    cases = 0
    for V in (0, 1, 3, 8):
        choices = product((0, 2*V), (0, V), (-10**7, -47, -1, 0, V))
        for slots in product(choices, repeat=2):
            s = sum(map(sum, slots))
            jk = 52*V + 4*s
            bb = max(10*V, 6*V+4*V)
            ztwice = 8*V+max(8*V+2*jk, 8*V+2*jk)+2*bb
            assert ztwice == 2*(70*V+4*s) <= 2*(86*V+2*s) <= 2*wt*V
            cases += 1
    print(f"{cases} signed-depth bounds, weight {wt}, degree {1+128*wt}")


if __name__ == "__main__":
    check_substitution()
    check_weights()
