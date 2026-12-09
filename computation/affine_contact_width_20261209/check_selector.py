"""Exact corner certificates for the rational 23-adic separating expression."""
from fractions import Fraction
from itertools import product


def chord(s, t):
    """Weights (numerator, denominator) for f(P-Q), S(P-Q)."""
    greatest = max(s, t)
    return (2*s + 2*t, 2*greatest), (s + t + greatest, 2*greatest)


def terminal_weight(a, h, u, ordinary):
    # The split slots are independently evaluated. All base coordinates have
    # weight one and the requested bounds are homogeneous after rescaling.
    p, q = (32, 38) if ordinary else (12, 14)
    numerators, denominators = [], []
    for i, conjugate in [(0, 1), (1, 0)]:
        j1 = (4 + 2*h[i] + 2*u[i], 2)
        e1 = (2*max(1+u[i], h[i]), 0)
        if ordinary:
            e1 = (e1[0] + 2*h[i], e1[1])
        f_hr, s_hr = chord(h[conjugate], 0)
        f_ua, s_ua = chord(u[conjugate], a[conjugate])
        j2 = (4 + f_hr[0] + f_ua[0], 2 + f_hr[1] + f_ua[1])
        if ordinary:
            # X² S_U² x_H − 2X S_U y_H + x_H² − D.
            hh = h[conjugate]
            num, den = s_ua
            e2 = (4*hh + max(2*den, 1+num+den, 2+2*num), 4*hh+2*den)
        else:
            e2 = (2*max(1+s_ua[0]+s_hr[1], s_hr[0]+s_ua[1]), 2*(s_ua[1]+s_hr[1]))
        raw = (j1, j2, e1, e2)
        numerators.append(sum(max(q+d, p+n) for n, d in raw))
        denominators.append(4*q + sum(d for n, d in raw))
    norm = max(sum(numerators), sum(denominators))
    trace = max(numerators[0]+denominators[1], numerators[1]+denominators[0])
    j = norm + max(p+12, q)
    k = max(q+j, 2*p+12+trace)
    return Fraction(max(2*k, p+q+2*j), 2) + max(2*q, 2*p+4)


def corner_certificate(ordinary):
    max_a = 1 if ordinary else 2
    maxima = [max_a, max_a, 1, 1, 1, 1]
    results = []
    for corner in product(*[(0, m) for m in maxima]):
        v = terminal_weight(corner[:2], corner[2:4], corner[4:], ordinary)
        results.append((v-2*sum(corner), v, corner))
    assert len(results) == 64
    residual = max(r[0] for r in results)
    root = max(r[1] for r in results)
    common = 2*sum(maxima)
    return root, residual, common, 1 + 128*(residual + common)


if __name__ == '__main__':
    assert corner_certificate(False) == (242, 226, 16, 30977)
    assert corner_certificate(True) == (494, 486, 12, 63745)
    print('64 signed-anchor corners and 64 fourth-power corners checked')
    print('Sufficient separator weights 242 and 498, degrees 30977 and 63745')
