#!/usr/bin/env python3
"""Exact replay of the denominator-discard degree-26,369 construction.

The defining anchor and determinant are not numerically evaluated. These
checks do not establish the retained conjectures or arithmetic suppliers.
"""

from fractions import Fraction as Q
from itertools import product
from math import inf


def k(a=0, b=0):
    return Q(a), Q(b)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, s):
    return a[0]*s, a[1]*s


def mul(a, b):
    return a[0]*b[0]+2*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def power(a, n):
    out = k(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def conj(a):
    return a[0], -a[1]


def norm(a):
    return a[0]**2-2*a[1]**2


def div(a, b):
    assert norm(b)
    return scale(mul(a, conj(b)), 1/norm(b))


def clearing():
    for j in range(1, 13):
        X, P, Qc = Q(j, 3), Q(j+2), Q(j*j+3)
        c = P/Qc
        FH, FU = k(j+2, Q(1, j+1)), k(j+3, Q(1, j+2))
        E1 = k() if j == 1 else k(Q(j-2, 5), Q(1, 7))
        A2, B2 = k(j-2, Q(1, 7)), k(j+1, 1)
        A3 = k() if j == 2 else k(j-3, Q(2, 9))
        B3 = k(j+2, 1)
        J1, J2, E2 = scale(mul(FH, FU), 1/(X*X)), div(A2, B2), div(A3, B3)
        W = k(1)
        for raw in (J1, J2, power(E1, 2), power(E2, 2)):
            W = mul(W, add(k(1), scale(raw, c)))
        factors = (
            add(k(Qc*X*X), scale(mul(FH, FU), P)),
            add(scale(B2, Qc), scale(A2, P)),
            add(k(Qc), scale(power(E1, 2), P)),
            add(scale(power(B3, 2), Qc), scale(power(A3, 2), P)),
        )
        N = k(1)
        for factor in factors:
            N = mul(N, factor)
        L = scale(mul(B2, power(B3, 2)), Qc**4*X*X)
        assert div(N, L) == W
        J = norm(N)+norm(L)
        trace = 2*mul(N, conj(L))[0]
        K = Qc*J+P*trace
        assert J and norm(W)+1
        t = 1+c*2*W[0]/(norm(W)+1)
        assert t == K/(Qc*J)
        v, w, d = Q(j-2, 5), Q(3-j, 7), 7*P/Qc
        rad = ((K*K-7*P*Qc*J*J)
               *(Qc*Qc-49*P*P*v**4)*(Qc*Qc-49*P*P*w**4))
        assert rad == (Qc**3*J)**2*(t*t-d)*(1-d*d*v**4)*(1-d*d*w**4)
    print('PASS: 12 exact Q(sqrt(2)) gate and terminal clearings, including zero errors')


def vp(value, p):
    value = Q(value)
    if not value:
        return inf
    a, b = abs(value.numerator), value.denominator
    out = 0
    while a % p == 0:
        a //= p
        out += 1
    while b % p == 0:
        b //= p
        out -= 1
    return out


def local_profiles():
    checked = 0
    for mu, e, a, b, slope in product((1, 3, 5, 9, 15), range(9), range(1, 9), range(1, 9), range(5)):
        for xh, sh, xu, su in ((-2*a, -a, 0, slope), (0, slope, -2*b, -b),
                               (-2*a, -a, 2*b, -b), (2*a, -a, -2*b, -b)):
            vj = -2*e-xh-xu
            if 2*vj <= mu:
                continue
            assert e+su != sh
            assert min(e+su, sh) < 0
            checked += 1
    print(f'PASS: {checked} admissible mixed profiles for locally integral inputs')


def gate():
    checked = successful = 0
    for p, wc, a, b, sign1, sign2 in product(
            (3, 5, 11), (-9, -5, -3, -1, 1, 3, 5, 9), range(-5, 1), range(-5, 1), (-1, 1), (-1, 1)):
        W1 = Q(1+p) if a == 0 else sign1*Q(p)**a
        W2 = Q(1+2*p) if b == 0 else sign2*Q(p)**b
        denominator = W1*W2+1
        assert denominator
        quotient = (W1+W2)/denominator
        assert vp(quotient, p) >= -max(a, b)
        c = Q(p)**wc
        t = 1+c*quotient
        if wc > 0:
            assert vp(t, p) == 0
        if t:
            e = 7*c/(t*t)
            if wc < 0 and vp(e, p) >= 0:
                assert 2*max(a, b) > wc
                successful += 1
            if wc == -1 and a == 0:
                assert vp(quotient, p) == 0 and vp(e, p) == 1
        checked += 1
    print(f'PASS: {checked} exact trace-gate fixtures, {successful} passing cases')


def chord(s, t):
    return (2*s+2*t, 2*max(s, t)), (s+t+max(s, t), 2*max(s, t))


def root_weight(corner):
    a, h, u = corner[:2], corner[2:4], corner[4:]
    P, Qc = 12, 14
    nums, dens = [], []
    for i, j in ((0, 1), (1, 0)):
        j1 = (2*h[i]+2*u[i], 2)
        e1 = (2*max(1+u[i], h[i]), 0)
        fh, sh = chord(h[j], 0)
        fu, su = chord(u[j], a[j])
        j2 = (fh[0]+fu[0], 2+fh[1]+fu[1])
        e2 = (2*max(1+su[0]+sh[1], sh[0]+su[1]), 2*(sh[1]+su[1]))
        nums.append(sum(max(Qc+d, P+n) for n, d in (j1, j2, e1, e2)))
        dens.append(sum(Qc+d for n, d in (j1, j2, e1, e2)))
    J = max(sum(nums), sum(dens))
    trace = max(nums[0]+dens[1], nums[1]+dens[0])
    K = max(Qc+J, P+trace)
    root = Q(max(2*K, P+Qc+2*J), 2)+max(2*Qc, 2*P+4)
    return root, (nums, dens, J, trace, K)


def degree_and_margin():
    alpha = Q(93, 500)-Q(24, 485)
    assert alpha == Q(6621, 48500) and alpha > 0
    assert Q(8, 5)-1 == Q(3, 5)
    assert Q(8, 5)-Q(3, 2) == Q(1, 10)
    corners = list(product((0, 2), (0, 2), (0, 1), (0, 1), (0, 1), (0, 1)))
    assert len(corners) == 64
    assert max(root_weight(c)[0] for c in corners) == 206
    assert max(root_weight(c)[0]-2*sum(c) for c in corners) == 190
    full = root_weight((2, 2, 1, 1, 1, 1))
    assert full == (Q(206), ([82, 82], [78, 78], 164, 160, 178))
    assert 2*178+2*28 == 412 and 412//2 == 206
    assert 16+190 == 206
    assert 1+128*max(206, 1+38) == 26369
    print('PASS: strict rational margins, complete ledger, all 64 separator corners, degree 26,369')


if __name__ == '__main__':
    clearing()
    local_profiles()
    gate()
    degree_and_margin()
