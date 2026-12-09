#!/usr/bin/env python3
"""Exact certificate for the rational Kummer section and p=13 counts."""

from fractions import Fraction


def add(a, b):
    out = dict(a)
    for k, c in b.items():
        out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c}


def mul(a, b):
    out = {}
    for k, c in a.items():
        for l, d in b.items():
            out[k + l] = out.get(k + l, 0) + c * d
    return {k: c for k, c in out.items() if c}


def quartic(z, a, b):
    square = mul(z, z)
    return mul(add(square, {0: -a}), add(square, {0: -b}))


def point_counts(p, a, b):
    roots = {a % p, -a % p, b % p, -b % p}
    assert len(roots) == 4
    values = [((x * x - a * a) * (x * x - b * b)) % p for x in range(p)]
    count_by_pairs = 2 + sum(y * y % p == value for value in values for y in range(p))
    count_by_euler = 2 + sum(
        1 if value == 0 else 2 if pow(value, (p - 1) // 2, p) == 1 else 0
        for value in values
    )
    assert count_by_pairs == count_by_euler
    return count_by_pairs


def main():
    x = {1: 1, -1: -240}
    y = {1: 1, -1: 240}
    assert add(x, y) == {1: 2}
    assert add(mul(x, x), {k: -c for k, c in mul(y, y).items()}) == {0: -960}
    A = quartic(x, 1, 64)
    B = quartic(y, 961, 1024)
    assert A == B
    assert mul(A, B) == mul(A, A)

    counts = (point_counts(13, 1, 8), point_counts(13, 31, 32))
    assert counts == (8, 16)
    traces = tuple(14 - n for n in counts)
    assert traces == (6, -2)
    assert all(t % 13 for t in traces)
    assert tuple(t * t - 52 for t in traces) == (-16, -48)
    assert (Fraction(5, 13), Fraction(12, 13)) not in {
        (1, 0), (-1, 0), (0, 1), (0, -1)
    }

    print("PASS: four exact Laurent identities, including the degree-one sum section")
    print("PASS: two independent point counts at p=13 give 8 and 16")
    print("PASS: ordinary Frobenius discriminants -16 and -48, with different quadratic fields")
    print("Scope: the note supplies the geometric and isogeny arguments.")


if __name__ == "__main__":
    main()
