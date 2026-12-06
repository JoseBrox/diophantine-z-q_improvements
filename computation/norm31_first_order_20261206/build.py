"""Build the complete norm-31 first-order comparison quartic at a given exponent."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
import json
from math import gcd, lcm
from pathlib import Path

from circuit import Chart
from contacts import contacts
from gates import ordinary, scalar, tests
from points import points as affine_points
from translated import points as translated_points

HERE = Path(__file__).resolve().parent


def assemble(exponent, source="translated"):
    if exponent < 1:
        raise ValueError("the exponent must be positive")
    if source not in ("affine", "translated"):
        raise ValueError(f"unknown point source {source!r}")
    chart = Chart()
    x = chart.var("input")
    chart.section = "point charts"
    data = (translated_points if source == "translated" else affine_points)(chart)
    chart.section = "scalar"
    scalar(chart, x, data, exponent)
    chart.section = "shared first-order tests"
    errors = tests(chart, x, data)
    chart.section = "slopes"
    slope = chart.var("slope")
    shift = 7 + sum((q["x"]+data["d"]).trace() for q in data["q"])
    for i, t in enumerate((slope, slope+shift)):
        chart.section = f"contact conic {i}"
        weight = contacts(chart, t, f"list{i}")
        chart.section = f"ordinary pole {i}"
        ordinary(chart, weight, errors, f"list{i}")
    chart.finish_guards()
    return chart


def integer_row(poly):
    terms = sorted(poly.terms.items())
    denominator = lcm(*(v.denominator for m, v in terms))
    integers = {m: v.numerator*(denominator//v.denominator) for m, v in terms}
    content = gcd(*integers.values())
    if next(iter(integers.values())) < 0:
        content = -content
    return {m: c//content for m, c in integers.items()}


def polynomial(rows):
    result = Counter()
    for row in rows:
        terms = list(row.items())
        for j, (m, a) in enumerate(terms):
            for i in range(j+1):
                n, b = terms[i]
                result[tuple(sorted(m+n))] += a*b*(1 if i == j else 2)
    terms = {m: c for m, c in result.items() if c}
    content = gcd(*terms.values())
    return {m: c//content for m, c in terms.items()}


def encoded(poly):
    # Hexadecimal is exact on all supported Python versions, including for
    # the large coefficients of the centred twenty-position conic.
    return [[list(m), format(c, "x")] for m, c in sorted(poly.items())]


def compact(obj):
    return json.dumps(obj, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def run(n, source="translated", output=None):
    chart = assemble(n, source)
    rows = [integer_row(p) for _, p in chart.rows]
    quartic = polynomial(rows)
    variable_set = {i for m in quartic for i in m}
    assert variable_set == set(range(1, len(chart.names)+1))
    assert max(map(len, quartic)) == 4 and chart.names[0] == "input"
    raw = compact(encoded(quartic))
    report = {
        "exponent": n, "input": 1, "variables": len(chart.names), "quadratic_rows": len(rows),
        "monomials": len(quartic), "maximum_coefficient_bits": max(abs(c).bit_length() for c in quartic.values()),
        "sha256_primitive_quartic_hex_json": sha256(raw).hexdigest(),
        "variables_by_section": dict(Counter(chart.kinds)),
        "rows_by_section": dict(Counter(section for section, _ in chart.rows)),
    }
    if output:
        output.write_bytes(compact({"profile": report, "coordinate_names": chart.names,
            "quadratic_rows": [encoded(row) for row in rows], "primitive_quartic": json.loads(raw)})+b"\n")
    return report


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--exponent", type=int, default=21)
    parser.add_argument("--source", choices=("affine", "translated"), default="translated")
    parser.add_argument("--output", type=Path, help="export complete rows and quartic, with signed hexadecimal coefficients")
    parser.add_argument("--refresh", action="store_true", help="replace the N=21 fixture census")
    args = parser.parse_args()
    if args.exponent < 1:
        parser.error("the exponent must be a positive integer")
    report = run(args.exponent, args.source, args.output)
    census = HERE/("affine-census.json" if args.source == "affine" else "census.json")
    if args.refresh:
        if args.exponent != 21:
            parser.error("the census records N=21")
        census.write_text(json.dumps(report, indent=2)+"\n")
    if args.exponent == 21:
        assert report == json.loads(census.read_text())
    print(json.dumps(report, sort_keys=True))
