"""Exact substitution check of affine and translated first-order gate adapters."""
from dataclasses import dataclass
from fractions import Fraction
from math import prod

from circuit import Chart
from gates import scalar, tests


@dataclass(frozen=True)
class K:
    """Independent arithmetic in the basis 1,sqrt(2), for the numerical oracle."""
    a: Fraction
    b: Fraction = Fraction(0)

    @classmethod
    def coerce(cls, value):
        return value if isinstance(value, cls) else cls(Fraction(value))

    def __add__(self, other):
        other = self.coerce(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        other = self.coerce(other)
        return K(self.a*other.a + 2*self.b*other.b, self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def conj(self):
        return K(self.a, -self.b)

    def norm(self):
        return self.a*self.a - 2*self.b*self.b

    def __truediv__(self, other):
        other = self.coerce(other)
        return self * other.conj() * (Fraction(1) / other.norm())


def point_fixture():
    """Construct P through 6P on the actual norm-31 curve, by its group law."""
    d = K(Fraction(9), Fraction(5))
    px, py = K(Fraction(7), Fraction(-5)), K(Fraction(24), Fraction(-20))
    multiples = [(px, py)]
    for n in range(1, 6):
        x, y = multiples[-1]
        slope = ((3*x*x-d*d)/(2*y)) if n == 1 else (py-y)/(px-x)
        xx = slope*slope - x - px
        yy = slope*(x-xx) - y
        assert yy*yy == xx*xx*xx - d*d*xx
        assert xx.norm() and yy.norm()
        multiples.append((xx, yy))

    # Finite chords with signed ordinates and nonzero differences.
    def multiple(n):
        x, y = multiples[abs(n)-1]
        return (x, y if n > 0 else -y)

    pairs = [(3, 1), (-3, 2), (5, 2), (6, 1)]
    return {"h": multiple(2), "hp": multiple(1),
            "u": [multiple(u) for u, v in pairs],
            "v": [multiple(v) for u, v in pairs],
            "q": [multiple(u-v) for u, v in pairs]}


def expected(points, x, N):
    def z(point):
        return -point[0] / point[1]

    def f(point):
        return K.coerce(1) / point[0]

    y = 2401 + 5145 * 2**20 * x*x
    cubic = y*(y-1)*(32*y+343)
    R = 7*193**(2*N+1) * cubic / (cubic-Fraction(45441143, 13824))
    Z = 2*z(points["q"][1])/z(points["h"])
    F = f(points["h"])
    trace_term = Z*Z / R**5
    J = trace_term + F*F / R**4
    tau = J.norm() / (2*trace_term.a)
    native = Fraction(7, 9)*R**7*tau**2

    H, HP = points["h"], points["hp"]
    errors = [f(H), f(HP).conj()]
    ratios = []
    for u, v in zip(points["u"], points["v"]):
        a = z(u)/z(H)
        other = (z(v)/z(HP)).conj()
        errors.extend((f(u), f(v).conj(), a-other))
        ratios.append(a)
    n, a, b, t = ratios
    errors.append(K.coerce(51*x*x+2504) - n)
    errors.append(t*t - (a+1)*(a-1)*t*b + (a-1)*(a-1)*b*b - 1)
    return R, native, errors


def replay(points, x, N, R, translated):
    chart = Chart()

    def as_field(k):
        return chart.field(k.a, k.b)

    def record(point, is_difference=False):
        xx, yy = point
        if not translated:
            return {"x": as_field(xx), "y": as_field(yy)}
        if is_difference:
            # A legitimate unreduced representation of s=y/x, with a
            # nonrational factor, exercises the cross-multiplied Q2 path.
            scale = K(Fraction(3), Fraction(2))
            return {"s_num": as_field(yy*scale), "s_den": as_field(xx*scale)}
        return {"s": as_field(yy/xx), "f": as_field(K.coerce(1)/xx)}

    data = {key: record(points[key]) for key in ("h", "hp")}
    for key in ("u", "v", "q"):
        data[key] = [record(p, is_difference=(key == "q")) for p in points[key]]
    native = scalar(chart, chart.real(x), data, N)
    errors = tests(chart, chart.real(x), data)
    chart.finish_guards()
    values = {}

    def evaluate(expr):
        return sum(c * prod(values[i] for i in m) for m, c in expr.terms.items())

    def field(expr):
        return K(evaluate(expr.a), evaluate(expr.b))

    # The native witnesses are free in this substitution check. They are
    # unused by both the pole argument and the sixteen error outputs.
    for i, name in enumerate(chart.names, 1):
        if i not in chart.definitions:
            if name == "scalar_R":
                values[i] = R
            else:
                assert name in {"scalar_pole_" + s for s in ("e", "p", "u", "v", "q")}
                values[i] = Fraction(1)
            continue
        kind, *args = chart.definitions[i]
        if kind == "value":
            values[i] = evaluate(args[0])
        elif kind == "inverse":
            values[i] = Fraction(1) / evaluate(args[0])
        elif kind in ("quotient.a", "quotient.b"):
            n, d = map(field, args)
            values[i] = getattr(n/d, kind[-1])
        elif kind == "quotient":
            values[i] = evaluate(args[0]) / evaluate(args[1])
        else:
            raise ValueError(kind)
    return evaluate(native), [field(e) for e in errors]


def main():
    points = point_fixture()
    for x, N in ((Fraction(0), 1), (Fraction(-3, 7), 2)):
        R, native, errors = expected(points, x, N)
        assert len(errors) == 16 and any(e.b != 0 for e in errors)
        for translated in (False, True):
            assert replay(points, x, N, R, translated) == (native, errors)
    print("Both adapters reproduce the scalar BB parameter and all 16 field errors "
          "for two scalar inputs on exact norm-31 points.")


if __name__ == "__main__":
    main()
