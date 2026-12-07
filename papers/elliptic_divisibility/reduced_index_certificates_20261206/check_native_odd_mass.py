"""Exact finite checks of identities, valuations and native extraction thresholds."""
from fractions import Fraction as F
from math import prod


def valuation(x, prime):
    x = F(x)
    assert x
    num, den = abs(x.numerator), x.denominator
    value = 0
    while num % prime == 0:
        num //= prime
        value += 1
    while den % prime == 0:
        den //= prime
        value -= 1
    return value


def unit_residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def normalize(r):
    return r / (r * r + 26 * r + 1)


def check_inputs():
    for x in map(F, (-2, -1, 0, 1, 465, 466, F(491, 1), F(1, 2),
                     F(-3, 8), F(11, 49), F(-1, 27), F(3, 5), F(4, 11))):
        a, b = x.as_integer_ratio()
        product = prod(a - i * b for i in range(466))
        tau = F(product * product + b**932, b**932)
        assert tau.denominator == b**932 and tau.numerator % 2
        for sign in (-1, 1):
            r = tau * (1 + sign * 16 * x * tau)
            h = normalize(r)
            if b == 1:
                assert valuation(h, 2) == -2 and unit_residue(4 * h, 8) == 7
                native_at_w1 = 2**12 * h / (1 + h)**2
                assert valuation(native_at_w1, 2) == 14
                assert unit_residue(native_at_w1 / 2**14, 8) == 7
                if product and sign * x > 0:
                    assert 0 < native_at_w1 < 1
            for p in (2, 3, 5, 7, 11, 661):
                depth = valuation(b, p)
                if depth:
                    assert valuation(r, p) == -1865 * depth + (4 if p == 2 else 0)
                elif tau.numerator % p == 0:
                    assert valuation(r, p) == valuation(tau, p)
                else:
                    continue
                assert valuation(h, p) == abs(valuation(r, p))


def check_shifted_chart():
    for x in (-471, -8, -1, 466, 467, 1067):
        j = prod(x - m for m in range(466))
        tau = 1 + j*j
        sign = 1 if x > 0 else -1
        basic = j * tau * (1 + sign * 16 * x * j * tau)
        shift = valuation(basic, 2) % 2
        matches = []
        for odd in (1, 3, 5, 7):
            r = 2**shift * odd * basic
            h = normalize(F(r))
            depth = valuation(h, 2)
            assert depth >= 2 and not depth % 2
            native = 2**12 * h / (1 + h)**2
            if unit_residue(native / 2**(12 + depth), 8) == 7:
                assert 0 < native < 1 and valuation(native, 2) == 12 + depth
                matches.append(odd)
        assert len(matches) == 1
    # The third and fourth inputs are deliberately close to contacts 31 and
    # 465 modulo an exterior prime. Include an actual numerator contact at 661.
    for x, p in ((F(-1, 467), 467), (F(13, 479**2), 479),
                 (F(467**2 + 31 * 3, 3), 467), (F(479 + 465 * 7, 7), 479),
                 (F(491), 661)):
        j = prod(x - m for m in range(466))
        tau = 1 + j*j
        for sign in (-1, 1):
            r = 14 * j * tau * (1 + sign * 16 * x * j * tau)
            if x.denominator % p == 0:
                expected = -2797 * valuation(x.denominator, p)
            elif tau.numerator % p == 0:
                expected = valuation(tau, p)
            else:
                depths = [valuation(x-m, p) for m in range(466)]
                assert sum(v > 0 for v in depths) == 1
                expected = max(depths)
            assert valuation(r, p) == expected
            assert valuation(normalize(r), p) == abs(expected)


def check_extraction():
    for degree in (1, 3, 11):
        t = 4 * degree + 15
        for delta, mu in ((0, 1), (0, 5), (0, 27), (12, 13), (12, 1861)):
            boundary = t * mu // 2
            depths = (0, -1, 1, boundary - 3, boundary - 1, boundary,
                      boundary + 1, boundary + 2, boundary * 2)
            for left in depths:
                for right in depths:
                    ww = sum(min(0, 2 * n - t * mu) for n in (left, right))
                    if -mu - ww >= 0:
                        # At equality the link can have larger depth, which
                        # decreases the native valuation further.
                        assert delta - mu < 0
                    else:
                        native_depth = delta + mu + 2 * ww
                        assert native_depth % 2 == 1
                        if native_depth > 0:
                            assert min(left, right) > 2 * degree * mu


if __name__ == '__main__':
    check_inputs()
    check_shifted_chart()
    check_extraction()
    print('verified native odd-mass identities, sample inputs and extraction thresholds')
