"""Affine secants on the norm-31 elliptic curve over Q(sqrt(2))."""


def points(chart):
    """Build H, H-P, and the four triples (U_i, V_i, Q_i=U_i-V_i)."""
    d = chart.field(9, 5)
    d_squared = d * d
    px = chart.field(7, -5)
    py = chart.field(24, -20)

    def point(x, y):
        # On this cubic every zero abscissa has zero ordinate. This single
        # guard enforces the two nonvanishing requirements in the source.
        chart.nonzero(y)
        return {"x": x, "y": y}

    # The line through -P and H has slope m and cuts the cubic again at
    # -(H-P). Knowing the root px and the x^2 coefficient fixes the third
    # abscissa. The x coefficient gives the one remaining condition: the
    # constant coefficient then follows because -P lies on the line.
    h_x = chart.field_var("h_x")
    h_slope = chart.field_var("h_slope")
    h_slope_squared = h_slope * h_slope
    hp_x = h_slope_squared - h_x - px
    chart.eq(h_x * hp_x, px * px - d_squared + py * h_slope * 2
             + px * h_slope_squared)
    chart.nonzero(h_x - px)
    h = point(h_x, h_slope * (h_x - px) - py)
    hp = point(hp_x, py - h_slope * (hp_x - px))

    u, v, q = [], [], []
    for i in range(1, 5):
        ux = chart.field_var(f"u{i}_x")
        vx = chart.field_var(f"v{i}_x")
        slope = chart.field_var(f"secant{i}_slope")
        intercept = chart.field_var(f"secant{i}_intercept")
        chart.nonzero(ux - vx)

        # x^3-d^2*x-(slope*x+intercept)^2 has roots ux, vx, qx.
        # The three points on this line are U, -V, -Q, with multiplicity.
        root_sum = ux + vx
        root_product = ux * vx
        qx = slope * slope - root_sum
        chart.eq(root_product + qx * root_sum,
                 -d_squared - slope * intercept * 2)
        chart.eq(root_product * qx, intercept * intercept)
        u.append(point(ux, slope * ux + intercept))
        v.append(point(vx, -(slope * vx + intercept)))
        q.append(point(qx, -(slope * qx + intercept)))

    return {"h": h, "hp": hp, "u": u, "v": v, "q": q, "d": d}
