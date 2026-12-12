"""Finite checks for the simple-contact transfer. Standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd


def meet(u, v):
    cross = tuple(u[i-2] * v[i-1] - u[i-1] * v[i-2] for i in range(3))
    h = gcd(*cross)
    assert h
    if next(x for x in cross if x) < 0:
        h = -h
    return tuple(x // h for x in cross)


def main():
    lines = [(c, 0, 1) for c in (2, 3, 4)]
    lines += [(-c, -1, 1) for c in (2, 3, 4)] + [(1, 1, 0), (-1, 1, 0)]
    points = Counter(meet(a, b) for a, b in combinations(lines, 2))
    assert Counter(points.values()) == {3: 2, 1: 22}
    assert {pt for pt, n in points.items() if n == 3} == {(0, 1, 0), (0, 1, 1)}
    assert points[(0, 0, 1)] == 1
    # In the basis H,E, twice K+D minus the full branch plus 2E is 2H.
    assert tuple(2 * (k + d) - h + e for k, d, h, e in
                 zip((-3, 1), (8, -2), (8, 0), (0, 2))) == (2, 0)
    profiles = 0
    for e in range(65):
        for w in range(3*e, 3*e + 129):
            charge = 2 * (w > 0) - w + 2*e
            assert charge <= int(e > 0 or w == 1)
            profiles += 1
    for i in range(1, 65):
        for j in range(1, 65):
            a, b = i, j
            for _ in range(3):
                if a and b:
                    a, b = min(a, b), abs(a-b)
            assert not (a and b) or i + j >= 5
            profiles += 1
    for vertical in range(0, 65, 2):
        for contact in range(65):
            w = vertical + contact
            assert 2 * (w > 0) - w <= int(contact == 1 and not vertical)
            profiles += 1
    eta = Q(1, 400)
    assert 2 - 4*eta - 1 == Q(99, 100) > Q(19, 24)
    assert 2 - 4*eta - Q(51, 100) > Q(38, 100)
    print(f"PASS. {len(points)} intersections, {profiles} local profiles, both margins verified.")


if __name__ == "__main__":
    main()
