"""Finite dimension and valuation replay for the pencil obstruction."""
import itertools
import json
from math import inf


def possible(x, y, z):
    """Necessary order condition for the sum of three terms to vanish."""
    orders = (x, y, z)
    return orders.count(min(orders)) >= 2


def main():
    orders = (*range(-6, 7), inf)
    odd = tuple(range(-5, 6, 2))
    usual = torus = 0
    for vr in odd:
        for u, v, p in itertools.product(orders, repeat=3):
            if possible(2 * u, 2 * v, vr + 2 * p):
                usual += 1
                assert u == v
        for vf in odd:
            pairs = [(t, y) for t, y in itertools.product(orders, repeat=2)
                     if possible(2 * t, vr + 2 * y, vf)]
            for (t, _), (u, _) in itertools.product(pairs, repeat=2):
                torus += 1
                assert min(2 * t, 2 * u) > vf
                assert not any(possible(2 * z, 2 * w, vf)
                               for z in orders for w in orders if w >= min(t, u))
    bounds = []
    for n, ell, q, power in [(6, 1, 3, 0), (7, 2, 3, 1)]:
        maximum = 2 * ell + q - power
        assert n > maximum
        bounds.append({"witnesses": n, "linear_rows": ell, "quadratic_rows": q,
                       "odd_only": bool(power), "upper_bound": maximum})
    print(json.dumps({"dimension_checks": bounds,
                      "possible_pair_orders": usual,
                      "torus_odd_score_candidates_before_last_row": torus},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
