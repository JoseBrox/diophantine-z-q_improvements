"""Construct the N=71 three-list quartic from the specified 173-variable member."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
COMPUTATION = HERE.parent
SOURCE = COMPUTATION / "seventh_power_scalar_20261206" / "system173.json"
SPEC = spec_from_file_location("integer_quartic", COMPUTATION / "fifth_power_scalar_20261206" / "build.py")
writer = module_from_spec(SPEC)
SPEC.loader.exec_module(writer)


def term(coefficient, *variables):
    return Fraction(coefficient), tuple(sorted(variables))


def build():
    source = json.loads(SOURCE.read_text())
    removed = ("detector0.", "detector1.", "detector2.", "bbnative.detector",
               "additive.detector", "balanced.detector", "shared.inverse",
               "shared.norm_error", "shared.gate")
    rows = [row for row in source["residuals"] if not row["name"].startswith(removed)]
    assert len(rows) == 110
    new = {}

    def variable(label):
        index = source["variables"] + len(new) + 1
        new[index] = label
        return index

    def equation(label, *terms):
        coeff = Counter()
        for value, indices in terms:
            coeff[indices] += value
        common = lcm(*(v.denominator for v in coeff.values()))
        integers = {m: int(value * common) for m, value in coeff.items() if value}
        content = reduce(gcd, integers.values(), 0)
        rows.append({"name": label, "terms": [
            {"parameterPower": 0, "monomial": list(m), "coefficient": str(value // content)}
            for m, value in sorted(integers.items())
        ]})

    a = Fraction(25, 16)

    def cubic_weight(prefix):
        t, t2, weight = (variable(prefix + suffix) for suffix in ("", "_square", "_weight"))
        equation(prefix + ".square", term(1, t2), term(-1, t, t))
        # weight * (t^2-t) = (t-a)^3
        equation(prefix + ".weight", term(1, weight, t2), term(-1, weight, t),
                 term(-1, t, t2), term(3*a, t2), term(-3*a*a, t), term(a**3))
        return t, weight

    z, q = cubic_weight("first")
    Z, D = cubic_weight("second")
    bridge, denominator, correction, correction2 = (
        variable(label) for label in ("bridge", "denominator", "correction", "correction_square")
    )
    scalar = 157
    equation("cover.bridge", term(1, bridge, bridge), term(-1, q, Z))
    equation("cover.denominator", term(1, denominator), term(-1), term(-2, q), term(-1, q, q))
    equation("cover.correction", term(1, correction, denominator), term(-1, denominator),
             term(-1, Z), term(1))
    equation("cover.correction_square", term(1, correction2), term(-1, correction, correction))
    equation("cover.scalar", term(1, scalar), term(-1, D, correction2))

    for j, (slope, target, shift) in enumerate(((2,z,0),(68,z,1),(160,Z,1))):
        label = f"list{j}"
        h, h2, root, partial = (variable(label + suffix) for suffix in
                                ("_abscissa", "_square", "_root", "_partial"))
        equation(label + ".abscissa", term(1, h), term(-1024, slope, slope))
        equation(label + ".square", term(1, h2), term(-1, h, h))
        b, e, r = 21**2, 75**2, 51**2
        # L*B=(h-r)*(h^2-(b+e)h+be), reduced by h^2=h2.
        equation(label + ".partial", term(1, root, partial), term(-1,h,h2),
                 term(r+b+e,h2), term(-(b*e+r*(b+e)),h), term(r*b*e))
        b, e = 77**2, 23**2
        equation(label + ".target", term(1,target,root), term(-shift,root),
                 term(-1,h2,partial), term(b+e,h,partial), term(-b*e,partial))

    A, B = 151, 152
    norm, s, P, T, p, t, X, U, V = (variable(label) for label in
        ("norm", "receiver", "native_P", "native_Z", "native_p", "native_q",
         "native_X", "native_U", "native_V"))
    equation("receiver.norm", term(1,norm), term(-1,A,A), term(2,B,B))
    equation("receiver.trace", term(1,s,norm), term(-1,norm), term(-2,A))
    equation("native.P", term(9,scalar,P), term(-7,p,p))
    equation("native.Z", term(9,scalar,T), term(-7,t,t))
    equation("native.X", term(1,X), term(-1), term(1,P,T))
    equation("native.UV", term(9,U,V), term(-9,s,s), term(7,scalar))
    equation("native.ratio", term(1,X,U), term(1,P,U), term(-1,T,U),
             term(-1,X,V), term(1,P,V), term(-1,T,V))

    used = sorted({i for row in rows for t in row["terms"] for i in t["monomial"]})
    assert len(used) == 164 and len(new) == 31 and len(rows) == 138
    rename = {number: i for i, number in enumerate(used, 1)}
    dense = [
        {"name": row["name"], "terms": [
            dict(t, monomial=[rename[n] for n in t["monomial"]]) for t in row["terms"]
        ]} for row in rows
    ]
    return {"variables": len(used), "input": 1, "parameter": "C=193^71", "residuals": dense,
            "parent_coordinates": {str(rename[i]):i for i in used if i not in new},
            "new_coordinates": {str(rename[i]):new[i] for i in used if i in new}}


def main(refresh):
    system = build()
    polynomial = writer.coefficients(system["residuals"], 193**71)
    assert max(map(len, polynomial)) == 4 and polynomial[(1,1,1,1)] == 1
    assert {i for mon in polynomial for i in mon} == set(range(1,165))
    literal = writer.literal(polynomial)
    census = {"total_variables": 164, "exponent": 71, "residuals": len(system["residuals"]),
              "monomials": len(polynomial), "coefficient_bits": max(abs(v).bit_length() for v in polynomial.values()),
              "bytes": len(literal), "sha256_expanded": sha256(literal.encode("ascii")).hexdigest()}
    for name, text in (("system.json", json.dumps(system, separators=(",", ":"))+"\n"),
                       ("expanded-specified.txt", literal), ("census.json", json.dumps(census, indent=2)+"\n")):
        if refresh:
            (HERE / name).write_text(text, encoding="ascii")
        else:
            assert (HERE / name).read_text(encoding="ascii") == text, name
    print(json.dumps(census))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    main(parser.parse_args().refresh)
