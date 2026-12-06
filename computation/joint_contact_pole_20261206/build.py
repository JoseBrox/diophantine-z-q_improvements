"""Construct the joint-conic general quartic from the seventh-power scalar rows."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "seventh_power_scalar_20261206"
spec = importlib.util.spec_from_file_location("quartic_text", PARENT.parent / "fifth_power_scalar_20261206" / "build.py")
writer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(writer)


def term(coeff, *variables):
    return (Fraction(coeff), tuple(sorted(variables)))


def build(source=None):
    source = source or json.loads((PARENT / "system159.json").read_text())
    rows = []
    allocated = source["variables"]
    fresh_names = {}

    def var(name):
        nonlocal allocated
        allocated += 1
        fresh_names[allocated] = name
        return allocated

    def eq(name, terms):
        coeffs = Counter()
        for coefficient, indices in terms:
            coeffs[indices] += coefficient
        denominator = lcm(*(c.denominator for c in coeffs.values()))
        coeffs = {m: int(c * denominator) for m, c in coeffs.items() if c}
        content = reduce(gcd, coeffs.values(), 0)
        rows.append({"name": name, "terms": [{"parameterPower": 0, "monomial": list(m),
                     "coefficient": str(c // content)} for m, c in sorted(coeffs.items())]})

    replaced = ("detector0.", "detector1.", "bbnative.detector", "additive.detector",
                "balanced.detector", "shared.inverse", "shared.norm_error", "shared.gate")
    for row in source["residuals"]:
        if not row["name"].startswith(replaced):
            rows.append(row)

    c, u, v = 155, 156, 157
    t0, t1 = 2, 68
    z, zz = var("cover"), var("cover_square")
    eq("joint.cover_square", [term(1, zz), term(-1, z, z)])
    a, m = Fraction(25, 16), Fraction(9, 16)
    # c*(z^2-z)=(z-a)^2*(z-m).  The poles at 0 and 1 are genuine.
    eq("joint.gauge", [term(1, c, zz), term(-1, c, z), term(-1, z, zz),
                       term(2*a+m, zz), term(-(a*a+2*a*m), z), term(a*a*m)])

    coefficients = [1]
    for radius in (77,23,21,75,51):
        updated = [0] * (len(coefficients) + 1)
        for i, coefficient in enumerate(coefficients):
            updated[i] -= radius**2 * coefficient
            updated[i+1] += coefficient
        coefficients = updated
    for j, coordinate in enumerate((t0, t1)):
        h, h2, h3, root, root_sq = [var(f"contact{j}_{label}")
            for label in ("abscissa", "square", "cube", "root", "root_square")]
        eq(f"joint.list{j}.abscissa", [term(1, h, v), term(-1024, coordinate, coordinate)])
        eq(f"joint.list{j}.square", [term(1, h2), term(-1, h, h)])
        eq(f"joint.list{j}.cube", [term(1, h3), term(-1, h, h2)])
        eq(f"joint.list{j}.square_witness", [term(1, root_sq), term(-1, root, root)])
        monomials = ((), (h,), (h2,), (h3,), (h2,h2), (h2,h3))
        eq(f"joint.list{j}.cover", [term(a, *idx) for a,idx in zip(coefficients, monomials)]
           + [term(-1,z,root_sq),term(j,root_sq)])

    A, B = 150, 151  # v times the two physical coordinates of W
    denom, w = var("trace_denominator"), var("trace_ratio")
    eq("joint.trace_denominator", [term(1,denom), term(-1,A,A), term(2,B,B), term(-2,u,A)])
    eq("joint.trace_ratio", [term(1,denom),term(-1,w,denom),term(-2,u,A)])
    pole, e, p, first, second, q, p2, q2 = [var(label) for label in
        ("joint_pole","pole_e","pole_p","pole_first","pole_second","pole_q","pole_p2","pole_q2")]
    eq("joint.pole", [term(9,u,pole),term(-7,w,w)])
    eq("joint.pole_p2", [term(1,p2),term(-1,p,p)])
    eq("joint.pole_q2", [term(1,q2),term(-1,q,q)])
    eq("joint.native_first", [term(1,e,e),term(1,pole,p2),term(-1)])
    eq("joint.native_middle", [term(1,first,second),term(-1,e),term(1,e,pole)])
    eq("joint.native_last", [term(1,first,first),term(-1,second,second),term(-1,pole,q2)])
    used = sorted({x for row in rows for t in row["terms"] for x in t["monomial"]})
    rename = {old: new for new, old in enumerate(used, 1)}
    new_rows = [{"name": row["name"], "terms": [dict(t, monomial=[rename[n] for n in t["monomial"]])
                   for t in row["terms"]]} for row in rows]
    return {"variables":len(used), "input":1, "parameter":"C=193^N", "residuals":new_rows,
            "parent_coordinates": {str(rename[i]):i for i in used if i not in fresh_names},
            "new_coordinates": {str(rename[i]):fresh_names[i] for i in used if i in fresh_names}}


def main(refresh):
    system = build()
    quartic = writer.coefficients(system["residuals"], 193**21)
    assert quartic[(1,1,1,1)] == 1 and max(map(len,quartic)) == 4
    assert set(range(1,system["variables"]+1)) == {v for mon in quartic for v in mon}
    expanded = writer.literal(quartic)
    report = {"total_variables":system["variables"],"exponent":21,"residuals":len(system["residuals"]),
              "monomials":len(quartic),"coefficient_bits":max(abs(v).bit_length() for v in quartic.values()),
              "bytes":len(expanded),"sha256_expanded":sha256(expanded.encode("ascii")).hexdigest()}
    for name, body in (("system.json",json.dumps(system,separators=(",",":"))+"\n"),
                       ("census.json",json.dumps(report,indent=2)+"\n"),("expanded-fixture.txt",expanded)):
        if refresh:
            (HERE/name).write_text(body,encoding="ascii")
        else:
            assert (HERE/name).read_text(encoding="ascii")==body
    print(json.dumps(report))


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--refresh",action="store_true")
    main(parser.parse_args().refresh)
