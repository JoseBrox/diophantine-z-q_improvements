"""Build the two-list, one-native quartic and an N=20 coefficient fixture."""
from argparse import ArgumentParser
from dataclasses import dataclass
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import gcd, lcm
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "three_label_abscissa_20261206" / "system.json"
C = sp.Symbol("parameter")  # 193**N, distinct from either contact weight.
FIXTURE_N = 20


@dataclass(frozen=True)
class Field:
    """Coordinates of a+b*sqrt(2)."""
    a: object
    b: object = 0

    def __add__(self, other):
        if isinstance(other, Field):
            return Field(self.a + other.a, self.b + other.b)
        return Field(self.a + other, self.b)

    __radd__ = __add__

    def __neg__(self):
        return Field(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if isinstance(other, Field):
            return Field(self.a * other.a + 2 * self.b * other.b,
                         self.b * other.a + self.a * other.b)
        return Field(self.a * other, self.b * other)

    __rmul__ = __mul__

    def square(self):
        return self * self


def build():
    source = json.loads(BASE.read_text())
    names = source["coordinates"]
    rows = {}
    var = sp.Symbol

    def field(name):
        return Field(var(name + "a"), var(name + "b"))

    def row(name, residual):
        rows[name] = sp.expand(residual)

    def field_row(name, residual):
        row(name + ".a", residual.a)
        row(name + ".b", residual.b)

    def pin(name, expression):
        coordinate = var(name)
        row(name, coordinate - expression)
        return coordinate

    def pin_field(name, expression):
        coordinates = field(name)
        field_row(name, coordinates - expression)
        return coordinates

    # Retain the physical point/reference charts and all three c_o-weighted
    # ordinary comparison factors. Replace only the listed source operations.
    replaced = ("scalar.", "scalarPole_", "Rinv", "Sc", "inputerror", "eqquot",
                "aggregate", "ordinaryPole.norm", "ordinaryPole.s", "joint.list",
                "joint.gauge")
    for original in source["residuals"]:
        name = original["name"]
        if name.startswith(replaced):
            continue
        expression = sum(int(term["coefficient"]) * C**term["parameterPower"]
                         * sp.prod(var(names[i-1]) for i in term["monomial"])
                         for term in original["terms"])
        row(name, expression)

    x, x2 = var("x1"), var("x37")
    y = 2401 + 105 * 3**2 * 7**4 * 2**20 * x2
    y2 = pin("Y2", y**2)
    F = pin("F", 42 * 337 * 193 * (32 * y * y2 + 311 * y2 - 343 * y))
    J = var("J")
    row("J", F * J - 1)
    g = 1 + 2 * (x2 - x)
    coefficient = sp.Rational(3, 32 * 3**2 * 7**6 * 42 * 337)
    field_row("inputerror",
              (field("inputerror") - field("ns") + 4 * Field(var("x17"), var("x18"))) * J
              - field("ns") * (coefficient * g))

    # The stored field quotient is now V=193**(-2N)*x(H)/x(Q_z).
    scaled = {coordinate: C**2 * coordinate
              for coordinate in (var("Zratioa"), var("Zratiob"))}
    for component in ("a", "b"):
        name = "zquot." + component
        row(name, rows[name].subs(scaled))

    half = sp.Rational(1, 2)
    xqn = field("nh") * (field("nh") + field("ns") + field("nt"))
    aggregate = pin("A", half * (xqn.a + field("pT").a + field("pZ").a))
    row("aggregate", var("x68") - var("x2") - 16 - F - J - aggregate**2)

    w, w2 = var("cover"), var("cover_square")
    for j, slope in enumerate((var("x2"), var("x68"))):
        prefix = f"joint.list{j}."
        h = var(f"contact{j}_square")
        root = var(f"contact{j}_root")
        partial = var(f"contact{j}_partial")
        row(prefix + "square", J*h - 625*slope**2)
        first, second, third = h-625*F, h-576*F, h-1521*F
        row(prefix + "partial", root*partial - second*third)
        row(prefix + "factorized_cover", (w-j)*root - first*partial)

    # rawinv=1/c, x155=c_o and cs=c_s are three distinct quantities.
    co, rawinv = var("x155"), var("rawinv")
    for name in ("ordinaryPole.p", "ordinaryPole.q", "ordinaryPole.uv"):
        row(name, rows[name].subs(co, rawinv))
    a, m = sp.Rational(25, 16), sp.Rational(9, 16)
    selector = var("Hsel")
    row("Hsel", (w-m)*selector - F*(w2-w))
    row("joint.gauge", rawinv*(w2-2*a*w+a**2) - J*selector)
    row("lo_weight", rawinv*co - (1-selector)**2)
    square = pin("u2", (var("contact0_root") + var("contact1_root"))**2)
    ls, cs, csinv = var("ls"), var("cs"), var("csinv")
    row("ls", (F+square)*ls - (F-square))
    row("ls_weight", rawinv*cs - ls**2)
    row("csinv", cs*csinv - 1)

    t_scaled = field("Tscaled")
    field_row("Tscaled", field("pT")*t_scaled - field("pZ")*(337**2*cs))
    f2 = Field(var("x50"), 2*var("x51"))
    scalar_tail = pin_field("Sshort", cs*f2 + field("Zratio").square() + t_scaled.square())
    # Sshort=(S-1)/c_s; the two old output coordinates store O/c_o**2.
    ordinary = Field(var("x150"), var("x151"))
    product = field("Psi")
    field_row("Psidef", (product-ordinary)*csinv - ordinary*scalar_tail)
    norm = pin("ordinaryNorm", product.a**2 - 2*product.b**2)
    row("ordinaryPole.s", (var("ordinaryS")-rawinv)*norm - 2*var("x157")*product.a)

    used = {str(variable) for residual in rows.values()
            for variable in residual.free_symbols if variable != C}
    ordered = [name for name in names if name in used] + sorted(used - set(names))
    indices = {name: i for i, name in enumerate(ordered, 1)}
    residuals = []
    for name, residual in rows.items():
        variables = sorted(residual.free_symbols - {C}, key=str)
        monomials = sp.Poly(residual, C, *variables).terms()
        denominator = lcm(*(int(value.q) for _, value in monomials))
        content = gcd(*(abs(int(denominator*value)) for _, value in monomials))
        terms = []
        for (power, *exponents), value in monomials:
            monomial = sorted(indices[str(v)] for v, e in zip(variables, exponents)
                              for _ in range(e))
            assert len(monomial) <= 2, (name, monomial)
            terms.append({"parameterPower": power, "monomial": monomial,
                          "coefficient": str(int(denominator*value)//content)})
        terms.sort(key=lambda term: (term["parameterPower"], term["monomial"]))
        residuals.append({"name": name, "terms": terms})
    assert ordered[0] == "x1" and len(ordered) == 130 and len(residuals) == 111
    return {"variables": len(ordered), "input": 1, "parameter": "C=193^N",
            "coordinates": ordered, "residuals": residuals}


def main(refresh):
    spec = spec_from_file_location("quartic_writer", HERE.parent / "fifth_power_scalar_20261206" / "build.py")
    writer = module_from_spec(spec)
    spec.loader.exec_module(writer)
    system = build()
    polynomial = writer.coefficients(system["residuals"], 193**FIXTURE_N)
    assert max(map(len, polynomial)) == 4 and polynomial[(1,)*4] == 1
    assert set().union(*map(set, polynomial)) == set(range(1, system["variables"]+1))
    expanded = writer.literal(polynomial)
    census = {"total_variables": system["variables"], "residuals": len(system["residuals"]),
              "fixture_exponent": FIXTURE_N, "monomials": len(polynomial),
              "coefficient_bits": max(abs(v).bit_length() for v in polynomial.values()),
              "bytes": len(expanded), "sha256_expanded": sha256(expanded.encode("ascii")).hexdigest()}
    files = {"system.json": json.dumps(system, separators=(",", ":"))+"\n",
             "census.json": json.dumps(census, indent=2)+"\n",
             "expanded-fixture.txt": expanded}
    for name, text in files.items():
        if refresh:
            (HERE / name).write_text(text, encoding="ascii")
        else:
            assert (HERE / name).read_text(encoding="ascii") == text, name
    print(json.dumps(census))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    main(parser.parse_args().refresh)
