"""Finite charts and arithmetic regressions in picard.md, Python 3.12 stdlib."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod


def mul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i+j] += u*v
    return c


def octic():
    # Coefficients in increasing order for M_0=0.
    p = [1]
    for i in range(1, 9):
        p = mul(p, [-i*i, 1])
    q = [0, 0, 0, 0, 1]
    for i in range(7, 3, -1):
        q[i-4] = Q(p[i]-mul(q, q)[i], 2)
    assert q == [19584, -27676, 3009, -102, 1]
    assert p[4:] == mul(q, q)[4:]
    assert p[3]-mul(q, q)[3] == -3172608


def charts():
    runs = 0
    for u, w in product(range(-6, 7), repeat=2):
        # At b=1+e keep polynomial coefficients in e.
        s = [1, u]
        s2 = mul(s, s)
        s4 = mul(s2, s2)
        b = [1, 1]
        b2 = mul(b, b)
        minus_X = [0]+[-x for x in mul(
            [x-y for x, y in zip(s4, b2+[0, 0])], [w**4-1, -2, -1])]
        minus_Y = [0]+[-x for x in mul(
            [x-y for x, y in zip(s2, b+[0])], [w*w-1, -1])]
        assert minus_X[:3] == [0, 0, (2-4*u)*(w**4-1)]
        assert minus_Y[:3] == [0, 0, (1-2*u)*(w*w-1)]
        assert (s2[0]+b[0])*(w*w+b[0]) == 2*(w*w+1)
        for beta in (2, 2*b[0]):
            assert Q(s2[0]+b[0], beta) == 1
            assert Q(w*w+b[0], beta) == Q(w*w+1, 2)
        # At b=0 in Y_{2b} change both arguments to b times the variables.
        sm = [0, -1, u*u]
        wm = [0, -1, w*w]
        assert mul([1, -1], mul(sm, wm))[:3] == [0, 0, 1]
        for x in (u, w):
            assert [0, 1, x*x][1] == 1
            assert Q(x*x, 2) == 2*Q(x, 2)**2
        # The smooth point at b=1 is u=0, w=1. Verify the order in t=w-1.
        if (u, w) == (0, 1):
            t = [1, 1]
            assert mul(t,t)[:2] == [1, 2]
            assert mul(mul(t,t),mul(t,t))[:2] == [1, 4]
            assert (1-2*u)*2 == 2 and (2-4*u)*4 == 8
        runs += 1
    return runs


def mod5():
    cases = 0
    for B_over_q, a in product(range(5), repeat=2):
        possible = {(B_over_q + t*t) % 5 for t in range(5)}
        if 0 in possible:
            f, i0 = 0, 4
        else:
            assert possible in ({1, 2, 3}, {2, 3, 4})
            f = next(z for z in possible if (a+pow(z, -1, 5)) % 5 in (0, 2))
            i0 = 5 if (a+pow(f, -1, 5)) % 5 == 0 else 4
        values = {i: ((i*a+i*i)*f+i) % 5 for i in range(1, 9)}
        assert [i for i in values if values[i] == values[i0]] == [i0]
        cases += 1
    for unit in range(1, 5):
        assert [i for i in range(1, 9) if (unit*(i-4)) % 5 == 0] == [4]
        cases += 1
    return cases


def prime_fixture():
    # One instance of the eight shifted forms, without a defining anchor claim.
    q, a0, F, i0 = 29, 1, 1, 5
    ds = [(i*a0+i*i)*F+i*q for i in range(1, 9)]
    assert len({d % q for d in ds}) == 8
    u, v = 37828736105, 110486376
    assert (u-1) % 8 == v % 8 == 0
    assert (v-1) % 25 == (v-1) % (q*q) == 0
    assert (u-ds[i0-1]-5) % 25 == (u-ds[i0-1]-q) % (q*q) == 0
    certificates = [(250999, 119576), (205507, 75748), (207607, 90028),
                    (152263, 13810), (11297, 200), (133049, 43234),
                    (103943, 28208), (67501, 12560)]
    primes = []
    x, y = 3, 1
    for i, (d, (a, b)) in enumerate(zip(ds, certificates), 1):
        g = 5*q if i == i0 else 1
        p = a*a-2*b*b
        assert p > 2 and p % 8 == 1 and p*g == u-d*v
        assert all(p % j for j in range(3, isqrt(p)+1, 2))
        primes.append(p)
        x, y = x*a-2*y*b, y*a-x*b
    z = Q(u, v)
    contact = prod(z-d for d in ds)
    assert contact == 5*q*prod(primes)/Q(v**8)
    for l in (2, 4):
        R = 7*F**(2*l)*5/(q*contact)
        assert R == Q(7*F**(2*l)*v**8, q*q*prod(primes))
        scale = Q(F**l*v**4, q*prod(primes))
        assert (scale*x)**2-2*(scale*y)**2 == R
    return primes


if __name__ == "__main__":
    octic()
    print("octic degree-three test: -3172608")
    print(f"{charts()} chart checks, {mod5()} residue profiles")
    print("split primes and explicit norms", prime_fixture())
