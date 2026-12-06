"""Reciprocal reference and translated-secant charts from v65, with beta=1."""


class _Point(dict):
    """Calculate affine coordinates only when the consuming circuit uses them."""

    def __init__(self, entries, formulas):
        super().__init__(entries)
        self.formulas = formulas

    def __contains__(self, key):
        return super().__contains__(key) or key in self.formulas

    def __missing__(self, key):
        value = self.formulas[key](self)
        self[key] = value
        return value


def _reference(chart):
    # a=x(P), c=y(P)/x(P), delta=a-c^2, and a*delta=d^2.
    a = chart.field(7, -5)
    c = chart.field(32, 20)
    delta = chart.field(-1817, -1285)
    u, w, v = (chart.field_var(f"ref_{n}") for n in ("u", "w", "v"))
    chart.eq(a * u * w, 1)
    v_factor = v - a * (u + w) - c * 2
    chart.eq(v * v_factor, delta)
    inv_v = v_factor / delta
    # The two field equations imply u,w,v are nonzero. The chart drops
    # P+(0,0), which is avoided by every prepared reference [h]P with h>=3.
    # Its chord must also have x(H)!=x(P), equivalently v!=a*u.
    chart.nonzero(v - a * u)

    def record(s, f, x_factor):
        chart.nonzero(s)
        return _Point({"s": s, "f": f}, {
            "x": lambda point: x_factor * v,
            "y": lambda point: point["s"] * point["x"],
        })

    h = record(v - c - a*u, u * inv_v, a*w)
    hp = record(a*w - v + c, w * inv_v, a*u)
    return h, hp


def _pair(chart, i, D):
    s, t, F, G, h, intercept = (chart.field_var(f"pair{i}_{n}")
        for n in ("s", "t", "F", "G", "h", "line"))
    pi = h + s + t
    chart.eq(intercept, pi * F)
    chart.eq(D * (F + G), (s - t) * h - t*t)
    chart.eq(intercept, G * h)
    chart.eq(1, intercept * (s - t) - D * F * G)
    # F=1/x(U) and G=1/x(V) are nonzero: D*F^2+s^2*F=1 and likewise
    # for G,t. The two reference-ratio equations with guarded nonzero
    # numerators S_H,S_(H-P) enforce s,t!=0 in the assembled source.
    chart.nonzero(F - G)
    def numerator(reciprocal, slope):
        return _Point({"f": reciprocal, "s": slope}, {
            "x": lambda point: D * point["f"] + point["s"]**2,
            "y": lambda point: point["s"] * point["x"],
        })
    u = numerator(F, s)
    v = numerator(G, t)

    # x(Q)=h*pi, y(Q)=-h*((h+t)*pi+D*G). Since pi*F=G*h, a nonzero
    # h also makes pi nonzero. For Q2 the comparison ratio r satisfies
    # r*s_num=S_H*s_den, whose right side is nonzero; this enforces the
    # remaining ordinate guard without another inverse witness.
    chart.nonzero(h)
    slope_numerator = -((h+t) * pi + D*G)
    if i != 2:
        chart.nonzero(slope_numerator)
    q = _Point({"s_num": slope_numerator, "s_den": pi}, {
        "x": lambda point: h * pi,
        "y": lambda point: h * point["s_num"],
        "s": lambda point: point["s_num"] / point["s_den"],
        "f": lambda point: 1 / point["x"],
    })
    return u, v, q


def points(chart):
    """Expose all affine points, plus f=1/x and s=y/x for direct comparison."""
    d = chart.field(9, 5)
    h, hp = _reference(chart)
    pairs = [_pair(chart, i, d*d) for i in range(1, 5)]
    u, v, q = zip(*pairs)
    return {"h": h, "hp": hp, "u": u, "v": v, "q": q, "d": d}
