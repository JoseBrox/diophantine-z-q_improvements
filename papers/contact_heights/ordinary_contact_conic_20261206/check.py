"""Check the tame residues, quadratic chart, and translated contact positions."""
from fractions import Fraction as F
from math import isqrt

BASE = -2744
H = F(1, 5145)
C = F(-210, 32)
FINITE = {F(0): -105, F(1): -70, F(-343, 32): -30, F(2401): -42, F(-2744): -1}


def a(y):
    return (y - 2401) * H


def b(y):
    return C * y * (y - 1) * (32*y + 343) * (y + 2744)


SCALE = 1 / (C * BASE * (BASE-1) * (32*BASE+343))

def p3(s):
    return C*SCALE * (BASE*s+SCALE) * ((BASE-1)*s+SCALE) * ((32*BASE+343)*s+32*SCALE)


def parity_and_unit(value, p):
    def strip(n):
        count = 0
        while n % p == 0:
            n //= p
            count += 1
        return count, n
    assert value
    k, u = strip(value.numerator)
    l, v = strip(value.denominator)
    return (k - l) % 2, (u * pow(v, -1, p)) % p


def hilbert(left, right, p):
    e, u = parity_and_unit(left, p)
    f, v = parity_and_unit(right, p)
    residue = (-1)**(e*f) * u**f * v**e
    return pow(residue, (p-1)//2, p)


def main():
    for y, label in FINITE.items():
        residue = b(y) if y == 2401 else a(y)
        square = residue / label
        assert square > 0
        assert isqrt(square.numerator)**2 == square.numerator
        assert isqrt(square.denominator)**2 == square.denominator
    assert b(F(2401)) == -42 * 18907875**2
    assert 32*C == -210 and a(F(BASE)) == -1

    positions = [F(0)] + [SCALE/(y-BASE) for y in FINITE if y != BASE]
    assert all(0 <= t < 1 for t in positions)
    assert len({t+j for j in range(3) for t in positions}) == 15

    # Five distinct inputs certify the quartic after clearing denominators.
    for s in map(F, (1, 2, 3, 4, 5)):
        y = BASE + SCALE/s
        assert s**4 * b(y) == p3(s) and s*a(y) == -s+H*SCALE
        u, v = F(7, 3), F(-11, 2)
        new_u, new_v = s**2*u, s*v
        w = s*new_v
        assert s**4*(u**2-a(y)*v**2-b(y)) == new_u**2+w**2-H*SCALE*w*new_v-p3(s)

    checks = 0
    for p in range(19, 200):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        residues = [int((y.numerator * pow(y.denominator, -1, p)) % p) for y in FINITE]
        if len(set(residues)) != len(FINITE) or any(g % p == 0 for g in FINITE.values()):
            continue
        for y0, label in list(FINITE.items()) + [(None, -210)]:
            for depth in range(1, 5):
                for unit in (1, 2, 3):
                    y = F(unit, p**depth) if y0 is None else y0 + unit*p**depth
                    assert hilbert(a(y), b(y), p) == pow(label, ((p-1)//2)*(depth % 2), p)
                    checks += 1
        for y in range(p):
            if y not in residues:
                assert hilbert(a(F(y)), b(F(y)), p) == 1
                checks += 1
    print(f"Six residues, 15 disjoint labelled positions, the quadratic chart, and {checks} local symbols verified.")


if __name__ == "__main__":
    main()
