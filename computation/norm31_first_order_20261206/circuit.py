"""Sparse quadratic straight-line arithmetic over Q and Q(sqrt(2))."""
from fractions import Fraction as F
from functools import cached_property


class Expr:
    """A scalar polynomial of degree at most two in the allocated registers."""

    def __init__(self, chart, terms):
        self.chart = chart
        self.terms = {m: c for m, c in terms.items() if c}

    @cached_property
    def key(self):
        return tuple(sorted(self.terms.items()))

    @cached_property
    def degree(self):
        return max(map(len, self.terms), default=0)

    def __neg__(self):
        return self.scale(-1)

    def scale(self, c):
        return Expr(self.chart, {m: c*v for m, v in self.terms.items()})

    def __add__(self, other):
        if isinstance(other, Field):
            return NotImplemented
        other = self.chart.real(other)
        terms = self.terms.copy()
        for m, c in other.terms.items():
            terms[m] = terms.get(m, 0) + c
        return Expr(self.chart, terms)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, Field):
            return NotImplemented
        right = self.chart.real(other)
        left = self
        if left.degree + right.degree > 2:
            left = self.chart.hold(left)
            right = self.chart.hold(right)
        terms = {}
        for a, v in left.terms.items():
            for b, w in right.terms.items():
                m = tuple(sorted(a + b))
                terms[m] = terms.get(m, 0) + v*w
        return Expr(self.chart, terms)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, Field):
            return NotImplemented
        return self * self.chart.inverse(other)

    def __rtruediv__(self, other):
        return self.chart.inverse(self) * other

    def __pow__(self, n):
        return positive_power(self, n)


def positive_power(x, n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("only nonnegative integer powers are implemented")
    if n == 0:
        return x.chart.field(1) if isinstance(x, Field) else x.chart.real(1)
    if n == 1:
        return x
    half = positive_power(x, n//2)
    square = half*half
    return square*x if n%2 else square


class Field:
    def __init__(self, chart, a, b):
        self.chart, self.a, self.b = chart, chart.real(a), chart.real(b)

    def conj(self):
        return self.chart.field(self.a, -self.b)

    def norm(self):
        return self.a**2 - 2*self.b**2

    def trace(self):
        return 2*self.a

    def __neg__(self):
        return self.chart.field(-self.a, -self.b)

    def __add__(self, other):
        z = self.chart.field(other)
        return self.chart.field(self.a+z.a, self.b+z.b)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if not isinstance(other, Field):
            return self.chart.field(self.a*other, self.b*other)
        return self.chart.field(self.a*other.a + 2*self.b*other.b,
                                self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        if isinstance(other, Field):
            return (self * other.conj()) / other.norm()
        inv = self.chart.inverse(other)
        return self * inv

    def __rtruediv__(self, other):
        return self.conj() * other / self.norm()

    def __pow__(self, n):
        return positive_power(self, n)


class Chart:
    def __init__(self):
        self.names = []
        self.kinds = []
        self.rows = []
        self.definitions = {}
        self.held = {}
        self.inverted = {}
        self.quotients = {}
        self.guards = {}
        self.section = "input"

    def real(self, value):
        if isinstance(value, Expr):
            assert value.chart is self
            return value
        if isinstance(value, Field):
            raise TypeError("use the two field components explicitly")
        return Expr(self, {(): F(value)})

    def field(self, a, b=0):
        if isinstance(a, Field):
            assert a.chart is self and b == 0
            return a
        return Field(self, a, b)

    def var(self, name):
        if name in self.names:
            raise ValueError(f"duplicate variable {name}")
        self.names.append(name)
        self.kinds.append(self.section)
        return Expr(self, {(len(self.names),): F(1)})

    def field_var(self, name):
        return self.field(self.var(name+".a"), self.var(name+".b"))

    def eq(self, left, right=0):
        delta = left - right
        if isinstance(delta, Field):
            self.eq(delta.a)
            self.eq(delta.b)
        else:
            poly = self.real(delta)
            if poly.terms:
                self.rows.append((self.section, poly))

    def hold(self, expr, name=None):
        if isinstance(expr, Field):
            return self.field(self.hold(expr.a, name+".a" if name else None),
                              self.hold(expr.b, name+".b" if name else None))
        p = self.real(expr)
        if p.degree <= 1:
            return p
        factor = p.key[0][1]
        normalized = p.scale(1/factor)
        if normalized.key not in self.held:
            index = len(self.names)+1
            reg = self.var(name or f"product.{index}")
            self.eq(reg, normalized)
            self.definitions[index] = ("value", normalized)
            self.held[normalized.key] = reg
        return self.held[normalized.key].scale(factor)

    def inverse(self, expr):
        p = self.real(expr)
        if p.degree == 0:
            return self.real(1/p.terms.get((), F(0)))
        factor = p.key[0][1]
        normalized = p.scale(1/factor)
        if normalized.key not in self.inverted:
            base = self.hold(normalized)
            index = len(self.names)+1
            inv = self.var(f"inverse.{index}")
            self.eq(inv*base, 1)
            self.definitions[index] = ("inverse", base)
            self.inverted[normalized.key] = inv
        return self.inverted[normalized.key].scale(1/factor)

    def quotient(self, numerator, denominator, name=None, *, denominator_guarded=False):
        """Encode D*Q=N directly. A skipped guard must follow from the source."""
        field_inputs = isinstance(numerator, Field) or isinstance(denominator, Field)
        if field_inputs:
            n, d = self.field(numerator), self.field(denominator)
            key = ("field", n.a.key, n.b.key, d.a.key, d.b.key)
        else:
            n, d = self.real(numerator), self.real(denominator)
            key = ("rational", n.key, d.key)
        if not denominator_guarded:
            self.nonzero(d)
        if key not in self.quotients:
            label = name or f"quotient.{len(self.names)+1}"
            index = len(self.names)+1
            q = self.field_var(label) if field_inputs else self.var(label)
            self.eq(d*q, n)
            self.definitions[index] = ("quotient.a" if field_inputs else "quotient", n, d)
            if field_inputs:
                self.definitions[index+1] = ("quotient.b", n, d)
            self.quotients[key] = q
        return self.quotients[key]

    def nonzero(self, expr):
        if isinstance(expr, Field):
            expr = expr.norm()
        p = self.real(expr)
        if not p.terms:
            raise ValueError("identically zero guard")
        normalized = p.scale(1/p.key[0][1])
        self.guards.setdefault(normalized.key, (self.section, normalized))

    def finish_guards(self):
        for key, (section, expr) in self.guards.items():
            if key not in self.inverted:
                self.section = "guards." + section
                self.inverse(expr)
