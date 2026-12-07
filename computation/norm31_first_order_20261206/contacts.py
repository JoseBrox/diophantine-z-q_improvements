"""Quadratic circuit for one normalized twenty-contact slope on the norm-31 carrier."""
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement


_DISCRIMINANT = 13213266721
_BASE = -101509
_BRANCHES = (None, -115537, -114961, 1267439, -121711)
_POWERS = (0, 1, 2, 4, 5)


@cache
def contact_data():
    """Return the exact numerical coefficients; the two slopes share this computation."""
    positions = []
    conic_multiplier = 1
    for j in range(4):
        a = 1 + _DISCRIMINANT * j * j
        b = 2 * j
        for branch in _BRANCHES:
            # (r,s) selects one linear form on the column (BASE*t+1,t).
            if branch is None:
                r, s = b, a
            else:
                r, s = a - branch * b, _DISCRIMINANT * b - branch * a
            leading = r * _BASE + s
            positions.append(Fraction(-r, leading))
            conic_multiplier *= leading
    midpoint = sum(positions) / len(positions)
    assert len(set(positions)) == 20 and midpoint not in positions

    # T=1/(t-midpoint).  R=prod[1+(midpoint-position)*T].
    weight = [Fraction(1)]
    for position in positions:
        difference = midpoint - position
        weight = [left + difference * right
                  for left, right in zip(weight + [0], [0] + weight)]
    assert weight[0] == 1 and weight[1] == 0 and weight[-1]

    # Approximate the square root of R/l at infinity through its constant term.
    # The remainder of R-l*Q^2 then has degree at most nine.
    l = weight[20]
    root = [Fraction(0)] * 10 + [Fraction(1)]
    for i in range(9, -1, -1):
        known = sum(root[k] * root[10 + i - k] for k in range(i + 1, 10))
        root[i] = (weight[10 + i] / l - known) / 2
    remainder = tuple(weight[n] - l * sum(root[k] * root[n - k] for k in range(n + 1))
                      for n in range(10))

    # G(T)=T^2*210*(D*t^2-(BASE*t+1)^2)/192^2 at t=midpoint+1/T.
    c = Fraction(210, 192**2)
    offset = _BASE * midpoint + 1
    g = (c * (_DISCRIMINANT - _BASE**2),
         2 * c * (_DISCRIMINANT * midpoint - _BASE * offset),
         c * (_DISCRIMINANT * midpoint**2 - offset**2))
    return midpoint, conic_multiplier, g, l, tuple(root), remainder


def _quadratic_in_powers(coefficients, powers):
    pairs = {}
    for i, j in combinations_with_replacement(_POWERS, 2):
        pairs.setdefault(i + j, (i, j))
    return sum((powers[i] * powers[j]) * coefficient
               for degree, coefficient in enumerate(coefficients) if coefficient
               for i, j in [pairs[degree]])


def contacts(chart, t, tag):
    """Impose the four-list conic; return its pinned and nonzero normalized weight R."""
    midpoint, multiplier, g, leading, root, remainder = contact_data()

    def var(label):
        return chart.var(f'{tag}.{label}')

    T = var('reciprocal')
    chart.eq((t - midpoint) * T, 1)
    t2, t4, t5 = (var(name) for name in ('power2', 'power4', 'power5'))
    chart.eq(t2, T * T)
    chart.eq(t4, t2 * t2)
    chart.eq(t5, T * t4)
    powers = {0: 1, 1: T, 2: t2, 4: t4, 5: t5}
    q = var('squareRootPolynomial')
    chart.eq(q, _quadratic_in_powers(root, powers))
    R = var('weight')
    chart.eq(R, (q * q) * leading + _quadratic_in_powers(remainder, powers))
    u, v, w = (var(name) for name in ('normU', 'normV', 'scaledV'))
    chart.eq(w, T * v)
    chart.eq(u * u - (v * v) * g[0] - (v * w) * g[1] - (w * w) * g[2], R * multiplier)
    # This single guard excludes all twenty contact values. The reciprocal row
    # already excludes the midpoint. The discriminant of G is nonsquare over Q.
    chart.nonzero(R)
    return R
