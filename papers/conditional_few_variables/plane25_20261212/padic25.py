#!/usr/bin/env python3
"""Independent 25-register lifts at genuine split carrier prime 176081.

Uses the sibling smooth_trace38_20261212/padic38.py for finite-precision elliptic arithmetic.
Fixtures vary the contact branch, the orientation, the source and the input.
"""

from fractions import Fraction
from itertools import product
import json
from math import prod
from pathlib import Path
import sys

from sympy import Poly, QQ

from independent25 import COORDS, FIXTURES, PAIRS, equations

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'smooth_trace38_20261212'))
from padic38 import P, TARGET, Padic, Slot, coefficients, crt, power, root_of_two


def reference_and_carrier(slots, k, n, orientation):
    B, V, ell, ps, r, g, W = [], [], [], [], [], [], []
    for i, current in enumerate(slots):
        x, _, slope = current.reference(k)
        b0 = -2 + 7 * current.rho / 2
        Vr = slope + b0
        B.append(x / Vr)
        V.append(Vr)
        W.append(slope)
        s, t, h, _, _, _, r_here, ps_here = current.secant(k, n, slope,
                                                         'o' if i == orientation else 'r')
        ell.append(s + h)
        ps.append(ps_here)
        r.append(r_here)
        g.append(current.D * n / current.multiple(n)[0] if n else Padic(0))
    return B, V, ell, ps, r, g, W


def label(slots, o, j, n, va):
    d = max(current.epsilon for current in slots)
    assert d == 1, 'this fixture uses the leading logarithm at depth one'
    m = power(2 * d + 1)
    left, right = slots[o], slots[j]
    scale = power(d)
    a = (2 * scale * left.alpha).integer_residue(2 * d + 1)
    b = (scale * right.alpha).integer_residue(2 * d + 1)
    if (a - b) % P == 0:
        return None
    if va:
        target = 3 - 7 * right.rho / 2
    else:
        target = -8 + 14 * left.rho
        if n:
            x, y = left.multiple(n)
            target -= n * y / x
        else:
            target -= 1
    c = (scale * target).integer_residue(2 * d + 1)
    k = a * pow(a - b, -1, m) % m
    for _ in range(3):
        f = (a - b) * k - a - c * k * (k - 1)
        derivative = a - b - c * (2 * k - 1)
        k = (k - f * pow(derivative, -1, m)) % m
    assert ((a - b) * k - a - c * k * (k - 1)) % m == 0
    k, period = crt(((0, left.annihilator), (1, right.annihilator), (k, m)))
    return k, period, d, target


def contact(F, params, va):
    lam, gamma, *_ = params
    N = F / (1 - gamma * F)
    for slope, *beta in PAIRS:
        coeff = 1 - slope * lam
        if not coeff:
            continue
        root = (slope * N + beta[1 - va]) / coeff
        if root.v < 0:
            continue
        for offset in range(1, 5):
            z = root + P * offset
            t = N + lam * z
            first, second = [prod(z - a * t - b[i] for a, *b in PAIRS) for i in (0, 1)]
            if (first.v, second.v) != (va, 1 - va):
                continue
            return z, t, first / (second - first)
    raise AssertionError('no simple contact for the fixture')


def evaluate(rows, values):
    result = []
    for row in rows:
        total = Padic(0)
        for exponents, coeff in row:
            term = Padic(coeff.numerator) / coeff.denominator
            for coordinate, e in zip(values, exponents, strict=True):
                if e:
                    term *= coordinate**e
            total += term
        result.append(total.v)
    return min(result)


def fixture(slots, rho, k, n, o, va, d, target, params, rows):
    _, _, Lambda, f0, qline = params
    B, V, ell, ps, r, g, W = reference_and_carrier(slots, k, n, o)
    j = 1 - o
    assert (2 * W[o] + W[j] - target).v >= 1
    assert W[o].v == W[j].v == -d
    F = f0 + Lambda * sum(r[i]**2 / (4 * current.d0) for i, current in enumerate(slots))
    z, t, a = contact(F, params, va)
    b = a + 1
    Y = sum(V)
    Z = sum(V) + sum(B) - 1
    J = sum(current.rho * (W[i] - 4 * B[i] + ps[i]) for i, current in enumerate(slots))
    C0 = sum(current.theta * (ell[i] - W[i]) for i, current in enumerate(slots))
    C1 = sum(current.rho * (ell[i] - W[i]) + (2 - current.rho) * (ps[i] - B[i])
             for i, current in enumerate(slots))
    xi = [(2 - current.rho) * (-2 + 7 * current.rho / 2 - r[i])
          for i, current in enumerate(slots)]
    Norm = (C1 - xi[0]) * (C1 - xi[1])
    R = (a + b * Z**2) / (a * Y)
    B0 = (b * R**2 + a * C0**2) / (a * b)
    B1 = Norm + a * (J**2 + R**2) / b
    L = (b * B0**2 + a * B1**2) / (a * b)
    e = 7 * L**2 / (qline * a * b)
    assert (a.v, b.v, Y.v, R.v) == (va, 1 - va, -d, d)
    assert Z.v >= va and J.v >= 1 - va and min(C0.v, B0.v, B1.v, L.v, Norm.v) >= 1
    assert e.v > 0 and e.v % 2 == 1
    root = Padic(1)
    for _ in range(8):
        root = (root + (1 - e) / root) / 2
    pole = a * root
    fields = tuple(component for pair in (B, V, ell, ps, r, g)
                   for component in coefficients(*pair, rho))
    values = (Padic(n), *fields, z, t, a, R, B0, B1, L, pole, pole, pole, Padic(0), Padic(0))
    depth = evaluate(rows, values)
    assert depth >= TARGET
    return dict(n=n, reference_formal_slot=o, va=va, vY=Y.v, vZ=Z.v, vJ=J.v,
                vR=R.v, vL=L.v, vscore=e.v, depth=depth)


def main():
    rho = root_of_two(9633)
    slots = (Slot(rho, 43993), Slot(-rho, 2753))
    fixtures = []
    for params in FIXTURES:
        rows = [tuple((e, Fraction(int(v.p), int(v.q))) for e, v in Poly(row, *COORDS, domain=QQ).terms())
                for row in equations(params)]
        tests = []
        for n, o, va in product((0, 1, 2, -3), (0, 1), (0, 1)):
            params_k = label(slots, o, 1 - o, n, va)
            if params_k is None:
                continue
            k, period, d, target = params_k
            for offset in (0, 1):
                tests.append(fixture(slots, rho, k + offset * period, n, o, va, d, target, params, rows))
        assert len(tests) == 32
        fixtures.append(dict(params=params, tests=tests))
    print(json.dumps(dict(prime=P, annihilators=[slot.annihilator for slot in slots], fixtures=fixtures)))


if __name__ == '__main__':
    main()
