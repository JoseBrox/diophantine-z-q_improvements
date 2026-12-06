"""Scalar and first-order comparison equations on the norm-31 elliptic curve."""
from fractions import Fraction


def _native_pole(chart, value, tag):
    """Use the actual BB parameter, including its squareclass and sign."""
    b = chart.hold(value)
    chart.nonzero(b)
    e, p, u, v, q = (chart.var(f"{tag}_{name}") for name in ("e", "p", "u", "v", "q"))
    chart.eq(e**2 + b * (p**2), 1)
    chart.eq(u * v, e * (1 - b))
    chart.eq(u**2 - v**2, b * (q**2))
    return b


def _reference_slope(chart, point):
    if "s" in point:
        return point["s"]
    return chart.hold(point["y"] / point["x"])


def _reciprocal_abscissa(chart, point):
    if "f" in point:
        return point["f"]
    return chart.field(1) / point["x"]


def _relative_parameter(chart, point, reference_slope, name):
    # z(point)/z(reference) equals the ratio of the two inverse formal parameters.
    if "s_num" in point:
        # The translated secant supplies s=s_num/s_den with s_den nonzero.
        # The right side is nonzero, so the two quotient rows also force s_num != 0.
        return chart.quotient(reference_slope * point["s_den"], point["s_num"],
                              name, denominator_guarded=True)
    if "s" in point:
        # Both reference slopes are guarded. Thus s*ratio=reference_slope
        # forces s nonzero without creating an inverse of its norm.
        return chart.quotient(reference_slope, point["s"], name, denominator_guarded=True)
    return chart.hold((point["x"] / point["y"]) * reference_slope)


def scalar(chart, X, points, N):
    """Impose the seventh-power scalar gate and return the native pole parameter."""
    if not isinstance(N, int) or N < 0:
        raise ValueError("the scalar exponent must be a nonnegative integer")
    y = 2401 + (5145 * 2**20) * chart.hold(X**2)
    w = 96 * y + 311
    t = 1 / w
    multiplier = 7 * 193**(2 * N + 1)
    r = chart.var("scalar_R")
    # 27648*y*(y-1)*(32*y+343) = w^3-388947*w+90882286.
    chart.eq((w - 388947 * t) * (r - multiplier), 90882286 * multiplier * t**2)

    h = points["h"]
    f = _reciprocal_abscissa(chart, h)
    z = _relative_parameter(chart, points["q"][1], _reference_slope(chart, h),
                            "scalar_z_ratio") * 2
    z_squared = chart.hold(z**2)
    numerator = chart.hold(z_squared + (f**2) * r)
    # tau*R^5 = Nm(Z^2+R*f^2)/Tr(Z^2). Divide first by R to store tau*R^4.
    scaled_tau = chart.hold(numerator.norm() / z_squared.trace() / r)
    return _native_pole(chart, Fraction(7, 9) * scaled_tau**2 / r, "scalar_pole")


def tests(chart, X, points):
    """Return the sixteen field errors in the order of the first-order proof."""
    h, hp = points["h"], points["hp"]
    primary = _reference_slope(chart, h)
    opposite = _reference_slope(chart, hp)
    errors = [_reciprocal_abscissa(chart, h), _reciprocal_abscissa(chart, hp).conj()]
    ratios = []
    if len(points["u"]) != 4 or len(points["v"]) != 4:
        raise ValueError("the comparison requires four point differences")
    for i, (u, v) in enumerate(zip(points["u"], points["v"]), 1):
        left = _relative_parameter(chart, u, primary, f"primary_ratio_{i}")
        right = _relative_parameter(chart, v, opposite, f"opposite_ratio_{i}").conj()
        errors.extend((_reciprocal_abscissa(chart, u),
                       _reciprocal_abscissa(chart, v).conj(), left - right))
        ratios.append(left)

    label, a, b, t = ratios
    beta = chart.field(51 * chart.hold(X**2) + 2504)
    c = chart.hold((a - 1) * b)
    delta = t**2 + c * (c - (a + 1) * t) - 1
    errors.extend((beta - label, delta))
    return [chart.hold(error) for error in errors]


def ordinary(chart, R, errors, tag):
    """Use the four-level binary receiver and impose its BB pole equations."""
    if len(errors) != 16:
        raise ValueError("the binary receiver requires exactly sixteen errors")
    q = chart.hold(1 / R - 1)
    level = errors
    while len(level) > 1:
        level = [chart.hold(level[i]**2 + (level[i + 1]**2) * q)
                 for i in range(0, len(level), 2)]
    w = chart.hold(1 + (level[0]**2) * q)
    # 1/Tr(1/W) = Nm(W)/(2*Re(W)); the denominator guard also enforces W != 0.
    inverse_trace = chart.hold(w.norm() / (2 * w.a))
    return _native_pole(chart, Fraction(7 * 16**2, 65**2) * R * inverse_trace**2,
                        f"{tag}_pole")
